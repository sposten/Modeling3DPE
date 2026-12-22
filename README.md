# Modeling3DPE — The "Pro Enough" Guide to 3D Modeling

A friendly, practical, zero-gatekeeping guide to polygon and hard-surface modeling for games, film, web and renders, from "what is a vertex?" to a game-ready prop. Hands-on in Blender 5.3; the ideas carry over to Maya, 3ds Max, Cinema 4D and Houdini.

## Files in This Repository

- **[`pro-enough-3d-modeling-guide.md`](pro-enough-3d-modeling-guide.md)** — Full Markdown source (with Mermaid diagrams, tables, and exercises).
- **[`pro-enough-3d-modeling-guide.html`](pro-enough-3d-modeling-guide.html)** — Standalone, offline, print-ready HTML handout.
- **[`pro-enough-3d-modeling-guide.pdf`](pro-enough-3d-modeling-guide.pdf)** — Ready-to-share PDF version.
- **[`figures/`](figures/)** — Figures, and `make_figures.py`, the script that draws the SVG ones.
- **[`code/`](code/)** — The Tern-7 radio, built by script: `build_radio.py` (model, UVs, bakes, LODs, export), `render_figures.py` (the renders), `check_glb.py` (budget check, plain Python), `mesh_doctor.py` (lists mesh problems) and `first_nodes.py` (the geometry nodes example).
- **[`code/tern7/`](code/tern7/)** — The finished radio: three `.glb` levels of detail, its textures, and the build report.

## What's Inside

1. **Part 1: Foundations** — A 90-second history, what a mesh is, normals, winding and manifold, the tool landscape and licenses, Blender setup and navigation, units, scale and origins.
2. **Part 2: The Core Toolbelt** — References and blocking out, selection, extrude, inset and bevel, loop cut, knife, bridge and merge, the modifier stack, mirror, array and solidify, curves and text, geometry nodes.
3. **Part 3: Surfaces That Behave** — Topology, subdivision and support loops, hard-surface shading, booleans, UV unwrapping, texel density and packing, PBR materials, baking high to low.
4. **Part 4: The Tern-7, From Brief to Game-Ready** — One original field radio across eight sections: brief, blockout, high-poly, low-poly, UVs, bakes, LODs and export, hero render. Every number comes from the script.
5. **Part 5: Modeling in the Real World** — Budgets and LODs, lighting and rendering, rigging in outline, export formats and axis traps, file organization, asset licensing, portfolio and critique, and "My mesh is broken, now what?"
6. **Appendix A:** Cheat sheet (shortcuts, numbers, hand-over checklist).
7. **Appendix B:** A–Z Glossary.
8. **Appendix C:** Where to Learn More.
9. **Appendix D:** Answers to the Try It Yourself problems.

## Build

```bash
~/Claude/pe-guides-kit/.venv/bin/python ~/Claude/pe-guides-kit/build_guide.py pro-enough-3d-modeling-guide.md
```

Rebuild the radio and its renders (Blender 5.3, no window opens), and redraw the SVG figures:

```bash
blender --background --factory-startup --python code/build_radio.py -- --out code/out
blender --background --factory-startup code/out/tern7.blend --python code/render_figures.py -- --out code/out/renders
uv run --no-project --with numpy --with matplotlib python figures/make_figures.py
```

The renders come out as PNG; the guide uses JPEG copies named `figures/tern7_*.jpg`.

## Read It Online

The latest edition of every guide in the series is at **[proenough.com/guides](https://proenough.com/guides/)**.

## Suggest a Change

Corrections and improvements are welcome. [Open an issue](../../issues/new/choose) to flag a mistake, or send a pull request that edits `pro-enough-3d-modeling-guide.md` (the HTML and PDF are rebuilt after merging). See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the details.

## License

© 2026 Sam Posten, ProEnough LLC. Licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (see [`LICENSE`](LICENSE)). You're free to read, print, share, and adapt it, including for classes and workshops, as long as you credit "Sam Posten, ProEnough LLC (proenough.com)" and share adapted versions under the same license.
