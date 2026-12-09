# TOP Members

The top-level data items (TOP members) control the simulation process or contain data that applies to the modeled building as a whole. No statement is used to begin or create the TOP object; these statements can be given anywhere in the input (they do, however, terminate any other objects being specified -- ZONEs, REPORTs, etc.).

## TOP General Data Items

### doMainSim

Type: choice

Specifies whether the simulation is performed when a Run command is encountered. See also doAutoSize.

{{
  member_table({
    "units": "",
    "legal_range": "NO, YES", 
    "default": "*YES*",
    "required": "No",
    "variability": "constant" 
  })
}}

### begDay

Type: date

Date specifying the beginning day of the simulation performed when a Run command is encountered. See further discussion under endDay (next).

{{
  member_table({
    "units": "",
    "legal_range": "*date*", 
    "default": "*Jan 1*",
    "required": "No",
    "variability": "constant" 
  })
}}

### endDay

Type: date

Date specifying the ending day of the simulation performed when a Run command is encountered.

The program simulates 365 days at most. If begDay and endDay are the same, 1 day is simulated. If begDay precedes endDay in calendar sequence, the simulation is performed normally and covers begDay through endDay inclusive. If begDay follows endDay in calendar sequence, the simulation is performed across the year end, with Jan 1 immediately following Dec 31.

{{
  member_table({
    "units": "",
    "legal_range": "*date*", 
    "default": "*Dec 31*",
    "required": "No",
    "variability": "constant" 
  })
}}

### jan1DoW

Type: choice

Day of week on which January 1 falls.  jan1DoW is used in the calculation of the day of the week.

Note that "warm-up" days (see wuDays) occur before the start day specified by begDay.  Thus "warm-up" days are often in the prior year.  In order to preserve the day-of-week sequence, the effective jan1DoW is shifted back by one day during prior-year warmup.

{{
  member_table({
    "units": "",
    "legal_range": "SUN, MON, TUE, WED, THU, FRI, SAT", 
    "default": "THU",
    "required": "No",
    "variability": "constant" 
  })
}}

### workDayMask

Type: int

Bitmask specifying which days are considered "work days" (used for *$isWorkDay*, and passed through to OPK/ET). Bits: Sun=1, Mon=2, Tue=4, Wed=8, Thu=16, Fri=32, Sat=64, Holidays=128, heating design day=256, cooling design day=512.

{{
  member_table({
    "units": "",
    "legal_range": "sum of the day/condition bits above", 
    "default": "830 (Mon-Fri plus heating and cooling design days)",
    "required": "No",
    "variability": "constant" 
  })
}}

### wuDays

Type: int

Number of "warm-up" days used to initialize the simulator. Simulator initialization is required because thermal mass temperatures are set to arbitrary values at the beginning of the simulation. Actual mass temperatures must be established through simulation of a few days before thermal loads are accumulated. Heavier buildings require more warm-up; the default values are adequate for conventional construction.

{{
  member_table({
    "units": "",
    "legal_range": "0 ≤ *x* ≤ 365", 
    "default": "7",
    "required": "No",
    "variability": "constant" 
  })
}}

### nSubSteps

Type: int

Number of subhour steps used per hour in the simulation. 4 is the time-honored value for models using CNE zones. A value of 30 is typically for CSE zone models.

{{
  member_table({
    "units": "",
    "legal_range": "*x* > 0", 
    "default": "4",
    "required": "No",
    "variability": "constant" 
  })
}}

### nSubhrTicks

Type: int

Number of subhour ticks used per *nSubSteps* for DHWSYS simulation.

*Note:* This input is currently used only for experimental purposes.

{{
  member_table({
    "units": "",
    "legal_range": "*x* > 0", 
    "default": "60/nSubSteps",
    "required": "No",
    "variability": "constant" 
  })
}}

### tol

Type: float

Endtest convergence tolerance for internal iteration when the zone is served by AIRHANDLER/TERMINAL objects (has no effect on zones served by RSYS). Small values for the tolerance cause more accurate simulations but slower performance. The user may wish to use a high number during the initial design process (to quicken the runs) and then lower the tolerance for the final design (for better accuracy). Values other than .001 have not been explored.

{{
  member_table({
    "units": "",
    "legal_range": "*x* > 0", 
    "default": "0.001",
    "required": "No",
    "variability": "constant" 
  })
}}

### humTolF

Type: float

Specifies the convergence tolerance for humidity calculations when the zone is served by AIRHANDLER/TERMINAL objects (has no effect on zones served by RSYS), relative to the tolerance for temperature calculations. A value of .0001 says that a humidity difference of .0001 is about as significant as a temperature difference of one degree. Note that this is multiplied internally by "tol"; to make an overall change in tolerances, change "tol" only.

{{
  member_table({
    "units": "",
    "legal_range": "*x* ≥ 0", 
    "default": "0.0001",
    "required": "No",
    "variability": "constant" 
  })
}}

### ebTolMon

Type: float

Monthly energy balance error tolerance for internal consistency checks. Smaller values are used for testing the internal consistency of the simulator; values somewhat larger than the default may be used to avoid error messages when it is desired to continue working despite a moderate degree of internal inconsistency.

