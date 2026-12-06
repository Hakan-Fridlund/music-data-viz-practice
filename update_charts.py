
"""
Script to fetch data and update charts.
Saves charts to the `charts/` directory.
To be run as a scheduled task to update charts automatically daily.
"""

from pathlib import Path

import pandas as pd
import viz
from viz import fetch_data, plot_line, plot_barh, plot_world_map


CHARTS_DIR = Path(__file__).resolve().parent / "charts"
CHARTS_DIR.mkdir(exist_ok=True)


def main():
    daily, top_artists, artist_map, top_tracks, artist_activity, release_stats = fetch_data("this_month")

    evolution_week = viz._get("artist-evolution-activity", {"range": "week"})
    weekly_activity = pd.DataFrame(evolution_week["artist_evolution_activity"])

    evolution_data = viz._get("artist-evolution-activity", {"range": "all_time"})
    evolution = pd.DataFrame(evolution_data["artist_evolution_activity"])

    plot_line(daily, n=10, log=True, save_path=CHARTS_DIR / "daily_listens.png")

    plot_barh(top_artists, n=20, save_path=CHARTS_DIR / "top_artists.png")

    plot_world_map(artist_map, top_n=10, log_scale=True, save_path=CHARTS_DIR / "world_map.png")

    viz.plot_artist_sunburst(
        artist_activity,
        color_scale="YlOrBr",
        save_path=CHARTS_DIR / "artist_sunburst.html"
    )

    color_scales = ["PuBu", "Algae", "Tealrose", "Cividis", "Magma", "Turbid", "GnBu", "Sunset", "Ice"]

    viz.plot_sunburst_color_showcase(
        artist_activity,
        color_scales=color_scales,
        save_path=CHARTS_DIR / "sunburst_color_showcase.html"
    )

    viz.plot_artist_treemap(
        artist_activity,
        color_scale="PuBu",
        save_path=CHARTS_DIR / "artist_treemap.html"
    )

    viz.plot_artist_bubble(
        artist_activity,
        n=20,
        save_path=CHARTS_DIR / "artist_bubble.html"
    )

    viz.plot_weekday_polar(
        weekly_activity,
        n=20,
        save_path=CHARTS_DIR / "weekday_polar.html"
    )

    viz.plot_world_map_interactive(
        artist_map,
        top_n=100,
        color_scale="PuBu",
        save_path=CHARTS_DIR / "world_map_interactive.html"
    )

    viz.plot_artist_bubble_animated(
        evolution,
        n=20,
        save_path=CHARTS_DIR / "artist_bubble_animated.html"
    )

    viz.plot_line_interactive(
        daily,
        n=15,
        log_scale=False,
        save_path=CHARTS_DIR / "daily_listens_interactive.html"
    )


if __name__ == "__main__":
    main()

