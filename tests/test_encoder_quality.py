import pytest

from core.encoders import video_codec_args


def _value(args, flag):
    return int(args[args.index(flag) + 1])


@pytest.mark.parametrize("crf", [0, 23, 50, 51])
def test_amf_p_frame_qp_stays_in_range(crf):
    args = video_codec_args("amf", crf, "veryfast", False)
    assert 0 <= _value(args, "-qp_p") <= 51


def test_amf_keeps_p_frame_offset_below_the_limit():
    assert _value(video_codec_args("amf", 23, "veryfast", False), "-qp_p") == 25


@pytest.mark.parametrize("crf, expected", [(0, 1), (1, 1), (23, 23), (51, 51)])
def test_qsv_global_quality_is_at_least_one(crf, expected):
    assert _value(video_codec_args("qsv", crf, "veryfast", False), "-global_quality") == expected
