# music-data-viz-practice 🎧

A practice project for building clear, readable charts from data-heavy music datasets using open music APIs.

> **Status:** ListenBrainz API integration and three chart types implemented.

## Goal

Practice creating charts that remain readable when visualizing large amounts of data: many categories, multiple lines, different colors and wide variations in values. The music data is the material, and the charts are the focus.

The project also serves as a practical way to test and develop my own [visualization policy](visualization_policy.md), covering color palettes, accessibility and general design principles for figures.

## Data sources 🔗

- [ListenBrainz API](https://listenbrainz.readthedocs.io/)

Last.fm and Apple Music were also considered, but their API access was not suitable for this project.

## Implemented features 📊

- **ListenBrainz API integration:** Fetches sitewide music statistics through the ListenBrainz API.
- **Line chart:** Displays daily or cumulative listens for the top N artists, with selectable logarithmic scaling, distinct markers and direct labels.
- **Horizontal bar chart:** Displays the most listened-to artists, ranked by listen count.
- **World map:** Visualizes artist listen counts by country using a choropleth map, with a selectable color scale and a ranking of the top countries.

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

## Installation & usage ⚙️

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/music-data-viz-practice.git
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

## Potential growth 🌱

Possible future expansion into a web-based dashboard combining static and interactive visualizations:

- **Plotly:** Create interactive charts using the same pandas data to complement the static Seaborn/Matplotlib plots.
- **HTML export:** Export Plotly charts as standalone HTML files.
- **Web interface:** Build a dashboard using Python-based frameworks such as Streamlit or Flask with HTML templates (Jinja2).
- **Interactive controls:** Add widgets for customizing plot parameters such as the number of categories, axis scale and display options.
- **Automated data fetching:** Schedule daily API data collection and processing using GitHub Actions or alternatives such as GitLab CI/CD.
- **Web hosting:** Host the dashboard using a Python-compatible hosting service, such as Streamlit Community Cloud or Render. Static hosting could also be used for pre-generated charts.
- **Automated deployment:** Automate publishing through GitHub Actions, GitLab CI/CD or the hosting platform's deployment integration.

## Roadmap 🗺️

1. ~~Find a suitable music API and fetch an initial dataset.~~ DONE
   - Initially planned with Last.fm, later revised to ListenBrainz.
2. ~~Fetch and process music statistics using pandas.~~ DONE
3. ~~Build the initial charts in a Jupyter Notebook.~~ DONE
4. ~~Develop color palettes and layouts for improved readability.~~ DONE
5. ~~Document the visualizations and results in the notebook.~~ DONE
6. Explore interactive visualizations and dashboard development in potential growth.
