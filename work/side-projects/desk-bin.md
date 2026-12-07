# Side Project: Desk Bin

**Date added:** 2026-12-07
**Status:** Modeled. Printing and testing TBD.

The brand new trash thing for my desk. Like the trash holder (`trash-holder.md`), it clamps onto the desk edge.

![Desk bin, front](../../sources/images/desk-bin/bin-render.jpg)
![Desk bin, back with the rails](../../sources/images/desk-bin/bin-back-render.jpg)

## Parts (from the files)
- **Bin:** about 230 mm wide, 110 mm tall, 90 mm deep (104 mm with the rails). Two sections: a trash section and a round bottle hole (78 mm across, 60 mm deep). Sides taper a little (3 degree draft) and the corners are rounded
- **Rails on the back:** a hooked lip along the top and a rib lower down, both running along the back
- **Clamp:** C shape that goes over the desk edge, with a hook on the back and a threaded hole in the bottom arm. About 77 x 70 x 28 mm
- **Screw:** knurled head so it is easy to twist by hand, 60 mm long, goes into the clamp's threaded hole
- **Pad:** round, 30 mm across and 6 mm thick, fits on the tip of the screw
- Made for a 1 inch (25.4 mm) thick desk

![Clamp](../../sources/images/desk-bin/clamp-render.jpg)
![Screw](../../sources/images/desk-bin/screw-render.jpg)
![Pad](../../sources/images/desk-bin/pad-render.jpg)

## Iteration
![Cross sections drawing with sizes](../../sources/images/desk-bin/bin-cross-sections-drawing.png)
![Before and after: 3 mm walls vs 2 mm walls](../../sources/images/desk-bin/bin-before-after.png)
![Cross sections, original vs new](../../sources/images/desk-bin/bin-cross-sections.png)

- When I was designing it, it was too expensive to print, so I made it thinner: walls went from 3 mm to 2 mm (user, 2026-12-07)
- Trash side floor is 2 mm. The block under the bottle hole is solid (prints as infill)
- The cross sections compare the original and the new bin: through the bottle block, a side cut of the bottle block, and a side cut of the trash section

## How it was modeled
- Not in Fusion this time: the bin is a Python script using CadQuery (`desk-bin/bin_model.py`). All the sizes are numbers at the top, so changing the desk thickness, wall or bottle hole size just means changing a number and running it again
- Who wrote the script and how: TBD (credit it if it isn't mine)

## Files
- `desk-bin/bin.stl`, `desk-bin/bin.step`, `desk-bin/bin_model.py`
- `desk-bin/clamp.stl`, `desk-bin/screw.stl`, `desk-bin/pad.stl`
- Note: `bin.stl` is saved standing on its end, so a slicer shows it 230 mm tall. Check that is the print direction I want

## Open questions
- How many clamps does it use?
- Printed yet? Filament colour?
- Does it replace the trash holder or is it a separate thing?
- What goes in the bottle hole (water bottle)?

Renders of the STL files were made for this page. The before/after picture was re-rendered from `bin_model.py` (run with 3 mm and 2 mm walls, the 2 mm one matches `bin.stl`), cut open through the trash side, because the original picture had see through faces. The cross section pictures came with the files.
