"""Book-backed duration and sidereal sign checks; no ephemeris or birth data."""

import pytest

from app.modules.astronomy.domain.angles import navamsa_sign
from app.modules.dasha.domain.vimshottari import antardasha_years, birth_balance


def test_venus_in_venus_duration():
    # Santhanam, BPHS vol. 2, ch. 51, PDF p. 128: three years, four months.
    first_lord, years = antardasha_years("Venus")[0]
    assert first_lord == "Venus"
    assert years * 12 == 40


def test_patel_navamsa_sign_table():
    # C. S. Patel, Navamsa in Astrology, printed p. 7 (PDF p. 11).
    # Four distinct column patterns repeat across the twelve natal signs.
    columns = (
        (1, 2, 3, 4, 5, 6, 7, 8, 9),
        (10, 11, 12, 1, 2, 3, 4, 5, 6),
        (7, 8, 9, 10, 11, 12, 1, 2, 3),
        (4, 5, 6, 7, 8, 9, 10, 11, 12),
    )
    # ASTRO assigns the shared endpoint to the interval beginning there.
    for sign in range(12):
        for division, expected in enumerate(columns[sign % 4]):
            start = (sign * 30 * 60 + division * 200) * 60_000
            for longitude in (start, start + 6_000_000, start + 11_999_999):
                assert navamsa_sign(longitude) == expected, (sign, division, longitude)
    assert navamsa_sign(360 * 3_600_000) == 1


def test_bphs_moola_ketu_birth_balance():
    # Santhanam, BPHS vol. 2, ch. 46, printed pp. 510-513 (PDF pp. 20-23).
    # Sagittarius 13 degrees exactly; table and prose give 0y 2m 3d.
    sidereal_moon_mas = (240 + 13) * 3_600_000
    lord, balance_years = birth_balance(sidereal_moon_mas)
    assert lord == "Ketu"
    assert balance_years * 360 == 2 * 30 + 3


def test_sagittarius_ketu_to_venus_boundary():
    boundary_mas = (240 + 13) * 3_600_000 + 20 * 60_000

    # BPHS vol. 2, ch. 46, PDF p. 21: Dhanu at 13°20′, Venus, 20y 0m 0d.
    assert birth_balance(boundary_mas) == ("Venus", 20)

    # ASTRO's half-open intervals: one mas remains of Ketu's 48,000,000 mas.
    lord, remaining_years = birth_balance(boundary_mas - 1)
    assert lord == "Ketu"
    assert remaining_years * 48_000_000 == 7


def test_bphs_sagittarius_venus_birth_balance():
    # BPHS vol. 2, ch. 46, PDF p. 21: Dhanu 13°40′, Venus, 19y 6m 0d.
    longitude_mas = (240 + 13) * 3_600_000 + 40 * 60_000
    lord, years = birth_balance(longitude_mas)
    assert lord == "Venus"
    assert years * 12 == 19 * 12 + 6


def test_bphs_sagittarius_sun_birth_balance():
    # BPHS vol. 2, ch. 46, PDF p. 22: Dhanu 27°00′, Sun, 5y 10m 6d.
    longitude_mas = (240 + 27) * 3_600_000
    lord, years = birth_balance(longitude_mas)
    assert lord == "Sun"
    assert years * 360 == 5 * 360 + 10 * 30 + 6


def test_bphs_sagittarius_capricorn_shared_birth_balance():
    # BPHS vol. 2, ch. 46: Dhanu 30° (PDF p. 22) and Makara 0° (p. 21).
    lord, years = birth_balance(270 * 3_600_000)
    assert lord == "Sun"
    assert years * 12 == 4 * 12 + 6


def test_bphs_pisces_aries_birth_balance_wraparound():
    # BPHS vol. 2, ch. 46: Mina ends with Mercury 0y (PDF p. 22);
    # Mesha starts with Ketu 7y (PDF p. 21). ASTRO uses [0°, 360°).
    full_circle_mas = 360 * 3_600_000
    assert birth_balance(0) == ("Ketu", 7)
    assert birth_balance(full_circle_mas) == ("Ketu", 7)

    # Engineering boundary check one mas before wraparound.
    lord, years = birth_balance(full_circle_mas - 1)
    assert lord == "Mercury"
    assert years * 48_000_000 == 17


# Santhanam BPHS vol. 2, ch. 46, printed p. 508 (PDF p. 18), in zodiac order.
@pytest.mark.parametrize("cycle_start_deg", [0, 120, 240])
@pytest.mark.parametrize(
    ("offset_arcmin", "lord", "years"),
    [
        (0, "Ketu", 7),        # Aswini, Makha, Moola
        (800, "Venus", 20),    # Bharani, Poorvaphalguni, Poorvashada
        (1600, "Sun", 6),      # Krittika, Uttarphalguni, Uttarashada
        (2400, "Moon", 10),    # Rohini, Hasta, Sravana
        (3200, "Mars", 7),     # Mrigasira, Chitra, Dhanista
        (4000, "Rahu", 18),    # Aridra, Swati, Satabhisa
        (4800, "Jupiter", 16), # Punarvasu, Visakha, Poorvabhadra
        (5600, "Saturn", 19),  # Pushyami, Anuradha, Uttarabhadra
        (6400, "Mercury", 17), # Aslesha, Jyeshtha, Revti
    ],
)
def test_bphs_balance_at_nakshatra_start(cycle_start_deg, offset_arcmin, lord, years):
    longitude_mas = (cycle_start_deg * 60 + offset_arcmin) * 60_000
    assert birth_balance(longitude_mas) == (lord, years)
