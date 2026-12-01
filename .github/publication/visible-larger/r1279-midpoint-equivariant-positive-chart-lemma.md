# A midpoint coordinate chart with a bounded linear D2 action

This is an author-proved supplement to the actual positive-annulus construction of R1278, intended for the closed-q construction. It changes only the auxiliary coordinate gauge. The material metric is the same fixed R1273 metric. It makes no assertion that the negative return or the transverse world period has been solved.

## Statement and choice of variables

Set $x=v-\pi\in[-a,a]$, $a=\pi/2$, and $\theta(x)=\cos x$. The coefficients of Gauss and Codazzi are those of R1278 after this fixed translation. In particular
$$
C=(B^2+\theta d^2)/A,\qquad A>0,\qquad d^2>0.
$$
Use its exact variables $q=\phi(t,x)$, $J=A(\phi,x)\phi_t$, and the exact equations (9),(10), with the translated coefficients. The equation for $J$ is solved with its initial value at $x=0$, in both normal directions. **Do not impose $\phi(t,0)=t$ on unknown solutions.** The reference is chosen by that normalization, but nearby solutions retain this harmless coordinate freedom.

Let $\phi_*,J_*$ be that reference. Choose fixed smooth extensions $\chi_\pm$ with the two endpoint Kronecker values and $\chi_-(x)=\chi_+(-x)$. Write
$$
\phi=\phi_*+u+\chi_-b_-+\chi_+b_+,\qquad
u(t,-a)=u(t,a)=0,\qquad J(t,0)=J_*(t,0)+j(t).
$$
The degree-one lift condition on $\phi$ is unchanged. The spaces are
$$
u\in\mathcal X_{20},\qquad
(j,b_-,b_+)\in [W^{22,4}(S^1)]^3,\qquad
\mathcal E\in\mathcal Y_{20}=L^4_xW^{20,4}_t,
$$
where the weighted domain in $\mathcal X_{20}$ uses $\theta=\cos x$ and the two zero endpoint traces. All constants are for this fixed finite interval.

The map $\mathcal E$ obtained by the actual $J$ integral equation and the scalar equation is smooth. Its derivative at the reference is split onto. Its local zero set is the same kind of kernel chart as R1278, now with a coordinate-relabeling redundancy. Every smooth physical variation solving the first Codazzi row is included. The two material symmetries
$$
\mathfrak a(q,x)=(q+\pi,x),\qquad
\mathfrak b(q,x)=(-q,-x)
$$
act by bounded linear maps on perturbations in this chart. The right inverse and the nonlinear kernel chart can therefore be chosen equivariant under this finite group.

## The integral equation and its Dirichlet derivative

The nonlinear mapping estimates of R1278 are unchanged: zero traces of $u$ at the folds still give
$$
u_x,u_t\in C_xW^{20,4}_t,\quad
u_x\in L^1_xW^{21,4}_t,\quad
\theta u_t\in L^1_xW^{21,4}_t.
$$
The boundary extensions are smoother. The $J$ equation is an ordinary integral equation from $0$ towards each end in $W^{21,4}$; the two actual solutions have the same value at zero and form one solution on the entire interval. Gronwall and the same tame algebra estimates prove its smooth dependence and positivity near the reference.

For the derivative with $j=b_-=b_+=0$ write $v=\delta\phi$, $\eta=\delta J$. The equation is
$$
\eta_x=c\eta+c_0v+c_1v_x+\theta c_2v_t,\qquad \eta(t,0)=0.
$$
Its actual integrating-factor formula, integrated by parts in the $v_x$ term, is
$$
\eta=c_1v-E(t,x,0)c_1(t,0)v(t,0)
+\int_0^x k_0(t,x,s)v(t,s)\,ds
+\int_0^x\theta(s)k_1(t,x,s)v_t(t,s)\,ds .
$$
All kernels and the integrating factor $E$ are smooth on their appropriate oriented integration triangles. This formula is valid on both sides of zero, with the oriented integral for $x<0$.

The only second tangential derivative in the scalar linearization is again
$$
(I+\mathcal V)(\theta a_0v_{tt}),\qquad
(\mathcal V f)(t,x)=\theta(x)\int_0^x k(t,x,s)f(t,s)\,ds ,
$$
where $a_0>0$. The term coming from $v(t,0)$ in $\eta_t$ uses only $v_t(t,0)$ and $v(t,0)$. The interval splits into two ordinary Volterra triangles at zero; its factorial resolvent converges in each, with matching zero integral at zero. Thus $I+\mathcal V$ is a bounded isomorphism on every $\mathcal Y_k$ under consideration, and its inverse is $I+\mathcal W$ with the same exterior factor $\theta(x)$.

Integration of the normal derivative gives
$$
\mathcal W(v_{xx})=
\theta(x)\left[w(t,x,x)v_x(t,x)-w(t,x,0)v_x(t,0)
-\int_0^xw_s(t,x,s)v_x(t,s)\,ds\right].
$$
Consequently the full Dirichlet derivative, after this bounded left factor, is
$$
v_{xx}+\theta a_0v_{tt}+\mathcal K v .
$$
The scalar Dirichlet operator is exactly the isomorphism on the weighted spaces used in R1278. The remainder is compact from $\mathcal X_{20}$ to $\mathcal Y_{20}$.

