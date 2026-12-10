# One signed linear boundary test for both complete positive receivers

Take the [same spatially closed solution](R634-closing-the-spatial-period-on-the-physical-two-turn-annulus.md) and cuts in its strictly positive collars sufficiently close to their respective real turns. Use the two positive receiving disks with the [full prescribed relative spectrum](R634-the-full-relative-spectrum-and-all-axial-tensors-on-both-real-wings.md), at cuts avoiding zeros of that spectrum. The disks and body here use one metric. Equality of the two complete Cauchy shapes is equivalent to a **single scalar inequality** whose two integrands are linear in the respective angular and mixed curvature discrepancies. The weights use only the incoming body and the rotational shape. The lower bound is independent of the distance of the cuts to the turns. In particular there is no requirement of a uniform ellipticity constant for the receivers in this test.

Use at each cut the outward polar frame of its own disk and positive normal convention. Write
$$
 S=\begin{pmatrix} A&B\\ B&C\end{pmatrix},\quad h=(A+C)/2,\quad
 x=(A-C)/2,\quad y=-B,\qquad
 d^2=(x-x_0)^2+y^2 .
$$
Here $x_0=(K/C_0-C_0)/2$ and $C_0=\sqrt{1-u^2}/w$ are the rotational data of the cut. Thus $d$ is the physical size of the relative traceless coefficient, without a conformal factor. Subscript $b$ denotes the incoming body. Put $\Delta S=S-S_b$, and use the same subtraction for any of its entries. Define two known **real** weights
$$
 W_C=h_b(x_b-x_0),\qquad W_B=(h_b-x_0)y_b.
$$
Write $\langle\cdot\rangle$ for normalized physical angular measure and use the sum over both ends. Then for any two positive disk solutions with $d\le d_b$ pointwise,
$$
 \mathcal P=\sum_e\langle W_C\Delta C+W_B\Delta B\rangle_e
 \ \ge\ .0125\sum_e\langle\|\Delta S\|_{\rm F}^2\rangle_e
       +.05\sum_e\langle d_b^2-d^2\rangle_e .
 \tag{1}
$$
In particular the two genuine receivers, which have $d=d_b$, match fully if and only if $\mathcal P\le0$. Every coefficient in the test is specified before reading the receivers. Neither the radial curvature of the unknown disks nor their phase lifts need to be measured.

## Strict margin on the actual annulus

At a turn the [physical shape bounds](R634-the-spatial-frames-and-curvatures-of-one-closed-angle-annulus.md) and the underlying scalar bounds give
$$
 C_b\ge .386/\sqrt{4.426}-.082571>.100,\qquad
 C_0>\sqrt{1-.391^2}/1.726>.53.
$$
Here the $.386$ bound is on the opposite of the angular scalar Hessian entry minus the metric in the R607 comparison. It is divided by the support before applying the true shape error. Meridional reversal does not change either diagonal entry. At the turn $K=0$, so $x_0<-.265$. By continuity and compactness we may take both positive collars with $C_b>.100$ and $x_0<-.25$. These bounds also hold on the corresponding limiting circles.

At fixed angle Gauss gives $h^2=K+x^2+y^2$ with the positive square root and hence $(\Delta h)^2\le(\Delta x)^2+(\Delta y)^2=:D^2$. Subtract the relative spectra:
$$
 d^2-d_b^2=2h_b\Delta h+(\Delta h)^2-2x_0\Delta x.
$$
With $C=h-x$ and $B=-y$ this gives the exact identity
$$
 2(W_C\Delta C+W_B\Delta B)
 =(h_b-x_0)D^2-(x_b-x_0)(\Delta h)^2
       +C_b(d_b^2-d^2).
 \tag{2}
$$
Indeed substitute $h_b\Delta C=-(h_b-x_0)\Delta x+
 (d^2-d_b^2-(\Delta h)^2)/2$ and use
$2[(x_b-x_0)\Delta x+y_b\Delta y]=d^2-d_b^2-D^2$.
The first two terms on the right of (2) dominate $\min(h_b-x_0,C_b)D^2\ge .100D^2$. Finally $\|\Delta S\|_{\rm F}^2=2(D^2+(\Delta h)^2)\le4D^2$. This proves (1). The same computation at $K=0$ applies directly to nonnegative rank-one tensors. No bound for $K^{-1}$ occurs.

In the converse direction continuity turns a zero $L^2$ discrepancy into pointwise agreement on both full circles. The radial entry is included. Angular integration of the common frame and position equations after alignment at a point then gives exactly the common second-order gluing as in the [full disk problem](R634-complete-threefold-positive-disks-for-the-nonlinear-middle-traces.md). The condition is on the two true outputs. It does not assert a sign upper bound for these outputs.

## Physical observations of finite order

Let $M$ be the combined two-end $L^2$ norm of $\Delta S$ in Frobenius norm. For any trigonometric approximations $W^{(n)}$ to the two known weight pairs, write $b_n$ for their combined vector $L^2$ error and $p_n$ for the measured signed functional with those weights. Cauchy–Schwarz gives
$$
 .0125M^2\le p_n+b_nM,\qquad
 M\le40\left(b_n+\sqrt{b_n^2+.05p_n}\right).
$$
In particular $p_n\le0$ alone implies $M\le80b_n$. For ordinary Fourier truncations $b_n\le C e^{-\rho n}$ for some $C,\rho>0$ uniform on sufficiently small fixed collars, since the **incoming** angular data have a common analytic width through both turns. The angular factors of the symmetry are just the actual physical ones, so only the constant and cosines $3j$ in $C$ and sines $3j$ in $B$ enter. No angular tail bound on either positive receiver is needed for this implication. For a fixed pair of cuts an unbounded sequence of such nonpositive observations on the full-spectrum receivers would give exact equality. Conversely if $M>0$, every sufficiently high truncation must have positive sign. Arbitrary finite point interpolation by varying disks gives no such observation.

One may also test the complete **weak** radial Codazzi fluxes. In a polar arclength coordinate $r$ with $g=dr^2+a^2d\theta^2$ the identities are
$$
 (aC)_r=B_\theta+a'A,\qquad (a^2B)_r=a A_\theta .
$$
Given any smooth radial cutoff $\chi$ equal to zero near the pole and one at the desired rim $R$, integration by parts therefore evaluates the unknown part of the functional as
$$
 \langle W_C C+W_B B\rangle_R
 =\int_0^R\left\langle
 \frac{\chi'a W_C C+\chi(a'W_C A-(W_C)_\theta B)}{a(R)}
 +\frac{\chi'a^2 W_B B-\chi a(W_B)_\theta A}{a(R)^2}
 \right\rangle dr .
$$
This version uses only undifferentiated interior disk curvatures against smooth tests. It has the same normalization as (1). It is also continuous under bounded locally uniform convergence of shapes on the open disks, by dominated convergence. Thus a sequence of receivers giving exact matching on denser and denser point sets with bounded curvature cannot remove a strict positive limiting value of this observation merely by fitting those samples.
