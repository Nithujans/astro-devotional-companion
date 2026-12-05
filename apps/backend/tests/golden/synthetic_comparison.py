"""Synthetic D.5 longitude comparisons, independent of providers and display rounding."""

from dataclasses import dataclass
from datetime import datetime, timedelta
from decimal import Decimal
from enum import Enum
from fractions import Fraction


class ComparisonKind(Enum):
    UNDERLYING = "underlying"
    INDEPENDENT = "independent"


@dataclass(frozen=True)
class Tolerances:
    underlying: Decimal = Decimal("0.001")
    independent: Decimal = Decimal("0.01")


@dataclass(frozen=True)
class Vector:
    longitude: Decimal
    utc: datetime
    target: str
    centre: str
    frame: str
    time_scale: str
    convention: str  # Explicit identifier for the complete, versioned convention set.


@dataclass(frozen=True)
class Result:
    passed: bool
    reason: str
    field: str | None = None
    difference_deg: Fraction | None = None
    tolerance_deg: Fraction | None = None


def finite_decimal(value: object) -> bool:
    return isinstance(value, Decimal) and value.is_finite()


def compare(
    left: Vector,
    right: Vector,
    kind: ComparisonKind,
    tolerances: Tolerances = Tolerances(),
) -> Result:
    if not isinstance(kind, ComparisonKind):
        return Result(False, "invalid_comparison_kind")
    limit = (
        tolerances.underlying
        if kind is ComparisonKind.UNDERLYING
        else tolerances.independent
    )
    if not finite_decimal(limit) or not 0 <= limit <= 180:
        return Result(False, "invalid_tolerance")
    for vector in (left, right):
        if not isinstance(vector.utc, datetime) or vector.utc.utcoffset() != timedelta(
            0
        ):
            return Result(False, "explicit_utc_required", "utc")
        for field in ("target", "centre", "frame", "time_scale", "convention"):
            value = getattr(vector, field)
            if not isinstance(value, str) or not value.strip():
                return Result(False, "metadata_required", field)
        if not finite_decimal(vector.longitude):
            return Result(False, "invalid_longitude", "longitude")
    for field in ("utc", "target", "centre", "frame", "time_scale", "convention"):
        if getattr(left, field) != getattr(right, field):
            return Result(False, "metadata_mismatch", field)

    # Fractions preserve every submitted decimal digit regardless of Decimal context.
    a = Fraction(left.longitude) % 360
    b = Fraction(right.longitude) % 360
    arc = abs(a - b)
    difference = min(arc, 360 - arc)
    passed = difference <= Fraction(limit)
    return Result(
        passed,
        "within_tolerance" if passed else "outside_tolerance",
        difference_deg=difference,
        tolerance_deg=Fraction(limit),
    )
