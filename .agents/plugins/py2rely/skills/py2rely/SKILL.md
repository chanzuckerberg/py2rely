---
name: py2rely
description: Build, explain, and run py2rely CLI commands for RELION sub-tomogram averaging (STA) in cryo-electron tomography (cryo-ET), covering 2D slab classification (slabpick minislabs, Class2D, class selection) and 3D averaging (prepare particles / tilt-series, pipelines sta, class3d, refine3d, reconstruct, mask-create, post-process, polish, export star2copick), directly or as SLURM scripts via py2rely-slurm. Use this whenever the user mentions py2rely, RELION, sub-tomogram averaging, STA, slabs or minislabs, 2D/3D class averages, sta_parameters.json, or turning CoPick picks into a 3D map.
---

# py2rely

py2rely automates RELION 5 sub-tomogram averaging on HPC. It takes particle coordinates from a
[CoPick](https://github.com/copick/copick) project and tilt-series alignments from AreTomo, and drives
RELION jobs through `ccpem-pipeliner`. Commands are run from inside a RELION project directory, and
job outputs land in the usual RELION folders (`Class2D/job001`, `Refine3D/job004`, ...).

There are two entry points:

- `py2rely` runs a job directly. It blocks until the job is done.
- `py2rely-slurm` runs nothing. It writes a `.sh` script that the user submits with `sbatch`.

You call these through the shell. If the py2rely MCP server is also connected, its tools
(`run_py2rely_command`, `get_command_help`, `get_class2d_summary_pdf`, ...) wrap the same commands,
so don't run a step twice. The MCP runners kill a command after 600 seconds. Use them only for fast
steps and for `py2rely-slurm` script generation, and use the shell for anything that runs longer.

## Before you start

1. Check that the CLI is installed with `py2rely --help`. If it isn't found, ask the user to activate
   the environment py2rely lives in (or `pip install py2rely`). Don't install it without asking.
2. Unless the request is already fully specified, ask which workflow the user wants:
   **A** (2D slab filtering of picks) or **B** (3D sub-tomogram averaging).
3. Check flags with `py2rely <group> <command> --help` before suggesting a command, especially for
   options not covered in [reference.md](reference.md). The installed version is the source of truth.

## Run vs. suggest. This rule is strict.

**Suggest every command as a copy-pasteable code block.** Run one only if the user explicitly says
"run it", "go ahead", or "execute it". "I'd like to import particles" describes what they want. It
doesn't give permission to run.

| Command | Cost | If the user says "run it" |
|---|---|---|
| `prepare *`, `routines select`, `slab summary`, `export *`, `normalize_stack`, `rln_map_particles` | fast, CPU | Run it. |
| `py2rely-slurm ...` | writes a `.sh` file only | Run it to generate the script. Leave `sbatch` to the user unless they ask you to submit. |
| `make_minislabs`, `slab class2d`, `routines class3d` / `refine3d` / `reconstruct` / `extract`, `pipelines *` | GPU or hours, blocking | Prefer the SLURM route (`py2rely-slurm`, or `--submitit True` for pipelines). Run directly only if the user confirms they are on a node that can take it. |
| `py2rely ui`, `py2rely mask-create <map>`, `slab extract` | starts a server and opens a browser | Suggest only. The user runs these themselves. |

- If the user gives every required parameter, go straight to the command. Don't ask follow-up questions.
- For SLURM, show both the script-generation command and the `sbatch` line.
- After running a command, summarize the outcome (files written, particle counts, resolution) and don't
  dump raw logs. If it fails, show the relevant error lines and propose a fix.

**Class selection belongs to the user.** For 2D classes you may look at the gallery and recommend
which classes show real signal, but the user confirms the list. For 3D classes, never pick for them.
Once they decide, always follow up with the `py2rely routines select` command.

## Gotchas

- **Flag style differs between tools.** py2rely uses dashes (`--particle-diameter`). The slabpick
  tools (`make_minislabs`, `normalize_stack`, `rln_map_particles`) use underscores (`--extract_shape`).
- **Extraction shape.** `make_minislabs --extract_shape 500 500 400` (space-separated) but
  `py2rely-slurm slab slabpick --extract-shape 500,500,400` (comma-separated).
- **Class count.** `py2rely slab class2d --nr-classes 50` but `py2rely-slurm slab class2d --num-classes 50`.
  The SLURM form also takes a range, `min,max,interval`, to launch a sweep.
- **Most on/off options take a value. They are not bare flags.** Write `--submitit True`,
  `--run-class3D True` (note the capital `D`), `--run-denovo-generation True`, `--extract3D True`,
  `--manual-masking True`, `--denovo-generation True`, `--apex True`, `--rerun True`. A bare
  `--submitit` fails with "Option '--submitit' requires an argument." The real bare flags are few:
  `prepare template --center/--invert/--mirror`, `ui --no-browser/--sync`, and `mcp install --force`.
- **`--gpu-constraint`** is checked against the cluster's real feature flags with `sinfo`. Ask the user
  for the GPU type (e.g. `a100`, or `"a100|h100"`) and don't guess one.
- **First SLURM script on a machine.** py2rely stores the `module load ...` lines that go into every
  script. If they're missing it prompts for them interactively, which you can't answer. Check with
  `py2rely config print`, and if nothing is set, ask the user to run `py2rely config add`.
- Don't guess job paths. `ls` the RELION project (`Class2D/`, `Refine3D/`, `Reconstruct/`) to find the
  real job number and the last iteration before writing a path into a command.

## Workflow A: 2D slab filtering

Use this to validate or clean a set of picks using 2D class averages.

```
make_minislabs → normalize_stack → slab class2d → inspect gallery → routines select → rln_map_particles
```

### A1. Extract and normalize slabs
```bash
make_minislabs \
    --in_coords config.json --out_dir stack \
    --extract_shape 500 500 400 --voxel_spacing 5.0 --tomo_type denoised \
    --user_id octopi --session_id 1 --particle_name ribosome --make_stack

normalize_stack \
    --in_stack stack/particles.mrcs --out_stack stack/particles_relion.mrcs --apix 1.54
```
`--extract_shape` is in Å. `--apix` is the tilt-series pixel size. As a SLURM script instead
(writes `slabpick.sh`, which runs both steps):
```bash
py2rely-slurm slab slabpick \
    --in-coords config.json \
    --extract-shape 500,500,400 --voxel-spacing 5.0 --tomo-alg denoised \
    --user-id octopi --session-id 1 --particle-name ribosome --pixel-size 1.54
sbatch slabpick.sh
```
Leave `--out-dir` off here. The script writes to `stack/`, and a given `--out-dir` gets `stack`
appended to it (`--out-dir run1` writes to `run1/stack/`), which the Class2D script won't find.

### A2. Class2D
```bash
py2rely slab class2d -p stack/particles_relion.star \
    --particle-diameter 300 --nr-classes 50 --tau-fudge 2 --class-algorithm 2DEM
```
SLURM (writes `class2d.sh`). It has no `--particles` flag. The script reads
`stack/particles_relion.star`, so the slabs have to be in `stack/`:
```bash
py2rely-slurm slab class2d --particle-diameter 300 --num-classes 50 --tau-fudge 2 \
    --num-gpus 2 --gpu-constraint a100
sbatch class2d.sh
```

### A3. Inspect the class gallery (you do this)
1. Look for an existing gallery: `Class2D/<job>/**/image_gallery.pdf`.
2. If there is none, generate it from the last iteration's classes. It is written next to the `.mrcs`:
   ```bash
   py2rely slab summary -i Class2D/job001/run_it025_classes.mrcs
   ```
3. Read the PDF, look at the class averages, and say which classes show real particle signal and which
   are noise, ice, or junk. Use the class numbers as they are labeled in the gallery. Then let the user
   decide.

For interactive browsing the user can run `py2rely slab extract` (web GUI) themselves.

### A4. Export the selected classes
Always suggest this once classes have been recommended or chosen:
```bash
py2rely routines select -p Class2D/job001/run_it025_data.star -c 1,3,5
```
Class numbers are 1-based. Without `--output`, this runs as a RELION Select job and is added to the
pipeline history (e.g. `Select/job002/particles.star`). With `--output`, it writes to that path.

### A5. Map the curated particles back to CoPick
```bash
rln_map_particles \
    --rln_file Select/job002/particles.star --map_file stack/particle_map.csv \
    --particle_name ribosome --user_id octopi --session_id 1 \
    --user_id_out slabpick --session_id_out 1
```
`--map_file` is the bookkeeping CSV that `make_minislabs` wrote into its output directory.
`--user_id`/`--session_id` are the original picks. The `_out` flags name the curated set.
Add `--rejected_set` to export the rejected particles instead.

## Workflow B: 3D sub-tomogram averaging

Use this to go from CoPick coordinates to a 3D map.

```
prepare particles + prepare tilt-series → prepare relion5-parameters → pipelines sta
    → (class3d → select) → (bin1 / polish) → export star2copick
```

### B1. Import the inputs (fast)
```bash
# Particles: CoPick picks -> input/<session>_<user-id>_<session-id>_<name>.star
py2rely prepare particles -c config.json -s 24aug07a -n ribosome \
    --user-id octopi --session-id 1 --voxel-size 10 --pixel-size 1.54

# Tilt series: AreTomo alignments -> input/<session>_tiltSeries/aligned_tilt_series.star
py2rely prepare tilt-series --base-project /path/to/aretomo3 -s 24aug07a --pixel-size 1.54
```
- `-s/--session` is the experiment session. It has to be the same for particles and tilt series, because
  it's how RELION matches a particle to its tomogram. `--session-id` is the CoPick session ID. Don't
  confuse the two.
- `--pixel-size` is the **unbinned tilt-series** pixel size. `--voxel-size` is the voxel size of the
  tomograms the picks were made on.
- `-x/-y/-z` are the tomogram dimensions in unbinned pixels (default 4096 × 4096 × 1200). Ask if the
  data may differ.
- Several sessions: run both commands once per session, then merge with
  `py2rely prepare combine-particles` and `py2rely prepare combine-tilt-series`.
- `py2rely prepare filter-unused-tilts -p <particles.star> -t <tomograms.star>` drops tomograms that
  contain no particles.
- A reference for the first refinement can be made from an existing map:
  `py2rely prepare template -i map.mrc --output-voxel-size 10`.

### B2. Write the parameter file (fast)
```bash
py2rely prepare relion5-parameters \
    --tilt-series input/24aug07a_tiltSeries/aligned_tilt_series.star \
    --particles input/24aug07a_octopi_1_ribosome.star \
    --tilt-series-pixel-size 1.54 --protein-diameter 290 --symmetry C1 --binning-list 4,2,1
```
This writes `sta_parameters.json`, which every pipeline command reads. `ls input/` for the real file
names first. After merging several sessions, the defaults are `input/full_picks.star` and
`input/aligned_tilt_series.star`. If there is no reference template, add `--denovo-generation True` so the file gets the initial-model
settings. If the pipeline will run 3D classification, also set `--nclasses` to 2 or more (the default
of 1 makes Class3D stop with an error).

### B3. Run the STA pipeline (long)
The pipeline needs either a reference or de novo generation:
```bash
# With a reference template, submitting each RELION job to SLURM through submitit
py2rely pipelines sta -p sta_parameters.json --reference-template template.mrc \
    --submitit True --num-gpus 4 --gpu-constraint a100

# De novo initial model, with 3D classification after refinement. The parameter file must have been
# written with --denovo-generation True and --nclasses 2 or more (see B2).
py2rely pipelines sta -p sta_parameters.json --run-denovo-generation True --run-class3D True \
    --submitit True
```
Without `--submitit True` it runs every job in the current process, which needs GPUs on the current node.
`py2rely prepare relion5-pipeline` takes the same pipeline options and writes a SLURM script for the
whole pipeline instead. With `--run-class3D True`, the default
`--class-selection auto` keeps the best-resolved class. `--class-selection manual` makes the pipeline
exit after Class3D instead, so the user can choose classes with `py2rely routines select` and then
re-run the same `pipelines sta` command to continue.

To watch progress, the user can run `py2rely ui` in the project directory (needs
`pip install "py2rely[dashboard]"`).

### B4. Individual jobs (optional)
Each is also available as `py2rely-slurm routines <name>`, which takes the same job flags and writes
a script. Flags are in [reference.md](reference.md).

| Step | Direct | SLURM script |
|---|---|---|
| Extract pseudo sub-tomograms | `py2rely routines extract` | `py2rely-slurm routines extract-subtomo` → `extract-subtomo.sh` |
| Reconstruct a map | `py2rely routines reconstruct` | `py2rely-slurm routines reconstruct` → `reconstruct-particle.sh` |
| Auto-refine | `py2rely routines refine3d` | `py2rely-slurm routines refine3d` → `refine3d.sh` |
| 3D classification | `py2rely routines class3d` | `py2rely-slurm routines class3d` → `class3d.sh` |
| Solvent mask | `py2rely routines mask-create` | (fast enough to run directly) |
| Post-process (FSC, sharpening) | `py2rely routines post-process` | (fast enough to run directly) |

```bash
py2rely routines class3d --particles Refine3D/job004/run_data.star --parameter sta_parameters.json \
    -r Refine3D/job004/run_class001.mrc --nr-classes 5 --tau-fudge 3

py2rely routines mask-create -m Reconstruct/job005/half1.mrc --threshold 0.1 --extend 3 --width 10
py2rely routines post-process -hm Reconstruct/job005/half1.mrc -m MaskCreate/job006/mask.mrc
```
- After Class3D, which class to keep is the user's call. Then:
  `py2rely routines select -p Class3D/job007/run_it015_data.star -c 2`. Class3D runs 15 iterations
  unless `--nr-iter` says otherwise, so `ls` the job folder for the last `run_it*_data.star`.
- `mask-create`: lower `--threshold` gives a larger mask. If post-process warns about the
  phase-randomised FSC, the edge is too sharp, so raise `--extend` / `--width`. To tune a mask
  visually, the user can run `py2rely mask-create <map.mrc>` (browser GUI).
- `post-process --half-map` points at `half1`. RELION finds `half2` next to it.

### B5. High-resolution refinement and polishing (optional, long)
```bash
py2rely pipelines bin1 -p sta_parameters.json --particles particles.star --tomograms tomograms.star \
    --low-pass 10 --submitit True
py2rely pipelines polish -p sta_parameters.json --particles particles.star --mask mask.mrc \
    --submitit True
```

### B6. Export back to CoPick (fast). This ends the workflow.
```bash
py2rely export star2copick -p Refine3D/job010/run_data.star \
    --configs config.json --sessions 24aug07a \
    --name ribosome --user-id relion --session-id 99
```
`--configs` and `--sessions` are comma-separated lists in matching order, one CoPick config per
session. `--prefix` and `--suffix` (both empty by default) are added
around run names. Pass `--suffix _Vol` if the CoPick runs end in `_Vol`.
CoPick names must not contain underscores, so use dashes in `--name` and `--user-id`.

See [reference.md](reference.md) for the full flag list of each command.
