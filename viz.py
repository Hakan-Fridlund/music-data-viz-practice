"""
Module for palette and visualization settings,
loading api and plotting functions.
"""

import pandas as pd
import requests
import seaborn as sns
import plotly.express as px
import plotly.io as pio
import plotly.graph_objects as go
import numpy as np
import geopandas as gpd
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, LogLocator, NullLocator
from matplotlib.transforms import offset_copy
from matplotlib.colors import LogNorm, Normalize
from plotly.subplots import make_subplots
from cmcrameri import cm
from matplotlib.colors import to_hex
from matplotlib.colors import ListedColormap
from cmap import Colormap

import country_converter as coco
import country_converter.country_converter as coco_module
import time
from pathlib import Path
import requests



BASE_URL = "https://api.listenbrainz.org/1/stats/sitewide"



# custom okabe_ito optimized for tritanopi, best overall for white background
okabe_ito = ['#009E73','#E69F00','#0072B2','#CC79A7',
                       '#56B4E9','#D55E00','#F0E442','#000000']

# custom order for okabe_ito palette for dark background
okabe_ito_dark = ['#56B4E9','#F0E442','#CC79A7','#D55E00',
                    '#0072B2', '#E69F00', '#009E73','#FFFFFF']

# custom ordered glasbey for 20 colors. optimized for white background, greyscale and color blindness
glasbey_20 = ["#CC0036","#0994D4","#28540C","#600C84","#A20C60","#6660FC","#905038","#049084",
              "#D86C3C", "#0000EA","#9678C0","#593500","#F6548A","#08008A","#978700","#006A9C",
              "#843C84","#D08404","#781E36","#0A8640",]