For completeness the extra middle-circle terms are genuinely compact. A fixed collar of $x=0$ has $\theta\ge c>0$, so every tangential derivative through order 20 of $v$ has a bounded ordinary $W^{2,4}$ norm there. Its first derivatives are precompact in $L^4$. The normal trace inequality
$$
\|f(\cdot,0)\|_4^4\le C\|f\|_4^3\|f_x\|_4+C\|f\|_4^4
$$
on that collar, applied to differences, makes both $v_x|_0$ and $v_t|_0$ precompact in $W^{20,4}(S^1)$. The same is true of $v|_0$. This proves the compactness of all the additional middle-circle terms. The remaining terms are precisely the first-derivative and Volterra compact terms of R1278. Hence this Dirichlet derivative is Fredholm of index zero.

## Surjectivity with the three real boundary parameters

A smooth physical pair $(l,m)$ in the kernel of the first linearized Codazzi row can be represented by solving its linearized $\phi$ flow with zero coordinate change at the middle circle. Take the resulting actual $J$ change at that circle as $j$, and the two resulting endpoint changes of $\phi$ as $b_-,b_+$. This is an allowed parameter triple in the displayed domain. Therefore the domain contains every such physical first-row solution; it does not impose hidden physical trace conditions.

The adjoint argument of R1278 now applies without alteration. Its concrete first-row inverse
$$
R_1f=(l_f,0),\qquad
l_f(q,x)=\int_{-a}^x
\exp\left(\int_s^x p_1(q,u)\,du\right)f(q,s)\,ds
$$
is still available; this inverse is an algebraic device and need not use the same anchor as the auxiliary coordinate flow. A functional annihilating the complete derivative yields an adjoint pair with the two zero weak boundary traces at both folds. Zero extension, the actual invertible normal principal matrix, Holmgren uniqueness at the analytic reference, and interior analytic elliptic continuation kill the functional. The full derivative is therefore onto. Its Fredholm interior part and finitely many smooth boundary pairs give a bounded right inverse exactly as in R1278.

The Banach contraction using that right inverse produces all nearby zeros. No equation asserting a middle-circle coordinate normalization is appended. Thus there is no same-order Sobolev composition or inversion in the construction of this chart.

## Exact linear finite-group action

The reference satisfies the two symmetries by uniqueness of its normalized middle-circle flow. For arbitrary nearby variables define
$$
\phi^{\mathfrak a}(t,x)=\phi(t+\pi,x)-\pi,\qquad
J^{\mathfrak a}(t,x)=J(t+\pi,x),
$$
and
$$
\phi^{\mathfrak b}(t,x)=-\phi(-t,-x),\qquad
J^{\mathfrak b}(t,x)=J(-t,-x).
$$
The transformations preserve the degree-one condition, positivity, and all weighted norms. The resulting actions on perturbations are linear:
$$
u^{\mathfrak b}(t,x)=-u(-t,-x),\quad
j^{\mathfrak b}(t)=j(-t),\quad
b_-^{\mathfrak b}(t)=-b_+(-t),\quad
b_+^{\mathfrak b}(t)=-b_-(-t),
$$
and $\mathfrak a$ shifts every periodic function by $\pi$. These are commuting involutions on the periodic variables.

The original fixed material metric is invariant under these transformations. Pullback of the physical second form gives $A^{\mathfrak b}(q,x)=A(-q,-x)$ and $B^{\mathfrak b}(q,x)=B(-q,-x)$: both differentials change sign, so the mixed coefficient has no extra sign in this simultaneous reflection. Substitution into the exact flow and $J$ equation proves that the displayed action produces precisely that physical pullback. The scalar residual transforms as
$$
\mathcal E^{\mathfrak a}(t,x)=\mathcal E(t+\pi,x),\qquad
\mathcal E^{\mathfrak b}(t,x)=-\mathcal E(-t,-x).
$$
These codomain actions too are bounded linear maps. There is thus an actual equivariant smooth Banach-space map, not a formal symmetry of its principal symbol.

If $\mathscr R$ is any of its bounded linear right inverses, average
$$
\mathscr R_G=\frac1{|G|}\sum_{g\in G}g^{-1}\mathscr R\,g .
$$
The derivative commutes with the actions, so it remains a right inverse and is equivariant. The associated kernel projection and the contraction are equivariant. Uniqueness of the contraction implies that every group-fixed kernel parameter gives a group-fixed exact nonlinear solution. The unused coordinate redundancy does not affect this assertion: physical pullback was checked directly.

For evaluating a world-circle endpoint one need not invert $\phi(t,0)$ at all. Develop the actual middle curve in its auxiliary parameter $t$. Its speed is $\sqrt{g_{qq}(\phi(t,0),0)}\,\phi_t(t,0)$; its second-form values are given by $J(t,0)$ and $\phi_x(t,0)$ through the exact formulas. The Darboux coefficients are smooth functions of these positive, bounded finite-order traces and fixed metric coefficients. Thus the actual frame-and-position endpoint is a smooth finite-dimensional functional of this chart. Passing to original material labels, if desired, may be done at a lower Sobolev order; no same-top-order smooth inversion assertion is needed for the endpoint or the finite-group projection.

This lemma pays only the equivariant positive-annulus coordinate issue. Exact world closure still requires the actual endpoint residuals, and complete torus closure still requires the negative functional matching and the transverse Euclidean period.
