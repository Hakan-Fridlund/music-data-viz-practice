# Visualization Principles and Color Palette Guidelines

**Author:** Håkan Fridlund

## Introduction

The visualizations in this project are designed with **scientific publishing**, good data visualization practices, and **accessibility** in mind. The aim is to create **clear**, interpretable, and broadly usable figures that communicate statistical information accurately and consistently.

The color palette is based primarily on the **colorblind-friendly** Okabe–Ito palette, developed to improve color distinguishability and reduce the risk of misinterpretation for people with different types of **color vision deficiencies**.

The original order of the Okabe–Ito palette has been modified to improve the separation between consecutive colors, particularly in grayscale reproduction. The colors should be used in the specified order to preserve these optimizations.

## Okabe-Ito Customized Palette
![Okabe-Ito color palette](images/okabe_ito_tritanopi.png)

## General Considerations

The following principles guide the design of all visualizations:

* **Color vision accessibility:** Colors are selected to improve distinguishability, including for people with **color vision deficiencies**.
* **Black-and-white printing:** The color order is optimized for grayscale reproduction, particularly for the Okabe–Ito palette, to **improve readability** when color information is unavailable.
* **Contrast and readability:** Color combinations, clear axes, and consistent typography are used to improve legibility.
* **Consistent design:** A shared visual standard makes it easier to compare figures within and across reports.
* **Scientific integrity:** Visualizations should communicate statistical results clearly and objectively, without distorting or exaggerating the underlying data.
* **Broad usability:** The palettes and design principles are intended to work across different display environments, print formats, and individual viewing conditions.

Together, these principles support **inclusive** communication and improve **access** to the information presented.

### Limitations – Okabe–Ito

Although the Okabe–Ito palette provides a strong foundation for **accessible** categorical visualizations, some colors have practical limitations:

