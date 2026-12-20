# A Sharp Density Threshold for Maximum Cuts in Cayley Graphs over Odd Cyclic Quotients

**Xiangpeng Zhu** — Beijing Institute of Technology

[![PDF](https://img.shields.io/badge/paper-PDF-006857)](./Odd-Cyclic-Quotients-Sharp-Maximum-Cuts.pdf)
[![Pages](https://img.shields.io/badge/landing%20page-GitHub%20Pages-162f47)](https://mgmiu.github.io/odd-cyclic-quotients-maximum-cuts/)
[![Pages Build](https://github.com/Mgmiu/odd-cyclic-quotients-maximum-cuts/actions/workflows/pages/pages-build-deployment/badge.svg)](https://github.com/Mgmiu/odd-cyclic-quotients-maximum-cuts/deployments)

**Read online:** https://mgmiu.github.io/odd-cyclic-quotients-maximum-cuts/ · **PDF:** [Odd-Cyclic-Quotients-Sharp-Maximum-Cuts.pdf](./Odd-Cyclic-Quotients-Sharp-Maximum-Cuts.pdf)

> Research note · Working draft v1.2 · 8 pages · 20 December 2026. AI assistance contributed to the mathematical arguments, verification code, and writing. This working draft has not undergone independent expert review or peer review.

## Abstract

Let the steps of a finite Cayley graph project to the two neighbors of zero in an odd cyclic quotient of order *k*. If the forward steps occupy at least *k*/(2*k* − 2) of their coset, the maximum cut contains exactly (1 − 1/*k*) of the edges. We determine the sharp universal bound at every density, with connected cyclic examples. In the intermediate range we characterize equality by a homomorphism onto **Z**₂. At and above the threshold we obtain a fractional decomposition into *k*-cycles using at most $|T|$ translation orbits, where $T$ is the forward step set. A refinement using actual closed-word completion counts can certify the same conclusions below the universal density threshold.

**Keywords:** Cayley graph · maximum cut · graph homomorphisms · fractional cycle decomposition · extremal graph theory

## Main result

Let $\pi\colon\Gamma\to\mathbb Z_k$ be a surjective homomorphism from a finite group, with $k\ge3$ odd. Set $K=\ker\pi$, $M=|K|$ and $F=\pi^{-1}(1)$. For a nonempty $T\subseteq F$ let $\alpha=|T|/M$ and $G=\operatorname{Cay}(\Gamma,T\cup T^{-1})$. Write $D_2(G)=e(G)-\operatorname{MaxCut}(G)$ and $\alpha_k=k/(2(k-1))$.

Every such graph satisfies $L_k(\alpha)\le D_2(G)/e(G)\le 1/k$.

| Density | Sharp lower bound $L_k(\alpha)$ |
|---|---|
| $0<\alpha\le 1/2$ | $0$ |
| $1/2<\alpha<\alpha_k$ | $1-1/(2\alpha)$ |
| $\alpha_k\le\alpha\le 1$ | $1/k$ |

For every rational $\alpha$ in $(0,1]$, some connected cyclic Cayley graph attains the lower bound. At and above the threshold, the bounds coincide for every graph in this class.

**For $k=5$**, the sharp lower bound is zero up to $\alpha=1/2$, then $1-1/(2\alpha)$ for $1/2<\alpha<5/8$. At $\alpha\ge 5/8$, all graphs in this family satisfy $D_2(G)=e(G)/5$.

## What the note contains

- **Lemma 2.** A weighted inequality for closed words explains the threshold.
- **Theorem 3.** When $1/2<\alpha<\alpha_k$, the lower bound is attained exactly when a homomorphism $\chi\colon\Gamma\to\mathbb Z_2$ satisfies $\chi(K)=\mathbb Z_2$ and $F\cap\chi^{-1}(1)\subseteq T$. The optimal coloring is then unique up to swapping colors.
- **Theorem 4.** The fractional packing number satisfies $e(G)L_k(\alpha)\le\nu_k^*(G)\le D_2(G)$. In particular, $\alpha\ge\alpha_k$ guarantees a fractional decomposition into cycles of length $k$.
- **Corollary 5.** A packing of weight $e(G)L_k(\alpha)$ can be supported on at most $|T|$ translation orbits of cycles. The cyclic examples also attain the packing lower bound at every rational density.

For $k=3$, the three fibres have size $M$ and every vertex has $|T|$ neighbors in each other part. The sharp threshold $3M/4$ here applies to this Cayley family. For general triangle-divisible balanced tripartite graphs, He and Cheng [3] give a sufficient partite minimum degree of $4M/5$.

## Refinement using actual completions

**Corollary 6 (v1.2).** Set
$
r_s=\big|\{u\in T:u^{-1}s^{-(k-2)}\in T\}\big|,
\qquad
\beta(T)=\frac{\min_{s\in T}r_s}{2|T|},
\qquad
B(T)=\min\{\beta(T),1/k\}.
$

Then $e(G)B(T)\le\nu_k^*(G)\le D_2(G)\le e(G)/k$ and $B(T)\ge L_k(\alpha)$. If $r_s\ge2|T|/k$ for every $s\in T$, a fractional $C_k$-decomposition exists using at most $|T|$ translation orbits, and $D_2(G)=e(G)/k$. This condition uses the structure of $T$ and can hold below the sharp universal density threshold.

For example, take $\Gamma=\mathbb Z_{20}$, $k=5$ and $T=\{1,16\}$. Here $\alpha=1/2<5/8$, $r_1=2$ and $r_{16}=1$, so the refined condition gives $D_2(G)=8$ and $\operatorname{MaxCut}(G)=32$ on a connected graph with 40 edges. The paper gives a fractional decomposition explicitly.

## Repository layout

```
Odd-Cyclic-Quotients-Sharp-Maximum-Cuts.pdf   the note (8 pages)
source/odd-quotients.tex                       LaTeX source (pdfLaTeX, TikZ)
check_cuts.py                                 finite verification of cuts and packings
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

## Finite checks

Run these commands from the repository root in a Python 3.12 environment with assertions enabled.

```bash
python -m pip install numpy scipy
python check_cuts.py
```

The script tests all nonempty forward step sets in cyclic groups of orders 3 through 20 under reduction modulo each odd divisor of order at least three. It also checks the indicated order-three quotients of $A_4$ and $S_3 \times \mathbb Z_3$. Colorings are enumerated up to global reversal. SciPy proposes packing weights and rational arithmetic verifies their support, sum and capacity constraints.

| Check | Cases |
|---|---:|
| All instances | 237 |
| Nonabelian instances | 78 |
| Strictly between the two thresholds | 43 |
| Lower bound attained in that interval | 6 |
| Strictly above the upper threshold | 45 |
| Positive density-only lower bound | 96 |
| Positive refined lower bound with a verified packing | 165 |
| Strict improvement over the density-only bound | 71 |
| Exact formula certified below the universal threshold | 35 |

The refinement and its connected pentagon example are checked explicitly. These counts overlap. They count choices of group, quotient and step set before identifying isomorphic graphs. The proofs in the paper are independent of the computation.

## References

1. S. Fan, H. Lai and J. Zhou. [The maximum size of an edge cut and graph homomorphisms](https://doi.org/10.4236/am.2011.210176). *Applied Mathematics* **2** (2011), 1263–1269.
2. R. Yuster. [Integer and fractional packing of families of graphs](https://doi.org/10.1002/rsa.20048). *Random Structures & Algorithms* **26** (2005), 110–118.
3. H. He and G. Cheng. [Fractional Triangle Decompositions at Partite Minimum Degree 4n/5](https://arxiv.org/abs/2609.31758). Preprint, arXiv:2609.31758 (2026).

## Citation

Use the **Cite this repository** button on GitHub, or:

```bibtex
@unpublished{zhu2026oddcyclic,
  author = {Xiangpeng Zhu},
  title  = {A Sharp Density Threshold for Maximum Cuts in Cayley Graphs over Odd Cyclic Quotients},
  year   = {2026},
  note   = {Working draft v1.2, Beijing Institute of Technology},
  url    = {https://mgmiu.github.io/odd-cyclic-quotients-maximum-cuts/}
}
```

## Version history

- **v1.2 (20 December 2026).** Added Corollary 6 using actual closed-word completion counts, the explicit connected $\mathbb Z_{20}$ example, and verification of the stronger packing bound. Updated the PDF, source and landing page together.
- **v1.1 (20 December 2026).** Added the bound of $|T|$ translation orbits and the tripartite comparison.

The repository commit history preserves the earlier versions.
