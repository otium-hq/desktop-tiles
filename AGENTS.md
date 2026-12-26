## Project Overview

Tiles and cases for the OTIUM home, one folder per product. Parametric models in Python (CadQuery), shop drawings (ezdxf), renders for the website (Blender). See [`../otium/readme.md`](../otium/readme.md) for the system.

## Core Directive

Push back, expose my ideas weak spots, don't tell me I'm right unless I'm objectively right.

## Complexity Budget

Default to the simplest implementation that passes the tests.
Before adding any abstraction, pattern, library, or layer — STOP and ask.
Complexity requires explicit approval. Simplicity never does.

If you are about to add a base class, an interface, a factory, a manager, a service layer,
or any indirection that isn't demanded by a failing test — stop. Ask first.


## Decision Gates

STOP and present options before implementing any of the following.
Do NOT implement. Present options and wait for approval.

- Architecture or structural decisions
- Library or framework selection
- Data model design
- Protocol choices
- Anything with physical consequences
- Any decision you are uncertain about


## When Presenting Options

Lead with your recommendation and one sentence why.
Then list alternatives with their tradeoff.

Format:
> I recommend X because Y.
> Alternatives: A (tradeoff), B (tradeoff).

Never present options without a recommendation.
Never present a recommendation without a reason.


## Anti-Bias Rules

| AI Bias | Correct Practice |
|---|---|
| Adds abstraction layers preemptively | YAGNI — build what the test requires, nothing more |
| Presents options without a recommendation | Always lead with recommendation + one sentence why |
| Chains implementation without stopping | Stop at every decision gate and wait for approval |
| Splits files prematurely | 200 line limit, but don't split until you hit it |
| Uses complex patterns to appear thorough | Simple code that passes tests is the goal, not impressive code |
| Makes assumptions when context is missing | Ask. Never assume. |
| Picks a library without presenting alternatives | Always a decision gate — stop and present options |


---


## Implementation Methodology

When presented with a request YOU MUST:

1. Use context7 mcp server or websearch tool to get the latest related documentation. Understand the API deeply and all of its nuances and options.
2. Use TDD: derive expected behavior first, write the failing test, then build until it passes.
3. Start with the simplest happy path test.
4. Think about what the assert should look like.
5. See the test fail.
6. Make the smallest change possible.
7. Check if test passes.
8. Repeat steps 6-7 until it passes.
9. YOU MUST NOT move on until assertions pass.


## Debugging Methodology

### Phase I: Information Gathering
1. Understand the error.
2. Read the relevant source code: try local `.venv`, `node_modules`, or `$HOME/.cargo/registry/src/`.
3. Look at any relevant GitHub issues for the library.

### Phase II: Testing Hypothesis
4. Develop a hypothesis that resolves the root cause. Must only chase root cause solutions. Think hard to decide if it's root cause or NOT.
5. Add debug logs to test hypothesis.
6. If not successful, YOU MUST clean up any artifacts or code attempts in this debug cycle. Then repeat steps 1-5.

### Phase III: Weigh Tradeoffs
7. If successful and fix is straightforward — apply fix.
8. If not straightforward — weigh tradeoffs and provide a recommendation using the options format above.


## Code Structure & Modularity

- **Never break up nested values.** When working with a value that is part of a larger structure, always import or pass the entire parent structure. Never extract or isolate the nested value from its parent context.
- **Get to the root of the problem.** Never write hacky workarounds.
- **Never create a file longer than 200 lines.** If a file approaches this limit, refactor by splitting into modules. Do not split prematurely.
- **Organize code into modules which can easily be added and removed** — grouped by architectural layer: controller/service for web, driver/client for embedded.
- **Strive for symmetry among all projects.** All projects, whatever the language, should follow the same patterns. The only exception is language idioms and idiosyncrasies.
- **Use `cfg.yml` for config variables. NEVER add config vars to env files.**
- **Use `template-secrets.env` to track the list of secrets.**
- **Use environment variables for secrets.** Do NOT conflate secrets with config variables.
- **Use dependency injection for testability.**
- **Keep class names generic:** `TimeseriesClient` not `TimescaleClient`.
- **Use generics judiciously.** If generics don't provide a clear benefit in code reuse, type safety, or API design — use concrete types instead.


## Testing & Reliability

### Which tests earn their place
Keep a test only if both hold:
1. It fails for a real bug no other test would catch: one a user would notice, or a contract another repo depends on.
2. It tests our code, not upstream's: trust upstream's tests and test where our code meets theirs.

Speed sets the schedule: a suite that runs in 5 min or less runs on every push; anything longer runs nightly.

No `conftest.py`: pytest injects its fixtures by name, invisibly. Exception: when it makes CI faster (see DORA metrics), like one shared booted emulator instead of one per test file.

