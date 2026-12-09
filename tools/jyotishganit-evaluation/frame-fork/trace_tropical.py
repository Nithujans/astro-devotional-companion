"""Trace moon_before using one TT and one rotation for all six vectors."""
import json
from datetime import datetime
from math import atan2, degrees

from replay import BASE, baseline, digest


def arcsec(a, b):
    return ((a - b + 180) % 360 - 180) * 3600


def trace():
    cases = BASE / "cases.json"
    expected_hash = "1dd4d7225d027cc74784e190c211064a4e2a4f57b64eb804bcf86ab70d47dd21"
    assert digest(cases) == expected_hash
    case = next(c for c in json.loads(cases.read_bytes()) if c["id"] == "moon_before")
    ref = case["expected_true_citra"]
    core = baseline.configure_candidate()
    swe = baseline.configure_reference()
    from skyfield.framelib import ecliptic_frame

    tt = ref["jd_tt"]
    t = core.get_timescale().tt_jd(tt)
    rotation = ecliptic_frame.rotation_at(t)

    def longitude(vector):
        x, y, _ = rotation @ vector
        return degrees(atan2(y, x)) % 360

    eph = core.get_ephemeris()
    earth, moon = eph["earth"], eph["moon"]
    observer = earth.at(t)
    observed = observer.observe(moon)
    sky = [longitude((moon - earth).at(t).xyz.au), longitude(observed.xyz.au),
           longitude(observed.apparent().xyz.au)]
    base_flags = swe.FLG_MOSEPH | swe.FLG_ICRS | swe.FLG_J2000 | swe.FLG_EQUATORIAL | swe.FLG_XYZ
    reference = []
    for extra in (swe.FLG_TRUEPOS, swe.FLG_NOABERR | swe.FLG_NOGDEFL, 0):
        flags = base_flags | extra
        vector, returned, warning = swe.calc(tt, swe.MOON, flags)
        assert not warning and returned & flags == flags, (warning, returned, flags)
        print("Swiss flags requested/returned:", flags, returned)
        reference.append(longitude(vector[:3]))

    for label, r, f in zip(("geometric", "astrometric", "apparent"), reference, sky):
        print(label, "reference/fork deg:", r, f, "gap arcsec:", arcsec(f, r))
    for label, i, j in (("light-time", 0, 1), ("subsequent apparent", 1, 2), ("combined", 0, 2)):
        r, f = arcsec(reference[j], reference[i]), arcsec(sky[j], sky[i])
        print(label, "reference/fork shifts and difference (arcsec):", r, f, f-r)

    original_time = core.skyfield_time_from_datetime(datetime.fromisoformat(case["local"]), case["offset_hours"])
    original_fork = core.get_ecliptic_longitude(earth.at(original_time).observe(moon).apparent())
    original_ref, returned, warning = swe.calc_ut(ref["jd_ut1"], swe.MOON, swe.FLG_MOSEPH)
    assert not warning and returned & swe.FLG_MOSEPH
    native_tt, returned, warning = swe.calc(tt, swe.MOON, swe.FLG_MOSEPH)
    assert not warning and returned & swe.FLG_MOSEPH
    original_gap = arcsec(original_fork, original_ref[0])
    print("Original minus common apparent gap:", original_gap - arcsec(sky[2], reference[2]))
    print("Fork original time minus shared TT (s):", (original_time - t) * 86400)
    print("Fork original minus shared-TT longitude:", arcsec(original_fork, sky[2]))
    print("Reference native UT minus native TT:", arcsec(original_ref[0], native_tt[0]))
    print("Reference native TT minus common-frame TT:", arcsec(native_tt[0], reference[2]))
    assert abs(original_gap - (-1.092772104153)) < 1e-8
    assert digest(cases) == expected_hash


if __name__ == "__main__":
    trace()
