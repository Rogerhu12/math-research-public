# A radial moment test for one common source on a real family of rulings

Use the [actual transverse line family and its two normal observations](R634-common-curvature-and-the-whole-circle-rulings-at-the-two-material-ends.md). In the flat cone development use positive radius $R$ and angular period $2\pi|m|$. Let a single real curvature source be supported in $a\le R\le b$, with $0<a<b$ strictly between the physical collar radii. Consider one outward line branch crossing these radii, of bearing $\beta$ and signed distance $d$ to the developed vertex, with $|d|<a$. Longitudinal coordinate $s$ is measured from the perpendicular foot. The formula below takes $s>0$; reverse the line orientation for the opposite branch, including the sign of odd moments. Known shifts of the origin of $s$ are ordinary polynomial changes of the three moments.

Put $f(R,\alpha)=\sum_\nu f_\nu(R)e^{i\nu\alpha}$ with $\nu=k/|m|,\ k\in\mathbb Z$. Because $s=\sqrt{R^2-d^2}$ and $\alpha=\beta+\arcsin(d/R)$, the coefficient of $e^{i\nu\beta}$ in the line integral of $s^j f\,ds$ is precisely
$$
 G_{\nu,j}(d)=\int_a^b f_\nu(R) R^j (1-d^2/R^2)^{(j-1)/2}
                    e^{i\nu\arcsin(d/R)}\,dR,\qquad j=0,1,2.             \tag{1}
$$
The affine weight and exit lever arm in the two normal observations are taken *after* computing these moments. At a positive-distance stop the measured $(t,\theta)$ give the actual $(\beta,d)$; no frequency in the physical material angle is discarded.

For each $\nu$ introduce the same moments $\mu_{\nu,q}=\int_a^b f_\nu(R)R^{-q}dR$ for integers $q\ge-2$. Let $c_{\nu,j,n}$ be the coefficient of $z^n$ in $(1-z^2)^{(j-1)/2}e^{i\nu\arcsin z}$. For $j=0$ start with $1,i\nu$ and use
$$
 c_{n+2}=\frac{(n+1)^2-\nu^2}{(n+1)(n+2)}c_n.
$$
Indeed this kernel satisfies $(1-z^2)Y''-3zY'+(\nu^2-1)Y=0$. For $j=1$ the kernel satisfies $(1-z^2)Y''-zY'+\nu^2Y=0$, with the same first two coefficients. For $j=2$ multiply the first kernel by $1-z^2$. Then (1) equals $\sum_{n\ge0}c_{\nu,j,n}\mu_{\nu,n-j}d^n$ for $|d|<a$. A vanishing coefficient supplies zero on the corresponding measured analytic component. There is no division by that coefficient.

Here is the exact joint test at $L^2$ source level. There must be complex moment values with conjugation at opposite frequencies and constants $M_\nu$ with $\sum_\nu M_\nu^2<\infty$ such that for each finite set of coefficients $v_q$
$$
 \left|\sum_q v_q\mu_{\nu,q}\right|^2
 \le M_\nu^2 \sum_{q,k}\overline{v_q}v_k \int_a^b R^{-q-k}\,dR .         \tag{2}
$$
For a compact **metric** source also impose $\mu_{0,-1}=0$, the integral of the curvature change over the cone. The resulting three moment integrals must reproduce the requested physical observations with the true row weights of the accompanying proof. Equations on a smaller measured $(t,\theta)$ window are imposed just there. In (1) evaluate the Taylor series for each mode first, then sum angles. The $L^2$ statements about data are almost everywhere in a transverse compact line chart; additional angle regularity permits ordinary point evaluation.

Necessity is Cauchy–Schwarz. For sufficiency the powers of $1/R$ span a dense subspace of $L^2([a,b],dR)$ by polynomial approximation on the compact interval $[1/b,1/a]$. Equation (2) extends the moment functional and Riesz representation produces a unique radial coefficient of norm at most $M_\nu$. Parseval gives a single real square-integrable source. Since $a>0$, the unweighted radial norm and physical area norm are equivalent. The displayed integral now reproduces the stipulated data. For smooth sources one can enforce the same dual inequalities using $H_0^s(a,b)$ in place of $L^2(a,b)$, with summable squared constants carrying the required angle weights: the Gram on the right uses the $H_0^s$ Riesz representatives of the moment functionals. Requiring all integer orders yields one smooth coefficient field extended by zero; uniqueness at order zero identifies the reconstructions. The compact-metric construction on the cone realizes the resulting smooth zero-integral curvature.

This test concerns assigning a static infinitesimal metric on the actual family of line segments. Applying it to the full residual additionally requires the signed angular loads of the true incident and receiving solutions, or a proved bound on that same full moment functional. Analyticity at the initial time by itself gives neither (2) nor the common-moment identities.
