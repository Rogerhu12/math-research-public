# One thick closed input with its twofold planar-waist resonance retained and every higher integer resonance removed

Start with the [slow positive entrance and bounded negative physical turn](R938-a-thick-slow-entrance-and-bounded-negative-turn-with-an-exact-regular-waist-mode.md), at its true complete spherical Robin zero. There are arbitrarily small changes in a compact subannulus of its positive entrance for which the entire unit-frequency meridian transfer and the regular twofold waist column are **exactly** preserved, and every other integer planar-waist frequency \(k\ge1\) is nonresonant. The whole physical exterior is preserved as a labelled embedding. The changed closed references still have \(D<2.38\), reach at least \(1/4\), and pass the whole positive angular test on the slow entrance at \(B=4.2\). These are Neumann waist columns for a planar vertical belt, which has zero mixed-shape inlet. Different torsion boundary conditions use different transfer columns.

This settles the question of *exact* additional integer resonances for a choice of nearby thick input; it gives no uniform lower bound for its infinitely many nonzero transfer factors. The all-mode function-space inverse and finite nonlinear resonant equations in the [whole-cap construction](R938-a-whole-cap-Green-equation-for-finite-bends-of-the-strictly-thick-inverse-material-2326.md) remain separate.

## The actual analytic entrance and spectral independence

Use the physical canonical coordinate \(x\), and let \(R\) be the true spherical tail radius. Normalize \(s=Rx,\ q=Q/R^2\), so \(q=1\) on the true tail. Let \(C_\lambda\) solve \(C_\lambda''=\lambda q C_\lambda,\ C_\lambda(0)=1,\ C_\lambda'(0)=0\) and let \(U\) solve \(U''=qU,\ U(0)=0,\ U'(0)=1\); primes now denote \(s\)-derivatives. Write \(A=C_4\). The physical lens construction gives \(A>0\) through the entire core and \(A'=-2A\) on its sphere. Thus \(w=-A'/(2A)\) is well-defined with \(w=1\) on the tail, and \(q=w^2-w'/2\).

On the beginning of the actual positive entrance \(n_0=d\,t^2\) for a positive constant \(d\) in true arclength \(t\), so \(\beta=\pi/2-dt^3/3\). The right-hand analytic germ of \(p=1-\int_0^t\sin(dv^3/3)\,dv\) is even; \(\sigma=\cos(dt^3/3)\) is even. The normalized coordinate \(s=R\int_0^t\sigma/p^2\,dv\) is odd, analytic and invertible there. Consequently the right germ \(q(s)\) is even analytic, with \(q(s)=q_2s^2+O(s^4)\), \(q_2>0\); \(w\) is odd with \(w=-(2q_2/3)s^3+O(s^5)\). The assertion of analyticity concerns the single interior formula on this side of the flat belt.

For any finite list of distinct real numbers \(\lambda_i\), the functions \(C_{\lambda_i}^2\) are linearly independent on each nonempty open subinterval of this analytic entrance. Indeed iterating \(Vf(s)=\int_0^s(s-r)q(r)f(r)\,dr\) gives \(C_\lambda=\sum_{j\ge0}\lambda^j V^j1\) near zero. The first nonzero term of \(V^j1\) is
\[
 {q_2^j s^{4j}\over\prod_{\nu=1}^j(4\nu)(4\nu-1)} .
\]
The coefficient of \(s^{4j}\) in \(C_\lambda^2\) is therefore a polynomial in \(\lambda\) of degree \(j\), with strictly positive leading coefficient: all products \((V^i1)(V^{j-i}1)\) contribute positively at that degree. Terms of order \(\lambda^{j+1}\) or higher start at least at \(s^{4j+4}\). The rows \(j=0,\ldots,N-1\) on \(N\) distinct \(\lambda_i\)'s give an invertible triangular change of the Vandermonde matrix. Independence on an interior subinterval follows by analytic continuation along the entrance to the right germ at zero.

## The true physical and higher-frequency derivative columns

Choose a compact interval \(J\) in the interior of that analytic segment, away from the belt and its other end. For a smooth \(f\) supported in \(J\) set
\[
 q_f=q-w f'+(f''+f'^2)/4 .
\]
The normalized first column for \(k=2\) is exactly \(e^fA\) by direct differentiation. It keeps both of its exterior traces. The first variation is \(Lf=f''/4-w f'\), with compact-support adjoint \(L^*H=H''/4+(wH)'\).

For the geometry frequency \(\lambda=1\), let \(C=C_1\). Exactly as in the [full exterior transfer-variation formula](R938-compact-inverse-shoulder-changes-preserve-the-entire-exterior-diameter-and-reach.md), the three independent entries of the infinitesimal \(\mathrm{SL}_2\) transfer are represented, up to fixed invertible coordinate combinations, by the weights
\[
 L^*(C^2),\qquad L^*(CU),\qquad L^*(U^2).
\]
Using the waist basis here instead of the basis at \(J\) only conjugates the first-order transfer coordinates by fixed nonsingular matrices.

