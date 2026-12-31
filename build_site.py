#!/usr/bin/env python3
"""Builds the static pages of the site from the content below.

Edit a page's content here and run   python3 build_site.py
Every page gets the same header, navigation and footer.
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
UPDATED = "December 2026"

NAV = [
    ("index.html", "Home"),
    ("research.html", "Research"),
    ("aplot.html", "APlot"),
    ("photography.html", "Photography"),
    ("faith.html", "Faith"),
    ("awards.html", "Awards"),
]
# pages that belong under a navigation entry
SECTION = {"covid19.html": "research.html", "co2-emission.html": "research.html",
           "scattering-loss.html": "research.html", "raman-amplification.html": "research.html"}

ICON = {
    "github": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 .5a11.5 11.5 0 0 0-3.64 22.41c.58.1.79-.25.79-.56v-2c-3.2.7-3.88-1.37-3.88-1.37-.52-1.33-1.28-1.69-1.28-1.69-1.05-.72.08-.7.08-.7 1.16.08 1.77 1.19 1.77 1.19 1.03 1.77 2.7 1.26 3.36.96.1-.75.4-1.26.73-1.55-2.55-.29-5.24-1.28-5.24-5.68 0-1.25.45-2.28 1.18-3.08-.12-.29-.51-1.46.11-3.04 0 0 .97-.31 3.17 1.18a11 11 0 0 1 5.77 0c2.2-1.49 3.17-1.18 3.17-1.18.62 1.58.23 2.75.11 3.04.74.8 1.18 1.83 1.18 3.08 0 4.41-2.69 5.38-5.25 5.67.41.36.78 1.06.78 2.14v3.17c0 .31.21.67.8.56A11.5 11.5 0 0 0 12 .5z"/></svg>',
    "down": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12m0 0-5-5m5 5 5-5M4 20h16"/></svg>',
    "out": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/></svg>',
    "doc": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3H6a1 1 0 0 0-1 1v16a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1V8z"/><path d="M14 3v5h5M8 13h8M8 17h6"/></svg>',
}

LINKS = {
    "orcid": "https://orcid.org/0000-0002-8675-2005",
    "scholar": "https://scholar.google.hu/citations?user=AQVoq_oAAAAJ&hl=en",
    "github": "https://github.com/varallyay",
    "aplot_gh": "https://github.com/varallyay/APlot",
    "aplot_rel": "https://github.com/varallyay/APlot/releases/latest",
    "aplot_doi": "https://doi.org/10.5281/zenodo.24778936",
    "fsp_gh": "https://github.com/varallyay/fsp_viewer",
    "fsp_doi": "https://doi.org/10.5281/zenodo.24780506",
    "px500": "https://500px.com/zvarallyay",
    "thesis": "https://drive.google.com/file/d/0Bwkg2_-m3ugcRkFyR2pzVnMtY00/view?usp=sharing",
}
CONTACT = 'zoltan.varallyay&#8203;@gmail.com'


def page(fname, title, desc, body, search, scripts=""):
    current = SECTION.get(fname, fname)
    nav = "".join(
        f'<a href="{h}"{" aria-current=page" if h == current else ""}>{t}</a>' for h, t in NAV)
    foot_nav = "".join(f'<a href="{h}">{t}</a>' for h, t in NAV)
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="{search}">
<meta name="description" content="{desc}">
<link rel="icon" href="img/aplot/icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,400..800&family=JetBrains+Mono:wght@400;600&display=swap">
<link rel="stylesheet" href="css/site.css">
</head>
<body>
<header class="top"><div class="wrap">
<a class="brand" href="index.html">Zoltán Várallyay<span>.</span></a>
<nav class="nav" aria-label="Main">{nav}</nav>
</div></header>
<main>
{body}
</main>
<footer class="foot band"><div class="wrap">
<div>© 2026 Zoltán Várallyay · Contact: {CONTACT} · Last updated {UPDATED}</div>
<nav aria-label="Footer">{foot_nav}<a href="{LINKS['orcid']}">ORCID</a><a href="{LINKS['github']}">GitHub</a></nav>
</div></footer>
{scripts}
</body>
</html>
"""
    (HERE / fname).write_text(html, encoding="utf-8")
    print("wrote", fname)


def title_band(h1, sub, crumb=None):
    c = f'<div class="crumb"><a href="{crumb[0]}">{crumb[1]}</a> / {h1}</div>' if crumb else ""
    return f'<section class="ptitle band"><div class="wrap">{c}<h1>{h1}</h1><p>{sub}</p></div></section>'


def btn(href, label, icon=None, solid=False):
    i = ICON.get(icon, "") if icon else ""
    return f'<a class="btn{" solid" if solid else ""}" href="{href}">{i}{label}</a>'


# ---------------------------------------------------------------- HOME
RESEARCH_CARDS = [
    ("covid19.html", "Epidemic modelling, 2020", "COVID-19 outcome predictions",
     "One paper and five technical reports fitting the cumulative number of infections country by country, with the MATLAB code and every fit."),
    ("co2-emission.html", "Energy, 2022", "Carbon intensity of global electricity",
     "A preprint on the full carbon intensity of the world's electricity production, with the MATLAB code and the reviewer reports."),
    ("scattering-loss.html", "Fiber optics, OECC 2024", "Rigorous scattering loss",
     "MATLAB code for the rigorous scattering loss calculation of anti-resonant hollow-core fibers."),
    ("raman-amplification.html", "Optical amplifiers, Europhoton 2026", "Raman amplification",
     "The exact pump parameters behind the arbitrary-shaped Raman gain profiles shown at Europhoton 2026."),
]


def cards(items):
    return "".join(
        f'<a class="card" href="{h}"><span class="tag">{t}</span><h3>{n}</h3><p>{d}</p><span class="more">Open →</span></a>'
        for h, t, n, d in items)


