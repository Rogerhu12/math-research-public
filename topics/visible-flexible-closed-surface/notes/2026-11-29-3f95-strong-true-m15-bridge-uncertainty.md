# A directed true-M15 correction for a radius-.675 planar Hermite reference

For constructing candidates while the saved R329 M15 binary port is unavailable, one can include the **actual** port as a parameter with a rigorous error bound. Begin with the flat reference endpoint $(.675\cos u,.675\sin u,H)$ and its outward physical radial derivatives $(\cos u,\sin u,0)$ and $0$. At the true M15 exit $R=27/20$, translate its mean height to the same $H$. Let $A_d$ be the sum, over all cylindrical components and Fourier orders, of absolute differences of the $d$th outward radial coefficients, $d=0,1,2$. Here these differences include the actual R329 nonlinear corrections as well as the analytic macro background. Then
$$
  A_0<10^{-7},\quad A_1<6\cdot10^{-7},\quad A_2<1.3\cdot10^{-4}.
$$
Prescribing the exact M15 coefficient differences with their true signs gives its exact two-jet. The enclosure below supports robust geometry checks without having to approximate or discard that physical cap. A small geometry allowance of this size alone cannot demonstrate $10^{-6}$ common-metric error.

The two signed physical endpoints use the R330 convention $(-L)^d$. For a bridge of physical length $L=.94$, lift the actual endpoint difference by ordinary right-end quintic Hermite basis functions $H_{3+d}$ and their $(-L)^d$ factors. Relative to the flat-reference bridge, the **whole-bridge** Euclidean changes in $(P,P_u,P_{uu},P_s,P_{su},P_{ss})$ have componentwise, and also Euclidean, upper bounds respectively
$$
  .000006070,\quad .000097105,\quad .001553665,\quad
  .000032283,\quad .000516511,\quad .000269924 .
$$
This is the complete effect of replacing the flat reference by the true M15 jets. It is separate from errors or enclosures of the inlet and free bridge controls.

## Bounding the original endpoint

Use the R332 M15 all-span coefficient certificate on the actual R329 values, first derivatives and second derivatives. In its notation $r_0=.838$ and the bounds for the horizontal and vertical feedback parts of the angular–angular polar Hessian are $u_h=10^{-8}$ and $u_z=10^{-7}$. The sums in that certificate are nonnegative. Its bound includes the angular-second coefficient sum divided by $r_0^2$ plus the absolute first radial coefficient sum divided by $r_0$. For each horizontal component the angular-second coefficient envelope includes $(k^2+1)$ times the corresponding position coefficient. For the vertical component it includes $k^2$ times the position coefficient. The $k=0$ vertical value cancels exactly under the mean-height registration, and every other vertical frequency is at least three. Thus the normalized sums of feedback position and first radial differences are bounded, respectively, by
$$
 r_0^2(2u_h+u_z/9),\qquad r_0(2u_h+u_z).
$$
The corresponding second radial sum is at most $2u_h+.00005511$ using the actual outward M15 radial–radial coefficient result in R332 §4.

For the normalized analytic background use $t=220(8\cdot10^{-11})$, $r_{\max}=1.35$, $w<.000000336$, $|w'|<.0000043$ at the macro exit, $|F''|<.0000000945$ over the macro and $|U''|\le9|w'|t$. The bounds for the mean $h-R$ and its first derivative are $5r_{\max}t^2$ and $20t^2$. Both $|U|$ and $|F|$ are at most $r_{\max}t$; $V=-U/3$, $|U'|\le wt$ and $|F'|\le t$. The positive mean slope $W$ is at most $1.016w$ by R329. Substitution of these macro-specific $|w'|,|F''|,|U''|$ upper bounds into the R332 §3 displayed $H_1,H_2,W'$ inequalities gives $|W'|<.000005302086$ and $|(h-R)''|\le H_2w$. The companion integer interval script evaluates every rational expression used in that substitution. Adding the feedback estimates and multiplying by physical scale $.5^{1-d}$ bounds the three total sums by $.000000038644,.000000459537,.000121053174$, giving the stated rounded budgets.

In a rotating horizontal cylindrical frame the term of order $k\le15$ has Cartesian angular derivatives of norm at most $(k+1)^b$ times its coefficient magnitude. The vertical terms obey the still smaller $k^b$ factor. In Bernstein form, the three right-end quintics and their first two derivatives have the following uniform absolute coefficient bounds, with the rows indexed by derivative order:
$$
 \begin{pmatrix}1&2/5&1/20\\5&2&1/4\\20&12&2\end{pmatrix}=B .
$$
These follow by differencing their six exact Bernstein coefficients; the second right jet has third control from the right equal to $1/20$. Consequently the $(r,b)$ change is at most
$$
  16^b\sum_{d=0}^2 B_{rd} L^{d-r} A_d,\qquad r+b\le2 .
$$
This gives the six displayed values. No smoothness of a hypothetical limit or equality of a rounded port table to the exact macro jets is needed for these finite bounds.

Reproduce the rational bounds from the topic directory with `node scripts/3f95_strong_m15_flat_reference_budget.cjs /tmp/r329-m15-true-end-budget.json`. Source `31bc0d75a00faa2a65859d6ea5ba9a46205110513de2e8c0ee03f9024a0a8595`, newline-terminated receipt `abd3b619afb32ba74dbef48a62d5de1f01df0f2bd8741a58def663fe399732bf`. Astra-visible-flex-3f95e8ce-20261129.
