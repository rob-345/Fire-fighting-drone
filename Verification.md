# Verification of the original parts

Checked 19 December 2026. Scope covers the deployed original-parts subset. The full aircraft also contains bought parts, references and installation hardware. Results for this subset cannot establish complete aircraft clearance.

| Check | Result |
| --- | --- |
| SolidCraft 0.67.1 rebuild | 419 timeline features, 93 closed solids, zero feature errors or warnings |
| File dependencies | Zero external links. Embedded geometry is limited to EO-02, CP-04 and CP-05. |
| Correspondence to the saved assembly | All 93 solids matched by name, installed bounds and volume. The public copy reselects four vertical edges of the lower deck corner fillet. Its nominal radius remains 28 mm. |
| Static interference | 125 candidate pairs, 17 cleared by screening and 108 solid intersection tests. Zero overlaps, exclusions, skipped or inconclusive pairs. [Raw result](Interference.json) |
| Parameter test | Changing Wheelbase from 1,407 to 1,417 mm increased all six spars from 489 to 494 mm. The saved default remains 1,407 mm. |
| Neutral file | Open CASCADE read 93 valid STEP solids. Each matched its native counterpart within 0.001 mm on bounds and 0.001 mm³ on volume. |
| Source regeneration | CadQuery 2.8.0 regenerated EO-02, CP-04 and CP-05 without supplier CAD. Each output passed the same bounds and volume checks. |

## Reproduction

Open the native file and run the interference check with all bodies in the saved position. For a command-line check with SolidCraft installed, use the following commands from this directory.

```sh
solidcraft-cli eval --in "Original parts.sc" --json-out result.json
solidcraft-cli exec --in "Original parts.sc" inspect.interference '{"budget_s":300}'
solidcraft-cli eval --in "Original parts.sc" --param "Wheelbase=1417 mm" --json-out longer.json
```

## Limits

The mounting pitch parameter LatchPitch remains provisional at 46 mm. The prototype uses a 29 mm lower pitch. Confirm the actual kit on a common datum before fabrication. The mixed-generation hub reference and connector fits require separate checks. No moving assembly, thermal exposure, endurance or structural load was validated here.

[Parts list](Parts.md) · [Overview](README.md)

---

© 2026 [rob-345](https://github.com/rob-345/Fire-fighting-drone) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
