"""Shared visual emphasis for metric comparisons."""


def ring(ax, x, y, color, size=17):
    ax.plot(x, y, 'o', ms=size, mfc='none', mec=color, mew=1.8, zorder=5)


def row(ax, x, y, color):
    ax.axhspan(y-.34, y+.34, color=color, alpha=.09, zorder=0)
    ring(ax, x, y, color)


def tick(ax, index, color):
    labels = ax.get_yticklabels()
    labels[index].set_color(color)
    labels[index].set_fontweight('bold')
