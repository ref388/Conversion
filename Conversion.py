import streamlit as st
from decimal import Decimal
import math

# ─────────────────────────────────────────────
#  UNIT DEFINITIONS
#  Each entry: "Display name": conversion_factor_to_SI_base
#  Special units (°C, °F, pH, dB, etc.) are handled separately.
# ─────────────────────────────────────────────

UNITS = {

    # ════════════════════════════════════════
    #  GENERAL / UNIVERSAL
    # ════════════════════════════════════════

    "Mass": {
        "base": "kg",
        "units": {
            "Yottagram (Yg)":       1e21,
            "Zettagram (Zg)":       1e18,
            "Exagram (Eg)":         1e15,
            "Petagram (Pg)":        1e12,
            "Teragram (Tg)":        1e9,
            "Gigagram (Gg)":        1e6,
            "Megagram / tonne (t)": 1e3,
            "Kilogram (kg)":        1.0,
            "Hectogram (hg)":       0.1,
            "Decagram (dag)":       0.01,
            "Gram (g)":             1e-3,
            "Decigram (dg)":        1e-4,
            "Centigram (cg)":       1e-5,
            "Milligram (mg)":       1e-6,
            "Microgram (µg)":       1e-9,
            "Nanogram (ng)":        1e-12,
            "Picogram (pg)":        1e-15,
            "Femtogram (fg)":       1e-18,
            "Attogram (ag)":        1e-21,
            "Pound (lb)":           0.45359237,
            "Ounce (oz)":           0.028349523125,
            "Stone (st)":           6.35029318,
            "Short ton (US)":       907.18474,
            "Long ton (UK)":        1016.0469088,
            "Carat (ct)":           2e-4,
            "Grain (gr)":           6.479891e-5,
            "Dalton / u (Da)":      1.66053906660e-27,
            "Electron mass (mₑ)":   9.1093837015e-31,
            "Proton mass (mₚ)":     1.67262192369e-27,
            "Solar mass (M☉)":      1.989e30,
        }
    },

    "Length": {
        "base": "m",
        "units": {
            "Gigameter (Gm)":           1e9,
            "Megameter (Mm)":           1e6,
            "Kilometer (km)":           1e3,
            "Meter (m)":                1.0,
            "Decimeter (dm)":           0.1,
            "Centimeter (cm)":          0.01,
            "Millimeter (mm)":          1e-3,
            "Micrometer / micron (µm)": 1e-6,
            "Nanometer (nm)":           1e-9,
            "Picometer (pm)":           1e-12,
            "Femtometer / fermi (fm)":  1e-15,
            "Angstrom (Å)":             1e-10,
            "Inch (in)":                0.0254,
            "Foot (ft)":                0.3048,
            "Yard (yd)":                0.9144,
            "Mile (mi)":                1609.344,
            "Nautical mile (nmi)":      1852.0,
            "Astronomical unit (AU)":   1.495978707e11,
            "Light-year (ly)":          9.4607304725808e15,
            "Parsec (pc)":              3.085677581e16,
            "Kiloparsec (kpc)":         3.085677581e19,
            "Megaparsec (Mpc)":         3.085677581e22,
            "Bohr radius (a₀)":         5.29177210903e-11,
            "Planck length (lₚ)":       1.616255e-35,
        }
    },

    "Time": {
        "base": "s",
        "units": {
            "Year (Julian, yr)":    3.15576e7,
            "Year (tropical)":      3.155693e7,
            "Month (avg)":          2.628e6,
            "Week (wk)":            604800.0,
            "Day (d)":              86400.0,
            "Hour (h)":             3600.0,
            "Minute (min)":         60.0,
            "Second (s)":           1.0,
            "Millisecond (ms)":     1e-3,
            "Microsecond (µs)":     1e-6,
            "Nanosecond (ns)":      1e-9,
            "Picosecond (ps)":      1e-12,
            "Femtosecond (fs)":     1e-15,
            "Attosecond (as)":      1e-18,
            "Planck time (tₚ)":     5.391247e-44,
            "Fortnight":            1209600.0,
            "Shake (nuclear)":      1e-8,
            "Sidereal day":         86164.1,
        }
    },

    "Volume": {
        "base": "m³",
        "units": {
            "Cubic meter (m³)":         1.0,
            "Cubic decimeter (dm³)":    1e-3,
            "Liter (L)":                1e-3,
            "Deciliter (dL)":           1e-4,
            "Centiliter (cL)":          1e-5,
            "Milliliter (mL)":          1e-6,
            "Microliter (µL)":          1e-9,
            "Nanoliter (nL)":           1e-12,
            "Picoliter (pL)":           1e-15,
            "Cubic centimeter (cm³)":   1e-6,
            "Cubic millimeter (mm³)":   1e-9,
            "Cubic inch (in³)":         1.6387064e-5,
            "Cubic foot (ft³)":         0.028316846592,
            "Gallon (US, gal)":         3.785411784e-3,
            "Gallon (UK, gal)":         4.54609e-3,
            "Quart (US, qt)":           9.46352946e-4,
            "Pint (US, pt)":            4.73176473e-4,
            "Fluid ounce (US, fl oz)":  2.95735296e-5,
            "Fluid ounce (UK, fl oz)":  2.84130625e-5,
            "Tablespoon (US, tbsp)":    1.47868e-5,
            "Teaspoon (US, tsp)":       4.92892e-6,
            "Barrel (petroleum, bbl)":  0.158987295,
            "Cubic yard (yd³)":         0.764554858,
        }
    },

    "Area": {
        "base": "m²",
        "units": {
            "Square kilometer (km²)":   1e6,
            "Hectare (ha)":             1e4,
            "Are (a)":                  100.0,
            "Square meter (m²)":        1.0,
            "Square decimeter (dm²)":   0.01,
            "Square centimeter (cm²)":  1e-4,
            "Square millimeter (mm²)":  1e-6,
            "Square micrometer (µm²)":  1e-12,
            "Square nanometer (nm²)":   1e-18,
            "Square Angstrom (Å²)":     1e-20,
            "Square inch (in²)":        6.4516e-4,
            "Square foot (ft²)":        0.09290304,
            "Square yard (yd²)":        0.83612736,
            "Acre (ac)":                4046.8564224,
            "Square mile (mi²)":        2589988.110336,
            "Barn (b)":                 1e-28,
            "Megabarn (Mb)":            1e-22,
        }
    },

    "Speed / Velocity": {
        "base": "m/s",
        "units": {
            "Meter per second (m/s)":       1.0,
            "Kilometer per hour (km/h)":    1/3.6,
            "Mile per hour (mph)":          0.44704,
            "Foot per second (ft/s)":       0.3048,
            "Knot (kn)":                    0.514444,
            "Mach (at sea level, 20°C)":    343.0,
            "Speed of light (c)":           2.99792458e8,
            "Speed of sound in water":      1484.0,
            "Centimeter per second (cm/s)": 0.01,
        }
    },

    "Force": {
        "base": "N",
        "units": {
            "Newton (N)":               1.0,
            "Kilonewton (kN)":          1e3,
            "Meganewton (MN)":          1e6,
            "Millinewton (mN)":         1e-3,
            "Micronewton (µN)":         1e-6,
            "Dyne (dyn)":               1e-5,
            "Kilogram-force (kgf)":     9.80665,
            "Pound-force (lbf)":        4.4482216152605,
            "Ounce-force (ozf)":        0.278013851,
            "Poundal (pdl)":            0.138254954376,
            "Ton-force (metric, tf)":   9806.65,
        }
    },

    "Pressure": {
        "base": "Pa",
        "units": {
            "Yottapascal (YPa)":        1e24,
            "Gigapascal (GPa)":         1e9,
            "Megapascal (MPa)":         1e6,
            "Kilopascal (kPa)":         1e3,
            "Hectopascal (hPa)":        100.0,
            "Pascal (Pa)":              1.0,
            "Millipascal (mPa)":        1e-3,
            "Micropascal (µPa)":        1e-6,
            "Bar (bar)":                1e5,
            "Millibar (mbar)":          100.0,
            "Microbar (µbar)":          0.1,
            "Atmosphere (atm)":         101325.0,
            "Technical atmosphere (at)":98066.5,
            "Torr":                     133.322368421,
            "mmHg (0°C)":               133.322387415,
            "cmHg":                     1333.22387415,
            "inHg (0°C)":               3386.389,
            "mmH₂O (4°C)":              9.80638,
            "cmH₂O":                    98.0638,
            "inH₂O (4°C)":              249.08890,
            "Pound per sq. inch (psi)": 6894.757,
            "Pound per sq. foot (psf)": 47.88026,
            "Kilopound per sq. in (ksi)":6894757.0,
            "Barye (CGS)":              0.1,
            "Pieze (pz)":               1e3,
        }
    },

    "Energy / Work / Heat": {
        "base": "J",
        "units": {
            "Yottajoule (YJ)":              1e24,
            "Petajoule (PJ)":               1e15,
            "Terajoule (TJ)":               1e12,
            "Gigajoule (GJ)":               1e9,
            "Megajoule (MJ)":               1e6,
            "Kilojoule (kJ)":               1e3,
            "Joule (J)":                    1.0,
            "Millijoule (mJ)":              1e-3,
            "Microjoule (µJ)":              1e-6,
            "Nanojoule (nJ)":               1e-9,
            "Picojoule (pJ)":               1e-12,
            "Femtojoule (fJ)":              1e-15,
            "Electronvolt (eV)":            1.602176634e-19,
            "Kiloelectronvolt (keV)":       1.602176634e-16,
            "Megaelectronvolt (MeV)":       1.602176634e-13,
            "Gigaelectronvolt (GeV)":       1.602176634e-10,
            "Teraelectronvolt (TeV)":       1.602176634e-7,
            "Calorie (thermochemical, cal)":4.184,
            "Kilocalorie (kcal)":           4184.0,
            "Cal (food, kcal)":             4184.0,
            "British thermal unit (BTU)":   1055.05585262,
            "Therm (US)":                   1.05480400e8,
            "Watt-hour (Wh)":               3600.0,
            "Kilowatt-hour (kWh)":          3.6e6,
            "Megawatt-hour (MWh)":          3.6e9,
            "Erg (CGS)":                    1e-7,
            "Foot-pound (ft·lbf)":          1.3558179483314,
            "Inch-pound (in·lbf)":          0.1129848290276,
            "Hartree (Eₕ)":                 4.3597447222071e-18,
            "Rydberg (Ry)":                 2.1798723611035e-18,
            "Liter·atmosphere (L·atm)":     101.325,
            "Ton of TNT (tTNT)":            4.184e9,
        }
    },

    "Power": {
        "base": "W",
        "units": {
            "Terawatt (TW)":            1e12,
            "Gigawatt (GW)":            1e9,
            "Megawatt (MW)":            1e6,
            "Kilowatt (kW)":            1e3,
            "Watt (W)":                 1.0,
            "Milliwatt (mW)":           1e-3,
            "Microwatt (µW)":           1e-6,
            "Nanowatt (nW)":            1e-9,
            "Horsepower (mechanical)":  745.69987158227022,
            "Horsepower (metric)":      735.49875,
            "Horsepower (electrical)":  746.0,
            "BTU per hour (BTU/h)":     0.29307107,
            "Calorie per second (cal/s)":4.184,
            "Erg per second (erg/s)":   1e-7,
            "Foot-pound per second":    1.3558179483314,
            "Ton of refrigeration":     3516.8528420667,
        }
    },

    "Temperature": {
        "base": "K",
        "special": True,
        "units": {
            "Kelvin (K)":       "K",
            "Celsius (°C)":     "C",
            "Fahrenheit (°F)":  "F",
            "Rankine (°R)":     "R",
            "Réaumur (°Ré)":    "Re",
            "Delisle (°De)":    "De",
            "Newton (°N)":      "N_temp",
            "Rømer (°Rø)":      "Ro",
        }
    },

    "Angle": {
        "base": "rad",
        "units": {
            "Radian (rad)":         1.0,
            "Milliradian (mrad)":   1e-3,
            "Degree (°)":           math.pi/180,
            "Arcminute (′)":        math.pi/10800,
            "Arcsecond (″)":        math.pi/648000,
            "Milliarcsecond (mas)": math.pi/648000000,
            "Gradian / gon (gon)":  math.pi/200,
            "Turn / revolution":    2*math.pi,
            "Right angle":          math.pi/2,
        }
    },

    # ════════════════════════════════════════
    #  CHEMISTRY
    # ════════════════════════════════════════

    "Amount of substance": {
        "base": "mol",
        "units": {
            "Mole (mol)":           1.0,
            "Millimole (mmol)":     1e-3,
            "Micromole (µmol)":     1e-6,
            "Nanomole (nmol)":      1e-9,
            "Picomole (pmol)":      1e-12,
            "Femtomole (fmol)":     1e-15,
            "Kilomole (kmol)":      1e3,
            "Entities (molecules)": 1/6.02214076e23,
        }
    },

    "Concentration (molarity)": {
        "base": "mol/m³",
        "units": {
            "Molar (M = mol/L)":        1000.0,
            "Millimolar (mM)":          1.0,
            "Micromolar (µM)":          1e-3,
            "Nanomolar (nM)":           1e-6,
            "Picomolar (pM)":           1e-9,
            "Femtomolar (fM)":          1e-12,
            "Attomolar (aM)":           1e-15,
            "mol/m³":                   1.0,
            "mol/L":                    1000.0,
            "mmol/L":                   1.0,
            "µmol/L":                   1e-3,
            "nmol/L":                   1e-6,
            "mol/dL":                   10000.0,
            "mmol/dL":                  10.0,
            "µmol/dL":                  0.01,
            "µg/mL (if MW=1000 g/mol)": 1.0,
        }
    },

    "Molar mass": {
        "base": "kg/mol",
        "units": {
            "g/mol":        1e-3,
            "kg/mol":       1.0,
            "Da (Dalton)":  1.66053906660e-27,
            "kDa":          1.66053906660e-24,
            "MDa":          1.66053906660e-21,
            "lb/mol":       0.45359237,
        }
    },

    "Density": {
        "base": "kg/m³",
        "units": {
            "kg/m³":                1.0,
            "g/cm³ (= g/mL)":       1000.0,
            "g/L":                  1.0,
            "mg/mL":                1.0,
            "mg/L":                 1e-3,
            "µg/mL":                1e-3,
            "µg/L":                 1e-6,
            "ng/mL":                1e-6,
            "pg/mL":                1e-9,
            "kg/L":                 1000.0,
            "lb/ft³":               16.018463374,
            "lb/in³":               27679.9047102,
            "lb/gal (US)":          119.826427317,
            "oz/in³":               1729.99404,
            "oz/fl oz (US)":        958.611419,
        }
    },

    "Dynamic viscosity": {
        "base": "Pa·s",
        "units": {
            "Pascal·second (Pa·s)":     1.0,
            "Millipascal·second (mPa·s)":1e-3,
            "Micropascal·second (µPa·s)":1e-6,
            "Poise (P)":                0.1,
            "Centipoise (cP)":          1e-3,
            "Millipoise (mP)":          1e-4,
            "Pound/(ft·s) (lb/ft·s)":   1.4881639,
            "Pound/(ft·h)":             4.133789e-4,
            "Slug/(ft·s)":              47.88026,
        }
    },

    "Kinematic viscosity": {
        "base": "m²/s",
        "units": {
            "m²/s":             1.0,
            "cm²/s":            1e-4,
            "mm²/s":            1e-6,
            "Stokes (St)":      1e-4,
            "Centistokes (cSt)":1e-6,
            "ft²/s":            0.09290304,
            "in²/s":            6.4516e-4,
        }
    },

    "Surface tension": {
        "base": "N/m",
        "units": {
            "N/m":              1.0,
            "mN/m":             1e-3,
            "µN/m":             1e-6,
            "dyn/cm":           1e-3,
            "erg/cm²":          1e-3,
            "lbf/ft":           14.593903,
            "lbf/in":           175.126836,
        }
    },

    "Thermal conductivity": {
        "base": "W/(m·K)",
        "units": {
            "W/(m·K)":              1.0,
            "mW/(m·K)":             1e-3,
            "kW/(m·K)":             1e3,
            "cal/(s·cm·°C)":        418.4,
            "kcal/(h·m·°C)":        1.163,
            "BTU/(h·ft·°F)":        1.7307390,
            "BTU·in/(h·ft²·°F)":    0.14422314,
        }
    },

    "Specific heat capacity": {
        "base": "J/(kg·K)",
        "units": {
            "J/(kg·K)":             1.0,
            "kJ/(kg·K)":            1000.0,
            "cal/(g·°C)":           4184.0,
            "kcal/(kg·°C)":         4184.0,
            "BTU/(lb·°F)":          4186.8,
            "J/(mol·K)":            1.0,
        }
    },

    "Wavenumber": {
        "base": "1/m",
        "units": {
            "1/m (m⁻¹)":        1.0,
            "1/cm (cm⁻¹)":      100.0,
            "1/mm (mm⁻¹)":      1000.0,
            "Kayser (K)":       100.0,
            "1/nm (nm⁻¹)":      1e9,
            "1/µm (µm⁻¹)":      1e6,
        }
    },

    "Frequency": {
        "base": "Hz",
        "units": {
            "Terahertz (THz)":      1e12,
            "Gigahertz (GHz)":      1e9,
            "Megahertz (MHz)":      1e6,
            "Kilohertz (kHz)":      1e3,
            "Hertz (Hz)":           1.0,
            "Millihertz (mHz)":     1e-3,
            "Microhertz (µHz)":     1e-6,
            "Cycles per minute":    1/60,
            "Cycles per hour":      1/3600,
            "Radians per second":   1/(2*math.pi),
            "Revolutions per min (RPM)": 1/60,
        }
    },

    "Wavelength → Frequency (EM)": {
        "base": "Hz",
        "special": True,
        "units": {
            "Wavelength (nm)": "lambda_nm",
            "Wavelength (µm)": "lambda_um",
            "Wavelength (cm)": "lambda_cm",
            "Frequency (THz)": "freq_THz",
            "Frequency (GHz)": "freq_GHz",
            "Energy (eV)":     "energy_eV",
            "Wavenumber (cm⁻¹)": "wn_cm",
        }
    },

    # ════════════════════════════════════════
    #  PHYSICS
    # ════════════════════════════════════════

    "Electric charge": {
        "base": "C",
        "units": {
            "Coulomb (C)":              1.0,
            "Millicoulomb (mC)":        1e-3,
            "Microcoulomb (µC)":        1e-6,
            "Nanocoulomb (nC)":         1e-9,
            "Picocoulomb (pC)":         1e-12,
            "Faraday (F)":              96485.33212,
            "Ampere-hour (Ah)":         3600.0,
            "Milliampere-hour (mAh)":   3.6,
            "Elementary charge (e)":    1.602176634e-19,
            "Statcoulomb (statC)":      3.335640952e-10,
            "Abcoulomb (abC)":          10.0,
        }
    },

    "Electric potential": {
        "base": "V",
        "units": {
            "Kilovolt (kV)":        1e3,
            "Volt (V)":             1.0,
            "Millivolt (mV)":       1e-3,
            "Microvolt (µV)":       1e-6,
            "Nanovolt (nV)":        1e-9,
            "Statvolt":             299.792458,
            "Abvolt":               1e-8,
        }
    },

    "Electric current": {
        "base": "A",
        "units": {
            "Kiloampere (kA)":      1e3,
            "Ampere (A)":           1.0,
            "Milliampere (mA)":     1e-3,
            "Microampere (µA)":     1e-6,
            "Nanoampere (nA)":      1e-9,
            "Picoampere (pA)":      1e-12,
            "Statampere":           3.335641e-10,
            "Abampere (Bi)":        10.0,
        }
    },

    "Electrical resistance": {
        "base": "Ω",
        "units": {
            "Gigaohm (GΩ)":     1e9,
            "Megaohm (MΩ)":     1e6,
            "Kiloohm (kΩ)":     1e3,
            "Ohm (Ω)":          1.0,
            "Milliohm (mΩ)":    1e-3,
            "Microohm (µΩ)":    1e-6,
            "Statohm":          8.987552e11,
            "Abohm":            1e-9,
        }
    },

    "Capacitance": {
        "base": "F",
        "units": {
            "Farad (F)":            1.0,
            "Millifarad (mF)":      1e-3,
            "Microfarad (µF)":      1e-6,
            "Nanofarad (nF)":       1e-9,
            "Picofarad (pF)":       1e-12,
            "Femtofarad (fF)":      1e-15,
            "Statfarad":            1.11265e-12,
            "Abfarad":              1e9,
        }
    },

    "Inductance": {
        "base": "H",
        "units": {
            "Henry (H)":        1.0,
            "Millihenry (mH)":  1e-3,
            "Microhenry (µH)":  1e-6,
            "Nanohenry (nH)":   1e-9,
            "Picohenry (pH)":   1e-12,
            "Stathenry":        8.987552e11,
            "Abhenry":          1e-9,
        }
    },

    "Magnetic flux": {
        "base": "Wb",
        "units": {
            "Weber (Wb)":       1.0,
            "Milliweber (mWb)": 1e-3,
            "Microweber (µWb)": 1e-6,
            "Maxwell (Mx)":     1e-8,
            "Volt·second":      1.0,
        }
    },

    "Magnetic flux density": {
        "base": "T",
        "units": {
            "Tesla (T)":            1.0,
            "Millitesla (mT)":      1e-3,
            "Microtesla (µT)":      1e-6,
            "Nanotesla (nT)":       1e-9,
            "Gauss (G)":            1e-4,
            "Milligauss (mG)":      1e-7,
            "Gamma (γ)":            1e-9,
            "kOersted·(4π/10)":     0.1,
        }
    },

    "Luminous intensity": {
        "base": "cd",
        "units": {
            "Candela (cd)":         1.0,
            "Millicandela (mcd)":   1e-3,
            "Kilocandela (kcd)":    1e3,
            "Candlepower (old)":    0.981,
            "Hefner unit":          0.9009,
        }
    },

    "Illuminance": {
        "base": "lx",
        "units": {
            "Lux (lx)":             1.0,
            "Millilux (mlx)":       1e-3,
            "Kilolux (klx)":        1e3,
            "Foot-candle (fc)":     10.763910417,
            "Phot (ph)":            1e4,
        }
    },

    "Luminous flux": {
        "base": "lm",
        "units": {
            "Lumen (lm)":           1.0,
            "Kilolumen (klm)":      1e3,
            "Candela·steradian":    1.0,
        }
    },

    "Momentum": {
        "base": "kg·m/s",
        "units": {
            "kg·m/s":               1.0,
            "g·cm/s":               1e-5,
            "lb·ft/s":              0.138255,
            "MeV/c":                5.344286e-22,
            "GeV/c":                5.344286e-19,
        }
    },

    "Torque / Moment": {
        "base": "N·m",
        "units": {
            "Newton·meter (N·m)":       1.0,
            "Kilonewton·meter (kN·m)":  1e3,
            "Millinewton·meter (mN·m)": 1e-3,
            "Dyne·centimeter (dyn·cm)": 1e-7,
            "Kilogram-force·meter":     9.80665,
            "Pound-force·foot (lbf·ft)":1.3558179,
            "Pound-force·inch (lbf·in)":0.1129848,
            "Ounce-force·inch (ozf·in)":7.0615519e-3,
        }
    },

    "Absorbed dose (radiation)": {
        "base": "Gy",
        "units": {
            "Gray (Gy)":            1.0,
            "Milligray (mGy)":      1e-3,
            "Microgray (µGy)":      1e-6,
            "Centigray (cGy)":      1e-2,
            "Rad (rad)":            0.01,
            "Millirad (mrad)":      1e-5,
            "Sievert (Sv)*":        1.0,
            "Millisievert (mSv)*":  1e-3,
            "Microsievert (µSv)*":  1e-6,
            "Rem (rem)*":           0.01,
            "Millirem (mrem)*":     1e-5,
        }
    },

    "Radioactivity": {
        "base": "Bq",
        "units": {
            "Becquerel (Bq)":           1.0,
            "Kilobecquerel (kBq)":      1e3,
            "Megabecquerel (MBq)":      1e6,
            "Gigabecquerel (GBq)":      1e9,
            "Terabecquerel (TBq)":      1e12,
            "Curie (Ci)":               3.7e10,
            "Millicurie (mCi)":         3.7e7,
            "Microcurie (µCi)":         3.7e4,
            "Nanocurie (nCi)":          37.0,
            "Picocurie (pCi)":          0.037,
            "Rutherford (Rd)":          1e6,
            "Disintegrations/min (dpm)":1/60,
            "Disintegrations/sec (dps)":1.0,
        }
    },

    "Exposure (X/γ radiation)": {
        "base": "C/kg",
        "units": {
            "Coulomb/kilogram (C/kg)":  1.0,
            "Röntgen (R)":              2.58e-4,
            "Milliroentgen (mR)":       2.58e-7,
            "Microroentgen (µR)":       2.58e-10,
        }
    },

    "Data storage": {
        "base": "bit",
        "units": {
            "Bit (b)":              1.0,
            "Nibble":               4.0,
            "Byte (B)":             8.0,
            "Kilobyte (KB, 10³)":   8e3,
            "Megabyte (MB, 10⁶)":   8e6,
            "Gigabyte (GB, 10⁹)":   8e9,
            "Terabyte (TB, 10¹²)":  8e12,
            "Petabyte (PB)":        8e15,
            "Exabyte (EB)":         8e18,
            "Kibibyte (KiB, 2¹⁰)":  8*1024,
            "Mebibyte (MiB, 2²⁰)":  8*1024**2,
            "Gibibyte (GiB, 2³⁰)":  8*1024**3,
            "Tebibyte (TiB, 2⁴⁰)":  8*1024**4,
        }
    },

    # ════════════════════════════════════════
    #  BIOLOGY
    # ════════════════════════════════════════

    "Enzyme activity": {
        "base": "kat",
        "units": {
            "Katal (kat)":              1.0,
            "Millikatal (mkat)":        1e-3,
            "Microkatal (µkat)":        1e-6,
            "Nanokatal (nkat)":         1e-9,
            "Picokatal (pkat)":         1e-12,
            "Unit (U = µmol/min)":      1e-6/60,
            "Milliunit (mU)":           1e-9/60,
            "Unit/mL":                  1e-6/60,
            "Unit/mg protein":          1e-6/60,
        }
    },

    "Biological dose (radiation)": {
        "base": "Sv",
        "units": {
            "Sievert (Sv)":         1.0,
            "Millisievert (mSv)":   1e-3,
            "Microsievert (µSv)":   1e-6,
            "Rem (rem)":            0.01,
            "Millirem (mrem)":      1e-5,
        }
    },

    "Flow rate (volumetric)": {
        "base": "m³/s",
        "units": {
            "m³/s":             1.0,
            "L/s":              1e-3,
            "mL/s":             1e-6,
            "µL/s":             1e-9,
            "L/min":            1e-3/60,
            "mL/min":           1e-6/60,
            "µL/min":           1e-9/60,
            "mL/h":             1e-6/3600,
            "µL/h":             1e-9/3600,
            "L/h":              1e-3/3600,
            "ft³/s":            0.028316847,
            "gal/min (US GPM)": 6.30902e-5,
        }
    },

    "Flow rate (mass)": {
        "base": "kg/s",
        "units": {
            "kg/s":         1.0,
            "g/s":          1e-3,
            "mg/s":         1e-6,
            "kg/min":       1/60,
            "g/min":        1e-3/60,
            "mg/min":       1e-6/60,
            "kg/h":         1/3600,
            "g/h":          1e-3/3600,
            "lb/s":         0.45359237,
            "lb/min":       0.45359237/60,
            "lb/h":         0.45359237/3600,
        }
    },

    "Osmolality / osmolarity": {
        "base": "Osm/kg",
        "units": {
            "Osmol/kg (Osm/kg)":    1.0,
            "mOsmol/kg (mOsm/kg)":  1e-3,
            "Osmol/L (Osm/L)":      1.0,
            "mOsmol/L (mOsm/L)":    1e-3,
        }
    },

    "Diffusion coefficient": {
        "base": "m²/s",
        "units": {
            "m²/s":     1.0,
            "cm²/s":    1e-4,
            "mm²/s":    1e-6,
            "µm²/s":    1e-12,
            "nm²/s":    1e-18,
            "Å²/ps":    1e-20/1e-12,
            "Å²/ns":    1e-20/1e-9,
        }
    },

    "Optical rotation": {
        "base": "°·mL/(g·dm)",
        "units": {
            "Specific rotation [α] (°·mL/(g·dm))": 1.0,
            "Degrees (°)":                          1.0,
        }
    },

}

