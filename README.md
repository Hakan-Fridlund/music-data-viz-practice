# music-data-viz-practice 🎧

A practice project for building clear, readable charts from data-heavy music datasets using open music APIs.

**Status:** ListenBrainz API integration, three chart types, automated daily updates and a published website.

## 🌐 Live website

**[Visit Music Data Visualization](https://hakan-fridlund.github.io/music-data-viz-practice/)**

The website displays the latest generated charts and is automatically updated daily through GitHub Actions.

## Goal

Practice creating charts that remain readable when visualizing large amounts of data: many categories, multiple lines, different colors and wide variations in values. The music data is the material, and the charts are the focus.

The project also serves as a practical way to test and develop my own [visualization policy](visualization_policy.md), covering color palettes, accessibility and general design principles for figures.

## Data sources 🔗

- [ListenBrainz API](https://listenbrainz.readthedocs.io/)

Last.fm and Apple Music were also considered, but their API access was not suitable for this project.

## Implemented features 📊

- **ListenBrainz API integration:** Fetches sitewide music statistics through the ListenBrainz API.
- **Line chart:** Displays daily listens for the top 10 artists, with logarithmic scaling.
- **Horizontal bar chart:** Displays the 20 most listened-to artists, ranked by listen count.
- **World map:** Visualizes artist listen counts by country using a choropleth map and logarithmic color scaling.
- **Automated chart generation:** A Python script fetches the latest statistics and generates all three charts.
- **Automated updates:** GitHub Actions runs the update script daily and commits changed chart images to the repository.
- **Website hosting:** GitHub Pages publishes the website using HTML and CSS.
- **Automated deployment:** GitHub Actions publishes the updated website after generating the charts.
- **Manual workflow execution:** The update and deployment workflow can also be started manually from GitHub Actions.

## Design choices 🎨

- **Color palettes:** Custom Okabe-Ito palette for a smaller number of categories and custom Glasbey 20 palette for larger category sets. The choice depends on the chart type and is described in the [visualization policy](visualization_policy.md).
- **More than 8 series:** Color alone is not sufficient, so line styles, markers and direct labels are used to improve readability.
- **Selectable N:** Data is fetched once, allowing the number of top entries to be selected when creating a plot.
- **Logarithmic scaling:** Available where needed to make large differences in values easier to interpret.
- **Actual values:** Legends and direct labels display numerical values whenever possible.

## Tech stack 🧰

- **Python** – main programming language
- **pandas** – data handling and aggregation
- **NumPy** – numerical operations
- **Seaborn** – statistical plotting
- **Matplotlib** – chart customization and visualization
- **GeoPandas** – geographic data and choropleth maps
- **Jupyter Notebook** – interactive development and chart presentation
- **Requests** – API communication
- **HTML & CSS** – website structure and styling
- **GitHub Actions** – automated chart generation and deployment
- **GitHub Pages** – website hosting

## Project structure 📁

```text
music-data-viz-practice/
├── .github/
│   └── workflows/
│       └── daily_update.yml
├── charts/
│   ├── daily_listens.png
│   ├── top_artists.png
│   └── world_map.png
├── images/
├── .gitignore
├── index.html
├── notebook.ipynb
├── requirements.txt
├── style.css
├── update_charts.py
├── visualization_policy.md
└── viz.py
```

## Installation & usage ⚙️

### 1. Clone the repository

```bash
git clone https://github.com/Hakan-Fridlund/music-data-viz-practice
```

### 2. Navigate to the project folder

**Windows (PowerShell):**

```powershell
cd music-data-viz-practice
```

**Windows (Git Bash):**

```bash
cd music-data-viz-practice
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

**Windows (PowerShell):**

```powershell
.venv\Scripts\Activate.ps1
```

**Windows (Git Bash):**

```bash
source .venv/Scripts/activate
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 6. Open the project

Open the cloned project folder in Visual Studio Code and open the Jupyter Notebook.

Make sure the notebook is using the project's `.venv` Python environment as its kernel.

### 7. Run the notebook

Run the notebook cells in order to fetch the data and generate the visualizations.

### 8. Generate charts independently

To fetch the latest statistics and regenerate all three chart images without running the notebook:

```bash
python update_charts.py
```

The generated images are saved in the `charts/` directory.

## Automated updates 🔄

The project uses GitHub Actions to automate the chart generation and website deployment.

- **Schedule:** Runs daily at 05:00 UTC.
- **Data period:** Uses the current month's ListenBrainz statistics (`this_month`).
- **Chart generation:** Runs `update_charts.py` on a GitHub-hosted runner.
- **Version control:** Commits updated chart images to the repository when changes are detected.
- **Deployment:** Publishes the website to GitHub Pages after chart generation.
- **Manual execution:** The workflow can also be triggered manually from the repository's Actions tab.

The workflow is defined in `.github/workflows/daily_update.yml`.

## Data limitations ⚠️

ListenBrainz has reported instability in its statistics infrastructure. Some API endpoints may return inconsistent results, including missing artists, different listen counts and incorrect reporting of elapsed days in the current month.

The website includes a data notice describing these limitations. Consequently, the charts should be interpreted with these API inconsistencies in mind.

## Potential growth 🌱

Possible future expansion of the project:

- **Plotly:** Create interactive charts using the same pandas data to complement the static Seaborn/Matplotlib plots.

## Roadmap 🗺️

1. ~~Find a suitable music API and fetch an initial dataset.~~ DONE
   - Initially planned with Last.fm, later revised to ListenBrainz.
2. ~~Fetch and process music statistics using pandas.~~ DONE
3. ~~Build the initial charts in a Jupyter Notebook.~~ DONE
4. ~~Develop color palettes and layouts for improved readability.~~ DONE
5. ~~Document the visualizations and results in the notebook.~~ DONE
6. ~~Build a static website to present the charts.~~ DONE
7. ~~Automate daily data fetching and chart generation.~~ DONE
8. ~~Publish the website using GitHub Pages and automate deployment.~~ DONE
9. Develop interactive visualizations using Plotly.
