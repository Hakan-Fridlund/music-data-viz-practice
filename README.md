# music-data-viz-practice 🎧

A practice project for building clear, readable charts from data-heavy music datasets, using open music APIs.

> **Status:** ListenBrainz API integration and line chart implemented.

## Goal 

Practice making charts that stay readable when there is a lot of data on them: many categories, many lines, many colors and large variations. The music data is the material, and the charts are the point.

The purpose is to test and practice my own [visualization policy](visualization_policy.md), which covers color palettes, accessibility and general design principles for figures.

## Data sources 🔗
- [ListenBrainz API](https://listenbrainz.readthedocs.io/)
(Last.fm and Apple Music were also considered, but their API access was not suitable for this project)   

## Planned charts 📊

- **Line chart:** top N artists (N selectable from 3 to 20), every day from the last month.
- **Horizontal bar chart:** top genres or top artists
- **World map:** number of listens on artists from each country (choropleth with geopandas). If that data turns out not to be available, fall back to the number of listens from users in each country.  If that data turns out not to be available, fall back to the number of artists from that country.

## Design choices 🎨

- **Palettes:** custom Okabe-Ito palette (about 6 categories or fewer) and custom Glasbey 20 palette (up to 20 categories). Which one fits depends on the chart type, see the [visualization policy](visualization_policy.md)
- **More than 8 series:** color alone is not enough, so line styles, markers or direct labels are added, as the policy requires
- **N is chosen at plot time:** fetch the data once, then pick how many of the top entries to plot
- **Add choice for logaritmic scale** when needed.
- **Always show in actual numbers** when possible for legends. 

## Tech stack 🧰

- Python
- pandas
- seaborn and matplotlib
- geopandas (for the map)
- Jupyter Notebook, so the charts render directly in the GitHub preview

## Potential growth 🌱

Possible future expansion of the project into a web-based dashboard, combining static and interactive visualizations:

- **Plotly:** Create interactive charts using pandas data to complement the static Seaborn/Matplotlib plots.
- **HTML export:** Export Plotly charts as standalone HTML files.
- **Web interface:** Build a simple dashboard using Python-based frameworks such as Streamlit or Flask with HTML templates (Jinja2).
- **Interactive controls:** Add widgets allowing users to customize parameters for the static plots, such as the number of categories (N), axis scale and display options, and display them alongside interactive Plotly charts on the same webpage and implement this for the already finished static plot functions. 
- **Automated data fetching:** Schedule daily API data collection and processing using GitHub Actions or alternatives such as GitLab CI/CD.
- **Web hosting:** Host the dashboard using a Python-compatible hosting service, or use static hosting if the charts are pre-generated. Streamlit Community Cloud or Render. 
- **Automated deployment:** Automate publishing through GitHub Actions, GitLab CI/CD or the hosting platform's own deployment integration.

## Roadmap 🗺️

1. ~~Get a Last.fmAPI key and fetch a first dataset.~~ 
   - revised to ListenBrainz. DONE
2. Clean and aggregate the data with pandas
3. Build the charts in a Jupyter notebook
4. Tune the palettes and layout for readability
5. Write up the results in the notebook
