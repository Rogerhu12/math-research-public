# R1528. A smaller sufficient angular cutoff on the revised four-mark torus

**Proved conditional estimate.** On the two-wave radius-$2/5$ material torus of R1285, $N=3350$ (6701 real angular coefficient functions per longitudinal section) suffices for a full three-Gram error below $9.98\cdot10^{-7}$ under the same reach and continuation hypotheses used in R1285, Section 9. A second sufficient target uses $N=3750$ and permits all-time reach $.2801$. On the original four marked world paths the exact minimax material quotient already clears $.2D_0$ at $\alpha=\arccos(4/17)$, where R1286 also gives image noncongruence for a whole-metric candidate. The approximation inequality is the classical second-order Bohr--Favard inequality. The application concerns the specified torus.

## Fixed hypotheses

Keep the actual initial embedding $X_0$, its full metric $g_0=H_0^2\,ds^2+\rho^2\,dv^2$, $\rho=2/5$, the comparison speed $H(s,v,t)$, its physical time interval and the four marked world paths of R1285. Write $p=(1-\eta)H+\eta H_0$, with $1-10^{-8}\le\eta\le1$. Suppose there is an actual strongly spatial-$C^2$ continuous movie of closed $C^2$ embeddings with the exact transverse and mixed rows, so its metric is $h^2\,ds^2+\rho^2\,dv^2$, $h=|F_s|>0$. It has initial map $X_0$ and retains the four prescribed world paths. Assume at every longitudinal position and physical time the Fourier coefficients in the $2\pi$-periodic material angle $v$ of $h-p$ vanish at every integer $|k|\le N$. These are entire functions of position and time, with $2N+1$ real coefficients per section. No finite Fourier support of the embedding is assumed.

The pointwise principal-curvature bound from surface reach $r$ and the actual Gauss equation for this orthogonal metric give $h_{vv}=-\rho^2 K h$, hence $|h_{vv}|\le B h$ with $B=(\rho/r)^2$. This also holds for $C^2$ embeddings: the tangent frame $F_s/h,F_v/\rho$ is $C^1$, its connection along $v$ vanishes, and its connection coefficient along $s$ is $-h_v/\rho$. The distributional frame curvature equation gives the displayed equality to the continuous extrinsic Gauss determinant. Integration twice in $v$ and continuity give the ordinary second angular derivative on each circle. All estimates below apply at every $(s,t)$.

## Periodic estimate and constant

For a real $2\pi$-periodic $C^2$ function $d$ with vanishing Fourier coefficients at $|k|<m$, $m\ge1$, one has
$$
 \|d\|_\infty\le J_m\|d''\|_\infty,\qquad J_m=\frac{\pi^2}{8m^2}.
$$
Here is a proof of the classical inequality in the normalization needed here. Use normalized angular integration and convolution. The even periodic kernel $B_2(x)=\pi^2/3-\pi x+x^2/2$ on $0\le x\le2\pi$ has mean zero and Fourier coefficients $1/k^2$ for $k\ne0$, by two integrations by parts. Thus $d=-B_2*d''$.

On $0\le x\le\pi$, put $y=\cos x$. In this variable the kernel is $2\arcsin^2\!\sqrt{(1+y)/2}-\pi^2/6$. Its derivatives of every positive order are strictly positive on $-1<y<1$. Indeed the power series of $\arcsin z$ has positive odd coefficients at every odd degree, so that of $\arcsin^2\sqrt{w}$ has strictly positive coefficients at every positive integer degree. Let $P(y)$ interpolate the kernel at the $m$ points $y_j=\cos((j+1/2)\pi/m)$, $0\le j<m$, with degree at most $m-1$. The real interpolation remainder has the sign of $\prod_j(y-y_j)$, which is the sign of $\cos(mx)$. The assertion extends by evenness and periodicity to the whole circle up to zero-measure nodes and endpoints. Orthogonality gives $P(\cos x)*d''=0$ and $\int P(\cos x)\operatorname{sgn}\cos(mx)\,dx=0$. Consequently the normalized $L^1$ norm of $B_2(x)-P(\cos x)$ is
$$
 \left\langle B_2,\operatorname{sgn}\cos(mx)\right\rangle
 =\frac4{\pi m^2}\sum_{j=0}^\infty\frac{(-1)^j}{(2j+1)^3}
 =\frac{\pi^2}{8m^2}.
