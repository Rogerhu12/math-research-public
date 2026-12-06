# A complete polynomial residual for the radial-potential bridge

This note fixes the residual used in the current finite-amplitude bridge search. It is an algebraic reformulation and a rule for measuring the **whole** residual; it does not prove a bridge exists. The radial-potential reconstruction and the actual incoming spatial anchor are supplied by [neighboring R1107](../../visible-flex-larger-amplitude/results/R1107-a-radial-elliptic-disk-solves-the-entire-rounded-cup-and-its-marked-spatial-return-is-one-boundary-function.md). The single-harmonic restriction already analyzed in [neighboring R1241](../../visible-flex-larger-amplitude/results/R1241-one-harmonic-radial-potential-forces-a-planar-flat-rim-and-cylindrical-continuation.md) is not imposed here.

## Exact residual and geometry

Use conformal material coordinates, with
$$
g=W(\tau)(d\tau^2+d\theta^2),\qquad W>0,\qquad
u=\frac{W_\tau}{2W},\qquad
k=-u_\tau=\frac{W_\tau^2-WW_{\tau\tau}}{2W^2},\qquad K=\frac{k}{W}.
$$
The scalar unknown is $v=|F-O|^2/2$, with a fixed spatial center $O$. Put
$$
\begin{aligned}
D&=2vW-v_\tau^2-v_\theta^2,\\
A&=2Wv_{\tau\tau}-W_\tau v_\tau-2W^2,\\
B&=2Wv_{\tau\theta}-W_\tau v_\theta,\\
C&=2Wv_{\theta\theta}+W_\tau v_\tau-2W^2,\\
E&=AC-B^2-2(W_\tau^2-WW_{\tau\tau})D.
\end{aligned}
$$
Here $C$ denotes a numerator in this note, not the positive-cap Cauchy observable used elsewhere. Direct differentiation of the conformal metric gives, in its orthonormal frame,
$$
\nabla_g^2v-g=\frac{1}{2W^2}
\begin{pmatrix}A&B\\ B&C\end{pmatrix}.
$$
Consequently the physical Darboux residual is **exactly**
$$
\mathcal F:=\det_g(\nabla_g^2v-g)-K(2v-|\nabla_gv|^2)
=\frac{E}{4W^4}.
$$
This identity avoids differentiating or dividing truncated Fourier quotients when forming the equation. For $D>0$, the outward centered support is $p=\sqrt{D/W}$. With the convention $\partial_iN=-b_i{}^jF_j$, the second fundamental form recovered from the radial potential is
$$
b=\frac{1}{2W^{3/2}\sqrt D}
\begin{pmatrix}A&B\\B&C\end{pmatrix}.
$$
Changing normal changes its sign but not its absolute principal curvatures. The exact quantities needed in a geometry certificate are
$$
|F-O|=\sqrt{2v},\qquad
p=\sqrt{D/W},\qquad
\max(|\kappa_1|,|\kappa_2|)
=\frac{|A+C|+\sqrt{(A-C)^2+4B^2}}{4W^{3/2}\sqrt D}.
$$
The first is a radius bound; twice it is only a sufficient diameter bound. These expressions belong to the same candidate and cannot be combined with better values from a different input or bridge.

## Complete Fourier products and sufficient radial quadrature

Suppose $v$ is an even Fourier polynomial of degree $N$ in $\phi=m\theta$, while $W$ has no angular dependence. Then $E$ has all cosine modes from $0$ through $2N$. Its products must be retained to degree $2N$. Projecting back to degree $N$ discards genuine equations, even when the projected residual vanishes.

On an affine radial piece, suppose $W$ has polynomial degree $d$ and every coefficient of $v$ has degree at most $e$. A safe degree bound for $E$ is
$$
D_E\le4d+2e.
$$
One may use the smaller degree actually obtained from the complete products. Derivatives include the affine-coordinate scale factors. The following rules integrate the polynomial $E^2$ exactly in real arithmetic:

- At least $2N+1$ Gauss--Chebyshev nodes in $x=\cos\phi$, or at least $4N+1$ equally spaced points in a full $\phi$ period. Indeed $E^2$ has algebraic degree at most $4N$ in $x$ and trigonometric degree at most $4N$ in $\phi$.
- At least $D_E+1$ Gauss--Legendre nodes on each radial piece, since $E^2$ has radial degree at most $2D_E$.

These are statements about the unweighted polynomial residual. The rational physical residual $E/(4W^4)$ or a nonpolynomial optimization weight does not inherit polynomial quadrature exactness. Floating arithmetic also needs its own error account. In particular, agreement of two under-resolved grids is not an all-angle or all-radius certificate.

There is a direct conservative continuous bound. If the exact complete expansion on a piece is
$$
E(x,\phi)=\sum_{i,j}e_{ij}T_i(x)\cos(j\phi),\qquad -1\le x\le1,
$$
and $W\ge W_{\min}>0$ there, then
$$
\|\mathcal F\|_\infty\le\frac{\sum_{i,j}|e_{ij}|}{4W_{\min}^4}.
$$
Interval coefficient bounds and subdivision can reduce overestimation. This controls every retained product mode and every radial point. A nonpolynomial incoming trace or candidate requires a separate, justified tail bound; it must not be silently identified with its Fourier fit.

## Boundary data, reconstruction, and the unresolved step

The actual metric entry fixes $W$, $u$, and $k$, hence
$$
W_\tau=2Wu,\qquad W_{\tau\tau}=4Wu^2-2Wk.
$$
The actual complete incoming surface fixes $v$ and its first derivative with the same center and spatial frame. A trial satisfying these values only to fitting precision has not yet matched the incoming surface. At a geodesic waist $W_\tau=0$. The ordinary reflection condition is the complete function $v_\tau=0$. A twisted reflection instead imposes the corresponding full odd-mode value and even-mode normal-derivative conditions; these are not interchangeable with a few vanishing moments.

Even with $E=0$ and $D>0$, a periodic scalar trial on an annulus needs the true incoming frame/position period and the correct spatial anchor before it represents the desired annular immersion. R1107 gives the relevant reconstruction and seam mechanism. A positive-support ordinary waist additionally has the complete polar-angle closure condition; this cannot be inferred from a small equation residual.

The ongoing search measures $\mathcal F$, the full period conditions, support, absolute shape, and complete-image separation on each single candidate. A small nonzero residual is only a diagnostic until an actual inverse or other existence argument pays for its correction, the true input discrepancy, and all tails. The closed-surface existence and the full quantitative acceptance criteria remain open.
