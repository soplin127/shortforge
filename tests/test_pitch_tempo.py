import math

import pytest

from core.config import ConfigError, Range, UniqSettings
from features.uniq import UniqParams, atempo_chain, source_audio_filters


@pytest.mark.parametrize("pct", [Range(-100.0, -100.0), Range(-60.0, 0.0), Range(0.0, 75.0)])
def test_pitch_pct_outside_limits_is_rejected(pct):
    with pytest.raises(ConfigError, match="pitch_pct"):
        UniqSettings(pitch_pct=pct)


def test_pitch_pct_at_limits_is_accepted():
    assert UniqSettings(pitch_pct=Range(-50.0, 50.0)).pitch_pct.max == 50.0


def _factors(filters):
    return [float(f.split("=", 1)[1]) for f in filters if f.startswith("atempo=")]


@pytest.mark.parametrize("tempo", [0.3667, 0.5, 0.97, 1.03, 2.0, 3.9])
def test_atempo_chain_factors_are_in_range_and_multiply_to_tempo(tempo):
    factors = _factors(atempo_chain(tempo))
    assert all(0.5 <= f <= 2.0 for f in factors)
    assert math.isclose(math.prod(factors), tempo, rel_tol=1e-5)


def test_neutral_tempo_adds_no_filter():
    assert atempo_chain(1.0) == []


def test_large_pitch_shift_with_slow_speed_stays_valid():
    filters = source_audio_filters(UniqParams(pitch=1.5, speed=0.55), 5.0)
    assert all(0.5 <= f <= 2.0 for f in _factors(filters))
