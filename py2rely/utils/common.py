from py2rely.routines.submit_slurm import validate_gpu_constraint, validate_even_gpus
import rich_click as click

def add_sta_options(func):
    """
    Decorator to add common STA pipeline options to a Click command.
    """
    options = [
        click.option(
            "-p","--parameter",type=str,required=True,
            default='sta_parameters.json',
            help="The Saved Parameter Path" ),
        click.option(
            "-rt","--reference-template",type=str,
            required=False,default=None,
            help="Provided Template for Preliminary Refinment (Optional)" ),
        click.option(
            "-dg","--run-denovo-generation",type=bool,
            required=False, default=False, metavar="BOOL",
            help="Generate Initial Reconstruction with Denovo" ),
        click.option(
            "-rc3d","--run-class3D",type=bool, 
            required=False, default=False, metavar="BOOL",
            help="Run 3D-Classification Job After Refinement" ),
        click.option(
            '--class-selection', '-cs', 
            required=False, default='auto',
            type=click.Choice(['auto', 'manual'], case_sensitive=False),
            help="Method for Selecting Classes After 3D Classification" ),
        click.option(
            "--extract3D","-e3d",type=bool,
            required=False, default=False, metavar="BOOL",
            help="Extract 3D Particles Before Initial Model Generation" ),
        click.option(
            "--manual-masking", "-mm",type=bool,
            required=False, default=False, metavar="BOOL",
            help="Apply Manual Masking After First Refinement Job" ),
    ]
    # Add options in reverse order to preserve correct order
    for option in reversed(options):  
        func = option(func)
    
    return func

def add_submitit_options(func):
    """
    Decorator to add submitit option to a Click command.
    """
    options = [
        click.option(
            '--num-gpus', '-ng', type=int, default=4,
            help='Number of GPUs to Use for Processing',
            callback=validate_even_gpus),
        click.option(
            '--gpu-constraint', '-gc', type=str, default=None,
            help='GPU architecture constraint for the Slurm job. Provide a single architecture (e.g. a100) or multiple options( e.g. "a100|h100"). Defaults is no constraint.',
            callback=validate_gpu_constraint),
        click.option(
            '--cpu-constraint', '-cc', type=str, default='16,8',
            help='CPUs and mem-per-cpu to reserve for each CPU job. (e.g., "16,8" for 16 CPUs and 8GB '
                 'per CPU, i.e. 128GB total). nr_mpi/nr_threads come from sta_parameters.json; ranks '
                 'are capped so the job oversubscribes this reservation by at most 5x. Memory scales '
                 'with box size (~box^3); raise the budget for boxes much above 400.'),
        click.option(
            '--timeout', '-t', type=int, default=48,
            help="SLURM job timeout per trial when using submitit (hours)"),
    ]
    # Add options in reverse order to preserve correct order
    for option in reversed(options):
        func = option(func)
    return func

def add_core_slurm_options(func):
    """
    Decorator to add core SLURM compute options to a Click command.
    """
    options = [
        click.option("-ng", "--num-gpus", type=int, required=False, default=4,
                     help="Number of GPUs to Use for Processing",
                     callback=validate_even_gpus),
        click.option("-gc", "--gpu-constraint", required=False, default=None,
                     help="GPU Constraint for Slurm Job",
                     callback=validate_gpu_constraint)
    ]
    for option in reversed(options):  # Add options in reverse order to preserve correct order
        func = option(func)
    return func