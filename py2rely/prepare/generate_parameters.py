from py2rely.routines.submit_slurm import validate_even_gpus
import py2rely.routines.submit_slurm as my_slurm
from py2rely.utils import common
from py2rely import cli_context
import rich_click as click
from typing import List

@click.group()
@click.pass_context
def cli(ctx):
    pass

# Create the boilerplate JSON file with a default file path
@cli.command(context_settings=cli_context, no_args_is_help=True)
@click.option("-o","--output",type=str,required=False,default='sta_parameters.json',
              help="The Saved Parameter Path",)
@click.option("-ts","--tilt-series",type=str,required=False,default="input/tiltSeries/aligned_tilt_series.star",
              help="Path to Starfile with Tilt Series Alignments")
@click.option("-p","--particles",type=str,required=False,default="input/full_picks.star",
              help="Path to Starfile with Particle Coordinates")
@click.option("-mo","--motion",type=str,required=False,default=None,
              help="Path to Starfile with Per-Tilt Motion Trajectories (e.g. motion.star from a "
                   "Polish job). Paired with --tilt-series and applied to every RELION job in the "
                   "pipeline. Optional.")
@click.option("-ps","--tilt-series-pixel-size",type=float,required=False,default=1.54,
              help="Pixel Size for the Tilt Series (in Angstroms)")
@click.option("-s","--symmetry",type=str,required=False,default="C1",
              help="Protein Symmetry")
@click.option("-lp","--low-pass", type=float, required=False,default=50,
              help="Low-Pass Filter for the Reference Template (in Angstroms)")
@click.option("-pd","--protein-diameter",type=float,required=False,default=290,
              help="Protein Diameter")
@click.option("--max-dose", '-md', type=float, required=False, default=-1,
              help="Maximum Dose for Extraction Step (in e-/Å^2)")
@click.option("-dg","--denovo-generation",type=bool,required=False,default=False,
              help="Create Template Parameters for Denovo Model Generation")
@click.option("-bs","--box-scaling",type=float,required=False,default=2.0,
              help="Default Padding for Sub-Tomogram Averaging")
@click.option("--nclasses", '-nc', type=int, required=False, default=1,
              help="Number of Classes for 3D Auto Classification")
@click.option('--ninit-models', '-nim', type=int, required=False, default=1,
              help="Number of Classes for Initial Model (Denovo) Generation")
@click.option("-bl","--binning-list", type=str, required=False, default="4,2,1",
              callback=my_slurm.parse_int_list,
              help="List of Binning Factors to Process the Refinement Steps (provided as a comma-separated list)")
@click.option('--nthreads', '-nj', type=int, required=False, default=8,
              help="Number of Threads for the Pipeline.")
@click.option("--nprocesses", "-np", type=int, required=False, default=3,
              help="Number of MPI processes per CPU job. Used as written unless it would "
                   "oversubscribe the --cpu-constraint reservation, in which case it is "
                   "capped down; it is never increased. GPU jobs ignore this and use "
                   "--num-gpus + 1 ranks.")
def relion5_parameters(
    output: str,
    tilt_series: str,
    particles: str,
    motion: str,
    tilt_series_pixel_size: float,
    symmetry: str,
    low_pass: float,
    protein_diameter: float,
    max_dose: float,
    denovo_generation: bool,
    box_scaling: float,
    binning_list: List[int],
    nclasses: int,
    ninit_models: int,
    nthreads: int,
    nprocesses: int,
    ):
    """
    Generate a JSON file with the default parameters for the py2rely.
    """

    create_relion5_parameters(
        output, tilt_series, particles,
        tilt_series_pixel_size, symmetry, low_pass, max_dose,
        protein_diameter, denovo_generation, box_scaling,
        binning_list, nclasses, ninit_models, nthreads, nprocesses,
        motion=motion,
    )

