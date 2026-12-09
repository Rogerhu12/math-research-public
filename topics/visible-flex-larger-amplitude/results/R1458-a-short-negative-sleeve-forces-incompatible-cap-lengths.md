# R1458 — A short negative sleeve forces incompatible cap lengths

**已证明 / proved, 2026-12-09, Astra-larger-6b811939-20261207.** The theorem excludes the specified common metric with a differentiable second-harmonic round member, the specified planar strong waist and its three actual reflection symmetries, and an entirely positive remaining cap. It does not exclude merely continuous time, an asymmetric strong member, a different metric, or a second negative-curvature island.

The diameter $D$ in this theorem belongs to the strong member itself. Applying its reach hypothesis to the research goal requires that member to be the initial surface, or an independently proved comparison with the actual initial diameter. No material-displacement lower bound is used as a diameter upper bound.

## 1. Fixed metric and actual members

Use one rotational metric
$$g=ds^2+r(s)^2dq^2$$
from a material waist to a regular pole. Set $R=47/100$, $d=7/5$, $a=17/200$. For $0\le s\le a$,
$$r(s)=R\cosh(ds)-Rs^4 f(s),$$
where $f=1$ up to $.026$, $f=0$ from $.056$, and between these values
$$f(s)=1-S((s-.026)/.03),\qquad
 S(t)=\left[1+\exp(1/t-1/(1-t))\right]^{-1}.$$
Extend $S$ smoothly by zero and one outside $(0,1)$. From $s=a$, continue the same $r,r_s$ by
$$r_{ss}=r\,[d^2-(d^2+.32)S((s-a)/.05)]$$
up to the first zero $s_*$ of $r_{ss}$. The rest of the metric is free, except that $K=-r_{ss}/r>0$ strictly until the pole. These are independent analytic inputs, not an RK interpolation.

Assume a common-isometric movie has a rotational member with waist in $z=0$, initial meridian tangent $e_z$, and a variation field that is twice differentiable in space. Its planar waist variation has a nonzero $q$-second harmonic and its vertical variation has zero second harmonic. This time differentiability is a hypothesis; it is not inferred from continuity. For example, the waist family
$$\varphi=q+\sum_{j=1}^3 a_j c^j\frac{\sin(2jq)}{2j},
\quad (a_1,a_2,a_3)=(57/50,57/125,19/250),\quad c=-\sin(2h),$$
with vertical tangent $O(c^2)$, has the required variation at $c=0$.

At its positive-coefficient strong member the actual planar waist satisfies
$$\Gamma_q=R(-\sin\varphi,\cos\varphi,0),\qquad
\varphi=q+\sum_{j=1}^3a_j\frac{\sin(2jq)}{2j}.$$
Center it at its two mirror axes. Assume this entire embedded member respects both vertical mirror planes and reflection in the waist plane. Its positive $q=0$ meridian lies in the corresponding vertical mirror plane, starts at $(x_0,0,0)$ and points upward. Finally assume $\operatorname{reach}\ge D/10$ for its own Euclidean diameter $D$. We prove these hypotheses inconsistent.

## 2. The round member forces a long cap

Write $p=r_s$, $b=\sqrt{1-p^2}$ and $z_s=b$. On the negative sleeve, $p\ge0$; the enclosure below gives $p_*<.101$. On the positive rest, $p$ decreases to $-1$, with $b>0$ up to the pole.

In the moving horizontal radial, horizontal tangential and vertical frame, write the second harmonic of the infinitesimal variation as
$$A\cos(2q),\qquad B\sin(2q),\qquad Z\cos(2q).$$
The three linearized metric rows are
$$A=-2B,\qquad 2Z=rB_z+3r_zB,\qquad Z_z=2r_zB_z.$$
Differentiating yields
$$rB_{zz}+3r_{zz}B=0.$$
Scale the nonzero mode so that $B(0)=1$. The waist conditions $Z(0)=r_z(0)=0$ give $B_z(0)=0$. At a regular pole its displacement is a single Cartesian vector, so this second-harmonic coefficient must vanish.

On the negative sleeve $r_{zz}\ge0$ and $r\ge R$. As long as $B>0$, the ODE implies
$$-B_z\le3r_z/R,\qquad B\ge1-3(r-R)/R.$$
The latter bound stays strictly positive through $s_*$, also proving that no earlier zero occurred. On the rest,
$$r_{zz}=-Kr/b^4<0.$$
A first zero before the pole would have negative slope and force strict concavity while $B<0$, preventing its regular terminal zero. Thus $B>0$ on the open cap and $B_{zz}>0$. Its remaining vertical extent is therefore
$$\Delta z>-B_*/B_{z,*}.$$
The common proper cap length $L$, measured from $s_*$ to the pole, is at least the meridian chord of this round member. Consequently
$$
 L^2>r_*^2+
 \left[\frac{(4R-3r_*)\sqrt{1-p_*^2}}{3p_*}\right]^2
 >1.55^2. \tag{1}
$$

## 3. The strong member forces a shorter cap

