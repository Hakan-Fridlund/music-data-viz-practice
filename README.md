# music-data-viz-practice 🎧

A practice project for building clear, readable visualizations from music datasets using the ListenBrainz API.

> **Status:** ListenBrainz API integration, static and interactive visualizations, automated chart generation and GitHub Pages publishing implemented.

## Goal

Practice creating charts that remain readable when visualizing large amounts of data: many categories, multiple lines, different colors and wide variations in values. The music data is the material, and the charts are the focus.

The project also serves as a practical way to test and develop my own [visualization policy](visualization_policy.md), covering color palettes, accessibility and general design principles for figures.

## Website 🌐

The project website is published using GitHub Pages.

**[Visit the Music Data Visualization website](https://hakan-fridlund.github.io/music-data-viz-practice/)**

The website displays the latest generated charts, including both static and interactive visualizations.

## Data sources 🔗

- [ListenBrainz API](https://listenbrainz.readthedocs.io/)

Last.fm and Apple Music were also considered, but their API access was not suitable for this project.

## Implemented features 📊

- **ListenBrainz API integration:** Fetches sitewide music statistics through the ListenBrainz API.
- **Line chart:** Displays daily or cumulative listens for the top N artists, with selectable logarithmic scaling, distinct markers and direct labels.
- **Horizontal bar chart:** Displays the most listened-to artists, ranked by listen count.
- **World map:** Visualizes artist listen counts by country using a choropleth map, with a selectable color scale and a ranking of the top countries.
- **Sunburst chart:** Displays artist and album listening activity in a hierarchical visualization.
- **Sunburst color showcase:** Compares multiple Plotly color scales using the same dataset.
- **Treemap:** Displays artist and album listening activity using nested rectangles.
- **Bubble chart:** Compares artist listening activity through bubble sizes.
- **Polar chart:** Visualizes listening activity across weekdays for selected artists.
- **Experimental visualizations:** 3D scatter plots and Sankey diagrams were explored in the notebook but not selected for publication on the website.
- **Automated chart generation:** GitHub Actions runs the update script to fetch data and regenerate the charts.
- **Web publishing:** Publishes the generated charts through GitHub Pages.

## Design choices 🎨

- **Color palettes:** Custom Okabe-Ito palette for a smaller number of categories and custom Glasbey 20 palette for larger category sets. The choice depends on the chart type and is described in the [visualization policy](visualization_policy.md).
- **More than 8 series:** Color alone is not sufficient, so line styles, markers and direct labels are used to improve readability.
- **Selectable N:** Data is fetched once, allowing the number of top entries to be selected when creating a plot.
- **Logarithmic scaling:** Available where needed to make large differences in values easier to interpret.
- **Actual values:** Legends and direct labels display numerical values whenever possible.
- **Interactive visualizations:** Plotly charts provide interactive exploration, including hover information and zooming.

## Tech stack 🧰

- **Python** – main programming language
- **pandas** – data handling and aggregation
- **NumPy** – numerical operations
- **Seaborn** – statistical plotting
- **Matplotlib** – chart customization and static visualizations
- **Plotly** – interactive visualizations
- **GeoPandas** – geographic data and choropleth maps
- **Jupyter Notebook** – interactive development and chart presentation
- **Requests** – API communication
- **GitHub Actions** – scheduled chart generation
- **GitHub Pages** – static website hosting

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

## Automated updates ⚙️

GitHub Actions runs the chart update script to fetch the latest ListenBrainz statistics and regenerate the visualizations.

The script generates three static PNG charts and five interactive HTML charts in the `charts/` directory. The generated charts are then published through GitHub Pages.

## Potential growth 🌱

Possible future expansion:

- **Web interface:** Develop a more comprehensive dashboard using Python-based hosting services, or static hosting if the charts are pre-generated.
- **Interactive controls:** Add more options for customizing chart parameters, such as the number of categories, axis scale and display settings.
- **Additional data sources:** Explore other music APIs if suitable access becomes available. And explore ListenBrainz upcoming changes to their API.

## Roadmap 🗺️

1. ~~Find a suitable music API and fetch an initial dataset.~~ DONE
   - Initially planned with Last.fm, later revised to ListenBrainz.
2. ~~Fetch and process music statistics using pandas.~~ DONE
3. ~~Build the initial charts in a Jupyter Notebook.~~ DONE
4. ~~Develop color palettes and layouts for improved readability.~~ DONE
5. ~~Document the visualizations and results in the notebook.~~ DONE
6. ~~Implement interactive visualizations using Plotly.~~ DONE
7. ~~Automate chart generation using GitHub Actions.~~ DONE
8. ~~Publish the generated charts using GitHub Pages.~~ DONE
