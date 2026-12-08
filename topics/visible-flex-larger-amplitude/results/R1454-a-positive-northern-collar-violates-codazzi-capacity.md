# R1454 — A positive northern collar violates a necessary Codazzi capacity

**已证明。** The particular exact metric defined below cannot extend the hard northern cap of R1452 to a closed $C^2$ embedded family with $\operatorname{reach}(F_t)\ge D_0/10$. The southern cap, its clock and the rest of the surface are unrestricted. This excludes this first-collar metric, not R1452's free annulus or other metrics. A relative $C^0$ Gram error alone does not control Gaussian curvature; this proof does not exclude every single-grid 1ppm approximation.

## Reach fixes an absolute curvature budget

Use the scale-one R1421 cap with the R1452 extreme ellipticities $a,1/a$, where
$$
a^2=\frac{\sqrt{8/9}+1/2}{\sqrt{8/9}-1/2},\qquad b=1/a,\qquad c=a+b.
$$
At the initial small-ellipticity member, swap the two mirror axes to select its long-axis pair with material radius $u=2/5$. Their transverse coordinates are $\pm X$; the absolute transverse normal components are $v$, where
$$
X=2u(1-u^2/3)-4b^2u^3/3,\qquad
v=\frac{2ub\sqrt{1-cbu^2}}{1-u^2}.
$$
For every $\rho<D_0/10$, the two interior tangent balls of radius $\rho$ lie in the bounded region enclosed by the initial surface. Its diameter equals its boundary diameter. Their transverse span is at least $2X+2\rho(1-v)$, regardless of the outer-normal sign. Letting $\rho\uparrow D_0/10$ yields
$$
D_0\ge 2X+(D_0/5)(1-v),\qquad
\max_{t,p,i}|\kappa_i(t,p)|\le10/D_0\le(4+v)/X<6.13.
$$
Only this actual initial hard cap is used in the diameter inequality; no diameter from another body enters.

## A necessary inequality for every angular arc

Write a radial collar metric as $g=ds^2+r(s)^2dq^2$, $p=r'$, $K=-r''/r$. On a positive-$K$ collar attached to the positive cap choose the normal so that
$$
S=\begin{pmatrix}\ell&m\\m&n\end{pmatrix}>0
$$
in its orthonormal frame. Positivity persists throughout that connected positive collar. If $|\kappa_i|\le C_*$, its eigenvalues lie in $[K/C_*,C_*]$, so
$$
n\ge K/C_*,\quad \ell\le C_*,\quad
|m|\le\frac{C_*-K/C_*}{2}.
$$
For $\delta=.42$ set $A(s)=(2\delta)^{-1}\int_{-\delta}^{\delta}rn\,dq$. The conservative Codazzi equation gives
$$
A'=p\langle\ell\rangle+
\frac{m(s,\delta)-m(s,-\delta)}{2\delta}.
$$
This remains valid for $C^2$ immersions: the continuously differentiable moving frame has distributionally flat connection, hence distributional Codazzi with continuous second-form coefficients. Approximate the angular indicator by smooth cutoffs; continuity gives the displayed boundary traces and its integrated identity. No time derivative is used.

When $p\ge0$ this implies
$$
\frac{r(s)K(s)}{C_*}\le
A(0)+C_*[r(s)-r(0)]+
\frac1{2\delta}\int_0^s(C_*-K/C_*)\,d\sigma. \tag{1}
$$
For a sign-changing $p$, replace $C_*p$ in the integral by $C_*p_++(K/C_*)p_-$, where $p_+=\max(p,0)$ and $p_-=\min(p,0)$. Any angular arc has the same necessary inequality.

## The fixed first collar

Put $U=.401$, $r(0)=2U(1-U^2)$ and define $u(s)$ and the cap metric angle by
$$
u-u^3/3=U-U^3/3+s/2,\qquad
\theta_d=\arccos\frac{1-3u^2}{1-u^2},\qquad
\theta_d'=\frac1{(1-u^2)^2\sqrt{1-2u^2}}.
$$
Set $d=.022$, $h=.006$ and choose
$$
s_1\in[.1791,.1792],\qquad
\theta_1\in[1.8409,1.8410],\qquad
k=\frac{\theta_1-\theta_d(d)}{s_1-d}.
$$
The actual first candidate has $s_1=.1791407192655365$, $\theta_1=1.8409430841159018$. The entire displayed box is excluded.

For $s\le d-h$ put $\theta=\theta_d$. In $[d-h,d+h]$ write $t=(s-d+h)/(2h)$, $S(t)=10t^3-15t^4+6t^5$ and $P(t)=\int_0^tS=\frac52t^4-3t^5+t^6$. Define
$$
\begin{aligned}
\theta(s)={}&\theta_d(d)+\theta_d'(d)(s-d)
 +2h(k-\theta_d'(d))P(t)\\
&+(1-S(t))[\theta_d(s)-\theta_d(d)-\theta_d'(d)(s-d)].
\end{aligned}
$$
Then $\theta(d+h)=\theta_d(d)+hk$, $\theta'(d+h)=k$ and the two-jets match the native cap at the other end. Put $r'=\cos\theta$; subsequent radial corrections have support beyond this prefix.

On $0\le s\le.028$ the certified bounds are $1.70<\theta_d'<1.83$, $|S'(s)|\le156.25$. The extra derivative from the square bracket has absolute value at most $.13(1+156.25h)$. Thus $\theta'>1$, $\theta<1.10$ and $0<p<.617$. Also $p(.016)<.60$, so monotonicity gives $\sin\theta(.028)>.80$. The exact integer kernel proves $k>5.68$.

At the large-ellipticity cap endpoint orient the angular origin to its weak normal-curvature direction. Its true boundary value is
$$
n(0,q)=
\frac{b-cU^2+(a-b)\sin^2q}
{(1-U^2)^2\sqrt{1-cU^2a+cU^2(a-b)\sin^2q}}.
$$
The full 64-cell, 80-bit directed upper sum gives $\langle n(0,\cdot)\rangle<.596704$. It uses the cubic and quintic alternating Taylor bounds for sine on $[0,.42]$, outward arithmetic and exact integer comparisons.

Apply (1) at $.028$, with $C_*=6.13$. Since $rK=\theta'\sin\theta$,
$$
\frac{rK}{C_*}>\frac{5.68\cdot.80}{6.13}>.741272.
$$
Dropping the nonpositive integral term and using $p<.617$ bounds its right side by
$$
2U(1-U^2)\cdot.596704
+6.13\cdot.617\cdot.028
+\frac{6.13\cdot.028}{.84}
<.711840.
$$
This is a strict contradiction. No change beyond the prefix, including a southern clock change, repairs it.

## Complete source and executed budget

The immutable 7127-byte pure package has Git blob **eb615311cd1bd1de59daeb124bfb1c68297cc340** in this repository. Its JSON files map contains the full proof and two_cap_positive_prefix_price.js; expand it into a runtime directory and run node two_cap_positive_prefix_price.js. It contains no runtime input arrays. The agent and root each completed its original 80-bit/64-cell budget before the22:44 V8 reset. Rounded explanatory returns were: curvature price6.112636962197476, mean upper.5967035991408624, $k$ interval[5.692748091603053,5.7097390197326545], left lower.7412724306688417, right upper.7118391704170542. The comparisons in the kernel use integers, not those printed doubles.

All earlier second/third-order trials keep their original status. This result is an exact-$g$, spatial-$C^2$ obstruction; applying it to a limiting approximation requires an independently justified limiting argument.