# custom ordered glasbey for 20 colors. optimized for dark background, greyscale and color blindness
glasbey_dark = ['#0076FF', '#C4F5C7', '#D8764E', '#9DB1EB', '#E8027B','#D8D8D8', '#76624E', '#FD87AE',
                '#EAFD0B', '#768989','#6C05FB', '#4AB5A6', '#9D7600', '#F9D3FF', '#19746D','#76C400',
                '#9377A5', '#99AC7F', '#A1199A', '#ECC270',']

# makes the palette cyclic for more than 20 colors, max is now 60
glasbey_20 = glasbey_20 * 3

# Scientific Colour Maps - Batlow. and the same for plotly.
batlow = [to_hex(cm.batlow(i / 255)) for i in range(256)]
batlow_r = [to_hex(cm.batlow_r(i / 255)) for i in range(256)]
batlow_plotly = Colormap("crameri:batlow").to_plotly()
batlow_r_plotly = Colormap("crameri:batlow_r").to_plotly()


MARKERS = ["o", "s", "^", "D", "v", "P", "X", "*"]
DASHES = ["", (4, 1.5), (3, 1.25, 1.5, 1.25)]  # "" = solid line


PALETTES: dict[str, list[str]] = {'okabe_ito': okabe_ito,
    'okabe_ito_old': okabe_ito_old,
    'glasbey_20': glasbey_20,
    'batlow': batlow,
    'batlow_r': batlow_r,}

PLOTLY_COLOR_SCALES = {'batlow': batlow_plotly, 'batlow_r': batlow_r_plotly,}

# To set histogram figsizes, recommended on histplots for better bellshapes
HIST_FIGSIZE = (6.5, 5.5)

#====Global settings ========IMPORTANT========================================================================
# SEABORN - For these diagram types (see below) saturation needs to be manually set to 1 (since standard=0.75)
# sns.barplot() /sns.countplot() / sns.boxplot() / sns.violinplot()	/ sns.boxenplot()
#=============================================================================================================
sns.set_theme(style='whitegrid', font='DejaVu Sans')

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


# ===== Plotly: global settings ==================
PLOTLY_WIDTH = 1200
PLOTLY_HEIGHT = 750
PLOTLY_FONT = "DejaVu Sans, Verdana, Arial, sans-serif"

px.defaults.width = PLOTLY_WIDTH
px.defaults.height = PLOTLY_HEIGHT

pio.templates["project"] = go.layout.Template(layout=dict(
    font=dict(family=PLOTLY_FONT, size=11, color="#222222"),
    title=dict(font=dict(size=16, weight="bold"), x=0.5),
    paper_bgcolor="white", plot_bgcolor="white",
    margin=dict(t=70, l=60, r=60, b=55),
    xaxis=dict(title=dict(font=dict(size=11)), tickfont=dict(size=10)),
    yaxis=dict(title=dict(font=dict(size=11)), tickfont=dict(size=10)),
    legend=dict(font=dict(size=10), title=dict(font=dict(size=11)))))

pio.templates.default = "simple_white+project"



#===========data fetching functions====================================================================================

def _get(endpoint, params=None):
    """Request one sitewide stats endpoint and return its payload."""

    for attempt in range(3):
        try:
            response = requests.get(f"{BASE_URL}/{endpoint}", params=params, timeout=60)
            response.raise_for_status()

            if response.status_code == 204:
                raise RuntimeError(f"No data for {endpoint} (204): stats not calculated")

            return response.json()["payload"]

        except (requests.ConnectionError, requests.Timeout):
            if attempt == 2:
                raise
            time.sleep(5)

        except requests.HTTPError as error:
            if error.response.status_code not in (429, 500, 502, 503, 504):
                raise
            if attempt == 2:
                raise
            time.sleep(5)

        except requests.exceptions.JSONDecodeError:
            if attempt == 2:
                raise
            time.sleep(5)




def fetch_data(stat_range="month"):
    """Fetch sitewide ListenBrainz stats.

    Returns five DataFrames: listens per artist per day, top artists,
    artist map, top tracks, and artist activity.
    """
    evolution = _get("artist-evolution-activity", {"range": stat_range})
    artists = _get("artists", {"range": stat_range, "count": 1000})
    artist_map = _get("artist-map", {"range": stat_range})

    daily = pd.DataFrame(evolution["artist_evolution_activity"])
    daily.attrs["from_ts"] = evolution["from_ts"]

    name_counts = (daily.groupby(["artist_mbid", "artist_name"])
        .size()
        .reset_index(name="count"))

    names = (name_counts.sort_values("count", ascending=False)
        .drop_duplicates("artist_mbid")
        .set_index("artist_mbid")["artist_name"])

    daily = daily.groupby(["artist_mbid", "time_unit"], as_index=False).agg(listen_count=("listen_count", "sum"))

    daily["time_unit"] = daily["time_unit"].astype(int)
    daily["artist_name"] = daily["artist_mbid"].map(names)

    top_artists = pd.DataFrame(artists["artists"])
    top_artists = (top_artists.groupby("artist_mbid", as_index=False)
        .agg(artist_name=("artist_name", "first"),listen_count=("listen_count", "sum")))

    top_artists.attrs["from_ts"] = evolution["from_ts"]
    artist_map = pd.DataFrame(artist_map["artist_map"])

    recordings = _get("recordings", {"range": stat_range, "count": 20})
    top_tracks = pd.DataFrame(recordings["recordings"])

    activity = _get("artist-activity", {"range": "all_time"})

    albums = []

    for artist in activity["artist_activity"]:
        for album in artist["albums"]:
            albums.append({"artist": artist["name"],
                "album": album["name"],"listen_count": album["listen_count"]})

    artist_activity = pd.DataFrame(albums)
    artist_activity = (artist_activity.groupby(["artist", "album"], as_index=False)["listen_count"].sum())

    releases = _get("releases", {"range": stat_range, "count": 1000})
    release_stats = pd.DataFrame(releases["releases"])

    release_stats = release_stats.explode("artist_mbids")

    release_stats = (
        release_stats.groupby(["artist_mbids", "artist_name", "release_mbid", "release_name"],
            as_index=False, dropna=False).agg(listen_count=("listen_count", "sum")))

    return daily, top_artists, artist_map, top_tracks, artist_activity, release_stats



def prepare_artist_3d():
    """Fetch and aggregate weekly artist listening activity."""

    evolution_week = _get("artist-evolution-activity", {"range": "week"})
    weekly_activity = pd.DataFrame(evolution_week["artist_evolution_activity"])

    weekday_pivot = weekly_activity.pivot_table(index="artist_name", columns="time_unit", values="listen_count", aggfunc="sum", fill_value=0)

    artist_3d = pd.DataFrame({
        "total_listens": weekday_pivot.sum(axis=1),
        "weekday_std": weekday_pivot.std(axis=1),
        "peak_weekday_listens": weekday_pivot.max(axis=1)
    }).reset_index()

    return artist_3d.sort_values("total_listens", ascending=False)

def fetch_artist_evolution(range="all_time"):
    """Fetch artist listening activity over time."""
    data = _get("artist-evolution-activity", {"range": range})
    return pd.DataFrame(data["artist_evolution_activity"])


def fetch_artist_metadata(artist_mbids):
    """Fetch MusicBrainz metadata for a list of artists."""

    artist_mbids = pd.Series(artist_mbids).dropna().unique()

    response = requests.get(
        "https://api.listenbrainz.org/1/metadata/artist/",
        params={"artist_mbids": ",".join(artist_mbids)},
        timeout=30)
    response.raise_for_status()

    return pd.DataFrame(response.json())



def _country_to_continent(countries):
    """Convert country names to continents."""

    country_data = pd.read_csv(coco_module.COUNTRY_DATA_FILE, sep="\t", keep_default_na=False)

    country_continents = country_data.set_index("name_short")["continent"]

    countries = countries.replace({"England": "United Kingdom"})

    return countries.map(country_continents)




def fetch_artist_countries(artists):
    """Fetch and cache artist country metadata from MusicBrainz."""

    cache_path = Path(__file__).resolve().parent / "artist_metadata.csv"

    if cache_path.exists():
        cache = pd.read_csv(cache_path, keep_default_na=False)
    else:
        cache = pd.DataFrame(columns=["artist", "country"])

    cache = cache.drop_duplicates("artist", keep="last")

    artists = pd.Series(artists).dropna().astype(str).unique()

    missing_artists = [artist for artist in artists
        if not ((cache["artist"] == artist) & (cache["country"] != "")).any()]

    artist_aliases = {"Kanye West": "Ye"}

    url = "https://musicbrainz.org/ws/2/artist/"

    headers = {"User-Agent": ("music-data-viz-practice/1.0 "
            "(https://github.com/Hakan-Fridlund/music-data-viz-practice)")}

    for artist in missing_artists:
        search_artist = artist_aliases.get(artist, artist)

        for attempt in range(4):
            response = requests.get(url,
                params={"query": f'artist:"{search_artist}"',
                    "fmt": "json",
                    "limit": 10},
                headers=headers,timeout=30)

            if response.status_code in (429, 500, 502, 503, 504):
                if attempt == 3:
                    response.raise_for_status()

                retry_after = response.headers.get("Retry-After")

                if retry_after and retry_after.isdigit():
                    delay = int(retry_after)
                else:
                    delay = 2 ** (attempt + 1)

                time.sleep(max(delay, 1.1))
                continue

            response.raise_for_status()
            break

        results = response.json()["artists"]

        matches = [result for result in results if result["name"].casefold() == search_artist.casefold()]

        country = ""

        if matches:
            matches.sort(key=lambda result: result.get("score", 0), reverse=True)

            area = matches[0].get("area") or {}
            country = area.get("name", "")

        new_row = pd.DataFrame([{
            "artist": artist,
            "country": country
        }])

        cache = cache[cache["artist"] != artist]
        cache = pd.concat([cache, new_row], ignore_index=True)
        cache.to_csv(cache_path, index=False)

        time.sleep(1.1)

    result = cache[cache["artist"].isin(artists)].copy()
    result["country"] = result["country"].replace("", pd.NA)

    return result




#================== plotting helper functions ====================================================================================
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
    if upper >= lo:
        z_iso = np.clip(z_iso, lo, upper)
    pos = z_iso + steps
    out = np.empty_like(pos)
    out[order] = pos
    return out

def _get_colors(n, colormap=None):
    """Select and return n colors from a suitable palette."""

    if colormap is None:
        colormap = "okabe_ito" if n <= 6 else "glasbey_20"

    colors = PALETTES[colormap] if isinstance(colormap, str) else colormap

    if n > len(colors):
        raise ValueError(f"Palette has {len(colors)} colors, but n={n}")

    return colors[:n]


#===============static plotting functions / Seaborn / matplotlib================================

def plot_line(daily, n=10, palette=None, log=False, cumulative=False, height=9, save_path=None):
    """Line chart of the top n artists, with direct labels at the line ends.

    log:        logarithmic y-axis
    cumulative: running total over the month instead of daily listens
    """
    month = pd.to_datetime(daily.attrs["from_ts"], unit="s").strftime("%B %Y")

    df = daily.copy()
    df["time_unit"] = df["time_unit"].astype(int)
    df = df.sort_values(["artist_mbid", "time_unit"])

    totals = df.groupby("artist_mbid")["listen_count"].sum()
    top = totals.nlargest(n).index.tolist()

    marker_map = {mbid: MARKERS[i % len(MARKERS)]
        for i, mbid in enumerate(top)}

    df = df[df["artist_mbid"].isin(top)].copy()

    if cumulative:
        df["listen_count"] = df.groupby("artist_mbid")["listen_count"].cumsum()

    if palette is None:
        palette = "okabe_ito" if len(top) <= 6 else "glasbey_20"
    colors = PALETTES[palette] if isinstance(palette, str) else palette
    if len(top) > len(colors):
        raise ValueError(f"Palette has {len(colors)} colors, but n={len(top)}")
    colors = colors[:len(top)]

    fig, ax = plt.subplots(figsize=(11, height))

    sns.lineplot(data=df, x="time_unit", y="listen_count",
        hue="artist_mbid", hue_order=top, palette=colors,
        style="artist_mbid", style_order=top,
        markers=marker_map,
        dashes=False, markersize=4, errorbar=None, legend=False, ax=ax,)

    x_last = df["time_unit"].max()
    ax.set_xlim(df["time_unit"].min(), x_last)
    ax.set_xticks(range(int(df["time_unit"].min()), int(x_last) + 1))
    ax.set_xlabel("Day of month")

    kind = "cumulative" if cumulative else "daily"
    ax.set_title(f"Top {len(top)} artists, {kind} listens in {month}")

    ylabel = "Cumulative listens" if cumulative else "Listens"

    if log:
        ax.set_yscale("log")
        ax.yaxis.set_major_locator(LogLocator(base=10, subs=(1, 2, 5), numticks=30))
        ax.yaxis.set_minor_locator(NullLocator())
        ylabel += " (logarithmic scale)"

    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:,.0f}"))
    ax.set_ylabel(ylabel)

    # Direct labels: artist name and total listens for the month at the line ends
    fig.subplots_adjust(right=0.74)
    fig.canvas.draw()

    last = df.sort_values("time_unit").groupby("artist_mbid").tail(1)
    last = last.set_index("artist_mbid")["listen_count"]
    names = df.drop_duplicates("artist_mbid").set_index("artist_mbid")["artist_name"]

    y_pix = ax.transData.transform([(x_last, last[mbid]) for mbid in top])[:, 1]
    box = ax.get_window_extent()

    fs = plt.rcParams["legend.fontsize"]
    gap = fs * 1.5 * fig.dpi / 72

    new_pix = _spread(y_pix, gap, box.y0 + gap / 2, box.y1 - gap / 2)

    for mbid, color, old, new in zip(top, colors, y_pix, new_pix):
        dy = (new - old) * 72 / fig.dpi

        # Leader line from the line end to the marker
        ax.annotate("", xy=(x_last, last[mbid]),
            xytext=(12, dy), textcoords="offset points",
            annotation_clip=False,
            arrowprops=dict(arrowstyle="-", color="#999999", lw=0.6),)

        # Matching marker after the leader line
        ax.plot(x_last, last[mbid],
            marker=marker_map[mbid],
            color=color,
            markersize=6,
            linestyle="None",
            transform=offset_copy(ax.transData, fig=fig, x=12, y=dy, units="points"),
            clip_on=False,)

        ax.annotate(
            f"{names[mbid]}  {totals[mbid]:,.0f}", xy=(x_last, last[mbid]),
            xytext=(20, dy), textcoords="offset points",
            va="center", ha="left", fontsize=fs, color="#222222",
            annotation_clip=False,)

    ax.annotate(
        "Total for month", xy=(x_last, 1.0), xycoords=("data", "axes fraction"),
        xytext=(20, 8), textcoords="offset points",
        ha="left", va="bottom", fontsize=fs, fontweight="bold", color="#222222",
        annotation_clip=False,)

    if save_path:
        fig.savefig(save_path, dpi=120, bbox_inches="tight")
    else:        
        plt.show()



