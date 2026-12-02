"""
Module for palette and visualization settings,
loading api and plotting functions.
"""

import os
import pandas as pd
import requests
import seaborn as sns
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, LogLocator, NullLocator

BASE_URL = "https://api.listenbrainz.org/1/stats/sitewide"



# custom okabe_ito optimized for tritanopi, best overall
okabe_ito = ['#009E73','#E69F00','#0072B2','#CC79A7'
                       ,'#56B4E9','#D55E00','#F0E442','#000000']

# old custom order for my okabe_ito palette (for white background) optimized order for greyscale
okabe_ito_old = ['#0072B2','#E69F00','#009E73','#56B4E9','#D55E00','#CC79A7','#F0E442','#000000']

#custom ordered glasbey for 20 colors. optimized for white background, greyscale and color blindness
glasbey_20 = ["#CC0036","#0994D4","#28540C","#600C84","#A20C60","#6660FC","#905038","#049084",
              "#D86C3C", "#0000EA","#9678C0","#593500","#F6548A","#08008A","#978700","#006A9C",
              "#843C84","#D08404","#781E36","#0A8640",]

MARKERS = ["o", "s", "^", "D", "v", "P", "X", "*"]
DASHES = ["", (4, 1.5), (3, 1.25, 1.5, 1.25)]  # "" = solid line

PALETTES: dict[str, list[str]] = {'okabe_ito': okabe_ito,
    'okabe_ito_old': okabe_ito_old, 
    'glasbey_20': glasbey_20,}

# To set histogram figsizes, recommended on histplots for better bellshapes
HIST_FIGSIZE = (6.5, 5.5)

sns.set_theme(
    style='whitegrid',
    font='DejaVu Sans'
)
#====IMPORTANT================================================================================================
# SEABORN - For these diagram types (see below) saturation needs to be manually set to 1 (since standard=0.75)
# sns.barplot() /sns.countplot() / sns.boxplot() / sns.violinplot()	/ sns.boxenplot()
#=============================================================================================================

plt.rcParams['figure.facecolor'] = 'white'
plt.rcParams['axes.facecolor'] = 'white'

plt.rcParams['font.family'] = 'DejaVu Sans'
plt.rcParams['font.size'] = 11

plt.rcParams['axes.titlesize'] = 14
plt.rcParams['axes.titleweight'] = 'bold'
plt.rcParams['axes.labelsize'] = 11

plt.rcParams['xtick.labelsize'] = 10
plt.rcParams['ytick.labelsize'] = 10

plt.rcParams['legend.fontsize'] = 10
plt.rcParams['legend.title_fontsize'] = 11
plt.rcParams['legend.frameon'] = False
plt.rcParams['legend.loc'] = 'best'
plt.rcParams['legend.borderaxespad'] = 0.8

plt.rcParams['axes.linewidth'] = 0.8
plt.rcParams['axes.spines.top'] = False
plt.rcParams['axes.spines.right'] = False

plt.rcParams['lines.linewidth'] = 1.8
plt.rcParams['lines.markersize'] = 6

plt.rcParams['xtick.major.width'] = 0.8
plt.rcParams['ytick.major.width'] = 0.8
plt.rcParams['xtick.major.size'] = 4
plt.rcParams['ytick.major.size'] = 4

plt.rcParams['axes.grid'] = True
plt.rcParams['axes.grid.axis'] = 'y'
plt.rcParams['axes.axisbelow'] = True

plt.rcParams['grid.color'] = '#D9D9D9'
plt.rcParams['grid.alpha'] = 0.6
plt.rcParams['grid.linewidth'] = 0.7
plt.rcParams['grid.linestyle'] = '-'

plt.rcParams['figure.figsize'] = (9, 5.5)
plt.rcParams['figure.dpi'] = 120

plt.rcParams['savefig.dpi'] = 300
plt.rcParams['savefig.bbox'] = 'tight'
plt.rcParams['savefig.facecolor'] = 'white'




def _get(endpoint, params=None):
    """Request one sitewide stats endpoint and return its payload."""
    headers = {}
    token = os.environ.get("LISTENBRAINZ_TOKEN")
    if token:
        headers["Authorization"] = f"Token {token}"
    response = requests.get(
        f"{BASE_URL}/{endpoint}", params=params, headers=headers, timeout=30
    )
    response.raise_for_status()
    if response.status_code == 204:
        raise RuntimeError(f"No data for {endpoint} (204): stats not calculated")
    return response.json()["payload"]


def fetch_data(stat_range="month"):
    """Fetch sitewide ListenBrainz stats.

    Returns three DataFrames: listens per artist per day, top artists, artist map.
    """
    evolution = _get("artist-evolution-activity", {"range": stat_range})
    artists = _get("artists", {"range": stat_range, "count": 20})
    artist_map = _get("artist-map", {"range": stat_range})

    daily = pd.DataFrame(evolution["artist_evolution_activity"])
    daily.attrs["from_ts"] = evolution["from_ts"]
    top_artists = pd.DataFrame(artists["artists"])
    artist_map = pd.DataFrame(artist_map["artist_map"])
    recordings = _get("recordings", {"range": stat_range, "count": 20})
    top_tracks = pd.DataFrame(recordings["recordings"])

    return daily, top_artists, artist_map, top_tracks



