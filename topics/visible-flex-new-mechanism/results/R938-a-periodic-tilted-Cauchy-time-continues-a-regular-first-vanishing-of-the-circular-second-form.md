# A periodic tilted Cauchy time continues a regular first vanishing of the circular second form

Let \(g=dt^2+p(t)^2du^2\), \(u\in\mathbb R/(2\pi\mathbb Z)\), with \(p\in C^5,\ p>0,\ p''>0\) on an open neighborhood of a compact one-sided cylinder ending at \(t=t_0\). Write the second form in the orthonormal basis \(p^{-1}\partial_u,\partial_t\) as \((\ell,m,n)\). Suppose one true periodic Gauss–Codazzi solution extends \(C^4\) from the inside **up to** the entire last circle, with \(\ell>0\) before \(t_0\) and \(\ell\ge0\) there. Assume \(m(t_0,\cdot)\) has zero circular mean. This holds for a vertical mirror of the specified material with the geometrically transported normal, since \(m\) is odd. If there are two vertical mirrors use the corresponding half-turn and reflection on all the input data.

Then the entire solution extends as a periodic classical solution for some fixed positive radial width beyond \(t_0\) at the same \(g\), even if the zero set of \(\ell(t_0,\cdot)\) has intervals or infinitely many components. The extension agrees with the complete old solution. If the old Euclidean frame and position descend, the continued ones descend. No physical curvature bound or initial value of \(p\) is changed by the coordinate choice. The conclusion gives an open local extension. Its width and curvature bounds need separate estimates to pay a specified distance or reach.

## A common time on the whole circle

Evaluate \(p_0,m_0\) at \(t_0\) and fix a small \(\epsilon>0\). Choose a zero-mean periodic primitive \(\psi\) of \(d=\epsilon p_0m_0\). Use \(\tau=t-\psi(u)\) and keep \(u\). If \(m_0\) is odd and half-turn periodic, \(\psi\) is even and half-turn periodic, so both original reflections preserve \(\tau\). In the coordinate basis \(\partial_u|_\tau,\partial_\tau\) the three second-form coefficients are
\[
 a=p^2\ell+2dpm+d^2n,\qquad b=pm+dn,\qquad c=n .
\]
The metric is \((d\tau+d\,du)^2+p(\tau+\psi)^2du^2\); its area density is \(p\) and the Gauss equation is \(ac-b^2=-D\), \(D=pp''>0\). At the last circle,
\[
 a/p_0^2=\ell+\epsilon m_0^2(2+\epsilon n_0).
\]
For \(\epsilon\|n_0\|_\infty<1\) this is strictly positive everywhere, since \(\ell=0\) forces \(m_0^2=p''/p>0\). Positivity holds over a one-sided band of width independent of sufficiently small \(\epsilon\), although its lower bound depends on \(\epsilon\). Indeed take a neighborhood of the compact zero set on which \(m_0^2\) is bounded below. There \(p m\) stays close to \(p_0m_0\) and the positive linear term in \(\epsilon\) absorbs the quadratic term. On the remaining compact part \(\ell\) is bounded below. Take the band small enough for these two estimates and then \(\epsilon\) small enough that \(\operatorname{osc}\psi\) is less than one quarter of this band width. If the zero set is empty an ordinary untilted time suffices.

With indices \(1=u,\ 2=\tau\), write \(h_{11}=a,\ h_{12}=b,\ h_{22}=c=(b^2-D)/a\). The two Codazzi equations give
\[
 a_\tau=b_u+\Gamma^k_{21}h_{k1}-\Gamma^k_{11}h_{2k},\qquad
 b_\tau=c_u+\Gamma^k_{22}h_{k1}-\Gamma^k_{12}h_{2k}.
\]
They are a system \(U_\tau+A(U)U_u=Q(U)\) for \(U=(a,b)\), with explicit dependence on the fixed coordinates understood:
\[
 A=\begin{pmatrix}0&-1\\c/a&-2b/a\end{pmatrix},\qquad
 v_\pm=(-b\pm\sqrt D)/a .
\]
In the second component of \(Q\) the prescribed derivative of \(D\) contributes \(-D_u/a\). On a compact portion with \(a,D>0\) these speeds are distinct, with a uniform positive separation. Taking \(R\) with columns \((1,-v_\pm)^T\) gives the positive symmetrizer \(S=R^{-T}R^{-1}\). Both \(S\) and \(SA\) are symmetric, and \(S\) is uniformly positive there.

