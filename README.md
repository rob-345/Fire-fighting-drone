# Fire-fighting Drone

An open hardware project by [rob-345](https://github.com/rob-345) for a six-rotor firefighting research aircraft.

![Assembled hexacopter with six extended propellers, twin batteries on top and a loaded carrier between the landing skids](Assembled.jpg)

*Render of the full SolidCraft assembly with four 150 mm fire suppression balls. Some purchased components are shown as simplified models.*

## What's in the CAD files

**27 part codes · 93 installed solids · millimetres · Z up**

This engineering preview includes the original designs for the frame, landing gear, battery tray, four-position carrier, sensor bracket and onboard computer enclosure. The [supplier guide](Suppliers.md) links to the purchased components shown in the render.

![SolidCraft view of the six radial spars, centre plates, skids and carrier in the deployed position](Preview.png)

*The public CAD files show the custom parts in their installed positions. The gaps between the arm tubes and the centre plates accommodate the folding hinges.*

## Open the design

| File | Use |
| --- | --- |
| [Original parts.sc](Original%20parts.sc) | Edit the parametric design in SolidCraft. All six spars share one definition. No external CAD files are required. |
| [Original parts.step](Original%20parts.step) | Inspect or import the AP242 assembly in other CAD systems. |
| [mounts.py](mounts.py) | Regenerate the shared sensor bracket, compute mounting plate and vented cover from editable CadQuery source. |
| [Parts list](Parts.md) | Identify the 27 part codes and count the installed copies. |
| [Supplier guide](Suppliers.md) | Find product and CAD references for the purchased parts. |
| [Verification](Verification.md) | Review the measured results, reproduce the CAD checks and see which questions remain open. |

To regenerate the three custom mounts, install CadQuery 2.8.0 in a Python environment and run the following from the repository root. Choose a new output directory.

```sh
python3 mounts.py rebuilt
```

The script writes three STEP files in assembly coordinates and leaves the SolidCraft document unchanged.

## Engineering status

The published subset rebuilt with 93 closed solids. The static check found no overlaps among those solids. Purchased components, complete fastener sets, payloads and motion studies are outside that check.

The **25 kg takeoff mass is a target**. The complete aircraft still has unweighed equipment, and the empty carrier estimate exceeds its 800 g target. The full assembly review identified motor screw depth and connector seating issues. Confirm the hinge pattern and load capacity with physical samples before fabrication. Structural, thermal and flight testing remain open.

## Reuse and credit

Original mechanical design © 2026 [rob-345](https://github.com/rob-345/Fire-fighting-drone).

- The CAD files and design generator use the [CERN Open Hardware Licence v2, Permissive](LICENSE).
- The original documentation, images and check data use [Creative Commons Attribution 4.0 International](LICENSES/CC-BY-4.0.txt).
- The [attribution notice](NOTICE) and [author credit](AUTHORS.md) travel with the design. Third-party products, drawings and brands retain their own terms.

To verify a downloaded copy, run `shasum -a 256 -c SHA256SUMS` in the repository root.
