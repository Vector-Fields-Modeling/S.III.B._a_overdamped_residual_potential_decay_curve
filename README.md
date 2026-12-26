# Overdamped Residual Potential Decay Curve Simulation

This module provides an analytical simulation of the post-trigger voltage dissipation across **electrostatic switch electrodes** protected by a **cold-cathode thyratron crowbar circuit** starting from a \(50\text{ kV}\) breakdown threshold. It characterizes the non-oscillatory exponential relaxation governed by a high-impedance current-limiting resistor and residual system capacitance, eliminating high-current harmonic ringing.

## 📊 Visual Output

The script generates a publication-ready 2D waveform figure capturing the post-discharge electrode dynamics:

* **Residual Potential Decay Curve:** Plots the pure exponential voltage relaxation $\(V(t)\)$ across the switch gap during a $\(6\text{ ms}\)$ post-trigger interval.
* **Singular Time-Constant Markers:** Highlights key attenuation milestones at $t = 1\text{ ms}$ $\(1\tau\), \(18.39\text{ kV}\)$, $t = 3\text{ ms}$ $\(3\tau\), \(2.49\text{ kV}\)$, and $t = 5\text{ ms}$ $\(5\tau\), \(0.34\text{ kV}\)$, alongside dashed reference guide lines for the primary characteristic time constant.

## 🛠️ Technical Details & Specifications

* **Analytical Formulation:** Solves the closed-form overdamped RC decay equation $\[V(t) = V_0 \cdot e^{-t/\tau}\]$ using initial electrode potential $\(V_0 = 50.0\text{ kV}\)$, massive safety current-limiting resistance $\(R_2 = 100.0\text{ M}\Omega\)$, and residual system capacitance without Leyden jars $\(C_2 = 10.0\text{ pF}\)$, yielding a characteristic time constant $\(\tau = R_2 C_2 = 1.0\text{ ms}\)$.
* **Core Dependencies:** `numpy`, `matplotlib`.
* **Execution Paradigm:** Evaluates the continuous exponential decay across a uniform 1000-sample temporal array for smooth high-resolution rendering.

## 🚀 Quick Start

1. Ensure you have the required libraries installed:
```bash
pip install numpy matplotlib
```

2. Execute the residual decay simulation:
```bash
python overdamped_residual_potential_decay_curve.py
```

## ⚖️ Legal Notice & Institutional Disclaimer

### Copyright & Intellectual Property
**Second Edition: Expanded and Revised**
© 2026, Javier Hidalgo Fernández. All rights reserved.
**ISBN:** 979-81-5319-284-0 
**D.L.:** CO 2406-2026

Without the written authorization of the copyright holder, the reproduction of this work, in whole or in part, is strictly prohibited. This explicitly includes the extraction, isolation, translation, or reuse for commercial purposes of the all-original Python source code scripts, and technical illustrations.

### Institutional Disclaimer & Academic Independence Statement
This academic work is an independent development that builds upon the public solution to the “Week 15: Maximal gravity” problem authored by David Morin (Department of Physics, Harvard University) on December 23, 2002. The simulations and adaptations to the electric field presented herein were designed, coded, and executed independently using Python, without the intervention of the original author.  This publication is an independent academic endeavor and is not affiliated with, sponsored by, or endorsed by David Morin or Harvard University.

### Digital Registry & Indexing
This volume and its associated technical supplements are officially registered in the **Safe Creative** international copyright registry under the verification tracking code: `2612208007842`. 

In strict compliance with global Open Science paradigms, the preliminary research manuscripts, source datasets, and executable computational models linked to this monograph are permanently archived and indexed for scholarly review across international scientific repositories, including **Zenodo (CERN)** and the **ResearchGate Scientific Network**.

* **Zenodo (CERN):** *https://zenodo.org/search?q=metadata.creators.person_or_org.name%3A%22Hidalgo%20Fern%C3%A1ndez%2C%20Javier%22&l=list&p=1&s=10&sort=bestmatch*

* **ResearchGate:**
*https://www.researchgate.net/profile/Javier-Hidalgo-Fernandez-2*

## 📄 Open-Source Code License

The computational Python source code contained in this repository is distributed openly under the **Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International License (CC BY-NC-ND 4.0)**.

Under the explicit legal provisions of this Creative Commons framework:
* **Attribution (BY):** You must give appropriate credit, provide a link to the license, and indicate if changes were made.
* **Non-Commercial (NC):** You may not use this material or the underlying source code for commercial purposes, commercial distributions, or direct financial gain.
* **No-Derivatives (ND):** If you remix, transform, or build upon the material, you may not distribute the modified material or derivative source code.
