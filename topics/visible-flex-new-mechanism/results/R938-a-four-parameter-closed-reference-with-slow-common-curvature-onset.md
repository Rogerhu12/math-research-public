# A four-parameter closed reference with a slow common curvature onset

**Proved.** The family below replaces the outer turning meridian in [the short-wide reference](R938-a-short-anisotropic-ring-and-a-wide-turning-cap-with-global-initial-tube.md). Every allowed choice of its four constants gives a closed $C^2$ initial sphere with reach at least $.235$ and diameter $2\le D<2.31$. Its one intrinsic Gaussian curvature field throughout the turning region obeys $|K|<.535$ on the first full $.02$ of meridian arclength. The unit far rim, its vertical tangent, and both transverse curvature joins are exact for every choice. The two integral closing conditions therefore hold simultaneously.

One quadruple defines one fixed metric for every subsequent oval time. The parameters are not free functions of the deformation time. This theorem certifies the initial reference geometry and the replacement of the old abrupt curvature rise. It does not supply the required isometric noncircular closure.

## Radius and exact endpoint data

Use the previous short-wide construction, including its actual mollified spherical pole, inner shoulder, straight cone, ring and waist. Parameterize the remaining meridian by outward arclength $v\in[v_0,v_1]$, starting at the outer end of the cone and ending at the equatorial seam. Thus $v_0=d_*+S-\epsilon$, $v_1=d_*+S+.85(\pi/2-d_*)+\epsilon$, $d_*=.551$, $\epsilon=10^{-5}$, and $H=v_1-v_0\in(.866,.868)$. Let $p_0(v)$ be the original radial coordinate. At $v_0$ its first two derivatives are $a=\cos d_*\in(.852,.853)$ and zero; at $v_1$ its value and first two derivatives are $1,0,0$. Its initial radius $p_c=p_0(v_0)$ lies in $(.593,.597)$: the comparison with the ideal cone-end radius $.15+.85\sin d_*$ incurs less than $.00013$ in position and less than $\epsilon$ for the position of the shoulder edge. In the old turn $0\le p'_0\le a$ and $|p_0''|\le1/.85$.

