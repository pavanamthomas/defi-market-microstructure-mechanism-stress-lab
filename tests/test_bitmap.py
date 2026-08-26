from defxlab.bitmap import (
    bit_initialized,
    bitmap_from_initialized_ticks,
    compressed_tick,
    next_initialized_tick_within_one_word,
    position_at_tick,
)


def test_position_of_usdc_weth_current_word() -> None:
    # tick 198230 is a spacing-10 multiple near the live pool's tick.
    word, bit = position_at_tick(198230, 10)
    assert compressed_tick(198230, 10) == 19823
    assert word == 77
    assert bit == 111


def test_flip_and_next_lte_finds_the_bit() -> None:
    spacing = 10
    ticks = [0, 60, -80]
    bm = bitmap_from_initialized_ticks(ticks, spacing)
    for t in ticks:
        assert bit_initialized(bm, t, spacing)
    nxt, init = next_initialized_tick_within_one_word(bm, 70, spacing, lte=True)
    assert init is True
    assert nxt == 60
    nxt0, init0 = next_initialized_tick_within_one_word(bm, 0, spacing, lte=True)
    assert init0 is True
    assert nxt0 == 0


def test_empty_word_returns_uninitialized_edge() -> None:
    nxt, init = next_initialized_tick_within_one_word({}, 50, 10, lte=True)
    assert init is False
    # compressed 5, bit 5 → edge at compressed 0
    assert nxt == 0