The old upper boundary in these coordinates is \(\tau=t_0-\psi(u)\). In the directions \((1,v_\pm)\) in \((\tau,u)\), the rates of true material \(t\) are \(1+d v_\pm\). Their product and sum there are
\[
 (1+dv_+)(1+dv_-)=p_0^2\ell/a,\qquad
 2+d(v_++v_-)=2(p_0^2\ell+d p_0m_0)/a .
\]
The product is nonnegative and the sum strictly positive, including at \(\ell=0\). Both rates are nonnegative. Consequently the outward energy flux quadratic form \(S(I+dA)\) of the **old** solution is positive semidefinite on its entire upper boundary. This fact will preserve the old solution without any independent side trace on isolated or extended characteristic arcs.

## Continuing across a weakly outgoing periodic boundary

Fix a small \(\eta>0\), and use the two full periodic time slices
\[
 \tau_-=t_0-\max\psi-\eta,\qquad
 \tau_+=t_0-\min\psi+\eta .
\]
The lower one is strictly inside the known band. Choose \(\eta\) and the preceding \(\epsilon\) small enough that the physical metric stays defined and \(D>0\) on this whole slab, and all points with \(t\le t_0\) lie in the known band. Extend \(\log a\) and \(b\) from the known side to generate a reference \(\widetilde U=(\widetilde a,\widetilde b)\) on this slab, with \(\widetilde a\) strictly positive. For example in coordinates \((t,u)\) reflect to five points \(t_0-j(t-t_0)\), \(j=1,\ldots,5\), with the constant Vandermonde weights matching the derivatives of orders zero through four at \(t_0\). Use the resulting extension only in a collar small enough for all five reflected points to exist, and a fixed smooth cutoff to a constant further away. Exponentiate the extended first component. The result is \(C^4\), periodic, equals the old field on the known side, and can preserve the original mirrors. For the mirror-even coefficients \(\log a\), and mirror-odd \(b\), take an even constant and zero respectively outside the collar.

Define \(F=\widetilde U_\tau+A(\widetilde U)\widetilde U_u-Q(\widetilde U)\). This is at least \(C^2\) and vanishes on \(t\le t_0\), with all derivatives of order at most two vanishing at \(t=t_0\). Let \(\chi_\delta(t)\) be one for \(t\le t_0+\delta/2\), zero for \(t\ge t_0+\delta\), with its first two derivative bounds \(C_j\delta^{-j}\). Then
\[
 \sup_{\tau\in[\tau_-,\tau_+]}\|\chi_\delta F(\tau,\cdot)\|_{H^2(S^1)}\longrightarrow0 .
\]
To see this, write the derivatives first in \((t,u)\). Uniform Taylor remainders of order two from the zero side give \(o(\delta^{2-j})\) for the derivatives of \(F\) of total order \(j\le2\) on the support exterior to \(t_0\). Changing to fixed \(\tau\) adds only bounded coefficients \(d,d_u\). This argument requires finite regularity only.

