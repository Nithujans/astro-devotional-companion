import json
from datetime import date
from decimal import Decimal
from fractions import Fraction
from pathlib import Path

import pytest

from app.modules.astronomy.domain.angles import (
    FULL_CIRCLE_MAS,
    NAKSHATRA_MAS,
    PADA_MAS,
    SIGN_MAS,
    degrees_to_mas,
    normalize,
    segments,
    sign_dms,
)
from app.modules.dasha.domain.vimshottari import (
    PERIODS,
    antardasha_years,
    birth_balance,
    subsequent_ends,
)


def test_every_segment_boundary():
    for pada_index in range(108):
        start = pada_index * PADA_MAS
        for delta in (-1, 0, 1):
            expected = (pada_index - (delta < 0)) % 108
            assert segments(start + delta) == (
                expected // 9 + 1,
                expected // 4 + 1,
                expected % 4 + 1,
            )
            assert segments(start + delta + FULL_CIRCLE_MAS) == segments(start + delta)


def test_decimal_and_display():
    assert normalize(-1) == FULL_CIRCLE_MAS - 1
    assert degrees_to_mas(Decimal("0.00000125")) == 5
    assert degrees_to_mas(Decimal("-0.00000125")) == FULL_CIRCLE_MAS - 5
    assert segments(degrees_to_mas(Decimal("13.333"))) == (1, 1, 4)
    assert segments(degrees_to_mas(Decimal("359.999"))) == (12, 27, 4)
    assert sign_dms(SIGN_MAS - 100) == "29°59′59″"
    for value in ("NaN", "Infinity", "-Infinity"):
        with pytest.raises(ValueError):
            degrees_to_mas(Decimal(value))
    with pytest.raises(TypeError):
        normalize(True)


def test_synthetic_periods():
    assert sum(years for _, years in PERIODS) == 120
    for index, (lord, years) in enumerate(PERIODS):
        assert birth_balance(index * NAKSHATRA_MAS) == (lord, years)
        parts = antardasha_years(lord)
        assert parts[0] == (lord, Fraction(years * years, 120))
        assert len(parts) == 9 and sum(duration for _, duration in parts) == years
    assert subsequent_ends("Ketu", date(2000, 1, 1))[0] == ("Venus", date(2020, 1, 1))
    with pytest.raises(ValueError):
        subsequent_ends("Jupiter", date(2000, 2, 29))


def test_plan_dasha_known_inputs():
    case = json.loads(
        Path(__file__).with_name("cases.json").read_text(encoding="utf-8")
    )
    assert segments(case["birth_moon_mas"]) == tuple(case["segments"])
    assert birth_balance(case["birth_moon_mas"]) == (
        case["lord"],
        Fraction(case["remaining_arcseconds"] * 16, case["nakshatra_arcseconds"]),
    )
    ends = subsequent_ends(case["lord"], date.fromisoformat(case["first_end"]))
    assert [end.isoformat() for _, end in ends] == case["subsequent_ends"]