$$
The first equality after the pairing follows by computing the cosine coefficients of the sign function, or by $L^2$ orthogonality against the absolutely convergent Fourier series for $B_2$. To evaluate the sum, integrate $B_2(x)=2\sum_{k\ge1}\cos(kx)/k^2$ from zero to $\pi/2$. The explicit polynomial integral is $\pi^3/16$, twice the required sum. Convolution with the interpolation remainder proves the estimate. For historical attribution see Jean Favard, *Sur l'approximation des fonctions périodiques par des polynomes trigonométriques*, C. R. Acad. Sci. Paris **203** (1936), 1122–1124.

## Application on the complete material domain

Use $m=N+1$, $d=h-p$ and the constants of R1285, Section 9. They satisfy $H_0>.5999$, $\|H-H_0\|_\infty<.957$, $\|p\|_\infty<1.401$ and $\|p_{vv}\|_\infty<.401$. If $J_mB<1$, absorption gives
$$
 \|h-H_0\|_\infty
 < J_m\frac{1.401 B+.401}{1-J_m B}+.957\cdot10^{-8}=:a .
$$
Indeed $\|d''\|_\infty\le B(\|p\|_\infty+\|d\|_\infty)+\|p_{vv}\|_\infty$. The relative Gram operator is diagonal in the $g_0$-orthonormal material frame and its whole error is bounded above by $2a/.5999+(a/.5999)^2$.

For reproducible rational bounds let $J^+=(22/7)^2/(8m^2)>J_m$. Each expression is increasing in $J,B$ in the specified positive range. In the following table all decimal endpoints denote exact rationals. The direct arithmetic uses $a^+=J^+(1.401 B^++ .401)/(1-J^+B^+)+.957\cdot10^{-8}$.

| $r$ | $N$ | $B^+$ | $a^+$ below | $2a^+/.5999+(a^+/.5999)^2$ below |
|---|---:|---:|---:|---:|
| $.317$ | 3350 | $1.593$ | $2.991\cdot10^{-7}$ | $9.98\cdot10^{-7}$ |
| $.2801$ | 3750 | $(4000/2801)^2$ | $2.956\cdot10^{-7}$ | $9.86\cdot10^{-7}$ |

In both rows $J^+B^+<10^{-6}$. These rational inequalities can be checked without trigonometric evaluation or floating output, for example by the following literal Python fragment.

~~~~python
from fractions import Fraction as Q

for N, B, a_limit, g_limit in (
    (3350, Q("1.593"), Q("2.991e-7"), Q("9.98e-7")),
    (3750, Q(4000, 2801)**2, Q("2.956e-7"), Q("9.86e-7")),
):
    J = Q(22, 7)**2 / (8 * (N + 1)**2)
    assert J * B < Q("1e-6")
    a = J * (Q("1.401") * B + Q(".401")) / (1 - J * B) + Q("9.57e-9")
    z = a / Q(".5999")
    assert a < a_limit and 2*z + z*z < g_limit
~~~~

The initial whole diameter satisfies $D_0<2.800025$ by R1285 (19), so even $.2801>D_0/10$. On a full candidate the R1285 marks already give the terminal material lower bound $\sqrt{.3929}>.2D_0$. R1286 gives qualitative image noncongruence in either row, and a terminal image gap at least $10^{-4}$ if terminal reach is at least $.30$. The next calculation uses the maximum error itself and identifies an earlier sufficient phase.

## Exact four-mark displacement throughout the physical second stage

This computation also applies directly to the actual small-$\eta$ movies constructed in R1285, since their marked world values were retained exactly. Let $0\le\alpha\le\pi/2$, $x=1-\cos\alpha$, $u=\rho\sin\alpha$ and $b_\alpha=1-.27x$. By R1285 (21), (58), after one common translation in the target, the initial and current marked configurations are
$$
 P_{\sigma\delta}=\sigma p_\delta e_x,\quad
 Q_{\sigma\delta}=\sigma q_\delta e_x+\delta u e_z,\qquad
 p_\delta=1-\delta\rho,\quad q_\delta=b_\alpha-\delta\rho\cos\alpha,\qquad
 \sigma,\delta\in\{-1,1\}.