Solve for a correction \(Z\) with zero initial data on \(\tau_-\):
\[
 Z_\tau+A(\widetilde U+Z)Z_u=
 Q(\widetilde U+Z)-Q(\widetilde U)
 -[A(\widetilde U+Z)-A(\widetilde U)]\widetilde U_u-\chi_\delta F .
\]
For sufficiently small \(\delta\) this has a small \(H^2\) solution on the **entire fixed slab**. Here smallness is imposed on the forcing, after \(\epsilon,\eta\) and the reference have already been fixed. Indeed, on a fixed small \(H^2\) ball, one-dimensional Sobolev embedding bounds \(\|Z\|_{C^1}\), the positive pivots persist, and the two source differences have \(H^2\) norm at most \(C\|Z\|_{H^2}\). Commute the equation with \(1,\partial_u,\partial_u^2\), use \(S(\widetilde U+Z)\), and integrate around the circle. The second commutator has terms \(2A_u Z_{uu}+A_{uu}Z_u\), bounded in \(L^2\) by \(C\|Z\|_{H^2}\). The derivative of the symmetrizer uses at most the bounded first derivatives, including \(Z_\tau\) from the equation. The square-root energy therefore satisfies an upper differential inequality \(E'\le C(E+\|\chi_\delta F\|_{H^2})\), with equivalence \(E\asymp\|Z\|_{H^2}\). The usual local construction follows by freezing the smooth coefficients at the preceding iterate and solving the linear strictly hyperbolic systems on the periodic circle by their two characteristic transports. The same commuted estimate bounds the iterates on short common intervals. The difference estimate in \(L^2\) contracts on a sufficiently short interval since the differing transport coefficients multiply a bounded first derivative of the preceding iterate. The limit has the asserted bound, by weak compactness and strong convergence in every smaller Sobolev norm. Repeating using the bound and Gronwall covers the fixed slab while staying in the chosen ball. Smooth approximations to the finite-regularity coefficients give the same estimates. In particular the limit is classical \(C^1\) for the form system, by the same smaller Sobolev norms with exponent above \(3/2\) and the equation.

The total field \(U=\widetilde U+Z\) solves the unforced original system for \(t\le t_0+\delta/2\). To check exact preservation, subtract the two true equations only on \(t\le t_0\) and write the principal part with the **old** coefficients. The principal coefficient difference times \(U_u\) is bounded by \(C|U-U_{\rm old}|\). Integrate the old symmetric energy of their difference on the periodic known region between \(\tau_-\) and any later constant time. The moving top boundary \(t=t_0\) has outward covector proportional to \((1,d)\) in the ordered variables \((\tau,u)\), so its flux is nonnegative by the preceding product-sum computation. There are no other side boundaries and the initial energy is zero. The divergence inequality and Gronwall give zero remaining energy at every time. One may integrate on the domains with the top graph truncated by a constant time; their corners have measure zero, and the statement for all time slices follows by continuity. Thus \(U=U_{\rm old}\) on the full known part. Uniqueness of the forced time problem preserves the mirror parities when present.

Take \(0<\delta/2<\eta\). The slab includes every true circle for \(t_0\le t\le t_0+\delta/2\). Recover \(c\) algebraically and undo the coordinate transformation. This gives exact Gauss and both Codazzi equations there and the old tensor on the overlap. Integrate the corresponding flat Gauss–Weingarten and solder equations on the simply connected cover. Parallel transport preserves the prescribed frame metric. The periodic generator is homotopic to a circle inside the old piece: if the Euclidean rotation and translation return there, they return on the extension with the same initial normalization. This yields an actual isometric immersion of the larger annulus. The argument does not bound interactions with an absent far cap or show that the extended immersion is embedded over a prescribed width.

## Relation to characteristic data and to the retained material field

For \((s,y,H)=(u,t,p)\), the two characteristic variables in [R1159, §2](../../visible-flex-larger-amplitude/results/R1159-exact-full-Gram-continuation-through-every-characteristic-birth-on-a-periodic-strip-of-the-R1151-sphere.md) use \(n\ne0\) and separate data curves. One may not simply prescribe both characteristic variables anew on a fixed characteristic radial boundary. The present argument obtains a single periodic positive time coefficient by using the full previously developed solution and the favorable boundary flux at its first zero. No Fourier sign surgery, modified initial second form or separate side value is used.

In a finite returned field the quantities \(\ell,m,n,\nabla h\), the actual position Gram and independent angular/radial errors must still be resolved. A small denominator in the radial formula \(n=(m^2-p''/p)/\ell\) does not show that the three form components and derivatives have extended smoothly to a first zero. Conversely an integrator failing to cross a small \(\ell\) does not exclude a true continuation of the kind proved here. The conclusion is a continuum assertion for one fixed negative-curvature material; neither convergence of a specific computed field nor a closed full-sphere family follows from it.