"""Uniswap v3 TickBitmap word/bit layout. Educational port, not a factory.

Word and bit match `TickBitmap.sol`: compressed = floor(tick / spacing),
wordPos = compressed >> 8, bitPos = compressed & 255.
`next_initialized_tick_within_one_word` skips uninitialized ticks in that
word. It does not deploy a pool or read a mempool.
"""

from __future__ import annotations


def compressed_tick(tick: int, spacing: int) -> int:
    if spacing <= 0:
        raise ValueError("spacing>0")
    return tick // spacing  # Python floor matches Solidity's toward-zero + negative adjust


def position(compressed: int) -> tuple[int, int]:
    """(wordPos, bitPos) for a compressed tick."""
    return compressed >> 8, compressed & 255


def position_at_tick(tick: int, spacing: int) -> tuple[int, int]:
    return position(compressed_tick(tick, spacing))


def flip(bitmap: dict[int, int], tick: int, spacing: int) -> None:
    word, bit = position_at_tick(tick, spacing)
    bitmap[word] = int(bitmap.get(word, 0)) ^ (1 << bit)


def bit_initialized(bitmap: dict[int, int], tick: int, spacing: int) -> bool:
    word, bit = position_at_tick(tick, spacing)
    return bool(int(bitmap.get(word, 0)) >> bit & 1)


def most_significant_bit(x: int) -> int:
    if x <= 0:
        raise ValueError("x>0")
    return x.bit_length() - 1


def least_significant_bit(x: int) -> int:
    if x <= 0:
        raise ValueError("x>0")
    return (x & -x).bit_length() - 1


def next_initialized_tick_within_one_word(
    bitmap: dict[int, int],
    tick: int,
    spacing: int,
    *,
    lte: bool,
) -> tuple[int, bool]:
    """Port of TickBitmap.nextInitializedTickWithinOneWord.

    Returns (next_tick, initialized). next_tick is a spacing multiple. If
    initialized is False, next_tick is the word edge (may be uninitialized).
    """
    compressed = compressed_tick(tick, spacing)
    if lte:
        word_pos, bit_pos = position(compressed)
        mask = (1 << bit_pos) - 1 + (1 << bit_pos)
        masked = int(bitmap.get(word_pos, 0)) & mask
        initialized = masked != 0
        if initialized:
            next_compressed = compressed - (bit_pos - most_significant_bit(masked))
        else:
            next_compressed = compressed - bit_pos
        return next_compressed * spacing, initialized
    word_pos, bit_pos = position(compressed + 1)
    mask = ~((1 << bit_pos) - 1) & ((1 << 256) - 1)
    masked = int(bitmap.get(word_pos, 0)) & mask
    initialized = masked != 0
    if initialized:
        next_compressed = (compressed + 1) + (least_significant_bit(masked) - bit_pos)
    else:
        next_compressed = (compressed + 1) + (255 - bit_pos)
    return next_compressed * spacing, initialized


def bitmap_from_initialized_ticks(ticks: list[int], spacing: int) -> dict[int, int]:
    out: dict[int, int] = {}
    for t in ticks:
        if t % spacing != 0:
            raise ValueError("tick must be a spacing multiple")
        flip(out, t, spacing)
    return out