home = f"""
<section class="hero band deep"><div class="wrap">
  <div>
    <h1>Zoltán Várallyay, PhD</h1>
    <p class="lead">Physicist and research scientist in nonlinear fiber optics, laser science and computational photonics, and author of the open-source plotting program APlot.</p>
    <ul class="role">
      <li>Senior research scientist, Furukawa Electric Co., Ltd., Japan</li>
      <li>Simulation group manager, Furukawa Electric Institute of Technology, Budapest</li>
      <li>Scientific advisor, ELI ALPS, Szeged</li>
    </ul>
    <div class="btns">
      {btn("research.html", "Research", solid=True)}
      {btn("aplot.html", "APlot software")}
      {btn(LINKS["orcid"], "ORCID", "out")}
      {btn(LINKS["scholar"], "Google Scholar", "out")}
    </div>
  </div>
  <figure>
    <img src="img/site/portrait.webp" width="900" height="1085" alt="Zoltán Várallyay at the rim of the Grand Canyon, with the Colorado River far below">
    <figcaption>Grand Canyon, 2022</figcaption>
  </figure>
</div></section>

<section class="band"><div class="wrap split">
  <div>
    <span class="tag">New · open-source software</span>
    <h2>APlot: publication-ready graphs by default</h2>
    <p>A desktop data visualizer for Windows, macOS and Linux. Type or import data into a spreadsheet, click any part of the graph to change it, and export figures that are ready for print, or the Python code that draws them again.</p>
    <div class="btns">{btn("aplot.html", "About APlot", solid=True)}{btn(LINKS["aplot_gh"], "GitHub", "github")}</div>
  </div>
  <a href="aplot.html"><img class="shot" src="img/aplot/aplot-macos.webp" width="2000" height="1299" alt="APlot on macOS: a spreadsheet of a measured spectrum beside two graph windows, a spectrum with its phase and a colour map of a d-scan trace"></a>
</div></section>

<section class="band alt"><div class="wrap">
  <h2>Research</h2>
  <p>I have a PhD in nonlinear fiber optics (2007). My interests are experimental and computational photonics, laser science, fiber optics and fiber lasers, integrated photonics, complex physics and scientific software. Code and data that accompany my work are shared here.</p>
  <div class="grid" style="margin-top:24px">{cards(RESEARCH_CARDS)}</div>
  <p style="margin-top:24px"><a href="research.html">Publications, PhD thesis and profiles →</a></p>
</div></section>

<section class="band"><div class="wrap">
  <h2>Beyond the lab</h2>
  <div class="grid">
    <a class="card" href="photography.html" style="padding:0;overflow:hidden"><img src="img/site/photo-grand-canyon-tree.webp" width="1800" height="1202" alt="A weathered dead tree on the rim of the Grand Canyon" style="aspect-ratio:3/2;object-fit:cover"><div style="padding:18px 22px 20px"><h3>Photography</h3><p>Landscapes from the Grand Canyon, San Francisco and Yosemite.</p></div></a>
    <a class="card" href="faith.html" style="padding:0;overflow:hidden"><img src="img/site/rorate.webp" width="1800" height="649" alt="Candles lining the aisle of a church before a rorate Mass" style="aspect-ratio:3/2;object-fit:cover"><div style="padding:18px 22px 20px"><h3>Faith</h3><p>A searchable index of “A hit kapuja” and the short book “Isten útjai” (in Hungarian).</p></div></a>
    <a class="card" href="awards.html" style="padding:0;overflow:hidden"><img src="img/site/cto-award.webp" width="799" height="1148" alt="Award certificate from Furukawa Electric" style="aspect-ratio:3/2;object-fit:cover;object-position:top"><div style="padding:18px 22px 20px"><h3>Awards</h3><p>CTO award, 1st grade, for micro-bending loss simulation in optical fiber design.</p></div></a>
  </div>
  <p class="muted" style="margin-top:20px">Hobbies: photography and triathlon.</p>
</div></section>
"""
page("index.html", "Zoltán Várallyay",
     "Zoltán Várallyay, PhD: physicist and research scientist in nonlinear fiber optics, laser science and computational photonics; author of APlot.",
     home,
     "Personal homepage of a physicist and research scientist in fiber optics and laser science. Visitors read a short profile, browse research materials and code, and find an open-source plotting program. Deep blue header with a portrait photo, white sections with cards.")

# ---------------------------------------------------------------- RESEARCH
research = title_band("Research", "Experimental and computational photonics, laser science, fiber optics and fiber lasers, integrated photonics and scientific software.") + f"""
<section class="band"><div class="wrap">
  <div class="grid two">
    <div>
      <h2>Publications</h2>
      <p>My complete publication list, with citations, is kept up to date on Google Scholar; my ORCID record lists my publications and affiliations.</p>
      <ul class="list">
        <li><a href="{LINKS['scholar']}">Google Scholar profile</a><span class="d">publications and citations</span></li>
        <li><a href="{LINKS['orcid']}">ORCID 0000-0002-8675-2005</a><span class="d">researcher ID</span></li>
        <li><a href="{LINKS['github']}">github.com/varallyay</a><span class="d">software</span></li>
      </ul>
    </div>
    <div>
      <h2>PhD thesis</h2>
      <p>PhD in nonlinear fiber optics and ultrashort pulse compression, Budapest University of Technology and Economics, 2007.</p>
      <div class="btns">{btn(LINKS['thesis'], "Dissertation (PDF)", "doc", solid=True)}</div>
    </div>
  </div>
</div></section>

<section class="band alt"><div class="wrap">
  <h2>Research materials</h2>
  <p>Code, data and supplementary material for published and unpublished work.</p>
  <div class="grid" style="margin-top:24px">{cards(RESEARCH_CARDS)}</div>
</div></section>

<section class="band"><div class="wrap">
  <h2>Software</h2>
  <div class="grid two">
    <a class="card" href="aplot.html"><span class="tag">GPL-3.0 · Windows, macOS, Linux</span><h3>APlot – Data Visualizer</h3><p>An intuitive, open-source desktop visualizer for publication-ready scientific graphs, built on matplotlib.</p><span class="more">Open →</span></a>
    <a class="card" href="{LINKS['fsp_gh']}"><span class="tag">Open source · Zenodo DOI 10.5281/zenodo.24780506</span><h3>FSP Viewer</h3><p>Reads the stored results of Ansys Lumerical FDTD project files (.fsp), even on a Mac, so spectra, S-parameters, mode profiles and field maps can be viewed and exported without the simulation software.</p><span class="more">GitHub ↗</span></a>
  </div>
</div></section>
"""
page("research.html", "Research", "Research of Zoltán Várallyay: publications, PhD thesis, research materials and software.", research,
     "Research overview page of a physicist: links to a publication list, ORCID and PhD thesis, cards for research materials such as code and datasets, and scientific software. Deep blue title band with white and light grey sections.")

