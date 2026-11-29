# R888 supplementary result. A short oblique path forces a spatial change of the displaced parallel cap

Consider the particular undeformed world in R888. On its upper part let \(\Gamma\) be the marked horizontal oval at height \(h=.735\) and \(C\) the physical boundary of the fixed top disk, of radius \(.30\) at height \(h+.545\). The intersections are physical spatial circles or ovals together with their original material labels. The upper annulus includes both. The top disk markings are interior to \(C\).

On this fixed world, for every rotational annular material \(g\) with these two material boundary circles, the peak relative three-Gram error satisfies
\[
 \bigl\|g^{-1/2}(F^*e-g)g^{-1/2}\bigr\|_{L^\infty,\mathrm{op}}>.0665.
\]
The proof uses an actual path to the complete top rim from one entrance point and an ambient chord bound from a different entrance point. Both computations are in the given parallel cap, including the terminal trim. They say nothing about a newly deformed world having the same prescribed hard traces.

## The path and its speed on the offset

Write \(a=.36,\ b=.34,\ d=.42,\ e=.006,\ c=.36,\ r=.105,\ T=.44,\ \epsilon=.0001,\ \ell=.001\) as in R888. For \(0\le t\le T\), let \(f=g_0(t)/g_0(T)\), where \(g_0(0)=g_0'(0)=0,\ 0\le g_0''\le2\), and \(g_0(t)=t^2-\epsilon t+2\epsilon^2/7\) for \(t\ge\epsilon\). Denote by \(B(t)\) the convex increasing trim of R888. It is zero through \(T-\ell\), \(B(T)=.06\), and \(B'(t)\to+\infty\) as \(t\uparrow T\). In particular
\[
 g_0(T)>.19355,\quad 0\le f'\le4.55,\quad
 \int_0^T f'^2\,dt\le\frac{4T^3}{3g_0(T)^2}<3.04 .
\]
The first displayed lower bound follows from the *exact* denominator \(.44^2-.0001\cdot.44+2(.0001)^2/7\). Let \(h_e(\theta)=(a^2\cos^2\theta+b^2\sin^2\theta)^{1/2}\), let \(h_0=h_e+d\cos\theta+e(\cos3\theta-\cos\theta)\), and put
\[
 H=(1-f)h_0+fc-B,\qquad
 R=H+H_{\theta\theta}.
\]
Choose the varying **normal** angle
\[
 \theta(t)=\frac{\pi}{2}+.45(1-2f(t)).
\]
The physical path is the signed outward parallel of the base point at this normal angle. With \(n=(\cos\theta,\sin\theta,0)\), \(v=(-\sin\theta,\cos\theta,0)\), \(e_z=(0,0,1)\), \(\beta=\arctan H_t(t,\theta(t))\), it is
\[
 F(t)=Hn+H_\theta v+(h+t)e_z
       +r(\cos\beta\,n-\sin\beta\,e_z).
\]
At \(t=0\) this is a point on the genuine equatorial oval. As \(t\uparrow T\), \(H_\theta\to0,\ H\to.30,\ \beta\to-\pi/2\), hence \(F(t)\) tends to the fixed top rim. The cap's registration is an increasing angular mark, so this path has a valid material lift even though its normal angle is not constant. The azimuth reached on \(C\) is free.