def create_relion5_parameters(
    output: str,
    tilt_series: str,
    particles: str, 
    tilt_series_pixel_size: float,
    symmetry: str,
    low_pass: float,
    max_dose: float,
    protein_diameter: float,
    denovo_generation: bool,
    box_scaling: float,
    binning_list: List[int],
    nclasses: int,
    ninit_models: int,
    nthreads: int,
    nprocesses: int,
    motion: str = None,
    ):
    import py2rely.prepare.parameters as parameters
    from py2rely.utils import sta_tools
    from rich.console import Console
    from rich.table import Table
    import json, os

    console = Console()
    console.rule("[bold cyan]Generate Relion5 Pipeline Parameters")

    if not os.path.exists(particles):
        raise FileNotFoundError(f"Input particles file not found: {particles}")

    if not os.path.exists(tilt_series):
        raise FileNotFoundError(f"Input tiltseries file not found: {tilt_series}")

    if motion and not os.path.exists(motion):
        raise FileNotFoundError(f"Input motion trajectories file not found: {motion}")

    # --- parameter summary table ---
    table = Table(title="[bold blue]Configuration Summary", header_style="bold magenta")
    table.add_column("Parameter", style="cyan", no_wrap=True)
    table.add_column("Value", style="white")
    table.add_row("Tilt Series File", tilt_series)
    table.add_row("Particles File", particles)
    table.add_row("Motion File", motion or "None")
    table.add_row("Pixel Size (Å)", str(tilt_series_pixel_size))
    table.add_row("Symmetry", symmetry)
    table.add_row("Low-Pass Filter (Å)", str(low_pass))
    table.add_row("Protein Diameter (Å)", str(protein_diameter))
    table.add_row("Max Dose (e-/Å^2)", str(max_dose))
    table.add_row("Box Scaling", str(box_scaling))
    table.add_row("Binning List", str(binning_list))
    table.add_row("Number of Classes", str(nclasses))
    table.add_row("Denovo Generation", str(denovo_generation))
    table.add_row("Nthreads", str(nthreads))
    table.add_row("Nprocesses", str(nprocesses))
    console.print(table)

    # pipeliner substitutes nr_mpi into XXXmpinodesXXX, and nr_mpi is written into every
    # job below, so the rank count always comes from the config rather than being baked in here.
    my_mpi_command = "mpirun -n XXXmpinodesXXX"
    default_config = parameters.ProcessingConfigRelion5(
        resolutions=parameters.ResolutionParameters(
            angpix=tilt_series_pixel_size,
            box_scaling=box_scaling,
            binning_list=str(binning_list)
        ),
        initial_model=parameters.InitialModel(
            in_tomograms=tilt_series,
            in_trajectories=motion,
            use_direct_entries="yes",
            nr_iter=70,
            nr_classes=ninit_models,
            tau_fudge=4,
            particle_diameter=protein_diameter,
            sym_name=symmetry,
            do_run_C1="yes",
            nr_pool=16,
            use_gpu="yes",
            gpu_ids="",
            nr_threads=nthreads
        ) if denovo_generation else None,
        reconstruct=parameters.Reconstruct(
            in_tomograms=tilt_series,
            in_trajectories=motion,
            in_particles= particles,
            do_use_direct_entries="yes",
            do_from2d="yes",
            crop_size=-1,
            point_group=symmetry,
            nr_threads=nthreads,
            nr_mpi=nprocesses,
            mpi_command=my_mpi_command
        ),
        pseudo_subtomo=parameters.PseudoSubtomo(
            in_tomograms=tilt_series,
            in_trajectories=motion,
            in_particles=particles,
            do_use_direct_entries="yes",
            crop_size=-1,
            max_dose=max_dose,
            do_float16="yes",
            do_output_2dstacks="yes",
            nr_threads=nthreads,
            nr_mpi=nprocesses,
        ),
        refine3D=parameters.Refine3D(
            in_tomograms=tilt_series,
            in_trajectories=motion,
            use_direct_entries="yes",
            ref_correct_greyscale="yes",
            ini_high=low_pass,
            sym_name=symmetry,
            do_ctf_correction= "yes",
            ctf_intact_first_peak= "no",
            particle_diameter= protein_diameter,
            do_zero_mask= "yes",   
            do_solvent_fsc="no",
            sampling="7.5 degrees",
            offset_range= 5,
            offset_step= 1,
            auto_local_sampling="1.8 degrees",
            relax_sym= "",
            auto_faster="no",
            nr_pool= 30,   
            use_gpu= "yes",
            gpu_ids= "",
            nr_threads=nthreads,
            nr_mpi=nprocesses,
            mpi_command=my_mpi_command,
            do_combine_thru_disc="yes",
            other_args="" # --maxsig 3000
        ),
        class3D=parameters.Class3D(
            in_tomograms=tilt_series,
            in_trajectories=motion,
            use_direct_entries="yes",
            ref_correct_greyscale="yes",
            ini_high=int(low_pass/2),
            sym_name=symmetry,
            do_ctf_correction= "yes",
            ctf_intact_first_peak= "no",
            nr_classes= nclasses,
            tau_fudge= 3,
            nr_iter= 15,
            do_fast_subsets="no",
            particle_diameter= protein_diameter,
            do_zero_mask= "yes",   
            highres_limit= -1,
            dont_skip_align= "no",
            sampling="7.5 degrees",
            offset_range= 5,
            offset_step= 1,
            do_local_ang_searches="yes",
            allow_coarser= "no",
            nr_pool= 30, 
            use_gpu= "no",
            gpu_ids= "",
            nr_threads=nthreads,
            nr_mpi=nprocesses,
            mpi_command=my_mpi_command,
            do_combine_thru_disc="yes",
            sigma_tilt= 0,
            other_args=""
        ),
        select=parameters.SelectParticles(
            do_select_values="yes",
            select_label="rlnClassNumber"
        ),
        mask_create=parameters.MaskCreate(
            lowpass_filter=20,
            extend_inimask=3,
            width_mask_edge=5
        ),
        ctf_refine=parameters.CtfRefine(
            in_tomograms=tilt_series,
            in_trajectories=motion,
            use_direct_entries="yes",
            do_defocus="yes",
            focus_range=3000,
            do_reg_def="yes",
            lambda_param=0.1,
            do_scale="yes",
            do_frame_scale="yes",
            nr_threads=nthreads,
            nr_mpi=nprocesses,
        ) if 1 in binning_list else None,
        bayesian_polish=parameters.BayesianPolish(
            in_tomograms=tilt_series,
            in_trajectories=motion,
            use_direct_entries="yes",
            max_error=5,
            do_motion="yes",
            sigma_vel=0.2,
            sigma_div=5000,
            nr_threads=nthreads,
            nr_mpi=nprocesses,
        ) if 1 in binning_list else None
    )

    # Save the parameters to a JSON file. Unset optional inputs (e.g. in_trajectories when no
    # --motion is given) are dropped from each section so parse_params never writes a Python
    # None into a joboption; whole sections that are None (e.g. initial_model) are kept so
    # parse_params can still raise a clear error when a missing step is requested.
    config = {
        step: ({k: v for k, v in opts.items() if v is not None} if isinstance(opts, dict) else opts)
        for step, opts in default_config.model_dump(by_alias=True).items()
    }
    with open(output, "w") as f:
        json.dump(config, f, indent=4)
    console.print(f"[green]Parameters JSON saved to[/green] [b]{output}[/b]")    

    # Print the Box Sizes after the parameters are saved
    utils = sta_tools.PipelineHelper(None, requireRelion=False)
    utils.read_json_params_file(output)