Fix \(s_e\) at the genuine sphere junction. For each integer \(k\) define the normalized irregular coefficient \(H_k=C_{k^2}'(s_e)+k C_{k^2}(s_e)\); it vanishes precisely when this homogeneous column extends along the decaying spherical mode. All evaluations involving \(q_f\) use the same \(s_e\). At any base resonance \(k\), the value \(a_k=C_{k^2}(s_e)\) is nonzero by uniqueness. Differentiate the scalar equation and integrate the Wronskian with the fixed inlet. At this resonance one gets
\[
 a_k\,D H_k[f]=k^2\int_J C_{k^2}^2\, Lf\,ds
               = k^2\int_J f\,L^*(C_{k^2}^2)\,ds .             \tag{1}
\]
It is important here that (1) is evaluated at an actual resonance. Away from one the general derivative need not be represented by this square.

For every finite set of distinct resonant integers \(k\ge3\), their weights (1) and the three geometry weights above are independent on \(C_c^\infty(J^\circ)\). A dependence gives an analytic identity of the weights on \(J^\circ\), thus also of their right analytic continuations at zero. Only \(L^*(CU)\) is odd, and it is nonzero: from \(C=1+q_2s^4/12+O(s^6),\,U=s+q_2s^5/20+O(s^7)\), its leading term is \(-2q_2s^3\). Its coefficient therefore vanishes. Only \(L^*(U^2)\) of the remaining weights is nonzero at zero, with value \(1/2\); remove it as well. Any remaining relation says that an even combination \(P\) of \(C^2\) and \(C_{k^2}^2\) satisfies \(L^*P=0\). Since \(P'/4+wP\) is odd, its constant value must be zero. The solutions of this first-order equation are multiples of \(A^2=C_4^2\). The proven Vandermonde independence at \(\lambda=1,4\) and the distinct \(k^2\) forces every coefficient to vanish. The same argument with no extra modes proves rank three for the geometry transfer itself.

It follows in particular that one can prescribe any small set of changes of the irregular coefficients of a *finite* list of initially resonant higher modes while keeping the three geometry transfer equations exact, by choosing finitely many smooth bumps and applying the ordinary implicit function theorem. This says nothing about prescribing all infinitely many Robin coefficients simultaneously.

## Removing the integer zero set on a single exact transfer leaf

Let \(E\) be the Fréchet space of smooth functions on the entrance supported in \(J\), with its usual derivative seminorms. In the kernel \(E_0\) of the three geometry differentials, (1) for each currently resonant \(k\ge3\) is a nonzero continuous functional by the independence just proved. Its zero set in \(E_0\) is a proper closed hyperplane. The Baire theorem supplies one \(v\in E_0\) outside all these countably many hyperplanes. If there are none, choose any nonzero \(v\in E_0\). Select three smooth bump functions with invertible geometry derivative columns and set
\[
 f(\tau)=\tau v+\sum_{j=1}^3 b_j(\tau)\psi_j .
\]
The three corrections are the real analytic implicit functions preserving the full geometry transfer, with \(b(0)=b'(0)=0\). This only uses a finite-dimensional analytic implicit function theorem: \(q_f\) is polynomial in the four bump amplitudes, and the linear ODE transfer is analytic in those amplitudes by its uniformly convergent iterated integral series on compact parameter neighborhoods. Use any local three-coordinate chart on \(\mathrm{SL}_2\).

Each \(H_k(\tau)\) is real analytic on a common small open \(\tau\) interval. For initially nonresonant \(k\) it has nonzero value at zero, and for all initially resonant \(k\ge3\) its derivative at zero is nonzero. Its zeros on the interval are discrete, hence at most countable, for each such \(k\). Removing the countable union over every \(k\ge3\) leaves arbitrarily small nonzero choices of \(\tau\) on which every one of these frequencies is nonresonant. The preserving geometry column \(Y=C_1>0\) on the tail has \(Y^2-Y'^2=1/R^2>0\); in particular \(H_1=Y+Y'>0\). The unaltered first exterior trace gives \(H_2=0\) exactly. Thus there are no additional resonant integer Neumann waist columns. This argument is qualitative: it does not provide one explicit qualifying \(\tau\), uniform Green estimates, or a lower bound on the distance of each integer from resonance.

Finally, the physical conclusions are metric statements. The preserved geometry transfer keeps both columns \(Y,U\) and their first derivatives fixed outside \(J\). The reconstruction
\(p=1/Y,\ z=1/200+R^{-1}U/Y\) therefore gives identical positions there, including the two round poles. For small amplitudes \(Y>0,\sigma>0\) and the induced curvature bounds persist on the compact annulus \(J\). Its original pointwise curvature is strictly below 4, whereas the exterior \(-4\) turn remains fixed. The signed-normal injectivity gives reach at least \(1/4\), and the strict diameter bound persists by uniform continuity. The entrance is still monotone inward since its positive curvature is strictly bounded away from zero on the compact support. On the entrance beyond the support the physical arclength counted from the belt can change by a small constant even though the exterior positions coincide. Before perturbation \(pK\le (9\Delta/I)t^2\) with \(\Delta/I<1\), giving a strict coefficient margin; away from zero the margin persists under small changes of both \(pK\) and arclength, and the near-waist segment is identical. Thus the same complete angular-window estimate at \(B=4.2\) applies. Distinct nonzero compact changes change the material coefficient somewhere: otherwise \(q_f=q\), and \(e^f A\) and \(A\) would be identical by their common inlet data. No finite-duration flex or higher nonlinear compatibility follows solely from this spectral choice.