def plot_barh(top_artists, n=10, palette=None, height=7, save_path=None):
    """Horizontal bar chart of the top n artists by listen count."""


    df = top_artists.nlargest(n, "listen_count").sort_values("listen_count")
    month = pd.to_datetime(top_artists.attrs["from_ts"], unit="s").strftime("%B %Y")

    if palette is None:
        palette = "okabe_ito" if len(df) <= 6 else "glasbey_20"
    colors = PALETTES[palette] if isinstance(palette, str) else palette
    if len(df) > len(colors):
        raise ValueError(f"Palette has {len(colors)} colors, but n={len(df)}")

    fig, ax = plt.subplots(figsize=(11, height))

    y = np.arange(len(df))

    bars = ax.barh(y, df["listen_count"], color=colors[:len(df)][::-1],)

    ax.set_yticks(y, labels=df["artist_name"])

    ax.bar_label(bars, labels=[f"{v:,.0f}" for v in df["listen_count"]], padding=5, fontsize=10,)

    ax.set_title(f"Top {len(df)} artists by listens in {month}")
    ax.set_xlabel("Number of listens")
    ax.set_ylabel("Artist")

    ax.grid(axis="x")
    ax.grid(axis="y", visible=False)

    if save_path:
        fig.savefig(save_path, dpi=120, bbox_inches="tight")
    else:        
        plt.show()