@cli.command(context_settings=cli_context, no_args_is_help=True)
@common.add_sta_options
@click.option('-ndays', '--num-days', type=int, required=False, default=14,
              help='Number of days to request for the SLURM job')
@click.option("--new-pipeline", type=bool, required=False, default=True,
              help="Create a new pipeline trajectory")
@common.add_submitit_options
def relion5_pipeline(
    parameter: str,
    reference_template: str,
    run_denovo_generation: bool,
    run_class3d: bool,
    class_selection: str,
    num_gpus: int, 
    num_days: int,
    new_pipeline: bool,
    extract3d: bool,
    manual_masking: bool,
    cpu_constraint: str,
    gpu_constraint: str,
    timeout: int
    ):
    """
    Generate a SLURM Shell Script to Submit the Relion5 STA Pipeline.
    """

    run_relion5_pipeline(
        parameter, reference_template, run_denovo_generation,
        run_class3d, class_selection, num_gpus, num_days, new_pipeline,
        extract3d, manual_masking, cpu_constraint, gpu_constraint, timeout
    )

def run_relion5_pipeline(
    parameter: str,
    reference_template: str,
    run_denovo_generation: bool,
    run_class3d: bool,
    class_selection: str,
    num_gpus: int, 
    num_days: int,
    new_pipeline: bool,
    extract3d: bool,
    manual_masking: bool,
    cpu_constraint: str,
    gpu_constraint: str,
    timeout: int
    ):
    from rich.console import Console
    import os

    console = Console()
    console.rule("[bold cyan]Generate Relion5 Slurm Submission")

    # Delete Existing Output Directories for a fresh new pipeline run
    if new_pipeline and os.path.exists('output_directories.json'):
        print('\nDeleting Existing Output Directories for a fresh new pipeline run')
        os.remove('output_directories.json')
    if new_pipeline and os.path.exists('output_directories_history.json'):
        print('Deleting Existing Output Directories-History for a fresh new pipeline run')
        os.remove('output_directories_history.json')

    # Check the provided parameter file to see if run-denovo generation parameters are available.

    if run_denovo_generation:
        print("Generating Initial Model with Denovo Reconstruction")
        init_model_command = "--run-denovo-generation True"
    elif reference_template:
        print(f"Generating Initial Model with Reference Template: {reference_template}")
        init_model_command = f"--reference-template {reference_template}"
    else:
        print("Generating Initial Model with Particle Reconstruction")
        init_model_command = ""

    # Add other optional parameters
    op_cmd = []
    if run_class3d:
        op_cmd.append(f"--run-class3D True --class-selection {class_selection}")
    if extract3d:
        op_cmd.append("--extract3D True")
    if manual_masking:
        op_cmd.append("--manual-masking True")
    op_cmd = " ".join(op_cmd)

    # Base Command
    cmd = [
        f"py2rely pipelines sta", f"--parameter {parameter}"
    ]
    if len(init_model_command) > 0: cmd.append(init_model_command) 

    # Pipeline Optional Flags
    if len(op_cmd) > 0: cmd.append(op_cmd) 

    # Compute options
    gpu_submitit = f'--num-gpus {num_gpus} -gc "{gpu_constraint}"' if gpu_constraint else f"--num-gpus {num_gpus}"
    cmd.append(f"--submitit True --timeout {timeout} --cpu-constraint {cpu_constraint} {gpu_submitit}")

    command = " \\\n    ".join(cmd)

    # Create the SLURM shell script
    my_slurm.create_shellsubmit(
        job_name='rln5',
        output_file="rln5_pipeline.out",
        shell_name="pipeline.sh",
        command=command,
        num_gpus=0,
        total_time=f'{num_days}-00:00:00' # request ndays
    )

    console.rule("[bold green]Submission Ready")
    console.print(f"[green]SLURM shell script written as[/green] [b]pipeline.sh[/b]\n")


if __name__ == "__main__":
    cli()
