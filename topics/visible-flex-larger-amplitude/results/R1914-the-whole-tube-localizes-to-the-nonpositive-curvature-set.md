# R1914. For the balanced sphere only the nonpositive-curvature set needs a quantitative support test

**Proved.** There is a localization of the whole-surface reach test on the actual R1808 metric. The complete positive disk and every other elliptic component drop out of the global two-point test. This uses a sign on the *initial* surface and a second-variation argument. The principal curvature bound still applies everywhere.

## A closed-surface criterion

Use $S=dn$ for the outward unit normal, so a round sphere has positive curvatures. Take a connected compact closed surface immersed by a family $P_t$ continuous in spatial $C^2$, starting at an embedded surface with $P_0\cdot n_0>0$. Assume the same material metric $g$ throughout. Write $K$ for its Gaussian curvature. Suppose

1. $S_0$ is positive definite wherever $K>0$.
2. A fixed-point-free material involution $\iota$ gives $P_t\circ\iota=-P_t$.
3. Everywhere and at all times $\|S_t\|\le 1/R$. On $\{K=0\}$ require $P_t\cdot n_t>0$.
4. At each time some symmetric positive definite **constant matrix in space** $W$ satisfies
$$
       P_t\cdot W n_t\ \ge\ R\, n_t\cdot W n_t
                  \qquad\text{only on }\{K\le 0\}.                  \tag{1}
$$

Then every $P_t$ is an embedding with reach at least $R$. The involution is dispensable if one knows instead that the surfaces avoid the origin. No continuity in the choice of $W$ is required.

First work at a time of strict ordinary radial support. Radial projection to the unit sphere is a local diffeomorphism, hence a covering by compactness and surjectivity, hence a diffeomorphism. This proves embedding and fixes the normal orientation. Each material point with $K>0$ retains a positive definite shape operator by Gauss and continuity, since neither eigenvalue can cross zero.

For an intrinsic minimizing curve of length $d\le\pi R$, the unit tangent has ambient turning speed at most $1/R$. Project onto the tangent at the midpoint and integrate $\cos(|s-d/2|/R)$ to obtain chord length at least $2R\sin(d/(2R))$. Minimizers are geodesics with the required regularity, in particular in the smooth metric used below.

Suppose a pair at distance $d\ge\pi R$ has chord below $2R$. Minimize chord length on this compact set of pairs. The minimizing length $\ell$ is positive and the constraint is inactive by the preceding comparison. The chord is perpendicular to both tangent planes. Its open segment contains no other surface point. Indeed the two shorter chords to such a point would each have intrinsic length below $\pi R$ by minimality. Their lengths $a,b$ would then give
$$
 d\le 2R\left(\arcsin(a/(2R))+\arcsin(b/(2R))\right)<\pi R
$$
by $a+b=\ell<2R$ and superadditivity of $\arcsin$ on this range. Thus at the minimizing pair $P,Q$ the normals are opposite, by separation into the interior and exterior of the embedded surface and transversality at both ends. Positive radial support implies $(P-Q)\cdot n_P>0$, so $P-Q=\ell n_P$.

Vary the two points independently on geodesics with initial velocities $u,v$ in their common ambient tangent plane. The second derivative of half the squared distance is
$$
       |u-v|^2-\ell\big(\langle S_Pu,u\rangle+
                                 \langle S_Qv,v\rangle\big)\ge0 .    \tag{2}
$$
Putting $u=v$ shows $S_P+S_Q\le0$. If either point had positive Gaussian curvature, its shape operator would be positive definite. The other would be negative definite, giving it positive Gaussian curvature too and contradicting its preserved orientation. Both points therefore have $K\le0$. Applying (1) at the two ends and adding gives
$$
                 \ell n_P\cdot W n_P\ge2R\, n_P\cdot W n_P ,
$$
a contradiction. We have the intrinsic chord inequality for every chord shorter than $2R$, and Theorem 1 of Boissonnat, Lieutier and Wintraecken as used in [R1890](R1890-the-actual-graph-cap-reach-is-its-minimum-principal-radius.md) gives the claimed reach.

To propagate ordinary radial support, suppose it first vanishes at time $\tau$. All the preceding chord bounds at earlier times pass to the limit for each fixed material pair. In particular a distinct pair cannot coincide. By inversion the origin is avoided. At a minimum zero of $P_\tau\cdot n_\tau$ its differential is $\langle P_\tau,S_\tau(\,\cdot\,)\rangle=0$. At a nonparabolic point this makes $P_\tau$ normal, hence zero by the vanishing support. The alternative $K=0$ violates hypothesis 3. This contradiction finishes the continuation. The argument does not assume that every immersion in the family is already embedded.