def _fetch_world():
    """Fetch world country geometries from Natural Earth."""
    url = ("https://naturalearth.s3.amazonaws.com/"
        "110m_cultural/ne_110m_admin_0_countries.zip")
    return gpd.read_file(url)


def plot_world_map(artist_map, top_n=10, cmap="YlOrBr", log_scale=True, save_path=None):
    """Plot artist listen counts by country on a world map."""

    world = _fetch_world()
    world = world[world["ADMIN"] != "Antarctica"]

    if isinstance(cmap, str) and cmap in PALETTES:
        cmap = ListedColormap(PALETTES[cmap])

    world = world.merge(artist_map,
                left_on="ADM0_A3",
                right_on="country",
                how="left")

    top_countries = artist_map.nlargest(top_n, "listen_count")

    fig = plt.figure(figsize=(18, 7))
    gs = fig.add_gridspec(2, 2,
        height_ratios=[0.12, 1],
        width_ratios=[6, 1.3],
        hspace=0.02,
        wspace=0.15)

    ax_title_map = fig.add_subplot(gs[0, 0])
    ax_title_top = fig.add_subplot(gs[0, 1])
    ax_map = fig.add_subplot(gs[1, 0])
    ax_top = fig.add_subplot(gs[1, 1])

    ax_title_map.set_title("Artist listens by country", pad=10)
    ax_title_top.set_title(f"Top {top_n} countries", pad=10)

    ax_title_map.axis("off")
    ax_title_top.axis("off")
    ax_top.axis("off")

    if log_scale:
        norm = LogNorm(vmin=artist_map["listen_count"].min(),
            vmax=artist_map["listen_count"].max())
    else:
        norm = Normalize(vmin=artist_map["listen_count"].min(),
            vmax=artist_map["listen_count"].max())

    world.plot(column="listen_count", cmap=cmap, norm=norm, ax=ax_map, missing_kwds={"color": "#B0B0B0"})

    sm = plt.cm.ScalarMappable(norm=norm, cmap=cmap)
    sm.set_array([])

    cbar = fig.colorbar(sm, ax=ax_map, fraction=0.035, pad=0.025, shrink=1.0)

    scale_label = "logarithmic scale" if log_scale else "linear scale"
    cbar.set_label(f"Number of listens ({scale_label})")

    ax_map.set_axis_off()

    labels = [f"{row.country}: {row.listen_count:,.0f}"
        for row in top_countries.itertuples()]

    ax_top.text(0.5, 0.98,
        "\n".join(labels),
        ha="center",
        va="top",
        fontsize=10,
        linespacing=1.8)

    if save_path:
        fig.savefig(save_path, dpi=120, bbox_inches="tight")
    else:
        plt.show()