# ---------------------------------------------------------------- COVID-19
RG = "https://www.researchgate.net/publication/"
covid_pubs = [
    ("https://arxiv.org/abs/2003.14160", "Paper on arXiv: 2003.14160", ""),
    (RG + "340491814_Country_by_country_updates_on_COVID-19_outcome_predictions", "Country by country updates on COVID-19 outcome predictions", "ResearchGate"),
    (RG + "340661598_Updates_on_COVID-19_pandemic_outcome_predictions_on_15_th_April_2020", "Updates on COVID-19 pandemic outcome predictions on 15th April 2020", "ResearchGate"),
    (RG + "340935730_Country_by_country_updates_on_COVID-19_pandemic_outcome_predictions_on_26th_April_2020", "Country by country updates on COVID-19 pandemic outcome predictions on 26th April 2020", "ResearchGate"),
    (RG + "341194355_Country_by_country_updates_on_COVID-19_pandemic_outcome_predictions_on_6th_of_May_2020", "Country by country updates on COVID-19 pandemic outcome predictions on 6th of May 2020", "ResearchGate"),
    (RG + "342396683_Country_by_country_updates_on_COVID-19_pandemic_outcome_predictions_on_20th_of_Jun_2020", "Country by country updates on COVID-19 pandemic outcome predictions on 20th of June 2020", "ResearchGate"),
]
covid_supp = [
    ("https://drive.google.com/open?id=1nNV6LTUN4NgA58rQtZ8XUqo2eSivTh3g", "MATLAB code", "runs the fitting for all countries (input: an xls file with the data; output: fitting results in a txt and/or ppt file). The zip file contains a README with the details."),
    ("https://drive.google.com/open?id=1dZ0q75T7JwZCJ3PWDA33cTEqIIK5o7RC", "Fitted graphs, 4 April 2020", "all countries in PDF: simplex fitting results with the data available on 4 April 2020."),
    ("https://drive.google.com/open?id=1Tx8Ldr4soY5wcqxF8uX5dVdK-1nWof6L", "Fitted graphs, 15 April 2020", "all the fittings on 15 April 2020."),
    ("https://drive.google.com/open?id=1Z_9nqPfz8WtF3xdBSa-XTs2gn6kKNHlW", "Fitted graphs, 26 April 2020", "all the Nelder–Mead simplex fittings on 26 April 2020."),
    ("https://drive.google.com/file/d/1CXhS2Mzgzw8sA6uNoYOdV8yB2z3ZctqF/view?usp=sharing", "Fitted graphs, 20 June 2020", "all the Nelder–Mead simplex fittings on 20 June 2020."),
]
covid = title_band("COVID-19", "Data analysis of the COVID-19 pandemic: outcome predictions fitted country by country. Updated 18 August 2020.", ("research.html", "Research")) + f"""
<section class="band"><div class="wrap prose">
  <div class="note"><p>We are currently working on a paper to determine the number of superspreaders from the available Cumulative Number of Total Infections (CNTI) data. Supplementary materials to reproduce the results will be available here.</p></div>
  <h2>Publications</h2>
  <p>We published six papers on data analysis related to the COVID-19 pandemic: one paper and five technical reports on ResearchGate.</p>
  <ul class="list">{''.join(f'<li><a href="{h}">{t}</a><span class="d">{d}</span></li>' for h, t, d in covid_pubs)}</ul>
  <h2>Supplementary materials</h2>
  <ul class="list">{''.join(f'<li><span><a href="{h}">{t}</a> – {d}</span></li>' for h, t, d in covid_supp)}</ul>
  <h2>Related papers by others</h2>
  <ul class="list">
    <li><a href="https://www.medrxiv.org/content/10.1101/2020.03.24.20042937v1">medRxiv 10.1101/2020.03.24.20042937</a></li>
    <li><a href="https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6466186/">PubMed Central PMC6466186</a></li>
  </ul>
  <p style="margin-top:1.5em">Questions about this research: {CONTACT}</p>
</div></section>
"""
page("covid19.html", "COVID-19 outcome predictions", "COVID-19 outcome predictions: publications, MATLAB code and fitted graphs for all countries.", covid,
     "Research materials page on COVID-19 pandemic data analysis: a list of a paper and technical reports, downloadable fitting code and PDF documents of fitted curves. Clean list layout under a deep blue title band.")

# ---------------------------------------------------------------- CO2
rev2 = [
    "In this study, predictions for the years from 2022 to 2025 is presented by extrapolating the corresponding parameter sets to this period of time. Energy policies will affect the structures of power production and power consumption, the author is suggested to consider the dynamic impacts of national policies in predicting the future global carbon intensity, in order to make the prediction results more accurate.",
    "In the research of carbon intensity of the global electricity production, the author is suggested to consider the impact of the interaction between the power system and other energy sectors, such as electricity-heat and electricity-hydrogen system.",
    "Many countries have published that renewable energy power generation systems must be equipped with energy storage facilities, but it may not be considered in this study. Can the author further explain whether the energy storage system will affect the assessment of carbon intensity?",
    "The Abstract section is not properly representative of the entire paper. Please make sure that your abstract is properly structured and proof-read concerning English spelling and grammar.",
    "The purpose and intended application of the research must be clarified in the paper as it is not clear in the current version of the paper. The Introduction section should make a critical analysis for more literature reviews, to highlight the significant contribution of this research to the carbon intensity field.",
    "I believe a high-level flowchart can help better understating the proposed method and the sequence of steps which have been taken.",
]
rev3 = [
    "Is there any reference source for the phrase “The final GHG emission value of LCA students are strongly dependent on the used GHG value of electricity. A trusted value for the total carbon intensity of electricity generation is a key for LCA students.”.",
    "The introduction section can briefly explain the LCA method.",
    "For each item in the LCA list in the method section of Section 2, a diagram can be added to illustrate the logic between each item. More clearly express the main method flow of the whole article.",
    "Section 3.2 refers to the generation capacity and proportion of solar and wind energy in 2019, 2020 and 2021, and lacks more realistic background explanation.",
    "As for the differences between FCI and ACI in the conclusion, there is not much connection with the results and discussion.",
    "There are some grammatical errors that need to be improved.",
    "The contribution of this study is not so clear.",
]
co2 = title_band("Carbon intensity of global electricity", "Electricity generation and its impact on the environment. Updated 31 October 2022.", ("research.html", "Research")) + f"""
<section class="band"><div class="wrap prose">
  <p>I submitted a manuscript on the full carbon intensity of the global electricity production to <i>Applied Energy</i>, but it was not accepted for publication (see the reviewer reports below). My duties as a group leader have left no time to revise it, so I have made the manuscript available as a preprint.</p>
  <div class="btns" style="margin-bottom:1.5em">
    {btn("http://dx.doi.org/10.13140/RG.2.2.27849.42082", "Read the preprint", "doc", solid=True)}
    {btn("https://drive.google.com/file/d/1vCdcl1h-tNRQvPM_IhoucSDYj6u6iax6/view?usp=share_link", "MATLAB code (zip)", "down")}
  </div>
  <p class="muted">The zip file contains a .m file and four xlsx files with the time-dependent parameters.</p>
  <h2>How to cite</h2>
  <p>Please consider the reviewer reports below first. If you cite this research:</p>
  <div class="note"><p>Zoltán Várallyay, “Carbon Intensity of the Global Electricity Production,” preprint on ResearchGate (2022), DOI: <a href="http://dx.doi.org/10.13140/RG.2.2.27849.42082">10.13140/RG.2.2.27849.42082</a></p></div>
  <h2>Reviewer reports</h2>
  <h3>Reviewer #2</h3>
  <blockquote><p>This manuscript evaluates the full carbon intensity of the global electricity production, it has met the requirements of the paper, but the considerations of the article are incomplete. The specific comments are as follows:</p>
  <ol class="rev">{''.join(f'<li>{x}</li>' for x in rev2)}</ol></blockquote>
  <h3>Reviewer #3</h3>
  <blockquote><p>The study used a well-to-wheel approach, the FCI of electricity generation is evaluated as a global average in this paper the first time. The parameter sets of calorific value, carbon content of fossil fuels and efficiency of corresponding types of power plants were reviewed. This paper reviews the latest results of life cycle assessment (LCA) research and applies them to this analysis, including nuclear and renewable energy, as well as geothermal, marine power and waste incineration and other rare forms of energy power generation. But some concerns are given here.</p>
  <ol class="rev">{''.join(f'<li>{x}</li>' for x in rev3)}</ol></blockquote>
  <p style="margin-top:1.5em">Questions about this research: {CONTACT}</p>
</div></section>
"""
page("co2-emission.html", "Carbon intensity of electricity", "Carbon intensity of the global electricity production: preprint, MATLAB code and reviewer reports.", co2,
     "Research page on the carbon intensity of global electricity generation: a preprint link, downloadable calculation code, a citation and the anonymous reviewer reports quoted in full. Text page under a deep blue title band.")

