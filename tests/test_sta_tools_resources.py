from types import SimpleNamespace

import pytest

from py2rely.prepare import parameters
from py2rely.utils import sta_tools


class JobOption:
    def __init__(self, value):
        self.value = value

    def get_boolean(self):
        if isinstance(self.value, str):
            return self.value.lower() == "yes"
        return bool(self.value)


class FakeExecutor:
    instances = []

    def __init__(self, folder):
        self.folder = folder
        self.updates = []
        self.instances.append(self)

    def update_parameters(self, **kwargs):
        self.updates.append(kwargs)

    def submit(self, *args):
        return SimpleNamespace(result=lambda: ("Succeeded", "CPU/job001/"))


def make_helper():
    """Mirror the submitit defaults set in PipelineHelper.__init__ / set_compute_constraints."""
    helper = sta_tools.PipelineHelper.__new__(sta_tools.PipelineHelper)
    helper.use_submitit = True
    helper.cpu_nodes = 1
    helper.ncpus = 16
    helper.mem_per_cpu = 12
    helper.max_oversubscribe = 5
    helper.timeout = 24
    helper.timeout_min = 24 * 60
    helper.gpu_constraint = None
    helper.gpu_nodes = [1, 4]
    helper.num_gpus = 4
    helper.ntasks = helper.num_gpus + 1
    helper.myProject = SimpleNamespace(pipeline_name="pipeline")
    return helper


def make_job(tmp_path, *, use_gpu=False, threads=5, ranks=3):
    return SimpleNamespace(
        OUT_DIR=str(tmp_path / "CPU"),
        joboptions={
            "use_gpu": JobOption(use_gpu),
            "nr_threads": JobOption(threads),
            "nr_mpi": JobOption(ranks),
        },
    )


def submit(monkeypatch, helper, job, tag):
    FakeExecutor.instances.clear()
    monkeypatch.setattr(sta_tools.submitit, "AutoExecutor", FakeExecutor)
    monkeypatch.setattr(sta_tools, "get_load_commands", lambda **kwargs: ("", ""))
    helper.submit_job(job, tag)
    return FakeExecutor.instances[-1]


# --- rank / thread shaping -------------------------------------------------------------------


def test_job_config_shape_reads_ranks_and_threads(tmp_path):
    helper = make_helper()
    assert helper.job_config_shape(make_job(tmp_path, ranks=3, threads=5)) == (3, 5)
    # Jobs with no nr_mpi / nr_threads fall back to a single rank and thread.
    assert helper.job_config_shape(SimpleNamespace(joboptions={})) == (1, 1)


def test_max_ranks_for_respects_oversubscription_factor():
    helper = make_helper()
    # 5x over 16 CPUs leaves room for 80 threads.
    assert helper.max_ranks_for(5) == 16
    assert helper.max_ranks_for(40) == 2
    # Never drops below one rank, even when a single rank already oversubscribes.
    assert helper.max_ranks_for(100) == 1


def test_cpu_shape_honours_config_until_it_oversubscribes(tmp_path):
    helper = make_helper()

    # The configured shape fits: taken as written, never increased to fill the reservation.
    assert helper.cpu_shape(make_job(tmp_path, ranks=3, threads=5)) == (3, 5)

    # Too many ranks for the reservation: only the rank count gives way, threads stay.
    assert helper.cpu_shape(make_job(tmp_path, ranks=10, threads=40)) == (2, 40)


def test_cpu_parallelism_uses_boolean_option_and_sets_mpi_command(tmp_path):
    helper = make_helper()
    job = make_job(tmp_path, use_gpu="No", threads=5, ranks=3)
    job.joboptions["mpi_command"] = JobOption("mpirun")

    helper.apply_parallelism(job, "class3D")

    assert job.joboptions["nr_mpi"].value == 3
    assert job.joboptions["nr_threads"].value == 5
    assert job.joboptions["mpi_command"].value == "mpirun --oversubscribe -n XXXmpinodesXXX"


def test_cpu_parallelism_caps_ranks_that_oversubscribe(tmp_path):
    helper = make_helper()
    job = make_job(tmp_path, use_gpu="No", threads=40, ranks=10)

    helper.apply_parallelism(job, "class3D")

    assert job.joboptions["nr_mpi"].value == 2
    assert job.joboptions["nr_threads"].value == 40


def test_gpu_parallelism_uses_one_leader_and_one_rank_per_gpu(tmp_path):
    helper = make_helper()
    job = make_job(tmp_path, use_gpu="Yes", threads=5, ranks=3)

    helper.apply_parallelism(job, "class3D")

    assert job.joboptions["nr_mpi"].value == 5
    assert job.joboptions["nr_threads"].value == 5


@pytest.mark.parametrize(
    "configured, expected",
    [
        (4, 3),  # even -> odd
        (6, 5),
        (3, 3),  # already odd
        (1, 3),  # auto-refine needs at least three ranks
    ],
)
def test_auto_refine_uses_an_odd_rank_count_of_at_least_three(tmp_path, configured, expected):
    helper = make_helper()
    job = make_job(tmp_path, threads=5, ranks=configured)

    helper.apply_parallelism(job, "refine3D")

    assert job.joboptions["nr_mpi"].value == expected


