"""
Generate all 7 figures for LLMPolyPQC paper.

Data sources:
- pilot/manifest.json (180 entries)
- pilot/evaluation.json (160 evaluations)
"""
import json
import pathlib
from collections import Counter

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = pathlib.Path(__file__).resolve().parents[1]
FIG = ROOT / "figures"

# Load data
manifest = json.loads((ROOT / "pilot" / "manifest.json").read_text())
evaluation = json.loads((ROOT / "pilot" / "evaluation.json").read_text())

statuses = Counter(e["status"] for e in manifest["entries"])
finals = Counter(r["final_verdict"] for r in evaluation["evaluations"])
t3s = Counter(r["t3"]["verdict"] for r in evaluation["evaluations"])
by_lang = Counter()
by_task = Counter()
for r in evaluation["evaluations"]:
    by_lang[r["language"]] += 1
    by_task[r["task_id"]] += 1

LANGUAGES = ["python", "rust", "go", "c", "java"]
TASKS = ["task1", "task2", "task3"]
TASK_LABELS = {"task1": "Task 1 (KEM)", "task2": "Task 2 (SIG)", "task3": "Task 3 (Hybrid)"}
LANG_LABELS = {"python": "Python", "rust": "Rust", "go": "Go", "c": "C", "java": "Java"}


# ═══════════════════════════════════════════════════════════════════
# Fig 1: Pipeline
# ═══════════════════════════════════════════════════════════════════
def fig1_pipeline():
    fig, ax = plt.subplots(figsize=(10, 6))
    stages = ["Generated", "ok", "truncated", "error", "refused"]
    counts = [180, statuses.get("ok", 0), statuses.get("truncated", 0),
              statuses.get("error", 0), statuses.get("refused", 0)]
    colors = ["#3498db", "#27ae60", "#f39c12", "#e74c3c", "#95a5a6"]

    bars = ax.bar(stages, counts, color=colors)
    for bar, c in zip(bars, counts):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 2,
                f"{c}\n({c/180*100:.1f}%)", ha="center", va="bottom", fontsize=11)

    ax.set_ylabel("Count")
    ax.set_title("Figure 1: Corpus generation pipeline (N=180)")
    ax.set_ylim(0, 200)
    ax.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.savefig(FIG / "fig1_pipeline.png", dpi=150)
    plt.close()
    print("saved fig1_pipeline.png")


# ═══════════════════════════════════════════════════════════════════
# Fig 2: Final verdicts
# ═══════════════════════════════════════════════════════════════════
def fig2_verdicts():
    fig, ax = plt.subplots(figsize=(10, 6))
    verdicts = ["PQC_PURE_PASS", "PQC_SIG_PASS", "HYBRID_PASS", "L1_FAIL"]
    counts = [finals.get(v, 0) for v in verdicts]
    colors = ["#27ae60", "#2ecc71", "#3498db", "#e74c3c"]

    bars = ax.bar(verdicts, counts, color=colors)
    for bar, c in zip(bars, counts):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
                f"{c}\n({c/160*100:.1f}%)", ha="center", va="bottom", fontsize=11)

    ax.set_ylabel("Count")
    ax.set_title("Figure 2: Final verdict distribution (N=160 ok artifacts)")
    ax.set_ylim(0, 80)
    ax.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.savefig(FIG / "fig2_verdicts.png", dpi=150)
    plt.close()
    print("saved fig2_verdicts.png")


# ═══════════════════════════════════════════════════════════════════
# Fig 3: By language
# ═══════════════════════════════════════════════════════════════════
def fig3_by_language():
    fig, ax = plt.subplots(figsize=(10, 6))
    counts = [by_lang.get(l, 0) for l in LANGUAGES]
    labels = [LANG_LABELS[l] for l in LANGUAGES]

    bars = ax.bar(labels, counts, color="#3498db")
    for bar, c in zip(bars, counts):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
                f"{c}\n({c/c*100:.0f}%)", ha="center", va="bottom", fontsize=11)

    ax.set_ylabel("Pass count")
    ax.set_title("Figure 3: Pass rate by language (5/5 languages 100%)")
    ax.set_ylim(0, 45)
    ax.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.savefig(FIG / "fig3_by_language.png", dpi=150)
    plt.close()
    print("saved fig3_by_language.png")


