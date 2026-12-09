"""Decompose the moon_before longitude gap without regenerating expectations."""
import json
from datetime import datetime

from replay import BASE, baseline, digest


def compare():
    fixtures = BASE / "cases.json"
    fingerprint = digest(fixtures)
    assert fingerprint == "1dd4d7225d027cc74784e190c211064a4e2a4f57b64eb804bcf86ab70d47dd21"
    case = next(c for c in json.loads(fixtures.read_bytes()) if c["id"] == "moon_before")
    ref = case["expected_true_citra"]
    # The fork reuses this unchanged core for both of its longitude components.
    core = baseline.configure_candidate()
    time = core.skyfield_time_from_datetime(datetime.fromisoformat(case["local"]), case["offset_hours"])
    assert time.utc_datetime() == datetime.fromisoformat(case["utc"])
    eph = core.get_ephemeris()
    moon = eph["earth"].at(time).observe(eph["moon"]).apparent()
    tropical = float(core.get_ecliptic_longitude(moon))
    correction = float(core.calculate_ayanamsa(time))
    sidereal = (tropical - correction) % 360
    assert abs(sidereal - 293.3238264740316) < 1e-12

    swe = baseline.configure_reference()
    swe.set_sid_mode(swe.SIDM_TRUE_CITRA)
    ut1 = ref["jd_ut1"]
    position, flags, warning = swe.calc_ut(ut1, swe.MOON, swe.FLG_MOSEPH)
    assert not warning and flags & swe.FLG_MOSEPH
    reference_tropical = position[0]
    result = swe.get_ayanamsa_ex_ut(ut1, swe.FLG_MOSEPH)
    print("Reference apparent ayanamsa API result:", result)
    reference_correction = result[1]
    reference_sidereal = ref["planets"]["Moon"]
    delta_t = (tropical - reference_tropical) * 3600
    delta_c = (correction - reference_correction) * 3600
    total = (sidereal - reference_sidereal) * 3600
    residual = total - (delta_t - delta_c)
    print("UTC:", case["utc"], "reference UT1 JD:", ut1)
    print("Reference / fork tropical:", reference_tropical, tropical)
    print("Reference / fork correction:", reference_correction, correction)
    print("Reference / fork sidereal:", reference_sidereal, sidereal)
    print("Arcseconds: tropical contribution, correction contribution, total, residual")
    print(delta_t, -delta_c, total, residual)
    assert digest(fixtures) == fingerprint


if __name__ == "__main__":
    compare()