Set $x=(v-v_0)/H$ and $b=(1-p_c)/H$. Define
$$
p_H=p_c+H\{a x+(10b-6a)x^3+(-15b+8a)x^4+(6b-3a)x^5\}.
$$
It shares the endpoint two-jets of $p_0$. For $j=0,1,2$ put $f_j(x)=64x^3(1-x)^3(2x-1)^j$. If $\mathcal B(q)$ is the largest absolute Bernstein coefficient of a polynomial $q$ in its own degree on $[0,1]$, choose
$$
d_j=\min\left\{\frac{.012H}{3\mathcal B(f_j')},\frac{.33H^2}{3\mathcal B(f_j'')}\right\}.
$$
The proposed radius is
$$
p=(1-\lambda)p_0+\lambda p_H+\sum_{j=0}^2 c_jd_j f_j(x),
\qquad .72\le\lambda\le1,\quad |c_j|\le1 .
$$
Every summand in the perturbation has zero two-jet at both ends. Orient the vertical coordinate by $z'=-\sqrt{1-p'^2}$ and fix $z(v_1)=z_e=.1155$. The deep cap interior to $v_0$ is translated vertically to match this height. Its material metric and both endpoint jets remain the same. In particular any constructed interior pole or cone positions can be translated with it. The surrounding initial closed surface uses the same physical circular waist and short ring.

The meridian metric is $dv^2+p^2d\theta^2$ with $K=-p''/p$. Integrating the endpoint conditions twice gives the exact two moments
$$
\int_{v_0}^{v_1}Kp\,dv=a,\qquad
\int_{v_0}^{v_1}(v_1-v)Kp\,dv=p_c+aH-1 .
$$

## Source curvature and the first $.02$

The Bernstein coefficients of $p'_H$ as a function of $x$ are $a,a,5b-2a,0,0$. Substitution of the endpoint bounds gives $.61<5b-2a<.65$ and $0<a-(5b-2a)<.24$. Thus $0\le p'_H\le a$. The cubic Bernstein coefficients of $p_H''$ are $0,4(5b-3a)/H,-4(5b-2a)/H,0$. Both interior cubic Bernstein basis functions have maximum $4/9$. Their coefficient magnitudes sum to $4a/H$, so $|p_H''|\le16a/(9H)<1.76$. Because the Bernstein basis is nonnegative and sums to one, the added terms have total derivative magnitude at most $.012$ and total second derivative magnitude at most $.33$. Consequently
$$
|p'|<.865,\qquad |p''|<2.09,\qquad p>.593-.012H>.582 .
$$
In particular the declared physical meridian is regular.

On $v_0\le v\le v_0+.02$ one has $x<.0231$. The old tangent angle is no larger than $d_*+.02/.85$, whence $|p_0''|\le\sin(d_*+.02/.85)/.85<.65$. The preceding cubic Bernstein expression gives the sharper early bound $|p_H''|\le4(.24\cdot3x+.65\cdot3x^2)/.866<.082$. The added second derivatives have Bernstein degree at most six, vanish at the left endpoint, and each coefficient has magnitude at most $.11$. Therefore their sum in absolute value is at most $.33[1-(1-x)^6]\le .33(6)x<.046$. It follows that
$$
|p''|<.28(.65)+.082+.046<.311,\qquad |K|<.311/.582<.535 .
$$
This controls the entire interval beyond the cone, including the previous $2\epsilon$ shoulder.

## Whole initial signed tube and diameter

Write $\beta=\arccos p'$. Its sine is positive and $|\beta'|=|p''|/\sqrt{1-p'^2}<2.09/\sqrt{1-.865^2}<4.18<1/.235$. The circumferential curvature radius is $p/\sin\beta>.582$. On a signed offset of size $|\delta|<.235$, the meridian radius is $p+\delta\sin\beta>0$ and its height derivative is $-(1+\delta\beta')\sin\beta<0$. At fixed height the radial derivative in $\delta$ equals $1/\sin\beta>0$. The admissible offsets at that height form an interval: the endpoint heights are affine in $\delta$, while every offset meridian is strictly monotone in height. This justifies comparing any two offsets, even when $\beta'$ changes sign. The full deep meridian including the translated earlier pieces obeys these same inequalities off the spherical pole, and the pole remains spherical. Its far signed circles have unchanged height $z_e$ and radius $1+\delta$. The exact fixed-height nesting of the ring and waist, the disjoint open slabs of the two halves, and their common boundary circles now give the previous global signed-normal injectivity and nearest-foot proof word for word. This covers mixed surface pieces as well as each individual parallel.

In the turning region
$$
p<\min(1.011,.597+.751x),\qquad z\le .9835-.868x .
$$
The radius bounds follow respectively from $p_0,p_H\le1$ and $|p'|<.865$; the vertical bound uses arclength to the far rim. The Euclidean norm of these positive coordinate upper bounds attains its maximum at an endpoint or their one breakpoint by convexity on each piece. Comparing $x=0,\ 1,\ (1.011-.597)/.751$ gives norm $<1.152$.

The new vertical travel over this region is at most $\sqrt{H^2-(1-p_c)^2}$ by the length of its total displacement; the old travel exceeds $.723$ by the ideal value $.85\cos d_*$ and the smoothing estimate. Hence the vertical translation of the inner cap is less than $.047$ upwards. A downward translation only decreases its norm since both old and new upper cap heights are positive: the new cone-start height is greater than $.1155+.866\sqrt{1-.865^2}>.55$, and all translated inner points are above it. The translated part has norm $<1.040+.047=1.087$ by the preceding source result. The ring remains within norm $1.008$. Reflection yields $D<2.304<2.31$; the waist again gives $D\ge2$.

The finite solver uses the full physical metric and both end jets, and freezes its chosen quadruple before refinement. [Common-curvature boundary-value script](../scripts/r938_joint_common_curvature_and_thickness_cap_boundary_fit.py)
