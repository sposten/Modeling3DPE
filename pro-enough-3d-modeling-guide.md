# The "Pro Enough" Guide to 3D Modeling

**By Sam Posten, ProEnough LLC** · [proenough.com](https://proenough.com) · Edition 1.0 (December 2026) · Free under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

Welcome! This guide is for anyone who has looked at a spaceship in a game, a gadget in a movie, or a suspiciously perfect product photo and thought, "Somebody *built* that. Could I?" Maybe you downloaded Blender once, met a gray cube and about four hundred buttons, and quietly closed it again. Maybe you're making a game and tired of using the same free crate as everyone else. Maybe you can model a bit, but your work shades strangely, your textures smear, and the game engine shows your chair lying on its back. All of that is in here.

3D modeling has a reputation for being either pure art or pure technical misery. It's really closer to carpentry. There are perhaps a dozen tools you use all day, a few habits that keep the joints square, and a finishing process that looks like magic until someone explains it. Nobody is born knowing what a "non-manifold edge" is. It takes about five minutes to learn.

That's what **Pro Enough** means here. You don't need to be a film studio's lead modeler. You need to be able to look at an object, plan it, build it cleanly, unwrap and texture it, and hand someone a file that works the first time they open it. This guide is about **polygon and hard-surface modeling**: props, furniture, machines, vehicles, buildings, gadgets. Three neighbors have their own guides. For precise, dimension-driven parts you'll manufacture, see *The "Pro Enough" Guide to 3D Printing & CAD*. For creatures, faces and anything squishy, see *The "Pro Enough" Guide to Organic Modeling & Digital Sculpting*. For models made from a text prompt, see *The "Pro Enough" Guide to Creating with AI*.

The guide is laid out in the order you'll need things. **Part 1** covers what a mesh actually is, which software to use, and how to get around in it. **Part 2** is the core toolbelt: selecting, extruding, beveling, modifiers and friends. **Part 3** is what separates "looks fine in my viewport" from "works everywhere": topology, shading, UVs, materials and baking. **Part 4** is our running scenario, **"The Tern-7,"** in which Priya builds an original field radio for her friend Alex's game, from a one-paragraph brief to a game-ready file. The radio is real: the script that builds it ships with this guide, and every triangle count in Part 4 came out of that script. **Part 5** is life with other people: budgets, rendering, rigging, exporting, licensing, critique, and a troubleshooting playbook for when your mesh breaks.

The hands-on tool is **Blender**, because it's free, runs on Mac, Windows and Linux, and does every job in this guide. The ideas carry straight over to Maya, 3ds Max, Cinema 4D, Houdini and the rest. The buttons move; the geometry doesn't.

*Last updated: December 2026, written against Blender 5.3. Menus, shortcuts, versions, prices and license terms change fast, so check the current Blender manual and each vendor's own page. How meshes, normals, UVs and baking work changes very slowly.*

---

## Part 1: Foundations

### 1. Why Model? (And the 90-Second History)

#### Why It's Worth Learning

Modeling is one of the few skills where you finish with a *thing*. Not a real one, granted, but you can walk around it, light it, put it in a game, animate it, or render it for a store that hasn't built it yet. The same model can go to a web page, a film shot and a headset.

It also changes how you see. After a month of modeling you'll catch yourself staring at a stapler, working out where its edges are rounded and how the two halves meet. Annoying at dinner parties, excellent for your work.

#### What Modelers Actually Make

| Field | What matters most | Typical worry |
|---|---|---|
| **Games** | Looks good while drawing fast, dozens of times a second | Triangle and texture budgets |
| **Film and TV** | Looks perfect up close, and deforms well | Clean subdivision surfaces |
| **Web and AR** | Small download | File size |
| **Product and architecture renders** | Accurate, beautiful in one image | Materials and lighting |
| **3D printing** | A closed, watertight solid | Wall thickness, holes in the mesh |

Notice that the *same* object would be built differently for each. "Is this a good model?" always means "good for what?" Keep that question handy; half the arguments on modeling forums are two people answering it for different jobs.

#### The 90-Second History

1. **1963: drawing with a computer.** Ivan Sutherland's Sketchpad at MIT let a person draw shapes on a screen with a light pen, and showed that interactive graphics were possible at all.
2. **1975: a teapot.** Martin Newell at the University of Utah needed a test object and described a teapot as smooth mathematical patches. The "Utah teapot" became the field's favorite test model and in-joke. The original pot is in the Computer History Museum.
3. **1978: smooth from simple.** Edwin Catmull and Jim Clark published a way to turn a blocky mesh of any layout into a smooth surface by repeatedly splitting it. You'll use it in §17, nearly fifty years later, by pressing one key combination.
4. **1997: subdivision goes to the movies.** Pixar used subdivision surfaces for the lead character of the short film *Geri's Game*, and later adopted them widely.
5. **2002: Blender goes free.** After the company behind Blender shut down, Ton Roosendaal launched a campaign to raise €100,000 and buy the code's freedom. It took seven weeks. Blender was released as open source on October 13, 2002.
6. **2017 onward: a common format.** glTF 2.0 gave the web, phones and engines a shared, compact format for finished models. It became an international standard in 2022.
7. **Today:** a free program on an ordinary laptop does what once needed a very expensive workstation. The bottleneck is no longer the tools. It's knowing what to do with them, which is why you're here.

> **Try It Yourself (10 mins):** Pick up something near you with at least three parts: a stapler, a game controller, a lamp. Without touching a computer, list the *simplest* shapes it's made of (boxes, cylinders, spheres). Then list five places where an edge you'd call "sharp" is really slightly rounded. You've just done the first two steps of modeling: blocking out, and noticing bevels.

### 2. What a Mesh Really Is

Everything in this guide is made of one thing. Understand the mesh and the tools stop feeling like spells.

#### Four Words

A **mesh** is a surface described by three kinds of parts:

- A **vertex** is a point in space: three numbers, X, Y and Z. (Plural: vertices.)
- An **edge** is a straight line joining two vertices.
- A **face** is a flat-ish patch bounded by a loop of edges. A face with three sides is a **triangle** (or "tri"), with four a **quad**, with more an **n-gon**. The word **polygon** covers them all.
- A **normal** is an arrow that says which way a face is pointing. More on that next section.

Think of a wire-frame lampshade. The solder joints are vertices, the wires are edges, and the paper panels are faces. There's nothing *inside*. A mesh of a brick isn't a brick; it's a brick-shaped paper lantern. That surprises people the first time they delete a face and see straight through.

![Four panels: the parts of a mesh, winding order, shared and open edges, and an edge with three faces](figures/mesh_anatomy.svg)

*Figure 1. The parts of a mesh. Panel A names them. Panels B, C and D show the ideas in §3: winding order, open edges and non-manifold edges.*

#### Everything Ends Up as Triangles

Your graphics card draws triangles. Quads and n-gons are a convenience for people; before anything reaches the screen, the software splits them up. A face with *n* sides becomes *n* − 2 triangles. So a quad is 2, and a 32-sided circle cap is 30.

That's why this guide counts **triangles**, not "polys." Blender's default cube has 8 vertices, 12 edges and 6 faces, and draws as 12 triangles. The default cylinder has 32 sides, giving 34 faces, but 124 triangles: 64 around the side, plus 30 for each cap.

> [!NOTE]
> "Poly count" is ambiguous. Some people mean faces, some mean triangles. When someone gives you a budget, ask which. If you can't ask, assume triangles.

#### What Else a Mesh Carries

Points and faces are only the skeleton. A finished mesh also carries **UV coordinates** (where each corner sits on a flat texture, §20), **material** assignments (which faces are metal, which are paint, §22), and sometimes **vertex colors** and **weights** for animation (§34).

#### Other Ways to Describe Shapes

Meshes aren't the only option. **NURBS** describe curved surfaces with exact mathematics; CAD programs and Plasticity use close relatives of them. **Voxels** are 3D pixels. **Curves** are lines you can give thickness (§14). Most of these get converted to a mesh in the end, because of that graphics card and its fondness for triangles.

> **Try It Yourself (5 mins):** Work these out on paper. (a) How many triangles is a 12-sided cylinder with both caps? (b) How many with *no* caps? (c) A cube has one corner sliced off, leaving a triangular face, and the three square faces it touched each gain a side. How many triangles is it now? Answers are in Appendix D.

### 3. Normals, Winding and Manifold: Which Way Is Out?

Most "my model is haunted" moments come from this section. Ten minutes here saves you evenings later.

#### Normals

A **face normal** is an arrow sticking straight out of a face. It tells the renderer which side is the outside, and how the face is angled to the light. A face pointing at the lamp is bright; one turned away is dark.

There are also **vertex normals** (more precisely, one normal per face corner), which the renderer blends across a face to fake a curve. §18 is all about those. For now: the *face* normal decides inside and outside.

#### Winding Order

How does the computer know which side is out? By the order the vertices are listed. Look at a face from the front and its corners run **counterclockwise**. From behind, the same list runs clockwise (Figure 1, panel B). That's called the **winding order**. Blender, glTF and most tools agree on counterclockwise for the front.

So "flipped normals" simply means a face's corners are listed in the wrong order. You see it as a face that looks like a hole in a game engine, because engines usually skip drawing the back of a face to save time. That's called **backface culling**.

Blender's own viewport shows both sides by default, which is kind of it and also a trap: the model looks fine to you and full of holes to everyone else.

**To check:** open the **Viewport Overlays** dropdown (top right of the 3D view, the arrow beside the two overlapping circles) and turn on **Face Orientation**. By default, front faces are tinted blue and back faces red. Hard to tell those apart? Good news: you're only looking for *mismatches*. Any face that's a different shade from its neighbors is a suspect, and you can confirm it by turning on the face normals display in the Edit Mode overlays, which draws an actual arrow. Follow the arrow.

**To fix:** in Edit Mode, press **A** to select everything, then **Shift+N** (Mesh ▸ Normals ▸ Recalculate Outside).

#### Manifold: Could You Build It?

A mesh is **manifold** if it could be the surface of a real, solid object. In practice, that means **every edge is shared by exactly two faces**. Things that break the rule:

- **An open edge** (one face): a hole, or a sheet with no thickness.
- **An edge with three or more faces**: an internal wall, like panel D of Figure 1.
- **Loose vertices and edges**: crumbs left over from deletion.

"Watertight" means nearly the same thing: pour water in and nothing leaks out.

Must every model be manifold? For 3D printing and reliable booleans (§19), yes. For a game prop, no. A leaf can be a single sheet, and hidden faces are often deleted on purpose. What matters is that every open edge is a *decision*, not an accident.

**To check:** in Edit Mode, with vertex or edge selection on, choose Select ▸ Select All by Trait ▸ **Non Manifold**. Anything that lights up deserves a look.

> [!TIP]
> When you press **E** to extrude and then change your mind, pressing Esc cancels the *move*, not the *extrude*. You now have a duplicate set of vertices sitting exactly on top of the old ones. This is probably the most common way beginners make a non-manifold mesh. Use undo (**Ctrl/Cmd+Z**), or clean up with **M** ▸ By Distance.

> **Try It Yourself (10 mins):** In Blender, Tab into the default cube, press **3** for face mode, select the top face, press **E**, then **Esc**. Tap **A**, then **M** ▸ By Distance, and read the message at the bottom of the screen. How many vertices did it remove? Why that number?

### 4. The Tool Landscape: What to Use and What It Costs

You'll hear strong opinions about software. Here's a calm one: **the tool matters far less than the first hundred hours in it.** Pick one, stay put.

#### The Main Players

| Tool | Best known for | License, in short |
|---|---|---|
| **Blender 5.3** | Everything in this guide, plus animation, video and more | Free and open source (GPL), including commercial work |
| **Autodesk Maya 2027** | Film and game animation pipelines | Subscription; free education access for eligible students |
| **Autodesk 3ds Max 2027** | Architecture, games, modifier-based modeling | Subscription, roughly \$255 a month or \$2,010 a year in the US; check current pricing |
| **Cinema 4D 2027** | Motion graphics | Sold through Maxon subscriptions |
| **Houdini 22** | Procedural everything, effects | Free *Apprentice* edition for learning; paid *Indie* and full versions |
| **Plasticity** | Fast hard-surface concepting with CAD-style solids | One-time purchase, about \$175 for Indie and \$299 for Studio, with 12 months of updates |
| **Blockbench** | Blocky, low-poly models | Free and open source (GPL) |
| **Substance 3D Painter** | Painting textures on a model, not modeling | Adobe subscription |

Autodesk also sells cheaper **Indie** licenses of Maya and 3ds Max, for people whose gross revenue is under \$100,000 a year, on projects worth no more than \$100,000. The 3ds Max one was about \$330 a year when this was written.

> [!IMPORTANT]
> **"Free" and "for learning" aren't the same.** Houdini Apprentice is non-commercial, caps render size, watermarks its output, and saves in its own file format. Education licenses usually forbid paid work. If there's any chance you'll sell what you make, read the license *before* you build it, not after.

You might also see old tutorials for **Modo**, a much-loved modeler. Its maker, Foundry, announced in November 2024 that it was ending development. The techniques in those tutorials are still excellent.

#### Why Blender for This Guide

It's free, it's everywhere, and it does the whole job: modeling, UVs, baking, materials, rendering and glTF export. The license covers the *program*, not your work. What you make in Blender is yours to sell.

Honest downsides: some studios standardize on Maya or Max and will want you to know them. Blender also moves quickly, so a three-year-old tutorial may show buttons that have moved. If that happens, press **F3** and search for the operation by name.

**LTS** ("long-term support") versions get fixes for two years without feature changes. Blender 5.2 is the current one, supported until July 2028. For a long project, an LTS version is the grown-up choice. For learning, use the newest.

#### Same Idea, Different Name

| In Blender | You may also hear |
|---|---|
| Subdivision Surface | TurboSmooth or OpenSubdiv (3ds Max), smooth preview (Maya) |
| Bevel | Chamfer |
| Mark Sharp | Hard edge, smoothing group boundary |
| Modifier stack | Deformers, history, generators |
| Edge loop, edge ring | The same, nearly everywhere |
| Join and Separate | Combine and Separate, Attach and Detach |

> **Try It Yourself (10 mins):** Write one sentence each: what do you want to *make*, who will *use* the file, and will *money* ever be involved? Use the table to pick a tool. Then promise yourself you won't switch for 90 days.

### 5. Setting Up Blender

Twenty minutes of setup prevents a surprising number of beginner questions.

#### Install It

Download Blender from **blender.org** (or your platform's official store). Avoid look-alike download sites. On a Mac you need Apple silicon for current versions; Blender 4.5 LTS was the last with an official Intel Mac build.

You don't need a monster computer. Modeling props is light work. Rendering is what eats graphics cards, and it can always run slower. What you *do* want is a mouse with a scroll wheel you can click. It's the best few dollars you'll spend on this hobby.

#### The First-Launch Tour

Blender opens with a cube, a light and a camera. Around them:

- **3D Viewport** (the big area): where you work.
- **Outliner** (top right): a list of everything in the scene.
- **Properties editor** (below it): tabs for render settings, the scene, the object, its modifiers, its material and so on.
- **Workspace tabs** (across the top): Layout, Modeling, UV Editing, Shading and others. They're only saved arrangements of the same windows. Nothing breaks if you're in the "wrong" one.
- **Status bar** (bottom): tells you what the mouse buttons do *right now*. Read it whenever you're lost. Nobody does, and it's brilliant.

Press **N** to show or hide the viewport's sidebar (exact position, dimensions) and **T** for the toolbar.

#### Settings Worth Changing

Open **Edit ▸ Preferences** (on a Mac, it's also in the Blender menu).

- **No number pad?** Under Input, turn on **Emulate Numpad**, so the top-row number keys switch views. The cost: 1, 2 and 3 no longer switch vertex, edge and face mode, so you'll click those icons instead.
- **No middle mouse button?** Turn on **Emulate 3 Button Mouse**, and Alt (Option) plus left-drag will orbit. The cost: it takes over some Alt+click shortcuts, including loop select. A real mouse is better.
- **More undo.** Raise the number of undo steps under System if your computer has memory to spare. Future you is grateful.

Then set the viewport to help you: in the overlays dropdown, turn on **Statistics**. Now vertex, face and triangle counts sit in the corner while you work.

#### Keys on Mac and Windows

This guide writes **Ctrl/Cmd** for "Ctrl on Windows and Linux, Command on Mac." On a Mac, Blender accepts Ctrl for these as well, so old tutorials still work. **Alt** is **Option** on a Mac. A few shortcuts are Ctrl on *every* system, mainly because macOS already uses the Command version; where you see plain **Ctrl** in this guide, use the Ctrl key.

On a Mac laptop, hold **fn** for the F-keys unless you've changed that in System Settings.

> [!WARNING]
> Shortcuts go to whatever window the mouse is **hovering over**, not the one you last clicked. If a key "doesn't work" or does something odd, look at where your pointer is. This one fact solves a surprising share of beginner problems.

#### Save Like You Mean It

Save with **Ctrl/Cmd+S**. Save a new numbered copy with **Ctrl+Alt+S** (Save Incremental, which is also in the File menu). Do the second one before anything drastic. Blender also keeps automatic backups, and File ▸ Recover offers the last session and auto-saves after a crash.

> **Try It Yourself (15 mins):** Install Blender, turn on Statistics, and add one of each: UV Sphere, Cylinder, Torus and Monkey (**Shift+A** ▸ Mesh). Click each and read its triangle count. Which is heaviest at default settings? (Appendix D has the numbers.)

### 6. Moving Around and Moving Things

Navigation should become as automatic as walking. Give it a week. Until then you'll drive like someone reversing a trailer, and so did everybody else.

#### The View

| To do this | Mouse | Trackpad |
|---|---|---|
| **Orbit** (circle around) | Middle-button drag | Two-finger drag |
| **Pan** (slide) | Shift + middle drag | Shift + two-finger drag |
| **Zoom** | Scroll wheel | Pinch, or Ctrl + two-finger drag |

You can also drag the **navigation gizmo**, the little ball of axes at the top right. Click a letter on it to look straight down that axis.

| View | Key |
|---|---|
| Front, right side, top | **Numpad 1**, **3**, **7** |
| Back, left, bottom | **Ctrl/Cmd** + the same keys |
| Perspective or orthographic | **Numpad 5** |
| Through the camera | **Numpad 0** |
| Zoom to selection | **Numpad .** (period) |
| Show everything | **Home** |
| Isolate selection ("local view") | **/** |

**Orthographic** view removes perspective, so parallel lines stay parallel. Use it for lining things up. **Perspective** is how eyes and cameras see. Use it for judging whether something looks good. Judging proportions in orthographic is a classic way to end up with a strangely fat car.

> [!TIP]
> Orbiting around nothing, or zoom stuck? Select what you're working on and press **Numpad .** (or View ▸ Frame Selected). The view recenters on it and everything behaves again.

#### Moving, Rotating, Scaling

Three keys do most of the work: **G** (grab, meaning move), **R** (rotate) and **S** (scale). Then:

1. Press the key.
2. Optionally press **X**, **Y** or **Z** to lock to an axis. Press **Shift** with the letter to lock *out* that axis (Shift+Z moves on the floor only).
3. Optionally type a number.
4. Click or press Enter to accept; right-click or Esc to cancel.

So **G Z 0.5 Enter** moves something up half a meter. **R X 90 Enter** tips it over. **S 2 Enter** doubles it. It's a tiny language: verb, direction, amount. Once it clicks, the on-screen handles start to feel slow.

Hold **Shift** while dragging for fine control. Hold **Ctrl** to snap in steps.

#### Object Mode and Edit Mode

**Tab** switches between them, and confusing the two is a rite of passage.

- In **Object Mode** you move whole objects around, like arranging furniture.
- In **Edit Mode** you change the mesh itself, like opening the furniture up with a saw.

If your new shape is somehow part of the old one, you added it in Edit Mode. If a tool is missing, check the mode menu at the top left of the viewport.

#### Snapping, Pivots and the 3D Cursor

- **Shift+Tab** toggles snapping; the magnet menu at the top chooses what to snap to. Vertex snapping is wonderful for butting parts together.
- **.** (period) opens the **pivot point** menu: scale around the selection's middle, around each item's own center, or around the 3D cursor.
- The **3D cursor** is a movable marker. New objects appear there. **Shift+S** gives a menu for sending the cursor to the selection, the selection to the cursor, or the cursor back to the world origin.

> **Try It Yourself (15 mins):** Build a table using only cubes and G, R, S with typed numbers. Make the top 1.2 m × 0.7 m × 0.04 m, and the legs 0.70 m tall. The default cube is 2 m on each side, so what do you type to scale one axis to 1.2 m? (Check yourself with the Dimensions fields in the **N** sidebar.)

### 7. Units, Scale and Origins

Scale mistakes are silent. The model looks perfect right up to the moment someone drops your coffee mug into a scene and it's the size of a house.

#### Model at Real Size

Blender's default is metric, and **1 Blender unit = 1 meter**. Keep it that way. Real-world size matters because lots of things quietly depend on it: light falloff, depth of field, physics, bevel widths, and whether your file fits with everyone else's.

To work in millimeters, go to **Scene Properties ▸ Units** and set **Length** to Millimeters. This changes what you *see and type*, not the underlying scale. Leave **Unit Scale** at 1 unless you have a specific reason.

Some sizes worth memorizing: a door is about 2 m tall, a table about 0.75 m, a chair seat about 0.45 m, a mug about 0.1 m. When in doubt, add a 1.75 m tall cylinder as a stand-in person and look at the two together.

#### Apply Your Scale

Here's a subtle one. Say you scale the default cube to a long plank in Object Mode. Blender remembers "it's a cube, stretched 5× along X." The mesh inside is still a cube. Then you add a bevel, and the bevel gets stretched 5× too.

The fix: **Ctrl/Cmd+A ▸ Scale** (Object ▸ Apply ▸ Scale). It bakes the stretch into the mesh and resets the object's scale to 1, 1, 1.

> [!IMPORTANT]
> **Apply scale before you bevel, unwrap, add modifiers or export.** If bevels look lopsided, UVs look squashed, or Solidify is thicker on one side, check the scale in the **N** sidebar first. If it isn't 1, 1, 1, you've found it.

Better still, scale in **Edit Mode** in the first place. That changes the mesh, so there's nothing to apply.

A *negative* scale, which comes from mirroring by scaling to −1, turns the mesh inside out when applied. Recent Blender versions correct the normals for you when you apply it. Other programs might not.

#### Origins

Every object has an **origin**, the small orange dot. It's the handle: the object rotates and scales around it, and a game engine places the object by it. Put it where a person would hold or place the thing:

- A prop that sits on a floor: **centered, at the bottom**.
- A door: **on the hinge**.
- A wheel: **at the axle**.

To set it, put the 3D cursor where you want it, then Object ▸ Set Origin ▸ **Origin to 3D Cursor**. Then move the whole object so the origin sits at the world's 0, 0, 0 before exporting.

#### Which Way Is Front?

In Blender, **Z is up**, and the convention is that a model's front faces **−Y**, so that Numpad 1 shows its face. Other programs disagree about which axis is up. The full unpleasantness is in §35. For now: face −Y, sit on Z = 0, and you'll be fine.

> **Try It Yourself (15 mins):** Add a cube. In Object Mode, scale it to 5× along X (**S X 5**). Add a Bevel modifier with a width of 0.2 m and look at the end edges. Now apply the scale and watch the bevel. Undo and redo a few times until you can see the difference clearly. That's the picture to remember.

## Part 2: The Core Toolbelt

### 8. References and Blocking Out

The biggest difference between a beginner's model and a professional's usually isn't technique. It's that the professional looked at forty pictures first.

#### Gather References

Your memory of a bicycle is wrong. (Try drawing one.) Collect images before you model:

- **The whole thing** from the front, side, back and top.
- **Close-ups** of joints, screws, handles and labels. This is where believability lives.
- **Something for scale**: a hand, a coin, a listed dimension.
- **Wear**: where paint rubs off, where dust collects.

For an original design, collect parts from several sources: this handle, that dial, this color scheme. Copying one product closely can create legal trouble (§37) and is less fun anyway.

Keep them all visible on one board. PureRef is a popular tool for this; a folder and a second window work too.

#### Put References in Blender

Drag an image into the viewport, or use **Shift+A ▸ Image ▸ Reference**. (*Background* is the same thing, but it stays behind your model.) Line up a front view with Numpad 1 and a side view with Numpad 3, and scale each until a known dimension matches a cube of the right size. In the image's object data tab you can lower its opacity and hide it in perspective view.

> [!NOTE]
> Photos have perspective, so a photo of the front is *not* a blueprint of the front. Shots taken from far away with a zoomed-in lens are the closest. Use photos for proportion and detail, and use measured dimensions when you have them.

#### Block Out First

A **blockout** is the model in its crudest form: cubes, cylinders, nothing else. No bevels. No details. You're answering three questions:

1. Are the **proportions** right?
2. Does the **silhouette** read? (Zoom out until it's thumb-sized. Can you still tell what it is?)
3. Is it the right **size** next to a person?

Think of it as the pencil sketch under a painting. Changing the width of a cube takes two seconds. Changing the width of a finished, beveled, unwrapped radio takes an afternoon.

#### Work Big to Small

```mermaid
flowchart LR
  A["References"] --> B["Blockout"]
  B --> C["Panels, handles"]
  C --> D["Bevels, screws"]
  D --> E["UVs, materials"]
  B -. "looks wrong? go back" .-> A
```

*Figure 2. Big to small. The dashed arrow is the cheap place to go backward, so use it.*

People see big shapes first, then medium, then small. If the big shape is off, no quantity of tiny screws will save it. A good rule: don't touch a detail smaller than a tenth of the object until the blockout has survived a night's sleep.

> **Try It Yourself (30 mins):** Choose an object on your desk and measure it with a ruler. Block it out at real size using no more than ten primitives. Then set a timer for one minute and compare it with the real thing at arm's length. Write down the *one* biggest mismatch and fix only that.

### 9. Selection Craft

Watch an expert model and you'll notice they spend less time using tools than *choosing what to use them on*. Fast selection is fast modeling.

#### The Three Modes

In Edit Mode, **1**, **2** and **3** switch between vertices, edges and faces. Shift plus the number allows more than one at a time.

#### The Selections Worth Knowing

| Selection | How |
|---|---|
| Everything / nothing / the opposite | **A** / **Alt+A** / **Ctrl/Cmd+I** |
| A box or a brush | **B** / **C** (scroll to resize; right-click or Esc to finish) |
| **Edge loop** | **Alt+click** an edge; add Shift for more |
| **Edge ring** (the rungs of the ladder) | **Ctrl+Alt+click** |
| Shortest path between two items | Click one, **Ctrl/Cmd+click** another |
| Everything connected | Hover and press **L**, or **Ctrl/Cmd+L** from a selection |
| Grow or shrink | **Ctrl/Cmd+Numpad +** or **−** |
| Things like this one | **Shift+G** (Select Similar: normal, area, material…) |
| By sharpness | Select ▸ **Sharp Edges** |
| By problem | Select ▸ Select All by Trait |

An **edge loop** is a run of edges going end to end, like a belt around a waist. An **edge ring** is the set of edges running *across* the belt. Loops run along; rings run across. Loop selection works by going straight through four-way crossings, which is why it stops dead at messy geometry. That's your first real reason to care about topology (§16).

#### Selecting Through the Model

By default you only select what you can see. Toggle **X-ray** with **Alt+Z** and box select grabs the far side too. This causes an equal and opposite pair of beginner bugs: moving the front of a box and leaving the back behind, or moving the back without realizing it. If the outcome depends on both sides, check X-ray first.

#### Hide What's in the Way

**H** hides the selection, **Shift+H** hides everything else, **Alt+H** brings it all back. Hidden parts are easy to forget about. If a mesh seems to have a hole that wasn't there before, press Alt+H before you panic.

#### Save a Selection

If you'll need the same faces again, store them. In Object Data Properties, **Vertex Groups** remember a set of vertices by name. Giving faces their own material slot works too, and you'll want those anyway.

> [!TIP]
> Select Similar is the great undersung tool. Need every screw head on a panel? Pick one face, **Shift+G ▸ Area**, and there they all are.

> **Try It Yourself (10 mins):** Add a UV Sphere and Tab in. (a) Select one ring of latitude (an edge loop around, like the equator). (b) Select one line of longitude. (c) Alt+click a longitude edge: how far does the loop go before it stops, and why there?

### 10. Extrude, Inset, Bevel: The Big Three

If you were allowed only three tools, you'd pick these. A huge share of hard-surface modeling is these three, over and over.

#### Extrude (E): Pull Out a Drawer

Select a face, press **E**, move the mouse, click. New side walls appear to connect the old outline to the new one. Type a number for an exact distance.

**Alt+E** opens a menu with useful variations. **Extrude Along Normals** pushes each face its own way, which is right for thickening a curved area. **Extrude Individual Faces** treats each selected face as its own drawer.

Extruding *inward* makes recesses. Extruding an edge makes a new face. Extruding a vertex makes an edge.

#### Inset (I): A Picture Frame

Press **I** on a face and it shrinks inside a border of new faces, like a mat around a photo. Hold Ctrl (or type) to control depth at the same time. Press **I** again *during* the operation to inset each face separately.

Inset then extrude is the most common two-step in the craft. Panel? Inset, extrude in a little. Button? Inset, extrude out. Window? Inset, extrude in, delete the back.

#### Bevel (Ctrl/Cmd+B): Nothing Is Perfectly Sharp

Look at any manufactured object and find an edge that's truly razor sharp. You won't. Edges are rounded, if only by half a millimeter, and that tiny curve catches the light. It's the thin highlight along an edge that tells your brain "real." **Models without bevels look fake even when everything else is perfect.** If you remember one art tip from this guide, that's it.

Select edges, press **Ctrl/Cmd+B**, and drag. While it's running:

| Press | To |
|---|---|
| **Scroll** or **S** | Change the number of segments |
| **P** | Change the profile (round, flat, or scooped) |
| **C** | Toggle Clamp Overlap |
| **M** | Change how width is measured |
| **H** | Toggle Harden Normals |

**Shift+Ctrl/Cmd+B** bevels vertices, which rounds the corners of a flat outline.

#### What Bevels Cost

Numbers from beveling every edge of a default cube in Blender:

| Bevel | Vertices | Faces | Triangles |
|---|---|---|---|
| None | 8 | 6 | 12 |
| 1 segment | 24 | 26 | 44 |
| 2 segments | 56 | 54 | 108 |
| 3 segments | 96 | 98 | 188 |

One segment nearly quadruples the triangles. For a render, who cares. For a game crate drawn five hundred times, you'll want one segment and some shading tricks (§18), or none and a baked normal map (§23).

#### When a Bevel Misbehaves

- **Lopsided:** unapplied scale (§7).
- **Stops early:** Clamp Overlap is protecting you from bevels that would collide. Somewhere there's a short edge.
- **Twisted corners:** messy geometry where several edges meet. Simplify first.

> [!TIP]
> After any operation, a small panel appears at the bottom left of the viewport with its settings. Adjust there instead of undoing and retrying. If it's collapsed, click it; **F9** brings it up at the pointer. It disappears as soon as you do something else.

> **Try It Yourself (20 mins):** Make a light switch plate from one cube. Scale it (in Edit Mode) to 0.07 × 0.01 × 0.115 m. Inset the front, extrude the middle in 1 mm, inset again, extrude the switch out 4 mm. Bevel the four outer edges of the front by 1 mm with two segments. How many triangles did you use?

### 11. Loop Cut, Knife, Bridge, Merge: The Supporting Cast

The big three make shapes. These four control the mesh in between.

#### Loop Cut (Ctrl/Cmd+R)

Hover over an edge, press **Ctrl/Cmd+R**, and a preview line runs all the way around the ring. Scroll for more cuts. Click once, slide it, click again. Right-click at the slide stage to leave it exactly in the middle.

Loop cuts only pass through quads. If the line stops short, that's where a triangle or n-gon is.

**G G** (press G twice) slides a selected loop along the surface without changing the shape. **Shift+Ctrl/Cmd+R** adds two loops, one on either side of the selected loop.

#### Knife (K)

Freehand cutting. Click to place points, **Enter** or Space to confirm, right-click to start a new line, Esc to give up. While cutting:

- **Shift** snaps to midpoints. **Ctrl** ignores snapping.
- **A** steps through angle constraints. **X**, **Y** and **Z** constrain to an axis.
- **C** cuts through to the far side.

The knife is honest but messy. Use it for the unusual cut, not the everyday one.

#### Bridge Edge Loops

Select two loops, then Edge ▸ **Bridge Edge Loops**, and Blender builds a tunnel between them. It's how you join a pipe to a hole or connect two halves. It's cleanest when both loops have the **same number of vertices**. If they don't, it copes by making triangles.

For filling: **F** makes a face from the selected vertices or edges. Face ▸ **Grid Fill** fills a loop with tidy quads when the count is even.

#### Merge (M) and Its Friends

**M** opens the merge menu: At Center, At Cursor, Collapse, At First or At Last (in vertex mode), and **By Distance**, which fuses vertices sitting on top of each other. Run By Distance whenever a mesh behaves strangely.

The opposites: **V** rips a mesh open along a selection, **Y** splits faces off while leaving them in the same object, and **P** separates them into a new one. **Ctrl/Cmd+J**, in Object Mode, joins objects.

#### Delete or Dissolve?

**X** *deletes*, leaving a hole. **Ctrl/Cmd+X** *dissolves*: it removes the edge or vertex and keeps the surface closed. If you want to simplify, dissolve. Mixing these up is the source of most accidental holes.

**J** connects two selected vertices with an edge across the face between them. F would make an edge too, but wouldn't split the face. Reach for J.

#### Built-In Loop Tools

For years, modelers installed an add-on called LoopTools for jobs like "turn this ragged loop into a circle." Recent Blender versions have these built in: To Circle, Flatten, Space Edge Loops Evenly, and (new in 5.3) Relax Edge Loops. Find them with **F3**. **To Circle** is magic: select a square patch of faces, run it, extrude in, and you have a clean round hole in a quad mesh.

> **Try It Yourself (20 mins):** Make a mug. Start with a 16-sided cylinder. Inset the top, extrude down for the inside. Add two loop cuts to the wall. On one side, extrude two faces out a little at the top and two at the bottom, then delete the end faces and bridge the holes to form a handle. If bridging fails, check that both loops have the same vertex count.

### 12. The Modifier Stack: Changing Your Mind for Free

A **modifier** changes a mesh without *really* changing it. The original stays simple underneath, and the effect is recalculated every time. It's the difference between writing on a photo and writing on a sheet of glass over it.

#### Why It Matters

Say you bevel forty edges by hand, then your art director says "a little softer." With hand bevels, you undo an hour of work. With a Bevel modifier, you change one number. **Non-destructive** workflow is a fancy phrase for that kindness to your future self.

#### Using It

Select an object, open the **Modifiers** tab (the wrench), click **Add Modifier**, or press **Shift+A** with the pointer over that tab. They're grouped into Edit, Generate, Deform, Normals and Physics.

Each has icons for showing it in Edit Mode, in the viewport and in renders. The drop-down menu has Apply. **Ctrl/Cmd+A** with the mouse over a modifier applies it too.

#### Order Is Everything

Modifiers run **top to bottom**, each working on the result of the one above. Think of dressing: socks then shoes. Same items, other order, very different day.

```mermaid
flowchart LR
  M["Mesh"] --> A["Mirror"]
  A --> B["Boolean"]
  B --> C["Bevel"]
  C --> D["Weighted Normal"]
  D --> E["Triangulate"]
```

*Figure 3. A dependable hard-surface stack. Bevel comes after the booleans so it can round the edges the cuts create.*

Put the bevel *above* the boolean and the cut edges stay razor sharp. Put the mirror *below* the bevel and you may get a beveled seam down the middle of your model.

#### The Ones You'll Use Most

| Modifier | Does | Section |
|---|---|---|
| **Mirror** | Builds the other half | §13 |
| **Array** | Repeats things | §13 |
| **Solidify** | Gives a sheet thickness | §13 |
| **Bevel** | Rounds edges, by angle or by hand-picked weight | §10, §18 |
| **Boolean** | Cuts, joins, intersects | §19 |
| **Subdivision Surface** | Smooths | §17 |
| **Weighted Normal** | Fixes shading | §18 |
| **Decimate** | Removes triangles | §32 |
| **Shrinkwrap** | Wraps one mesh onto another | Decals, straps |
| **Triangulate** | Freezes the triangles | §23 |

#### When to Apply

Apply a modifier when you must edit its *result*: manual cleanup, UV unwrapping details a modifier created, or sending the model to someone else. Before you do, save an incremental copy, or duplicate the object into a collection called "backup" and hide it. Exporters can apply modifiers for you on the way out, so you often don't need to do it yourself.

> [!CAUTION]
> Applying throws away the ability to change that step. The moment right before applying your booleans is the most valuable save in the whole project. Make it a separate file.

> **Try It Yourself (15 mins):** Add a cube and a cylinder that pokes through it. Give the cube a Boolean (difference, with the cylinder as its object), then a Bevel (0.05 m). Hide the cylinder. Now drag the Bevel above the Boolean. What changes? Drag it back, then move the cylinder and watch everything update.

### 13. Mirror, Array, Solidify: Let the Computer Do the Boring Half

Most manufactured things are symmetrical, repetitive, or made of sheets. Conveniently, there's a modifier for each.

#### Mirror

1. Model one half only. In Edit Mode, add a centered loop cut, then delete one side.
2. Add a **Mirror** modifier. X is the default axis.
3. Turn on **Clip**, so vertices on the center line stick there instead of drifting apart or crossing over.

It mirrors across the object's **origin**. If your mirror image shows up somewhere strange, the origin is off-center (§7). You can instead choose a **Mirror Object**: an empty at the center of a car lets all four wheels mirror properly from one.

Real objects are rarely *perfectly* symmetrical. Build with Mirror, then apply it and add the asymmetries: a logo, an antenna on one side, the dent. The Tern-7's four rubber bumpers are one bumper mirrored twice; its front panel isn't symmetrical at all.

#### Array

For fence posts, stair treads, keyboard keys and vents. Blender 5.0 replaced the old Array with a newer one based on geometry nodes (the old one is still there as *Array (Legacy)*). The new one can repeat in a **Line**, around a **Circle**, along a **Curve**, or by a **Transform**.

- **Count** sets how many. The default offset is *relative*, so 1.0 means "one object-width apart."
- For bolts around a flange, choose Circle and pick the axis.
- **Merge** fuses copies where they touch.
- It can also randomize each copy's position, rotation and scale. A touch of this makes planks and books look real.

#### Solidify

Turns a flat sheet into a panel with thickness. Great for sheet metal, paper, tent fabric and car bodies.

- **Thickness** is in scene units, *if* scale is applied.
- **Offset** decides which way it grows: −1 inward, 1 outward, 0 both.
- **Even Thickness** keeps sharp corners from thinning. Usually turn it on.

#### Screw, for Round Things

The **Screw** modifier spins an outline around an axis, like a potter's wheel. Draw half the silhouette of a wine glass from edges, add Screw, and there's your glass. Set the screw height to 0 for a plain spin. This is called a **lathe** elsewhere. The Tern-7's telescopic antenna is an outline of just 12 points spun around.

> [!TIP]
> Combine them. One fence plank, plus Array, plus a second Array for the rails, is an entire fence built from about 12 triangles you actually have to maintain. If the plank changes, every plank changes.

> **Try It Yourself (25 mins):** Build an office-style wall clock: a cylinder body, a Circle array of 12 hour marks (one small cube, offset from the center), and a hand modeled as a flat plane with Solidify. Then change your mind and give it 60 minute marks. How long did that change take?

### 14. Curves and Text: Cables, Pipes and Labels

Some shapes are miserable to build from cubes and trivial with a curve. If it's long and thin and bends, stop extruding.

#### Curves in Two Minutes

**Shift+A ▸ Curve ▸ Bézier** adds a line with two control points, each with **handles** that steer it, as in any vector drawing program. In Edit Mode: **E** extrudes a new point, **V** changes the handle type (Automatic is friendly, Vector makes straight corners), and **Alt+S** changes the thickness at a point.

A curve has no surface until you give it some. In the curve's Object Data tab, under **Geometry ▸ Bevel**, raise **Depth**. Your line becomes a pipe. Instead of a round profile, you can pick another curve as the profile: a rectangle for a strap, or a fancy outline for molding.

#### Watch the Resolution

Curves turn into a *lot* of geometry quietly. The default one-segment Bézier with a round bevel converts to 144 faces. Setting **Resolution** to 4 along the curve and to 1 for the bevel gives 24 faces, for the same cable. On a distant prop, nobody can tell.

| Setting | Controls | Default |
|---|---|---|
| Resolution Preview U (under Shape) | Slices along each segment | 12 |
| Resolution (under Bevel) | Roundness of the pipe | 4 |

#### Convert to Mesh

To unwrap or boolean a curve, turn it into a mesh: Object ▸ **Convert** ▸ Mesh. As with applying a modifier, keep a copy of the original curve.

#### Text

**Shift+A ▸ Text**, then Tab in to type. In its data tab, **Extrude** (under Geometry) gives it depth. Choose a font under Font. Before you use one in something you'll sell or share, check the font's license; many "free" fonts are for personal use only.

Text converts to a mesh too, and it's a mess: long skinny triangles and n-gons all over. There are three sane ways to use it:

1. **For a render:** leave it as text. Who cares about its wireframe?
2. **For a game model:** put it in the *texture*. Model it on the high-poly, bake it down. The "TERN 7" label in Part 4 costs zero triangles this way.
3. **Engraved in a real surface:** use it as a boolean cutter, and budget time for cleanup.

> [!NOTE]
> Hanging cables follow a specific curve (a catenary), but nobody checks. A Bézier curve with a gentle sag looks right. What *does* look wrong is a cable that's perfectly straight, or one that leaves its plug at a sharp angle.

> **Try It Yourself (20 mins):** Make a desk lamp's power cord: a Bézier curve with four or five points that droops off a table edge and wanders across the floor. Give it a 6 mm diameter (so what's the Depth, which is a radius?). Note the triangle count with Statistics, then lower both resolutions until you can *just* see the change from a normal viewing distance.

### 15. Geometry Nodes for Beginners

Geometry nodes are modifiers you build yourself. Instead of modeling a bookshelf, you describe "*this many* shelves, *this far* apart," and get a bookshelf with sliders.

#### Do You Need Them?

Not to be a good modeler. Learn them when you catch yourself making the same thing with small changes for the third time, or scattering hundreds of things by hand. Until then, know what they can do, and use the ones Blender ships with. (You already have: the new Array *is* a geometry nodes setup.)

#### The Idea

Geometry flows through wires from left to right. Each box, a **node**, does one job. It's a factory line: parts come in, each station does one thing, and a product rolls off the end.

#### Your First One: A Row of Bars

We'll build a speaker grille with an adjustable number of bars.

1. Add any mesh object. Open the **Geometry Nodes** workspace.
2. Click **New** in the node editor's header. You get a *Group Input* wired to a *Group Output*, meaning "do nothing."
3. **Shift+A** adds nodes. Add **Mesh Line** (a row of points), **Cube**, and **Instance on Points**.
4. Wire Mesh Line's mesh into *Points*, and Cube's mesh into *Instance*. Wire the result to Group Output.
5. Set the cube's size to 0.078 × 0.006 × 0.004 m, and the line's offset to 0.009 m on Z.
6. Drag from Mesh Line's **Count** to the empty socket on Group Input.

That last step is the good part. "Count" now appears as a number in the modifier's panel, and anyone can use your tool without ever opening the nodes.

```mermaid
flowchart LR
  I["Group Input: Count"] --> L["Mesh Line"]
  L --> P["Instance on Points"]
  C["Cube"] --> P
  P --> R["Realize Instances"]
  R --> O["Group Output"]
```

*Figure 4. A grille in six nodes. Change Count and the row rebuilds itself.*

This guide's repository has the same setup as a script, `code/first_nodes.py`. Running it with 9 bars gives 54 faces, and with 14 bars, 84. (Six faces a bar, as you'd hope.)

#### Instances, and Why They're Clever

Those bars aren't copies. They're **instances**: one cube, drawn in many places. A thousand instanced rocks take about as much memory as one. **Realize Instances** turns them into real mesh. You need that before some operations, such as a boolean or a merge, and it's why the diagram has one at the end. If you only want to look at it or render it, leave it out.

**Alt+D** does something similar by hand: a linked duplicate shares its mesh with the original, so editing one edits all.

#### Good Next Projects

Scatter pebbles on a plane (try the ready-made **Scatter on Surface** modifier first), run bolts along an edge, or build a fence that follows a curve. The nodes vary, but the shape of the solution is nearly always the same: **make points, put things on the points, vary them a little.**

> **Try It Yourself (30 mins):** Build the grille above. Then expose the bar *spacing* as a second input. (Hint: Mesh Line's Offset is a vector, so you'll want a **Combine XYZ** node between it and the input.) If your grille is 0.094 m tall with 4 mm thick bars, how many bars fit at 9 mm spacing?

## Part 3: Surfaces That Behave

### 16. Topology: Quads, Poles, Edge Flow and an Honest Word About N-gons

**Topology** is how a mesh is *connected*, as opposed to what shape it is. Two models can look identical and have completely different topology, like two houses with the same paint and very different plumbing.

#### Why People Love Quads

- **Loops work.** Loop cuts, loop select and edge slides all travel through quads.
- **Subdivision works.** It turns every quad into four tidy quads (§17).
- **Bending works.** A grid of quads folds predictably.
- **You can read it.** Clean quads show the form at a glance.

Quads are for *you*, the person editing. The graphics card will make them triangles anyway.

#### Edge Flow

**Edge flow** means edges run along the shape's natural lines: around an eye, along a fender, around a pipe. Good flow puts edges where the surface *changes* and leaves flat areas empty. A quick test: does every edge either define the silhouette, support a curve, or connect something that does? If not, dissolve it.

#### Poles

In a perfect grid, four edges meet at every vertex. Anywhere that isn't true is a **pole**. You can't avoid them: a cube has eight 3-poles, one at each corner. The skill is choosing where they go.

![Four patches: a regular four-way vertex, a three-pole, a five-pole, and two n-gons surrounding a round hole](figures/poles.svg)

*Figure 5. A regular vertex, a 3-pole, a 5-pole, and a flat face where two n-gons are perfectly fine. Squares mark the poles.*

- Put poles in **flat or hidden** areas, where a slight pinch won't show.
- Avoid them on tight curves, shiny surfaces and places that bend.
- Avoid poles with six or more edges on anything you'll subdivide. The exception is the tip of a sphere or cone, where you're stuck with one.

#### N-gons, Honestly

You'll read that n-gons are forbidden. The truth depends on the job:

| Situation | N-gons? |
|---|---|
| Flat face on a hard-surface prop | **Fine.** It'll be triangulated anyway |
| Flat face, not subdivided, in a render | **Fine** |
| Curved surface | **No.** You can't control how it's split, and the shading shows it |
| Anything you'll subdivide | **Mostly no.** It works, but it pinches |
| Anything that bends in animation | **No** |
| The final exported game mesh | **Triangulate it yourself** first (§23) |

The Tern-7's front panel has a large n-gon with two holes in it. It's flat, it never bends, and it's triangulated before export. Making it all quads would take an hour and change nothing anyone could see.

Triangles get similar treatment. On a flat surface, or tucked at the end of a shape, they're harmless.

> [!TIP]
> Want to find them? Select ▸ Select All by Trait ▸ **Faces by Sides** selects every face with, say, more than four sides. **Poles by Count** does the same for poles.

> **Try It Yourself (15 mins):** (a) How many poles does a cube have, and of what kind? (b) If you add one loop cut around its middle, how many poles are there now? (c) Add a Monkey head and use Faces by Sides to count its triangles. Where did the artist put them, and why there?

### 17. Subdivision Surfaces and Support Loops

Subdivision is how you get car bodies, helmets and headphones: shapes that are smooth but still controlled. You build a simple cage, and the computer rounds it off.

#### What It Does

A **Subdivision Surface** modifier splits every quad into four and nudges the points toward an average, over and over. It's Catmull and Clark's method from 1978. In Object Mode, **Ctrl/Cmd+1** adds it at level 1, **Ctrl/Cmd+2** at level 2, and so on.

It grows fast. Each level multiplies the faces by four:

| Level | Faces on a cube | Triangles |
|---|---|---|
| 0 | 6 | 12 |
| 1 | 24 | 48 |
| 2 | 96 | 192 |
| 3 | 384 | 768 |
| 4 | 1,536 | 3,072 |

Two levels is usually enough while working. If your computer starts to wheeze, check whether you've got level 5 on something.

#### Support Loops

Subdivide a cube and it becomes a ball-ish blob. To keep edges crisp, add extra loops close to them. These are **support loops** (also "holding edges"). The closer the loop is to the edge, the tighter the corner.

![Three cross-sections: with no support loops the square becomes round; with distant loops it has soft corners; with close loops it has crisp ones](figures/support_loops.svg)

*Figure 6. A square bar after subdivision, in cross-section. The dashed line and small squares are the cage you model; the solid curve is what you get. These are computed, not sketched.*

Imagine a tent. The cage is the poles, the surface is the fabric. One pole in the middle gives a gentle slope. Two poles close together give a sharp ridge.

#### Three Ways to Keep an Edge

1. **Support loops.** Most control, works everywhere, but adds loops that run all the way around the model.
2. **A bevel before the subdivision.** Bevel ▸ Subdivision in the stack, with two segments and a profile of 1, creates support loops automatically at every sharp edge.
3. **Edge crease** (**Shift+E**). Tells subdivision to pull tight to that edge without extra geometry. Quick and clean, but a full crease is *razor* sharp, and not every other program reads creases.

A mix is normal: creases while exploring, real loops for the final.

#### When Not to Subdivide

Subdivision is brilliant for smooth, flowing forms and overkill for a filing cabinet. For boxy hard-surface props, bevels plus good normals (§18) give the same look with far fewer faces. That's why the Tern-7 doesn't use it at all.

> [!NOTE]
> A 6-sided cylinder won't become a good circle under subdivision without some care, and 8 sides is a common minimum. More sides means closer to round, and it's better to start with enough than to fight a lumpy one later.

#### Common Trouble

- **Pinching or a star-shaped dent:** a pole or n-gon on a curve. Move it to somewhere flat.
- **Wobbly surface:** unevenly spaced loops. Use the built-in "space evenly" or "relax" tools.
- **A corner that's rounder than its neighbors:** support loops are needed in *all three* directions around a corner.

> **Try It Yourself (25 mins):** Make a game-controller-ish shape from a cube with a Mirror and a level-2 subdivision. Rule: at most 60 faces in the *cage*. If the cage has exactly 60 quads, how many faces does the subdivided surface have at level 2? How many triangles?

### 18. Hard-Surface Shading: Why Your Flat Panel Looks Like a Pillow

You've built a lovely box with rounded edges. You press Shade Smooth. Suddenly the flat sides have greasy gradients all over them. Welcome to the club. This section is the cure.

#### Flat, Smooth and the Lie Between

With **flat shading**, each face is lit as one plane, so you see every facet. With **smooth shading**, the renderer blends the normals from corner to corner, so a 32-sided cylinder *looks* round. It's a trick: the outline still has 32 corners. Only the lighting is smooth.

The trouble comes at a 90° corner. A smooth-shaded vertex there averages the top and side directions, so the light believes your box is a pillow.

![Three rounded corners with their normals: flat, smooth with averaged normals, and smooth with weighted normals, each with a strip showing the resulting shading](figures/normals.svg)

*Figure 7. The same beveled corner, shaded three ways. The arrows are vertex normals. The strips show brightness along the surface from top to side; dashed lines mark the bevel. In the middle one, the gradient leaks onto the flat faces. On the right it stays in the bevel, where it belongs.*

#### Fix 1: Mark Some Edges Sharp

A **sharp** edge tells the renderer not to blend across it. Select edges and use Edge ▸ **Mark Sharp**.

Marking by hand is tedious, so use an angle. In Object Mode: Object ▸ **Shade Auto Smooth**. It smooths everything except edges steeper than a threshold, 30° by default. Behind the scenes it adds a modifier named **Smooth by Angle**, kept at the bottom of the stack. You can change the angle there.

> [!NOTE]
> Older tutorials tell you to tick "Auto Smooth" in the mesh's Normals panel. That checkbox was removed in Blender 4.1. The menu item above is its replacement.

#### Fix 2: Bevel, Then Weight the Normals

Sharp edges give you a hard line with no highlight. For that real, machined look:

1. Bevel the edges (one segment is often plenty).
2. Object ▸ **Shade Smooth**.
3. Add Modifier ▸ Normals ▸ **Weighted Normal**, and turn on **Keep Sharp** if you've marked any edges.

Weighted Normal lets *big faces win*. A large flat panel keeps its normals perfectly straight, and the small bevel soaks up all the blending. The bevel shades like a smooth curve though it's only one flat strip. Artists call this **face-weighted normals**, and it's how game props look high-detail on a budget.

> [!IMPORTANT]
> **Order matters.** Weighted Normal has no visible effect on flat-shaded faces, so shade smooth first. And running Shade Smooth again *after* you've applied the modifier can wipe out its work. The Tern-7 script hit both problems while it was being written.

The Bevel modifier's **Harden Normals** option does a similar job in one step. Try both; keep the one that looks right.

#### Custom Normals Travel With the File

Weighted normals are stored as **custom split normals**. glTF exports them. FBX does as well, if the receiving program is set to *import* normals rather than recalculate them. If your model looks perfect in Blender and puffy in the engine, that's the setting to look for.

#### How to Look for Problems

In the viewport's shading dropdown, choose **MatCap** and pick a shiny one. Then slowly orbit. On a good surface, the reflection glides. On a bad one, it hitches, pinches or swims. Trust that over any wireframe.

> **Try It Yourself (20 mins):** Make four copies of a beveled cube (0.1 m bevel, one segment): (1) shade flat, (2) shade smooth, (3) shade auto smooth at 30°, (4) shade smooth plus Weighted Normal. Look at all four with a shiny MatCap. Predict first: which edges will be sharp in number 3, given that a one-segment bevel turns a 90° corner into two bends of how many degrees each?

### 19. Booleans and Cleanup

A **boolean** combines two solids. **Difference** cuts one from the other, **Union** joins them, **Intersect** keeps only the overlap. They're cookie cutters, and they'll save you hours, provided you wash up afterward.

#### Using One

Add a **Boolean** modifier to the object being cut, choose the operation, and pick the cutter. Then change the cutter's viewport display to Wire or Bounds (Object Properties ▸ Viewport Display ▸ Display As), and hide it from renders. Keep cutters in their own collection.

#### Which Solver?

| Solver | Use when |
|---|---|
| **Exact** (the default) | Almost always. Handles tricky, touching and overlapping cases best |
| **Float** | You need speed and the shapes are simple. Called "Fast" in older versions |
| **Manifold** | Both meshes are truly closed. It's the fastest, and it refuses anything else |

#### What It Leaves Behind

Cutting one default 32-sided cylinder through a cube gives 40 faces and 144 triangles. The two pierced faces are each split into a pair of big n-gons, joined by two "bridge" edges running from the hole to the outline. That's completely legal, and on a flat face it's harmless. It becomes a problem when:

- **You bevel it.** The bevel can slide along those bridge edges in odd directions.
- **It's on a curve.** N-gons on curves shade badly.
- **The cut almost touches another edge.** You get slivers, and slivers break bevels.

#### The Cleanup Routine

1. **M ▸ By Distance**, with a tiny distance, to fuse near-duplicates.
2. Mesh ▸ Clean Up ▸ **Degenerate Dissolve** to remove zero-size edges and faces.
3. Mesh ▸ Clean Up ▸ **Limited Dissolve** if the cut chopped a flat face into needless pieces.
4. Connect stray points with **J**, or redirect bridge edges into corners.
5. Look with a shiny MatCap. Only fix what you can *see*.

That fifth step deserves emphasis. You can spend a whole day making a flat face into perfect quads that nobody will ever notice.

#### When Booleans Fail

Nothing happened, or everything vanished? In order of likelihood:

1. **The cutter isn't closed**, or is inside out. Recalculate its normals and check for non-manifold edges.
2. **The cutter crosses itself.** Too large a bevel on a small shape does this.
3. **Two faces lie in exactly the same plane.** Push the cutter a hair past the surface. Always let cutters stick out farther than needed.
4. **Unapplied or negative scale.**

> [!TIP]
> Cut recesses with cutters that extend well *out* of the front of the object. The Tern-7's speaker cutter goes 5 mm deep and sticks out 10 mm in front. There's no coplanar face to confuse anything.

> **Try It Yourself (20 mins):** Cut a round hole through a cube, then add a Bevel modifier below the boolean. Slowly move the cylinder toward one edge of the cube. At what point does the bevel start to break? Now switch off Clamp Overlap and look at what it was protecting you from.

### 20. UV Unwrapping: Wrapping Paper in Reverse

A texture is flat. Your model isn't. **UV unwrapping** is how the flat picture finds its way onto the shape. It has a terrible reputation, mostly earned back when it was much harder.

#### The Idea

Take a cardboard box, cut along some edges, and flatten it. You now have a flat pattern where every bit of cardboard matches a bit of box. That's a UV map. Why "U" and "V"? Because X, Y and Z were taken.

Each flattened piece is an **island**. The edges you cut are **seams**. Everything normally fits in one square running from 0 to 1 both ways, whatever the texture's size in pixels.

#### The Trade-off

A sphere can't be flattened without stretching or cutting; ask any mapmaker. So you're always balancing:

- **More seams:** less distortion, but more visible joints and more wasted space.
- **Fewer seams:** easier to paint across, but stretchier.

#### Where Seams Go

1. **Where nobody looks:** undersides, backs, inside recesses.
2. **Where there's already a hard edge.** The joint is hidden by the corner.
3. **Where materials change**, such as metal meeting rubber.
4. **Behind something else.** The Tern-7 hides four seams underneath its rubber bumpers.

> [!IMPORTANT]
> A rule worth memorizing if you'll bake normal maps: **every hard (sharp) edge should also be a UV seam**, with a gap between the islands. The reverse isn't required: a seam can sit happily on a smooth edge. Break this rule and you get thin lines along your edges in the bake.

#### Doing It

1. **Apply scale** (§7). Really.
2. In Edit Mode, select the edges to cut, then Edge ▸ **Mark Seam**.
3. **A** to select all, then **U** ▸ Unwrap. *Angle Based* and *Conformal* suit most things; *Minimum Stretch* is good for organic shapes and takes a little longer.
4. Open the **UV Editing** workspace and look.
5. Add a **checkerboard**: make a new image, set its Generated Type to UV Grid or Color Grid, and put it on the model.

Now read the checks. They should be **square** (not stretched) and the **same size** everywhere. The UV editor's overlays also have **Display Stretch**, which tints distorted areas; compare neighboring shades rather than relying on the colors.

#### The Shortcuts

- **Smart UV Project** (in the U menu) cuts by angle automatically. Great for boxy props, backgrounds and quick tests. It makes many small islands, so it isn't great for painting.
- **Follow Active Quads** turns a strip of quads into a straight ribbon. Perfect for pipes, belts, tires and roads.
- **Project from View** maps what you see. Good for decals and flat fronts.
- **P** pins points so they stay put when you unwrap again.

A cylinder is the classic lesson: seam around each cap, plus one straight line down the side. You get two circles and a rectangle, like a soup can and its label.

> **Try It Yourself (25 mins):** Unwrap the mug from §11. How few seams can you use and still have a checkerboard that looks square everywhere? Then answer without the computer: when a cube is cut and unfolded into the usual cross shape, how many of its 12 edges become seams, and how many stay connected?

### 21. Texel Density and Packing

Two props sit side by side in a game. One is crisp, the other is blurry. Same texture size. What happened? **Texel density.**

#### What It Is

A **texel** is a pixel of a texture. **Texel density** is how many texels cover each centimeter (or meter) of surface. If everything in a scene has about the same density, it looks consistent. If one thing has a quarter of its neighbors' density, it looks like it wandered in from another game.

$$\text{density} = \text{texture size} \times \sqrt{\frac{\text{UV area used}}{\text{surface area}}}$$

The UV area is a fraction of the square, from 0 to 1. The Tern-7 has 1,640 cm² of surface, uses 0.618 of a 1024-pixel texture, and so gets

$$1024 \times \sqrt{\frac{0.618}{1640}} \approx 19.9 \text{ pixels per centimeter.}$$

#### What to Aim For

It depends on how close the camera gets. Some rough, common starting points:

| Use | Pixels per cm |
|---|---|
| Third-person game, general props | 5 |
| First-person game, general props | 10 |
| Held in the hands, right at the camera | 20 to 40 |
| Film close-ups | As much as needed, often over many textures |

If you're on a team, someone has already picked a number. Ask. If you're alone, pick one and write it down.

Not everything on the model needs equal treatment. Give the logo and the dial a little more. Give the underside less.

#### Packing

**Packing** is fitting islands into the square with as little waste as possible. It's a suitcase, and you want to bring *one* suitcase.

1. Select all islands and run UV ▸ **Average Islands Scale**, so they share the same density.
2. Run UV ▸ **Pack Islands**. Choose a **margin**.
3. Look for one long, thin island that forces everything else to shrink. Cut it.

That third step is worth real money. The Tern-7's body has a strip around the sides 680 mm long. In one piece, the layout used only 36% of the square. Cut into four, with the seams hidden, it used 62%, and density went from 15 to about 20 pixels per centimeter. Same texture, same memory, a sharper radio.

#### Margins

Islands need gaps. Textures get shrunk for distant objects (**mipmaps**), and when they shrink, neighbors bleed into each other. A rough guide is 4 pixels at 512, 8 at 1024, 16 at 2048. Baking fills those gaps by smearing edge colors outward, which is exactly what you want.

#### Sharing Space

Two identical parts can sit on the **same** UV space, so they share pixels. It's called **overlapping** or stacking, and it doubles your density for free. The catch: they'll wear and scratch identically, text will come out backward on mirrored parts, and shadows baked into one appear on the other. Bake first with only one copy in the square, and move the duplicates by exactly 1 unit so they don't fight during the bake.

**UDIMs** go in the other direction, using several full squares for one model. That's a film and close-up technique, not one for small props.

> **Try It Yourself (15 mins):** A crate is a 1 m cube. Its UVs fill 0.75 of the square. (a) What's its texel density with a 2048 texture, in pixels per cm? (b) You need 10. What's the smallest standard texture size (512, 1024, 2048…) that gets there? (c) If you stack all six faces in the same spot and that one face fills 0.9 of the square, what does a 1024 give you?

### 22. PBR Materials: Four Numbers and an Attitude

**PBR** stands for *physically based rendering*. Behind the grand name is a simple promise: describe what a surface *is*, not how it looks in one particular light, and it will look right in any light.

#### The Channels That Matter

In Blender, the default material is the **Principled BSDF**. (It's a big panel. You need about five of its knobs.)

| Channel | Question it answers | Range |
|---|---|---|
| **Base Color** | What color is it, with no shadows or shine? | A color |
| **Metallic** | Is it bare metal? | 0 or 1, almost never between |
| **Roughness** | Is it a mirror or a chalkboard? | 0 to 1 |
| **Normal** | Which way do the tiny bumps face? | A purple-ish texture |
| **Ambient occlusion** | Where does light have trouble reaching? | 0 to 1, used by engines |
| **Emission** | Does it glow? | A color and strength |

#### Roughness Is Where the Realism Lives

Beginners fuss over color. Pros fuss over roughness. Look at a real kitchen counter in glancing light: smudges, streaks, a clean patch where the cutting board sits. All of that is *roughness*, not color. Even a faint, cloudy variation in roughness makes a surface read as real. The Tern-7's paint is one flat blue. All its life comes from roughness wandering between about 0.35 and 0.55.

#### Common Mistakes

- **Metallic at 0.5.** A surface is metal or it isn't. Rusty steel is metal in some *spots* and not in others: that's a job for a texture. Painted metal isn't metallic, because you're looking at the paint.
- **Pure black or pure white base color.** Almost nothing real is either. Charcoal is dark gray, and fresh snow is slightly off white.
- **Shadows painted into the base color.** They'll be wrong as soon as the light moves.
- **Everything equally shiny.** Vary it.
- **The wrong color space.** Base color and emission images are **sRGB**. Roughness, metallic, normal and occlusion are *data*, so set their Color Space to **Non-Color** in the Image Texture node. Get this wrong and metals look odd while bumps look too strong or too weak.

#### Packing Channels

Roughness, metallic and occlusion are grayscale, and a color image has three channels, so engines put all three into one image. The popular order is **ORM**: Occlusion in red, Roughness in green, Metallic in blue. glTF uses exactly this for roughness (green) and metalness (blue), and lets occlusion ride along in red. It looks like psychedelic soup. It's just three gray pictures sharing a bus.

#### Normal Maps Come in Two Flavors

They differ in which way the green channel points. **OpenGL style (+Y)** is used by Blender, glTF and Unity. **DirectX style (−Y)** is used by Unreal. Use the wrong one and bumps look like dents when lit from above or below. The fix is to invert the green channel, usually a checkbox in the engine.

#### Where Textures Come From

- **Tiling materials** from free libraries such as Poly Haven and ambientCG, both of which release their assets as CC0 (§37).
- **Procedural nodes** in Blender's shader editor: noise, waves, gradients. Infinite resolution, but they must be baked before leaving Blender (§23).
- **Painting**, in Blender, Substance 3D Painter or others.

> **Try It Yourself (20 mins):** Make five spheres: polished steel, brushed aluminum, blue plastic, dry rubber, painted metal. Use only Base Color, Metallic and Roughness. Before you start, write down your guess for Metallic on each. Then light them with one large area light and compare them to real things in your kitchen.

### 23. Baking High to Low: Looking Expensive on a Budget

Here's the trick behind nearly every game prop of the past two decades. You build it **twice**: once with every detail (the *high-poly*), and once as simply as possible (the *low-poly*). Then you copy the *look* of the first onto the second.

#### How It Works

For each pixel of the low-poly's texture, the computer fires a ray at the high-poly and asks, "What's there? Which way does it face?" The answer goes into the texture. At render time, the flat surface *lights* as if the groove were really there.

It's a painted stage set. From the audience, it's a stone wall. From the side, it's plywood. Baked detail fools the light, not the silhouette, so **anything visible in the outline must be real geometry**.

![A cross-section showing a low-poly surface, a high-poly surface with a groove and a bump, and a dashed cage from which rays travel inward](figures/bake_cage.svg)

*Figure 8. Baking in cross-section. Rays (gray arrows) start on the dashed cage, travel inward, and record the first bit of high-poly (thick line) they meet. The result is stored on the low-poly (thin line).*

#### Setting It Up in Blender

1. UV unwrap the low-poly. No overlaps.
2. **Triangulate** it now, with the modifier. Different programs split quads differently, and a normal map only matches the triangles it was baked on.
3. Give it a material with an **Image Texture** node holding a new image. Click that node so it's **active**: that's where the bake goes. For a normal map, set it to Non-Color.
4. In Render Properties, switch the engine to **Cycles**. Baking only happens there.
5. Select the high-poly, then **Shift+click** the low-poly so it's the active one.
6. In the **Bake** panel, choose the type (Normal, say), turn on **Selected to Active**, turn on **Cage**, and set a small **Cage Extrusion**.
7. Press **Bake**. Then **save the image**. Blender doesn't save it with the .blend unless you pack it or write it out, and this has broken many hearts.

#### The Cage

The **cage** is a puffed-up copy of the low-poly from which the rays start. Too small, and it misses parts of the high-poly that stick out. Too big, and it hits neighboring parts. Start at slightly more than the tallest detail. The Tern-7 used between 1.0 and 1.6 mm.

#### Bake Parts Separately

If a knob sits close to a panel, the panel's rays may hit the knob. Bake matching pairs, one at a time: high knob to low knob, high body to low body. Texturing programs call this **match by name**. The other approach is to "explode" the model by moving parts away from each other before baking.

#### Baking Color, Metal and Roughness

There's a gotcha here. A *Diffuse* bake of a metal comes out black, because metals have no diffuse color. The workaround is to route the channel you want into an **Emission** shader and bake **Emit**. That records the exact value with no lighting. It works for base color, metallic and roughness alike.

#### Reading a Bad Bake

| You see | It's probably |
|---|---|
| Big soft gradients on flat areas | The low or high-poly's normals aren't weighted (§18) |
| Thin lines along edges | A sharp edge with no UV seam |
| Missing chunks | Cage too small |
| Bits of another part | Cage too big, or parts baked together |
| Jagged stair-steps | Texture too small, or too few samples |
| Tiny details that vanish | They're thinner than about 2 pixels (see below) |
| Bumps that look like dents | Green channel flipped (§22) |

> [!TIP]
> **Check your detail against your texel density first.** At 20 pixels per cm, a 0.4 mm groove is 0.8 of a pixel. It can't show up. Exaggerate: make baked bevels and grooves wider than real life. Two or three pixels is about the smallest thing worth having.

> **Try It Yourself (45 mins):** Low-poly: a plain cube. High-poly: the same cube with bevels and a couple of panel lines cut by booleans. Bake a normal map from one to the other. Then make the cage 0 and bake again, then far too big, and learn to recognize each failure. If your texture gives you 12 pixels per cm, what's the narrowest groove you should bother to model, using the two-pixel rule?

## Part 4: The Tern-7, From Brief to Game-Ready

### 24. The Brief, the References and the Budget

Time to put it together. Alex is making a first-person mystery game set in a remote weather station, and asks Priya for a prop: a radio the player finds on a desk, picks up, and tunes.

#### How This Scenario Works

Priya is fictional. The radio isn't. Everything in Part 4 was built by a Python script in this guide's repository, `code/build_radio.py`, that drives Blender with no window open. The steps are described the way you'd do them by hand, and **the numbers are what the script really produced** in Blender 5.3. Run it yourself:

```bash
blender --background --factory-startup --python code/build_radio.py -- --out code/out
```

It takes well under a minute on a recent laptop. You'll get the .blend file, the textures, three .glb files and a report. The design is original; it isn't based on any real radio.

You don't need to read Python to follow along. If you do, you'll find that scripting a model teaches you what each tool *really* does.

#### Alex's Brief

> A rugged portable field radio, a bit old-fashioned, that looks like it could survive being dropped off a truck. Big tuning dial. Glowing display. The player picks it up, so it needs to hold up close. Must feel like it belongs in a cold place.

Nice, but not a specification. Priya writes back with questions, and this is the most professional thing she does all week.

| Question | Answer |
|---|---|
| How close does the camera get? | In the hands, about 30 cm |
| Which parts move? | Not for now |
| Target platform? | PC and web |
| Triangle budget? | 2,500 |
| Textures? | One set, 1024 × 1024 |
| File format? | glTF binary (.glb) |
| How big is it? | "Lunchbox-ish" |

#### References

Priya's board has photos of old portable radios, a rubber-cornered power tool case, camera dials, and the back of a TV remote for its battery door. She notes the *patterns*: thick rubber at corners, screws around the speaker, a handle that breaks up the boxy outline and invites a grab. She takes the ideas and none of the actual designs.

#### The Plan

Before opening Blender she writes down the decisions that everything else hangs on:

- **Size:** body 220 × 130 × 70 mm. Millimeters, real scale.
- **Orientation:** front faces −Y, Z up, origin at the bottom center so it sits on a desk.
- **Name:** `SM_Tern7` for the mesh, `MAT_Tern7` for the material.
- **Moving parts later?** The knobs are separate shapes, so they can be split off if Alex has a change of heart.
- **Glow:** the display needs an emission map.

```mermaid
flowchart LR
  A["Blockout"] --> B["High-poly"]
  A --> C["Low-poly"]
  C --> D["Seams and UVs"]
  B --> E["Bake"]
  D --> E
  E --> F["Material"]
  F --> G["LODs"]
  G --> H["Export and check"]
```

*Figure 9. The plan. High and low both grow from the same blockout, so they line up when it's time to bake.*

> **Try It Yourself (20 mins):** Write a brief for your own prop, something you could hold in two hands. Fill in the same seven-row question table. If you can't answer a question, that's the first thing to ask your "client."

### 25. The Blockout: Nine Shapes and a Hard Look

Priya builds the entire radio from boxes and cylinders. It takes very little time, and it's where most of the *design* happens.

#### The Shapes

One box for the body. A flat 24-sided cylinder for the speaker. A thin box for the display. Two 16-sided cylinders for the knobs. Three boxes for the handle. One long 8-sided cylinder for the antenna, tilted 12°.

Total: **300 triangles**, and it already looks like a radio.

![Three gray radios side by side: a simple blockout, a detailed high-poly version, and the finished low-poly with its wireframe](figures/tern7_stages.jpg)

*Figure 10. Left: the blockout, 300 triangles. Middle: the high-poly, 28,944. Right: the low-poly with its edges drawn, 1,746 triangles once triangulated.*

#### The Hard Look

She checks four things before going any further:

1. **Silhouette.** Zoomed out until it's tiny, is it still a radio? The antenna and the handle do nearly all of that work. Without them, it's a toaster.
2. **Hierarchy.** Your eye should go to the big speaker, then the dial, then the display. The tuning knob is 40 mm across, the volume knob 24 mm. If they were the same size, neither would be important.
3. **Scale.** She adds a rough 180 mm hand-sized box beside it. Does the hand fit through the handle? The gap is about 27 mm high in the blockout: fine for fingers.
4. **Balance.** The speaker's weight on the left is answered by the display and dials on the right.

#### What Changed Between Blockout and Final

Compare the left and middle radios in Figure 10. The round speaker became a rounded square, because a circle left four awkward, empty corners. The corners got rubber bumpers, answering "survive being dropped off a truck." The handle gained rounded bends.

Those changes cost a minute each here. After UVs and baking, each would've cost a day.

> [!TIP]
> Send your client the blockout. Alex can say "taller antenna, please" now, and everyone stays friends.

> **Try It Yourself (30 mins):** Block out your own prop. Take a screenshot, shrink it to about 100 pixels wide, and fill the shape in solid black. Show it to someone and ask what it is. If they can't tell, fix the silhouette before you do anything else.

### 26. The High-Poly: Where the Detail Lives

The high-poly will never go into the game. It exists to be *copied from*. So the rules relax completely: no triangle budget, no UVs, n-gons welcome.

#### Building the Body

1. A rounded rectangle, extruded 70 mm deep, with 18 mm corners.
2. A cutter for the speaker recess, 96 × 96 mm and 5 mm deep. Another for the display, 84 × 30 mm and 3 mm deep. Two **Boolean** modifiers, Exact solver, both cutters sticking well out of the front.
3. A **Bevel** below them, limited by angle, 1.4 mm wide with 4 segments.

#### Then the Fun Part

Nine speaker slots. A groove outlining the battery door on the back. Six finger-grip lines. All are cutters, joined together and used in one boolean, followed by a second, finer 0.9 mm bevel.

The knobs get ridges, 32 on the big dial and 20 on the small one, and a white marker line. The screws are small cylinders with a slot cut across them.

**Floating geometry** saves a lot of work. The label, the screws and the display's numbers aren't attached to anything. They sit on or just in front of the surface. The bake only cares what the rays hit, so nobody needs to weld a screw to a panel.

Total: **28,944 triangles**, of which the body is 16,552.

#### Three Things That Went Wrong

These all really happened while the script was being written, and all are worth recognizing.

**1. The vanishing bevel.** The display recess is only 3 mm deep. The first version had a 2 mm bevel at the rim and another at the floor. That's 4 mm of bevel in 3 mm of wall. Clamp Overlap squashed them together, and left 33 faces with zero area. *Fix: a 1.4 mm bevel, just under half the shallowest depth.* Rule of thumb: **bevel width must be less than half of the narrowest thing it touches.**

**2. The disappearing knob.** A 1.2 mm bevel on tiny knob ridges made the shape cross through itself. The boolean that cuts the marker line then returned *nothing at all*. The knob had zero triangles. *Fix: a 0.3 mm bevel.* When a boolean returns nothing, suspect the shapes, not the tool.

**3. The one bad edge.** With the second bevel, one very short edge somewhere on the body made Clamp Overlap limit *every* bevel to nearly nothing. *Fix: switch clamping off for that one modifier, then look closely for damage.* There wasn't any.

#### Shading the High-Poly

Smooth shading at a 35° angle, then Weighted Normal, then apply, in that order. The first attempt skipped this step ("it's the high-poly, it has plenty of faces"), and the bake inherited big blurry gradients across the flat back. High-polys need good normals too.

> [!NOTE]
> Every detail was sized for the texture, not for reality. The fine bevels are 0.9 mm because at about 20 pixels per cm that's nearly 2 pixels. The first version used 0.4 mm, which is more realistic, and it vanished from the bake completely.

> **Try It Yourself (60 mins):** Build your high-poly from your blockout. Include at least one recess, one repeated detail made with Array, and one floating detail. For each recess, write its depth and your bevel width, and check the half-the-depth rule.

### 27. The Low-Poly: Spending 2,500 Triangles

Now the opposite mindset. Every edge has to earn its place.

#### Who Gets the Triangles

Priya asks one question of each part: *does it change the outline, or can the normal map fake it?*

| Part | High-poly | Low-poly | What she kept |
|---|---|---|---|
| Body | 16,552 | 436 | Rounded corners, both recesses, one-segment bevels |
| Bumpers | 3,280 | 496 | They're the silhouette's corners |
| Tuning knob | 1,646 | 118 | A plain 24-sided cylinder; ridges are baked |
| Volume knob | 1,070 | 78 | 16 sides |
| Buttons | 888 | 124 | Small, simple boxes |
| Handle | 1,680 | 176 | 8 sides around, 4 steps per bend |
| Handle flanges | 1,528 | 136 | 14-sided discs |
| Antenna | 2,300 | 182 | 8 sides, all the telescoping steps |
| **Total** | **28,944** | **1,746** | About 6% of the original |

She's 754 under budget, which leaves room if Alex wants a carrying strap.

![The low-poly radio in gray with every edge drawn in a dark line](figures/tern7_wire_low.jpg)

*Figure 11. The low-poly before triangulation, 783 faces. Look at how empty the big flat areas are, and how the edges gather at the corners.*

#### Choices Worth Copying

**One-segment bevels with weighted normals.** The low-poly has 1.4 mm bevels with a single segment. They catch the light and add softness to the outline, and they give the baked normal map something gentle to work with. Compared to razor-sharp corners, bakes come out noticeably cleaner.

**Recesses stay real.** The player holds this radio and tilts it. A 5 mm deep speaker shows real parallax, which a normal map can't fake. The slots *inside* the speaker are baked.

**Fewer sides where it's thin.** The antenna has 8 sides. It's 6 mm across. Nobody will count.

#### Delete What Nobody Sees

The backs of the knobs, the ends of the handle's flanges and the base of the antenna are all buried inside the body. Deleting them took the model from 2,008 triangles to 1,746: 13% off for free, and it gives texture space back as well.

This makes 124 open edges. A mesh checker will complain. They're all *inside* the body where no camera can go, so they're a decision, not an accident. If this were for 3D printing, you'd do the opposite: join everything into one closed solid.

#### Freeze the Triangles

The final step is a **Triangulate** modifier, applied with custom normals kept. From here on, nobody else gets to decide how the quads split.

> **Try It Yourself (45 mins):** Make a low-poly from your blockout or by simplifying your high-poly. Then list your parts in a table like the one above. Which part costs the most compared with how much anyone will notice it? Cut that one in half.

### 28. Seams and UVs: Packing the Suitcase

Priya has one 1024-pixel square for the entire radio. Time to flatten it.

#### Cutting It Up

Most parts follow the same simple recipe, the soup can from §20: cut around the front cap, cut around the back cap, and make one cut across the side strip, in the least visible place. For the handle and antenna, one long seam runs along the length, and the ends are cut off.

Her rule for the ring-shaped cuts is to follow the bevels, so the seams fall where the surface turns the corner anyway.

#### The Long Strip Problem

The first layout looked disappointing. The strip that wraps around the body's sides is 680 mm long. The square has to be big enough to hold its longest island, so everything had shrunk to make that one ribbon fit. Coverage was **36%**, and density was 15.1 pixels per cm.

The fix was four short cuts instead of one, in the middle of each rounded corner. And those corners are **covered by the rubber bumpers**. Nobody will ever see the seams.

| | One strip | Four strips |
|---|---|---|
| Square covered | 36% | 62% |
| Texel density | 15.1 px/cm | 19.9 px/cm |

![The finished UV layout of the radio in a square, with islands labeled front, back, grille, display, side, bumpers and dial](figures/tern7_uv.svg)

*Figure 12. The Tern-7's real UV layout. The two white windows in the front are the display and speaker recesses, whose floors are separate islands.*

#### Packing

Average the island scales, pack with a margin of 8 pixels, and allow rotation in 90° steps only, so straight edges stay parallel to the pixels. Straight edges on a slant get stair-steps.

#### What She'd Do With Another Hour

62% is decent, not brilliant. The front and back windows are wasted space, and smaller islands could be tucked inside them. The four bumpers could overlap and share one set of UVs, freeing a lot of room, at the price of identical scuffs on each. For a hero prop held in the hands, 19.9 pixels per cm lands at the low end of the "held" range, so she stops there.

Knowing when to stop is a modeling skill. It isn't on any menu.

> **Try It Yourself (40 mins):** Unwrap your low-poly. Work out its texel density with the formula in §21. (Blender's Statistics won't give you the surface area. The free 3D Print Toolbox extension can, or you can add up the big faces by hand; within 10% is plenty.) Then find your longest island, cut it once, repack, and measure again.

### 29. Bakes and the Material

This is the moment the plain gray low-poly turns into a radio. It's genuinely fun.

#### Eight Pairs, Six Bakes

The script bakes each part against its own partner (high body to low body, high dial to low dial) so that a knob can't leave its ghost on the panel. For each pair it bakes:

1. **Normal** (tangent space, 16 samples).
2. **Ambient occlusion** (128 samples, because it's grainy otherwise).
3. **Base color**, 4. **Roughness**, 5. **Metallic**, 6. **Emission**, all using the Emit trick from §23.

The cage sticks out 1.6 mm for the body, bumpers and knobs, and 1.0 mm for everything else. The margin is 8 pixels.

#### Eight Materials Become One

The high-poly has eight simple materials: paint, rubber, metal, orange plastic and so on. Each is a Principled BSDF, most with a little noise in the roughness. After baking, the low-poly has just **one**, because all the variety now lives in the textures. For a game engine, that's one material to load and one draw call instead of eight (§32).

#### Packing the Soup

Occlusion, roughness and metallic go into one ORM image. The final set:

| File | Holds | Size on disk |
|---|---|---|
| `tern7_basecolor.png` | Color, sRGB | 74 KB |
| `tern7_orm.png` | Occlusion, roughness, metallic | 909 KB |
| `tern7_normal.png` | Bumps, OpenGL style | 360 KB |
| `tern7_emissive.png` | The glowing display | 15 KB |

The ORM image is the largest because of that roughness noise. Noise compresses badly. Realism has a price, and here it's about 900 KB.

#### Wiring It Up

Base color to Base Color. The ORM image into a **Separate Color** node, then green to Roughness and blue to Metallic. The normal image through a **Normal Map** node. Emission to Emission Color, at strength 1.

Occlusion is awkward: Blender's material has nowhere to plug it in, since Blender calculates real occlusion itself. The glTF exporter looks for a node group named **glTF Material Output** with an *Occlusion* input. The script makes one and plugs the red channel in.

Finally, turn on **Backface Culling** in the material's settings. Otherwise the exporter marks the material double-sided, which makes the engine do extra work and can hide flipped faces from you.

![Two views of the finished radio, front: blue body, black rubber corners, glowing orange display reading 104.5](figures/tern7_final.jpg)

*Figure 13. The finished low-poly, 1,746 triangles with one material. The slots, screws, knob ridges and label are all in the textures.*

#### Was the Bake Any Good?

Priya goes looking for trouble: she orbits with a shiny MatCap, looks along the edges, and zooms to the actual in-game distance. Earlier versions of the script failed that test: one because of the missing weighted normals, and another because a bevel slid along a leftover boolean edge near the speaker and left a small dark sliver. (*Fix: turning off **Loop Slide** in the bevel.*) The version you see is clean.

> **Try It Yourself (60 mins):** Bake your own prop: normal and occlusion at least. Go through the "Reading a Bad Bake" table in §23 and try to find one of each problem in yours. Fix the worst.

### 30. LODs, Export and the Paranoid Check

The radio's done. Now Priya has to get it out of her computer and into Alex's without anything breaking on the way.

#### Two Cheaper Versions

Across the room, 1,746 triangles is wasteful. So she makes two **levels of detail** (LODs) with a **Decimate** modifier, at 50% and 20%.

![Three radios with wireframes, each with fewer triangles than the last](figures/tern7_lods.jpg)

*Figure 14. LOD0, LOD1 and LOD2: 1,746, 872 and 348 triangles. Up close, the last is lumpy. From five meters away, you'd never know.*

They share the same UVs and textures. That matters, because of this surprise:

| File | Triangles | Size |
|---|---|---|
| `tern7_lod0.glb` | 1,746 | 1,410 KB |
| `tern7_lod1.glb` | 872 | 1,372 KB |
| `tern7_lod2.glb` | 348 | 1,350 KB |

Removing 80% of the triangles saved 60 KB. **Nearly all of the file is textures.** If you need a smaller download, shrink the images first. And in a real project, export the three meshes to *share* one set of textures instead of carrying three copies.

#### Export

File ▸ Export ▸ **glTF 2.0**, with these settings:

- Format: **glTF Binary (.glb)**, one self-contained file.
- Include: **Selected Objects** only.
- Transform: **+Y Up** on. This converts from Blender's Z-up.
- Mesh: **Apply Modifiers**, **UVs**, **Normals** and **Tangents** on.

#### The Paranoid Check

"It exported without an error" isn't proof. Priya does four checks.

**1. The official validator.** Khronos, the group behind glTF, publishes a free **glTF Validator**, which also runs in a web page. All three files: 0 errors, 0 warnings.

**2. The budget check.** A small script in the repository reads the .glb directly, with no Blender involved:

```text
$ python3 code/check_glb.py code/tern7/tern7_lod0.glb --height 0.32
tern7_lod0.glb: 1746 triangles, 1505 vertices after splits, 4 textures, 1408 KB of data
  [ok]   triangles 1746 <= 2500
  [ok]   materials 1 <= 1
  [ok]   has normals and tangents
  [ok]   UVs inside 0-1
  [ok]   base sits at height 0
  [ok]   no leftover node scale or rotation
  [ok]   height 0.322 m is within 5% of 0.32
```

**3. Re-import.** Open a *new* Blender file, import the .glb, and look. Is it upright? Is it the right size? Do the textures show?

**4. Look at it in the real destination.** Drop it into the actual engine or web viewer, next to a doorway.

#### Why 952 Vertices Became 1,505

Blender says the mesh has 952 vertices. The file has 1,505. Nothing's wrong. A graphics card needs a separate vertex wherever the UV or the normal differs, so each seam and hard edge splits its vertices in two. That's why fewer seams and fewer hard edges make a model slightly faster, and why a "vertex count" can start arguments.

> **Try It Yourself (30 mins):** Export your prop as .glb. Import it into a new, empty Blender file, and check its size and orientation. Then drop it into any online glTF viewer. If you've cloned this guide's repository, run `check_glb.py` on it with your own budget.

### 31. The Hero Shot and the Look Back

Alex loves it. But Priya also wants it in her portfolio, and a screenshot of a viewport isn't going to do it justice.

#### The Setup

The renders in this part all came from `code/render_figures.py`, which sets up something close to a small product photo studio:

- **A curved backdrop** (photographers call it a *cyclorama*): a floor that bends up into a wall, with no visible horizon. The first try used a flat plane, and a hard horizon line cut straight across behind the radio.
- **Area lights**, large and soft, so the highlights along the bevels are long and gentle.
- **A longish lens**, so the radio looks solid rather than bulging.
- **Cycles**, for realistic soft shadows.

The first clay renders were also badly overexposed. When a light gray object goes white and loses its edges, turn the lights *down* before you touch anything else.

![The back of the finished radio, with a battery door outline and grip lines](figures/tern7_final_back.jpg)

*Figure 15. Don't forget the back. The battery door and grip lines are completely flat geometry; everything you see here is the normal map.*

#### What Each Stage Taught

| Stage | The lesson |
|---|---|
| Brief | Ask how close the camera gets. It decides everything |
| Blockout | Fix design problems while they're cheap |
| High-poly | Bevel width under half the narrowest gap |
| Low-poly | Spend triangles on the outline |
| UVs | One long island can ruin a layout |
| Bake | Good normals on *both* meshes |
| Export | Check the file, not just the export dialog |

#### What Priya Would Improve

An honest review of your own work is the fastest way to get better. Her list:

1. The paint is too clean for something that's lived in a weather station. Edge wear and grime would tell a story.
2. The handle's bends show their corners up close. Another two steps each would cost under 100 triangles.
3. The speaker grille is a bit plain. A mesh pattern would be more interesting.
4. The UV space inside the front panel's windows is going to waste.

She writes these down, sends the file, and *doesn't fix them all today*. Alex has a working radio. The next prop will start from a better place.

> **Try It Yourself (45 mins):** Light your prop with one large area light at the side and one dimmer one behind it. Render it from the front three-quarter view, slightly above. Then write your own four-item improvement list. Fix only the first one.


## Part 5: Modeling in the Real World

### 32. Budgets, LODs and Draw Calls

"How many triangles should it have?" is the most-asked question in modeling, and the honest answer is "for what?" Here's how to answer it properly.

#### It's Mostly Not About Triangles

Modern graphics cards handle triangles astonishingly well. A model's cost is a mix of:

- **Triangles**, especially ones that are tiny on screen.
- **Draw calls:** each separate mesh-and-material combination is a separate order to the graphics card. A chair with six materials can cost more than a chair with six times the triangles.
- **Texture memory:** usually the biggest cost of all.
- **Pixels covered and how complicated they are:** transparency and fancy materials.

Think of moving house. Triangles are the weight of the boxes. Draw calls are the number of *trips*. Nobody wants to drive across town forty times carrying one spoon.

#### Texture Memory, Worked

An uncompressed 1024 × 1024 color image with alpha takes 1024 × 1024 × 4 bytes = **4 MB** in graphics memory, however small the PNG was on disk. Double the size to 2048 and it's 16 MB. Mipmaps add about a third.

Engines use special compressed formats that cut this by four or more, so real numbers are kinder. The pattern stays, though: **doubling the resolution costs four times the memory.** Halve any texture where you can't see the difference.

#### Reasonable Starting Points

These are rough, and every project differs. Ask the person running the project first.

| Thing | Triangles, roughly |
|---|---|
| Small background item (cup, book) | 100 to 500 |
| Ordinary prop (chair, crate, lamp) | 500 to 5,000 |
| Held or hero prop on a PC or console | 5,000 to 30,000 or more |
| The same on a phone or web page | A quarter of that, or less |
| A still render | As many as your computer will tolerate |

By that table, the Tern-7 at 1,746 is lean for a held prop. Alex is building for the web, and the bake does the heavy lifting.

#### LODs

**Levels of detail** swap in simpler models as things get farther away. Rough recipe: halve the triangles at each step, two or three steps in all, and switch when you can't see the change.

- Protect the **silhouette**. Decimate doesn't know what matters, so check each result.
- Keep the **same UVs and material** for every level.
- For very distant things, a flat picture (an *impostor*) is fine.

Unreal's **Nanite** system handles detail automatically for many meshes, which shifts the budget worry toward textures and file size. Clean modeling, UVs and shading matter exactly as much as before.

#### Save Draw Calls

Use one material where you can. Put several small props on one shared texture, called an **atlas** or **trim sheet**. And reuse: twenty instances of one crate are far cheaper than twenty different crates.

> **Try It Yourself (15 mins):** (a) A prop uses four uncompressed 2048 × 2048 RGBA textures. How much graphics memory is that, without mipmaps? (b) And with them, at an extra third? (c) You cut all four to 1024. What do you save, as a percentage?

### 33. Lights, Camera, Render: Eevee and Cycles

A good model in bad light looks bad. A mediocre model in good light gets compliments. Unfair, but useful to know.

#### Eevee or Cycles?

| | Eevee | Cycles |
|---|---|---|
| How it works | Like a game engine: fast, with clever approximations | Traces the paths light takes |
| Speed | Seconds | Seconds to hours |
| Best at | Previews, animation, stylized work | Glass, soft shadows, realism, baking |
| Watch for | Reflections and indirect light may need settings turned on | Grain (noise) if you use too few samples |

Work in Eevee, finish in Cycles if you need realism. Set the engine in **Render Properties**. If your computer has a supported graphics card, turn it on for Cycles in Preferences ▸ System, then set Device to GPU Compute. It's a huge speedup.

Cycles defaults to a maximum of 4,096 samples. With **Denoise** on, 100 to 500 is often plenty for a prop. The Tern-7 images used 96.

#### Three Lights, No Mystery

1. **Key:** the main light, off to one side and above. Large **area light** for soft shadows.
2. **Fill:** opposite, dimmer, so the shadows aren't black.
3. **Rim:** behind, grazing the edges. It separates the object from the background and makes your lovely bevels glow.

Turn each on *alone* to see what it does. If you can't tell what a light is for, delete it.

An **HDRI**, a 360° photo used as a light source, gives you instant believable reflections. Put it in World Properties as an Environment Texture. Metal in particular needs *something* to reflect: chrome in an empty gray world looks like gray plastic.

#### The Camera

- **Focal length:** 50 mm is Blender's default. For props, 70 to 100 mm flattens distortion and looks like product photography. Under 30 mm makes small things look huge and rooms look big.
- **Move the view, then the camera:** find an angle you like and press **Ctrl+Alt+Numpad 0** to put the camera there.
- **Depth of field:** a little background blur feels real. A lot makes your prop look like a miniature.
- **Slightly above, three-quarter view** is the standard for a reason. It shows three sides at once.

Composition and light work the same as with a real camera; *The "Pro Enough" Guide to Digital Photography* goes much deeper.

#### The Final Settings

**F12** renders. Save the image from the render window's Image menu; Blender doesn't save it on its own. PNG is a good default. For a cut-out with no background, turn on Film ▸ **Transparent** and save with RGBA.

Blender's default view transform, **AgX**, handles bright light gracefully but softens strong colors. If you need a brand color to match exactly, try *Standard*, and check it against the real thing.

> **Try It Yourself (40 mins):** Render the same object three times with only the light changed: one huge soft light, one tiny hard light, and one rim light alone. Put them side by side. Which one shows off the *shape* best? Which one shows off the *surface*?

### 34. Rigging, in Outline

If your prop has a lid, a lever or legs, somebody will want to move it. You don't need to be an animator to make their life easy.

#### Things That Turn: Separate Parts and Good Origins

Most mechanical props don't need bones at all. A door is a separate object with its **origin on the hinge**. Then you **parent** it: select the door, Shift+click the frame, **Ctrl/Cmd+P** ▸ Object. Now the door follows the frame but can also swing alone. A chain of these is called a **hierarchy**, and glTF exports it.

For the Tern-7, a turnable dial would mean keeping the knob as its own object, with its origin on its center axis, parented to the body. That's five minutes *before* export and an annoying afternoon after.

#### Things That Bend: Armatures

For anything that flexes, you use an **armature**, a skeleton of **bones**. The steps:

1. Add ▸ Armature, and place the bones along the limb or hose.
2. Select the mesh, Shift+click the armature, **Ctrl/Cmd+P** ▸ **With Automatic Weights**.
3. In **Weight Paint** mode, correct which vertices follow which bone.
4. In **Pose Mode**, rotate bones and look for ugly bends.

**Weights** say how strongly each vertex follows each bone, from 0 to 1. For rigid machine parts, use exactly 1 for one bone and 0 for the rest, or a steel arm will bend like rubber.

#### What the Modeler Owes the Animator

- **Loops at the joints.** At least three around a bend, so it folds instead of collapsing.
- **A neutral pose.** Straight, relaxed, symmetrical.
- **Applied scale**, on the mesh *and* the armature. Unapplied scale is the top cause of rigs exploding on export.
- **Clear names.** `Arm_L`, not `Cube.047`. Blender recognizes `_L` and `_R` endings and can mirror work across.

**Shape keys** (called *morph targets* or *blend shapes* elsewhere) are the other approach: store a second version of the mesh and blend between them. Useful for a dented can or a squashed button. Apply your modifiers first, because many of them can't be applied once shape keys exist.

Character rigging is a career of its own. Blender includes **Rigify**, an add-on that builds a full control rig for you.

> **Try It Yourself (30 mins):** Model a toolbox with a hinged lid and a handle. Set each part's origin so that **R X** makes it move correctly, then parent both to the box. Move the box. Does everything come along? Open the lid. Does it clip through the back?

### 35. Exporting: Formats, Axes and Scale Traps

Exporting is where good models go to be lying on their side at one-hundredth scale. There are only three traps, and you can learn all three today.

#### Which Format?

| Format | Use it for | Watch out for |
|---|---|---|
| **glTF / GLB** | Web, AR, Godot, most modern viewers | One specific material model; Blender-only node setups must be baked |
| **FBX** | Unity, Unreal, moving between Autodesk tools | Owned by Autodesk; scale and axis surprises; materials rarely survive |
| **USD / USDZ** | Film pipelines, big scenes, Apple AR | A huge standard; not every program supports all of it |
| **OBJ** | Simple, static shapes | No animation or hierarchy; very basic materials |
| **STL / 3MF** | 3D printing | STL has no color, units or UVs |

If you get to choose, **use glTF**. It's an open standard, it has clear rules, and there's a validator to settle arguments. `.glb` packs everything in one file. `.gltf` keeps the textures separate, which is handy when several models share them.

And keep the .blend. An export is a print-out. The .blend is the document.

#### Trap 1: Which Way Is Up?

![Two sets of axes: Blender with Z up and Y pointing away, and glTF with Y up and Z pointing toward the viewer](figures/axes.svg)

*Figure 16. The same box, front facing you. Blender calls "up" Z and "away" Y. glTF calls "up" Y and "toward you" Z.*

| Program | Up | Handedness | One unit is |
|---|---|---|---|
| Blender | Z | Right | 1 m |
| glTF (the standard) | Y | Right | 1 m |
| Unity | Y | Left | 1 m, by convention |
| Unreal | Z | Left | 1 cm |
| Godot | Y | Right | 1 m |

"Handedness" is whether the axes match your right or left hand; it matters because switching flips one axis. Exporters handle all this *if you leave their settings alone*. Blender's +Y Up option turns each point (x, y, z) into (x, z, −y), and that's the whole trick. *The "Pro Enough" Guide to 3D Math & Transformations* has the full story.

Don't "fix" a sideways model by rotating it in the engine. You'll do it forever. Fix the export, or apply the rotation in Blender, and send it again.

#### Trap 2: Size

If your model is 100 times too big or small, it's meters versus centimeters. Apply scale, keep Unit Scale at 1, and check the importer's scale setting. In the FBX exporter, the **Apply Scalings** option changes how that factor gets stored; try *FBX All* if objects arrive with a scale of 100.

#### Trap 3: Things That Don't Travel

- **Procedural materials.** Noise nodes don't export. Bake them.
- **Modifiers.** They must be applied or turned on in the export settings.
- **Backfaces.** Blender shows them; engines hide them.
- **Weighted normals in FBX.** Tell the engine to import normals, not compute them.
- **Lights and cameras.** Export only what's selected, or they'll come along uninvited.

#### Engine Notes

Godot's documentation recommends glTF. Unity can load it with its **glTFast** package. For Unreal collision shapes, there's a naming rule: a simple mesh called `UCX_` plus the render mesh's name becomes its collision automatically.

> **Try It Yourself (20 mins):** Point a cone along −Y in Blender, name it "front," and put a small sphere on top. Export it as GLB and as FBX, then re-import each into an empty file. Is it still facing the same way? If a point is at (1, 2, 3) in Blender, where is it in the glTF file?

### 36. File Organization: Be Kind to Future You

In six months you'll open this file with no memory of making it. Leave that poor stranger some clues.

#### A Folder That Works

```text
Tern7/
  brief.md              what was asked for, sizes, budget
  refs/                 reference images, with where they came from
  work/                 tern7_v001.blend, tern7_v002.blend, ...
  textures/             baked and painted images
  export/               what you hand over, and nothing else
  renders/
```

Don't ever name something `final`. You know what comes next: `final2`, `final_REAL`, `final_REAL_fixed`. Use numbers. Blender's Save Incremental does it for you.

#### Inside the File

- **Collections** for each stage: `blockout`, `high`, `low`, `cutters`, `lights`. **M** moves the selection to one.
- **Names that mean something.** **F2** renames; **Ctrl+F2** renames in bulk.
- **Prefixes**, if your team uses them. Common ones: `SM_` for static mesh, `MAT_` or `M_` for material, `T_` for texture. Pick one system and stick to it.
- **Matching pairs** for baking: `body_high`, `body_low`.

#### Reuse Your Own Work

You'll make a good screw once. Save it. Right-click it in the Outliner, choose **Mark as Asset**, and it appears in the **Asset Browser** for every future project, if the file is in one of your asset library folders (set in Preferences ▸ File Paths). Bolts, vents, cables, materials, node groups: within a year you'll have a personal parts shop, and you'll be twice as fast.

**File ▸ Append** copies something from another .blend. **File ▸ Link** refers to it, so it updates when the original changes.

#### Missing Pink Textures

If a model is bright pink (magenta), Blender can't find an image. Either the file moved or the path was absolute. Use **File ▸ External Data ▸ Find Missing Files**, or avoid it entirely with **Pack Resources**, which stores images inside the .blend.

#### Backups

Three copies, two kinds of storage, one somewhere else. For small projects, Git works well for scripts and text but swells quickly with .blend files. Git LFS or plain cloud storage is easier. *The "Pro Enough" Guide to Git & GitHub* covers the first option.

> **Try It Yourself (15 mins):** Open your oldest Blender file. Time how long it takes to figure out what's what. Then spend ten minutes renaming, sorting into collections and deleting junk with File ▸ Clean Up ▸ **Purge Unused Data**. How much smaller is it?

### 37. Asset Licensing: What You Can Use and Sell

Sooner or later you'll use someone else's texture or sell your own model. The rules are mostly simple, and getting them wrong is mostly expensive.

> [!IMPORTANT]
> This is general information, not legal advice. Licenses and store terms change. Read the actual license that came with the file, and ask a lawyer when real money's involved.

#### The Common Licenses

| License | Commercial use? | Credit needed? | Catch |
|---|---|---|---|
| **CC0** | Yes | No, but it's kind | None. Poly Haven and ambientCG use this |
| **CC BY** | Yes | **Yes** | Keep the author, link and license with your project |
| **CC BY-SA** | Yes | Yes | What you make *from* it must be shared under the same license |
| **CC BY-NC** | **No** | Yes | "Non-commercial" is fuzzier than people think |
| **Store licenses** (Fab and others) | Usually yes | Usually no | You can use it *in* a product, but not resell the file itself |
| **"Editorial use"** | **No** | Varies | Often used for models of branded things |

Some stores charge by the size of your business. On Fab, for example, the standard license has a *Personal* tier for people and companies with up to \$100,000 in revenue over the last 12 months, and a *Professional* tier above that.

"Free download" isn't a license. **No license stated means you don't have permission.**

#### Keep a Receipt File

One text file per project. For every outside asset: what it is, where you got it, who made it, the license, and the date. Save a copy of the license page. Ten seconds now. In two years, when a store asks you to prove it, priceless.

#### Modeling Real Things

A chair is one thing; a famous chair with its name on it is another. Real products may be protected by trademarks (names, logos), design patents or copyright. Practical advice:

- **Portfolio study, not for sale:** common, generally low-risk. Label it as a study of someone else's design.
- **Selling it or shipping it in a game:** leave off logos and names, change the design substantially, or get permission.
- **Fan art of characters:** it belongs to someone. Some owners tolerate it, some don't.

Original designs like the Tern-7, inspired by a *category* and not copied from a *product*, avoid nearly all of this.

#### AI and Your Work

Many stores and clients now require you to say if generative AI was used. Tell the truth. Some platforms also let you mark your uploads as off-limits for AI training. Check the current settings wherever you publish.

#### Licensing Your Own

Giving it away? CC0 or CC BY are clear and well known. Selling? The store's standard license usually covers it. Doing client work? Put in writing who owns the model, whether you can show it in your portfolio, and when. *The "Pro Enough" Guide to Starting a Small Business* covers contracts and getting paid.

> **Try It Yourself (20 mins):** Make the receipt file for your current project. Find the license for every texture, font and HDRI. If there's one you can't trace, replace it with a CC0 one today, while it's easy.

### 38. Portfolio and Critique: Getting Better in Public

Nobody hires a list of software. They look at your pictures, for about a minute. Make it a good minute.

#### What a Good Portfolio Looks Like

- **Few and strong.** Five excellent pieces beat twenty mixed ones. You're judged by your weakest.
- **Aimed.** Want to make game props? Show game props. A single dragon, a kitchen and a logo tell nobody anything.
- **Finished.** A small thing that's done beats a grand thing that's nearly done.

For each piece, show:

1. A beautiful hero render.
2. One or two close-ups.
3. The **wireframe**.
4. The **UV layout and textures**, for game work.
5. The numbers: triangles, texture sizes, software.
6. One or two sentences: what it was for, and what you did (*especially* if it was a team project).

That's more or less Part 4 of this guide on one page. Share your work where modelers gather, such as ArtStation, Sketchfab (which shows models in 3D) and the Polycount and Blender Artists forums.

#### Asking for Critique

"Thoughts?" gets you "nice!" Ask something specific:

- "Does the metal read as *worn* or just dirty?"
- "Where does your eye go first?"
- "The bevels on the handle look off to me, and I can't tell why."

Include the reference image beside yours. Nine times out of ten, the critique is right there in the gap between the two.

#### Taking It

Separate three things: **facts** ("that face is flipped": fix it), **craft** ("the bevels are all the same width": usually right, think about it), and **taste** ("I'd make it green": thanks, noted). If three people stumble at the same spot, there's a problem at that spot, even if all three explain it differently.

Then **flip the image horizontally**. You've been staring at it for days and your brain has stopped seeing it. Mirrored, the mistakes jump out.

#### Practice That Works

- **One small prop a week** beats one big project a year.
- **Rebuild the same prop** after three months. The difference will cheer you up.
- **Copy to learn, not to sell.** Rebuild something you admire, credit it, and work out *why* each edge is there.
- **Set limits:** one hour, 500 triangles, one texture. Constraints teach faster than freedom.

> **Try It Yourself (45 mins):** Lay out one page for your prop: hero render, close-up, wireframe, UVs, numbers, two sentences. Then ask one person one *specific* question about it.

### 39. My Mesh Is Broken, Now What?

It'll happen. Usually at night, usually before a deadline. Here's the calm version.

#### First, Three Deep Breaths

1. **Save a copy** before you try anything (Save Incremental).
2. **Undo** a few steps. Does it come back? Then you know which operation did it.
3. **Isolate it.** Press **/** for local view. Hide the modifiers one at a time, from the bottom up. The moment the problem disappears, you've found your suspect.

```mermaid
flowchart TD
  S["It looks wrong"] --> Q1{"Wrong with modifiers off?"}
  Q1 -- "No" --> A["A modifier or its order"]
  Q1 -- "Yes" --> Q2{"Is scale 1, 1, 1?"}
  Q2 -- "No" --> B["Apply scale"]
  Q2 -- "Yes" --> Q3{"Normals all face out?"}
  Q3 -- "No" --> C["Recalculate normals"]
  Q3 -- "Yes" --> D["Merge, check non-manifold"]
```

*Figure 17. Three questions that solve most broken meshes.*

#### The 60-Second Fix

In Edit Mode, with everything selected (**A**):

1. **M** ▸ By Distance.
2. Mesh ▸ Clean Up ▸ **Delete Loose**.
3. Mesh ▸ Clean Up ▸ **Degenerate Dissolve**.
4. **Shift+N** to recalculate normals.
5. Back in Object Mode: **Ctrl/Cmd+A ▸ Scale**, then set the shading again.

This fixes a surprising majority of cases.

#### The Symptom Table

| Symptom | Likely cause | Fix |
|---|---|---|
| Faces missing in the engine | Flipped normals | Shift+N (§3) |
| Black or dirty patches | Doubled faces, flipped normals, or bad custom normals | Merge by Distance; then Shade Smooth again (§18) |
| Flickering stripes | Two faces in exactly the same place (*z-fighting*) | Delete one or move it |
| Flat areas look puffy | Smooth shading with no sharp edges or weighting | §18 |
| Bevel does nothing | Clamp Overlap and a tiny edge, or the angle limit | §10, §26 |
| Bevel is lopsided | Unapplied scale | §7 |
| Boolean vanishes or does nothing | Cutter open, inside out or crossing itself | §19 |
| Loop cut stops halfway | A triangle or n-gon | Find it with Faces by Sides (§16) |
| Mirror has a gap or a ridge in the middle | Clip off, origin moved, or an internal wall | §13; delete the wall |
| Subdivision pinches | Pole or n-gon on a curve | §17 |
| Texture stretched | Unapplied scale when unwrapping, or missing seams | §20 |
| Texture blurry in one place | Texel density | §21 |
| Model is pink | Missing image | §36 |
| Can't select anything, or it won't move | Wrong mode, something hidden, or a locked item | Tab, Alt+H, check the Outliner |
| Model disappears when you zoom in | View clipping | Lower Clip Start in the View tab of the sidebar |
| Sideways or 100× in the engine | Axis or units | §35 |

#### Let a Script Look

The repository includes `code/mesh_doctor.py`. It opens a .blend, .glb, .fbx, .obj or .stl and lists the usual problems without changing anything:

```bash
blender --background --factory-startup --python code/mesh_doctor.py -- mymodel.glb
```

For the Tern-7 it reports 952 vertices, 1,746 triangles, no flipped or zero-area faces, and 124 open edges, which we already know are deliberate. Its self-test (`-- --selftest`) breaks some cubes on purpose and makes sure each problem gets caught.

#### When to Rebuild

Sometimes a mesh has been patched so many times that every fix breaks something else. If you've spent an hour on one corner, delete the corner. If you've spent three on the part, rebuild the part. The second time takes a fraction as long, because you've already made all the decisions. Every experienced modeler has thrown away work, and it's nearly always the right call.

Remeshing tools (**Remesh** modifier, or the voxel and QuadriFlow remeshers in Object Data Properties) can rescue a hopeless organic shape. On hard-surface work they round off your crisp edges, so treat them as a last resort.

#### And Then, Make the Next One

You now know what a mesh is, how to shape one, how to make it shade, unwrap, bake and travel, and what to do when it all goes wrong. That's the whole trade in outline. The rest is props. Make a mug. Make a stapler. Make something nobody's ever asked for. Then make the next one a little better.

> **Try It Yourself (20 mins):** Take a copy of a finished model and break it on purpose: flip a few faces, extrude and cancel, delete one face, scale it unevenly in Object Mode. Hand it to a friend, or to yourself tomorrow, and time the repair.


## Appendix A: The "Pro Enough" 3D Modeling Cheat Sheet

**Ctrl/Cmd** means Ctrl on Windows and Linux, Command on Mac. **Alt** is Option on a Mac. Plain **Ctrl** is Ctrl everywhere. All from Blender 5.3's default keymap.

#### Getting Around

| Do this | Keys |
|---|---|
| Orbit, pan, zoom | Middle drag, Shift + middle drag, scroll |
| Front, right, top view | Numpad 1, 3, 7 (add Ctrl/Cmd for the opposite) |
| Perspective or orthographic | Numpad 5 |
| Camera view; put the camera here | Numpad 0; Ctrl+Alt+Numpad 0 |
| Zoom to selection; to everything | Numpad . ; Home |
| Local view | / |
| X-ray; wireframe | Alt+Z; Shift+Z |
| Shading menu | Z |
| Sidebar; toolbar | N; T |
| Search every command | F3 |
| Edit Mode on or off | Tab |

#### Objects

| Do this | Keys |
|---|---|
| Add | Shift+A |
| Move, rotate, scale | G, R, S, then X, Y or Z, then a number |
| Duplicate; linked duplicate | Shift+D; Alt+D |
| Delete | X |
| Apply scale | Ctrl/Cmd+A ▸ Scale |
| Join | Ctrl/Cmd+J |
| Parent; clear parent | Ctrl/Cmd+P; Alt+P |
| Move to collection; rename | M; F2 |
| Hide, unhide, hide the rest | H, Alt+H, Shift+H |
| Snap menu; snapping on or off | Shift+S; Shift+Tab |
| Add subdivision at level 1 to 5 | Ctrl/Cmd+1 to 5 |
| Save; save incremental | Ctrl/Cmd+S; Ctrl+Alt+S |
| Render | F12 |

#### Selecting

| Do this | Keys |
|---|---|
| Vertex, edge, face mode | 1, 2, 3 |
| All, none, invert | A, Alt+A, Ctrl/Cmd+I |
| Box, circle | B, C |
| Edge loop; edge ring | Alt+click; Ctrl+Alt+click |
| Shortest path | Ctrl/Cmd+click |
| Linked | L, or Ctrl/Cmd+L |
| Similar | Shift+G |

#### Shaping

| Do this | Keys |
|---|---|
| Extrude; extrude menu | E; Alt+E |
| Inset | I |
| Bevel edges; vertices | Ctrl/Cmd+B; Shift+Ctrl/Cmd+B |
| Loop cut; slide | Ctrl/Cmd+R; G G |
| Knife | K |
| Fill; connect vertices | F; J |
| Merge menu | M |
| Dissolve | Ctrl/Cmd+X |
| Rip; split; separate | V; Y; P |
| Proportional editing | O |
| Edge crease | Shift+E |
| Recalculate normals outside | Shift+N |
| UV menu | U |

#### Numbers Worth Remembering

| Thing | Value |
|---|---|
| Triangles in an n-sided face | n − 2 |
| Each subdivision level | Faces × 4 |
| Bevel width | Less than half the narrowest gap |
| Smallest detail worth baking | About 2 to 3 pixels |
| UV margin | About 8 pixels at 1024; doubles with each size |
| Doubling texture size | 4 × the memory |
| Texel density | Texture size × √(UV area ÷ surface area) |
| Held prop, first-person game | Roughly 20 to 40 pixels per cm |

#### A Safe Modifier Order

Mirror → Array → Boolean → Bevel → (Subdivision) → Weighted Normal → Triangulate

#### Which Map Is Which

| Map | Color space | glTF channel |
|---|---|---|
| Base color | sRGB | RGB |
| Emission | sRGB | RGB |
| Occlusion | Non-Color | Red |
| Roughness | Non-Color | Green |
| Metallic | Non-Color | Blue |
| Normal | Non-Color | RGB, +Y (OpenGL) |

#### Before You Hand It Over

| Check | Done? |
|---|---|
| Scale applied: 1, 1, 1 | |
| Real-world size, checked beside a person-sized box | |
| Origin where someone would hold or place it | |
| Front faces −Y, sitting on Z = 0 | |
| Face Orientation: all the outside is one shade | |
| No stray vertices; every open edge is on purpose | |
| Triangle and material counts within budget | |
| UVs inside the square, no accidental overlaps | |
| Textures saved, named and in the right color space | |
| Sensible object, material and file names | |
| Exported, re-imported into an empty file, and *looked at* | |
| Licenses for all outside assets written down | |

## Appendix B: The "Pro Enough" Glossary

### A

- **AgX:** Blender's default view transform. It handles bright colors gracefully.
- **Albedo:** Another name for base color: a surface's color with no lighting in it.
- **Ambient Occlusion (AO):** Soft darkening in corners and crevices, where light has trouble reaching. Often baked to a texture.
- **ambientCG:** A library of free CC0 materials and textures.
- **Applying:** Making a transform or modifier permanent.
- **Area Light:** A light with a size, like a window or softbox. Bigger means softer shadows.
- **Armature:** Blender's word for a skeleton of bones used to pose a mesh.
- **Array:** A modifier that repeats geometry in a line, circle or along a curve.
- **ArtStation:** A widely used portfolio site for game and film artists.
- **Asset Browser:** Blender's library panel for reusing objects, materials and node groups.
- **Atlas:** One texture shared by several objects.

### B

- **Backface Culling:** Not drawing the back side of faces, to save time.
- **Baking:** Storing detail or lighting from one model or material in a texture.
- **Base Color:** The PBR channel for a surface's plain color.
- **Bevel:** A small flat or rounded strip that replaces a sharp edge. Also called a chamfer or fillet.
- **Bézier Curve:** A smooth curve steered by handles.
- **Blend Shape:** See *Shape Key*.
- **Blender:** The free, open-source 3D program used in this guide.
- **Blockbench:** A free, open-source program for low-poly and blocky models.
- **Blockout:** A rough version of a model made from simple shapes.
- **Boolean:** Cutting, joining or intersecting two solids.
- **Bridge:** Building faces between two edge loops.
- **BSDF (Bidirectional Scattering Distribution Function):** The math of how a surface scatters light. In practice, "a shader."

### C

- **CAD (Computer-Aided Design):** Precise, dimension-driven modeling for things to be manufactured.
- **Cage:** In baking, the puffed-up low-poly that rays start from. In subdivision, the simple mesh you edit.
- **Catmull–Clark:** The 1978 subdivision method behind the Subdivision Surface modifier.
- **CC0, CC BY, CC BY-SA, CC BY-NC (Creative Commons):** Standard licenses, from "do anything" to "credit me" to "share alike" to "not for profit."
- **Cinema 4D:** Maxon's 3D program, popular for motion graphics.
- **Clamp Overlap:** A bevel setting that stops bevels from running into each other.
- **Collection:** A folder for objects inside a Blender file.
- **Crease:** A value that tells subdivision to keep an edge sharp.
- **Custom Normals:** Normals stored in the mesh instead of calculated from its shape.
- **Cycles:** Blender's realistic, path-tracing renderer.
- **Cyclorama:** A curved backdrop with no visible corner or horizon.

### D

- **Decimate:** A modifier that removes triangles automatically.
- **Denoise:** Cleaning grain from a render.
- **Dissolve:** Removing an edge or vertex while keeping the surface closed.
- **Draw Call:** One order from the program to the graphics card to draw something.

### E

- **Edge:** A line joining two vertices.
- **Edge Flow:** How edges follow a shape's natural lines.
- **Edge Loop:** A run of edges connected end to end.
- **Edge Ring:** A set of edges side by side, like ladder rungs.
- **Edit Mode:** Where you change the mesh itself.
- **Eevee:** Blender's fast, game-style renderer.
- **Emission:** Light given off by a surface.
- **Extrude:** Pulling out new geometry from a face, edge or vertex.

### F

- **Fab:** Epic Games' asset store.
- **Face:** A surface patch bounded by edges.
- **Face-Weighted Normals:** Normals adjusted so that large faces shade flat.
- **FBX:** Autodesk's widely used exchange format.
- **Floating Geometry:** Detail that sits on a surface without being connected.

### G

- **Geometry Nodes:** Blender's visual system for building your own modifiers.
- **GLB:** glTF in one binary file, textures included.
- **glTF (Graphics Library Transmission Format):** Khronos's open format for finished 3D models.
- **glTFast:** Unity's package for loading glTF files.
- **Godot:** A free, open-source game engine.
- **GPL (GNU General Public License):** The open-source license Blender uses. It covers the program, not your art.
- **GPU (Graphics Processing Unit):** The graphics card or chip.

### H

- **Handedness:** Whether a coordinate system matches your left or right hand.
- **Hard Edge:** An edge where shading isn't blended. Blender calls it sharp.
- **Hard-Surface:** Modeling of manufactured, rigid things.
- **HDRI (High Dynamic Range Image):** A 360° photo used to light a scene.
- **High-Poly:** The detailed version of a model that you bake from.
- **Houdini:** SideFX's procedural 3D and effects program.

### I

- **Impostor:** A flat picture standing in for a distant model.
- **Inset:** Making a smaller face inside a face.
- **Instance:** A lightweight repeat of an object that shares its data.
- **Island:** One connected piece of a UV map.

### K

- **Khronos Group:** The organization that maintains glTF, Vulkan and other standards.
- **Knife:** The freehand cutting tool.

### L

- **Lathe:** Spinning an outline around an axis. In Blender, the Screw modifier.
- **LOD (Level of Detail):** Simpler versions of a model for use at a distance.
- **LoopTools:** A long-serving add-on whose features now have built-in versions.
- **Low-Poly:** The efficient version of a model. Also an art style.
- **LTS (Long-Term Support):** A version that gets fixes for longer.

### M

- **Manifold:** Able to be the surface of a real solid. Every edge has exactly two faces.
- **MatCap (Material Capture):** A viewport shading style that's great for spotting surface flaws.
- **Material:** The settings that decide how a surface reacts to light.
- **Maya:** Autodesk's animation and modeling program.
- **Mesh:** A surface made from vertices, edges and faces.
- **Metallic:** The PBR channel that says whether a surface is bare metal.
- **Mipmap:** Smaller copies of a texture used at a distance.
- **Modifier:** A non-destructive operation in a stack.
- **Modo:** A modeling program from Foundry, no longer developed.
- **Morph Target:** See *Shape Key*.

### N

- **Nanite:** Unreal Engine's automatic detail system.
- **N-gon:** A face with more than four sides.
- **Non-Color:** The color space setting for textures that hold data.
- **Non-Destructive:** A way of working that lets you change your mind later.
- **Normal:** An arrow showing which way a surface faces.
- **Normal Map:** A texture that fakes small bumps by changing normals.
- **NURBS (Non-Uniform Rational B-Splines):** A precise mathematical way to describe curved surfaces.

### O

- **OBJ:** An old, simple, widely supported format for static models.
- **Object Mode:** Where you move whole objects around.
- **OpenUSD:** See *USD*.
- **Origin:** An object's handle, around which it rotates and scales.
- **ORM (Occlusion, Roughness, Metallic):** Three maps packed into one image.
- **Orthographic:** A view with no perspective.

### P

- **Packing:** Arranging UV islands to waste as little space as possible.
- **PBR (Physically Based Rendering):** Describing materials by real properties so they look right in any light.
- **Plasticity:** A CAD-like modeler for artists.
- **Pole:** A vertex where the number of edges isn't four.
- **Poly Haven:** A library of free CC0 textures, HDRIs and models.
- **Polycount:** A long-running game art community and wiki. Also, loosely, a model's number of faces.
- **Primitive:** A basic starting shape such as a cube or cylinder.
- **Principled BSDF:** Blender's all-purpose PBR material.
- **PureRef:** A program for arranging reference images.

### Q

- **Quad:** A four-sided face.
- **QuadriFlow:** A remeshing method that makes quads.

### R

- **Remesh:** Rebuilding a mesh with new, even topology.
- **Rig:** The controls used to pose or move a model.
- **Rigify:** Blender's add-on for building character rigs.
- **Roughness:** The PBR channel for how blurry reflections are.

### S

- **Seam:** An edge where the UV map is cut.
- **Shader:** A small program that decides the color of each pixel.
- **Shape Key:** A stored alternative shape for a mesh, for blending. Also *morph target* or *blend shape*.
- **Sharp:** See *Hard Edge*.
- **Silhouette:** The model's outline.
- **Sketchfab:** A site for viewing and sharing 3D models in the browser.
- **Smooth by Angle:** The modifier behind Shade Auto Smooth.
- **Solidify:** A modifier that gives thickness to a sheet.
- **sRGB:** The usual color space for images meant to be looked at.
- **Static Mesh (SM):** A model that doesn't bend.
- **STL:** A bare-bones format for 3D printing.
- **Subdivision Surface:** A smooth surface made by repeatedly splitting a simple mesh.
- **Substance 3D Painter:** Adobe's texture-painting program.
- **Support Loop:** An extra loop that keeps an edge tight when subdivided. Also *holding edge*.

### T

- **Tangent:** A direction along a surface that a normal map needs in order to be read correctly.
- **Texel:** One pixel of a texture.
- **Texel Density:** How many texels cover each unit of surface.
- **3ds Max:** Autodesk's modeling program, popular in games and architecture.
- **Topology:** How a mesh is connected.
- **Triangle (Tri):** A three-sided face; what graphics cards actually draw.
- **Trim Sheet:** A texture of reusable strips shared across many models.

### U

- **UDIM:** A system for spreading one model across several UV squares.
- **Unity:** A popular game engine.
- **Unreal Engine:** Epic Games' game engine.
- **USD (Universal Scene Description):** A format for large, layered 3D scenes, started at Pixar. *USDZ* is a zipped version used by Apple.
- **UV Map:** The flat layout that links a model's surface to a texture.

### V

- **Vertex (plural: Vertices):** A point in space.
- **View Transform:** The step that turns rendered light into displayed color.
- **Voxel:** A 3D pixel.

### W

- **Watertight:** Closed, with no holes.
- **Weight:** How strongly a vertex follows a bone.
- **Weighted Normal:** The modifier that creates face-weighted normals.
- **Weld:** To merge vertices.
- **Winding Order:** The direction a face's vertices are listed in, which decides its front.
- **Workspace:** One of the tabs across the top of Blender.

### Z

- **Z-Fighting:** Flicker where two surfaces occupy the same place.

## Appendix C: Where to Learn More

#### Official and Free

- **[Blender Manual](https://docs.blender.org/manual/en/latest/):** the reference for everything in this guide. In Blender, hover over a button and press **F1** to open its page.
- **[Blender Studio](https://studio.blender.org/training/):** training from the people who make films to test Blender. Some is free, some needs a subscription.
- **[Blender Extensions](https://extensions.blender.org):** the official site for free add-ons and themes.
- **[glTF 2.0 specification](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html)** and the **[glTF Validator](https://github.khronos.org/glTF-Validator/):** the rule book and the referee.

#### Communities

- **[Polycount](https://polycount.com)** and its **[wiki](https://wiki.polycount.com):** decades of game-art knowledge, particularly strong on normal maps, topology and baking.
- **[Blender Artists](https://blenderartists.org):** friendly help and critique.
- **[Sketchfab](https://sketchfab.com):** open other people's models and look at their wireframes. A free education.

#### Free Assets With Clear Licenses

- **[Poly Haven](https://polyhaven.com):** HDRIs, textures and models, all CC0.
- **[ambientCG](https://ambientcg.com):** materials, all CC0.
- **[Creative Commons](https://creativecommons.org/share-your-work/cclicenses/):** what each license means, in plain language.

#### Books

- ***Digital Modeling*** by William Vaughan. A thoughtful, mostly software-neutral look at the craft. The screenshots have aged; the advice hasn't.
- ***Physically Based Rendering: From Theory to Implementation*** by Matt Pharr, Wenzel Jakob and Greg Humphreys. The deep end of how rendering works, **[free to read online](https://www.pbr-book.org)**. Not needed for modeling; wonderful if you're curious.

#### Sibling Guides

All free at [proenough.com/guides](https://proenough.com/guides):

- *The "Pro Enough" Guide to Organic Modeling & Digital Sculpting*: creatures, faces, cloth.
- *The "Pro Enough" Guide to 3D Printing & CAD*: exact dimensions and real objects.
- *The "Pro Enough" Guide to 3D Math & Transformations*: matrices, rotations and cameras.
- *The "Pro Enough" Guide to Modern GPU Design*: what happens to your triangles.
- *The "Pro Enough" Guide to Creating with AI*: generated models and their limits.
- *The "Pro Enough" Guide to Digital Photography* and *The "Pro Enough" Guide to Sketching, Drawing & Painting*: light, composition and seeing.

## Appendix D: Answers to the Try It Yourself Problems

Only exercises with a checkable answer are listed. The rest are for your eyes and your judgment.

**§2.** (a) 44: the side is 12 quads (24 triangles), and each cap is a 12-gon (10 triangles). (b) 24. (c) 16. The new corner face is 1 triangle, three squares became five-sided (3 triangles each, so 9), and three squares are untouched (6).

**§3.** Four. Extruding the top face made four new vertices, and canceling the move left them exactly on top of the original four.

**§5.** At default settings: Torus 1,152, Monkey 968, UV Sphere 960, Cylinder 124. The torus is heaviest.

**§6.** **S X 0.6**. Scaling multiplies, and 2 m × 0.6 = 1.2 m. The other two are S Y 0.35 and S Z 0.02 for the top, and S Z 0.35 for a 0.70 m leg.

**§7.** Before applying, the bevel is stretched to 1 m along X while staying 0.2 m in the other directions. After applying, it's an even 0.2 m everywhere.

**§9.** (c) From pole to pole. At each pole, 32 edges meet instead of four, so there's no "straight across" for the loop to follow.

**§10.** 60 triangles (30 faces). Before the last bevel it's 44: the cube's 6 faces, plus 4 for each of the four insets and extrudes, is 22 quads. If you got a few more or less, you probably beveled a slightly different set of edges.

**§12.** With the Bevel above the Boolean, the cube's outside edges are rounded but the edges of the hole are sharp, because the hole doesn't exist yet when the bevel runs.

**§13.** A few seconds: change Count from 12 to 60. That's the point.

**§14.** 0.003 m, or 3 mm. Depth is a radius, and 6 mm is the diameter.

**§15.** 11. The first bar takes 4 mm, leaving 90 mm, which holds 10 more at 9 mm each.

**§16.** (a) Eight, all 3-poles. (b) Still eight. The new loop's four vertices each have four edges, so they're regular. (c) 32 triangles, among 468 quads.

**§17.** 60 × 4 × 4 = 960 faces, or 1,920 triangles.

**§18.** 45° each. That's more than 30°, so *all* the bevel's edges are marked sharp and number 3 looks the same as flat shading. Raise the angle above 45° and it goes smooth.

**§19.** The bevels collide once the gap between the hole and the cube's edge is less than the two bevels that have to fit in it, which is about twice the bevel width.

**§20.** 7 become seams and 5 stay connected. Six squares joined in one piece need five joints.

**§21.** The surface is 6 m², or 60,000 cm². (a) 2048 × √(0.75 ÷ 60,000) ≈ 7.2 pixels per cm. (b) 4096, which gives about 14.5. (c) Each face is 10,000 cm², so 1024 × √(0.9 ÷ 10,000) ≈ 9.7. Stacking beats a texture four times the size.

**§22.** Steel 1, aluminum 1, blue plastic 0, rubber 0, painted metal 0 (you're seeing the paint).

**§23.** 2 ÷ 12 cm ≈ 0.17 cm, or about 1.7 mm.

**§32.** (a) 2048 × 2048 × 4 bytes = 16 MB each, so 64 MB. (b) About 85 MB. (c) 75%.

**§35.** Both should face the same way when re-imported into Blender, because the exporter and importer undo each other. The point (1, 2, 3) becomes (1, 3, −2) in the file.
