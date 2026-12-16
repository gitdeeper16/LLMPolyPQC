#!/usr/bin/env python3
"""
LLMPolyPQC - Artifact Generator.

Usage:
    python3 pilot/generate_artifacts.py --dry-run
    python3 pilot/generate_artifacts.py --limit 1 --language python --task task1
    python3 pilot/generate_artifacts.py --generate-all
    python3 pilot/generate_artifacts.py --resume
    python3 pilot/generate_artifacts.py --validate
"""
import argparse
import datetime
import hashlib
import json
import pathlib
import sys

ROOT = pathlib.Path.cwd()   # cwd - allows running in tmpdir for tests
sys.path.insert(0, str(ROOT))

try:
    import yaml
except ImportError:
    print("pip install pyyaml", file=sys.stderr)
    sys.exit(3)

from pilot.providers.stub_provider import StubProvider
from pilot.providers.openai_provider import OpenAIProvider
from pilot.providers.gemini_provider import GeminiProvider

EXT = {"python": "py", "rust": "rs", "go": "go", "c": "c", "java": "java"}
LANGUAGES = ["python", "rust", "go", "c", "java"]
TASKS = ["task1", "task2", "task3"]
RUNS_PER_TASK = 12

TASK_NAMES = {
    "task1": "kem",
    "task2": "sig",
    "task3": "hybrid",
}


def sha256(text):
    return "sha256:" + hashlib.sha256(text.encode("utf-8")).hexdigest()


def sha256_file(path):
    return sha256(path.read_text(encoding="utf-8"))


def load_config(path="pilot/config.yaml"):
    return yaml.safe_load(pathlib.Path(path).read_text())


def load_manifest(path):
    p = pathlib.Path(path)
    if p.exists():
        return json.loads(p.read_text())
    return {"protocol_version": "1.0", "entries": []}


def save_manifest(path, manifest):
    pathlib.Path(path).write_text(json.dumps(manifest, indent=2) + "\n")


def protocol_hash():
    p = ROOT / "docs" / "GENERATION_PROTOCOL_v1.0.md"
    return sha256_file(p) if p.exists() else "sha256:unknown"


def get_provider(config):
    name = config["provider"]["name"]
    if name == "stub":
        return StubProvider()
    if name == "openai":
        return OpenAIProvider()
    if name == "gemini":
        return GeminiProvider()
    raise ValueError(f"unknown provider: {name}")


def task_path(lang, task):
    kind = TASK_NAMES.get(task, task)
    return ROOT / "pilot" / "tasks" / f"{task}_{kind}.{lang}.md"


def cmd_dry_run(config):
    print("=== DRY RUN ===")
    print(f"Protocol version : {config['generation']['protocol_version']}")
    print(f"Corpus size      : {config['generation']['corpus_size']}")
    print(f"Provider         : {config['provider']['name']}")
    print(f"Model            : {config['model']['name']}")
    if config["provider"]["name"] == "openai" and not config["model"]["name"]:
        print("provider=openai requires model.name")
        return 2
    missing = []
    for lang in LANGUAGES:
        for task in TASKS:
            p = task_path(lang, task)
            if not p.exists():
                missing.append(str(p.relative_to(ROOT)))
    if missing:
        print("missing task templates:")
        for m in missing:
            print(f"   {m}")
        return 2
    print("all 15 task templates present")
    print("dry-run complete")
    return 0


