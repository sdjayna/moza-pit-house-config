# MOZA Pit House Config

Importable wheelbase profiles for MOZA Pit House.

## 2025 UK Santa Fe in BeamNG.drive

Download [2025-santa-fe-uk-r5-pro.mzpreset](presets/2025-santa-fe-uk-r5-pro.mzpreset) and import the file into the **R5 Pro** wheelbase presets in Pit House. Select the preset and set the BeamNG steering binding to **910°**. The preset is 455° each side, 910° lock to lock, which is 2.53 turns and matches the Santa Fe's 455.4° each way (910.8°). With the binding at 910°, the rim and the cockpit wheel stay one-to-one: they differ by 0.4° at each lock. In Pit House 1.4.2.7, Auto-Load Preset can select it when BeamNG.drive opens.

| Setting | Value |
| --- | ---: |
| Steering range, lock to lock | 910° |
| Game force feedback | 50% |
| Maximum output torque | 65% |
| Maximum wheel speed | 70% |
| Natural damping | 20% |
| Natural friction | 8% |
| Natural inertia | 140% |
| Added centring spring | 0% |
| Hands-off protection | On |

Auto-Load Preset associates the preset with BeamNG.drive, not with one car: the preset's `games` entry has an empty `cars` list. The setup applies to every vehicle in the game, so switch the preset off when driving another car.

On a flat surface in BeamNG 0.40.6.0, the calibrated rack swept 11.60 m at each lock, against Hyundai's 11.6 m reference, and reached 455.4° each way. [Santa Fe mod and driving validation](https://github.com/sdjayna/santa-fe-uk-beamng/blob/main/VALIDATION.md)

## Force feedback procedure

The wheel and the car should agree before the first drive.

1. Import the preset, select it for the R5 Pro, and set BeamNG's steering binding to 910°.
2. Stationary on flat ground, turn slowly to each lock. The rim stops at 455° each way and the cockpit wheel reaches 455.4° at the same moment. A rim that stops elsewhere means the binding is wrong.
3. At 90° and 180° rim input in both directions, compare the cockpit wheel angle with the rim. They should track one-to-one through the range.
4. Drive straight at 30-50 mph, then release the rim. Feel should build with speed and settle without oscillation. Hands-off protection is on.
5. If the rim oscillates or feels light, adjust damping, friction or force feedback strength in Pit House and repeat the straight-line check. Keep BeamNG's per-car force feedback settings at their defaults.

The 50% force feedback, 65% maximum torque, 20% damping, 8% friction and 140% inertia are a road-car estimate, not measurements against the real car. The measured parts are the 455.4° rack travel and the 11.60 m turning circle. Record the Pit House version and date beside each result.

Run `python -B -m unittest discover -s tests -v` to validate the preset archive and settings locally.