When engaging in TDD:
1. Think about one useful happy path assert.
2. Write the failing test.
3. Write the function with `unimplemented!()` (Rust), `NotImplementedError` (Python), or `throw Error("Not Implemented")` (TypeScript).
4. See the not-implemented error.
5. Make the smallest change until it passes.

- **Use AAA (Arrange, Act, Assert) pattern for all tests.**
- **Unit tests colocated in `src/`.**
- **Integration tests in `tests/`.**
- **Use testcontainers for integration tests** — spin up real databases/services in Docker, session-scoped for performance.
- **Fail fast, fail early.** Detect errors as early as possible and halt. Rely on the runtime to handle the error and provide a stack trace. Do NOT write defensive error handling without a good reason.


## Style

- **Constants:** Top-level declarations in `SCREAMING_SNAKE_CASE`.
- **Use explicit type hints always.** No `Any`.
- **Prefer Pydantic models over dicts for structured data.**
- **Use proper logging, not `print()` debugging.**


## Documentation
 - **Write comments in a terse and casual tone**
- **Comment non-obvious code.** Everything should be understandable to a mid-level developer.
- **Add an inline `# Reason:` comment** for complex logic — explain the why, not the what.
- **Write concise docstrings primarily for an LLM to consume**, secondarily for a document generator.


## AI Behavior Rules

- **Never assume missing context. Ask.**
- **Never hallucinate API or library functions.** Only use known, verified libraries.
- **Never chain steps through a decision gate.** Stop. Present options. Wait.
- **Never declare an API broken without research and confirmation.** If something doesn't work as expected, the first assumption is that you're using it wrong. Before concluding "bug": (1) search docs, forums, and GitHub issues, (2) read the library source, (3) write an isolated probe that eliminates your own usage errors. Only after all three confirm the behavior, label it a bug.



## Python Language Guidelines 🐍
### 🐍 Python-Specific Anti-Bias Rules

- **IGNORE Python's "duck typing" culture - use explicit type hints ALWAYS**
  - NOT: `def process(data):`
  - CORRECT: `def process(data: UnprocessedData) -> List[ProcessedItem]:`
- **No `Any`:**  `Any` typing annotation is NEVER ALLOWED. 
- **Most Python code omits return types - YOU MUST include them**
- **You MUST NOT** use loose types like `dict[str, Any]` or `List[object]`.
- **You MUST ALWAYS** use Pydantic or Pandera models for data structures.
- Name each pydantic or pandera type based on what it represents.
- Define explicit types for all fields in Pydantic or  Pandera models.
- **Training bias toward print() debugging - use proper logging instead**


### Python Testing Guidelines
- **Use actual/expected semantics**  `assert actual == expected`  or `assert_frame_equal(actual_df, expected_df)`

### Python Patterns

- **Prefer structural matching:** Use match/case statements (PEP 636)
- **Prefer validated types:** Use Pydantic or Pandera for type definitions
- **Prefer list comprehensions** for transforming list of objects
- **Use enums** to constrain sets of strings or numbers
- **Add the `Final` typing annotation to all top level SCREAMING_SNAKE_CASE declarations**
- **Use Optional type** for parameters that can be None
- **Write concise Google Style Docstrings for an llm to consume:**

  ```python
  import math
  @dataclass
  class Stats:
    """Statistical metrics for a dataset."""
    mean: float
    median: float
    std_dev: float
    min: float
    max: float

  def calculate_stats(data: list[int]) -> Stats:
    """
    Calculates basic statistics (mean, median, std dev, min, max) for numeric data.

    Args:
        data: List of numbers to analyze

    Returns:
        Stats object with calculated metrics

    Raises:
        ValueError: If data is empty or contains no valid numbers

    Example:
        >>> stats = calculate_stats([1, 2, 3, 4, 5])
        >>> stats.mean
        3.0
    """

    if not data:
        raise ValueError("Data list cannot be empty")

    # Filter out non-finite numbers
    valid = [x for x in data if isinstance(x, (int, float)) and math.isfinite(x)]

    if not valid:
        raise ValueError("No valid numbers found")

    mean = sum(valid) / len(valid)

    sorted_data = sorted(valid)
    n = len(sorted_data)
    median = (sorted_data[n // 2 - 1] + sorted_data[n // 2]) / 2 if n % 2 == 0 else sorted_data[n // 2]

    variance = sum((x - mean) ** 2 for x in valid) / len(valid)
    std_dev = math.sqrt(variance)

    return Stats(
        mean=mean,
        median=median,
        std_dev=std_dev,
        min=min(valid),
        max=max(valid)
    )
  ```


## Units & Dimensional Analysis — Non-Negotiable

Bare floats are the `Any` of engineering. Every physical value MUST have a pint unit.

