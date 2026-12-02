# A macroscopic noncircular negative shoulder with an injective normal tube and positive initial spherical-disk area transport

Use the [actual doubly curved waist](R938-a-thick-closed-comparison-with-two-exact-negative-shoulders-and-waist-curvature-at-least-point-three.md), of period \(2\pi\), \(b=.30\le\kappa\le k_H=3.125\), with smoothing half-width .04. Its centered convex body contains \(.49B_2\) and is contained in \(1.374B_2\). We develop the new fixed meridian \(p=1+ct^4,\ c=.07,\ 0\le t\le.5\), matching the true vertical waist cylinder. The resulting entire periodic isometric immersion is embedded on \(0\le t\le .43\) and its normal map there is injective for \(|d|<.28\). The construction really transports some of the area needed at an eventual round-disk seam, with an explicitly positive leading coefficient. The far cap and the diameter of any closed extension using this value of \(c\) are open.

## Continue the true solution up to the slope threshold

Put \(q=\sqrt{p''/p},\ \tau=\sqrt3\operatorname{arsinh}(\sqrt c\,t^2),\ A=(\log(p^2q))_\tau,\ B=pp'q\). The previously proved singular-inlet solution has \(L=pl,\ U=m/q,\ n=pq^2(U^2-1)/L\) and \(r=(1+U)/L,\ s=(1-U)/L\). Here \(l,m,n\) are the oriented orthonormal second-form entries in the circumferential and meridional frame; \(l(0,u)=\kappa(u)>0\). The exact diagonal equations are
\[
 D_s r=F,\quad D_{-r}s=G,\qquad D_v=\partial_\tau+v\partial_u,
\quad F=-A(r-s)/2+Br^2s,\quad G=A(r-s)/2+Brs^2 .
\]
On any \(p'(t)<b\), the joint maximum/minimum argument of the preceding proof gives
\[
 1/k_H\le r,s\le (b^2-p'^2)^{-1/2}=M .
\]
Indeed \(A,B\) are positive and \(\int B\,d\tau=p'^2/2\). This bound suffices to continue the smooth positive-time periodic solution on every compact subinterval of \(p'<b\), without a smallness condition on angular derivatives of the inlet. For the derivative cancellation compare [the transported characteristic derivatives in R256](../../visible-flex-held-10pct/results/R256-full-second-turn-of-three-actual-equators.md). Write \(w=r+s,\ P=w r_u,\ Q=w s_u\). Since \(D_s w=F+G+w s_u\) and \(D_{-r}w=F+G-w r_u\),
\[
 \begin{aligned}
 D_sP&=[(F+G)/w+F_r]P+F_sQ,\\
 D_{-r}Q&=G_rP+[(F+G)/w+G_s]Q .
 \end{aligned}
\]
These linear transport equations bound both gradients by Gronwall whenever \(w\) stays separated from zero and their coefficients stay bounded. Start at a positive time already provided by the [true negative entrance](R938-an-exact-negative-entrance-for-the-full-marked-near-stadium-waist.md). Every compact interval from there with \(p'<b\) has bounded \(A,B,M\). The first derivative bound, positivity of \(w\), and the one-dimensional symmetric-hyperbolic continuation estimate then bound each fixed higher Sobolev norm on that compact interval. The angular data in the present application are smooth. Arbitrary finite regularity up to the inlet may instead be obtained by taking a sufficiently high Sobolev index in the original inlet proof. The actual Gauss--Weingarten position and full frame have the waist's trivial monodromy throughout.

At fixed \(t\) the determinant of the shape operator is \(-q^2\). Its trace is \(2(1/p-pq^2rs)/(r+s)\), strictly decreasing in each positive argument, since its derivative in \(r\) is \(-2(1/p+pq^2s^2)/(r+s)^2\). Both eigenvalues are increasing functions of this trace for \(q>0\). Comparing with \(r=s=1/k_H\) and \(r=s=M\) yields
\[
 0<\lambda_+\le k_H/p,\qquad
 -p''/\sqrt{b^2-p'^2}\le\lambda_-<0 .
\]
In particular for \(c=.07,\ 0<t\le.5\) one has \(p'\le.035,\ p''\le.21,\ |\lambda_\pm|\le3.125\), with the limiting inlet values \((\kappa,0)\).

## Normal fibers on a common height slab

Let \(X\) be the actual development starting at height \(h\), \(T=X_t\), \(e=X_u/p\), and \(N=e\times T\) its outward normal. The previous orientation chosen for \(l\) may use the opposite sign of \(N\); magnitude bounds below apply to either choice. Write subscript \(h\) for horizontal projection within this section. The meridional tangent starts at \(e_z\) and turns at speed \(|n|\le p''M\), since \(2rs/(r+s)\le M\). Its angle to vertical at any time is at most
\(\int_0^t p''M\,dt=\arcsin(p'(t)/b)\). Hence \(|T_h|\le p'/b,\ T_z\ge\sqrt{1-(p'/b)^2}\). In particular
\[
 |X_h-\gamma|\le(p-1)/b<.0146,\qquad |N_z|\le p'/b.
\]
Also \(|m|=q|r-s|/(r+s)\le q\). From the meridional normal equation, with exterior horizontal waist normal \(n_0\),
\[
 |N_h-n_0|\le\int_0^t(|m|+p''M p'/b)\,dt
 \le \tau+1-\sqrt{1-(p'/b)^2}<.123 .
\]
Here \(\tau\le\sqrt{3c}\,t^2<.115\); the stated bound follows directly from \(\sqrt{.21}/4<.11457\) and \(1-\sqrt{1-(.035/.3)^2}<.00684\). Similarly the angular unit tangent starts horizontal and \(|e_z\cdot e|\le\int_0^t |m|\,dt\le\tau\).

Consider \(\Phi=X+dN,\ |d|<.28\). For all \(u,t,d\) in the developed half-length strip,
\[
 N_h\cdot\Phi_h\ge.49-1.374(.123)-.0146-.28>.026 .
\]
For its actual height \(Z=\Phi\cdot e_z\), the frame equations give
\[
 Z_t\ge(1-.28\,p''M)\sqrt{1-(p'/b)^2}-.28q\tau>.78 ,
\]
using \(p''M\le .21/\sqrt{.09-.035^2}<.706,\ q<.459\). At the bottom \(Z=h\). At \(t=.5\) every signed section has \(Z-h\ge .5\sqrt{1-(.035/.3)^2}-.28(.035/.3)>.4638\). Thus for each height \(0\le Z-h\le.463\), each \(u\), and each \(d\), the material \(t\) is single-valued. The polar angle of \(\Phi_h\) is regular since \(N_h\cdot\Phi_h>0\).

The Jacobian of \((u,t)\mapsto(\arg\Phi_h,Z)\) has the sign of
\[
  (\Phi_u\times\Phi_t)\cdot\Phi_h
   =p\,\det(I-dS_{\rm out})\,N_h\cdot\Phi_h>0
\]
with the horizontal vector on the right regarded in three dimensions. The exact positive factor in the angle/height determinant is \(1/|\Phi_h|^2\). The true outward shape \(S_{\rm out}\) has eigenvalues of absolute value at most 3.125. At fixed \(Z,d\), the polar angle increases strictly with \(u\), since \(Z_t>0\). Its winding is one by continuous variation in \(Z\) down to the known convex waist parallel, where \(\gamma+d n_0\) contains the origin strictly. Thus a unique material pair serves each angle and height in the common slab for that \(d\). At fixed angle and height the radius increases strictly with \(d\): the full normal-map Jacobian is \(p\det(I-dS_{\rm out})\ne0\), so this radial derivative cannot vanish, and on the connected common slab it has its positive waist sign. This proves joint injectivity there. Finally every signed normal based at \(t\le.43\) stays in that slab since \(0\le Z-h\le.43+.28(.035/.3)<.463\). The two-sided normal-map assertion includes all pairs of actual bases in the truncated collar. It gives neither a reach estimate for a future cap nor a boundary nearest-point theorem for tangent directions at the artificially cut edge.

## The real development starts paying the round-disk area deficit

Use the signed work identity of [the full round disk and annular area](R938-a-global-convex-disk-and-the-annular-area-needed-to-close-the-true-static-waist.md). With \(e_r,e_\theta\) the auxiliary planar polar directions, \(S_u=p(l e_\theta+p'me_r)\); write \(S=a_t e_r+d_t e_\theta\) for its translation-fixed periodic primitive. Here subscripts on \(a_t,d_t\) label the time slice, and do not denote differentiation. The half-period symmetry fixes the primitive by requiring \(S(u+\pi)=-S(u)\). The area \(\mathcal A=\tfrac12\oint S\times S_u\,du\) obeys
\[
 (\mathcal A+\pi p'^2)'=-(1+pp''-p'^2)\oint d_t\,m\,du .
\]
At the waist \(S=a e_r+a' e_\theta\) with
\[
 a=(1+\partial_u^2)^{-1}\kappa=\tfrac12\int_0^\pi\sin v\,\kappa(u+v)\,dv .
\]
The inverse kernel follows by integrating twice by parts and using the half-periodicity. Continuity gives \(d_t\to a'\) uniformly.

To compute the actual first signed change, use the equation
\[
 \partial_\tau(p^2q U)=p^2q\,\partial_u[(U^2-1)/L].
\]
The angular derivative on the right after the scalar factor converges uniformly to \(\kappa'/\kappa^2\), by continuous \(H^3\) convergence at the singular inlet. As a function of \(\tau\), \(p^2q=C_c\sqrt\tau(1+O(\tau^2))\) for fixed \(c>0\). Integration yields \(U=(2/3)\tau\,\kappa'/\kappa^2+o(\tau)\) uniformly. Since \(q\tau=6ct^3+o(t^3)\), the actual mixed second form is \(m=4ct^3\,\kappa'/\kappa^2+o(t^3)\). Consequently
\[
 \mathcal A(t)+\pi p'(t)^2
 =\mathcal A(0)+ct^4 J+o(t^4),\qquad
 J=-\int a'\kappa'/\kappa^2\,du=\int a/\kappa\,du-2\pi .
\]
The second equality is periodic integration by parts using \(a''+a=\kappa\). Symmetrize the inverse kernel using \(v\leftrightarrow\pi-v\) and translation in the \(u\) circle:
\[
 J=\tfrac14\int_0^\pi\sin v\int_0^{2\pi}
 \frac{(\kappa(u+v)-\kappa(u))^2}{\kappa(u)\kappa(u+v)}\,du\,dv.
\]
This is strictly positive for every nonconstant positive half-periodic waist. For this new material, take \(v\in[\pi/4,3\pi/4]\). Both high cores \({\rm dist}(u,\pi\mathbb Z)\le 1/3\) have exact curvature 3.125 and translate into the exact low plateau .30. Indeed the breakpoint \(u_0=(8/25)(\pi/2-51\pi/452)\) obeys \(.388<u_0<.390\); \(1/3<u_0-.04\) and \(\pi/4-1/3>u_0+.04\). Translation in the other direction gives disjoint low-to-high sets of the same measure \(4/3\). Thus
\[
 J\ge\frac{2}{4}\frac43\sqrt2\,(3.125/.30+.30/3.125-2)>8 .
\]
The sign applies on a nonzero initial interval of this particular nonlinear solution. The coefficient is an inlet asymptotic; no extrapolation of \(o(t^4)\) to \(t=.43\) or \(t=.5\) is made. A genuine polar closure would have to deliver the complete deficit at the far seam, satisfy the full Dirichlet-to-normal boundary function there and pass the global embedding, diameter and normal tests on that completed physical state.