# ─────────────────────────────────────────────
#  SPECIAL CONVERSION FUNCTIONS
# ─────────────────────────────────────────────

def convert_temperature(value, from_unit, to_unit):
    code = {
        "Kelvin (K)": "K",
        "Celsius (°C)": "C",
        "Fahrenheit (°F)": "F",
        "Rankine (°R)": "R",
        "Réaumur (°Ré)": "Re",
        "Delisle (°De)": "De",
        "Newton (°N)": "N_temp",
        "Rømer (°Rø)": "Ro",
    }
    f = code[from_unit]
    t = code[to_unit]
    # Convert to Kelvin first
    to_K = {
        "K":      lambda x: x,
        "C":      lambda x: x + 273.15,
        "F":      lambda x: (x + 459.67) * 5/9,
        "R":      lambda x: x * 5/9,
        "Re":     lambda x: x * 5/4 + 273.15,
        "De":     lambda x: 373.15 - x * 2/3,
        "N_temp": lambda x: x * 100/33 + 273.15,
        "Ro":     lambda x: (x - 7.5) * 40/21 + 273.15,
    }
    from_K = {
        "K":      lambda k: k,
        "C":      lambda k: k - 273.15,
        "F":      lambda k: k * 9/5 - 459.67,
        "R":      lambda k: k * 9/5,
        "Re":     lambda k: (k - 273.15) * 4/5,
        "De":     lambda k: (373.15 - k) * 3/2,
        "N_temp": lambda k: (k - 273.15) * 33/100,
        "Ro":     lambda k: (k - 273.15) * 21/40 + 7.5,
    }
    k = to_K[f](value)
    return from_K[t](k)


