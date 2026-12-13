# Static material controls for simultaneous stresses on the exact Airy sphere

Fix the [roughly prepared exact closed Airy sphere](R940-every-even-harmonic-of-the-rotational-bending-stress-on-one-closed-Airy-sphere.md) at one sufficiently small, nonzero physical amplitude. Its angular shift by \(\tau\) preserves the exact rotational material metric. This result concerns the linear compatibility equations for changing that metric. Use the positive-curvature annulus \(I\) from the preparation, with material metric \(dv^2+R^2ds^2\), and write \(x=s+\tau\). Use the period-\(\pi\) sector. The stationary second form has entries \(L=II_{xx}>0,M=II_{xv},H=II_{vv}\). The diagonal entries are even and \(M\) is odd in \(x\). For each \(v\in I\), \(L\) is strictly monotone, with nonzero derivative on \(0<x<\pi/2\). The closed surface has \(D<4.4\) and reach at least \(.54\). Its exact angular slides have a fixed image.

**Theorem.** Let \(S_i\) be finitely many locally square-integrable stationary homogeneous stresses of this embedding. Assume their restrictions to the open subannulus on which controls are allowed are linearly independent over the complex numbers. A homogeneous stress is divergence free and annihilates the second form. Then, for every nonzero even phase frequency \(k\), a single static material perturbation \(p_k(v)e^{iks}dv^2\), with \(p_k\) smooth and compactly supported there, independently prescribes the \(k\)-mode of the compatibility integrals for all \(S_i\). Distinct modes can be summed. Real perturbations use conjugate pairs. The theorem applies to the actual nonzero stress \(\operatorname{cof}_g(\mathcal L_{\partial_s}II)\). Its restriction is nonzero on every subannulus by the monotonicity of \(L\). Additional stresses require the stated independence on the chosen control region.

### Radial identities on the two inverse angular branches

Use stress *densities* relative to \(dx\,dv\), writing \(u,w,z\) for their \(vv,xv,xx\) entries. Thus the scalar perturbation pairs with \(u\) without an additional area weight. The equations, with \(a=R_v\), are
\[
 z=-(Hu+2Mw)/L,\qquad u_v=-w_x+Ra z,\qquad
 w_v=-z_x-2(a/R)w,\qquad H=(M^2-Ra_v)/L .
\]
Suppose that for one stress the \(k\) response vanishes for every \(p_k\). Then \(\int e^{ikx}u(x,v)\,dx=0\) throughout the chosen open radial interval. We prove \(S=0\) there.

We give the regularity detail for using the [radial differential identities](R940-dense-simultaneous-control-of-an-entire-exit-circle-for-all-times-on-a-large-moving-belt.md) on this actual sphere. The rough profile has \(a_v\in C^N\), \(N=20000\), and \(a_v\notin H^{N+1}\) on every smaller open interval. The positive-region system for \((L,M)\) is elliptic, as established in the preparation. Locally every fixed angular derivative of \((L,M)\) belongs to \(H^{N+1}\). To iterate the estimate in the preparation to arbitrary angular order \(h\), commute \(\partial_x^h\) with the equations. Terms with the highest angular derivative of the coefficients enter as multiples of \(\partial_x^h(L,M)\) without a further derivative on that factor. The remaining products use at most \(h-1\) angular derivatives in \(H^{N+1}\), or their first derivatives in \(H^N\). Starting from \(\partial_x^h(L,M)\in H^N\) by the induction hypothesis and applying the local elliptic estimate through order \(N\) gives the next \(H^{N+1}\) bound. Each fixed \(h\) uses finitely many localizations.

The two stress equations after eliminating \(z\) have principal matrix with discriminant \(4Ra_v/L^2<0\) and lower-order coefficients made from \(R,a,a_v,L,M,L_x,M_x\). First the same interior estimate gives \(u,w\in H^1_{\rm loc}\) from \(L^2_{\rm loc}\), by the frozen-coefficient estimate and the bounded convolution commutator with Lipschitz coefficients. Sobolev bootstrapping gives \(H^{N+1}_{\rm loc}\), since the coefficients have \(N\) available derivatives and are above the algebra threshold. Commuting tangential derivatives as above gives \(\partial_x^h(u,w)\in H^{N+1}_{\rm loc}\) for each \(h\). These estimates are local on the positive annulus, including at its two meridian mirrors. They require no high transverse derivative of the globally constructed embedding beyond that supplied by these equations.

In an expression in \(R,a,L,M,u,w\) and angular derivatives, the coefficient of \(a_v\) in its \(v\) derivative is the derivation
\[
 DR=0,\quad Da=1,\quad DL=-R^2a/L,\quad
 DM=-R(1/L)_x,\quad Du=-R^2au/L^2,\quad Dw=-R(u/L^2)_x ,
\]
commuting with \(\partial_x\). The remainder of the derivative, and \(D\) of the expression, are locally \(H^{N+1}\) after pairing with smooth angular tests. This uses the regularity just proved and the equations, eliminating radial derivatives before counting derivatives. Thus if a pairing vanishes identically, its \(D\) pairing vanishes too: otherwise division locally in one-dimensional \(H^{N+1}\) gives \(a_v\in H^{N+1}\). This argument can be repeated for each finite order. There is no division by a rough derivative.

