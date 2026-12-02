# A thick closed reference with a finite negative-curvature layer and exact closing moments

Keep the marked circular waist, the physical short anisotropic ring, and the unit spherical pole and straight cone of the [short-wide source](R938-a-short-anisotropic-ring-and-a-wide-turning-cap-with-global-initial-tube.md). Only the rotational annulus between the cone and the upper ring seam changes. Reflection supplies the lower half. For each of the following triples this defines a closed $C^2$ embedded reference with initial reach at least $.235$ and diameter $2\le D<2.304$. Its actual Gaussian curvature is strictly negative on a layer of physical meridian width at least $.12$. Its metric and both meridian closing moments are explicit. The triple is fixed for the entire attempted motion.

Use outward meridian arclength $v$, write $v_0,v_1$ for the cone end and ring seam, $H=v_1-v_0$, $p_c=p_{\rm old}(v_0)$ and $a=p'_{\rm old}(v_0)$. The [previous endpoint estimates](R938-a-four-parameter-closed-reference-with-slow-common-curvature-onset.md) give $.866<H<.868$, $.593<p_c<.597$ and $.852<a<.853$. Choose
$$
.12\le h\le.15,\qquad .04\le g\le.055,\qquad |c|\le.5.
$$
Set $S(x)=3x^2-2x^3$, $f(x)=x^2(1-x)^2(2x-1)$, $A=a+g$, $p_s=p_c+h(a+g/2)$ and $T=2(1-p_s)/A$. Substitution of the endpoint ranges gives $.596<T<.679$ and $H-h-T>.037$. On three consecutive subintervals of respective lengths $h,T,H-h-T$, let the physical slope $q=p'$ be
$$
a+gS(x),\qquad A[1-S(x)+cf(x)],\qquad 0,
$$
where $x$ runs from zero to one separately on each of the first two subintervals. Integrate $p'=q$ from $p_c$ and set $z'=-\sqrt{1-q^2}$, $z(v_1)=z_e=.1155$. Since $\int S=1/2$ and $\int f=0$ on $[0,1]$, the radius at the second join is exactly one. The two-jet $(p,p',p'')$ at $v_0$ is $(p_c,a,0)$ and at $v_1$ is $(1,0,0)$. At the interior joins the slopes and their derivatives also agree. The polar pieces receive the single vertical translation that matches $z(v_0)$, so every previously available true material boundary position and its directional derivatives on that inner region transfer by this rigid translation. The original ring and waist stay in their original positions.

The actual metric is $dv^2+p^2d\theta^2$, with $K=-q'/p$. The two closing moments follow by integration by parts:
$$
\int_{v_0}^{v_1}Kp\,dv=a,\qquad \int_{v_0}^{v_1}(v_1-v)Kp\,dv=p_c+aH-1.
$$
On the open first layer $q'=6gx(1-x)/h>0$. Its signed-curvature mass is exactly $\int_{\rm first}(-K)p\,dv=g$. On the second layer
$$
q'=\frac{2A}{T}x(1-x)\{-3+c[-1+5x(1-x)]\}<0.
$$
Thus $0\le q\le A<.908$ everywhere. The exact available integral on the negative region is
$$
\int_{\{K<0\}}p|p'|\,dv=(p_s^2-p_c^2)/2>.066 .
$$
Indeed $p_s-p_c>.12(.852+.02)=.10464$ and $(p_s+p_c)/2>.645$. This gives a physical interval beyond the cone on which the [whole-circle monotonicity argument](R938-the-whole-circle-Codazzi-obstruction-for-the-helical-pole-and-short-ring.md) allows a debit. Its actual amount depends on the second fundamental form of a common-metric extension.

## Thickness of the entire initial closed surface

Write $\beta=\arccos q$. On the first layer $|\beta'|\le(1.5\cdot.055/.12)/\sqrt{1-.908^2}<1.65$. On the closing turn for $x\in[0,.2]\cup[.8,1]$ the numerator $|q'|<2(.16)(3+.5)(.908)/.596<1.71$, so $|\beta'|<4.10$. For $.2\le x\le.8$, monotonicity gives $q\le .908(.896+.5\,|f(.2)|)<.821$, and $|-1+5x(1-x)|\le.25$. Hence $|\beta'|<.5(3+.125)(.908)/(.596\sqrt{1-.821^2})<4.18$. The final cylinder has $\beta'=0$. The source always satisfies $|\beta'|<1/.235$ and $p/\sin\beta>.593$ on the changed annulus.

For a signed offset $|b|<.235$ its meridian coordinates are $p_b=p+b\sin\beta$, $z_b=z+b\cos\beta$. The inequalities imply $p_b>0$ and $z_b'=-(1+b\beta')\sin\beta<0$. At fixed regular height $\partial_b p_b=1/\sin\beta>0$. The complete upper mantle, with the translated original inner pieces included, has range $[z_e,z_{\rm pole}+b]$ in height, so at fixed height its admissible $b$ form an interval. On the spherical pole exactly one $b$ realizes each offset pole height. Thus all its signed parallels are embedded and pairwise disjoint. At the ring they meet in precisely the same circles $(1+b,z_e)$ as in the short-wide proof. The ring's signed parallels are embedded, nested at fixed height and confined to the slab between their two unchanged end heights by that proof. The straight waist slab and both reflected mantle and ring interiors are disjoint in height, and their common circles have exactly the glued labels. This proves injectivity for all signed normal pairs on the entire reference. Compactness and existence of a closest foot give reach at least $.235$.

For $y=(v-v_0)/H$ in the changed annulus, $p\le\min(1,.597+.789y)$ and $0<z\le .9835-.868y$. The latter follows from $z\le z_e+H(1-y)$. At $y=0,1,(1-.597)/.789$ the upper radial and vertical bounds have joint Euclidean norm $<1.152$ (respective upper bounds $1.151,1.007,1.137$). By convexity on each affine piece the same bound holds everywhere. The total vertical change is at most $\sqrt{H^2-(1-p_c)^2}<.770$ by arclength; the previous source's vertical change exceeded $.723$. Thus an upward translation of the inner pieces is less than $.047$. A downward translation reduces their norm, since all old and new upper heights are positive. Their old norm was $<1.040$ and the unchanged ring norm is $<1.008$. Reflection gives the asserted diameter range and hence $\operatorname{reach}(F_0)>.1D$.

## What the cone boundary measures

For a common-metric extension orient the normal consistently and let $l,m,n$ be its signed second form in the circumferential and outward meridian unit directions. Write $J=p^2\bar l^2+q^2$ where a bar is angular average. Where $l$ stays nonzero, the whole-circle Codazzi and Gauss identities give the instantaneous rate
$$
J'=2pq(KG+M),\qquad G=\bar l\,\overline{1/l}-1,\quad M=\bar l\,\overline{m^2/l}.
$$
When $l$ has fixed sign, $G,M\ge0$. If $G>0$, actual spending requires $K<-M/G$. The available integral and the negative sign of $K$ alone do not establish that condition or a common-metric isometric closure. This initial construction preserves the same marked waist and true pole and cone boundary data for the noncircular boundary-value problem.