Define \(S=\sin\beta\,n+\cos\beta\,e_z\). Direct differentiation of the **one** lifted position gives
\[
 F'=A S+E v,\qquad
 A=\sqrt{1+H_t^2}-r\frac{d\beta}{dt},\qquad
 E=H_{t\theta}+(R+r\cos\beta)\theta'.
\]
Here \(H_t,H_{t\theta}\) are partial derivatives of the support, whereas \(d\beta/dt=(H_{tt}+H_{t\theta}\theta')/(1+H_t^2)\) is along the path. In particular the angular drift also enters the parallel normal derivative. The frame \(S,v\) is orthonormal up to the terminal limit.

## Bounds over the entire path

On the chosen band, \(|\cos\theta|\le .45|1-2f|\), \(\sin\theta\ge1-.45^2/2\). The initial support can be written \(h_0=h_e+(d-4e\sin^2\theta)\cos\theta\). Since \(b\le h_e\le a=c\),
\[
 |c-h_0|\le .02+.189|1-2f|\le.209 .
\]
Also \(|h_e'|\le(a^2-b^2).45/b<.01854\); from
\(-h_0'=-h_e'+(d-e)\sin\theta+3e\sin3\theta\) one obtains
\[
 .335<-h_0'<.451,\qquad
 H_{t\theta}=-h_0'f'\ge0,\qquad \theta'=-.9 f'\le0.
\]
The trim only decreases \(H_{tt}\), so \(d\beta/dt\le2(.209)/g_0(T)\) and \(A>.77\). The inequalities hold on all differentiable interior pieces. The one-sided break and the terminal limit preserve the resulting integral bounds. Since \(\beta(0)=0,\ \beta(T-)=-\pi/2\),
\[
 \int_0^T A\,dt
 =\int_0^T\sqrt{1+H_t^2}\,dt+\frac{\pi r}{2}
 \le T+B(T)+\tfrac12\int_0^T f'^2(c-h_0)^2\,dt+\frac{\pi r}{2}.
\]
Indeed \(H_t=f'(c-h_0)-B'\); the Euclidean norm of \((1,x)\) is 1-Lipschitz as a function of \(x\), and \(\sqrt{1+x^2}\le1+x^2/2\). Monotonicity of \(f\) gives the sharper integral
\[
 \int_0^T f'^2(c-h_0)^2\,dt
 \le4.55\int_0^1 (.02+.189|1-2z|)^2\,dz
 =4.55(.02^2+.02\, .189+.189^2/3)<.0733 .
\]

Before the trim, \(|H_t|\le.209(4.55)\), hence \(\cos\beta>.72\). The exact sectional curvature radius is
\[
 R=(1-f)(a^2b^2/h_e^3-8e\cos3\theta)+fc-B .
\]
Thus \(R\ge b^2/a-8e>.273\) before the trim, \(R>.213\) throughout, and \(R<a^2/b+8e<.43\) throughout. With \(E=f'[-h_0'-.9(R+r\cos\beta)]\), these bounds give \(|E|<.150 f'\) before the trim whenever \(f'>0\), and \(|E|\le.261 f'\) on the remaining \(.001\). At \(f'=0,\ E=0\). Consequently
\[
\begin{aligned}
 \operatorname{Len}(F)
 &\le \int_0^T A\,dt+
      \int_0^{T-\ell}\frac{E^2}{2A}\,dt+
      \int_{T-\ell}^T|E|\,dt  \\
 &< .44+.06+.0733/2+.105\,\pi/2
       + .150^2(3.04)/(2\cdot.77)+.261(4.55)(.001)
 <.748 .
\end{aligned}
\]
These are uniform estimates for truncated paths followed by \(t\uparrow T\). They establish a rectifiable path with its actual endpoint. No numerical quadrature or geodesic minimizer is assumed.

## The metric consequence

The positive \(x\)-axis entrance point is \(p=(.885,0,h)\). Every point on the top rim is a horizontal distance at least \(.885-.30\) and a vertical distance \(.545\) away from \(p\). Thus its intrinsic distance to that rim in the whole physical upper annulus is at least \(d_F=\sqrt{.585^2+.545^2}=\sqrt{.63925}\).

Rotational invariance of \(g\) makes its intrinsic distance from any entrance point to the full opposite boundary the same number \(L_g>0\). This holds also for rotational metrics with a mixed radial-angular term. If the peak relative error is \(\eta<1\), the length distortion on every path implies \(\sqrt{1-\eta}\,L_g\le d_{F^*e}(\cdot,C)\le\sqrt{1+\eta}\,L_g\) after taking their infima pointwise on the entrance circle. The oblique path gives \(d_{F^*e}(\cdot,C)<.748\) at its entrance, while the far entrance requires \(d_{F^*e}(p,C)\ge d_F\). Eliminating \(L_g\) yields
\[
 \eta>\frac{.63925-.748^2}{.63925+.748^2}>.0665 .
\]
The bound also holds when \(\eta\ge1\). Allowing an arbitrary material diffeomorphism that preserves the two boundary circles as sets does not affect this argument. Changing the physical cap between those circles can alter the oblique length, so the result gives a target for new material or spatial trials, rather than an obstruction to every cap spanning these boundaries.
