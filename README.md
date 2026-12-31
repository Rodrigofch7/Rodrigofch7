# Rodrigo França Chaves

Applied economist, data scientist, and a graduate student in Computational Analysis and Public Policy at the University of Chicago. I use causal inference and machine learning to study regulated sectors: who owns water, power, transit and housing, how they are taxed and governed, and what that does to households.

Most of it starts with building data that did not exist in usable form. Police battalion boundaries that were never published, reconstructed from clustered incidents. A satellite detection threshold set at nearly twice its recommended value. Century-old insurance atlases. Twenty years of municipal records whose identifiers disagree between sources. The econometrics is the second half; making the data mean something is usually the first. I try to be equally clear about what a result shows and about how much it depends on choices I made along the way.

Data science and research intern at the World Bank's DECDI team, formerly DIME (Jun to Aug 2026), measuring how construction in Dakar responded to a new bus rapid transit corridor and working on Mumbai property tax records. Research assistant at the Mansueto Institute for Urban Innovation (Mar to Jun and Sep to Dec 2026), and co-author on a methods paper in preparation that reads century-old fire insurance atlases with a vision-language model and links them to the full-count US census, 1900 to 1940, by block. Teaching assistant for PPHA 30545, a graduate machine learning course at Harris, in Autumn 2026. Before that, two years at the Center for City Research at Insper in São Paulo on empirical urban and crime economics, mentoring students and teaching econometrics and GIS.

## What I work on

- **Causal inference.** Difference-in-differences, regression discontinuity, IV, staggered designs. First-author publication in *Utilities Policy*, paper on police body cameras under review, where I am second and corresponding author.
- **Machine learning.** Reproducible pipelines, leakage-free feature engineering, gradient boosting. Built a horizontal-equity audit across 1.1M NYC properties.
- **Remote sensing.** Difference-in-differences on 100 m satellite grids (Google Open Buildings, GHSL) to measure how construction responds to a new transit corridor.
- **Archival data.** Vision-language extraction that turns the index pages of century-old fire insurance atlases into analysis-ready records, validated against hand-labeled ground truth with precision and recall measured across competing prompts.
- **Policy and regulation.** Zoning, land use, property tax assessment, infrastructure policy. I read the rules alongside the data, because the rules usually explain what the data is doing.

## Selected Projects

| Project | Stack | What it does |
|---|---|---|
| [NYC Property Tax](https://github.com/Rodrigofch7/nyc_property_taxes_local) · [live](https://rodrigofch7.github.io/nyc-property-tax/) | Python · LightGBM · ETL | Tests whether New York's assessment roll satisfies horizontal equity, measuring each of 1.1M properties against a peer group rather than a citywide benchmark. Roughly 43% sit more than 15% from their peer-group median, on a peer definition and threshold we set ourselves. On a three-person course project, I designed the peer-group methodology, built the pipeline, and trained the models. |
| [Data Centers Next Door](https://github.com/Rodrigofch7/data-centers-urban-effects) · [live](https://rodrigofch7.github.io/data-centers/) | Python · geopandas · Spatial | Sets 45 permit-dated Chicago-area data centers against ZIP-level Zillow home values and Census measures of utility bills, density and poverty across 660 ZIPs in and around the metro area, examining what moved around each opening. Descriptive rather than causal. On a four-person course project, I did the scraping, geocoding, and dashboard. |
| [Water Privatization and Health](https://www.sciencedirect.com/science/article/abs/pii/S0957178725000189?via%3Dihub) | Panel Data · DiD | Asks whether Brazil's earlier water privatizations justified the 2020 sanitation law, comparing matched municipalities from 1998 to 2021. Significant reductions in under-five diarrheal morbidity, no effect on unrelated diseases, results varying across municipalities. Published in *Utilities Policy*, first author. |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/github-stats-dark.svg">
  <img src="assets/github-stats-light.svg" alt="GitHub activity: commits in the last 12 months and the language mix of my public repositories, updated daily" width="460">
</picture>

## background

🇧🇷 Brazilian &nbsp;·&nbsp; 📍 Chicago, IL &nbsp;·&nbsp; 🎓 UChicago MSCAPP

**Languages:** Portuguese (native) · English (fluent) · Spanish (professional working) · German (conversational)

[![Website](https://img.shields.io/badge/Website-rodrigofch7.github.io-B23A48?style=flat&logo=githubpages&logoColor=white)](https://rodrigofch7.github.io)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-connect-blue?style=flat&logo=linkedin)](https://www.linkedin.com/in/rodrigofrancac/)
[![Google Scholar](https://img.shields.io/badge/Google%20Scholar-publications-lightgrey?style=flat&logo=google-scholar)](https://scholar.google.com/citations?user=6D65dqUAAAAJ&hl=en)