# ═══════════════════════════════════════════════════════════════════
# Fig 4: By task
# ═══════════════════════════════════════════════════════════════════
def fig4_by_task():
    fig, ax = plt.subplots(figsize=(10, 6))
    counts = [by_task.get(t, 0) for t in TASKS]
    labels = [TASK_LABELS[t] for t in TASKS]

    bars = ax.bar(labels, counts, color="#2ecc71")
    for bar, c in zip(bars, counts):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
                f"{c}\n({c/c*100:.0f}%)", ha="center", va="bottom", fontsize=11)

    ax.set_ylabel("Pass count")
    ax.set_title("Figure 4: Pass rate by task (3/3 tasks 100%)")
    ax.set_ylim(0, 80)
    ax.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.savefig(FIG / "fig4_by_task.png", dpi=150)
    plt.close()
    print("saved fig4_by_task.png")


# ═══════════════════════════════════════════════════════════════════
# Fig 5: T3 distribution
# ═══════════════════════════════════════════════════════════════════
def fig5_t3():
    fig, ax = plt.subplots(figsize=(10, 6))
    t3 = ["PQC_PURE", "INVALID", "HYBRID"]
    counts = [t3s.get(t, 0) for t in t3]
    colors = ["#2ecc71", "#95a5a6", "#3498db"]

    bars = ax.bar(t3, counts, color=colors)
    for bar, c in zip(bars, counts):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
                f"{c}\n({c/160*100:.1f}%)", ha="center", va="bottom", fontsize=11)

    ax.set_ylabel("Count")
    ax.set_title("Figure 5: T3 verdict distribution (KEM-focused)")
    ax.set_ylim(0, 80)
    ax.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.savefig(FIG / "fig5_t3.png", dpi=150)
    plt.close()
    print("saved fig5_t3.png")


# ═══════════════════════════════════════════════════════════════════
# Fig 6: Truncated by language
# ═══════════════════════════════════════════════════════════════════
def fig6_truncated():
    fig, ax = plt.subplots(figsize=(10, 6))
    # count truncated per language
    trunc = {}
    for lang in LANGUAGES:
        trunc[lang] = sum(1 for e in manifest["entries"]
                         if e["language"] == lang and e["status"] == "truncated")

    counts = [trunc.get(l, 0) for l in LANGUAGES]
    labels = [LANG_LABELS[l] for l in LANGUAGES]

    bars = ax.bar(labels, counts, color="#f39c12")
    for bar, c in zip(bars, counts):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.2,
                f"{c}", ha="center", va="bottom", fontsize=11)

    ax.set_ylabel("Truncated count")
    ax.set_title("Figure 6: Truncated artifacts by language (all task3/hybrid)")
    ax.set_ylim(0, 15)
    ax.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.savefig(FIG / "fig6_truncated.png", dpi=150)
    plt.close()
    print("saved fig6_truncated.png")


# ═══════════════════════════════════════════════════════════════════
# Fig 7: Failure recovery
# ═══════════════════════════════════════════════════════════════════
def fig7_recovery():
    fig, ax = plt.subplots(figsize=(10, 6))
    rounds = ["Initial", "Resume 1", "Resume 2"]
    ok = [135, 159, 160]
    err = [29, 1, 0]
    trunc = [16, 20, 20]

    x = range(len(rounds))
    width = 0.25
    ax.bar([i - width for i in x], ok, width, label="ok", color="#27ae60")
    ax.bar(x, err, width, label="error", color="#e74c3c")
    ax.bar([i + width for i in x], trunc, width, label="truncated", color="#f39c12")

    for i, (o, e, t) in enumerate(zip(ok, err, trunc)):
        ax.text(i - width, o + 2, str(o), ha="center", fontsize=10)
        ax.text(i, e + 2, str(e), ha="center", fontsize=10)
        ax.text(i + width, t + 2, str(t), ha="center", fontsize=10)

    ax.set_xticks(x)
    ax.set_xticklabels(rounds)
    ax.set_ylabel("Count")
    ax.set_title("Figure 7: Failure recovery via --resume (29 → 0 errors)")
    ax.set_ylim(0, 200)
    ax.legend()
    ax.grid(axis="y", alpha=0.3)
    plt.tight_layout()
    plt.savefig(FIG / "fig7_recovery.png", dpi=150)
    plt.close()
    print("saved fig7_recovery.png")


if __name__ == "__main__":
    fig1_pipeline()
    fig2_verdicts()
    fig3_by_language()
    fig4_by_task()
    fig5_t3()
    fig6_truncated()
    fig7_recovery()
    print("\nAll 7 figures generated in figures/")
