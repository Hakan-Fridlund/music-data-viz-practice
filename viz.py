"""
Module for palette and visualization settings,
loading api and plotting functions.
"""

from cmath import log
import os
import time
import pandas as pd
import requests
import seaborn as sns
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

BASE_URL = "https://api.listenbrainz.org/1/stats/sitewide"



# custom okabe_ito optimized for tritanopi, best overall for color blindness, greyscale and white background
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



def plot_line(daily, n=10, palette=None, log=False):
    """Line chart: listens per day for the top n artists of the month."""
    month = pd.to_datetime(daily.attrs["from_ts"], unit="s").strftime("%B %Y")

    df = daily.copy()
    df["time_unit"] = df["time_unit"].astype(int)

    top = (df.groupby("artist_name")["listen_count"].sum().nlargest(n).index.tolist())
    df = df[df["artist_name"].isin(top)]

    if palette is None:
        palette = "okabe_ito" if n <= 6 else "glasbey_20"
    colors = PALETTES[palette]
    if n > len(colors):
        raise ValueError(f"Palette '{palette}' has {len(colors)} colors, but n={n}")

    # More than 8 series: color alone is not enough, add markers and line styles
    style_kwargs = {}
    if n > 8:
        style_kwargs = dict(
            style="artist_name",
            style_order=top,
            markers=[MARKERS[i % len(MARKERS)] for i in range(n)],
            dashes=[DASHES[i % len(DASHES)] for i in range(n)],
            markersize=6,
        )

    fig, ax = plt.subplots(figsize=(11, 9))
    sns.lineplot(data=df,
        x="time_unit",
        y="listen_count",
        hue="artist_name",
        hue_order=top,
        palette=colors[:n],
        errorbar=None,
        ax=ax,
        **style_kwargs,)
    
    ax.set_xlabel("Day of the month")
    ax.set_ylabel("Listens")
    ax.set_title(f"Top {n} artists, daily listens in {month}")
    sns.move_legend(ax, "upper left", bbox_to_anchor=(1.02, 1), title="Artist")
    fig.tight_layout()
    
    if log:
        ax.set_yscale("log")
        ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:,.0f}"))
        ax.set_ylabel("Listens (logarithmic scale)")

    plt.show()
