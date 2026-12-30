# Putting data science projects into production 👋🚀

<img height="30" width="30" src="https://cdn.simpleicons.org/python/00ccff99" alt="Python" /> <img height="30" width="30" src="https://cdn.simpleicons.org/git/00ccff99" alt="Git" /> <img height="30" width="30" src="https://cdn.simpleicons.org/docker/00ccff99" alt="Docker" /> <img height="30" width="30" src="https://cdn.simpleicons.org/kubernetes/00ccff99" alt="Kubernetes" /> <img height="30" width="30" src="https://cdn.simpleicons.org/mlflow/00ccff99" alt="MLflow" />

<a href="https://ensae-reproductibilite.github.io/website/en/"><img src="https://img.shields.io/badge/Course website-red?style=for-the-badge&logo=firefox&logoColor=white" alt="Link to the course website"/></a>
<a href="https://ensae-reproductibilite.github.io/website/"><img src="https://img.shields.io/badge/Version française-blue?style=for-the-badge&logo=firefox&logoColor=white" alt="Lien vers la version française du cours"/></a>
<a href="https://doi.org/10.5281/zenodo.17486259"><img src="https://zenodo.org/badge/465749512.svg" alt="DOI"></a>

[Romain Avouac](https://github.com/avouacr), [Lino Galiana](https://github.com/linogaliana)

Sources of the website and slides for _Mise en production de projets de data science_, a third-year course at [ENSAE](https://www.ensae.fr/courses/6052-mise-en-production-des-projets-de-data-science).

## The course

A model that works in a notebook is not yet a model other people can use. This course covers the practices and tools that bridge that gap: making a data science project readable, reproducible and portable, then deploying it and keeping it alive in production.

All the material is freely available in English and in [French](https://ensae-reproductibilite.github.io/website/).

### From a notebook to a live application

The [hands-on application](https://ensae-reproductibilite.github.io/website/en/chapters/application.html) runs through the whole course. Its goal is to predict housing prices per square metre in Paris and its inner suburbs, using French open data on property sales ([DVF](https://www.data.gouv.fr/datasets/demandes-de-valeurs-foncieres)). Here is where it leads:

<p align="center">
  <a href="https://ensae-reproductibilite.github.io/website/en/chapters/application.html"><img src="https://minio.lab.sspcloud.fr/lgaliana/public/app-dvf.gif" width="500" alt="Screen recording of the final application: zooming in on a map of Paris, selecting a property, then comparing the model's price estimate with the actual sale price" /></a>
</p>

_An interactive map of property sales, which compares the model's estimates with actual prices. [Try it live](https://ensae-reproductibilite.github.io/application-correction-admin/) (in French)._

The starting point is a single monolithic notebook. Step by step, it becomes:

1. a clean, modular project, packaged in a `Docker` image;
2. an API continuously deployed on `Kubernetes`;
3. an interactive map that calls this API;
4. a training pipeline tracked with `MLflow` and run at scale with `Argo Workflows`.

Checkpoints make it possible to join at any stage.

### Syllabus

**Fundamentals**

<table>
  <tr>
    <td width="25%" align="center" valign="top">
      <a href="https://ensae-reproductibilite.github.io/website/en/chapters/introduction.html"><img src="https://ensae-reproductibilite.github.io/website/static/common/babypython_compressed.jpg" width="180" alt="" /></a><br>
      <a href="https://ensae-reproductibilite.github.io/website/en/chapters/introduction.html"><b>Introduction</b></a><br>
      <sub>Why good practices and production matter</sub>
    </td>
    <td width="25%" align="center" valign="top">
      <a href="https://ensae-reproductibilite.github.io/website/en/chapters/linux101.html"><img src="https://ensae-reproductibilite.github.io/website/static/common/penguin2_compressed.jpg" width="180" alt="" /></a><br>
      <a href="https://ensae-reproductibilite.github.io/website/en/chapters/linux101.html"><b>Linux 101</b></a><br>
      <sub>Getting started with the terminal</sub>
    </td>
    <td width="25%" align="center" valign="top">
      <a href="https://ensae-reproductibilite.github.io/website/en/chapters/git.html"><img src="https://ensae-reproductibilite.github.io/website/static/common/snakedolls_compressed.jpg" width="180" alt="" /></a><br>
      <a href="https://ensae-reproductibilite.github.io/website/en/chapters/git.html"><b>Git</b></a><br>
      <sub>Version control and collaborative work</sub>
    </td>
  </tr>
</table>

**Good development practices**

<table>
  <tr>
    <td width="25%" align="center" valign="top">
      <a href="https://ensae-reproductibilite.github.io/website/en/chapters/code-quality.html"><img src="https://ensae-reproductibilite.github.io/website/static/common/snake_compressed.jpg" width="180" alt="" /></a><br>
      <a href="https://ensae-reproductibilite.github.io/website/en/chapters/code-quality.html"><b>Code quality</b></a><br>
      <sub>Readable and maintainable code</sub>
    </td>
    <td width="25%" align="center" valign="top">
      <a href="https://ensae-reproductibilite.github.io/website/en/chapters/architecture.html"><img src="https://ensae-reproductibilite.github.io/website/static/common/structure_compressed.jpg" width="180" alt="" /></a><br>
      <a href="https://ensae-reproductibilite.github.io/website/en/chapters/architecture.html"><b>Project architecture</b></a><br>
      <sub>Modular projects that can evolve</sub>
    </td>
    <td width="25%" align="center" valign="top">
      <a href="https://ensae-reproductibilite.github.io/website/en/chapters/big-data.html"><img src="https://ensae-reproductibilite.github.io/website/static/common/ikea_duckdb_serveur_compressed.jpg" width="180" alt="" /></a><br>
      <a href="https://ensae-reproductibilite.github.io/website/en/chapters/big-data.html"><b>Big data</b></a><br>
      <sub><code>Parquet</code>, <code>DuckDB</code>, <code>Polars</code></sub>
    </td>
    <td width="25%" align="center" valign="top">
      <a href="https://ensae-reproductibilite.github.io/website/en/chapters/portability.html"><img src="https://ensae-reproductibilite.github.io/website/static/common/box_compressed.jpg" width="180" alt="" /></a><br>
      <a href="https://ensae-reproductibilite.github.io/website/en/chapters/portability.html"><b>Portability</b></a><br>
      <sub>Virtual environments with <code>uv</code>, containers with <code>Docker</code></sub>
    </td>
  </tr>
</table>

_Work in progress: [Agentic coding 101](https://ensae-reproductibilite.github.io/website/en/chapters/agentic-coding.html)._

**Putting into production**

<table>
  <tr>
    <td width="25%" align="center" valign="top">
      <a href="https://ensae-reproductibilite.github.io/website/en/chapters/yaml101.html"><img src="https://ensae-reproductibilite.github.io/website/static/common/divinefile_compressed.jpg" width="180" alt="" /></a><br>
      <a href="https://ensae-reproductibilite.github.io/website/en/chapters/yaml101.html"><b>YAML 101</b></a><br>
      <sub>The format behind configuration files</sub>
    </td>
    <td width="25%" align="center" valign="top">
      <a href="https://ensae-reproductibilite.github.io/website/en/chapters/deployment.html"><img src="https://ensae-reproductibilite.github.io/website/static/deployment/whale.png" width="180" alt="" /></a><br>
      <a href="https://ensae-reproductibilite.github.io/website/en/chapters/deployment.html"><b>Deployment</b></a><br>
      <sub>CI/CD and types of deliverables</sub>
    </td>
    <td width="25%" align="center" valign="top">
      <a href="https://ensae-reproductibilite.github.io/website/en/chapters/mlops.html"><img src="https://ensae-reproductibilite.github.io/website/static/common/army_compressed.jpg" width="180" alt="" /></a><br>
      <a href="https://ensae-reproductibilite.github.io/website/en/chapters/mlops.html"><b>MLOps</b></a><br>
      <sub>Model life cycle with <code>MLflow</code></sub>
    </td>
    <td width="25%" align="center" valign="top">
      <a href="https://ensae-reproductibilite.github.io/website/en/chapters/application.html"><img src="https://ensae-reproductibilite.github.io/website/static/common/rocket_compressed.jpg" width="180" alt="" /></a><br>
      <a href="https://ensae-reproductibilite.github.io/website/en/chapters/application.html"><b>Hands-on application</b></a><br>
      <sub>From notebook to production</sub>
    </td>
  </tr>
</table>

### Student projects

Assessment is based on a group project and an individual code review ([details](https://ensae-reproductibilite.github.io/website/en/chapters/evaluation.html)). The [gallery](https://ensae-reproductibilite.github.io/website/en/chapters/galerie.html) showcases projects from previous years.

## Working on this repository

The website and the slides are built with [Quarto](https://quarto.org/). `Python` dependencies are managed with [`uv`](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/ensae-reproductibilite/website.git
cd website
uv sync
uv run quarto preview --profile fr   # or --profile en
```

Each language is a Quarto profile, and French is the default. Every push to `main` rebuilds both versions and publishes them to GitHub Pages.

| Path | Content |
|---|---|
| [`chapters/`](chapters/) | Course chapters |
| [`chapters/applications/`](chapters/applications/) | Instructions for each step of the hands-on application |
| [`slides/`](slides/) | Lecture slides, in [English](https://ensae-reproductibilite.github.io/website/en/slides/) and [French](https://ensae-reproductibilite.github.io/website/slides/) |
| [`static/`](static/), [`drawio/`](drawio/) | Images and diagrams |
| [`_quarto.yml`](_quarto.yml), [`_quarto-fr.yml`](_quarto-fr.yml), [`_quarto-en.yml`](_quarto-en.yml) | Shared and language-specific configuration |

## Related repositories

| Repository | Content |
|---|---|
| [`application`](https://github.com/ensae-reproductibilite/application) | Starting point of the hands-on application, with one tag per step |
| [`application-deployment`](https://github.com/ensae-reproductibilite/application-deployment) | GitOps repository of the application: `Kubernetes` manifests for the deployment steps |

## Contributing and licence

Issues and pull requests are welcome, from typo fixes to suggestions for new content.

The material is distributed under the [CC BY-NC 4.0](LICENSE) licence. To cite the course, use its [DOI](https://doi.org/10.5281/zenodo.17486259).