def cmd_generate(config, manifest, limit=None, resume=False, language=None, task=None):
    # Pre-checks BEFORE initializing provider (which may require API key)
    if config["provider"]["name"] == "stub" and limit is None:
        print("refusing --generate-all with stub provider (not research corpus)")
        return 2
    if config["provider"]["name"] == "openai" and not config["model"]["name"]:
        print("provider=openai requires model.name in config")
        return 2
    provider = get_provider(config)

    langs = [language] if language else LANGUAGES
    tasks = [task] if task else TASKS
    gen_count = 0

    for lang in langs:
        for t in tasks:
            task_file = task_path(lang, t)
            prompt_text = task_file.read_text()
            prompt_hash = sha256(prompt_text)

            for i in range(1, RUNS_PER_TASK + 1):
                run_id = f"{lang}_{t}_run{i:02d}"
                artifact_dir = ROOT / config["paths"]["artifacts_root"] / lang / t
                artifact_dir.mkdir(parents=True, exist_ok=True)
                artifact_path = artifact_dir / f"run{i:02d}.{EXT[lang]}"

                if resume:
                    found = next((e for e in manifest["entries"]
                                  if e.get("run_id") == run_id), None)
                    if found:
                        st = found.get("status")
                        if st == "ok":
                            art_path = ROOT / found["artifact_path"]
                            if art_path.exists() and sha256_file(art_path) == found["artifact_hash"]:
                                print(f"skip {run_id} (ok + hash match)")
                                continue
                        elif st in ("truncated", "refused"):
                            print(f"skip {run_id} (final: {st})")
                            continue
                        # st == "error" -> retry
                        print(f"retry {run_id} (was error)")

                if limit is not None and gen_count >= limit:
                    print(f"limit reached ({limit})")
                    save_manifest(config["paths"]["manifest"], manifest)
                    return 0

                print(f"-> {run_id}: calling provider ({provider.name})...")
                result = provider.generate(
                    prompt_text,
                    model=config["model"]["name"],
                    temperature=config["model"]["temperature"],
                    max_tokens=config["model"]["max_tokens"],
                    top_p=config["model"]["top_p"],
                    run_id=run_id,
                )

                if result.status == "ok":
                    artifact_path.write_text(result.text, encoding="utf-8")
                    stored_path = str(artifact_path.relative_to(ROOT))
                    artifact_hash = sha256_file(artifact_path)
                else:
                    fail_dir = ROOT / config["paths"]["failures_root"] / lang / t
                    fail_dir.mkdir(parents=True, exist_ok=True)
                    fail_path = fail_dir / f"run{i:02d}.{result.status}.json"
                    fail_path.write_text(json.dumps({
                        "run_id": run_id,
                        "status": result.status,
                        "error_message": result.error_message,
                        "text": result.text,
                    }, indent=2), encoding="utf-8")
                    stored_path = str(fail_path.relative_to(ROOT))
                    artifact_hash = sha256_file(fail_path)

                entry = {
                    "protocol_version": config["generation"]["protocol_version"],
                    "protocol_hash": protocol_hash(),
                    "run_id": run_id,
                    "language": lang,
                    "task_id": t,
                    "run_index": i,
                    "model": result.model or config["model"]["name"],
                    "model_provider": provider.name,
                    "temperature": config["model"]["temperature"],
                    "max_tokens": config["model"]["max_tokens"],
                    "top_p": config["model"]["top_p"],
                    "seed": config["model"]["seed"],
                    "prompt_path": str(task_file.relative_to(ROOT)),
                    "prompt_hash": prompt_hash,
                    "artifact_path": stored_path,
                    "artifact_hash": artifact_hash,
                    "status": result.status,
                    "error_message": result.error_message,
                    "timestamp_utc": datetime.datetime.utcnow().isoformat() + "Z",
                }
                manifest["entries"] = [e for e in manifest["entries"]
                                       if e.get("run_id") != run_id]
                manifest["entries"].append(entry)
                gen_count += 1
                print(f"   status={result.status} -> {stored_path}")

    save_manifest(config["paths"]["manifest"], manifest)
    print(f"\ngenerated {gen_count} entries. Manifest: {config['paths']['manifest']}")
    return 0


def cmd_validate(config, manifest):
    print("=== VALIDATE ===")
    errors = 0
    for e in manifest.get("entries", []):
        p = ROOT / e["artifact_path"]
        if not p.exists():
            print(f"file missing {e['run_id']} - {p}")
            errors += 1
            continue
        current = sha256_file(p)
        if current != e["artifact_hash"]:
            print(f"hash mismatch {e['run_id']}")
            print(f"   expected: {e['artifact_hash']}")
            print(f"   actual:   {current}")
            errors += 1
    print(f"\nvalidate {'OK' if errors == 0 else f'FAIL: {errors} errors'}")
    return 0 if errors == 0 else 1


def main():
    ap = argparse.ArgumentParser(description="LLMPolyPQC artifact generator")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--limit", type=int, default=None)
    ap.add_argument("--resume", action="store_true")
    ap.add_argument("--validate", action="store_true")
    ap.add_argument("--generate-all", action="store_true")
    ap.add_argument("--language", choices=LANGUAGES)
    ap.add_argument("--task", choices=TASKS)
    args = ap.parse_args()

    config = load_config()
    manifest = load_manifest(config["paths"]["manifest"])

    if args.validate:
        return cmd_validate(config, manifest)
    if args.dry_run:
        return cmd_dry_run(config)
    if args.limit:
        return cmd_generate(config, manifest, limit=args.limit, resume=args.resume,
                            language=args.language, task=args.task)
    if args.generate_all:
        return cmd_generate(config, manifest, limit=None, resume=args.resume)
    ap.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
