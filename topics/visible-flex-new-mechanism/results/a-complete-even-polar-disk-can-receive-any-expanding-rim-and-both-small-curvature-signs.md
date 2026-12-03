# An exact polar disk can receive any expanding rim metric through a parabolic circle

Fix \(P>0\) and \(-1<V<1\). There is a regular analytic immersed disk with rotational material metric, boundary radius \(P\), inward radial derivative \(p_t=V\), boundary curvature \(K=0\), and strictly positive \(K\) throughout the open disk. Its absolute principal curvatures on the entire closed disk are at most \(2.405/P\). The nonconstant second form has only physical harmonic two. In particular when \(0<V<1\) the disk passes its maximum intrinsic circle radius before reaching its boundary. It can receive an expanding shoulder without requiring the unknown bridge to turn all the way to an acute spherical exit. This theorem supplies a full immersion and curvature bound. It does not assume or conclude whole-disk embeddedness across the turning radius.

The boundary curvature can also be prescribed in an open interval about zero at fixed \(P,V\). A small *positive* choice keeps both principal values strictly positive on the disk and on the rim. These are exact boundary metric second jets and exact full second forms, not a fit of the endpoint. An adjoining annulus must still produce the same registered second form and physical boundary curve. The limited parameter box and physical tangent balls of the [short convex disk theorem](an-exact-even-single-harmonic-polar-cap-with-variable-gaussian-curvature-and-both-normal-balls.md) give separate results in another range.

## The full polar ODE

Use the \(k=2,d=0\) case of (1)–(3) in that theorem, with \(a,c>0\), \(a<c\). Write \(W=\log(c/a)\), \(s=2\sqrt{ac}\,r\), \(w=2h+W\). Its exact equation and geometric relations are
\[
 \begin{split}
 w_{ss}+s^{-1}w_s&=-\sinh w,\qquad w(0)=W,\quad w_s(0)=0,\\
 p(s)&=\frac{s e^{w(s)/2}}{2c},\qquad dt_{\rm out}=\frac{e^{w(s)/2}}{2c}\,ds,\qquad
 p_{t_{\rm out}}=1+\tfrac12s w_s,\\
 \ell&=c(1+e^{-w}\cos2u),\\
 m_{\rm out}&=c e^{-w}\sin2u,\qquad n=c(1-e^{-w}\cos2u).
 \end{split}
\]
Thus the principal values are \(c(1\pm e^{-w})\) and \(K=c^2(1-e^{-2w})\). The complete disk has both exact fundamental forms, including the regular Cartesian center. The physical immersion follows by integrating its flat Gauss–Weingarten system on that simply connected disk. Choosing a normal consistently, the incoming mixed trace is \(-m_{\rm out}\). Either the material angle or the phase \(2u\mapsto 2u+\phi\) can be fixed in advance.

