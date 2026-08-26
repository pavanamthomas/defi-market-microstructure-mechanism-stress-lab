"""Read-only snapshot of a mainnet Uniswap v3 pool we did not plant.

eth_call only. No wallet, no mempool, no swap submission.
Default pool: USDC/WETH 0.05% on Ethereum
`0x88e6A0c2dDD26FEEb64F039a2c41296FcB3f5640`.

Virtual reserves are L and sqrtPriceX96 converted to ETH/USDC units. That
is the in-range L at that block, not TVL and not the tick map.
"""

from __future__ import annotations

import json
import urllib.error
import urllib.request

USDC_WETH_005 = "0x88e6A0c2dDD26FEEb64F039a2c41296FcB3f5640"
TOKEN0_USDC = "0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48"
TOKEN1_WETH = "0xc02aaa39b223fe8d0a0e5c4f27ead9083c756cc2"
DEC0 = 6
DEC1 = 18
Q96 = 2**96

# keccak256 selectors; verified against slot0() = 0x3850c7bd
SEL_SLOT0 = "0x3850c7bd"
SEL_LIQUIDITY = "0x1a686502"
SEL_TICK_SPACING = "0xd0c93a7c"
SEL_FEE = "0xddca3f43"
SEL_TOKEN0 = "0x0dfe1681"
SEL_TOKEN1 = "0xd21220a7"
SEL_TICK_BITMAP = "0x5339c296"

RPC_CANDIDATES = (
    "https://ethereum.publicnode.com",
    "https://eth.drpc.org",
    "https://eth-mainnet.public.blastapi.io",
)


def _rpc(url: str, method: str, params, timeout: float = 12.0) -> dict:
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode()
    req = urllib.request.Request(
        url,
        data=body,
        headers={"Content-Type": "application/json", "User-Agent": "defxlab-observed/0.1"},
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        payload = json.loads(resp.read().decode())
    if payload.get("error"):
        raise RuntimeError(payload["error"])
    return payload


def _u256(hexdata: str, word: int = 0) -> int:
    h = hexdata[2:] if hexdata.startswith("0x") else hexdata
    return int(h[word * 64 : (word + 1) * 64], 16)


def _i256(hexdata: str, word: int = 0) -> int:
    v = _u256(hexdata, word)
    return v - 2**256 if v >= 2**255 else v


def decode_slot0(hexdata: str) -> dict:
    return {
        "sqrt_price_x96": _u256(hexdata, 0),
        "tick": _i256(hexdata, 1),
        "observation_index": _u256(hexdata, 2),
        "unlocked": bool(_u256(hexdata, 6)),
    }


def usdc_per_eth_from_sqrt_price_x96(sqrt_price_x96: int) -> float:
    """token0=USDC, token1=WETH → USDC per 1 ETH."""
    if sqrt_price_x96 <= 0:
        raise ValueError("sqrt_price_x96>0")
    price_raw = (sqrt_price_x96 / Q96) ** 2
    return (10 ** (DEC1 - DEC0)) / price_raw


def virtual_eth_usdc(liquidity: int, sqrt_price_x96: int) -> dict:
    """In-range virtual reserves from L and sqrtPrice. Not TVL."""
    if liquidity <= 0 or sqrt_price_x96 <= 0:
        raise ValueError("L>0 and sqrtPrice>0")
    x_raw = liquidity * Q96 / sqrt_price_x96  # token0 USDC
    y_raw = liquidity * sqrt_price_x96 / Q96  # token1 WETH
    usdc = x_raw / (10**DEC0)
    eth = y_raw / (10**DEC1)
    p = usdc / eth
    return {
        "x_eth": eth,
        "y_usdc": usdc,
        "p_usdc_per_eth": p,
        "virtual_k": usdc * eth,
    }


def parse_pool_calls(
    *,
    slot0_hex: str,
    liquidity_hex: str,
    fee_hex: str,
    spacing_hex: str,
    token0_hex: str,
    token1_hex: str,
    block: int,
    rpc: str,
    bitmap_word: int | None = None,
    bitmap_hex: str | None = None,
    pool: str = USDC_WETH_005,
) -> dict:
    slot = decode_slot0(slot0_hex)
    L = _u256(liquidity_hex, 0)
    fee = _u256(fee_hex, 0)
    spacing = _i256(spacing_hex, 0)
    token0 = "0x" + token0_hex[-40:]
    token1 = "0x" + token1_hex[-40:]
    virt = virtual_eth_usdc(L, slot["sqrt_price_x96"])
    out = {
        "kind": "REAL",
        "source": "eth_call",
        "pool": pool.lower(),
        "block": int(block),
        "rpc": rpc,
        "token0": token0,
        "token1": token1,
        "fee_pips": int(fee),
        "tick_spacing": int(spacing),
        "sqrt_price_x96": slot["sqrt_price_x96"],
        "tick": slot["tick"],
        "liquidity": int(L),
        "p_usdc_per_eth": virt["p_usdc_per_eth"],
        "x_eth": virt["x_eth"],
        "y_usdc": virt["y_usdc"],
        "planted": False,
        "not": (
            "TVL, the NFT manager, feeGrowthGlobal, or a swap we sent. "
            "Virtual reserves from in-range L at this block."
        ),
    }
    if bitmap_word is not None and bitmap_hex:
        word_int = _u256(bitmap_hex, 0)
        out["bitmap_word"] = int(bitmap_word)
        out["bitmap_value"] = word_int
        out["bitmap_bits_set"] = int(word_int.bit_count())
    if token0.lower() != TOKEN0_USDC or token1.lower() != TOKEN1_WETH:
        out["token_mismatch"] = True
    return out


def _call(url: str, selector: str, extra: str = "") -> str:
    data = selector + extra
    payload = _rpc(url, "eth_call", [{"to": USDC_WETH_005, "data": data}, "latest"])
    result = payload.get("result")
    if not result or result == "0x":
        raise RuntimeError(f"empty eth_call {selector}")
    return result


def fetch_usdc_weth_005(*, rpc_urls: tuple[str, ...] = RPC_CANDIDATES) -> dict:
    last_err: Exception | None = None
    for url in rpc_urls:
        try:
            block = int(_rpc(url, "eth_blockNumber", [])["result"], 16)
            slot0 = _call(url, SEL_SLOT0)
            liq = _call(url, SEL_LIQUIDITY)
            fee = _call(url, SEL_FEE)
            spacing = _call(url, SEL_TICK_SPACING)
            t0 = _call(url, SEL_TOKEN0)
            t1 = _call(url, SEL_TOKEN1)
            tick = decode_slot0(slot0)["tick"]
            spacing_i = _i256(spacing, 0)
            compressed = tick // spacing_i
            word = compressed >> 8
            bitmap = _call(url, SEL_TICK_BITMAP, format(word & ((1 << 256) - 1), "064x"))
            return parse_pool_calls(
                slot0_hex=slot0,
                liquidity_hex=liq,
                fee_hex=fee,
                spacing_hex=spacing,
                token0_hex=t0,
                token1_hex=t1,
                block=block,
                rpc=url,
                bitmap_word=word,
                bitmap_hex=bitmap,
            )
        except (urllib.error.URLError, TimeoutError, RuntimeError, json.JSONDecodeError, ValueError, KeyError) as e:
            last_err = e
            continue
    raise RuntimeError(f"all RPCs failed: {type(last_err).__name__ if last_err else 'unknown'}")
