# Continuous positive-cap symbols have no separating measure, but exact compactly supported simultaneous elliptic kernels disappear

**Proved.** Fix \(I=[b_0,b_1]\subset(0,\infty)\), \(b_0<b_1\). Consider the real two-component functions on \(I\)
\[
 k_s(b)=\left(\frac{s^2-b}{(s^2+b)^2},\frac{-2s}{(s^2+b)^2}\right),\qquad -\infty<s<\infty.
\]
These are the normalized slope symbols in the quadratic positive-cap calculation. Their **positive finite linear combinations are uniformly dense in \(C(I,\mathbb R^2)\)**. This applies to a continuous time parameter when its elliptic shape label \(b(t)\) is one-to-one. If a shape label repeats, the symbols take the same value at every occurrence.

Indeed a separating functional would give two finite signed measures \(\alpha,\beta\) on \(I\), with \(F(s)=\int k_s\cdot(d\alpha,d\beta)\ge0\) for all real \(s\). Each component has zero integral over the real line, by differentiation of \(s/(s^2+b)\) or by oddness. On compact \(I\) the kernels admit a common integrable majorant. Thus \(\int F=0\), hence \(F=0\) everywhere by continuity. Write \(S_\alpha(z)=\int_I(z+b)^{-1}d\alpha(b)\), and similarly for \(\beta\). Taking the odd part gives \(S_\beta'(z)=0\) on \(z>0\). The even part gives \(2zS_\alpha'(z)+S_\alpha(z)=0\). Both transforms are \(O(z^{-1})\) at infinity. A constant and a multiple of \(z^{-1/2}\) with this decay both vanish. Expansion at infinity and polynomial approximation on \(I\) give \(\alpha=\beta=0\). Hahn–Banach separation proves density.

There is a practical finite sufficient test for any proposed positive atoms \(w_j,s_j\) and any target \(f\) with known coordinatewise Lipschitz constants \(L_1,L_2\). If a grid covers \(I\) to distance \(h\) and the two errors there are bounded by \(d_1,d_2\), the uniform errors are at most
\[
 d_1+h\!\left(L_1+\frac{3}{b_0^2}\sum_jw_j\right),\qquad
 d_2+h\!\left(L_2+\frac{4}{b_0^{5/2}}\sum_jw_j\right).
\]
These follow by differentiating the two rational entries in \(b\). The total weight matters when passing from finite grids to continuous time or estimating the physical cost of the waves.

## Compact supports and the positive elliptic family

Set \(L_b=\partial_1^2+b\partial_2^2\) in a fixed planar chart. If \(L_bu_b=H\) for infinitely many distinct \(b\) with a positive finite accumulation point, and \(H,u_b\) are compactly supported distributions on the plane, then \(H=0\) and all \(u_b=0\). For fixed complex \(\eta\ne0\), the entire function \(\widehat H(\zeta,\eta)\) vanishes at every \(\zeta=i\sqrt b\,\eta\). The identity theorem, then continuity in \(\eta\), gives \(\widehat H=0\). The elliptic symbols are nonzero on real frequencies off the origin, so the transforms of the compactly supported \(u_b\) also vanish. In particular, the exact compactly supported product construction for finitely many elliptic factors cannot be passed to a continuum with a nonzero common source.

## A constructive approximate kernel with the same physical support at every time

Let \(A\in C^\infty_c\) be a real packet in the chart, \(\xi\ne0\) a fixed real direction, \(q_b=\xi_1^2+b\xi_2^2\) and \(B_b=2(\xi_1\partial_1+b\xi_2\partial_2)\). Choose an integer \(m\ge2\). With \(v_{-1}=0\), set
\[
 v_0=-A/q_b,\qquad v_j=(iB_bv_{j-1}+L_bv_{j-2})/q_b\quad(1\le j<m).
\]
Use \(u_b=\operatorname{Re}[e^{i\lambda\xi\cdot x}\lambda^{-2}
\sum_{j=0}^{m-1}\lambda^{-j}v_j]\) and \(H=A\cos(\lambda\xi\cdot x)\). Every field is supported on the fixed support of \(A\) and depends smoothly on \(b\). Conjugation of \(L_b\) by the exponential gives \(-\lambda^2q_b+i\lambda B_b+L_b\); all but the last two powers cancel. Uniformly for \(b\in I\),
\[
 \|L_bu_b-H\|_\infty\le C_m\lambda^{-m},\qquad
 \|D^j u_b\|_\infty\le C_m\lambda^{j-2}\quad (0\le j\le2,\ \lambda\ge1).
\]
The same bounds allow any fixed number of derivatives in \(b\), with constants depending on that number. For matrices \(C_b(x)\) uniformly bounded in \(C^1\),
\[
 \lambda^2\int (\nabla u_b)^T C_b\nabla u_b\,dx
   =\frac{1}{2q_b^2}\int A^2\,\xi^TC_b\xi\,dx+O(\lambda^{-1}).
\]
One integration by parts in the nonzero direction \(\xi\) bounds the oscillatory double-frequency term. Disjoint packets have no quadratic cross terms. Fixed finite coefficients in their positive combination are obtained by multiplying their amplitudes by square roots.

In particular, to produce a quadratic change of size \(\delta\) with a **fixed finite list of normalized packets and weights**, take the multiplier \(\lambda\sqrt\delta\) and \(\lambda=\delta^{-\eta}\), \(0<\eta<1/2\). The second spatial derivatives cost \(O(\delta^{1/2-\eta})\). The common first-order equation leaks by \(O(\delta^{1/2+(m-1)\eta})\), and the error in the displayed quadratic averages is \(O(\delta^{1+\eta})\). The first exponent can be made larger than any given number by fixing \(m\) before sending \(\delta\) to zero. These are uniform estimates for the constant-coefficient family on the packet support. A quantitative full-cap correction also requires the true variable-coefficient equations, the higher variations of the actual equations, and uniform control of the weights and supports used for successive normalized defects. Density on the interval gives no bound on those weights as the target changes.
