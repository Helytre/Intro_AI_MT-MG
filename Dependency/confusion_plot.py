import math
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

CLASS_LABELS = ["1 : severe", "2 : moderate", "3 : light"]


CMAP = LinearSegmentedColormap.from_list("cm_blues", ["#f4f8fc", "#9ecae1", "#3a7dbf", "#0b3a75"])


def flatten_results(result):
    return [val for res in result for val in res]


def plot_confusion_matrices(results, labels=CLASS_LABELS, title="Confusion matrices (test set)", ncols=4, save_path=None):
    n = len(results)
    ncols = min(ncols, n)
    nrows = math.ceil(n / ncols)

    fig, axs = plt.subplots(nrows, ncols, figsize=(4.2 * ncols, 4.2 * nrows + 0.8), squeeze=False)
    fig.patch.set_facecolor("white")

    for ax, (name, acc, f1, cm) in zip(axs.ravel(), results):
        cm = np.asarray(cm)
        pct = cm / cm.sum(axis=1, keepdims=True) * 100

        ax.imshow(pct, cmap=CMAP, vmin=0, vmax=100)

        # thin white gaps between cells
        k = len(labels)
        ax.set_xticks(np.arange(-0.5, k, 1), minor=True)
        ax.set_yticks(np.arange(-0.5, k, 1), minor=True)
        ax.grid(which="minor", color="white", linewidth=3)
        ax.tick_params(which="minor", length=0)

        for i in range(k):
            for j in range(k):
                color = "white" if pct[i, j] > 50 else "#1f2933"
                weight = "bold" if i == j else "normal"
                ax.text(j, i - 0.1, f"{pct[i, j]:.1f}%", ha="center", va="center", fontsize=13, color=color, fontweight=weight)
                ax.text(j, i + 0.22, f"n={cm[i, j]:,}", ha="center", va="center", fontsize=8.5, color=color, alpha=0.85)

        ax.set_xticks(range(k), labels)
        ax.set_yticks(range(k), labels)
        ax.set_xlabel("Predicted class", color="#52606d")
        ax.set_ylabel("True class", color="#52606d")
        ax.tick_params(which="major", length=0, labelsize=10, colors="#323f4b")
        for spine in ax.spines.values():
            spine.set_visible(False)

        ax.set_title(f"{name}\naccuracy {acc:.3f}  ·  F1 {f1:.3f}", fontsize=11, color="#1f2933", pad=10)

    # hide empty axes if the grid is not full
    for ax in axs.ravel()[n:]:
        ax.axis("off")

    fig.suptitle(title, fontsize=15, fontweight="bold", color="#1f2933")
    fig.tight_layout(rect=(0, 0, 0.93, 1))

    # one shared colorbar on the right
    cax = fig.add_axes([0.945, 0.15, 0.012, 0.65])
    sm = plt.cm.ScalarMappable(cmap=CMAP, norm=plt.Normalize(0, 100))
    cb = fig.colorbar(sm, cax=cax)
    cb.set_label("% of the true class", color="#52606d")
    cb.outline.set_visible(False)
    cb.ax.tick_params(length=0, colors="#52606d")

    if save_path:
        fig.savefig(save_path, dpi=150, bbox_inches="tight")
    plt.show()
    return fig