For every \(W>0\), let \(s_0(W)\) be the first zero of \(w\), and \(b(W)=-s_0w_s(s_0)\). While \(w>0\), \(w\) decreases and \(-sw_s=\int_0^s \sigma\sinh w(\sigma)\,d\sigma\) increases strictly. The solution stays regular on each bounded interval where \(w\ge0\). Let \(j\) be the first positive zero of \(J_0\). On \(0<s<j\) where \(w>0\),
\[
 [s(J_0w_s-J_0'w)]'=-sJ_0(\sinh w-w)<0 .
\]
If \(w\) remained nonnegative until \(j\), the bracket there would be \(-jJ_0'(j)w(j)\ge0\), a contradiction. Hence \(0<s_0(W)<j<2.405\). The last numerical upper bound follows directly from the alternating power series: at \(x=481/200\) its degree-eight partial sum in \(z=x^2/4\), \(\sum_{n=0}^8(-1)^n z^n/(n!)^2\), is negative by rational arithmetic and upper-bounds \(J_0(x)\). This elementary check needs no assumption about higher Bessel zeros. The first zero of \(w\) is simple, so it and \(b(W)>0\) depend continuously on \(W\). Near the regular center, the standard radial integral equation gives the same continuous dependence as in the short disk proof.

As \(W\downarrow0\), \(b(W)\le j^2\sinh(W)/2\to0\). To obtain large values, put \(\xi=e^{W/2}s,\ u_W(\xi)=w(e^{-W/2}\xi)-W\). This regular radial solution obeys
\[
 u_W''+\xi^{-1}u_W'=-\tfrac12e^{u_W}+\tfrac12e^{-2W}e^{-u_W},
 \quad u_W(0)=u_W'(0)=0 .
\]
On each fixed bounded \(\xi\)-interval, \(u_W\to u_\infty=-2\log(1+\xi^2/16)\) in \(C^1\). Indeed the radial Volterra equation has local uniform contraction near the regular center. Away from that center ordinary continuous dependence and continuation along the bounded limiting solution give the result. Its right hand side at the limit is \(-e^{u_\infty}/2\) by direct differentiation. On each such fixed interval \(w=W+u_W>0\) for all sufficiently large \(W\). Monotonicity of \(-s w_s\) before the first zero now gives
\[
  \liminf_{W\to\infty} b(W)\ \ge\ -\xi u_\infty'(\xi)
  =\frac{4\xi^2}{16+\xi^2}.
\]
Taking \(\xi\to\infty\) gives a lower limit at least \(4\). Neither monotonicity of \(b(W)\) nor a unique shooting root is needed.

For the given \(V\), select \(W\) with \(b(W)=2(1+V)\) by the intermediate value theorem. Set \(c=s_0(W)/(2P),\,a=c e^{-W}\). Then \(p(s_0)=P,\ p_{t_{\rm in}}=-p_{t_{\rm out}}=V\), and \(p_{tt}=0\) at the rim. Throughout the disk \(0\le w\le W\), and the largest principal value is \(2c=s_0/P<2.405/P\). At the rim the physical traces in the incoming frame are
\[
  (\ell,m,n)=c(1+\cos2u,\ -\sin2u,\ 1-\cos2u).
\]
Both scalar conditions, radius and slope, hold simultaneously. The outermost circle has rank-one second form rather than a totally flat second form.

## Prescribing the second jet with either sign

For \(W\) in a finite closed interval \([W_-,W_+]\) chosen with
\(b(W_-)<2(1+V)<b(W_+)\), let \(s(W,\tau)\) be the crossing near \(s_0(W)\) with \(w=\tau\). The first-zero derivative has a strictly negative maximum on this compact family. The implicit function theorem and compactness therefore give a single \(\delta>0\) for both signs \(|\tau|\le\delta\), with \(w_s<0,\ s(W,\tau)>0\) throughout. Shrink \(\delta\) so that \(\tau<W_-\) and the same two side inequalities for \(-s w_s\) hold at \(W_\pm\) for every \(|\tau|\le\delta\). Choose
\[
 c=\frac{s(W,\tau)e^{\tau/2}}{2P},\qquad
 a=c e^{-W}.
\]
At this first crossing,
\[
    K_{\rm rim} P^2=\tfrac12 s(W,\tau)^2\sinh\tau,\qquad
    p_{t_{\rm in}}=-1-\tfrac12s w_s.
\]
At \(\tau=\delta\) the first expression has a positive uniform lower bound, and at \(\tau=-\delta\) a negative uniform upper bound. Thus for every sufficiently small prescribed signed \(\mathcal K=K_{\rm rim}P^2\), the two continuous residuals \((-s w_s-2(1+V),\ s^2\sinh(\tau)/2-\mathcal K)\) have opposite signs on the corresponding opposite sides of the rectangle. The two-dimensional intermediate value theorem (Poincaré–Miranda) gives a common zero. In particular \(p_{tt}=-K_{\rm rim}P\) is fixed independently of the radius and slope. The sign of \(\tau\) is that of the requested curvature. For positive curvature \(w\ge\tau>0\) all the way to the rim and both principal values remain positive. For negative curvature a short annulus with negative \(K\) is included. By shrinking \(\delta\) further, for every \(\epsilon>0\) the full absolute principal bound persists as \((2.405+\epsilon)/P\), by uniform continuity on this compact family. The proof supplies existence of a neighborhood of zero and does not assign a numerical size to it.

The potential use of a positive terminal curvature matters for a reflection-preserving bridge. On any vertical mirror-fixed material meridian the mixed shape is zero. If the bridge has strictly negative \(K\) all the way up to the terminal circle and starts with \(\ell>0\) on that meridian, it has \(\ell>0,n<0\) there until the endpoint. It cannot converge there to \(\ell=0,n=2c\), as would be required at one of the axial points of the parabolic rim when its mirror meridians are identified. A short positive receiving part or a bridge that breaks this extra mirror avoids that particular argument. This is a constraint on the joining construction. It does not alter the disk existence result.

A superhemispherical immersion does not inherit the short-disk normal-tube argument, since its full \(p_t\) is no longer positive. The full cap still needs its own embedding and two-point evidence if used in a closed carrier. Even an embedded disk must check all cap–bridge and opposite-cap pairs, the entire annular Gauss and development equations, and the material and unmarked displacement requirements.
