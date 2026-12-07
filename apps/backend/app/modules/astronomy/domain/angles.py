"""Plan FR-03.15 / M06. Segment numbers are one-based."""

from decimal import Decimal

FULL_CIRCLE_MAS = 1_296_000_000
SIGN_MAS = 108_000_000
NAKSHATRA_MAS = 48_000_000
PADA_MAS = 12_000_000


def normalize(mas: int) -> int:
    if type(mas) is not int:
        raise TypeError("Longitude must be integer milli-arc-seconds")
    return mas % FULL_CIRCLE_MAS


def degrees_to_mas(degrees: Decimal) -> int:
    if not isinstance(degrees, Decimal) or not degrees.is_finite():
        raise ValueError("Expected finite Decimal degrees")
    numerator, denominator = degrees.as_integer_ratio()
    magnitude, remainder = divmod(abs(numerator) * 3_600_000, denominator)
    if remainder * 2 >= denominator:
        magnitude += 1
    return normalize(-magnitude if numerator < 0 else magnitude)


def segments(mas: int) -> tuple[int, int, int]:
    longitude = normalize(mas)
    return (
        longitude // SIGN_MAS + 1,
        longitude // NAKSHATRA_MAS + 1,
        longitude % NAKSHATRA_MAS // PADA_MAS + 1,
    )


def sign_dms(mas: int) -> str:
    seconds = normalize(mas) % SIGN_MAS // 1000
    degrees, seconds = divmod(seconds, 3600)
    minutes, seconds = divmod(seconds, 60)
    return f"{degrees:02d}°{minutes:02d}′{seconds:02d}″"


def navamsa_sign(sidereal_mas: int) -> int:
    """BR-07.2: one-based D9 sign for an integer sidereal longitude."""
    return normalize(sidereal_mas) // (SIGN_MAS // 9) % 12 + 1
