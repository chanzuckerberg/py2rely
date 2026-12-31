# py2rely CLI flag reference

This is a short summary of `py2rely <group> <cmd> --help` (py2rely 0.7). `*` marks a required flag,
`[x]` is the default, and `BOOL` marks an option that needs a value (`True` or `False`). It is not a
bare flag. If anything here disagrees with `--help` on the installed version, `--help` is
correct.

## prepare

### prepare particles
- I/O: `*-c/--config` · `*-s/--session` (experiment session) · `-ps/--pixel-size` [1.54] (tilt-series Å) ·
  `-o/--output` [input]
- CoPick query: `*-n/--name` · `-uid/--user-id` · `-sid/--session-id` · `-a/--authors` (CryoET Data
  Portal authors, quoted)
- Filters: `-rids/--run-ids` (comma list) · `-vs/--voxel-size` (voxel size of the picked tomograms)
- Tomogram dimensions: `-x` [4096] · `-y` [4096] · `-z` [1200]
- Optics: `-v/--voltage` [300] · `-sa/--spherical-aberration` [2.7] · `-ac/--amplitude-contrast` [0.07] ·
  `-og/--optics-group` [1] · `-ogn/--optics-group-name` [opticsGroup1] · `--relion5` BOOL [True]
  (centered coordinates)

### prepare import-particles
`*-i/--input` (STAR file with coordinates) · `-o/--output` [full_picks.star] · `-x/-y/-z` ·
`-ps/--pixel-size` [1.54] · the same optics flags as `prepare particles`

### prepare tilt-series
- I/O: `--base-project` (AreTomo project folder) · `*-s/--session` · `-r/--run` (default: every run in
  the session) · `-o/--output` [input]
- `-ps/--pixel-size` [1.54] (unbinned) · `-td/--total-dose` [60] (only a fallback for older AreTomo3
  output with no per-tilt dose in `_TLT.txt`) · `-sym/--symlinks` (directory for MRCS symlinks) ·
  the same optics flags as `prepare particles`
- Searches `{base-project}/{session}/{run}/*_CTF.txt` and reads the matching `.mrc`, `.aln`,
  `_order_list.csv`, and `_CTF.txt`.

### prepare combine-particles / combine-tilt-series
`*-i/--input` (STAR files to merge) · `-o/--output` [input/full_picks.star |
input/aligned_tilt_series.star] · `-sm/--skip-missing` BOOL [False]

### prepare filter-unused-tilts
`*-p/--particles` · `*-t/--tomograms`

### prepare relion5-parameters
- I/O: `-ts/--tilt-series` [input/tiltSeries/aligned_tilt_series.star] · `-p/--particles`
  [input/full_picks.star] · `-mo/--motion` (optional `motion.star`, applied to every job) ·
  `-ps/--tilt-series-pixel-size` [1.54] · `-o/--output` [sta_parameters.json]
- Particle: `-s/--symmetry` [C1] · `-pd/--protein-diameter` [290] · `-lp/--low-pass` [50] (Å, for the
  reference template)
- Pipeline: `-dg/--denovo-generation` BOOL [False] · `-bs/--box-scaling` [2.0] · `-nc/--nclasses` [1] ·
  `-nim/--ninit-models` [1] · `-bl/--binning-list` [4,2,1]
- Compute: `-nj/--nthreads` [8] · `-np/--nprocesses` [3] (MPI ranks per CPU job; GPU jobs use GPUs + 1) ·
  `-md/--max-dose` [-1] (e-/Å², for extraction)

### prepare relion5-pipeline
Writes a SLURM script for the whole STA pipeline. Same pipeline flags as `pipelines sta`, plus
`-ndays/--num-days` [14] · `-ng/--num-gpus` [4] · `-gc/--gpu-constraint` · `-cc/--cpu-constraint`
[16,8] · `-t/--timeout` [48] · `--new-pipeline` BOOL [True]

### prepare template
`*-i/--input` (MRC map) · `-ivs/--input-voxel-size` (default: MRC header) · `*-ovs/--output-voxel-size`
(should match the tomograms) · `-b/--box-size` · `-c/--center` · `-lp/--low-pass` (default 2 × output
voxel size) · `--invert` · `-m/--mirror` · `-o/--output`

## slab

### slab class2d (direct)
- `*-p/--particles` [stack/particles_relion.star]
- `-nc/--nr-classes` [3] · `-ni/--nr-iter` · `-tau/--tau-fudge` [2] · `-alg/--class-algorithm`
  [2DEM|VDAM] · `-pd/--particle-diameter` [300] · `--highres-limit` [-1] (Å, -1 is Nyquist) ·
  `--do-ctf-correction` [no] · `--ctf-intact-first-peak` [no] · `--dont-skip-align` [yes] ·
  `-cc/--center-class` [yes] (these four take `yes` or `no`)
