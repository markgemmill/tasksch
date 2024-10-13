import pytest
from tasksch.duration import Duration

# fmt: off
test_parameters = [
    (   1,    0,    0,     0,     0,  0, "P1YT",    "1 year"),
    (   5,    0,    0,     0,     0,  0, "P5YT",    "5 years"),
    (   0,    1,    0,     0,     0,  0, "P1MT",    "1 month"),
    (   0,    5,    0,     0,     0,  0, "P5MT",    "5 months"),
    (   0,    0,    1,     0,     0,  0, "P1DT",    "1 day"),
    (   0,    0,    5,     0,     0,  0, "P5DT",    "5 days"),
    (   0,    0,    0,     1,     0,  0, "PT1H",    "1 hour"),
    (   0,    0,    0,     5,     0,  0, "PT5H",    "5 hours"),
    (   0,    0,    0,     0,     1,  0, "PT1M",    "1 minute"),
    (   0,    0,    0,     0,     5,  0, "PT5M",    "5 minutes"),
    (   0,    0,    0,     0,     0,  1, "PT1S",    "1 second"),
    (   0,    0,    0,     0,     0,  5, "PT5S",    "5 seconds"),
    (   0,    0,    0,     1,    30,  0, "PT1H30M", "1 hour 30 minutes"),
    (   0,    0,    3,    12,     0,  0, "P3DT12H", "3 days 12 hours"),
    (None, None, None,  None,  None,  0, "PT0S",    "indefinitely"),
]
# fmt: on


@pytest.mark.parametrize(
    "years,months,days,hours,minutes,seconds,notation,view", test_parameters
)
def test_duration(years, months, days, hours, minutes, seconds, notation, view):
    # initialize
    duration = Duration(years, months, days, hours, minutes, seconds)
    assert duration.to_notation() == notation
    assert str(duration) == view


@pytest.mark.parametrize(
    "years,months,days,hours,minutes,seconds,notation,view", test_parameters
)
def test_duration_from_notation(
    years, months, days, hours, minutes, seconds, notation, view
):
    # initialize
    duration = Duration.from_notation(notation)
    assert duration.to_notation() == notation
    assert str(duration) == view