# ---------------------------------------------------------------- Scattering loss
scat = title_band("Rigorous scattering loss calculation", "MATLAB code for the scattering loss of anti-resonant fibers. Updated 12 July 2024.", ("research.html", "Research")) + f"""
<section class="band"><div class="wrap prose">
  <p>The MATLAB code that calculates the rigorous scattering loss can be downloaded below; a readme.txt in the zip file explains its use.</p>
  <div class="btns" style="margin-bottom:1.5em">{btn("https://drive.google.com/file/d/1hC0ScK3zWPhKiuMspP53jKz-ZZ2SCJDE/view?usp=sharing", "OECC2024.zip", "down", solid=True)}</div>
  <h2>How to cite</h2>
  <p>If you use this code in your research, please refer to:</p>
  <div class="note"><p>B. Várady <i>et al.</i>, “Comparative analysis of rigorous and simplified scattering loss in anti-resonant fibers,” OECC 2024, paper WeA3.3.</p></div>
  <p>Questions: balint.varady at furukawaelectric.com</p>
</div></section>
"""
page("scattering-loss.html", "Rigorous scattering loss", "MATLAB code for the rigorous scattering loss calculation in anti-resonant fibers (OECC 2024).", scat,
     "Short research materials page offering a download of fiber-optics simulation code, with the conference paper to cite and a contact for questions. Deep blue title band and a single text column.")

# ---------------------------------------------------------------- Raman
raman = title_band("Raman amplification", "Pump parameters for the arbitrary-shaped Raman gain profiles of Europhoton 2026, Arcachon, France.", ("research.html", "Research")) + f"""
<section class="band"><div class="wrap prose">
  <p>This page publishes the exact pump parameters of the results presented at the Europhoton 2026 conference in Arcachon, France.</p>
  <div class="stats" style="margin:8px 0 28px">
    <div><b>5</b><span>coherent pumps (cPumps)</span></div>
    <div><b>4</b><span>incoherent pumps (iPumps)</span></div>
    <div><b style="color:var(--accent)">3</b><span>pumps optimized per profile</span></div>
  </div>
  <p>Four cPumps and two iPumps are not optimized: they have the same parameters in every setup. Only the remaining one cPump and two iPumps are optimized by the algorithm to reproduce the different gain tilt profiles.</p>
  <p>The parameters of every setting are in this spreadsheet:</p>
  <div class="btns">{btn("https://docs.google.com/spreadsheets/d/1RGzvwaz2QUrTlSwb6_yarwwVAeeuMHmzPhMtaK6czRQ/edit?usp=sharing", "Arbitrary shaped gain profiles (list of pump parameters)", "out", solid=True)}</div>
</div></section>
"""
page("raman-amplification.html", "Raman amplification", "Pump parameters of arbitrary-shaped Raman gain profiles presented at Europhoton 2026.", raman,
     "Research materials page for a Raman amplifier study: a short explanation of the pump configuration with three large key figures, and a link to a spreadsheet of pump parameters. Deep blue title band, white body.")

# ---------------------------------------------------------------- APlot
FEATURES = [
    ("A spreadsheet that plots", "Multi-sheet tables with Excel-style formulas (relative and absolute references, logical, statistical and math functions), a fill handle, Column Math, sorting that rewrites dependent formulas, and full undo."),
    ("Axis switches above the columns", "Two check boxes per column send a series to the left or right Y axis, or the X scale to the bottom or top edge. A double-Y graph takes one click and no dialog."),
    ("Click to edit, on a real page", "Diagrams sit on a page of fixed physical size, so what you export is what you designed. One click selects, a double click opens the properties of any title, axis, legend, curve, shape or arrow."),
    ("Print-ready defaults", "Axes that begin and end on labeled ticks, minor ticks, 12 pt type, an open 1.8 pt frame, and a distinct marker for every curve, so series stay apart in grayscale."),
    ("Minor ticks on 3D axes", "Shortened minor ticks on three-dimensional plots, with grid lines at the major ticks only, which plain matplotlib cannot draw."),
    ("From the mouse to code", "A Python API and a command-line template mode turn any hand-styled graph into a batch template; every figure exports as an APlot script or a stand-alone matplotlib script."),
    ("Fits and plot styles", "Twenty-four plot styles from lines and error bars to colour surfaces, contours and 3D, 21 colour maps, LaTeX-style math in every text, and regression with eight models."),
    ("Open file format", "Projects are .aplt files: ZIP containers with human-readable JSON, a PNG thumbnail and a vector PDF preview that the Finder and Linux file managers show."),
    ("Installers and updates", "Self-contained packages for Windows, macOS and Linux, built and tested for every release, and a built-in updater that verifies every download."),
]
PACKAGES = [
    ("Windows", "APlot-&lt;version&gt;-Windows.msi", "installs for the current user, no administrator needed"),
    ("Windows", "APlot-&lt;version&gt;-Windows-portable.zip", "nothing installed: unpack anywhere and start"),
    ("macOS", "APlot-&lt;version&gt;-macOS-arm64.dmg / -x86_64.dmg", "Apple Silicon or Intel"),
    ("Linux", "aplot_&lt;version&gt;_amd64.deb", "Debian 12, Ubuntu 22.04, Mint 21 and newer"),
    ("Linux", "aplot-&lt;version&gt;-1.x86_64.rpm", "Fedora, openSUSE, RHEL 10 and similar"),
]
API = '''import pandas as pd
import aplot

table = pd.read_csv("spectrum4.txt", sep="\\t", decimal=",")
table = table[["Wavelength[nm]", "Intensity[normalized]", "Ret_Intensity[normalized]"]]
graph = aplot.Graph(table, style="line")     # one diagram, built-in defaults
d = graph.diagram()
d.axis("x", label="Wavelength [nm]", range=(600, 1400), step=200, minor=1)
d.axis("y", label="Normalized spectral intensity", scale="log10", range=(1e-3, 1))
d.curve("Intensity[normalized]", label="Measured")
d.curve("Ret_Intensity[normalized]", label="Retrieved", linestyle="--")
d.legend(position="lower left")
graph.save("spectrum4.aplt")                 # opens in APlot as it was made
graph.export("spectrum4.pdf")                # PDF, PNG, SVG... by extension'''
BATCH = '''graph = aplot.Graph.open("template_sp.aplt")
for path in sorted(glob("batch_data/spectrum*.txt")):
    graph.set_data(read_spectrum(path))
    graph.export(path.replace(".txt", ".pdf"))'''