def test_auto_refine_rejects_a_reservation_too_small_for_three_ranks(tmp_path):
    helper = make_helper()
    job = make_job(tmp_path, threads=40, ranks=10)

    # 3 ranks x 40 threads = 120 threads, over the 5x16 = 80 ceiling; 24 CPUs is enough.
    with pytest.raises(ValueError, match="-cc 24,12"):
        helper.apply_parallelism(job, "refine3D")
    assert job.joboptions["nr_mpi"].value == 10

    helper.ncpus = 24
    helper.apply_parallelism(job, "refine3D")
    assert job.joboptions["nr_mpi"].value == 3


def test_auto_refine_only_warns_for_direct_runs(tmp_path, capsys):
    helper = make_helper()
    helper.use_submitit = False
    job = make_job(tmp_path, threads=40, ranks=10)

    helper.apply_parallelism(job, "refine3D")

    assert job.joboptions["nr_mpi"].value == 3
    output = capsys.readouterr().out
    assert "Auto-refine needs at least 3 ranks" in output
    assert "-cc" not in output


def test_gpu_auto_refine_is_not_limited_by_the_cpu_reservation(tmp_path):
    helper = make_helper()
    job = make_job(tmp_path, use_gpu=True, threads=40)
    helper.apply_parallelism(job, "refine3D")
    assert job.joboptions["nr_mpi"].value == 5


def test_direct_runs_use_available_cpus_and_submitit_uses_the_default(tmp_path, monkeypatch):
    monkeypatch.setattr(sta_tools.os, "sched_getaffinity", lambda pid: set(range(256)), raising=False)

    direct = sta_tools.PipelineHelper(None, requireRelion=False)
    assert direct.ncpus == 256
    job = make_job(tmp_path, threads=8, ranks=32)
    direct.apply_parallelism(job, "class3D")
    assert job.joboptions["nr_mpi"].value == 32

    queued = sta_tools.PipelineHelper(None, requireRelion=False, use_submitit=True)
    assert queued.ncpus == 16


def test_jobs_without_mpi_option_are_left_alone(tmp_path):
    helper = make_helper()
    job = SimpleNamespace(joboptions={"nr_threads": JobOption(5)})

    helper.apply_parallelism(job, "mask_create")

    assert job.joboptions["nr_threads"].value == 5
    assert "nr_mpi" not in job.joboptions


def test_refinement_models_combine_weights_through_disk():
    assert parameters.Refine3D.model_fields["do_combine_thru_disc"].default == "yes"
    assert parameters.Class3D.model_fields["do_combine_thru_disc"].default == "yes"


# --- Slurm reservations ----------------------------------------------------------------------


def test_cpu_submission_reserves_exactly_the_cpu_constraint(tmp_path, monkeypatch):
    helper = make_helper()
    executor = submit(monkeypatch, helper, make_job(tmp_path), "CPU job")

    # One task holding the whole -cc reservation; mpirun --oversubscribe fills it.
    assert executor.updates[0]["slurm_partition"] == "cpu"
    assert executor.updates[0]["tasks_per_node"] == 1
    assert executor.updates[0]["cpus_per_task"] == 16
    assert executor.updates[0]["slurm_mem"] == "192G"
    assert "slurm_mem_per_cpu" not in executor.updates[0]
    assert executor.updates[1]["slurm_additional_parameters"] == {"nodes": 1}
    assert executor.updates[1]["slurm_constraint"] is None


def test_gpu_submission_requests_gpus_and_node_range(tmp_path, monkeypatch):
    helper = make_helper()
    helper.gpu_constraint = "h200"
    executor = submit(monkeypatch, helper, make_job(tmp_path, use_gpu=True, ranks=5), "GPU job")

    assert executor.updates[0]["slurm_partition"] == "gpu"
    assert executor.updates[0]["cpus_per_task"] == 16
    assert executor.updates[0]["slurm_mem_per_cpu"] == "12G"
    assert "slurm_mem" not in executor.updates[0]
    assert executor.updates[1]["slurm_additional_parameters"] == {"nodes": "1-4", "gpus": 4}
    assert executor.updates[1]["slurm_constraint"] == "h200"


def test_gpu_submission_spans_nodes_when_gpus_exceed_one_node(tmp_path, monkeypatch):
    helper = make_helper()
    helper.gpu_nodes = [2, 4]
    helper.num_gpus = 8
    executor = submit(monkeypatch, helper, make_job(tmp_path, use_gpu=True, ranks=9), "GPU job")

    assert executor.updates[1]["slurm_additional_parameters"] == {"nodes": "2-4", "gpus": 8}


def test_gpu_constraint_is_not_applied_to_cpu_jobs(tmp_path, monkeypatch):
    helper = make_helper()
    helper.gpu_constraint = "h200"
    executor = submit(monkeypatch, helper, make_job(tmp_path, use_gpu=False), "CPU job")

    assert executor.updates[1]["slurm_constraint"] is None
