"""
Script to fetch data and update charts. 
Saves charts to the `charts/` directory.
To be run as a scheduled task to update charts automatically daily.
"""


from pathlib import Path
from viz import fetch_data, plot_line, plot_barh, plot_world_map


CHARTS_DIR = Path(__file__).resolve().parent / "charts"
CHARTS_DIR.mkdir(exist_ok=True)


def main():
    daily, top_artists, artist_map, top_tracks, artist_activity, release_stats = fetch_data("this_month")

    plot_line(daily, n=10, log=True, save_path=CHARTS_DIR / "daily_listens.png")

    plot_barh(top_artists, n=20, save_path=CHARTS_DIR / "top_artists.png")

    plot_world_map(artist_map, top_n=10, log_scale=True, save_path=CHARTS_DIR / "world_map.png")


if __name__ == "__main__":
    main()
