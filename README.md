# A Sharp Density Threshold for Maximum Cuts in Cayley Graphs over Odd Cyclic Quotients

**Xiangpeng Zhu** — Beijing Institute of Technology

[![PDF](https://img.shields.io/badge/paper-PDF-006857)](./Odd-Cyclic-Quotients-Sharp-Maximum-Cuts.pdf)
[![Pages](https://img.shields.io/badge/landing%20page-GitHub%20Pages-162f47)](https://mgmiu.github.io/odd-cyclic-quotients-maximum-cuts/)
[![Pages Build](https://github.com/Mgmiu/odd-cyclic-quotients-maximum-cuts/actions/workflows/pages/pages-build-deployment/badge.svg)](https://github.com/Mgmiu/odd-cyclic-quotients-maximum-cuts/deployments)

**Read online:** https://mgmiu.github.io/odd-cyclic-quotients-maximum-cuts/ · **PDF:** [Odd-Cyclic-Quotients-Sharp-Maximum-Cuts.pdf](./Odd-Cyclic-Quotients-Sharp-Maximum-Cuts.pdf)

> Research note · Working draft · 5 pages. AI was used in preparing this manuscript.

## Abstract

Let the steps of a finite Cayley graph project to the two neighbors of zero in an odd cyclic quotient of order *k*. If the forward steps occupy at least *k*/(2*k* − 2) of their coset, the maximum cut contains exactly (1 − 1/*k*) of the edges. We determine the sharp universal bound at every density, with connected cyclic examples. In the intermediate range we characterize equality by a homomorphism onto **Z**₂. The same argument gives a fractional decomposition into *k*-cycles above and at the threshold.

**Keywords:** Cayley graph · maximum cut · graph homomorphisms · fractional cycle decomposition · extremal graph theory

## Main result

Let π : Γ → **Z**_k be a surjective homomorphism from a finite group, *k* ≥ 3 odd, with kernel *K* of order *M*, *N* = |Γ| = *kM*, and *F* = π⁻¹(1). For a nonempty step set *T* ⊆ *F* of size *t* = α*M*, form *G* = Cay(Γ, *T* ∪ *T*⁻¹) and let *D*₂(*G*) = *e*(*G*) − MaxCut(*G*).

With α_k = *k*/(2(*k* − 1)):

| density α | sharp value of *D*₂(*G*)/*e*(*G*) |
|---|---|
| 0 < α ≤ 1/2 | 0 |
| 1/2 < α < α_k | 1 − 1/(2α) |
| α_k ≤ α ≤ 1 | 1/*k* |

Every rational α ∈ (0, 1] is attained by a connected cyclic Cayley graph, so α_k is the smallest universal density threshold forcing *D*₂(*G*) = *e*(*G*)/*k*.

## What the note contains

- **Lemma 2 — Unit-demand inequality for products of steps.** A weighted averaging over closed words that drives the change of behaviour at α_k.
- **Theorem 3 — Equality rigidity.** For 1/2 < α < α_k, equality holds iff there is a homomorphism χ : Γ → **Z**₂ with χ(*K*) = **Z**₂ and *F* ∩ χ⁻¹(1) ⊆ *T*; the optimal coloring is unique up to swapping colors. The endpoint α = α_k is genuinely exceptional.
- **Theorem 4 — Fractional *C*_k-packings.** *e*(*G*)*L*_k(α) ≤ ν*_k^*(*G*) ≤ *D*₂(*G*), so α ≥ α_k guarantees a fractional *C*_k-decomposition; the threshold is sharp even among connected cyclic examples.

## Repository layout

```
Odd-Cyclic-Quotients-Sharp-Maximum-Cuts.pdf   the note (5 pages)
source/odd-quotients.tex                       LaTeX source (pdfLaTeX, TikZ)
index.html                                     landing page (GitHub Pages)
assets/cover.png                               first-page preview
README.md                                      this file
CITATION.cff                                   GitHub "Cite this repository" metadata
```

## Build

```bash
cd source
pdflatex odd-quotients.tex
pdflatex odd-quotients.tex
```

Requires a TeX distribution with `amsmath`, `amssymb`, `microtype`, `booktabs`, `tikz`, `fancyhdr`, `hyperref`, and `lmodern`. The source is self-contained; no external figures or bibliography files.

## References

1. S. Fan, H. Lai and J. Zhou. [The maximum size of an edge cut and graph homomorphisms](https://doi.org/10.4236/am.2011.210176). *Applied Mathematics* **2** (2011), 1263–1269.
2. R. Yuster. [Integer and fractional packing of families of graphs](https://doi.org/10.1002/rsa.20048). *Random Structures & Algorithms* **26** (2005), 110–118.

## Citation

Use the **Cite this repository** button on GitHub, or:

```bibtex
@misc{zhu2026oddcyclic,
  author = {Xiangpeng Zhu},
  title  = {A Sharp Density Threshold for Maximum Cuts in Cayley Graphs over Odd Cyclic Quotients},
  year   = {2026},
  note   = {Research note, Beijing Institute of Technology},
  url    = {https://github.com/Mgmiu/odd-cyclic-quotients-maximum-cuts}
}
```