* **Color 7 – Yellow (#F0E442):** Has relatively low contrast against a white background (approximately 1.32:1), which may reduce visibility in certain chart types, particularly when used for thin lines or small markers.
* **Color 8 – Black (#000000):** May be less suitable in some visualizations, such as bar charts, where it can visually merge with axes, borders, and other black graphical elements.

Depending on the chart type and intended use, the practical number of distinguishable colors in the Okabe–Ito palette may therefore vary between six and eight. In some cases, the Glasbey palette may be more suitable even when fewer categories are displayed.

## Color Palette for Larger Numbers of Categories

When the Okabe–Ito palette does not provide sufficient contrast or color separation for a particular visualization, an alternative 20-color palette based on the Glasbey method can be used.

The Glasbey palette is not intended to automatically replace Okabe–Ito at a fixed number of categories. The choice between the palettes should depend on the chart type, visibility against the background, and the need for clear distinction between categories.

## Glasbey_20 Palette

![Glasbey 20 color palette](images/glasbey_20_palette.png)

### How the Glasbey Palette Was Developed

The 20-color palette was developed using an algorithmic selection process based on the Glasbey method, starting from a large pool of sRGB colors. Individual color pairs that still appeared too similar during visual inspection were manually adjusted.

The following priorities were used:

* **Contrast against white:** All colors were selected to achieve a minimum contrast ratio of 3:1 against a white background. This provides a useful **accessibility** benchmark for graphical elements. Actual compliance depends on how the colors are used in the figure. The approach is informed by WCAG 2.1, Success Criterion 1.4.11 (Non-text Contrast).
* **Color separation – normal vision:** CIEDE2000 was used to evaluate perceptual color differences and maximize the minimum separation between colors. Color pairs that still appeared too similar during visual inspection were replaced.
* **Color separation – color vision deficiencies:** The same perceptual difference metric was applied to simulated protanopia, deuteranopia, and tritanopia. The simulations were based on the model described by Machado et al. (2009). The worst-performing result among the three simulations was given greater weight than the result for normal color vision.
* **Grayscale:** Differences in lightness (ΔL*) were considered, but given lower priority than color separation. With 20 colors, it is not realistic to achieve clear lightness separation between every color in grayscale.
* **Color order:** The order was optimized to improve separation between neighboring colors, taking into account color difference, simulated **color vision deficiencies**, and lightness. Colors separated by one position were given the highest priority, followed by colors separated by two and three positions. The list was treated as circular, meaning that the last and first colors were also considered neighbors.

### Limitations

The following limitations should be considered when using the Glasbey palette:

* **Simulated color vision deficiencies:** The palette has been evaluated using simulations rather than tested with people who have actual **color vision deficiencies**. The simulations represent full-severity cases and should be regarded as a technical assessment, not a substitute for user testing.
* **Grayscale reproduction:** All 20 colors cannot be reliably distinguished in grayscale. Some color pairs have very similar lightness values.
* **Large numbers of categories:** When using more than approximately eight series, color alone should not be relied upon to distinguish categories, even when the figure is displayed in color.

For black-and-white printing, and whenever color separation is insufficient, additional visual identifiers such as line styles, markers, patterns, direct labels, or text identifiers should be used.

# Usage Guidelines
* **Color order:** Colors must be selected in the specified palette order, preserving their relative sequence from top to bottom. The selection does not have to start at index 0; it may begin at any index, provided the original order is maintained. This preserves the optimizations for color separation, color vision deficiencies, and grayscale reproduction.
* **Multiple visual identifiers:** When more than eight series are displayed, color should not be the only means of distinguishing categories. Supplementary identifiers such as markers, line styles, patterns, direct labels, or text identifiers should be used where appropriate.
* **Consistent palette selection:** If the Glasbey 20 palette is used in one chart within a report, the same palette should be used consistently in all other charts in that report. The same variable or category should retain the same color across all visualizations. This establishes a consistent visual standard and makes comparisons and recognition easier.
* **Background considerations:** Color visibility should always be assessed against the chart background. Colors that work well on white backgrounds may not be equally suitable on darker or colored backgrounds.
* **Categorical data:** These palettes are intended for categorical data. Sequential or diverging color scales should be used for continuous variables, depending on the type of data and the information being communicated.  
  
    
# Diverging Color Scales

Diverging color scales are used for continuous data with a meaningful central reference value, such as zero, a mean, or another defined baseline. They are particularly suitable for visualizing positive and negative deviations, differences, and values distributed around a central point.

Unlike categorical palettes, diverging scales use two contrasting color directions that converge toward a neutral midpoint. The midpoint should be visually distinct and correspond to the defined reference value.


### Selection Principles

The following principles should guide the selection and use of diverging color scales:

- **Meaningful midpoint:** A diverging scale should only be used when the data has a meaningful central reference value. The midpoint must correspond to that value.
- **Balanced color directions:** Both sides of the midpoint should provide sufficient visual distinction without introducing misleading emphasis.
- **Perceptual uniformity:** Color transitions should be reasonably consistent in perceived magnitude. Large perceptual differences should not be introduced where the underlying data changes only slightly.
- **Grayscale reproduction:** Lightness differences should be considered when evaluating grayscale reproduction. However, grayscale alone will not preserve the distinction between positive and negative values. Additional identifiers, labels, or annotations should always be used when direction is important.
- **Consistent interpretation:** The same reference value, color direction, and scale limits should be maintained across comparable visualizations whenever possible.  

  
### Recommended Color Scales  

The following diverging color scales are recommended:

- **RdBu (Red–Blue):** A well-established combination for distinguishing negative and positive values. Brewer (1996) specifically identifies red–blue as a suitable hue pairing for diverging schemes.
- **BrBG (Brown–Blue-Green):** An alternative that avoids the traditional red–blue combination while providing distinct color directions around a light neutral midpoint.
- **PuOr (Purple–Orange):** Another alternative with contrasting color directions, suitable when a different visual appearance is preferred.  


![Comparison of diverging color scales under normal vision, grayscale, and simulated color vision deficiencies](images/diverging.png)

These palettes are recommended as starting points rather than universally optimal solutions. The final choice should depend on the data, intended interpretation, and accessibility requirements.


### Usage Guidelines

- **Appropriate data:** Use diverging scales for continuous variables with a meaningful central reference value. Use sequential scales for data that progresses in one direction without a meaningful midpoint.
- **Centering:** Set the color scale midpoint explicitly to the relevant reference value, rather than automatically assuming that zero is always appropriate.
- **Symmetry:** When deviations in both directions are equally important, use balanced limits around the midpoint. For asymmetric data, use an explicitly defined normalization that preserves the correct reference point.
- **Color consistency:** The same diverging palette and color direction should be used consistently across comparable visualizations within a report.
- **Accessibility:** Do not rely exclusively on color to communicate the direction of an effect when the distinction is essential. Supplementary labels, annotations, or other visual identifiers should always be used where appropriate.
- **Background considerations:** Assess color visibility and contrast against the intended chart background.
- **Avoid** color combinations that are difficult to distinguish under protanopia, deuteranopia or tritanopia, such as red–green or blue–green.

### Limitations

- Grayscale conversion can reduce the distinction between the two color directions, particularly when both ends have similar lightness.
- Consequently, no single diverging palette should be assumed to be universally optimal. Palette selection should be supported by visual inspection and, where appropriate, perceptual and color vision deficiency simulations.

## Sequential Color Scales 
Sequential color scales are used to represent continuous data that progresses from low to high values. They typically use a gradual transition in color, often from light to dark, to communicate differences in magnitude and make patterns easier to interpret. The choice of color scale should ensure that changes in lightness are consistent and that the colors remain distinguishable across the full range of values.

### Usage Guidelines

- Prefer a light-to-dark color progression on white backgrounds and a dark-to-light progression on dark backgrounds to maintain contrast and readability.
- Prefer perceptually uniform scientific color maps such as **Cividis_r**, batlow_r or Viridis_r (**batlow**, **Viridis**, **Cividis** or **Magma** for dark backgrounds).
- For simpler color transitions, use palettes with fewer distinct colors, such as **YlOrBr**, **PuBu**, **Peach** or **Algae** (for dark backgrounds most scales has a reverse _r version).
- Prefer scales with a clear, monotonic change in lightness to maintain readability and preserve information in grayscale.
  
- **Avoid** color scales as: **Jet**, **Rainbow** and **Hot**, as they have poor perceptual uniformity and can create misleading visual patterns.
- Color Scales as: **Autumn**, **Spring** and **Summer** are also **unsuitable choices** due to their limited or uneven lightness variation.

![Comparison of sequential color scales under normal vision, grayscale, and simulated color vision deficiencies](images/sequential.png)

## References

* Okabe, M., & Ito, K. (2008). *Color Universal Design (CUD): How to Make Figures and Presentations That Are Friendly to Colorblind People*. Original work published in 2002.  
  https://jfly.uni-koeln.de/color/
* World Wide Web Consortium (W3C). *Web Content Accessibility Guidelines (WCAG) 2.1 – Success Criterion 1.4.11: Non-text Contrast*.  
  https://www.w3.org/TR/WCAG21/#non-text-contrast
* Glasbey, C. A., van der Heijden, G., Toh, V. F. K., & Gray, A. (2007). *Colour displays for categorical images*. Colour Research & Application, 32(4), 304–309.
**Author manuscript (PDF):** https://strathprints.strath.ac.uk/30312/1/colorpaper_2006.pdf
* Machado, G. M., Oliveira, M. M., & Fernandes, L. A. F. (2009). *A Physiologically-based Model for Simulation of Color Vision Deficiency*. IEEE Transactions on Visualization and Computer Graphics, 15(6), 1291–1298. **Original paper (PDF):** [https://lume.ufrgs.br/bitstream/handle/10183/27630/000751721.pdf](https://lume.ufrgs.br/bitstream/handle/10183/27630/000751721.pdf)
* Moreland, K. (2009). *Diverging Color Maps for Scientific Visualization*. Advances in Visual Computing, 5876, 92–103. https://www.kennethmoreland.com/color-maps/ColorMapsExpanded.pdf
* Crameri, F., Shephard, G. E., & Heron, P. J. (2020). *The misuse of colour in science communication*. Nature Communications, 11, 5444. https://doi.org/10.1038/s41467-020-19160-7
* Brewer, C. A. (1996). *Guidelines for Selecting Colors for Diverging Schemes on Maps*. The Cartographic Journal, 33(2), 79–86. https://doi.org/10.1179/caj.1996.33.2.79