#=================== interactive plotting functions / Plotly =================================================



def plot_artist_treemap(df, color_scale="YlOrBr", save_path=None):
    """Create a treemap of artist listening activity by continent, country and album."""

    df = df.copy()

    artist_metadata = fetch_artist_countries(df["artist"])

    df = df.merge(artist_metadata, on="artist", how="left")

    df["country"] = df["country"].replace({
        "England": "United Kingdom"
    }).fillna("Unknown")

    df["continent"] = _country_to_continent(df["country"])
    df["continent"] = df["continent"].fillna("Unknown")

    fig = px.treemap(df, path=["continent", "country", "artist", "album"], values="listen_count", color="listen_count",
        color_continuous_scale=color_scale, title="Sitewide Artist and Album Activity by Continent")

    fig.update_traces(marker=dict(line=dict(color="white", width=2)),textinfo="label",
        hovertemplate=("<b>%{label}</b><br>"
            "Listens: %{value:,}"
            "<extra></extra>"))

    fig.update_coloraxes(colorbar=dict(title="Listen count", thickness=15, len=0.75))

    fig.update_layout(width=1200, height=750)

    if save_path:
        fig.write_html(save_path)
    else:
        fig.show()




def plot_artist_sunburst(df, color_scale="YlOrBr", save_path=None):
    """Plot an interactive Sunburst chart of artist and album listening activity."""

    fig = px.sunburst(df, path=["artist", "album"], values="listen_count", color="listen_count",
        color_continuous_scale=color_scale, title="Artist and Album Activity (All Time)", width=1200, height=750)

    fig.update_layout( template="simple_white", font=dict(family="DejaVu Sans", size=11),
        title=dict(x=0.5, font=dict(family="DejaVu Sans", size=14, weight="bold")),
        margin=dict(t=70, l=10, r=10, b=10))

    fig.update_traces(textinfo="label", hovertemplate=(
            "<b>%{label}</b><br>"
            "Listens: %{value:,}"
            "<extra></extra>"))

    fig.update_coloraxes(colorbar=dict(title="Listen count", thickness=15, len=0.75))

    if save_path:
        fig.write_html(save_path)
    else:
        fig.show()




def plot_artist_sankey(df, colormap=glasbey_20, save_path=None):
    """Plot an interactive Sankey diagram of artist and album listening activity."""

    artists = df["artist"].unique().tolist()
    albums = df["album"].unique().tolist()

    labels = artists + albums

    artist_indices = {artist: index for index, artist in enumerate(artists)}

    album_indices = {album: index + len(artists) for index, album in enumerate(albums)}

    artist_colors = {artist: colormap[index % len(colormap)]for index, artist in enumerate(artists)}

    node_colors = ([artist_colors[artist] for artist in artists]
        + [artist_colors[artist] for artist, album in zip(
            df["artist"], df["album"])])

    link_colors = [f"rgba({int(color[1:3], 16)}, {int(color[3:5], 16)}, "f"{int(color[5:7], 16)}, 0.25)"
        for color in df["artist"].map(artist_colors)]

    source = df["artist"].map(artist_indices).tolist()
    target = df["album"].map(album_indices).tolist()
    values = df["listen_count"].tolist()

    fig = go.Figure(go.Sankey(arrangement="snap",node=dict(label=labels, pad=15, thickness=18,
                line=dict(color="black", width=0.5), color=node_colors,hovertemplate="%{label}<extra></extra>"),
                link=dict(source=source, target=target, value=values, color=link_colors, hovertemplate=(
                    "%{source.label} → %{target.label}<br>"
                    "Listens: %{value:,.0f}"
                    "<extra></extra>"))))

    fig.update_layout(title=dict(text="<b>Artist and Album Listening Activity (All Time)</b>",
                x=0.5, font=dict(family="DejaVu Sans", size=14)), template="simple_white",
        font=dict(family="DejaVu Sans", size=11), width=1200, height=750, margin=dict(t=70, l=10, r=10, b=10))

    if save_path:
        fig.write_html(save_path)
    else:
        fig.show()





def plot_artist_bubble(artist_activity, n=20, colormap=None, save_path=None):
    """Plot an interactive bubble chart of artist catalogue activity."""

    n = max(1, min(n, 20))

    artist_stats = (artist_activity .groupby("artist", as_index=False)
        .agg(album_count=("album", "nunique"),
            total_listens=("listen_count", "sum"),
            top_album_listens=("listen_count", "max"))
        .nlargest(n, "total_listens"))

    colors = _get_colors(len(artist_stats), colormap)

    fig = px.scatter( artist_stats, x="album_count", y="total_listens", size="top_album_listens",
        color="artist", color_discrete_sequence=colors, hover_name="artist",
        hover_data={"album_count": True, "total_listens": ":,", "top_album_listens": ":,"},
        size_max=55, opacity=0.75)

    fig.update_layout(title=dict( text=f"<b>Top {len(artist_stats)} Artists – Catalogue Activity</b>",
            x=0.5, font=dict(family="DejaVu Sans", size=14)), template="simple_white", font=dict(family="DejaVu Sans", size=11),
            width=1200, height=750, xaxis_title="Number of Unique Albums", yaxis_title="Total Listens",
            legend_title_text="Artist",margin=dict(t=70, l=60, r=20, b=60))

    fig.update_xaxes(showgrid=True, gridcolor="#EAEAEA", gridwidth=0.5)

    fig.update_yaxes(showgrid=True, gridcolor="#EAEAEA", gridwidth=0.5)

    if save_path:
        fig.write_html(save_path)
    else:
        fig.show()