BIBTEX = '''@software{varallyay_aplot_2026,
  author    = {V\\'{a}rallyay, Zolt\\'{a}n},
  title     = {{APlot -- Data Visualizer}},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.24778936},
  url       = {https://github.com/varallyay/APlot}
}'''


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def codebox(code, label):
    return f'<div class="codebox"><button class="copy" type="button" aria-label="Copy {label}">Copy</button><pre><code>{esc(code)}</code></pre></div>'


aplot = f"""
<section class="hero band deep"><div class="wrap">
  <div>
    <div style="display:flex;align-items:center;gap:16px;margin-bottom:18px"><img src="img/aplot/icon.png" width="72" height="72" alt="APlot icon: two broadened optical spectra" style="border-radius:16px;background:#fff;padding:6px"><span class="muted" style="font-size:15px">Version 1.16.2 · 31 December 2026 · GPL-3.0</span></div>
    <h1>APlot</h1>
    <p class="lead">An intuitive, open-source desktop visualizer for publication-ready scientific graphs. A spreadsheet and a click-to-edit page on top of matplotlib, for Windows, macOS and Linux.</p>
    <div class="btns" style="margin-top:22px">
      {btn(LINKS["aplot_rel"], "Download", "down", solid=True)}
      {btn(LINKS["aplot_gh"], "Source on GitHub", "github")}
      {btn(LINKS["aplot_doi"], "DOI 10.5281/zenodo.24778936", "out")}
    </div>
  </div>
  <figure>
    <img src="img/aplot/aplot-session-macos.webp" width="2000" height="1125" alt="An APlot 1.16.2 session on macOS: the spreadsheet with axis switches above every column, three graph windows showing a damped oscillation, a fit with error bars and a shaded band, and a streamplot with a colour bar, and the About APlot window">
    <figcaption>APlot 1.16.2 on macOS: the spreadsheet (top left) and three graphs of one project: a damped oscillation, measurements with error bars and fitted curves, and a streamplot with a colour bar.</figcaption>
  </figure>
</div></section>

<nav class="scroll" aria-label="On this page" style="border-bottom:1px solid var(--line);padding:6px max(5vw,16px)"><div class="wrap" style="display:flex;gap:4px;white-space:nowrap">
  <a class="btn" style="border:0" href="#overview">Overview</a><a class="btn" style="border:0" href="#features">Features</a><a class="btn" style="border:0" href="#screens">Screenshots</a><a class="btn" style="border:0" href="#defaults">Defaults</a><a class="btn" style="border:0" href="#batch">Scripting</a><a class="btn" style="border:0" href="#install">Install</a><a class="btn" style="border:0" href="#cite">Cite</a>
</div></nav>

<section class="band" id="overview"><div class="wrap split" style="align-items:start">
  <div>
    <h2>One program for the polished figure and the reproducible one</h2>
    <p>Scientific figures are usually made either in point-and-click programs, whose polished graphs are hard to reproduce, or with plotting scripts, whose defaults favor on-screen exploration and need repeated edit–run cycles. APlot unites both.</p>
    <p>A multi-sheet spreadsheet with Excel-style formulas and per-column axis switches feeds a fixed-size, click-to-edit page with print-ready defaults. A Python API and a command-line template mode turn any hand-styled graph into a batch template, and every figure can be exported as reproducible Python code.</p>
    <p>APlot builds on the scientific Python stack, with matplotlib for rendering, NumPy, pandas and tkinter, and the whole application is one human-readable Python file that runs wherever Python 3.10+ does, with no build step.</p>
  </div>
  <div class="stats">
    <div><b>24</b><span>plot styles, 2D and 3D</span></div>
    <div><b>21</b><span>colour maps, log scales</span></div>
    <div><b>8</b><span>regression models</span></div>
    <div><b style="color:var(--accent)">3</b><span>platforms: Windows, macOS, Linux</span></div>
  </div>
</div></section>

<section class="band alt" id="features"><div class="wrap">
  <h2>What it does</h2>
  <figure style="margin-top:24px"><img class="shot" src="img/aplot/aplot-colour-palette.webp" width="2000" height="1211" alt="An APlot 1.16.0 session on macOS: the spreadsheet with axis switches above every column, three graph windows, and the right-click menu of a graph open at Apply colour palette with eight palettes" loading="lazy"><figcaption>The right-click menu of a graph applies a colour palette to all its curves, here the colorblind-safe Okabe-Ito (APlot 1.16.0 on macOS).</figcaption></figure>
  <div class="grid three" style="margin-top:24px">{''.join(f'<div class="card"><h3>{t}</h3><p>{d}</p></div>' for t, d in FEATURES)}</div>

  <h2 id="screens" style="margin-top:72px">A closer look</h2>
  <div class="split" style="margin-top:24px">
    <figure><img class="shot" src="img/aplot/aplot-plot-menu.webp" width="1273" height="1510" alt="The Plot drop-down menu of APlot listing 24 plot types with icons, with Violin Plot highlighted and a tooltip showing the columns it needs and a small example table" loading="lazy"></figure>
    <div>
      <h3 style="font-size:24px">Every plot type in one menu</h3>
      <p>The <em>Plot</em> button drops down all 24 plot types: lines and scatter, bars, error bars, histograms, box and violin plots, contours, colour surfaces, streamplots, 3D and pie charts.</p>
      <p>Rest the pointer on a type and a tooltip explains which columns it needs, with a small example table. Here the violin plot takes one column of raw values per sample and no X column.</p>
    </div>
  </div>
  <div class="split" style="margin-top:56px">
    <div>
      <h3 style="font-size:24px">All windows within reach</h3>
      <p>The <em>Window</em> menu lists the spreadsheet and every diagram of the project, and you can open it at any time. Closing a diagram does not delete it: it stays in the list, and choosing it opens it again.</p>
      <p><em>Open All Closed Diagrams</em> brings them all back at once, and <kbd>F6</kbd> switches between the open windows.</p>
    </div>
    <figure><img class="shot" src="img/aplot/aplot-window-menu.webp" width="1323" height="706" alt="The Window menu of APlot: the spreadsheet, five closed diagrams that can be opened again, and the highlighted command Open All Closed Diagrams" loading="lazy"></figure>
  </div>
  <div class="split" style="margin-top:56px">
    <figure><img class="shot" src="img/aplot/aplot-origin-import.webp" width="2000" height="1499" alt="A ten-year-old OriginLab project imported into APlot: the sheet of dates and serial numbers, tabs with the linear fits, and the graph of Nikon F100 serial numbers over the years with a fitted line" loading="lazy"></figure>
    <div>
      <h3 style="font-size:24px">Old Origin projects open again</h3>
      <p>This OriginLab project file (<code>.opj</code>) was created ten years ago. APlot imported its tables as sheets, including the results of the linear fits, and its graph as a diagram that can be edited like any other.</p>
      <p>Use <em>File › Import other projects</em>, or drop the file onto the window. The newer <code>.opju</code> format and GraphPad Prism files are read too.</p>
    </div>
  </div>
</div></section>

<section class="band" id="defaults"><div class="wrap">
  <h2>Publication-ready by default</h2>
  <p>The same measured data, drawn essentially unstyled by matplotlib and by APlot. APlot widens each axis to the next labeled tick, draws minor ticks, an open heavier frame and larger type, and gives every curve its own marker, so the figure survives reduction to a journal column and grayscale print.</p>
  <div class="vs" style="margin-top:24px">
    <figure><img src="img/aplot/fig-defaults-mpl.webp" width="1400" height="1067" alt="Two optical spectra drawn with matplotlib defaults: thin closed frame, small type, axis limits 974.2 to 1105.7 nm"><figcaption>matplotlib 3.10.1, factory defaults: limits padded to 974.2–1105.7 nm.</figcaption></figure>
    <figure class="win"><img src="img/aplot/fig-defaults-aplot.webp" width="1400" height="955" alt="The same spectra drawn by APlot: axis from 980 to 1100 nm with minor ticks, open frame and larger type"><figcaption>APlot, built-in defaults: the axis runs 980–1100 nm, on labeled ticks.</figcaption></figure>
    <figure><img src="img/aplot/fig-defaults-markers-mpl.webp" width="1400" height="1079" alt="Fiber transmission against gas pressure drawn by matplotlib: both series use the same round marker"><figcaption>matplotlib with markers: every curve gets the same circle.</figcaption></figure>
    <figure class="win"><img src="img/aplot/fig-defaults-markers-aplot.webp" width="1371" height="969" alt="The same transmission data drawn by APlot: each series has its own marker shape and the axis starts at zero"><figcaption>APlot: a distinct marker per curve, readable without colour.</figcaption></figure>
  </div>
  <p class="muted" style="margin-top:12px">Data: spectral broadening in a CO₂-filled hollow-core fiber, from I. Seres et al., <i>Opt. Lett.</i> 51, 4813 (2026), <a href="https://doi.org/10.1364/OL.608371">doi:10.1364/OL.608371</a>. These two spectra inspired the APlot icon.</p>

  <div class="split" style="margin-top:56px">
    <div>
      <h3 style="font-size:24px">Minor ticks on three-dimensional axes</h3>
      <p>matplotlib's 3D toolkit draws minor ticks as long as major ones and adds a grid line for each, so 3D figures are usually drawn without them. APlot wraps three methods of each 3D axis to shorten the minor ticks to half length and build the pane grid from the major ticks alone.</p>
    </div>
    <div class="vs">
      <figure><img src="img/aplot/fig-3d-mpl-minor.webp" width="1230" height="1210" alt="A 3D surface plot by matplotlib with minor locators: minor ticks as long as major ones and a dense grid mesh"><figcaption>matplotlib, minor locator set</figcaption></figure>
      <figure class="win"><img src="img/aplot/fig-3d-aplot.webp" width="1230" height="944" alt="The same 3D surface by APlot with short minor ticks and a clean grid"><figcaption>APlot, 4 minor ticks per interval</figcaption></figure>
    </div>
  </div>
</div></section>

<section class="band alt" id="batch"><div class="wrap">
  <h2>Style once, batch the rest</h2>
  <div class="split" style="align-items:start">
    <div>
      <p>A graph's look and its data are separable. Style one graph by hand, save it, and let a few lines of Python draw every further data file with exactly the same look, including dragged legends, arrows and annotations.</p>
      {codebox(BATCH, "batch loop")}
      <p style="margin-top:16px">No Python is needed either: <code>aplot.py --template template_sp.aplt spectrum*.txt</code> draws each data file with the look of the saved graph, and <code>--export</code> renders every diagram of existing graph files again, for Makefiles and CI jobs.</p>
    </div>
    <div class="grid" style="grid-template-columns:repeat(2,minmax(0,1fr));gap:12px">
      {''.join(f'<figure style="background:#fff;border:1px solid var(--line);border-radius:10px;padding:8px"><img src="img/aplot/fig-batch-spectrum{i}.webp" width="1400" height="929" alt="Optical spectrum {i} on a logarithmic axis, drawn from the same template"><figcaption style="color:#4a5260">spectrum{i}.txt</figcaption></figure>' for i in range(1, 5))}
      <p class="muted" style="grid-column:1/-1;font-size:14px;margin:0">Four optical spectra drawn through one hand-styled template; data from I. Seres et al., <i>High Power Laser Sci. Eng.</i> 14, e11 (2026).</p>
    </div>
  </div>
  <h3 style="font-size:24px;margin-top:48px">A graph from Python, without opening a window</h3>
  <p><code>import aplot</code> gives a small object model. A graph made by a script opens in APlot exactly as if it had been made by hand, and <em>Export as APlot script</em> or <em>Export as matplotlib script</em> turns any graph back into code.</p>
  {codebox(API, "Python example")}
</div></section>

<section class="band" id="desktops"><div class="wrap">
  <h2>On every desktop</h2>
  <figure style="margin-top:24px"><img class="shot" src="img/aplot/aplot-macos-text-tools.webp" width="2000" height="1299" alt="APlot 1.12 on macOS in dark mode: the text toolbar with bold, italic, underline, alignment and a symbol palette above a graph of data with error bars, a rotated text box with an integral sign, and Greek letters in the title and axis label" loading="lazy"><figcaption>macOS, APlot 1.12: rich text on the diagram, with a symbol palette, Greek letters, superscripts, an underlined title and a rotated text box over data with error bars.</figcaption></figure>
  <div class="grid two" style="margin-top:20px">
    <figure><img class="shot" src="img/aplot/aplot-macos.webp" width="2000" height="1299" alt="APlot on macOS editing two graphs: a spectrum with phase on a second Y axis and a d-scan colour map" loading="lazy"><figcaption>macOS: two graphs of one project, a double-Y spectrum and a d-scan trace.</figcaption></figure>
    <figure><img class="shot" src="img/aplot/aplot-windows.webp" width="1600" height="1000" alt="APlot on Windows editing a colour surface plot of a simulated field with a logarithmic colour bar" loading="lazy"><figcaption>Windows: editing a colour surface with a logarithmic colour scale.</figcaption></figure>
    <figure><img class="shot" src="img/aplot/aplot-linux.webp" width="2000" height="1168" alt="APlot on Ubuntu with the axes properties window open beside a damped oscillation plot" loading="lazy"><figcaption>Linux: axis properties next to the graph.</figcaption></figure>
    <figure style="background:#fff;border:1px solid var(--line);border-radius:12px;padding:12px"><img src="img/aplot/fsp-field-map.webp" width="1371" height="1041" alt="Simulated field intensity over a waveguide cross section, drawn with the reversed cividis colour scale on a logarithmic axis" loading="lazy" style="max-width:560px;margin:0 auto"><figcaption style="color:#4a5260">A simulated field map copied from FSP Viewer and drawn by a script, then finished by hand in APlot.</figcaption></figure>
  </div>
</div></section>

<section class="band alt" id="install"><div class="wrap">
  <h2>Install</h2>
  <div class="split" style="align-items:start">
    <div>
      <h3>Installable packages</h3>
      <p>Every package on the <a href="{LINKS['aplot_rel']}">Releases page</a> carries its own Python with everything APlot needs, so nothing else has to be installed.</p>
      <table class="stack"><thead><tr><th>System</th><th>Package</th><th>Notes</th></tr></thead><tbody>
      {''.join(f'<tr><td>{s}</td><td><code>{p}</code></td><td>{n}</td></tr>' for s, p, n in PACKAGES)}
      </tbody></table>
      <p class="muted" style="margin-top:12px;font-size:15px">The packages are not code-signed: Windows SmartScreen may ask for <i>More info › Run anyway</i>, and macOS for <i>Open Anyway</i> in Privacy &amp; Security once.</p>
    </div>
    <div>
      <h3>From source</h3>
      <p>APlot is a single Python file. With Python 3.10 or newer:</p>
      {codebox("python3 -m pip install numpy pandas matplotlib\npython3 aplot.py", "install commands")}
      <p style="margin-top:16px">The first start on macOS or Linux offers to install APlot for you or for every user. APlot checks GitHub for a new version once a week and updates itself in place, keeping a copy of the old version.</p>
      <div class="btns">{btn(LINKS["aplot_gh"] + "#readme", "Full manual (README)", "doc")}</div>
    </div>
  </div>
</div></section>

<section class="band deep" id="cite"><div class="wrap split" style="align-items:start">
  <div>
    <h2 style="color:#fff">How to cite APlot</h2>
    <p>If APlot helped with figures in your work, please cite the software through its Zenodo DOI. A paper describing APlot is expected to be published soon.</p>
    <p style="font-size:18px;color:#fff">Z. Várallyay, “APlot – Data Visualizer,” Zenodo, 2026, doi: <a href="{LINKS['aplot_doi']}">10.5281/zenodo.24778936</a>.</p>
    <p class="muted">Released under the GNU General Public License v3. Developed by the author with the help of AI coding assistants and an automated test suite.</p>
  </div>
  <div>{codebox(BIBTEX, "BibTeX")}</div>
</div></section>
"""
COPY_JS = """<script>
{
  for (const b of document.querySelectorAll('.copy')) {
    b.addEventListener('click', async () => {
      const t = b.parentElement.querySelector('code').textContent;
      try { await navigator.clipboard.writeText(t); b.textContent = 'Copied'; }
      catch (e) { b.textContent = 'Select and copy'; }
      setTimeout(() => { b.textContent = 'Copy'; }, 1800);
    });
  }
}
</script>"""
page("aplot.html", "APlot data visualizer",
     "APlot: an intuitive, open-source desktop visualizer for publication-ready scientific graphs. Spreadsheet, click-to-edit diagrams, Python API and batch templates. Windows, macOS, Linux.",
     aplot,
     "Product page for an open-source scientific plotting program built on matplotlib. Visitors read what it does, compare its default figures with plain matplotlib, see code examples for scripting and batch export, view screenshots on three operating systems, download installers and copy a citation. Deep blue hero with an application screenshot, alternating white and light grey sections.",
     COPY_JS)