{{
  member_table({
    "units": "",
    "legal_range": "*x* > 0", 
    "default": "0.0001",
    "required": "No",
    "variability": "constant" 
  })
}}

### ebTolDay

Type: float

Daily energy balance error tolerance.

{{
  member_table({
    "units": "",
    "legal_range": "*x* > 0", 
    "default": "0.0001",
    "required": "No",
    "variability": "constant" 
  })
}}

### ebTolHour

Type: float

Hourly energy balance error tolerance.

{{
  member_table({
    "units": "",
    "legal_range": "*x* > 0", 
    "default": "0.0001",
    "required": "No",
    "variability": "constant" 
  })
}}

### ebTolSubhr

Type: float

Sub-hourly energy balance error tolerance.

{{
  member_table({
    "units": "",
    "legal_range": "*x* > 0", 
    "default": "0.0001",
    "required": "No",
    "variability": "constant" 
  })
}}

### unMetTzTol

Type: float

Zone temperature unmet load tolerance.  At the end of each subhour, if a conditioned zone temperature is more than unMetTzTol below the current heating setpoint or more than unMetTzTol above the current cooling setpoint, "unmet load" time is accumulated.

{{
  member_table({
    "units": "°F",
    "legal_range": "x ≥ 0", 
    "default": "1 °F",
    "required": "No",
    "variability": "constant" 
  })
}}

### unMetTzTolWarnHrs

Type: float

Unmet load warning threshold.  A warning message is issued for each zone having more than unMetTzTolWarnHrs unmet heating or cooling loads.

{{
  member_table({
    "units": "hr",
    "legal_range": "x ≥ 0", 
    "default": "150",
    "required": "No",
    "variability": "constant" 
  })
}}

### grndMinDim

Type: float

The minimum cell dimension used in the two-dimensional finite difference calculations for FOUNDATIONs.

{{
  member_table({
    "units": "ft",
    "legal_range": "x > 0", 
    "default": "0.066",
    "required": "No",
    "variability": "constant" 
  })
}}

### grndMaxGrthCoeff

Type: float

The maximum ratio of growth between neighboring cells in the direction away from the near-field area of interest. Used in the two-dimensional finite difference calculations for FOUNDATIONs.

{{
  member_table({
    "units": "",
    "legal_range": "x ≥ 1.0", 
    "default": "1.5",
    "required": "No",
    "variability": "constant" 
  })
}}

### grndTimeStep

Type: choice

Allows the user to choose whether to calculate foundation conduction on hourly or subhourly intervals. Hourly intervals require less overall computation time, but with less accuracy.

{{
  member_table({
    "units": "",
    "legal_range": "HOURLY, SUBHOURLY", 
    "default": "HOURLY",
    "required": "No",
    "variability": "constant" 
  })
}}

<!--NOTE: Technically, this can probably change hourly -->

### humMeth

Type: choice

Zone humidity computation method: selects between two different formulas used in the zone's latent/humidity balance calculation when the zone is served by AIRHANDLER/TERMINAL objects (see choices below). Has no effect on zones served by RSYS.