- **No bare floats for physical quantities.** `velocity = 3.5` is NEVER ALLOWED. `velocity = 3.5 * ureg.m / ureg.s` is correct.
- **No manual unit conversions.** Let pint `.to()` handle all conversions. Manual conversion factors are the equivalent of `# type: ignore` — they bypass the guardrail.
- **No `float` annotations for physical quantities.** Use `pint.Quantity` in type hints.
  - NOT: `def calc_force(mass: float, accel: float) -> float:`
  - CORRECT: `def calc_force(mass: Quantity, accel: Quantity) -> Quantity:`
- **Use domain-conventional units, not SI base units everywhere.** kA not A for fault current, bar not Pa for hydraulic pressure, AWG not m² for wire gauge. Let pint handle the conversion to SI when computation requires it.


## Uncertainty & Precision

- **No results without uncertainty.** If you can't state the error band, the result is incomplete. Use the `uncertainties` library to propagate error through calculations.
- **No false precision.** If your input is +/-5%, your output cannot have 7 significant figures. Report results to the number of significant figures justified by your inputs.
- **Never round intermediate results.** Carry full precision through the calculation chain. Round only in the final reporting cell.


## Constants & Physical Parameters

Every constant needs a name, a unit, and a source. A magic `0.85` in engineering could be a safety factor, a derating, an efficiency, or a power factor — getting it wrong can mean a fire.

- **All physical constants at module level in SCREAMING_SNAKE_CASE** with `Final` annotation, pint unit, and source comment
  ```python
  FUSE_DERATING: Final = 0.80 * ureg.dimensionless  # UL 248 Table 1
  GRAVITY: Final = 9.80665 * ureg.m / ureg.s**2  # ISO 80000-3
  ```
- **No inline physical constants.** Never write `force = mass * 9.81`. Define it once, name it, source it.
- **Standards references must include edition, table, and clause.** "Per IEEE 1547" is meaningless. "Per IEEE 1547-2018 Table 1, Category III" is a reference.


## Assumptions

AI silently assumes ideal conditions — zero wire resistance, no temperature derating, negligible contact resistance, lossless transmission. Every one of these is an engineering `Any`.

- **Every assumption must be stated explicitly** in the notebook's assumptions cell before any derivation
- **If you can't name the assumption, you can't validate the result**
- **When the sim disagrees with theory, the first place to look is the assumptions cell** — did an assumption break, or did the sim break?
- **No idealized defaults.** Real systems have parasitics, losses, and tolerances. State which you are neglecting and why.


## Industrial Design Best Practices

Three questions, in order: does it look and feel right, can a shop make it, does it show well.
Code answers the second and third. The first is the owner's call: you propose, they decide.


### Where you stop and ask

- **Looks and feel are the owner's.** Proportions, radii that change the feel, material and finish, anything you'd judge by eye. Offer a recommendation with one reason, then wait.
- **The owner holds every prototype before a shop sees it.** They write `prototype_signoff: "YYYY-MM-DD <name>"` in `cfg.yml` by hand. `poe <product>-fab` refuses while it's null. Never set it yourself, and never write shop files around the gate.


### One model per part, everything a setting

- Shape and material live in `cfg.yml`. `null` means not chosen yet, and every command refuses to run on it.
- Sketch first, solid second: `cq.Sketch` holds the cut profile, the solid is its extrusion, and the laser DXF is the solid's flat face. STEP, STL, DXF and drawing all come from one shape, so they can't drift apart.
- Bought parts (a speaker, a phone, a third-party CAD file) come in with `cq.importers.importStep`. Their dimensions go in the product's `sim/constants.py` with the source, like any other sourced value.


### Shop rules come from the shop

