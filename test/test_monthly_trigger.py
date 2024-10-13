from tasksch.triggers.const import months as mth
from tasksch.triggers.monthly import MonthlyTrigger


class MockIMonthlyTrigger:
    MonthsOfYear: int = 0
    DaysOfMonth: int = 0


def test_monthly_trigger_setting_months():
    trigger = MonthlyTrigger(MockIMonthlyTrigger())

    assert trigger.months_of_year == 0
    assert trigger.january is False
    assert trigger.february is False
    assert trigger.march is False

    trigger.january = True
    trigger.february = True
    assert trigger.months_of_year == mth.JAN | mth.FEB
    assert trigger.months_of_year == 3
    assert trigger.january is True
    assert trigger.february is True
    assert trigger.march is False

    trigger.february = False
    assert trigger.months_of_year == mth.JAN
    assert trigger.months_of_year == 1
    assert trigger.january is True
    assert trigger.february is False
    assert trigger.march is False


def test_monthly_trigger_setting_days():
    trigger = MonthlyTrigger(MockIMonthlyTrigger())

    assert trigger.days_of_month == 0

    trigger.add_days(1, 2, 3)
    assert trigger.day_selected(1) is True
    assert trigger.day_selected(2) is True
    assert trigger.day_selected(3) is True
    assert trigger.day_selected(4) is False

    trigger.add_days(10, 20)
    assert trigger.day_selected(1) is True
    assert trigger.day_selected(2) is True
    assert trigger.day_selected(3) is True
    assert trigger.day_selected(4) is False
    assert trigger.day_selected(10) is True
    assert trigger.day_selected(20) is True

    trigger.remove_days(2, 3)
    assert trigger.day_selected(1) is True
    assert trigger.day_selected(2) is False
    assert trigger.day_selected(3) is False
    assert trigger.day_selected(10) is True
    assert trigger.day_selected(20) is True
