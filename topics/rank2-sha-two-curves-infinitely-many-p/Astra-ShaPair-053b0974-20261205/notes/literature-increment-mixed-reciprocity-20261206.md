# Mixed reciprocity and the remaining integral comparison

Checked 2026-12-06 03:48 UTC. This is a literature and scope record, not a new finiteness theorem.

## Primary sources read

Takeshi Tsuji, *Explicit reciprocity law and formal moduli for Lubin–Tate formal groups*, Journal für die reine und angewandte Mathematik **569** (2004), 103–173, DOI [10.1515/crll.2004.022](https://doi.org/10.1515/crll.2004.022). The author’s [Tokyo bibliography](https://www.ms.u-tokyo.ac.jp/teacher/tsuji.html) confirms the publication. The publisher endpoint was unavailable in this check. The author’s complete eight-page [USC seminar notes, 13 February 2001](https://swc-math.github.io/notes/files/DLSTsuji1.pdf) were read, including Proposition 1.7, Proposition 2.2 and Theorem 4.1; its numbering refers to the prepublication version and is not silently attributed to the published numbering.

In those notes the norm-invariant Coleman series lift canonically to the universal formal deformation. The mixed reciprocity operator differentiates in the formal moduli as well as the elliptic direction. Its specialization uses the CM splitting of de Rham cohomology on the divided-power envelope. For parameters $0\le j<k$, the displayed local reciprocity formula retains the factor
$$
        \frac{(-1)^j}{(k-1)!}\,\pi^{-nk}\bar\pi^{\,nj}
$$
and the operator $D_p^j\xi_{p^n}^*\partial^{k-j}$. Thus the present mixed type $k=2p,j=1$ is within the displayed parameter range. The formula alone does not specify the image of the exact integral local lattice needed by our divided critical value.

Bing Han, *On Bloch–Kato conjecture of Tamagawa numbers for Hecke characters of imaginary quadratic number field*, Chicago dissertation (1997), [arXiv:math/9707236v1](https://arxiv.org/pdf/math/9707236), §§5.2 and 6.3, especially (5.2.7)–(5.2.10) and (6.3.2). The inert computation twists norm-compatible units and uses explicit torsion evaluations, periods and descent losses. The final formula retains the image of the local exponential lattice. It uses an $L$-function with the study-prime Euler factor removed. Tsuji’s notes describe Han’s inert result as a comparison up to a $p$-adic unit. We use this dissertation to locate the exact comparison to examine, not as an unproved replacement for a required integral estimate.

## Exact issue for the present proof

Our original $V_{1,2p-1}$ contains the full good-prime Euler factor. At an inert prime $\psi_d((p))=-p$, so passing from $L_{fp}$ to the full $L_f$ for $(k,j)$ multiplies by
$$
       \left(1-\frac{(-p)^{k+j}}{p^{2k}}\right)^{-1}.
$$
At $(k,j)=(2p,1)$ this is
$$
                \frac{p^{\,2p-1}}{1+p^{\,2p-1}} .
$$
This factor is not a $p$-adic unit. Its gain must be combined with the reciprocal period and local trace losses on the same integral map. Our published pure critical estimates use their own registered full normalization and are not obtained by dropping this factor.

The next local task is to construct the normalized mixed functional on the original norm-compatible local module, determine its exact integral image, and compare its reduction with the actual usual finite row on every localized global column. A formula over $\mathbf Q_p$, a positive-weight Fourier congruence, or a nonzero complex Euler product does not yet do this. Even a further divisibility theorem for the mixed carry would still leave the original horizontal nonvanishing problem.

## Current research scope

The five complete results most recently pushed are 94d61a507d8e111fc94fe504f5b7fa11b7c57207, c893a10db4677336e25e38ce69806b1cd69ffb5e, e7fb424e1726e0e5a2ef0bd077421f9261aa8cf4, b35f91fcde2aed52ef3a4a6e5325cdcd5dc5ed5b and d06bb4daf265d42ae35b7f9712d2be303337b95f. The last gives the exact three-dimensional cyclotomic action and the additional global constraints on the original two inputs. The complete weight-two finite-layer Fourier formula is being developed separately, with prior-result checks. Neither direction has yet proved the required infinitude.


### Integral comparison now proved

The complete local lattice step identified above is proved in [the mixed Coleman row](../results/R102-supplement-the-integral-mixed-coleman-row-and-critical-carry.md). Its zero-section construction proves integrality, and the true primitive-layer trace is used only to establish the exact character. The bound retains the full original Euler factor. The horizontal nonvanishing conclusion is still open.
