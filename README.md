# music-data-viz-practice

A practice project for building clear, readable charts from data-heavy music datasets, using open music APIs.

> **Status:** planning stage. Nothing is implemented yet.

## Goal

Practice making charts that stay readable when there is a lot of data on them: many categories, many lines, many colors. The music data is the material, and the charts are the point.

## Data sources

- [Last.fm API](https://www.last.fm/api) (free API key required)
- [ListenBrainz API](https://listenbrainz.readthedocs.io/) (planned for the world map)

## Planned charts

- **Line chart:** top N artists (N selectable from 3 to 20), every day over the last month back from today
- **Horizontal bar chart:** top genres or top artists
- **World map:** number of listens on artists from each country (choropleth with geopandas). If that data turns out not to be available, fall back to the number of listens from users in each country

## Design choices

- **Palettes:** custom Okabe-Ito palette for 6 categories or fewer, custom Glasbey palette for up to 20
- **N is chosen at plot time:** fetch the data once, then pick how many of the top entries to plot

## Tech stack

- Python
- pandas
- seaborn and matplotlib
- geopandas (for the map)
- Jupyter Notebook, so the charts render directly in the GitHub preview

## Roadmap

1. Get a Last.fm API key and fetch a first dataset
2. Clean and aggregate the data with pandas
3. Build the charts in a Jupyter notebook
4. Tune the palettes and layout for readability
5. Write up the results in the notebook