def plot_weekday_polar(weekly_activity, n=20, colormap=None, save_path=None):
    """Polar bar chart of top artists' listening activity by weekday."""

    weekdays = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    weekday_totals = (weekly_activity.groupby("time_unit")["listen_count"].sum())

    weekday_labels = [f"<b>{day}</b><br>{weekday_totals.get(day, 0):,.0f}"for day in weekdays]

    artist_totals = (weekly_activity.groupby("artist_name")["listen_count"]
        .sum().sort_values(ascending=False))

    artist_order = artist_totals.head(n).index.tolist()

    df = weekly_activity[weekly_activity["artist_name"].isin(artist_order)].copy()

    df = (df.groupby(["time_unit", "artist_name"], as_index=False)["listen_count"].sum())

    df["time_unit"] = pd.Categorical(df["time_unit"], categories=weekdays, ordered=True)
    df = df.sort_values("time_unit")

    colors = _get_colors(len(artist_order), colormap)
    color_map = dict(zip(artist_order, colors))

    fig = px.bar_polar( df, r="listen_count", theta="time_unit", color="artist_name",
                color_discrete_map=color_map, category_orders={"artist_name": artist_order, "time_unit": weekdays},
                title="Listen Activity by Weekday – Last 7 Days", width=1200, height=750)

    fig.update_layout(template="simple_white", font=dict(family="DejaVu Sans", size=11),
        title=dict(text="<b>Listen Activity by Weekday – Last 7 Days</b>", x=0.5, font=dict(family="DejaVu Sans", size=16)),
        margin=dict(t=80, l=40, r=40, b=40),
        legend=dict(title=dict(text=f"Top {n} Artists"),traceorder="normal"),
        polar=dict(bgcolor="white",
                angularaxis=dict( categoryorder="array", categoryarray=weekdays, tickmode="array", tickvals=weekdays,
                ticktext=weekday_labels, tickfont=dict(family="DejaVu Sans", size=13, color="black"),
                showline=False, showgrid=False, ticks=""),
                radialaxis=dict( showline=False, showgrid=True, gridcolor="#B0B0B0", gridwidth=1.2,
                showticklabels=True, tickfont=dict(family="DejaVu Sans", size=12, color="black"),
                ticks="outside",ticklen=5,tickwidth=1.2,tickcolor="#555555")))

    fig.update_traces(marker=dict(line=dict(width=0)),
        hovertemplate=("<b>%{theta}</b><br>"
            "Artist: %{fullData.name}<br>"
            "Listens: %{r:,.0f}"
            "<extra></extra>"))

    if save_path:
        fig.write_html(save_path)
    else:
        fig.show()



def plot_artist_3d(artist_3d, log_scale=True, save_path=None):
    """Interactive 3D scatter plot of artist listening patterns."""

    colors = _get_colors(len(artist_3d))
    color_map = dict(zip(artist_3d["artist_name"], colors))

    fig = px.scatter_3d(artist_3d, x="total_listens", y="weekday_std", z="peak_weekday_listens",
        color="artist_name", color_discrete_map=color_map, hover_name="artist_name",
        hover_data={"total_listens": ":,.0f", "weekday_std": ":,.1f", "peak_weekday_listens": ":,.0f"},
        log_x=log_scale, log_y=log_scale, log_z=log_scale,
        title="Artist Listening Patterns", width=1200, height=800)

    fig.update_layout(template="simple_white",
        font=dict(family="DejaVu Sans", size=11),
        title=dict(text="<b>Artist Listening Patterns</b>", x=0.5, font=dict(family="DejaVu Sans", size=16)),
        margin=dict(t=80, l=20, r=20, b=20),
        legend=dict(title=dict(text="Artists")),
        scene=dict(xaxis=dict(title="Total Listens", showgrid=True),
                yaxis=dict(title="Weekday Standard Deviation", showgrid=True),
                zaxis=dict(title="Peak Weekday Listens", showgrid=True)))

    fig.update_traces(marker=dict(size=5, opacity=0.85))

    if save_path:
        fig.write_html(save_path)
    else:
        fig.show()