def convert_em(value, from_unit, to_unit):
    c = 2.99792458e8    # m/s
    h = 6.62607015e-34  # J·s
    eV = 1.602176634e-19
    # Convert to SI frequency (Hz)
    def to_Hz(v, u):
        if u == "lambda_nm":  return c / (v * 1e-9)
        if u == "lambda_um":  return c / (v * 1e-6)
        if u == "lambda_cm":  return c / (v * 1e-2)
        if u == "freq_THz":   return v * 1e12
        if u == "freq_GHz":   return v * 1e9
        if u == "energy_eV":  return v * eV / h
        if u == "wn_cm":      return v * 100 * c
    def from_Hz(hz, u):
        if u == "lambda_nm":  return c / hz / 1e-9
        if u == "lambda_um":  return c / hz / 1e-6
        if u == "lambda_cm":  return c / hz / 1e-2
        if u == "freq_THz":   return hz / 1e12
        if u == "freq_GHz":   return hz / 1e9
        if u == "energy_eV":  return hz * h / eV
        if u == "wn_cm":      return hz / (100 * c)
    fu = UNITS["Wavelength → Frequency (EM)"]["units"][from_unit]
    tu = UNITS["Wavelength → Frequency (EM)"]["units"][to_unit]
    return from_Hz(to_Hz(value, fu), tu)