$$
Both $p_\delta$ and $q_\delta$ are positive throughout the stage. Write the marked discrepancy as the infimum over $R\in O(3)$ and $a\in\mathbb R^3$ of the largest of the four errors $|Q_{\sigma\delta}-RP_{\sigma\delta}-a|$. For each fixed $\delta$ its squared maximum over $\sigma$ bounds the average of the two squared errors, which is
$$
 |q_\delta e_x-p_\delta R e_x|^2+|\delta u e_z-a|^2
 \ \ge\ (q_\delta-p_\delta)^2+(\delta u-a_z)^2 .
$$
Taking $Re_x=e_x$ and $a=a_z e_z$ attains these bounds simultaneously at both signs of $\sigma$ and both signs of $\delta$. Hence the squared discrepancy is exactly the minimum over $a_z$ of the maximum of
$$
 .13^2 x^2+(u-a_z)^2,\qquad .67^2 x^2+(-u-a_z)^2 .
$$
When $\alpha>0$, the two parabolas intersect at $a_z=-.108x^2/u=-.27x^2/\sin\alpha$. This lies in $[-u,u]$ since $|a_z|/u=.675x/(2-x)\le.675$. On that interval the first parabola is decreasing and the second increasing. Outside it both decrease towards the interval, so the intersection is a global minimizer. For $\alpha=0$ the minimum is zero at $a_z=0$, the continuous limit of the displayed translation. Substituting the intersection gives the exact squared four-label quotient
$$
 C_4(\alpha)^2=.32x+\frac{.1458x^2}{2-x}.
$$
It increases strictly with $x$. In particular the true R1285 four-mark terminal value is $\sqrt{.4658}>.68249$ even on the existing locally corrected movies. The full-surface marked discrepancy dominates this subset value.

For the finite physical phase $\alpha_*=\arccos(4/17)$ one has $x=13/17$ and $C_4(\alpha_*)^2=186667/595000>(112001/200000)^2$. Indeed the difference after cross multiplication is $2866719405000>0$. By R1285 (19), $D_0/5<2.800025/5=112001/200000$. At that same phase the two meridian-pair midpoints are a distance $2b_{\alpha_*}=1349/850<7/4$ apart. Thus any genuine whole-domain common-metric candidate attaining this original phase at the stated one-part-per-million tolerance already has the required material displacement there. By the opening theorem of R1286 its image there is incongruent to the initial one. In particular its Hausdorff quotient is positive: a sequence of isometries taking two compact nonempty images to Hausdorff distance tending to zero has bounded translations and hence a convergent subsequence. If reach there is at least $.30$, R1286 further gives the explicit lower bound $10^{-4}$. The qualitative image criterion requires no extra $.30$ reach assumption.

This finite phase is an additional sufficient physical target. If one constructs a movie only up to that phase, its restricted physical interval must be retained on refinement and its whole restricted path must meet all geometry and metric conditions. The original full $[0,1]$ input and its existing continuation obligations are separate. The exact marked calculation does not provide a projected or full common-metric continuation to $\alpha_*$.

The demonstrated R1285 continuation still lies only on an unspecified interval near $\eta=0$. Neither target above supplies an embedding at the required $\eta$, a right-inverse bound along a long continuation, or frozen-input refinement. The earlier $N=12000$ target and every original computation remain in their original scope.

Sources: [R1285, especially (19), (23), (44), (61)–(63)](R1285-a-closed-inner-loop-thickness-obstruction-and-a-revised-thick-torus-with-four-controlled-material-marks.md), Git blob 941596524cd51e7da87c50b1a20a211f861489d8. [R1286, four material marks and quantitative image gap](R1286-four-material-marks-certify-a-quantitative-image-gap-on-the-thick-sinusoidal-torus.md), Git blob 0ed085db92d799516cffb5fd5d8e6a52b40fdd56.

Original complete proof input: Git blob dea21e4c7231cb804e55adcfce1eda8aa7dbf6be (10762 UTF-8 bytes). The rational comparisons were checked by exact integer arithmetic during derivation; publication executes no scientific solver or old continuation budget.