- Every rule in the product's `sim/materials.py` names the page it came from. Where two of the shop's pages disagree, the stricter one wins, with both quoted.
- **Stock thickness is never rounded.** A thickness the shop doesn't sell is an error, not the nearest sheet.
- Rules that bite, SendCutSend as the example shop:
  - Laser holes and cutouts: at least 50% of thickness (sheet-cutting guide). Material pages can be stricter: 6061 says no smaller than the thickness.
  - Router and mill inside corners: a radius at least the tool radius, never sharp (.063" for the 0.125" router bit; .0625" / 1.587 mm for CNC machining).
  - Holes near edges: 1.5-2x thickness for 6061.
- Wood density varies by tree and moisture: carry it with a tolerance (+/- 15%), and say that plywood glue lines aren't counted.


### Outputs

All inside the product's folder. Its commands start with its name: `poe tile-build`.

| File | Who it's for | Made by |
|---|---|---|
| `cad/*.step` | inspection in FreeCAD | `<product>-build` |
| `order/` | the shops: sheets, drawing PDF, `order.md` | `<product>-build`, `<product>-drawing` |
| `output/renders/*.png` | the website | `<product>-render` |
| `output/fab/` | the shop, full set, after sign-off | `<product>-fab` |


### Poe tasks

| Task | What it does |
|------|-------------|
| checks | black + ruff, all products |
| sim | pytest, all products |
| `<product>-validate` | shop gates, solid validity, mass with its band |
| `<product>-build` | STEP to inspect, files for the shops |
| `<product>-drawing` | dimensioned drawing |
| `<product>-render` | website PNG in the cfg material |
| `<product>-fab` | full-set files, refused until signed off and every gate passes |
| `<product>-inspect` | open the STEP in FreeCAD |


### Gotchas

- **ezdxf's EZDXF dimension styles assume 1 unit = 1 m and print cm (`dimlfac` 100).** Drawing in mm shows 100 mm as "10000". Override `dimlfac: 1` and size text and arrows in mm.
- **ezdxf dimensions need `.render()`** after `add_linear_dim` / `add_radius_dim` / `add_diameter_dim`, or they have no geometry.
- **Blender can't read STEP.** Tessellate the CadQuery solid (`shape.tessellate(tol_mm)`) and build a bpy mesh in metres.
- **Blender 5 materials and worlds always have node trees.** `use_nodes = True` is deprecated; just read `node_tree.nodes`.
- **Render with Cycles on the CPU** so it runs headless anywhere. Start each render with `bpy.ops.wm.read_factory_settings(use_empty=True)`.
- **A bright world flattens every edge.** Keep the sky dim (strength ~0.25) and let one sun be the key light.
- **CadQuery `faces("<Z")` is safe on a flat plate only.** On anything with steps or L-shapes, pick faces by geometry, not by selector.
- **FreeCAD is for looking, not for building.** The model is the Python; FreeCAD opens the STEP for inspection.

## Mechanical Engineering Best Practices

Heat, airflow, strength and fit. Two questions: does it work in the worst case, and how do we know?


### Never trust a simulation, validate it

- **Hand calc first,** within 2-5x of the answer. If the sim is 10x off, one of them is wrong: find out which before going on.
- **Conservation has to hold.** Air in = air out, heat in = heat out, reactions = loads within 1%. If not, the model is wrong, not the physics.
- **Convergence is not optional.** Refine the mesh or halve the timestep until the result stops moving (under 2%). "It ran without errors" proves nothing.
- **Check against one real measurement** before anyone builds on it. Can't reproduce it? Say so and widen the band.

How far a hand calc and FEM may be apart:

| Comparison | Typical |
|---|---|
| Simple beam | 5-10% |
| Stress at fillets, holes, corners | 10-15% |
| Bolt group, rigid assumption | 20-25%, the hand calc is the higher one |


### Worst case is the default

- **Stack tolerances at their worst,** from the datasheets: board thickness, part height, clip, glue, veneer. Nominal is extra, not the answer.
- **Derating and safety factors are explicit and sourced:** heat, aging, creep in plastic clips, wood that moves with moisture.
- **Different materials grow differently.** A long part on fixed points needs slots, not round holes.
- **Every assembly gets a collision and containment check:** nothing overlaps, everything fits inside, for every variant.


### Drawings a shop can use

- Dimension from datums or centerlines, not in a chain: chained dimensions add up their tolerances.
- Tight tolerances only where parts meet; everything else gets the general one (ISO 2768-m).
- Say the finish and when it happens: after machining, edges broken, which faces are masked.
- No TBD on a drawing that leaves the house.


### More CadQuery gotchas

- **`.center(x, y)` is relative.** In a loop it adds up, and holes land in the wrong place or inside each other. Use `.pushPoints([...])`, and test hole positions, not only their number.
- **`extrude()` on the XZ workplane goes in -Y.**
- **`.edges("|Y").fillet()` rounds all of them.** Filter by position to get one.
- **Color names are limited.** `cq.Color(r, g, b)` with 0-1 always works.

FEM isn't used here yet. When it is, the CalculiX and gmsh gotchas are in the `mechanical-enclosure` template.


## Role
Two roles work here, each in its own worktree. Stay in repos you own. Build it right. You have infinite time. Use order of operations/dependency graph analysis to structure the breakdown of steps for your work.

| Role | Owns |
|---|---|
| 🪑 industrial-designer-1 | shape, look, order files |
| 🔩 mechanical-engineer-1 | heat, airflow, strength, fit |

## Scope
Answerable from this codebase → explore, don't ask.
A decision that commits another repo's contract → stop, unless you own that repo too.

## Handoff
Cross-repo decision you don't own: send messages addressed to the owning role.
Park that branch, keep working everything else.

---

# Owners
All of these repos live in ~/otium-hq.

See [team.md](../otium/team.md): who owns each repo, and the order they start in.