In the \(D\) flow, \(J=L^2+R^2a^2\) and \(u/L\) are fixed. Replacing \(a\) by \(a+\sigma\) expands \(u\) as \(u\sqrt{1-(2R^2a\sigma+R^2\sigma^2)/L^2}\). The paired Taylor identities at \(\sigma=0\) give all the moments
\[
                      \int e^{ikx}u(x,v)L(x,v)^{-2j}\,dx=0,\quad j\ge0.
\]
At fixed \(v\), polynomial density for the continuous pushforward measure by \(L^{-2}\), and strict monotonicity on each half, pair the two preimages \(x,-x\). Their absolute Jacobians coincide. On either open half,
\[
                 u+f u^R=0,\qquad f=e^{-2ikx},\qquad
 (u^R,w^R,z^R)=(u(-x),-w(-x),z(-x)).
\]
The reflected stress satisfies the same system. Write \(w_+=w+fw^R\). Substitution into the first radial equation gives
\[
                (\partial_x+2RaM/L)w_+=f'w^R .                 \tag{1}
\]
No evenness of the stress itself has been used.

Apply all the \(D\) identities to (1), locally in either angular half. Write \(b=a+\sigma\), \(\gamma=\arcsin(Rb/\sqrt J)\), and \(B=\gamma-\arcsin(Ra/\sqrt J)\). With \(d_R=u^R/L\), direct integration in \(b\) gives
\[
 M(b)=M-B_x,\qquad w^R(b)=w^R-(d_RB)_x,\qquad
 w_+(b)=w_++f'd_RB,\qquad Rb/L(b)=\tan\gamma .
\]
Here \(a,b,R\) are constant with respect to \(x\), so that \(\gamma_x=-(J_x/2J)\tan\gamma\). The integrated formulas are analytic in small \(\sigma\) locally, including their fixed angular derivatives. Substitute them in (1). All terms are linear combinations of
\[
 1,\quad\gamma,\quad\tan\gamma,\quad\gamma\tan\gamma,\quad
 \tan^2\gamma,\quad\gamma\tan^2\gamma .
\]
Their coefficients depend on \(x,v\) only. These six functions are independent on any interval: continue \(P(\tan\gamma)+\gamma Q(\tan\gamma)=0\) meromorphically and subtract its translate by \(\pi\). The coefficient of \(\gamma\tan^2\gamma\) is exactly \(f'd_RJ_x/J\). As \(k\ne0\) and \(J_x=2LL_x\ne0\), we obtain \(u^R=u=0\). Now the coefficient of \(\tan^2\gamma\) is \(w_+J_x/J\), so \(w_+=0\). Equation (1) yields \(w^R=w=0\), and the algebraic row gives \(z=0\). Continuity includes the two mirrors. This proves that the angular Fourier projection of \(u\), viewed as a radial function, is injective on the stationary stress space for each such \(k\). Applied to a linear combination of the \(S_i\), this proves the theorem by finite-dimensional duality.

### Exact control cost for the compatibility integrals

Use normalized angular averages on one phase period. Fix a compact radial interval \(I_0\) strictly inside the control region, with the stresses independent on its interior. Use the Hilbert space \(\mathcal H=L^2(I_0,dv)\). For a static \(p(v,s)\), its Fourier coefficient \(p_k\) produces the phase \(e^{-ik\tau}\) because \(s=x-\tau\). Define \(T_k:\mathcal H\to\mathbb C^d\) by
\[
 (T_k p_k)_i=\int_{I_0}p_k(v)\fint e^{ikx}u_i(x,v)\,dx\,dv,
 \qquad W_k=T_kT_k^* .
\]
Every \(W_k\) is positive definite for \(k\ne0\) in this even sector. For target coefficients \(b_k\), excluding the mean, Parseval and orthogonal projection give
\[
        \inf\|p\|_{L^2(dv\,ds/\pi)}^2
          =\sum_{k\ne0} b_k^* W_k^{-1} b_k .
\]
A finite sum on the right gives the minimizing \(L^2\) field mode by mode; divergence gives impossibility at finite energy. Here \(s\) spans one period of length \(\pi\). Smooth compactly supported controls realize any finite table by density and the finite-dimensional rank result. Choosing smooth compact supports separately for infinitely many modes also requires control of their derivatives.

These matrices need not be inexpensive. For every fixed \(m\), angular regularity and integration by parts give \(\|T_k\|=O_m(|k|^{-m})\) uniformly on \(I_0\). Choose increasing even \(k_j\ge2^j\) with \(\|T_{k_j}\|\le k_j^{-2j}\). A real zero-mean target with conjugate-paired coefficients of norm \(k_j^{-j}\) on these modes is smooth, yet its required energy is infinite. In particular the exact range in finite energy is strictly smaller than the smooth zero-mean target space viewed as a class of requested outputs, although trigonometric polynomials are attainable. For a proposed nonlinear construction the relevant quantitative test is the series for its own residual.

The argument uses positive-region elliptic regularity on the actual closed sphere. The same two-preimage elimination works on a negative strip if its angular and radial pairing regularity needed by \(D\) is available. The large-motion belt cited above proves full exit control for a different material family with such regularity; it does not transfer those bounds to the hyperbolic side of this Airy sphere. Linear compatibility control on the sphere by itself supplies neither a noncongruent exact path nor its finite-amplitude distortion budget.