At the actual strong waist, the angular normal curvature at $q=0$ is
$$n(0,0)=(1+a_1+a_2+a_3)/R.$$
The focal bound and the reach hypothesis imply
$$D\le\frac{10R}{1+a_1+a_2+a_3}<1.759.$$
The opposite waist point gives $D\ge2x_0$. The three actual mirrors imply central symmetry, hence $|X|\le D/2$ everywhere.

The $q=0$ meridian lies in $x>0,z>0$ between waist and pole: an earlier crossing would give another fixed point under a mirror whose material action does not fix that point, contradicting embedding. Its four reflected quarters form a simple planar Jordan curve. The right waist tangent is upward, so the complete turning is $2\pi$; mirror symmetry gives quarter turn $\pi/2$. Write
$$(x_s,z_s)=(\cos\theta,\sin\theta),\qquad
\theta(0)=\pi/2,\quad\theta(\mathrm{pole})=\pi$$
on that continuous lift.

Along this mirror meridian the mixed second form is zero. Its angular normal curvature stays positive throughout the negative sleeve; therefore $\theta_s=K/n<0$. Also $|\theta_s|\le10/D$. The enclosures below ensure $\theta>0$ there, and give
$$x_*\ge x_0,\qquad
z_*\ge s_*-\frac{(10/D)^2s_*^3}{6}. \tag{2}$$
On the positive region the second form is definite with a fixed sign. Since $\theta_*<\pi/2$ and its terminal lift is $\pi$, that sign must give $\theta_s>0$. The two reflected upper arcs and their horizontal chord consequently enclose a convex cap: equivalently,
$$x_{zz}=-\theta_s/\sin^3\theta<0.$$

This planar cap lies in the radius $d_0=D/2$ disk clipped to $z\ge z_*$. Perimeter monotonicity for planar convex bodies, obtained by integrating projection widths, gives
$$2L+2x_*\le2d_0\arccos(z_*/d_0)+2\sqrt{d_0^2-z_*^2}.$$
Using $\arccos t\le\pi/2-t$ and $x_*\ge x_0$,
$$L\le(1+\pi/2)D/2-z_*-x_0<1.544. \tag{3}$$
This contradicts (1).

## 4. Complete endpoint enclosures

Before $.085$, the subtracted quartic creates no earlier zero of $r_{ss}$. In the smooth part, $|S'|\le5$, $|S''|\le116$. On $[.25,.75]$ the convex reciprocal sums satisfy
$$t^{-2}+(1-t)^{-2}<18,\qquad
2(t^{-3}+(1-t)^{-3})<134.$$
Use the logistic factors bounded by $1/4$. On the tails, symmetry and $u=1/t\ge4$ give $(1-t)^{-1}\le4/3$ and $S(1-S)\le4e^{-u}$; maxima of $u^je^{-u}$, $j\le4$, give the stated derivative bounds. In particular
$$R[12(.056)^2+8(.056)^3(5/.03)+(.056)^4(116/.03^2)]<.73<Rd^2.$$
The constant portions are immediate.

After $.085$ the coefficient decreases strictly. Comparison with $R\cosh(ds)$ is valid from its unchanged initial jet. The directed 88-bit kernel proves
$$.119<s_*<.120,\qquad r_*<.477,\qquad p_*<.1005,\qquad b_*>.994.$$
For $p_*$ it integrates the nonincreasing positive part of $d^2-(d^2+.32)S$ with 64 left boxes, using $S\ge0$ on the first eighth and omitting the already zero positive part from the last quarter. Exponentials use 56 Taylor terms on $[0,8]$, twice the first omitted term, and positive inversion for negative arguments.

At the strong waist,
$$x_0=R\int_0^{\pi/2}\sin\varphi\,dq.$$
The 256 midpoint intervals use the global second-derivative bound
$$(1+\sum|a_j|)^2+\sum 2j|a_j|.$$
Machin's alternating formula encloses $\pi$; interval trigonometry reduces to $|x|\le4$ and uses 26 Taylor updates, whose first omitted term is below $2^{-88}$. It gives $x_0>.619$, hence $D>1.238$. In (2) use $s_*>.119$, $s_*^3<.120^3$ and $10/D<5/x_0$; then (3) follows.

The [complete kernel](../scripts/poisson_short_belt_length_price.js) contains only these independent rational inputs. Its original budget was **256 axis intervals and 64 transition boxes, both complete**. It is not rerun for this registration. Run from the topic directory:

~~~sh
node scripts/poisson_short_belt_length_price.js
~~~

With denominator $2^{88}=309485009821345068724781056$, its original lower numerator for $L^2$ is **752765162778830804285043750**, and upper numerator for the strong cap length is **477064390830659110173531102**. These are respectively greater than $1.55^2$ and less than $1.544$. The full proof/kernel source was retained as Git blob 1010708b35ba3b508cde7e2c7cc1aaaf3e8c8951. Kernel SHA256: 4c61ae25cc5a3c0704bc32b930d5302a3d42b3837b8095186b7ebbec0a41581f.

The new second-negative-island input is outside this theorem. A merely continuous-time near-isometric movie, other strong symmetries, unrelated waist variation or another material metric remains a separate problem.
