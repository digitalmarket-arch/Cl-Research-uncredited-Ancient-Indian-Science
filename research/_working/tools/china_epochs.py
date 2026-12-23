# Epoch numbers of old Chinese calendars as remainder problems, checked with exact fractions,
# and compared with the real sky (PyMeeus: winter solstice and new moon near it).
from fractions import Fraction as F
from math import gcd, floor
from pymeeus.Sun import Sun
from pymeeus.Moon import Moon
from pymeeus.Epoch import Epoch

def real_solstice(year):            # December solstice, Terrestrial Time -> UT approx; returns JD (UT)
    e = Sun.get_equinox_solstice(year, target="winter")
    jde = e.jde()
    # Delta T for 200-800 CE (Espenak-Meeus polynomial for 500..1600 and -500..500)
    y = year + 0.95
    if y >= 500:
        u = (y-1000)/100.0
        dt = 1574.2-556.01*u+71.23472*u**2+0.319781*u**3-0.8503463*u**4-0.005050998*u**5+0.0083572073*u**6
    else:
        u = y/100.0
        dt = 10583.6-1014.41*u+33.78311*u**2-5.952053*u**3-0.1798452*u**4+0.022174192*u**5+0.0090316521*u**6
    return jde - dt/86400.0, dt
def last_new_moon(jd_ut, dt):
    k = Epoch(jd_ut - 20)
    best = None
    for off in (-45, -30, -15, 0, 15):
        m = Moon.moon_phase(Epoch(jd_ut+off), target="new").jde() - dt/86400.0
        if m <= jd_ut+0.6 and (best is None or m > best): best = m
    return best
def cyc(jd_ut, lon_deg):            # position in the 60-day cycle, 0 = midnight at the start of a jiazi day, local time
    loc = jd_ut + lon_deg/360.0 + 0.5   # days counted from midnight
    return (loc - 11) % 60, loc
def show(name, Y, yn, yd, mn, md, year_ce, lon, year_idx):
    Yr, M = F(yn, yd), F(mn, md)
    days = Yr*Y
    d60 = days - 60*floor(days/60)
    mon = days/M; age = (mon - floor(mon))*M
    jd, dt = real_solstice(year_ce-1)
    c, loc = cyc(jd, lon)
    nm = last_new_moon(jd, dt)
    print(f"{name}: epoch {Y} years; year in 60-cycle {Y%60} (expected {year_idx})")
    print(f"   by the calendar: solstice at {float(d60):.4f} in the day cycle, moon's age {float(age):.3f} d")
    print(f"   real sky ({year_ce-1} Dec): solstice at {c:.4f}, moon's age {jd-nm:.3f} d; calendar minus sky {((float(d60)-c+30)%60-30)*24:+.1f} h, {((float(age)-(jd-nm)+14.77)%29.53-14.77)*24:+.1f} h")
    # the remainder problem for the solstice:  r*y = S (mod 60*yd)
    r = yn % (60*yd); m = 60*yd; g = gcd(r, m); S = (r*Y) % m
    print(f"   {r} y = {S} (mod {m}); gcd {g}; full period {m//g} years; {Y} is the least positive solution: {Y < m//g}")

# year index in the 60-cycle: 甲子 = 0; CE year y has index (y-4) % 60
idx = lambda y: (y-4) % 60
show("Zu Chongzhi, 大明曆 (made 462, counted to 463)", 51939, 365*39491+9589, 39491, 116321, 3939, 463, 118.8, idx(463))
show("Li Chunfeng, 麟德曆 (664)", 269880, 489428, 1340, 39571, 1340, 664, 108.9, idx(664))
show("Yixing, 大衍曆 (724)", 96961740, 1110343, 3040, 89773, 3040, 724, 108.9, idx(724))
# Yang Wei 237: 4046 years inclusive count (算上) -> 4045 elapsed; year 365+455/1843, month 134630/4559
show("Yang Wei, 景初曆 (237), 算上 -> 4045", 4045, 365*1843+455, 1843, 134630, 4559, 237, 112.5, idx(237))