- `--use-gpu` [yes] · `--nr-threads` [16]

### slab summary
`*-i/--input` (e.g. `Class2D/job001/run_it025_classes.mrcs`). Writes `image_gallery.pdf` beside it.

### slab auto-class-ranker
`*--parameter-path` [class_average_parameters.json] · `*--min-class-job` [1] · `*--max-class-job` [25] ·
`--rank-threshold` [0.5]

### slab extract / slab extract-desktop
Interactive GUIs for browsing and exporting Class2D jobs (web: `-s/--server` [127.0.0.1],
`-p/--port` [7860]). The user runs these.

## pipelines

All three take the submitit options: `-s/--submitit` BOOL [False] (write `--submitit True`) · `-cc/--cpu-constraint` [16,8]
(CPUs,GB-per-CPU) · `-gc/--gpu-constraint` (e.g. `a100` or `"a100|h100"`) · `-ng/--num-gpus` [4] ·
`-t/--timeout` [48] (hours)

### pipelines sta
`*-p/--parameter` [sta_parameters.json] · `-rt/--reference-template` · `-dg/--run-denovo-generation`
BOOL [False] · `-e3d/--extract3D` BOOL [False] · `-rc3d/--run-class3D` BOOL [False] ·
`-cs/--class-selection` [auto|manual] · `-mm/--manual-masking` BOOL [False]

### pipelines bin1
`*-p/--parameter` · `*-tomo/--tomograms` [tomograms.star] · `*-pts/--particles` [particles.star] ·
`-m/--mask` (created if omitted) · `*-lp/--low-pass` [10] · `-rr/--rerun` BOOL [False]

### pipelines polish
`*-p/--parameter` · `*-pts/--particles` [particles.star] · `*-m/--mask` [mask.mrc] ·
`-tomo/--tomograms` · `-mo/--motion` · `-niter/--num-iterations` [5]

## routines

### routines extract
`*-p/--particles` · `-t/--tomogram` · `-m/--motion` · `-param/--parameter` (derives box and crop size) ·
`-bf/--binfactor` [1] · `-bs/--boxsize` · `-cs/--cropsize` · `-j/--nthreads` [8] · `-np/--nprocesses` [1] ·
`-apex/--apex` BOOL [False] (no CTF pre-multiplication, for APEX-corrected data)

### routines reconstruct
`*-p/--particles` (e.g. `Refine3D/job001/run_data.star`) · `-t/--tomograms` · `-m/--motion` ·
`-param/--parameter` · `-bf/--binfactor` [1] · `-bs/--boxsize` [256] · `-cs/--cropsize` [256] ·
`-sym/--symmetry` [C1] · `-j/--nthreads` [8] · `-np/--nprocesses` [1]

### routines refine3d
- I/O: `-param/--parameter` (see precedence below) · `*-p/--particles` ·
  `*-r/--reference` · `*-ma/--mask` · `*-t/--tomogram` · `-mo/--motion` · `--continue-iter` (e.g.
  `Refine3D/job009/run_it008_optimiser.star`)
- `-d/--diameter` [280] · `-sym/--symmetry` [C1] · `*-lp/--low-pass` [15] ·
  `-rcg/--ref-correct-greyscale` BOOL [True]
- `-ang/--sampling-angle` ["7.5 degrees"] · `-lan/--local-sampling-angle` ["1.8 degrees"]. Choices are
  30, 15, 7.5, 3.7, 1.8, 0.9, 0.5, 0.2, 0.1, each written as `"<n> degrees"` in quotes.
- `-j/--nthreads` [8] · `-np/--nprocesses` [1] · `-g/--use-gpu` BOOL [True] · `-npool/--nr-pool` [16]
- Precedence with `--parameter`: the JSON's refine3D block supplies diameter, symmetry, low-pass, and
  sampling, so `--diameter`, `--symmetry`, `--low-pass`, and the sampling angles are ignored. The inputs
  and compute settings always come from the command line, including their defaults: `--particles`,
  `--tomogram`, `--reference`, `--mask`, `--motion`, `--nthreads`, `--nprocesses`, `--nr-pool`,
  `--use-gpu`, `--ref-correct-greyscale`. Pass those explicitly.

