import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
from matplotlib.patches import FancyArrowPatch
import matplotlib.patheffects as pe
from sentence_transformers import SentenceTransformer
from sklearn.decomposition import PCA
from sklearn.metrics.pairwise import cosine_distances
from data.concepts import concepts, languages
import warnings
warnings.filterwarnings('ignore')

# ── Load model ───────────────────────────────────────────────────────
print("Loading multilingual sentence transformer...")
model = SentenceTransformer('paraphrase-multilingual-mpnet-base-v2')

concept_names = list(concepts.keys())
n_concepts    = len(concept_names)
n_languages   = len(languages)

# ── Encode all sentences ─────────────────────────────────────────────
print("Encoding sentences across all languages...")
all_vectors = {}  # concept → array of shape (n_languages, 768)

for concept, sentences in concepts.items():
    vecs = model.encode(list(sentences))
    all_vectors[concept] = vecs
    print(f"  ✓ {concept}")

# ── Compute centroids (universal representations) ────────────────────
print("\nComputing universal centroids...")
centroids = {}
for concept, vecs in all_vectors.items():
    centroids[concept] = vecs.mean(axis=0)

# ── Measure distance of each language from universal center ──────────
print("Measuring language distances from universal center...")
distance_matrix = np.zeros((n_concepts, n_languages))

for i, concept in enumerate(concept_names):
    centroid = centroids[concept].reshape(1, -1)
    for j in range(n_languages):
        vec = all_vectors[concept][j].reshape(1, -1)
        distance_matrix[i, j] = cosine_distances(vec, centroid)[0][0]

df_dist = pd.DataFrame(distance_matrix,
                        index=concept_names,
                        columns=languages)
df_dist.to_csv('results/distance_matrix.csv')

avg_distance = df_dist.mean()
print("\n── Average distance from Universal Center ──────────────────")
for lang, dist in avg_distance.sort_values().items():
    bar = "█" * int((1 - dist) * 40)
    print(f"  {lang:10s} {dist:.4f}  {bar}")

# ── PCA to visualize in 2D ───────────────────────────────────────────
print("\nReducing to 2D with PCA...")
all_vecs_flat  = []
all_labels     = []
all_concepts   = []
centroid_vecs  = []
centroid_names = []

for concept in concept_names:
    for j, lang in enumerate(languages):
        all_vecs_flat.append(all_vectors[concept][j])
        all_labels.append(lang)
        all_concepts.append(concept)
    centroid_vecs.append(centroids[concept])
    centroid_names.append(concept)

all_vecs_flat = np.array(all_vecs_flat)
centroid_vecs = np.array(centroid_vecs)

pca       = PCA(n_components=2)
all_2d    = pca.fit_transform(
    np.vstack([all_vecs_flat, centroid_vecs])
)
points_2d   = all_2d[:len(all_vecs_flat)]
centroid_2d = all_2d[len(all_vecs_flat):]

# ── Build figure ─────────────────────────────────────────────────────
print("Building dashboard...")
fig = plt.figure(figsize=(20, 16))
fig.patch.set_facecolor('#0f0f1a')
gs  = gridspec.GridSpec(2, 3, figure=fig, hspace=0.45, wspace=0.38)

fig.text(0.5, 0.97,
         'The Universal Language Space',
         ha='center', fontsize=20, fontweight='bold', color='white')
fig.text(0.5, 0.945,
         'If you average how all languages express the same concept — '
         'what remains is the purest mathematical representation of meaning',
         ha='center', fontsize=10, color='#aaaacc', style='italic')

lang_colors = {
    'English':  '#4fc3f7',
    'French':   '#ff8a65',
    'Arabic':   '#81c784',
    'Japanese': '#ce93d8',
    'Chinese':  '#fff176',
    'Swahili':  '#f48fb1',
}

# ── Plot 1: Universal space — all concepts + centroids ───────────────
ax1 = fig.add_subplot(gs[0, 0:2])
ax1.set_facecolor('#1a1a2e')

for j, lang in enumerate(languages):
    mask = [i for i, l in enumerate(all_labels) if l == lang]
    ax1.scatter(points_2d[mask, 0], points_2d[mask, 1],
                c=lang_colors[lang], label=lang, s=60, alpha=0.6, zorder=3)

# Draw centroids as stars
ax1.scatter(centroid_2d[:, 0], centroid_2d[:, 1],
            c='white', marker='*', s=300, zorder=5,
            label='Universal center', edgecolors='gold', linewidths=0.5)

# Label concepts
for i, name in enumerate(centroid_names):
    ax1.annotate(name, (centroid_2d[i, 0], centroid_2d[i, 1]),
                 textcoords='offset points', xytext=(6, 4),
                 fontsize=7, color='#dddddd',
                 path_effects=[pe.withStroke(linewidth=2,
                                             foreground='#0f0f1a')])

ax1.set_title('Universal Concept Space (PCA 2D)\n'
              '★ = universal centroid  ·  dots = each language\'s position',
              color='white', fontsize=10, pad=10)
