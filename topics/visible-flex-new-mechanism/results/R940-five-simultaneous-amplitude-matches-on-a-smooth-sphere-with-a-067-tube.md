# Five simultaneous amplitude matches on a smooth closed sphere with a 0.67 tube

**Proved.** There is a single smooth rotational metric $g$ on a sphere and a position polynomial $X_e=\sum_{j=0}^{14}e^j X_j$ with smooth coefficients, all three mirrors and, for all sufficiently small real $|e|$,
$$
 \operatorname{diam} X_e<5.758,\qquad \operatorname{reach} X_e>.67,\qquad
        X_e^*g_{\rm Eucl}=g+O(e^{15})
$$
uniformly relative to $g$. The waist speed in normal angle $\eta$ is $1+e\cos2\eta+C e^2\cos4\eta+O(e^3)$ with $2.698<C<2.699$. In particular the signed parameter moves the first-axis half chord by $2|e|/3+O(|e|^3)$ between its two signs. The specific content here is a **nondegenerate simultaneous zero** in five block coordinates for a finite, explicitly given family, with a regular constant-coefficient pole and controlled fourth harmonic. The proof does not need tiny resonant layers near the pole. It does not prove convergence of the position series.

## Parameters

Use [the order-ten definitions](./R940-a-tenth-order-real-amplitude-isometric-jet-on-one-smooth-closed-sphere-with-reach-above-0-70.md) and normalize $U_{11}(0)=-1/2$. Here each block takes one Taylor step. Input signed rate $a$ and phase $h$ give physical signed rate $l=ba$, coefficient $B=l|l|$ and length $h/|l|$. The first three columns of the table give the exact inputs, with five free variables. The last five give bounds within $.000002$ for the physical parameters and endpoint fields on the entire interval box defined below.

| index | $a$ | $h$ | $l$ | phase after tuning | $f$ | $p$ | height |
|---|---|---|---|---|---|---|---|
| 0 | -1.36355964628151 | $s_4$ | -0.882619 | 0.113936 | 0.993516 | -0.100345 | 0.129650 |
| 1 | -1.70233713071902 | 0.11030489946282 | -1.101907 | 0.110305 | 0.977454 | -0.220248 | 0.232522 |
| 2 | 1.76504788815168 | 0.14598422966035 | 1.142499 | 0.145984 | 0.959645 | -0.058993 | 0.369227 |
| 3 | 2.00224047438027 | 0.14786515226489 | 1.296031 | 0.147865 | 0.963400 | 0.124937 | 0.493082 |
| 4 | 1.82241217525889 | 0.16846945339751 | 1.179630 | 0.168469 | 0.995032 | 0.319079 | 0.642769 |
| 5 | 1.73936842664445 | 0.15849182612424 | 1.125877 | 0.158492 | 1.052661 | 0.501395 | 0.777730 |
| 6 | -1.19991118727256 | 0.14500981199355 | -0.776691 | 0.145010 | 1.134896 | 0.377989 | 0.933463 |
| 7 | -1.49855769274882 | $s_5$ | -0.970002 | 0.142740 | 1.178788 | 0.217542 | 1.043087 |
| 8 | $s_1$ | 0.15191900770549 | -0.507357 | 0.151919 | 1.230100 | 0.124528 | 1.248795 |
| 9 | -1.28503231814091 | 0.13819811714981 | -0.831789 | 0.138198 | 1.238996 | -0.017612 | 1.357461 |
| 10 | $s_2$ | 0.15119276419990 | -0.406093 | 0.151193 | 1.218330 | -0.093194 | 1.603167 |
| 11 | -0.95892030748755 | $s_3$ | -0.620700 | 0.094761 | 1.198657 | -0.164329 | 1.707552 |

Use the [degree-twelve construction](./R940-four-simultaneous-amplitude-matches-and-a-degree-twelve-smooth-thick-sphere.md) with the same two scalar choices of linear decay and cubic dilation and add a fifth simultaneous equation. The modes with $k=1$ and degrees at least five require
$$
         G=(\Delta_{51},\Delta_{71},\Delta_{91},\Delta_{11,1},
                                     \Delta_{13,1})=0.
$$
As before the resonant higher initial data are zero. In degree $d$ only indices $k\le\min(d,14-d)$ are needed to compute these rows, by addition of frequencies at all product steps. All homogeneous divisors are checked up to index fourteen.

## Five-variable verification

