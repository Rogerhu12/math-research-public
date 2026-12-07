# An analytic waist with an explicit metric budget for the full moving panel

The finite panel can travel on a real analytic waist with no constant-curvature open arc. This removes one regularity restriction when seeking an entire static carrier with a rotational intrinsic metric. The physical panel retains diameter $2.08$, depth $.055$, and material travel $4.00$. Its geometry and its first form can be written directly on the moving waist. There is also a single positive-width analytic Cauchy development of an entire periodic circle through a change from negative to positive Gaussian curvature.

## The changed material curve

Use the unit-speed [changed strong-arc racetrack](R940-the-first-saddle-shoulder-of-a-thick-circular-seat-has-a-quantitative-characteristic-range-and-the-full-changed-arc-develops-through-the-weak-wavefront.md) with period $P$, positive periodic curvature $\kappa$, $1/300\le\kappa\le1.043093$ and both original mirrors. For a centered real Gaussian $Z$ of standard deviation $\eta$, set $\kappa_\eta(s)=\mathbb E\,\kappa(s-Z)$, using the periodic extension on the full real line. This is an entire periodic function with Fourier multiplier $\exp(-\eta^2(2\pi j/P)^2/2)$. Its mean curvature integral remains $2\pi$ and $\kappa_\eta$ retains half-period and both mirrors. The unit tangent with this turning speed obeys $T(s+P/2)=-T(s)$, hence its integral gives an actual closed embedded strictly convex curve $\Gamma_\eta$. The heat multipliers are all positive and the original curvature is nonconstant. Therefore $\kappa_\eta$ is nonconstant on every nonempty open interval. It remains between the same two positive real bounds.

In the previous notation $\theta(0)=0$, $\theta'=\kappa$. The source gives $|\kappa'|\le70$. On the strong interval this follows by differentiating $1-.08(1-x^2)^5(1-13x^2)$ and using $s_*>1.5$. In the $.12$ transition write $z\in(0,1)$, $F=(1+\exp(1/z-1/(1-z)))^{-1}$. For $z\in[1/4,3/4]$ the bound follows from $F(1-F)\le1/4$ and $1/z^2+1/(1-z)^2\le32$. For $z\le1/4$ bound $F$ by $\exp(4/3-1/z)$ and use $t^2e^{-t}\le16e^{-4}$ for $t\ge4$. Reflection treats the other end. The original angle extended by its linear winding is odd and its heat regularization fixes angle zero. Consequently
$$
\|\theta_\eta-\theta\|_\infty\le35\eta^2,\qquad
|A_\eta-A|,\ |b_\eta-b|\le35(P/4)\eta^2 .
$$
At $\eta=.005$ each halfwidth change is below $.00414$. The two unchanged material marks on the strong axis stay outside the moving panel in material coordinates. Their initial half-separation is $A_\eta$; after shifting by $4.00$, symmetry and unit speed bound their half-separation by $\sqrt{b_\eta^2+(P/4-4)^2}$. Thus their all-orthogonal-poses displacement lower bound exceeds $2.88757-.00828=2.87929$. These marked points require the full intrinsic action on the as-yet-unfilled body.

## The actual moving panel and all three metric entries

Write $a=1.04$, $c=P/4-2$, and on the cylindrical chart $|\ell|\le1.08$ set
$$
 h(s,\ell)=.055\left(1-\frac{(s-c)^2+\ell^2}{a^2}\right)_+^4 .
$$
For every shift $t\in[0,4]$, the literal spatial patch is
$$
X_t(s,\ell)=\bigl(\Gamma_\eta(s+t)-h(s,\ell)n_\eta(s+t),\,\ell\bigr),
$$
where the planar vector occupies the horizontal coordinates and $n_\eta$ points out. On a neighborhood of the boundary of the chart this is the unmodified translating cylinder. In $(s,\ell)$ coordinates its actual Gram matrix is
$$
g_t=\begin{pmatrix}(1-h\kappa_\eta(s+t))^2+h_s^2&h_s h_\ell\\h_s h_\ell&1+h_\ell^2\end{pmatrix}.
$$
Every point where $h\ne0$ stays at least $.06$ in arclength from the ends of the former length-$6.20$ circle. Even the sweep enlarged by $.02$ on both ends has clearance $.04$. At $\eta=.005$ this is at least eight standard deviations. The upper normal-tail bound $2\exp(-8^2/2)/(8\sqrt{2\pi})<1.27\,10^{-15}$ gives
$$
0\le\kappa_\eta-1/300<1.4\,10^{-15},\qquad |\kappa_\eta'|<9\,10^{-14}
$$
through that enlarged interval. The first inequality uses the full positive curvature range and the second the global derivative bound. For the physical time-dependent metric one has $g_0\ge(1-h\kappa_\eta)^2 ds^2$ as quadratic forms, since $g_0=(1-h\kappa_\eta)^2ds^2+d\ell^2+dh^2$. It follows directly that
$$
|g_t-g_0|\le 2\,10^{-16}\,g_0.
$$
This is a fixed local target $g_0$ and an estimate for each actual time. A smooth complete bare carrier realizing the exterior rotational metric would combine with this chart by the literal shared open coordinates.

The original carrier's convex hull survives this inward replacement whenever the carrier contains the inward panel and its given cylindrical chart. Each point removed from the cylinder is between two retained points on the same vertical generator. For a closed carrier with reach above $.055$, the new points lie inside the original solid. Distinct shifts give distinct removed open subsets of the cylindrical band. If the carrier's convex hull has finite Euclidean symmetry group, only finitely many shifts can yield a surface congruent to the initial decorated image. The argument uses the full moving panel. Quantitative thickness of the completed family depends on the actual exterior and on the attachment estimates. The interval certificate for the former exactly circular waist does not directly price the new exterior.

## An entire analytic curvature-type transition at a regular circle

At either outgoing edge retain the cylinder's analytic periodic Cauchy functions $k=\kappa_\eta$, $m=0$, $V=e_y$. For parameters $a_0$ near zero choose
$$
K(v;a_0)=v^2(v-a_0),\qquad J''=-KJ,\qquad J(0)=1,\quad J'(0)=0 .
$$
In this paragraph $a_0$ is the type-change position and is unrelated to the panel radius. With $\alpha=J'/J$ the equations are
$$
n=(K+m^2)/k,\qquad k_v=J^{-1}m_s+\alpha(n-k),\quad m_v=J^{-1}n_s-2\alpha m .
$$
These equations are solved for the transverse Cauchy derivatives and are real analytic in $(s,v,a_0,k,m,k_s,m_s)$ when $Jk>0$. Cauchy–Kowalevsky applied with $a_0$ as an additional independent variable with no derivative on the right, followed by finite periodic covering and uniqueness on overlaps, gives a *uniform* real neighborhood $0\le v<e$, $|a_0|<e$ at every angle. Shrink $e$ to keep $k>0$. For any fixed $0<a_0<e/3$ this is one actual solution on $0\le v\le2a_0$. Its curvature is negative for $0<v<a_0$ and strictly positive for $a_0<v\le2a_0$. Gauss–Weingarten integration is periodic from the completely closed initial frame. Both first and second spatial traces match the hard flat cylinder since $K(0)=m(0)=J'(0)=0$. At $v=2a_0$, the full angular Cauchy datum has $k>0$ in one open positive-curvature region. This existence statement does not assign a numerical value to $e$ or realize the remaining disk to the pole. A large positive-cap development would require quantitative control of the unstable elliptic continuation as well as the full physical diameter and normal tube.