ax1.tick_params(colors='#aaaacc')
ax1.legend(fontsize=8, facecolor='#1a1a2e', labelcolor='white',
           loc='upper right', framealpha=0.8)
for spine in ax1.spines.values():
    spine.set_edgecolor('#333355')

# ── Plot 2: Distance from universal center per language ──────────────
ax2 = fig.add_subplot(gs[0, 2])
ax2.set_facecolor('#1a1a2e')

sorted_langs = avg_distance.sort_values()
bars = ax2.barh(sorted_langs.index, sorted_langs.values,
                color=[lang_colors[l] for l in sorted_langs.index],
                alpha=0.85)
ax2.set_title('Avg Distance from\nUniversal Center\n(lower = closer to universal)',
              color='white', fontsize=9, pad=10)
ax2.set_xlabel('Cosine distance', color='#aaaacc', fontsize=8)
ax2.tick_params(colors='#aaaacc')
for spine in ax2.spines.values():
    spine.set_edgecolor('#333355')
for bar, val in zip(bars, sorted_langs.values):
    ax2.text(val + 0.001, bar.get_y() + bar.get_height()/2,
             f'{val:.4f}', va='center', color='white', fontsize=8)

winner = sorted_langs.index[0]
ax2.text(0.5, -0.18,
         f'→ {winner} is closest to the universal language center',
         transform=ax2.transAxes, ha='center', fontsize=8,
         color=lang_colors[winner], style='italic')

# ── Plot 3: Heatmap — distance per concept per language ──────────────
ax3 = fig.add_subplot(gs[1, 0:2])
ax3.set_facecolor('#1a1a2e')

import matplotlib.colors as mcolors
cmap = plt.cm.RdYlGn_r
im   = ax3.imshow(df_dist.values, cmap=cmap, aspect='auto', vmin=0, vmax=0.3)

ax3.set_xticks(range(n_languages))
ax3.set_xticklabels(languages, color='white', fontsize=9)
ax3.set_yticks(range(n_concepts))
ax3.set_yticklabels(concept_names, color='white', fontsize=8)
ax3.set_title('Distance from Universal Center — per Concept per Language\n'
              '(green = close to universal  ·  red = far from universal)',
              color='white', fontsize=10, pad=10)

for i in range(n_concepts):
    for j in range(n_languages):
        val = df_dist.values[i, j]
        ax3.text(j, i, f'{val:.3f}', ha='center', va='center',
                 fontsize=6.5, color='white' if val > 0.1 else '#333355')

plt.colorbar(im, ax=ax3, fraction=0.02, pad=0.02).ax.tick_params(colors='white')

# ── Plot 4: Which concept is most universal? ─────────────────────────
ax4 = fig.add_subplot(gs[1, 2])
ax4.set_facecolor('#1a1a2e')

concept_universality = df_dist.mean(axis=1).sort_values()
colors_bar = plt.cm.RdYlGn_r(
    np.linspace(0, 0.8, len(concept_universality))
)
ax4.barh(concept_universality.index, concept_universality.values,
         color=colors_bar, alpha=0.9)
ax4.set_title('Most Universal Concepts\n(lower = more universal across languages)',
              color='white', fontsize=9, pad=10)
ax4.set_xlabel('Avg distance across languages', color='#aaaacc', fontsize=8)
ax4.tick_params(colors='#aaaacc')
for spine in ax4.spines.values():
    spine.set_edgecolor('#333355')

out = 'results/universal_language_space.png'
plt.savefig(out, dpi=150, bbox_inches='tight',
            facecolor=fig.get_facecolor())
print(f"\n✅ Dashboard saved → {out}")

print("\n── Key Findings ────────────────────────────────────────────")
print(f"  Most universal language: {sorted_langs.index[0]}")
print(f"  Least universal language: {sorted_langs.index[-1]}")
print(f"  Most universal concept:  {concept_universality.index[0]}")
print(f"  Least universal concept: {concept_universality.index[-1]}")
plt.show()

# ── Special case: Saad semantic drift note ───────────────────────────
print("\n── Saad — The Word That Drifts Within Arabic Itself ────────")
print("  Classical Arabic: سعد = deep happiness, felicity")
print("  Moroccan Darija:  سعد = fortune, luck, chance (like Fortuna)")
print("  Modern usage:     سعد = a male first name")
print("  Ancient Arabic:   سعد = Saturn (the planet, bringer of fate)")
print()
print("  This single word shows how meaning drifts not just across")
print("  languages — but across time and geography within ONE language.")
print()

if 'saad' in df_dist.index:
    saad_row = df_dist.loc['saad']
    closest  = saad_row.idxmin()
    farthest = saad_row.idxmax()
    print(f"  Language closest to universal Saad:  {closest} ({saad_row[closest]:.4f})")
    print(f"  Language farthest from universal Saad: {farthest} ({saad_row[farthest]:.4f})")
    print()
    print("  → The gap between Arabic and French on 'saad' measures")
    print("    exactly how much meaning is lost between cultures.")
