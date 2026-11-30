# R935. A relative-area comparison for two material annuli at finite metric error

Suppose a compact $C^2$ embedded material sphere has pullback metric $h$ and reach at least $\tau_0>0$, and the given positive reference metric satisfies $(1-\eta)g\le h\le(1+\eta)g$ with $0\le\eta<1$. Fix a material point $o$, let $V_g(r)=\operatorname{area}_g B_g(o,r)$, and put
$$
T(a,b)=\tau_0^2[\cosh(b/\tau_0)-\cosh(a/\tau_0)],\qquad
k_-=\sqrt{1-\eta},\quad k_+=\sqrt{1+\eta}.
$$
For $0\le a<b\le c<d$, with $c/k_-<d/k_+$, a necessary inequality is
$$
\frac{(1+\eta)[V_g(b/k_-)-V_g(a/k_+)]}{T(a,b)}
\ \ge\
\frac{(1-\eta)[V_g(d/k_+)-V_g(c/k_-)]}{T(c,d)}.                 \tag{1}
$$
A strictly reversed, rigorously enclosed inequality excludes every realization in this two-sided metric tolerance and reach range. A missed comparison gives no obstruction.

## Proof for the requested regularity

For a smooth complete surface with $K\ge-\tau_0^{-2}$, polar area density along any minimizing ray, divided by $\tau_0\sinh(r/\tau_0)$, is nonincreasing. Before the cut distance this follows by differentiating the Wronskian of the Jacobi density $J$ with the model solution: $[J'j-Jj']'=-(K+\tau_0^{-2})Jj\le0$, with the initial Wronskian zero. Extend the density by zero past the cut point. Integration over all unit directions preserves monotonicity; averaging with positive model weight on the two ordered windows gives
$$
\frac{V_h(b)-V_h(a)}{T(a,b)}\ge\frac{V_h(d)-V_h(c)}{T(c,d)}.
$$
This is the radial relative volume comparison of Cheeger, Gromov and Taylor, §4, equations (4.1)–(4.4), in dimension two. [Primary source, pp. 42–43](https://www.ihes.fr/~gromov/wp-content/uploads/2018/08/536.pdf#page=28)

The metric bounds give $k_-d_g\le d_h\le k_+d_g$ and $(1-\eta)dA_g\le dA_h\le(1+\eta)dA_g$. The early $h$-annulus lies inside the $g$-annulus with endpoints $a/k_+,b/k_-$. The $g$-annulus with endpoints $c/k_-,d/k_+$ is contained in the late $h$-annulus. The stated inequality follows by using the upper bound in the earlier window and the lower bound in the later one.

For the given $C^2$ surface, the second fundamental form is continuous. The local signed normal-ball inequalities imply $|\kappa_i|\le1/\tau_0$ by expansion at every point, hence $K_h\ge-1/\tau_0^2$. Approximate the immersion in $C^2$ by smooth immersions on the same compact differentiable sphere, using finitely many charts and a partition of unity. The pullback metrics converge uniformly and the principal curvatures converge uniformly as unordered pairs. The smooth approximants have $K\ge-1/\tau_0^2-o(1)$ and satisfy the Loewner bound with $\eta+o(1)$. Apply the smooth inequality directly against $g$ with these relaxed parameters and pass to the limit at continuity radii of $V_g$. This argument needs only a smooth immersed metric for each approximant and makes no assertion about its reach. For the polar profiles below, $V_g$ is continuous throughout all the windows used.

## Exact concentric windows on the tilted-disk material

Use the original closed material, including its static exterior. Let $o$ be the centre of the flat disk of radius $a_0$. On its adjacent annulus write
$$
g=m(y)^2dy^2+D(y)^2[dp+F(y)G(y)^{-1}dy]^2,\quad
D=\sqrt G,\quad m=\sqrt{E-F^2/G}.
$$
Then $s(y)=a_0+\int_0^y m\,dy$ is the exact distance of the entire latitude from $o$. Within the active disk and annulus, every path has length at least the absolute radial difference; equality follows along a meridian with $dp/dy=-F/G$. A path that visits the exterior first has already used length at least $s(1)$ on its way to the outer boundary. Hence no part of the remaining closed surface shortcuts these radial distances. In radial windows contained in $[a_0,s(1)]$,
$$
V_g(s(y_2))-V_g(s(y_1))=2\pi\int_{y_1}^{y_2} D(y)m(y)\,dy.
$$
The flat centre contributes $V_g(r)=\pi r^2$ before the bridge. In the current fixed-port class the true stationary circle of radius two gives $D_0\ge4$, so its reach threshold implies $\tau_0=2/5$ in (1). No finite candidate position or surface normal appears in the comparison.

Reverse windows can be used independently. Remove only the four small downward or upward static height marks to obtain the rotational basal reference $g_b$. Along the fixed bottom graph $g\ge g_b$. A meridian from its centre to the annular point can acquire at most $\epsilon_b=2\sum_i h_i$ extra length on the bottom disk, where all $h_i$ are nonnegative mark heights. Indeed each mark is radial and decreases away from its centre: for its profile $(1-t)^5(1+t^{1+\alpha/2})$, differentiation gives a nonpositive derivative since $1+\alpha/2<5$. Its variation on any line is at most $2h_i$, and $\sqrt{1+z'^2}\le1+|z'|$. Thus on the bridge the actual bottom-centre distance lies between $s_b(y)=b_0+L+\int_y^1m$ and $s_b(y)+\epsilon_b$, with $L$ the stationary side arclength. When the padded windows stay entirely in the bridge, the early upper radial interval becomes $[a/k_+-\epsilon_b,b/k_-]$, and the late lower one becomes $[c/k_-,d/k_+-\epsilon_b]$. The same bridge area integral provides their numerical inputs. Keeping these endpoint paddings explicit protects both the physical marks and the finite metric error.

For another closed sphere without the prescribed hard circle one may use a lower diameter bound from its area. Apply this argument at the initial embedding $X_0$, with $h_0=X_0^*e$ and $D_0=\operatorname{diam}X_0(M)$. At every radius $0<t<\operatorname{reach}(X_0)$ its full two-sided tube has volume $2tA_{h_0}+8\pi t^3/3$ by the normal Jacobian and Gauss–Bonnet. Its diameter is at most $D_0+2t$. The Euclidean isodiametric inequality and $t\uparrow .1D_0$ give $A_{h_0}\le(107\pi/75)D_0^2$. Therefore $.1\sqrt{75(1-\eta)A_g/(107\pi)}$ is a lower bound for the reach required in (1) at every phase, since the task uses the same initial diameter throughout.

A computation that evaluates spline or angular coefficients in ordinary floating point can screen candidate windows. To exclude a particular frozen material it must enclose its actual defined $m,D$, the radial inverse and both window areas with directed bounds, and identify the finite or analytic material to which those enclosures apply.
