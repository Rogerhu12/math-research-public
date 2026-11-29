# Exact support extrema of the R351 curve and its finite inlet in a toroidal construction

Session Astra-visible-flex-3f95e8ce-20261129. The curve, two moving shoulder patches and two physical arms are the ones in R351. The finite positive sleeve below uses the literal R358 data.

## Exact extrema on the material curve

Let $v$ be the outward normal angle on a half-sector of the R351 curve, $0\le v\le U=\pi/3$. Write $h(v)=\Gamma(v)\cdot N(v)$ and $r(v)=1/\kappa(v)$. The material definition of R351 makes $\kappa$ nondecreasing on this interval. Since $v$ increases with arclength, $r'(v)\le 0$. The usual normal-angle decomposition, obtained by differentiating $h$, gives
$$
\Gamma=hN+h'T,\qquad h+h''=r.
$$
Both endpoints are radial symmetry axes, so $p=h'$ vanishes there. In the interior it solves
$$
-p''-p=-r'\ge0.
$$
The Dirichlet Green kernel of this operator is
$$
G(v,w)=\frac{\sin(\min(v,w))\sin(U-\max(v,w))}{\sin U}\ge0.
$$
The derivative jump is $-1$ and both Dirichlet boundary values vanish. Therefore $p\ge0$. Also $(|\Gamma|^2)'=2p(h+h'')=2pr\ge0$. With $A_*,B$ the true radial values from the R351 moment construction, all six half-sectors consequently obey
$$
\min \Gamma\cdot N=A_*>.90295047326478,\qquad
\max |\Gamma|=B<1.10340656691 .
$$

## Existing genuine mother and moving shoulders

Use the R347 axial function $\Lambda$, the ordinary horizontal polar unit vector $e_\rho$ and the vector field
$$
W_R=(\rho-R)e_\rho+\Lambda(z)e_z .
$$
R351 bounds the horizontal material displacement on the central surgery by $.020985$, the horizontal unit-normal change by $.25$ and the axial-to-horizontal normal ratio by $.404$. Applying its actual estimate with the preceding exact extrema gives
$$
\rho>.88196547,\qquad
W_{0}\cdot\nu\ge
\frac{A_*-2(.020985)-B(.25)}{\sqrt{1+.404^2}}>.54252.
$$
The original unmodified central Cauchy portion has the larger R341 bound. In the entire surgery area $\Lambda=0$. Hence $W_R\cdot\nu=(1-R/\rho)W_0\cdot\nu$. The right hand side exceeds $.17344$ at $R=.60$ and $.12422$ at $R=.68$. Each budget exceeds $.115$. The two genuine shoulder charts and their all-phase material locations have not been altered.

The positive finite bare inlet is exactly the R358 payload `5db6aaf166a1e43c03b1afde8d0e62847ca426b552fdb4a8ddf53a554fd67d90` on $[0,1.046]$, with its original implicit $\Gamma$ and masks. The all-angle certificate gives $W_0\cdot\nu>.7841799623$, principal curvature magnitudes $<8.64$ and the original initial-diameter budgets. The comparison $W_R\cdot\nu\ge W_0\cdot\nu-R$ gives $>.1841799623$ for $R=.60$. At its material zero the vertical position is zero: the native vertical displacement and the initial angular primitive are identically zero, as is the exact circular replacement's height. Along fixed $u$ the R358 bound for $g_{ss}=1$ on the bare input yields
$$
|z(s,u)|\le s\sqrt{1+1.865606\,10^{-7}}<1.04600010 .
$$
Consequently $|\Lambda(z)|<.256001$, and $\rho\ge W_0\cdot\nu-|\Lambda|>.52817$. This exceeds $R/2+.115=.415$ throughout the entire literal bare sleeve. The actual shoulder surgery is accounted for separately by the preceding bound.

The remaining upper return annulus needs its own metric and geometry at every point. At $R=.60$ the circular inner cylinder of radius $.45$ has inward radial outward normal and $W_R\cdot\nu=.15$; both offset radii for $|d|<.115$ exceed $.335>.30$. Reflection across $z=0$ at its vertical inward boundary makes one toroidal middle surface. The nontrivial held and quotient motion comes from the two R351 arms in their original phase positions. Completing a new annulus with the same all-phase metric is a separate condition.

[Original R351 curve and shoulder proof](../results/R351-material-arclength-inlet-and-whole-rigid-shoulders.md) · [Original full finite sleeve R358](../results/R358-whole-gentle-donor-and-strict-same-metric-refinement.md) · [True returning cuff](../scripts/3f95_r262_toroidal_return_port.py)