# ---------------------------------------------------------------- Photography
PHOTOS = [
    ("photo-grand-canyon-panorama", 1800, 891, "Panorama of the Grand Canyon under a high, streaked sky"),
    ("photo-grand-canyon-tree", 1800, 1202, "A weathered dead tree on the red rocks of the Grand Canyon rim"),
    ("photo-golden-gate-1", 1800, 1115, "The Golden Gate Bridge at golden hour behind flowering coastal plants"),
    ("photo-yosemite", 1200, 2056, "Yosemite Falls above the Merced River and bare winter trees"),
    ("photo-seals", 1800, 1115, "Two harbor seals resting on a sandy beach, one yawning"),
    ("photo-golden-gate-2", 1800, 1204, "Cypress trees framing the Golden Gate Bridge and the bay"),
    ("photo-seagulls", 1800, 1202, "A flock of seagulls in flight over a wide sandy beach and blue sky"),
]
photo = f"""
<section class="hero band deep" style="background:linear-gradient(rgba(6,14,32,.55),rgba(6,14,32,.75)),url(img/site/banner-sandiego.webp) center/cover;padding-block:clamp(72px,12vw,160px)"><div class="wrap" style="display:block">
  <h1>Photography</h1>
  <p class="lead" style="max-width:56ch">After the OFC conference in San Diego I visited the Grand Canyon and took some pictures; more followed in San Francisco and Yosemite. More of my photos are on 500px.</p>
  <div class="btns">{btn(LINKS['px500'], "500px.com/zvarallyay", "out", solid=True)}</div>
</div></section>
<section class="band"><div class="wrap">
  <div class="gallery">{''.join(f'<a href="img/site/{n}.webp"><img src="img/site/{n}.webp" width="{w}" height="{h}" alt="{a}" loading="lazy"></a>' for n, w, h, a in PHOTOS)}</div>
  <p class="muted">Header: the San Diego skyline at night.</p>
</div></section>
"""
page("photography.html", "Photography", "Landscape photography: the Grand Canyon, San Francisco and Yosemite.", photo,
     "Photography page of a personal website: a night city skyline header and a masonry gallery of landscape photos of canyons, a suspension bridge, seals, seagulls and a waterfall, with a link to a 500px portfolio.")