def _spread(y, gap, lo, hi):
    """ helper function to move label positions (pixels) as little as possible so that neighbours
    are at least `gap` apart, and keep them between lo and hi."""
    y = np.asarray(y, dtype=float)
    order = np.argsort(y)
    steps = np.arange(len(y)) * gap
    z = y[order] - steps
    vals, wts = [], []
    for v in z:
        vals.append(v)
        wts.append(1)
        while len(vals) > 1 and vals[-2] > vals[-1]:
            v2, w2 = vals.pop(), wts.pop()
            v1, w1 = vals.pop(), wts.pop()
            vals.append((v1 * w1 + v2 * w2) / (w1 + w2))
            wts.append(w1 + w2)
    z_iso = np.repeat(vals, wts)
    upper = hi - steps[-1]
    if upper >= lo:  # labels fit between lo and hi: clipping keeps the optimum
        z_iso = np.clip(z_iso, lo, upper)
    pos = z_iso + steps
    out = np.empty_like(pos)
    out[order] = pos
    return out


def plot_line(daily, n=10, palette=None, log=False, cumulative=False, height=9):
    """Line chart of the top n artists, with direct labels at the line ends.

    log:        logarithmic y-axis
    cumulative: running total over the month instead of daily listens
    """
    month = pd.to_datetime(daily.attrs["from_ts"], unit="s").strftime("%B %Y")

    df = daily.copy()
    df["time_unit"] = df["time_unit"].astype(int)
    df = df.sort_values(["artist_name", "time_unit"])

    totals = df.groupby("artist_name")["listen_count"].sum()
    top = totals.nlargest(n).index.tolist()
    df = df[df["artist_name"].isin(top)].copy()

    if cumulative:
        df["listen_count"] = df.groupby("artist_name")["listen_count"].cumsum()

    if palette is None:
        palette = "okabe_ito" if n <= 6 else "glasbey_20"
    colors = PALETTES[palette] if isinstance(palette, str) else palette
    if n > len(colors):
        raise ValueError(f"Palette has {len(colors)} colors, but n={n}")
    colors = colors[:n]

    fig, ax = plt.subplots(figsize=(11, height))
    sns.lineplot(data=df, x="time_unit", y="listen_count",
         hue="artist_name", hue_order=top, palette=colors,
            style="artist_name", style_order=top,
            markers=[MARKERS[i % len(MARKERS)] for i in range(n)], dashes=False,
            markersize=4, errorbar=None, legend=False, ax=ax,)

    x_last = df["time_unit"].max()
    ax.set_xlim(df["time_unit"].min(), x_last)
    ax.set_xlabel("Day of month")
    kind = "cumulative" if cumulative else "daily"
    ax.set_title(f"Top {n} artists, {kind} listens in {month}")
    ylabel = "Cumulative listens" if cumulative else "Listens"

    if log:
        ax.set_yscale("log")
        ax.yaxis.set_major_locator(LogLocator(base=10, subs=(1, 2, 5), numticks=30))
        ax.yaxis.set_minor_locator(NullLocator())
        ylabel += " (logarithmic scale)"
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:,.0f}"))
    ax.set_ylabel(ylabel)


    # Direct labels: artist name and total listens for the month, at the line ends
    fig.subplots_adjust(right=0.74)
    fig.canvas.draw()
    last = df[df["time_unit"] == x_last].set_index("artist_name")["listen_count"]
    y_pix = ax.transData.transform([(x_last, last[a]) for a in top])[:, 1]
    box = ax.get_window_extent()
    fs = plt.rcParams["legend.fontsize"]
    gap = fs * 1.5 * fig.dpi / 72
    new_pix = _spread(y_pix, gap, box.y0 + gap / 2, box.y1 - gap / 2)

    for artist, color, old, new in zip(top, colors, y_pix, new_pix):
        dy = (new - old) * 72 / fig.dpi
        # colored square with a thin gray leader line to the line end
        ax.annotate("\u25a0", xy=(x_last, last[artist]),
            xytext=(12, dy), textcoords="offset points",
            va="center", ha="center", fontsize=fs, color=color,
            annotation_clip=False,
            arrowprops=dict(arrowstyle="-", color="#999999", lw=0.6,
                            shrinkA=4, shrinkB=0),)
        
        ax.annotate(f"{artist}  {totals[artist]:,.0f}", xy=(x_last, last[artist]),
            xytext=(20, dy), textcoords="offset points",
            va="center", ha="left", fontsize=fs, color="#222222",
            annotation_clip=False,)
        
    ax.annotate("Total for month", xy=(x_last, 1.0), xycoords=("data", "axes fraction"),
        xytext=(20, 8), textcoords="offset points",
        ha="left", va="bottom", fontsize=fs, fontweight="bold", color="#222222",
        annotation_clip=False,)
    plt.show()