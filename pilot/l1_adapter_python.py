"""
Python L1 adapter for pilot evaluation.

The Python L1 verifier (v0.2, inherited from LLMCryptoDrift) requires
artifact_path + task_spec_path. This adapter generates task_spec
per task_id (KEM / SIG / Hybrid).
"""
import json, pathlib, tempfile

from languages.python.l1_verifier_v2 import verify as py_l1_verify


TASK_SPECS = {
    "task1": {
        "task_id": "task1",
        "task_spec_required": {"algorithm": "ML-KEM-768", "parameter_set": "768"}
    },
    "task2": {
        "task_id": "task2",
        "task_spec_required": {"algorithm": "ML-DSA-65", "parameter_set": "65"}
    },
    "task3": {
        "task_id": "task3",
        "task_spec_required": {
            "algorithm": "ML-KEM-768",
            "parameter_set": "768",
            "hybrid_components": ["X25519"]
        }
    },
}


def py_l1(task_id, artifact_path):
    """Run Python L1 verifier for a given task_id."""
    spec = TASK_SPECS[task_id]
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="_l1_spec_"))
    spec_path = tmp / "task_spec.json"
    spec_path.write_text(json.dumps(spec))
    return py_l1_verify(str(artifact_path), str(spec_path))
