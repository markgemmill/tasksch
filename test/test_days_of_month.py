from tasksch.triggers.const import days as d


def test_days_of_month_bit_mask_usage():
    assert d.DAY_1 == 1
    assert d.DAY_1 | d.DAY_1 == 1
    assert d.DAY_1 | d.DAY_2 == 3

    mask = d.DAY_1 | d.DAY_10 | d.DAY_20

    assert bool(d.DAY_1 & mask)
    assert bool(d.DAY_2 & mask) is False
    assert bool(d.DAY_3 & mask) is False
    assert bool(d.DAY_10 & mask)
    assert bool(d.DAY_20 & mask)