### routines class3d
`*--particles` (no short flag) · `*--parameter` [sta_parameters.json] · `*-r/--reference` · `-m/--mask` ·
`-t/--tomogram` · `--ini-high` (low-pass for the model) · `-tau/--tau-fudge` [3] · `--nr-classes` [5] ·
`-ni/--nr-iter` (15 if unset) · `-rcg/--ref-correct-greyscale` BOOL [True] · `-align/--align-particles`
BOOL [False] (leave False when alignments already exist)

### routines mask-create
`*-m/--map` (e.g. `Reconstruct/job001/half1.mrc`) · `-thr/--threshold` [0.1] · `-ext/--extend` [3] ·
`-w/--width` [10] · `-lp/--low-pass` [15] · `-j/--nthreads` [16]

### routines post-process
`*-hm/--half-map` (path to `half1`) · `*-m/--mask` · `-lp/--low-pass`

### routines select
`*-p/--particles` · `*-c/--classes` (comma list, 1-based) · `-o/--output` (if omitted, runs as a RELION
Select job in the pipeline)

## export

### export star2copick
`*-p/--particles` · `*-c/--configs` (comma list, one per session) · `*-s/--sessions` (comma list,
matching `rlnTomoName`) · `*-n/--name` · `-uid/--user-id` [relion] · `-sid/--session-id` [99] ·
`--prefix` [""] · `--suffix` [_Vol] (CoPick run = prefix + run + suffix) · `-x/--dim-x` [4096] · `-y/--dim-y` [4096] · `-z/--dim-z` [1200]

### export class2star
`*-p/--parameter` · `*-cj/--class-job` [job001] · `*--export-classes` (comma list) · `*--export-path`

## py2rely-slurm (writes a `.sh`, runs nothing)

### py2rely-slurm slab slabpick → slabpick.sh
`*-ic/--in-coords` (CoPick config, or a comma list of configs) · `-iv/--in-vols` · `-o/--out-dir` (default `stack`; a given value gets `/stack` appended) ·
`-ta/--tomo-alg` · `-uid/--user-id` · `-pn/--particle-name` · `-sid/--session-id` ·
`*-es/--extract-shape` [500,500,400] (Å, comma-separated) · `-vs/--voxel-spacing` [5] ·
`-ps/--pixel-size` [1.54]

### py2rely-slurm slab class2d → class2d.sh
`-diam/--particle-diameter` [300] · `-tau/--tau-fudge` [2] · `-nclass/--num-classes` [5] (single value
or `min,max,interval`) · `-hl/--highres-limit` [-1] · `-alg/--class-algorithm` [2DEM|VDAM] ·
`-ng/--num-gpus` [2] · `-gc/--gpu-constraint` · `-nj/--num-threads` [16] ·
`-nt/--bootstrap-ntrials` [0]. Reads `stack/particles_relion.star`.

### py2rely-slurm routines class3d → class3d.sh
Same flags as `routines class3d`. `--nr-classes` also accepts `min,max,interval`.

### py2rely-slurm routines refine3d → refine3d.sh
Same flags as `routines refine3d`, plus `-ng/--num-gpus` [4] · `-gc/--gpu-constraint` [h100]

### py2rely-slurm routines reconstruct → reconstruct-particle.sh
Same flags as `routines reconstruct`.

### py2rely-slurm routines extract-subtomo → extract-subtomo.sh
Same flags as `routines extract`.

## slabpick tools (underscore flags)

### make_minislabs
`*--in_coords` (CoPick config, or one or more STAR files) · `--in_vol` · `*--out_dir` ·
`*--extract_shape X Y Z` (Å, space-separated) · `*--voxel_spacing` · `--extension` (zarr or mrc) ·
`--tomo_type` · `--user_id` · `--session_id` · `--particle_name` (required with CoPick) ·
`--make_stack` (particle stack and not galleries) · `--invert_contrast` · `--angles` ·
`--gallery_shape ROWS COLS`

### normalize_stack
`*--in_stack` (.mrcs) · `*--out_stack` · `--apix` (tilt-series pixel size) · `--voxel_spacing`

### rln_map_particles
`*--rln_file` · `*--map_file` · `--coords_file` · `--particle_name` · `*--session_id` · `*--user_id` ·
`--particle_name_out` · `*--session_id_out` · `--user_id_out` · `--apix` · `--rejected_set`

## Setup and monitoring

- `py2rely config print | add | import`: the `python_load` / `relion_load` lines written into every
  SLURM script.
- `py2rely ui`: pipeline dashboard. `-p/--port` [3000] · `--host` [127.0.0.1] · `-nb/--no-browser`.
- `py2rely mask-create <map.mrc>`: interactive mask tuner in the browser (same server flags).
- `py2rely mcp install | status | uninstall`: register the py2rely MCP server with Claude Code or
  Claude Desktop.