{{
  csv_table("ROB,         Rob's backward difference method. Works well within limitations of backward difference approach.
PHIL,         Phil's central difference method. Should be better if perfected*coma* but initialization at air handler startup is unresolved*coma and ringing has been observed.")
}}

{{
  member_table({
    "units": "",
    "legal_range": "ROB, PHIL", 
    "default": "ROB",
    "required": "No",
    "variability": "constant" 
  })
}}

### dflExH

Type: float

Default exterior surface (air film) conductance used for opaque and glazed surfaces exposed to ambient conditions in the absence of explicit specification.

{{
  member_table({
    "units": "Btuh/ft^2^-°F",
    "legal_range": "*x* > 0", 
    "default": "2.64",
    "required": "No",
    "variability": "constant" 
  })
}}

### bldgAzm

Type: float

Reference compass azimuth (0 = north, 90 = east, etc.). All zone orientations (and therefore surface orientations) are relative to this value, so the entire building can be rotated by changing bldgAzm only. If a value outside the range 0° ≤ *x* < 360° is given, it is normalized to that range.

{{
  member_table({
    "units": "° (degrees)",
    "legal_range": "unrestricted", 
    "default": "0",
    "required": "No",
    "variability": "constant" 
  })
}}

### elevation

Type: float

Elevation of the building site. Used internally for the computation of barometric pressure and air density of the location.

{{
  member_table({
    "units": "ft",
    "legal_range": "*x* ≥ 0", 
    "default": "0 (sea level)",
    "required": "No",
    "variability": "constant" 
  })
}}

### runTitle

Type: string

Run title for the simulation. Appears in report footers, export headers, and in the title lines to the INP, LOG, and ERR built-in reports (these appear by default in the primary report file; the ERR report also appears in the error message file, if one is created).

{{
  member_table({
    "units": "",
    "legal_range": "*63 characters*", 
    "default": "blank (no title",
    "required": "No",
    "variability": "constant" 
  })
}}

### ucFileName

Type: choice

Whether to upper-case the NAME portion (not the directory path) of generated output file names, such as report, export, and binary results files, as CSE has historically done. Does not affect input or `#include` file names, which are always opened using the case as given -- see [Locating Files][locating-files] for how CSE resolves case on case-sensitive file systems.

When `NO` (default), the file name portion instead takes the case of the input file as resolved on disk (see [Locating Files][locating-files]), which may differ from the case typed on the command line. For example, if the input file on disk is named `InputFile.cse` and CSE is invoked as `CSE inputfile`, the default report file is `InputFile.rep`, not `inputfile.rep`. When `YES`, the file name portion is upper-cased unconditionally, regardless of the input file's case on disk.

{{
  member_table({
    "units": "",
    "legal_range": "YES, NO", 
    "default": "NO",
    "required": "No",
    "variability": "constant" 
  })
}}

### runSerial

Type: int

Run serial number for the simulation. Increments on each run in a session; appears in report footers. <!-- TODO: in future will be saved to status file. -->

{{
  member_table({
    "units": "",
    "legal_range": "0 ≤ *x* ≤ 999", 
    "default": "0",
    "required": "No",
    "variability": "constant" 
  })
}}

## TOP Daylight Saving Time Items

Daylight savings starts by default at 2:00 a.m. of the second Sunday in March. Internally, hour 3 (2:00-3:00 a.m.) is skipped and reports for this day show only 23 hours. Daylight savings ends by default at 2:00 a.m. of the first Sunday of November; for this day 25 hours are shown on reports. CSE fetches weather data using standard time but uses daylight savings time to calculate variable expressions (and thus all schedules).

### DT

Type: choice

Whether Daylight Savings Time is to be used for the current run.

{{
  member_table({
    "units": "",
    "legal_range": "YES, NO", 
    "default": "YES",
    "required": "No",
    "variability": "constant" 
  })
}}

### DTbegDay

Type: date

Start day for daylight saving time (assuming DT=Yes)

{{
  member_table({
    "units": "",
    "legal_range": "*date*", 
    "default": "*second Sunday in March*",
    "required": "No",
    "variability": "constant" 
  })
}}

### DTendDay

Type: date

End day for daylight saving time (assuming DT=Yes)

{{
  member_table({
    "units": "",
    "legal_range": "*date*", 
    "default": "*first Sunday in November*",
    "required": "No",
    "variability": "constant" 
  })
}}

## TOP Model Control Items

### ventAvail

Type: choice

Indicates availability of outdoor ventilation strategies.  CSE cannot model simultaneously-operating alternative ventilation strategies.  For example, an RSYS central fan integrated (CFI) OAV system is never modeled while whole house fan ventilation is available.  ventAvail controls which ventilation mode, if any, is available for the current hour.  Note that mode availability means that the strategy could operate but may not operate due to other control assumptions.

{{
  csv_table("Choice, Ventilation Strategy Available
NONE,          None
WHOLEBUILDING, IZXFER (window and whole-house fan)
RSYSOAV,       RSYS central fan integrated (CFI) outside air ventilation (OAV)", True)
}}

As noted, ventAvail is evaluated hourly, permitting flexible control strategy modeling.  The following example specifies that RSYSOAV (CFI) ventilation is available when the seven day moving average temperature is above 68 °F, otherwise whole building ventilation is available between 7 and 11 PM, otherwise no ventilation.

    ventAvail = (@weather.taDbAvg07 > 68)    ? RSYSOAV
              : ($hour >= 19 && $hour <= 23) ? WHOLEBUILDING
              :                                NONE

{{
  member_table({
    "units": "",
    "legal_range": "*Choices above*", 
    "default": "WHOLEBUILDING",
    "required": "No",
    "variability": "hourly" 
  })
}}

### exShadeModel

Type: choice

Specifies advanced exterior shading model used to evaluate shading of [PVARRAYs][pvarray] by [SHADEXs][shadex] or other PVARRAYs.  Advanced shading is not implemented for building surfaces and this setting has no effect on walls or windows.

{{
  csv_table("**Choice**,    **Effect**
PENUMBRA,        Calculate shading using the Penumbra model
NONE,            Disable advanced shading calculations", True)
}}

{{
  member_table({
    "units": "",
    "legal_range": "*Choices above*", 
    "default": "PENUMBRA",
    "required": "No",
    "variability": "constant" 
  })
}}

### slrInterpMeth

Type: choice

Solar interpolation method.

{{
  csv_table("Choice
CSE
TRNSYS", True)
}}

{{
  member_table({
    "units": "",
    "legal_range": "See table above", 
    "default": "CSE",
    "required": "No",
    "variability": "constant" 
  })
}}

### ANTolAbs

Type: float

AirNet absolute convergence tolerance. Ideally, calculated zone air pressures should be such that the net air flow into each zone is 0 -- that is, there should be a perfect mass balance.  The iterative AirNet solution techniques are deemed converged when netAirMassFlow < max( ANTolAbs, ANTolRel*totAirMassFlow).

{{
  member_table({
    "units": "lbm/sec",
    "legal_range": "*x* > 0", 
    "default": "0.00125 (about 1 cfm)",
    "required": "No",
    "variability": "constant" 
  })
}}

### ANTolRel

Type: float

AirNet relative convergence tolerance.  See AnTolAbs just above.

{{
  member_table({
    "units": "",
    "legal_range": "*x* > 0", 
    "default": "0.0001",
    "required": "No",
    "variability": "constant" 
  })
}}

### ANPressWarn

Type: float

AirNet pressure warning threshold. A warning message is issued when the absolute value of the AirNet-calculated zone pressure exceeds ANPressWarn.  Note the default for ANPressWarn conservatively large. 10 lb/ft2 is about 500 pascals -- a pressure that is probably impossible in a building.  The intent of this value is to alert the user to incorrect modeling inputs while avoiding excessive messages.

{{
  member_table({
    "units": "lb/ft2",
    "legal_range": "x > 0", 
    "default": "10",
    "required": "No",
    "variability": "constant" 
  })
}}

### ANPressErr

Type: float

AirNet pressure error threshold.  The simulation terminates with a message if the absolute value of any AirNet-calculated zone pressure exceeds ANPressErr.  Note the default value for ANPressErr is physically unrealistic. 30 lb/ft2 is about 1500 pascals -- a pressure that would never be possible in a building.  The intent of this value is to prevent simulation crashes due to numerical errors in AirNet calculations.

{{
  member_table({
    "units": "lb/ft2",
    "legal_range": "x > 0", 
    "default": "30",
    "required": "No",
    "variability": "constant" 
  })
}}


The ASHWAT complex fenestration model used when WINDOW wnModel=ASHWAT yields several heat transfer results that are accurate over local ranges of conditions.  Several values control when these value are recalculated.  If any of the specified values changes more than the associated threshold, a full ASHWAT calculation is triggered.  Otherwise, prior results are used.  ASHWAT calculations are computationally expensive and conditions often change only incrementally between time steps.

### AWTrigT

Type: float

ASHWAT temperature change threshold -- full calculation is triggered by a change of either indoor or outdoor environmental (combined air and radiant) temperature that exceeds AWTrigT.

{{
  member_table({
    "units": "°F",
    "legal_range": "*x* > 0", 
    "default": "1",
    "required": "No",
    "variability": "constant" 
  })
}}

### AWTrigSlr

Type: float

ASHWAT solar change threshold -- full calculation is triggered by a fractional change of incident solar radiation that exceeds AWTrigSlr.

{{
  member_table({
    "units": "",
    "legal_range": "*x* > 0", 
    "default": "0.05",
    "required": "No",
    "variability": "constant" 
  })
}}

### AWTrigH

Type: float

ASHWAT convection coefficient change threshold -- full calculation is triggered by a fractional change of inside surface convection coefficient that exceeds AWTrigH.

{{
  member_table({
    "units": "",
    "legal_range": "*x* > 0", 
    "default": "0.1",
    "required": "No",
    "variability": "constant" 
  })
}}

## TOP Weather Data Items

The following system variables (4.6.4) are determined from the weather file for each simulated hour:

{{
  csv_table("$radBeam,        beam irradiance on tracking surface (integral for hour&comma; Btu/ft^2^).
$radDiff,        diffuse irradiance on a horizontal surface (integral for hour&comma; Btu/ft^2^).
$tDbO,           dry bulb temp (°F).
$tWbO,           wet bulb temp (°F).
$wO,             humidity ratio
$windDirDeg,     wind direction (degrees&comma; NOT RADIANS; 0=N&comma; 90=E).
$windSpeed,      wind speed (mph).")
}}

The following are the terms determined from the weather file for internal use, and can be referenced with the probes shown.

        @Top.depressWbWet bulb depression (F).

        @Top.windSpeedSquaredWind speed squared (mph2).

### wfName

Type: string

Weather file path name for simulation. The file should be in the current directory, in the directory the CSE executable was read from, or in a directory on the operating system PATH.  Weather file formats supported are CSW, EPW, and ET1.  Only full-year weather files are supported.

Note: Backslash (\\) characters in path names must be doubled to work properly (e.g. "\\\\wthr\\\\mywthr.epw").  Forward slash (/) may be used in place of backslash without doubling.

{{
  member_table({
    "units": "",
    "legal_range": "file name,path optional", 
    "default": "*none*",
    "required": "Yes",
    "variability": "constant" 
  })
}}

### skyModel

Type: choice

Selects sky model used to determine relative amounts of direct and diffuse irradiance.

{{
  csv_table("ISOTROPIC,     traditional isotropic sky model
ANISOTROPIC,   Hay anisotropic model")
}}

{{
  member_table({
    "units": "",
    "legal_range": "*choices above*", 
    "default": "ANISOTROPIC",
    "required": "No",
    "variability": "constant" 
  })
}}

### skyModelLW

Type: choice

Selects the model used to derive sky temperature used in long-wave (thermal) radiant heat exchange calculations for SURFACEs exposed to ambient conditions.  See the RACM alorithms documentation for technical details.

{{
  csv_table("**Choice**,         **Description**
DEFAULT,        Default: tSky from weather file if available else Berdahl-Martin
BERDAHLMARTIN,  Berdahl-Martin (tSky depends on dew point&comma; cloud cover&comma; and hour)
DRYBULB,   	   tSky = dry-bulb temperature (for testing)
BLAST,          Blast model (tSky depends on dry-bulb)
IRHORIZ,        Derives tSky from horizonal infrared data from the weather file (available on some EPW files only).  Caution: minimal error checking!  Missing weather file IR values are not handled correctly.", True)
}}

{{
  member_table({
    "units": "",
    "legal_range": "*choices above*", 
    "default": "DEFAULT",
    "required": "No",
    "variability": "constant" 
  })
}}

The reference temperature and humidity are used to calculate a humidity ratio assumed in air specific heat calculations. The small effect of changing humidity on the specific heat of air is generally ignored in the interests of speed, but the user can control the humidity whose specific heat is used through the refTemp and refRH inputs.

### refTemp

Type: float

Reference temperature (see above paragraph).

{{
  member_table({
    "units": "°F",
    "legal_range": "*x* ≥ 0", 
    "default": "60°",
    "required": "No",
    "variability": "constant" 
  })
}}

### refRH

Type: float

Reference relative humidity (see above).

{{
  member_table({
    "units": "",
    "legal_range": "0 ≤ *x* ≤ 1", 
    "default": "0.6",
    "required": "No",
    "variability": "constant" 
  })
}}

### grndRefl

Type: float

Global ground reflectivity, used except where other value specified with sfGrndRefl or wnGrndRefl. This reflectivity is used in computing the reflected beam and diffuse radiation reaching the surface in question. It is also used to calculate the solar boundary conditions for the exterior grade surface in two-dimensional finite difference calculations for FOUNDATIONs.


{{
  member_table({
    "units": "",
    "legal_range": "0 ≤ *x* ≤ 1", 
    "default": "0.2",
    "required": "No",
    "variability": "Monthly-Hourly" 
  })
}}

The following values modify weather file data, permitting varying the simulation without making up special weather files. For example, to simulate without the effects of wind, use windF = 0; to halve the effects of diffuse solar radiation, use radDiffF = 0.5. Note that the default values for windSpeedMin and windF result in modification of weather file wind values unless other values are specified.

### grndEmit

Type: float

Long-wave emittance of the exterior grade surface used in two-dimensional finite difference calculations for FOUNDATIONs.

{{
  member_table({
    "units": "",
    "legal_range": "0.0 ≤ x ≤ 1.0", 
    "default": "0.8",
    "required": "No",
    "variability": "constant" 
  })
}}

<!--NOTE: Could vary more frequently -->


### grndRf

Ground surface roughness. Used for convection and wind speed corrections in two-dimensional finite difference calculations for FOUNDATIONs.

{{
  member_table({
    "units": "ft",
    "legal_range": "x ≥ 0.0", 
    "default": "0.1",
    "required": "No",
    "variability": "constant" 
  })
}}

<!--NOTE: [Use a better wind speed correction that accounts for this?] Could vary more frequently -->

### windSpeedMin

Type: float

Minimum value for wind speed

{{
  member_table({
    "units": "mph",
    "legal_range": "*x* ≥ 0", 
    "default": "0.5",
    "required": "No",
    "variability": "constant" 
  })
}}

### windF

Type: float

Wind Factor: multiplier for wind speeds read from weather file. windF is applied *after* windSpeedMin.

The adjusted wind speed is used in all calculations that have an air speed dependency *except* the Sherman-Grimsrud infiltration model (see e.g. ZONE.infELA) (since that model includes its own wind speed adjustment methods).

That is, windF-modified wind speed is used in calculation of AirNet wind-driven air flows (see IZXFER) and exterior surface convection coefficients.

{{
  member_table({
    "units": "",
    "legal_range": "*x* ≥ 0", 
    "default": "1",
    "required": "No",
    "variability": "constant" 
  })
}}

### terrainClass

Type: int

Specifies characteristics of ground terrain in the project region.  terrainClass is used, along with ZONE.infShld, in derivation of local wind speed for ELA infiltration model, wind-driven AirNet leakage, and exterior surface coefficients.

{{
  csv_table("1,            ocean or other body of water with at least 5 km unrestricted expanse
2,            flat terrain with some isolated obstacles (buildings or trees well separated)
3,            rural areas with low buildings&comma; trees&comma; etc.
4,            urban&comma; industrial&comma; or forest areas
5,            center of large city")
}}

{{
  member_table({
    "units": "",
    "legal_range": "1 ≤ *x* ≤ 5", 
    "default": "4",
    "required": "No",
    "variability": "constant" 
  })
}}

<!--
TODO: document wind speed modification
-->
### radBeamF

Type: float

Multiplier for direct normal (beam) irradiance

{{
  member_table({
    "units": "",
    "legal_range": "*x* ≥ 0", 
    "default": "1",
    "required": "No",
    "variability": "constant" 
  })
}}

### radDiffF

Type: float

Multiplier for diffuse horizonal irradiance.

{{
  member_table({
    "units": "",
    "legal_range": "*x* ≥ 0", 
    "default": "1",
    "required": "No",
    "variability": "constant" 
  })
}}

### hConvMod

Type: choice

Enable/disable convection convective coefficient pressure modification factor.

$$
0.24 + 0.76 \cdot P_{Location}/P_{SeaLevel}
$$

{{
  member_table({
    "units": "",
    "legal_range": "YES, NO", 
    "default": "YES",
    "required": "No",
    "variability": "constant" 
  })
}}

### inHcCombinationMethod

Type: *choice*

Selects the method for combining inside face (zone-facing) forced and natural (buoyancy-driven) convection coefficients for surfaces using the UNIFIED convection model.  This is a development aid not typically used in production runs.


{{
  csv_table("Method,	   hcComb
SUM,        hcNat + hcFrc
QUADRATURE, sqrt(hcNat^2 + hcFrc^2)
WEIGHTED,   hcNat when ACH<0.5<br />hcFrc when ACH>3.0<br />else weighted combination", True)
}}

{{
  member_table({
    "units": "",
    "legal_range": "*choices above*", 
    "default": "SUM",
    "required": "No",
    "variability": "constant" 
  })
}}


### soilDiff

Type: float

*Note: soilDiff is used as part of the simple ground model, which is no longer supported. Use soilCond, soilSpHt, and SoilDens instead.*

Soil diffusivity, used in derivation of ground temperature.  CSE calculates a ground temperature at 10 ft depth for each day of the year using dry-bulb temperatures from the weather file and soilDiff.  Ground temperature is used in heat transfer calculations for SURFACEs with sfExCnd=GROUND.  Note: derivation of mains water temperature for DHW calculations involves a ground temperature based on soil diffusivity = 0.025 and does not use this soilDiff.

{{
  member_table({
    "units": "ft^2^/hr",
    "legal_range": "*x* > 0", 
    "default": "0.025",
    "required": "No",
    "variability": "constant" 
  })
}}

### soilCond

Type: float

Soil conductivity. Used in two-dimensional finite difference calculations for FOUNDATIONs.

{{
  member_table({
    "units": "Btuh-ft/ft^2^-°F",
    "legal_range": "*x* > 0", 
    "default": "1.0",
    "required": "No",
    "variability": "constant" 
  })
}}

<!--NOTE: Could be variable-->

### soilSpHt

Type: float

Soil specific heat. Used in two-dimensional finite difference calculations for FOUNDATIONs.

{{
  member_table({
    "units": "Btu/lb-°F",
    "legal_range": "*x* > 0", 
    "default": "0.1",
    "required": "No",
    "variability": "constant" 
  })
}}

<!--NOTE: Could be variable-->

### soilDens

Type: float

Soil density. Used in two-dimensional finite difference calculations for FOUNDATIONs.

{{
  member_table({
    "units": "lb/ft^3^",
    "legal_range": "*x* > 0", 
    "default": "115",
    "required": "No",
    "variability": "constant" 
  })
}}

<!--NOTE: Could be variable-->

### farFieldWidth

Type: float

Far-field width. Distance from foundation to the lateral, zero-flux boundary condition. Used in two-dimensional finite difference calculations for FOUNDATIONs.

{{
  member_table({
    "units": "ft",
    "legal_range": "*x* > 0", 
    "default": "130",
    "required": "No",
    "variability": "constant" 
  })
}}


### deepGrndCnd

Type: choice

Deep-ground boundary condition type. Choices are WATERTABLE (i.e., a defined temperature) or ZEROFLUX.

{{
  member_table({
    "legal_range": "WATERTABLE, ZEROFLUX",
    "default": "ZEROFLUX", 
    "required": "No",
    "variability": "constant" 
  })
}}

### deepGrndDepth

Type: float

Deep-ground depth. Distance from exterior grade to the deep-ground boundary. Used in two-dimensional finite difference calculations for FOUNDATIONs.

{{
  member_table({
    "units": "ft",
    "legal_range": "*x* > 0", 
    "default": "130",
    "required": "No",
    "variability": "constant" 
  })
}}


### deepGrndT

Type: float

Deep-ground temperature. Used when deepGrndCnd=WATERTABLE.

{{
  member_table({
    "units": "F",
    "legal_range": "*x* > 0", 
    "default": "Annual average drybulb temperature",
    "required": "No",
    "variability": "hourly" 
  })
}}



## TOP TDV (Time Dependent Value) Items

CSE supports an optional comma-separated (CSV) text file that provides hourly TDV values for electricity and fuel.  TDV values are read along with the weather file and the values merged with weather data.  Several daily statistics are calculated for use via probes.  The file has no other effect on the simulation.  Only full-year TDV files are supported.

The format of a TDV file is the same as an [IMPORTFILE][importfile] with the proviso that the 4 line header is not optional and certain header items must have specified values.  In the following table, non-italic items must be provided as shown (with optional quotes).

{{
  csv_table("**Line**      **Contents**                          **Notes**
1,         TDV Data (TDV/Btu)&comma; *runNumber*&comma;   *runNumber* is not checked
2,         *timestamp*                       optionally in quotes accessible via @TOP.TDVFileTimeStamp
3,         *title*&comma; hour                     *title* (in quotes if it contains commas) accessible via @TOP.TDVFileTitle
4,         tdvElec&comma; tdvFuel                  comma separated column names (optionally in quotes) not checked
5 ..,      *valElec*&comma;*valFuel*               comma separated numerical values (8760 or 8784 rows) tdvElec is always in column 1&comma; tdvFuel always in column 2 column names in row 4 do not determine order", True)
}}

Example TDV file --

        "TDV Data (TDV/Btu)","001"
        "Wed 14-Dec-16  12:30:29 pm"
        "BEMCmpMgr 2019.0.0 RV (758), CZ12, Fuel NatGas", Hour
        "tdvElec","tdvFuel"
        7.5638,2.2311
        7.4907,2.2311
        7.4478,2.2311
        7.4362,2.2311
        7.5255,2.2311
        7.5793,2.2311
        7.6151,2.2311
        7.6153,2.2311
        7.5516,2.2311
        (... continues for 8760 or 8784 data lines ...)

Note: additional columns can be included and are ignored.

The table below shows probes available for accessing TDV data in expressions.  Except as noted, daily values are updated based on standard time, so they may be inaccurate by small amounts when daylight savings time is in effect.

{{
  csv_table("**Probe**,                          **Variability**,      **Description**
@Weather.tdvElec, Hour, current hour electricity TDV
@Weather.tdvFuel, Hour, current hour fuel TDV
@Weather.tdvElecPk, Day, current day peak electricity TDV (includes future hours).  Updated at hour 23 during daylight savings.
@Weather.tdvElecAvg, Day, current day average electricity TDV (includes future hours)
@Weather.tdvElecPvPk, Day,previous day peak electricity TDV
@Weather.tdvElecAvg01, Day,previous day average electricity TDV
@weather.tdvElecHrRank[], Day, hour ranking of TDVElec values.  tdvElecHrRank[ 1] is the hour having the highest TDVElec&comma; tdvElecHrRank[ 2] is the next highest&comma; etc. The hour values are adjusted when dayight savings time is in effect&comma; so they remain consistent with system variable $hour.
@weatherFile.tdvFileTimeStamp, Constant, TDV file timestamp (line 2 of header)
@weatherFile.tdvFileTitle, Constant, TDV file title (line 3 of header)
@Top.tdvFName, Constant, TDV file full path", True)
}}

### TDVfName

Type: string

Note: Backslash (\\) characters in path names must be doubled to work properly (e.g. "\\\\data\\\\mytdv.tdv").  Forward slash (/) may be used in place of backslash without doubling.

{{
  member_table({
    "units": "",
    "legal_range": "file name, path optional", 
    "default": "(no TDV file)",
    "required": "No",
    "variability": "constant" 
  })
}}

## TOP Report Data Items

These items are used in page-formatted report output files. See REPORTFILE, Section 5.245.21, and REPORT, Section 5.25.

### repHdrL

Type: string

Report left header. Appears at the upper left of each report page unless page formatting (rfPageFmt) is OFF. If combined length of repHdrL and repHdrR is too large for the page width, one or both will be truncated.

{{
  member_table({
    "units": "",
    "legal_range": "", 
    "default": "*none*",
    "required": "No",
    "variability": "constant" 
  })
}}

### repHdrR

Type: string

Report right header. Appears at the upper right of each report page unless page formatting (rfPageFmt) is OFF. If combined length of repHdrL and repHdrR is too large for the page width, one or both will be truncated.

{{
  member_table({
    "units": "",
    "legal_range": "", 
    "default": "*none*",
    "required": "No",
    "variability": "constant" 
  })
}}

### repLPP

Type: int

Total lines per page to be assumed for reports. Number of lines used for text (including headers and footers) is repLPP - repTopM - repBotM.

{{
  member_table({
    "units": "lines",
    "legal_range": "*x* ≥ 50", 
    "default": "66",
    "required": "No",
    "variability": "constant" 
  })
}}

### repTopM

Type: int

Number of lines to be skipped at the top of each report page (prior to header).

{{
  member_table({
    "units": "lines",
    "legal_range": "0 ≥ *x* ≥ 12", 
    "default": "3",
    "required": "No",
    "variability": "constant" 
  })
}}

### repBotM

Type: int

Number of lines reserved at the bottom of each report page. repBotM determines the position of the footer on the page (blank lines after the footer are not actually written).

{{
  member_table({
    "units": "lines",
    "legal_range": "0 ≥ *x* ≥ 12", 
    "default": "3",
    "required": "No",
    "variability": "constant" 
  })
}}

### repCPL

Type: int

Characters per line for report headers and footers, user defined reports, and error messages. CSE writes simple ASCII files and assumes a fixed (not proportional) spaced printer font. Built-in reports adapt to the specified line width, up to a maximum of 132 columns.

{{
  member_table({
    "units": "characters",
    "legal_range": "78 ≤ *x* ≤ 132", 
    "default": "78",
    "required": "No",
    "variability": "constant" 
  })
}}

### repTestPfx

Type: string

Report test prefix. Appears at beginning of report lines that are expected to differ from prior runs. This is useful for "hiding" lines from text comparison utilities in automated testing schemes. Note: the value specified with command line -x takes precedence over this input.

{{
  member_table({
    "units": "",
    "legal_range": "", 
    "default": "*none*",
    "required": "No",
    "variability": "constant" 
  })
}}

## TOP Autosizing

### doAutoSize

Type: choice

Controls invocation of autosizing phase prior to simulation.

{{
  member_table({
    "units": "",
    "legal_range": "YES, NO", 
    "default": "NO, unless AUTOSIZE commands in input",
    "required": "No",
    "variability": "constant" 
  })
}}

### auszTol

Type: float

Autosize tolerance.  Sized capacity results are deemed final when successive design day calculations produce results within auszTol of the prior iteration.

{{
  member_table({
    "units": "",
    "legal_range": "", 
    "default": ".005",
    "required": "No",
    "variability": "constant" 
  })
}}

### heatDsTDbO

Type: float

Heating outdoor dry bulb design temperature used for autosizing heating equipment.

{{
  member_table({
    "units": "°F",
    "legal_range": "", 
    "default": "*none*",
    "required": "No",
    "variability": "hourly" 
  })
}}

### heatDsTWbO

Type: float

Heating outdoor design dry bulb temperature used for autosizing heating equipment.

{{
  member_table({
    "units": "°F",
    "legal_range": "*x* ≥ 0", 
    "default": "derived assuming RH=.7",
    "required": "No",
    "variability": "hourly" 
  })
}}

CSE provides 3 mutually-exclusive methods for specifying cooling design conditions.  Each resulting design day is simulated repeatedly until results (e.g. equipment capacities) converge to stable values.  Multiple days are typically used to ensure the a range of temperatures and sun positions are considered.

- Design conditions.  One or more DESCONDs are specified.  DESCOND data is used to generate 24 hour design day weather data.
- Design days (from weather file).  One or more dates are specified.  Actual days from the weather file are simulated.
- Monthly design data.  Deprecated method using conditions found in ET1 format weather files.

### coolDsCond

Type: *list of up to 12 DESCONDs*

Specifies cooling design conditions for cooling autosizing.  A comma-separated list of up to 12 DESCOND names can be provided.  Each day will be simulated repeatedly using weather conditions generated from DESCOND values.

{{
  member_table({
    "units": "",
    "legal_range": "*name of DESCOND*", 
    "default": "*none*",
    "required": "No",
    "variability": "constant" 
  })
}}

### coolDsDay

Type: *list of up to 12 days*

Specifies cooling design days for cooling autosizing.  Each day will be simulated repeatedly using weather file conditions for that day.

{{
  member_table({
    "units": "dates",
    "legal_range": "", 
    "default": "*none*",
    "required": "No",
    "variability": "constant" 
  })
}}

### coolDsMo

Type: *list of up to 12 months*

Deprecated method for specifying design days for cooling autosizing.  Design conditions are taken from ET1 weather file header, however, the limited availale ET1 files do not contain design condition information.

{{
  member_table({
    "units": "months",
    "legal_range": "", 
    "default": "*none*",
    "required": "No",
    "variability": "constant" 
  })
}}


## TOP Debug Reporting

### verbose

Type: int

Controls verbosity of screen remarks. Most possible remarks are generated during autosizing of AIRHANDLER/TERMINAL-modeled zones; little or no effect on RSYS-modeled zones. TODO: document options

{{
  member_table({
    "units": "",
    "legal_range": "0 - 5", 
    "default": "1",
    "required": "No",
    "variability": "constant" 
  })
}}

The following dbgPrintMask values provide bitwise control of addition of semi-formated internal results to the run report file. The values and format of debugging reports are modified as required for testing purposes. <!-- TODO: document options -->

### dbgPrintMaskC

Type: int

Constant portion of debug reporting control.

{{
  member_table({
    "units": "",
    "legal_range": "", 
    "default": "0",
    "required": "No",
    "variability": "constant" 
  })
}}

### dbgPrintMask

Type: int

Hourly portion of debug reporting control (generally an expression that evaluates to non-0 only on days or hours of interest).

{{
  member_table({
    "units": "",
    "legal_range": "", 
    "default": "0",
    "required": "No",
    "variability": "hourly" 
  })
}}

### dbgFlag

Type: int

Allows passing an input value to ad-hoc debugging code.  No permanent use; no impact on results.

{{
  member_table({
    "units": "",
    "legal_range": "", 
    "default": "0",
    "required": "No",
    "variability": "subhourly" 
  })
}}

### doCoverage

Type: choice

Enables expression code coverage reporting.  Development aid.

{{
  member_table({
    "units": "",
    "legal_range": "NO, YES", 
    "default": "*NO*",
    "required": "No",
    "variability": "constant" 
  })
}}


**Related Probes:**

- @[top][p_top]
- @[weatherFile][p_weatherfile]
- @[weather][p_weather]
- @[weatherNextHour][p_weathernexthour]
