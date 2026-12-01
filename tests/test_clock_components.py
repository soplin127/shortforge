import random

import pytest

from core.timeline import TimeSpecError, parse_time_spec


def _parse(spec):
    return parse_time_spec(spec, 10_000, random.Random(0))


@pytest.mark.parametrize("spec", ["1:-30", "00:-05", "1:+30", "1:2:-3"])
def test_signed_component_is_rejected(spec):
    with pytest.raises(TimeSpecError):
        _parse(spec)


@pytest.mark.parametrize("spec", ["0:90", "1:60.5", "1:75:00", "0:0:60"])
def test_minutes_or_seconds_of_sixty_and_more_are_rejected(spec):
    with pytest.raises(TimeSpecError):
        _parse(spec)


@pytest.mark.parametrize("spec, expected", [
    ("1:30", 90.0), ("90:00", 5400.0), ("0:59.5", 59.5), ("1:02:03", 3723.0),
])
def test_valid_clock_times_still_parse(spec, expected):
    assert _parse(spec) == expected