# ─────────────────────────────────────────────
#  CATEGORY GROUPING
# ─────────────────────────────────────────────

CATEGORIES = {
    "🔬 Chemistry": [
        "Amount of substance",
        "Concentration (molarity)",
        "Molar mass",
        "Density",
        "Dynamic viscosity",
        "Kinematic viscosity",
        "Surface tension",
        "Thermal conductivity",
        "Specific heat capacity",
        "Wavenumber",
        "Wavelength → Frequency (EM)",
        "Frequency",
        "Radioactivity",
    ],
    "⚛️ Physics": [
        "Mass",
        "Length",
        "Time",
        "Volume",
        "Area",
        "Speed / Velocity",
        "Force",
        "Pressure",
        "Energy / Work / Heat",
        "Power",
        "Temperature",
        "Angle",
        "Electric charge",
        "Electric potential",
        "Electric current",
        "Electrical resistance",
        "Capacitance",
        "Inductance",
        "Magnetic flux",
        "Magnetic flux density",
        "Luminous intensity",
        "Illuminance",
        "Luminous flux",
        "Momentum",
        "Torque / Moment",
        "Absorbed dose (radiation)",
        "Exposure (X/γ radiation)",
        "Data storage",
    ],
    "🧫 Biology": [
        "Enzyme activity",
        "Biological dose (radiation)",
        "Flow rate (volumetric)",
        "Flow rate (mass)",
        "Osmolality / osmolarity",
        "Diffusion coefficient",
        "Optical rotation",
    ],
}