def plot_sunburst_color_showcase(df, color_scales=None, save_path=None):
    """Compare multiple continuous color scales using identical Sunburst charts."""

    if color_scales is None:
        color_scales = ["PuBu", "Algae", "Pinkyl", "Cividis", "Purpor", "Turbid", "GnBu", "Sunset", "Ice"]

    n = len(color_scales)
    n_cols = 3
    n_rows = (n + n_cols - 1) // n_cols

    dark_bg = "#172B45"
    light_text = "#EAEFF5"

    x_positions = {1: 0.30, 2: 0.66, 3: 1.00}

    fig = make_subplots(
        rows=n_rows, cols=n_cols,
        specs=[[{"type": "domain"}] * n_cols for _ in range(n_rows)],
        subplot_titles=color_scales,
        vertical_spacing=0.08,
        horizontal_spacing=0.08
    )

    for i, color_scale in enumerate(color_scales):
        row = i // n_cols + 1
        col = i % n_cols + 1
        dark = i >= 6

        plotly_scale = PLOTLY_COLOR_SCALES.get(color_scale.lower(), color_scale)
        colorbar_text_color = light_text if dark else "#000000"

        sunburst = px.sunburst(
            df,
            path=["artist", "album"],
            values="listen_count",
            color="listen_count",
            color_continuous_scale=plotly_scale
        )

        trace = sunburst.data[0]
        trace.marker.colorscale = sunburst.layout.coloraxis.colorscale
        trace.marker.coloraxis = None
        trace.marker.showscale = True

        trace.marker.colorbar = dict(
            title=dict(
                text="Listens",
                font=dict(size=9, color=colorbar_text_color)
            ),
            thickness=8,
            len=0.22,
            x=x_positions[col],
            xanchor="left" if col == 3 else "center",
            y=1 - (row - 0.5) / n_rows,
            tickfont=dict(size=8, color=colorbar_text_color)
        )

        trace.textinfo = "label"

        trace.hovertemplate = (
            "<b>%{label}</b><br>"
            "Listens: %{value:,}"
            "<extra></extra>"
        )

        fig.add_trace(trace, row=row, col=col)

        if dark:
            fig.add_shape(
                type="rect",
                xref="paper",
                yref="paper",
                x0=-0.02 if col == 1 else (col - 1) / n_cols,
                x1=1.15 if col == 3 else col / n_cols,
                y0=-0.05 if row == n_rows else 1 - row / n_rows,
                y1=1 - (row - 1) / n_rows,
                fillcolor=dark_bg,
                opacity=1,
                line=dict(width=0),
                layer="below"
            )
        else:
            fig.add_shape(
                type="rect",
                xref="paper",
                yref="paper",
                x0=(col - 1) / n_cols,
                x1=col / n_cols,
                y0=1 - row / n_rows,
                y1=1 - (row - 1) / n_rows,
                fillcolor="#FFFFFF",
                opacity=1,
                line=dict(width=0),
                layer="below"
            )

    for i, annotation in enumerate(fig.layout.annotations):
        if i >= 6:
            annotation.font.color = light_text

    fig.update_layout(
        template="simple_white",
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(
            family="DejaVu Sans",
            size=10,
            color="#000000"
        ),
        title=dict(
            text="<b>Sunburst Color Scheme Comparison</b>",
            x=0.5,
            font=dict(
                family="DejaVu Sans",
                size=16,
                color="#000000"
            )
        ),
        margin=dict(t=100, l=20, r=150, b=20),
        width=1200,
        height=450 * n_rows
    )

    if save_path:
        fig.write_html(save_path)
    else:
        fig.show()





def plot_world_map_interactive(artist_map, top_n=15, color_scale="YlOrBr", save_path=None):
    """Create an interactive choropleth map of the top listening countries."""

    df = artist_map.nlargest(top_n, "listen_count").copy()
    df["log_listens"] = np.log10(df["listen_count"])

    fig = px.choropleth(df, locations="country", locationmode="ISO-3", color="log_listens",
        hover_name="country", hover_data={"listen_count": ":,", "log_listens": False, "country": False},
        color_continuous_scale=color_scale, labels={"log_listens": "Log10 listens", "listen_count": "Listens"},
        title=f"Top {top_n} Countries by Listen Count", projection="orthographic")

    fig.update_geos(projection_type="orthographic", showland=True, landcolor="lightgray", showcountries=True,
        domain=dict(x=[0, 0.73], y=[0, 1]))

    fig.add_trace(go.Table(domain=dict(x=[0.76, 1], y=[0, 1]),
        header=dict(values=["Country", "Listens"],align="left"),
        cells=dict(values=[df["country"],df["listen_count"].map("{:,}".format)],align="left")))

    fig.update_layout(coloraxis_colorbar=dict(title=dict(text="Listen count", side="right"),
            tickvals=np.log10([100, 1000, 10000, 100000, 1000000]),ticktext=["100", "1k", "10k", "100k", "1M"]),
        dragmode="pan")

    fig.update_layout(coloraxis_colorbar_title="listens (logarithmic scale)")

    if save_path:
        fig.write_html(save_path)
    else:
        fig.show()



