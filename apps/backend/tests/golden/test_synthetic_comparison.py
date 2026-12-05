from dataclasses import replace
from datetime import UTC, datetime, timedelta, timezone
from decimal import Decimal, localcontext
from fractions import Fraction

import pytest
from synthetic_comparison import ComparisonKind, Tolerances, Vector, compare

BASE = Vector(
    Decimal(0),
    datetime(2000, 1, 1, tzinfo=UTC),
    "test-target",
    "test-centre",
    "test-frame",
    "TT",
    "synthetic-geometric-v1",
)


@pytest.mark.parametrize(
    "a,b,kind,passed,arc",
    [
        ("359.9995", "0.0005", ComparisonKind.UNDERLYING, True, "0.001"),
        ("-720.005", "720.005", ComparisonKind.INDEPENDENT, True, "0.01"),
        (
            "0",
            "0.001000000000000000000000000001",
            ComparisonKind.UNDERLYING,
            False,
            "0.001000000000000000000000000001",
        ),
        ("0", "0.010000000001", ComparisonKind.INDEPENDENT, False, "0.010000000001"),
        ("-360", "720", ComparisonKind.UNDERLYING, True, "0"),
        ("90", "270", ComparisonKind.INDEPENDENT, False, "180"),
    ],
)
def test_exact_circular_arc(a, b, kind, passed, arc):
    left, right = (
        replace(BASE, longitude=Decimal(a)),
        replace(BASE, longitude=Decimal(b)),
    )
    result = compare(left, right, kind)
    assert result.passed is passed and result.difference_deg == Fraction(arc)
    with localcontext() as context:
        context.prec = 2
        assert result == compare(right, left, kind) == compare(left, right, kind)


@pytest.mark.parametrize(
    "field", ["utc", "target", "centre", "frame", "time_scale", "convention"]
)
def test_reject_mismatch_and_missing(field):
    other = (
        BASE.utc + timedelta(microseconds=1) if field == "utc" else "private-test-value"
    )
    result = compare(BASE, replace(BASE, **{field: other}), ComparisonKind.INDEPENDENT)
    assert (result.passed, result.reason, result.field) == (
        False,
        "metadata_mismatch",
        field,
    )
    assert result.difference_deg is None and "private-test-value" not in repr(result)
    missing = replace(BASE, **{field: None})
    assert not compare(missing, missing, ComparisonKind.UNDERLYING).passed


@pytest.mark.parametrize(
    "stamp",
    [datetime(2000, 1, 1), datetime(2000, 1, 1, tzinfo=timezone(timedelta(hours=1)))],
)
def test_explicit_utc(stamp):
    assert (
        compare(BASE, replace(BASE, utc=stamp), ComparisonKind.UNDERLYING).reason
        == "explicit_utc_required"
    )


@pytest.mark.parametrize(
    "value",
    [
        Decimal("NaN"),
        Decimal("sNaN"),
        Decimal("Infinity"),
        Decimal("-Infinity"),
        0.01,
        True,
        None,
        "0",
    ],
)
def test_invalid_longitude(value):
    assert (
        compare(replace(BASE, longitude=value), BASE, ComparisonKind.UNDERLYING).reason
        == "invalid_longitude"
    )


def test_configured_limits():
    other = replace(BASE, longitude=Decimal("0.05"))
    limits = Tolerances(Decimal("0.05"), Decimal("0.049"))
    assert compare(BASE, other, ComparisonKind.UNDERLYING, limits).passed
    assert not compare(BASE, other, ComparisonKind.INDEPENDENT, limits).passed
    for invalid in (Decimal("-1"), Decimal("181"), Decimal("NaN")):
        assert (
            compare(BASE, BASE, ComparisonKind.UNDERLYING, Tolerances(invalid)).reason
            == "invalid_tolerance"
        )