# ─────────────────────────────────────────────
#  FORMAT NUMBER
# ─────────────────────────────────────────────

def fmt(value):
    if value == 0:
        return "0"
    abs_v = abs(value)
    if 1e-4 <= abs_v < 1e7:
        # Fixed notation, trim trailing zeros
        s = f"{value:.10f}".rstrip('0').rstrip('.')
        return s
    else:
        return f"{value:.6e}"


# ─────────────────────────────────────────────
#  STREAMLIT APP
# ─────────────────────────────────────────────

def run():
    st.set_page_config(
        page_title="Unit Converter · SciTools",
        page_icon="⚗️",
        layout="wide",
    )

    st.title("⚗️ Unit Converter")
    st.caption("Scientific unit converter — chemistry, physics, biology")

    # ── Category selector ──
    cat_col, qty_col = st.columns([1, 2])

    with cat_col:
        category = st.selectbox(
            "Domain",
            list(CATEGORIES.keys()),
            label_visibility="collapsed",
        )

    with qty_col:
        quantity = st.selectbox(
            "Quantity",
            CATEGORIES[category],
            label_visibility="collapsed",
        )

    qty_data = UNITS[quantity]
    unit_names = list(qty_data["units"].keys())
    is_special = qty_data.get("special", False)

    st.divider()

    # ── Value input ──
    val_col, from_col, _, to_col = st.columns([2, 2, 0.3, 2])

    with val_col:
        input_value = st.number_input(
            "Value",
            value=1.0,
            format="%g",
            step=None,
        )

    with from_col:
        from_unit = st.selectbox("From", unit_names, key="from_unit")

    with st.container():
        st.write("")
        st.markdown("<p style='text-align:center; font-size:22px; padding-top:22px'>→</p>",
                    unsafe_allow_html=True)

    with to_col:
        # Default to second unit if same as from
        default_to_idx = 1 if unit_names[0] == unit_names[unit_names.index(from_unit)] else 0
        to_unit = st.selectbox("To", unit_names,
                               index=min(1, len(unit_names)-1),
                               key="to_unit")

    # ── Conversion ──
    try:
        if from_unit == to_unit:
            result = input_value
        elif quantity == "Temperature":
            result = convert_temperature(input_value, from_unit, to_unit)
        elif quantity == "Wavelength → Frequency (EM)":
            result = convert_em(input_value, from_unit, to_unit)
        else:
            factors = qty_data["units"]
            result = input_value * factors[from_unit] / factors[to_unit]

        st.divider()

        # ── Result display ──
        res_col, formula_col = st.columns([1, 1])

        with res_col:
            st.metric(
                label=f"{fmt(input_value)} {from_unit}  =",
                value=f"{fmt(result)} {to_unit}",
            )

        with formula_col:
            if not is_special and from_unit != to_unit:
                f_from = qty_data["units"][from_unit]
                f_to = qty_data["units"][to_unit]
                factor = f_from / f_to
                st.info(
                    f"**Conversion factor:** `× {fmt(factor)}`\n\n"
                    f"1 {from_unit} = {fmt(factor)} {to_unit}"
                )
            elif quantity == "Temperature":
                st.info("Temperature uses offset formulas — no single multiplicative factor.")
            elif quantity == "Wavelength → Frequency (EM)":
                st.info("EM conversion uses: ν = c/λ, E = hν, ν̃ = ν/c")

    except ZeroDivisionError:
        st.error("Cannot convert: division by zero (check input value).")
    except Exception as e:
        st.error(f"Conversion error: {e}")

    st.divider()

    # ── Bulk conversion table ──
    with st.expander("📋 Show all conversions for this quantity", expanded=False):
        st.caption(f"All units for **{quantity}** — input value: {fmt(input_value)} {from_unit}")

        rows = []
        for unit_name in unit_names:
            try:
                if quantity == "Temperature":
                    res = convert_temperature(input_value, from_unit, unit_name)
                elif quantity == "Wavelength → Frequency (EM)":
                    res = convert_em(input_value, from_unit, unit_name)
                else:
                    res = input_value * qty_data["units"][from_unit] / qty_data["units"][unit_name]
                rows.append({"Unit": unit_name, "Value": fmt(res)})
            except Exception:
                rows.append({"Unit": unit_name, "Value": "—"})

        import pandas as pd
        df = pd.DataFrame(rows)
        st.dataframe(df, use_container_width=True, hide_index=True)

    # ── Footer note ──
    st.caption(
        "💡 *Sievert and Rem (in absorbed dose) assume radiation weighting factor = 1 (i.e. photons/electrons). "
        "Optical rotation depends on concentration/path length — values shown are dimensionally equivalent only. "
        "Enzyme unit/mg protein depends on specific activity context.*"
    )


if __name__ == "__main__":
    run()