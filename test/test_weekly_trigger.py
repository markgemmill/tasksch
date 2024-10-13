from tasksch.triggers.weekly import WeeklyTrigger
from tasksch.triggers.const import days as dy


class MockIWeeklyTrigger:
    DaysOfWeek: int = 0


def test_weekly_trigger():
    trigger = WeeklyTrigger(MockIWeeklyTrigger())

    assert trigger.days_of_week == 0
    assert trigger.monday is False
    assert trigger.tuesday is False
    assert trigger.wednesday is False
    assert trigger.thursday is False
    assert trigger.friday is False
    assert trigger.saturday is False
    assert trigger.sunday is False

    trigger.monday = True
    trigger.tuesday = True
    assert trigger.days_of_week == dy.MON | dy.TUE
    assert trigger.days_of_week == 6
    assert trigger.monday is True
    assert trigger.tuesday is True
    assert trigger.wednesday is False

    trigger.tuesday = False
    assert trigger.days_of_week == dy.MON
    assert trigger.days_of_week == 2
    assert trigger.monday is True
    assert trigger.tuesday is False
    assert trigger.wednesday is False