There is a further optional restriction on pairs needing (1). The full quadratic form (2) requires $I-\ell S_P$ and $I-\ell S_Q$ positive definite, since a null direction in either diagonal block would contradict the nondegenerate mixed block. Its Schur complement imposes
$$
                S_Q\le -S_P(I-\ell S_P)^{-1} .
$$
In particular a pair with positive sum of mean curvatures is excluded without a weighted support comparison. The tests on the parabolic locus for continuation still apply.

## Sign of the actual mother

Use WORD=0 and the R1808 interval of shears with $b=.004$, $1.76\cdot10^{-6}\le d\le6.68\cdot10^{-6}$. On the aligned initial northern shoulder $0\le x\le3.2$ put $N=P_q\times P_x$. The new enclosure proves $P\cdot N>0$ and $-P_{qq}\cdot N>0$ on the **entire** shoulder. Consequently at $K>0$ the shape operator with the outward orientation is positive definite. Inversion gives the other half. The complete upper cap is a strictly concave graph over its horizontal projection by [R1878](R1878-true-complete-graph-caps-from-the-balanced-latitude-through-the-pole.md). In the aligned coordinates the initial pole lies on the vertical axis at positive height. Indeed $X$ there has positive third component and vanishing horizontal component, $Y$ vanishes and the linear alignment leaves that horizontal component zero. Every upper tangent plane supports the graph at least as high as this pole in the upward normal direction. Thus ordinary radial support is positive throughout the upper disk. Its outward shape operator is positive by the graph and $K>0$. Inversion yields the lower disk with the same curvature signs.

Here are the directed lower bounds on unnormalized quantities. The meridian index is $640x$.

| Range | Accepted angular boxes | $-P_{qq}\cdot N$ | $P\cdot N$ |
|---|---:|---:|---:|
| 0–512 | 6681 | $3.44\cdot10^{-8}$ | .1509 |
| 512–1024 | 2848 | $7.51\cdot10^{-6}$ | .0471 |
| 1024–1536 | 1392 | $2.10\cdot10^{-5}$ | .0455 |
| 1536–2048 | 512 | .1842 | .2068 |

Run 48761417132 with [the direct sign test](../scripts/r1914/shoulder.py) uses WORD=0, PART=waist, SECTION=0 through 3 and the pinned R1736 and R1600 dependencies supplied by its workflow. Use the original 128-bit Arb march in the physical coordinate with step $1/640$. The polynomial profile, its perturbation and its height integral are evaluated on every slab. For each physical derivative take the average vector $X$ and difference $Y$ of the R1898 formulas and apply the R1836 linear alignment to $X+Y,X-Y$ in their common moving axes. This is done separately for the position and five derivatives, with no differencing. Split $q\in[0,\pi]$ recursively, bisecting a meridian interval if needed. Reflection covers the other half. Every accepted box used the first attempted test, the angular sign. Neither fallback was used. The columns are minima over accepted intervals, including any accepted subintervals of a subsequently refined slab.

## Consequence for the actual joining problem

In a successful exact isometric continuation preserving inversion, all positive regions retain this sign. Conditions (1) and ordinary support on the parabolic locus concern only the remaining shoulder calculation, since R1878 has $K>.111$ on the two entire disks. For $R=.33134$ one may use the old $W=\operatorname{diag}(1,1,.12)$ if it passes on the nonpositive part. A rim estimate of 2.914 in [R1898](R1898-a-variable-interior-curvature-bound-for-the-whole-balanced-disk.md) controls the required principal bound on the disks. There is no cap-to-shoulder or cap-to-cap distance grid left under these hypotheses. Their validity on a full motion is not asserted. For an approximate path one would have to establish the signs, curvature, parabolic and support tests on its actual surfaces. A uniform first-form error alone does not preserve the sign of Gaussian curvature.

The four output archives from the sign test have the following identifiers and SHA256 values in section order.

- 16509672618  c2c1c73870a17242ed2994ac84c5a1dea7512cddf560deca218d69c97abef9cb
- 16510722371  ed32b1373018eaf1d2d6bc731cd50b86d69f1724c75fd5baedd89a33eb3415f1
- 16509687673  f99ea36042ab16e59c602c520c351bb3bcd6f6b9b6c58583f95ee28cd3a3b7d4
- 16510292807  2962e76e7602624c302bfa9e994a71ec6ffdfdb0f61f33a15d94bfb17a601bb5
