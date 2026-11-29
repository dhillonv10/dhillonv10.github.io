"""Shared style for the benchmark figures: matches the existing opsbug.com figures (warm off-white, Inter)."""
import io, glob
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
from PIL import Image

for f in glob.glob('/tmp/claude-0/-home-user/b769003e-36fc-5c32-9383-180f7f3c3baf/scratchpad/fonts/inter/extras/ttf/Inter-*.ttf'):
    font_manager.fontManager.addfont(f)
BG, INK, INK2, INK3, GRID, AXIS = '#fcfbf8', '#1d1d1b', '#55534e', '#8c8981', '#e7e4dd', '#bdb9b0'
BLUE, LBLUE, GREEN, ORANGE, PURPLE, GOLD, GREY, RED = '#2b7bd6', '#93bdee', '#1baf7a', '#e8622c', '#7b5ad6', '#d99a06', '#c9c6bf', '#d1453b'
TOOL = {'AG2': BLUE, 'AG1': LBLUE, 'CADD': GREEN, 'SpliceAI': ORANGE, 'Pangolin': PURPLE, 'phyloP': GOLD, 'Distance': GREY}
plt.rcParams.update({
    'font.family': 'Inter', 'font.size': 8, 'axes.titlesize': 8.5, 'axes.titleweight': 'semibold', 'axes.titlelocation': 'left',
    'axes.titlepad': 8, 'axes.labelsize': 8, 'axes.labelcolor': INK2, 'axes.edgecolor': AXIS, 'axes.linewidth': 0.7,
    'xtick.color': INK2, 'ytick.color': INK2, 'xtick.labelsize': 7.2, 'ytick.labelsize': 7.2, 'xtick.major.width': 0.6,
    'ytick.major.width': 0.6, 'xtick.major.size': 3, 'ytick.major.size': 3, 'axes.spines.top': False, 'axes.spines.right': False,
    'figure.facecolor': BG, 'axes.facecolor': BG, 'savefig.facecolor': BG, 'text.color': INK, 'legend.frameon': False,
    'legend.fontsize': 7.2, 'axes.grid': False, 'grid.color': GRID, 'grid.linewidth': 0.6, 'lines.linewidth': 1.4,
    'axes.titlecolor': INK, 'hatch.linewidth': 0.6})

def grid(ax, axis='y'):
    ax.grid(True, axis=axis, color=GRID, lw=0.6); ax.set_axisbelow(True)

def letter(ax, s, x=-0.16, y=1.06):
    ax.text(x, y, s, transform=ax.transAxes, fontsize=10, fontweight='bold', color=INK, va='bottom', ha='left')

def save(fig, path, dpi=600, quality=90):
    buf = io.BytesIO(); fig.savefig(buf, format='png', dpi=dpi, bbox_inches='tight', pad_inches=0.08); plt.close(fig)
    im = Image.open(buf).convert('RGB'); im.save(path, 'WEBP', quality=quality, method=6)
    return im.size