# ---------------------------------------------------------------- Faith (Hungarian)
faith = f"""
<section class="hero band deep" style="background:linear-gradient(rgba(12,6,4,.35),rgba(12,6,4,.8)),url(img/site/rorate.webp) center/cover;padding-block:clamp(72px,12vw,160px)"><div class="wrap" style="display:block">
  <h1>Faith · Hit</h1>
  <p class="lead" lang="hu" style="max-width:56ch">A <a href="https://rakosliget.plebania.hu/">Rákosliget Magyarok Nagyasszonya Plébánia</a> közösségéhez tartozom. A kép 2024 decemberében, az egyik rorate (angyal) mise előtt készült.</p>
  <p class="muted" style="margin:0">This page is in Hungarian.</p>
</div></section>
<section class="band" lang="hu"><div class="wrap split" style="align-items:start">
  <div class="prose">
    <p>A hitünk folyamatos fejlődés, majdnem úgy, ahogy a történelem folyamán Isten egyre jobban feltárta magát előttünk, emberek előtt, és egyre jobban megismerhettük Őt. Ez történik az életünk folyamán is, akárcsak a történelemben. Hálával tartozom azoknak, akik ebben az elmélyülésben szerepet játszottak, és bár sokan vannak ilyenek, számomra az egyik legemlékezetesebb felfedezés a 2012-ben indult „<a href="https://www.mariaradio.hu/mariaradio/a-hit-kapuja/">A hit kapuja</a>” című műsor volt, amelyet a <a href="https://www.mariaradio.hu/">Mária Rádió</a> sugárzott, és most is sugároz minden hétfőn dr. Székely János püspök magyarázataival. A műsor teljes hanganyaga elérhető a <a href="https://hangtar.mariaradio.hu/a_hit_kapuja">Mária Rádió Hangtárában</a> visszamenőleg a hit évének, 2012-nek a kezdetéig.</p>
    <p>Ebből a műsorból annak idején olyan sokat tanultam, hogy elhatároztam: újra meghallgatom az összes adást a kezdetektől fogva, és röviden leírom, milyen témákat érintett az adott dátummal elhangzott műsor. Ezt most itt megosztom, mert így egy kereshető tartalomjegyzéket kapnak azok, akik szívesen hallgatnák Székely János püspök úr válaszait hitünk fontos és érdekes kérdéseire.</p>
    <div class="btns" style="margin-bottom:1em">{btn("https://docs.google.com/spreadsheets/d/1G4q5M7kGfwtCiNTScDhrPnfRb6Z4MEeq2skn-BzgBgg/edit?usp=sharing", "A műsorok tartalma (Google táblázat)", "out", solid=True)}</div>
    <p class="muted">Általában az első mondat egy rövid összefoglalása az adott műsor anyagának, utána részletesebben megtalálhatók azok a kérdések, illetve témakörök, amelyekről az adott adás szólt.</p>
  </div>
  <div class="card" style="gap:14px">
    <span class="tag">Új: második kiadás · 2026. december 15.</span>
    <div style="display:grid;grid-template-columns:minmax(0,160px) minmax(0,1fr);gap:18px;align-items:start">
      <img src="img/site/book-cover-2.webp" width="671" height="1000" alt="Az Isten útjai második, javított és bővített kiadásának borítója: Van Eyck genti oltárának Bárány-imádása zöld keretben" style="border-radius:6px;box-shadow:0 8px 24px rgba(0,0,0,.2)">
      <div>
        <h3>Isten útjai</h3>
        <p style="margin-bottom:.6em"><b>Második, javított és bővített kiadás, 2026</b></p>
        <p>Időközben útjára indítottam egy cikksorozatot a Ligeti Ívekben, amely erőteljesen épít A hit kapuja című adás tartalmára és stílusára (kérdések és válaszok). Ezekből a cikkekből született meg az Isten útjai.</p>
      </div>
    </div>
    <p class="muted" style="margin:0">Írások a Teremtő Isten által létrehozott világról és a bennünk azzal kapcsolatban megfogalmazódó kérdésekről: hit és tudomány, a Szentírás, az Egyház, a szenvedés és a keresztény élet kérdései 24 fejezetben.</p>
    <div class="btns">
      {btn("books/Varallyay_Isten_utjai_2.kiad_2026.pdf", "Online olvasás / PDF (2. kiadás)", "doc", solid=True)}
      {btn("books/Varallyay_Isten_utjai_2.kiad_2026.epub", "EPUB (2. kiadás)", "down")}
    </div>
    <p class="muted" style="margin:0;font-size:14px">A PDF a böngészőben megnyílik és online olvasható (215 oldal, 5,4 MB); az EPUB e-könyv-olvasóra tölthető le.</p>
    <p style="margin:0"><b>E-könyv-áruházakban is elérhető:</b></p>
    <div class="btns">
      {btn("https://play.google.com/store/books/details/Zoltan_Varallyay_Isten_%C3%BAtjai_2_jav%C3%ADtott_%C3%A9s_b%C5%91v%C3%ADtet?id=Lto-EgAAQBAJ", "Google Play Könyvek", "out")}
      {btn("https://books.apple.com/us/book/id6847663635", "Apple Books", "out")}
    </div>
    <div style="border-top:1px solid var(--line);padding-top:14px;margin-top:4px;display:grid;grid-template-columns:minmax(0,64px) minmax(0,1fr);gap:14px;align-items:start">
      <img src="img/site/book-cover.webp" width="533" height="800" alt="Az Isten útjai első kiadásának borítója" style="border-radius:4px">
      <div>
        <p style="margin:0 0 8px"><b>Első kiadás, 2025</b> <span class="muted">– az első 12 cikkből készült rövid könyv</span></p>
        <div class="btns">
          {btn("https://drive.google.com/file/d/1xUyTN3mzo8p3hzmPHeiJr-FQtGr8GlE5/view?usp=drive_link", "Online olvasás / PDF", "doc")}
          {btn("https://drive.google.com/file/d/1GqQLvoWkxYms_zB5-jS5utGu4JmiJohS/view?usp=drive_link", "EPUB", "down")}
          {btn("https://drive.google.com/file/d/1v0ROpy--chqazwxDlNQvoOEjY-hi68ak/view?usp=drive_link", "Borítókép", "out")}
        </div>
      </div>
    </div>
  </div>
</div></section>
"""
page("faith.html", "Faith", "Hit: A hit kapuja műsorainak kereshető tartalomjegyzéke és az Isten útjai című könyv (magyarul).", faith,
     "Personal page about faith, written in Hungarian: a candle-lit church photo header, a reflection on a weekly Catholic radio programme with a link to a searchable spreadsheet index of its episodes, and a book in two editions, offered for download as EPUB and PDF and sold on Google Play Books and Apple Books.")

# ---------------------------------------------------------------- Awards
awards = title_band("Awards", "Recognition for research and development work.") + """
<section class="band"><div class="wrap split" style="align-items:start">
  <div>
    <span class="tag">Furukawa Electric Co., Ltd. · 21 June 2021</span>
    <h2 style="margin-top:6px">CTO award, 1st grade</h2>
    <p>For the development of simulation technology to calculate micro-bending loss in optical fibers, and its application in fiber design.</p>
    <p class="muted">Awarded jointly to Kazunori Mukasa, Zoltán Várallyay and Tamás Mihálffy.</p>
  </div>
  <figure style="max-width:440px;justify-self:center"><img class="shot" src="img/site/cto-award.webp" width="799" height="1148" alt="Award certificate of Furukawa Electric, written in Japanese, dated 21 June 2021"><figcaption>The award certificate.</figcaption></figure>
</div></section>
"""
page("awards.html", "Awards", "Awards: CTO award 1st grade, Furukawa Electric, for micro-bending loss simulation in optical fibers.", awards,
     "Awards page of a personal website: one award described beside a photo of its Japanese certificate, under a deep blue title band.")