Use [the complete integer driver](https://github.com/Rogerhu12/math-research-public/blob/1ab9d14b82f708ae1693385bb103f88b86adde9e/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/1ab9d14b82f708ae1693385bb103f88b86adde9e/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49140380394, archive 16689863933 SHA-256 3a1b2d06e61f0000e2494f971a29942a15f2fbd511d7aa4b0868687b75c089c2. All the constants and starting guesses are in the file. The point calculation starts at
$$
         (-0.78382005909698, -0.62736405590012, 0.09476186556478, 0.11393584229368, 0.14274159290346).
$$
It uses integer units $10^{-229}$ and supplies a point $s_0$ and a five-by-five matrix $P$. No error assumption on that stage is needed. Set $r=10^{-109}$ and let $Q$ be the closed radius-$r$ maximum-norm box about $s_0$. The independent outward calculation uses integer units $10^{-283}$ and order 158, with the derivative and Taylor tail rule of the [degree-eight proof](./R940-a-fixed-thick-sphere-with-a-genuine-change-of-amplitude-through-degree-eight.md). The center evaluation in column minus one and the five interval evaluations in zero-based columns zero through four return the integer comparisons
$$
 \|P G(s_0)\|_\infty<r/16,\qquad
           \|(I-PDG(Q))_{\cdot j}\|_\infty<1/16,\qquad 1\le j\le5 .
$$
Thus $s\mapsto s-PG(s)$ takes the box strictly inside itself and contracts with constant at most $5/16$. The fixed point is a zero of $G$ since $PDG$ is invertible there. The zero is simple. For reproduction the SHA-256 values are

- point.json 77341a28bcbf2de646d7928eed0960b6805a5fd8b2a72d5cd1fb5fa6f31335f2.
- column-1.json 7d28da568397a4fe7981cc3d0e10e6877a6d362796cc767a6651f22dd24d0a1a.
- column0.json 437fb9acae9276417c7e876805f74209188f6eeaa2f17df99637fe7f6989e0bd.
- column1.json fcb85623ed63887bc5fab94ce67b0e393d18cea05dbf232c3835b07524fdf6cc.
- column2.json 78f0a5beebcae253efa44392089b299e675ee4693f7b3761481aff249e470d34.
- column3.json 9d19f25356fe832b7575851ff89e19de6eff5c9fe5bf612762fb00d0c9fd6fb8.
- column4.json a3ef6044c6d23e37529115b4783180c9422e476aeadb843abc6eee57e5163104.

The same outward arithmetic on $Q$ gives the endpoint columns above, and
$$
 .64729<b<.64730,\quad .73149<q<.73150,\quad
 .95286<\phi(x_d)<.95288,\quad 2.87848<z_\infty<2.87850,
$$
$$
 .03261<A<.03263,\quad -.00949<B_*<-.00948,\quad
 2.69860<C<2.69861,\qquad |\mathcal D_{2j}|>.0282\quad(2\le j\le14).
$$
Here $\phi$ is the first homogeneous solution, $x_d$ is the end of the last negative block, and $C$ is the second speed coefficient.

## Tube and actual smooth metric

Throughout each negative block the solution $f$ is positive by interpolation with positive sine weights between its positive endpoints. Use hyperbolic sine on positive blocks. The sign of the derivative of $n=f/\sqrt{1+p^2}$ is the sign of $p(1+p^2-B f^2)$ with the parenthesis constant on the block. The only interior stationary points of $f$ are in blocks 3 and 9 by monotonicity of $p$. There use $f^2=f_{\rm in}^2-p_{\rm in}^2/B$. Substitution with the indicated rounding margins bounds $n$ above on the successive blocks by
$$
  (1.001,\ .989,\ .959,\ .959,\ .957,\ .949,\
       1.062,\ 1.152,\ 1.221,\ 1.240,\ 1.239,\ 1.214).
$$
Consequently $n$ and $|B|n^3$ are both below $1.485$. Also $f>.95$ and $z<1.708$ there. On the positive tail $f+p/q>0$ and $1+p^2-q^2 f^2>0$, so $n\le1/q<1.368$ and $q^2n^3<1.368$. Since $z-p/f>0$ at the start of this tail and the derivative of $z-p/f$ is positive there and thereafter, the radius increases to $z_\infty$. On the finite blocks the crude bound $\sqrt{.95^{-2}+1.708^2}$ suffices. The reference thus has strict diameter and rate margins.

Smooth by short flat-ended monotone transitions as in the degree-twelve argument. The nonzero homogeneous endpoint permits restoring linear decay with the positive tail rate. The dilation rule is regular by the bounds on $A,B_*$. Rescaled transfer on the short ramps and continuous dependence on each fixed block give uniform convergence of the five rows on $Q$ with all the required denominators separated from zero. The strict box inclusion persists. Brouwer thus gives a zero on a smooth profile for sufficiently short fixed ramps. The finite-block bounds persist with arbitrarily small slack loss since the fields converge and each transition rate lies between the limiting neighboring rates up to a vanishing error. The same tail estimates apply. Ordered normal parallels as in the earlier construction give a tube strictly beyond $.67$ since $1.485\cdot.67<1$.

Fix one such smooth metric. Apply the [regular-end recursion and frame integration](./R940-a-sixth-order-change-of-signed-waist-amplitude-on-one-thick-smooth-closed-sphere.md) through degree fourteen. All resonant rows through thirteen vanish, even means are fixed by turning, and the other modes have the stated nonzero divisors. Thus the position coefficients are smooth including the pole, with Gram remainder of order fifteen. The waist coefficients and stability of the strict normal layer prove the remaining assertions. No step takes a profile limit as the amplitude varies.