def plot_artist_evolution_3d(evolution, n=20, colormap=None, save_path=None):
    """Create an interactive 3D line plot of artist listening activity over time."""

    df = evolution.copy()

    top_artists = (df.groupby("artist_name")["listen_count"]
        .sum()
        .nlargest(n)
        .index.tolist())

    df = df[df["artist_name"].isin(top_artists)].copy()
    df["time_unit"] = pd.to_numeric(df["time_unit"])

    artist_positions = {artist: i for i, artist in enumerate(top_artists)}
    df["artist_position"] = df["artist_name"].map(artist_positions)

    df = df.sort_values(["artist_name", "time_unit"])

    colors = _get_colors(len(top_artists), colormap)
    color_map = dict(zip(top_artists, colors))

    fig = px.line_3d(df, x="time_unit", y="artist_position", z="listen_count",
        color="artist_name", color_discrete_map=color_map,
        category_orders={"artist_name": top_artists}, line_group="artist_name",
        markers=True, hover_name="artist_name", hover_data={"artist_position": False},
        labels={"time_unit": "Year",
            "artist_position": "Artist",
            "listen_count": "Listen count"},
        title=f"Artist Listening Evolution – Top {n}")

    fig.update_layout(scene=dict(xaxis=dict(title="Year", showgrid=True),
            yaxis=dict(title="Artist", tickmode="array", tickvals=list(range(len(top_artists))), ticktext=top_artists, showgrid=True),
            zaxis=dict(title="Listen count", type="log", showgrid=True)))

    fig.update_traces(marker=dict(size=3, symbol="circle"))

    if save_path:
        fig.write_html(save_path)
    else:
        fig.show()






def plot_artist_bubble_animated(evolution, n=20, colormap=None, save_path=None):
    """Create an animated bubble chart comparing consecutive years."""

    df = evolution.copy()

    top_artists = (df.groupby("artist_name")["listen_count"]
        .sum()
        .nlargest(n)
        .index.tolist())

    df = df[df["artist_name"].isin(top_artists)].copy()
    df["time_unit"] = pd.to_numeric(df["time_unit"])
    df = df[df["time_unit"].between(2017, 2026)].copy()

    years = sorted(df["time_unit"].unique())

    complete_index = pd.MultiIndex.from_product([years, top_artists], names=["time_unit", "artist_name"])

    df = (df.set_index(["time_unit", "artist_name"])
        .reindex(complete_index)
        .reset_index())

    df["listen_count"] = df["listen_count"].fillna(1)

    df["previous_listen_count"] = (df.groupby("artist_name")["listen_count"].shift(1))

    df = df[df["time_unit"].between(2018, 2026)].copy()

    df["previous_log"] = np.log1p(df["previous_listen_count"])
    df["current_log"] = np.log1p(df["listen_count"])
    df["bubble_size"] = np.log1p(df["listen_count"])

    colors = _get_colors(len(top_artists), colormap)
    color_map = dict(zip(top_artists, colors))

    max_value = max(df["previous_log"].max(), df["current_log"].max())

    tick_values = np.log1p([0, 100, 1000, 10000, 100000, 1000000, 10000000, 100000000])

    tick_labels = ["0", "100", "1k", "10k", "100k", "1M", "10M", "100M"]

    fig = px.scatter(df, x="previous_log", y="current_log", size="bubble_size", color="artist_name",
        animation_frame="time_unit", animation_group="artist_name", color_discrete_map=color_map,
        category_orders={"artist_name": top_artists,
            "time_unit": list(range(2018, 2027))},
        hover_name="artist_name",
        hover_data={"previous_listen_count": ":,",
            "listen_count": ":,",
            "previous_log": False,
            "current_log": False,
            "bubble_size": False},
        size_max=45,
        labels={"previous_log": "Previous year listens",
            "current_log": "Current year listens",
            "artist_name": "Artist",
            "time_unit": "Year"},
        title=f"Artist Listening Activity – Year-to-Year Comparison (Top {n})")

    fig.update_traces(marker=dict(sizemin=4))

    fig.update_layout(xaxis=dict(title="Previous year listens",
            range=[0, max_value * 1.05], tickvals=tick_values, ticktext=tick_labels),
            yaxis=dict(title="Current year listens", range=[0, max_value * 1.05],
            tickvals=tick_values, ticktext=tick_labels))

    if save_path:
        fig.write_html(save_path)
    else:
        fig.show()




def plot_line_interactive(df, n=20, colormap=None, log_scale=False, save_path=None):
    """Create an interactive line chart of daily listens for the top artists."""

    artist_totals = (df.groupby("artist_name")["listen_count"]
                .sum()
                .sort_values(ascending=False)
                .head(n))

    artist_order = artist_totals.index.tolist()
    colors = _get_colors(len(artist_order), colormap)

    data = df[df["artist_name"].isin(artist_order)].copy()
    data["artist_label"] = data["artist_name"].map(lambda name: f"{name} ({artist_totals[name]:,})")

    artist_labels = [f"{name} ({artist_totals[name]:,})" for name in artist_order]

    fig = px.line(data, x="time_unit", y="listen_count", color="artist_label",
        color_discrete_sequence=colors, category_orders={"artist_label": artist_labels}, markers=True,
        log_y=log_scale, title=f"Daily Listens for Top {len(artist_order)} Artists")

    fig.update_traces(marker=dict(size=6),
        hovertemplate=("<b>%{fullData.name}</b><br>"
        "Day of month: %{x}<br>"
        "Listens: %{y:,}"
        "<extra></extra>"))

    fig.update_layout(width=1200, height=750, xaxis_title="Date", yaxis_title="Daily Listens",
        legend_title="Artist (total listens)", legend_traceorder="normal", hovermode="closest", legend=dict(font=dict(size=13)))

    if save_path:
        fig.write_html(save_path)
    else:
        fig.show()

