# R927. Propagation of marked circular data across all curvature layers of the R912 and R922 material

## 1. A complete circular Cauchy datum on a finite analytic radial partition

Use material arclength \(s\), metric \(ds^2+D(s)^2d\phi^2\), \(D>0\), \(U=D_s,\ K=-D_{ss}/D,\ v=\sqrt{1-U^2}\). Suppose the profile is \(C^2\) on the portion under consideration and piecewise real analytic on a finite partition, with a real analytic extension of each separate profile across its own closed interval endpoints. On an open final interval a one-sided conclusion up to its endpoint needs these assumptions only on compact subsets. Assume \(v>0\). Take the marked immersion
\[
 F_0=c_0+D(s)(e_x\cos\phi+e_y\sin\phi)+Z_0(s)k,\qquad
 Z_{0,s}=\pm v .
\]
If a \(C^2\) isometry \(F\) of the full periodic annulus has this *same position and transverse derivative* at every angular label on its initial circle, then \(F=F_0\) on the whole union of these pieces until \(v=0\). The actual limiting position agrees at any endpoint obtained by continuity, even if \(v\) tends to zero there. Only the reference material is assumed analytic. The unknown spatial immersion can be merely \(C^2\).

On a closed analytic subpiece the real zeros of \(K\) are finite unless \(K\) vanishes identically. At a finite-order zero, orient \(s-s_*=t\ge0\) into the succeeding nonzero component. There \(\sqrt{|K|}=t^{n/2}\sqrt{a(t)}\) with \(n\ge1,\ a(0)>0\) analytic. Thus \(c=\sqrt{|K|}\) is absolutely continuous up to 0 and increasing on a short right interval. No uniform bound on \(c'/c\) at zero is used. Each later component has an initial trace from the preceding one. The argument below gives this propagation without needing a numerical list of zeros.

Set \(f=b_{\phi\phi}/D,\ p=-b_{s\phi}/D,\ Q=(p^2+K)/f\), orienting the unit normal to give the reference \(f_0=v>0\). Angular differentiation of the two marked traces supplies \(f=v,p=0\) initially. In a whole short strip \(f>0\). The \(C^1\) moving-frame identity gives Gauss pointwise and Codazzi distributionally exactly as in R875 §1. In particular \(f_s+p_\phi=DUQ,\ p_s+Q_\phi=-2Up/D\). In the true mass coordinate \(z=\int_0^\phi f\,d\phi\), write \(a=1/f,\ b=p/f,\ a_0=1/v\), and
\[
 G=p(s,0)+\int_0^z DU(b^2+Ka^2)\,d\zeta,\qquad g=G_z,\quad g_0=DUK a_0^2 .
\]
The integrated first balance law makes this coordinate and its inverse \(C^1\), even for continuous second form, and its period is allowed to vary. The two conservation equations there are
\[
 a_s+(Ga-b)_z=0,\qquad b_s+(Gb+Ka)_z=-2Ub/D .
\]
The reference satisfies \(a_0'=-g_0a_0\). All bounds needed below are on a short full circumference where \(f\) and \(v\) stay positive. They extend the equality by continuity whenever the reference \(v\) is still positive.

### Negative side

For \(K=-c^2<0\) use \(E_\pm=b\pm c(a-a_0)\), as in R875 §§2–3. Along the two fields \(\partial_s+(G\mp c)\partial_z\), respectively, the sources are
\[
 -2Ub/D-gE_\pm\mp ca_0(g-g_0)\ \pm c'(a-a_0).
\]
Here \(|b|\le Y,\ c|a-a_0|\le Y\) with \(Y=\max\|E_\pm\|_\infty\); the first three terms are bounded by \(CY\) uniformly as \(c\downarrow0\), by the displayed formula for \(g\). Characteristics exist uniquely and give the integrated equation because \(G_z\) is continuous, also on the moving cover; no derivative of a second-form component is needed. On a compact strictly negative interval the remaining bound is \((|c'|/c)Y\) and ordinary Gronwall propagates zero. At an initial zero let \(A(t)=\sup_{0\le s\le t}\|a-a_0\|_\infty\to0\). Integrating from the initial trace (or first from a positive cutoff) gives \(Y(t)\le C\int_0^tY+A(t)c(t)\), since \(\int_0^t c'=c(t)\). Hence \(Y=o(c)\). For \(0<r<t\), Gronwall on the interior gives \(Y(t)\le Y(r)e^{C(t-r)}c(t)/c(r)\). Let \(r\downarrow0\). This proves the same zero result at every one-sided finite-order zero, including high even order.

### Positive side and flat intervals

For \(K=c^2>0\) pull back by the full \(G\)-flow, as in R883 §§1–3. Its positive Jacobian \(J\) solves \(J_s=gJ\); its period in the transported coordinate \(y\) is constant. With \(Y=(c(a-a_0),b)\), \(P=\mathrm{diag}(1,0)\), \(B_0=\left(\begin{smallmatrix}0&\partial_y\\-\partial_y&0\end{smallmatrix}\right)\) the exact equation is
\[
 JY_s=cB_0Y+J[(c'/c)PY+VY],\quad
 V=\begin{pmatrix}-g-a_0DUc^2(a+a_0)&-c a_0DU b\\0&-g-2U/D\end{pmatrix}.
\]
The remaining coefficients are bounded independently of \(1/c\). On compact strictly positive strips the time-mollification and integration-by-parts identity of R883 §2 gives \(Y\in H^1_{\rm loc}\); this interior estimate uses a lower bound for \(c\) only on the compact interior strip. Let \(H=\int J|Y|^2,\ N=(\int Y\cdot B_0Y)/H\) on components with \(H>0\). The anticommutator \(PB_0+B_0P=B_0\), Cauchy–Schwarz and completion of the square in the weighted variance of \(J^{-1}B_0\) give, at \(N>0\),
\[
 N'\ge-(c'/c+C)N-C/c,\qquad (cN^+)'\ge-C(cN^++1).
\]
These are the R883 §3 inequalities with transverse coordinate directed away from a zero so \(c'\ge0\). The second one is also valid where \(N\le0\). Integrating backwards from an interior point bounds \(cN^+\). At a positive interior left endpoint the ordinary bounds forbid \(H\) from rising from zero. At the parabolic endpoint the first energy identity gives
\[
 H'\le CH+2cc'\int J|a-a_0|^2\,dy,\qquad
 H'\le(C+2c'/c)H .
\]
Bounded \(J\) and the actual initial second-form traces send the integral in the first bound to zero. Use \(\int_0^t2cc'=c(t)^2\) to obtain \(H=o(c^2)\), then the second bound on \([r,t]\) gives \(H(t)\le H(r)e^{C(t-r)}c(t)^2/c(r)^2\). Sending \(r\downarrow0\) gives the contradiction on a positive component. Interior continuation away from zero uses the locally bounded \(|c'|/c\) in the same argument. This proof works for the one-sided monotone \(c\) above, without a simple-zero requirement.

On a genuine interval \(K=0\) the transported equations reduce to \((Jb)_s=-2UJb/D\) and \((Ja)_s=b_y\). From \(b=0\) one gets \(g=0,\ J=1\) using a fresh flow based at that interval, so \(a=a_0\) since \(U,v\) are constant there (R883 §4). With both original forms fixed in all three cases, integrate the frame and position from the marked Cauchy circle to identify the actual immersion itself. At each interval end continuity of position and tangent gives a fresh full marked datum. Finitely many intervals and zero points prove the claim.

## 2. A strict speed bound for the actual frozen angular mean

Use the R912 target with \(t\in[0,T],\ T=.80\) equal to the physical base-height increment on the translating piece, before the last centered turn. The following quantities are evaluated in this one raw coordinate. Passing to the reference clock used in R912 merely transforms both radial factors by the same positive Jacobian. Write \(n=(\cos\phi,\sin\phi,0),\ j=n_\phi,\ A=.72+.10 F,\ C=.55(1-F)\) where \(F(t)=f(t/T)\) is the six-piece integrated polynomial clock. Put
\[
 q=(.10-.55\cos\phi)F_t,\quad w=.55\sin\phi F_t,\quad
 L=(1+q^2)^{1/2},\quad P=A+.105/L,\quad Q=.105w/L^2.
\]
The physical parallel is \(Y=C e_x+Pn+(.26+t-.105q/L)k\). Angular differentiation gives \(Y_\phi=Pj-(.105w/L^3)(qn+k)\), so its norm is \(p=(P^2+Q^2)^{1/2}\). The exact target has \(D=\sqrt{\langle p^2\rangle},\ m=\sqrt{\langle |Y_t|^2\rangle}\) and zero mixed component, where brackets mean the uniform angular average. These are intrinsic \(D(t)\) and arclength density \(m(t)>0\) of the prescribed metric. None depend on a trial.

The true bounds \(|F_t|\le2.5,\ |F_{tt}|\le(128/31)/.80^2=200/31\) give \(|q|\le1.625,\ |w|\le1.375,\ |q_t|\le.65(200/31),\ |w_t|\le.55(200/31)\). Since \(|q|/L^3\le2/(3\sqrt3)<.385\) and \(|q|/L^4\le9/(16\sqrt3)<.325\),
\[
 |P_t|\le.25+.105(.385)(.65)(200/31)<.421,\qquad
 |Q_t|\le.105[(.55)(200/31)+2(1.375)(.325)(.65)(200/31)]<.77.
\]
With \(P\ge.72\), the derivative of the Euclidean two-norm satisfies \(|p_t|\le.421+(.105\cdot1.375/.72)(.77)<.58\). Cauchy–Schwarz, or differentiation of the \(L^2\) norm, gives \(|D_t|<.58\). The exact vertical derivative is \(1-.105 q_t/L^3\). By the triangle inequality in angular \(L^2\),
\[
 m\ge1-.105(200/31)\sqrt{(.10)^2+(.55)^2/2}>.72 .
\]
Consequently \(|U|=|D_t|/m<.58/.72<1\), including both ends and each intervening knot. In genuine meridian distance \(ds=m\,dt\), the whole rotational comparison profile exists with \(Z_{0,t}=\sqrt{m^2-D_t^2}>0\).

On each original closed DRIFT cell both \(F\) and its derivatives are polynomials. In a complex neighborhood of that compact real \(t\)-interval, \(1+q^2\) stays uniformly away from zero for every real angle: its real-axis minimum is one, and compactness gives a common neighborhood. Take the analytic square-root continuation of the positive real branch. The finite angular integral of each analytic integrand defining \(m^2,D^2\) is analytic in \(t\), by uniform bounds on a smaller such neighborhood. The two square roots themselves are locally analytic and strictly positive across the real closed cell. Their arclength transformation has nonzero derivative and a one-sided analytic inverse across each endpoint. Thus the finite analytic partition of §1 applies to the material actually frozen. Globally \(F\) has enough common derivatives at the six original cell joins (the acceleration uses a quintic smoothstep joining constants through two derivatives). In particular \(D(s)\) is \(C^2\) and the metric admits the pointwise and weak limits used above.

## 3. The labelled endpoint contradiction and its scope

At the original incoming circle the required world has center \(.55e_x\), radius .825, height .26, and meridian unit derivative \(k\). The reference of §1 with that same center, \(Z_{0,t}>0\) and the original angular labels has exactly those Cauchy traces. Every \(C^2\) exact solution of the prescribed full-circle data must therefore have, at the end of the translating piece, position \(.55 e_x+D(T)n+Z_0(T)k\). The circumference radius here is .925. In particular at material angle \(\pi/2\) its \(x\) coordinate is .55. A separately imposed, actually centered open return at that interface has \(x=0\) there. This already excludes that boundary registration on the translating piece.

Even if a numerical or analytic correction releases the *entire* return, the original hard disk at its far end is enough. For the exact R912 unbent target on the turn use the true base radius \(A(z)=.82-.02u^3[1-(1-u)^{1/3}]\) of R922 §1. Its physical meridian arclength and radial derivative give \(D_s=A'/\sqrt{1+A'^2}\). Thus \(|D_s|<1\) everywhere on its open part, and \(K>0\). At its entrance the reference position and transverse derivative from the previous piece continue with the same center, angular label, and positive choice of height speed. At \(u=0\), \(A-.82\) has a strictly negative quartic leading term. The conforming regular turnover chart or the original height coordinate therefore gives a one-sided analytic \(K\) with positive leading term of order two, including the nonzero offset denominators. The positive argument of §1 continues across it and through every compact subinterval before the terminal flat point. Although \(v\) tends to zero finally, world position continuity still gives \(x=.55\) at the labelled final \((\rho,\phi)=(.80,\pi/2)\). The actual Enneper-free folded disk formula of R912 and R922 at that same label has \(C(0)=0\), hence \(x=0\), for the original even bend, the revised odd bend and every bend size including zero.

This excludes any exact \(C^2\) solution with this **specific** frozen central and rotational-return metric and these two physical Cauchy constraints. It also excludes exact central matching when the centered return itself is required as a hard piece, even if the rest of that stationary cap is assigned another metric. It establishes no numerical lower bound on the Gram error \(10^{-6}\) for a general candidate. The actual R912 outputs retain their original rows, spectra and costs. The R921 and R922 held templates remain unexecuted inputs; fresh calculations need a genuinely different central datum or material. In particular a whole generalized cylinder with nonconstant planar curvature in true arclength has no ambient circular rotation generator; its transverse frame is not the starting frame in this proof. R925 explores such actual data.
