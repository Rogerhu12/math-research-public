# The squared moving-prime comparison for two old spheres and two primitive Cartan tests

**已证明。** 在同一双惰环素的 Gaussian 转置中，实际三线测试的归一局部积分是 $1/(q+1)^2$。使用两份本原非分裂 Cartan 测试、保留原未归一迹及新向量的 Whittaker 尺度后，相对平方在移动处的估价为 $4/\varphi(p^a)$，其中角色阶为 $p^a$。

Use the [two-star transfer](R1082-moving-the-full-second-angular-coefficient-from-the-heegner-plane-to-the-gaussian-plane.md) and the [integral Cartan tensor](R1082-the-exact-integral-cartan-projector-in-the-moving-gaussian-cuspidal-type.md). Fix a nontrivial Gaussian angular character $\eta$ of order $p^a$ at $q$ inert in $I$ and $K$. Set $N=q+1=hm$, $m=p^M$, $(p,h)=1$. Write $\epsilon=\eta(z)$ on a generator of the $p$-circle and set
$$ c_\eta=\frac{m}{(1-\epsilon)(1-\epsilon^{-1})}. $$
The unramified upper and lower representations from $H_\kappa=\theta_K(\nu\Lambda)$ and $G=\theta_K(\nu)$ both have unitary Satake pair $(1,-1)$ at $q$. The Gaussian representation $f_\eta=\theta_I(\psi_I^{\kappa-1}\eta)$ has conductor $q^2$ there. The original raw trace has two charts of sizes $q^2$ and $q$. At a nontrivial angle the imprimitive norm term vanishes. The unshifted Gaussian angular new test and lower $K$-sphere are translated together by the determinant-one matrix $\operatorname{diag}(q,q^{-1})$. This puts the lower ball at distance two from the fixed upper ball. Its conductor-$q^2$ subgroup stabilizes their two-edge segment: in the chart with upper-right translations modulo $q^2$ the subgroup is the lower-triangular level subgroup, interchanged with the usual $K_0(q^2)$ by the Weyl element. The midpoint carries the transported split-Cartan newvector. This is the two-end configuration of the inverse-reference trace with the Gaussian and $K$ components exchanged. Common translation does not change the trilinear matrix-coefficient integral.

### The compact trilinear functional

Use probability Haar on the midpoint compact modulo center. Write $k=\mathbf F_q$, $G_0=\mathrm{PGL}_2(k)$, $\mathscr P=\mathbf C[\mathbf P^1(k)]$. The first principal-congruence invariants of either unramified principal series are $\mathscr P$ with the probability inner product. Thus $\|\delta_e\|^2=1/N$. A neighbor translate of the sphere has the form $u{\bf1}+\Delta\delta_e$. The two values, up to a common unramified unitary phase, are $u=q^{-1/2}$ and $v=-q^{1/2}$, by the inducing characters on the two Iwasawa cells. Hence $|\Delta|^2=N^2/q$ and $(q|u|^2+|v|^2)/N=1$. The physical endpoints $e,f$ are distinct.

Let $\tau$ be the finite cuspidal type with split-torus vector $v_D$ of norm one. Its constant $1$ in the finite Kirillov model has this norm for the average over $k^\times$. The map $b:\mathscr P\otimes\mathscr P\to\tau$ given on the ordered distinct pair by
$$ b(\delta_{ge}\otimes\delta_{gf})=\tau(g)v_D $$
and zero on identical endpoints generates the space of compact equivariant maps. The stabilizers of the two orbits are the split diagonal torus $D$ and a Borel subgroup. The former has a one-dimensional fixed line and the latter has none in a cuspidal type. For the same reason $b$ vanishes when either input is constant. Its Hilbert–Schmidt norm squared is $qN^3$: there are $qN$ distinct ordered pairs and an orthonormal pair basis multiplies each indicator tensor by $N$. The squared projection of the three actual unit vectors to the invariant line is consequently
$$ J=\frac{|\Delta|^4}{qN^3}=\frac{N}{q^3}. $$
This is also the integral on the full local group. The Gaussian depth-zero supercuspidal is compactly induced from the center times the midpoint compact, where its finite type is extended with the correct central character. The matrix coefficient of its inducing-space vector is supported on that subgroup. The three central characters cancel.

The triple Euler factor is one: the two other parameters are unramified while $\tau$ has no inertia invariants. On the adjoint of each sphere Frobenius has eigenvalues $(1,-1,-1)$. The adjoint of the angular type has just one inertia-invariant line with eigenvalue $-1$, since the inducing characters on inertia are distinct. Thus
$$ \frac{\prod_{\pi_q}L_q(1,\mathrm{Ad}\,\pi_q)}{\zeta_q(2)^2}
  =\frac{q^3}{N^3},\qquad
  \beta_{\rm tri}=J\frac{q^3}{N^3}=\frac1{N^2}.                         \tag{1}$$
This uses the unit-sphere metric and integral over the maximal compact, also when $p\mid N$. [Ichino, (1.1) and Theorem 1.1](https://www.math.columbia.edu/~goldfeld/Ichino.pdf)

### The primitive toric pair

The two toric characters on the Gaussian representation are $\Lambda$ and $\gamma\Lambda$. Both are trivial locally at $q$: they are unramified and equal one on the rational uniformizer, which also generates the valuation in $K_q$. The compact quotient $K_q^\times/\mathbf Q_q^\times$ acts through the nonsplit circle in the finite type. Give it probability Haar. For the primitive invariant vector $r$ and dual $\lambda$ of the integral Cartan calculation the invariant pairing is $\lambda(r)=c_\eta$. The toric matrix coefficient integrates to $c_\eta$. The base-change central local $L$-factor is one because both inducing characters are ramified. The quadratic $L$-factor of $K_q$ and the moving adjoint $L$-factor both equal $(1+q^{-1})^{-1}$ at one. The bilinear toric factor for either copy is therefore
$$ \beta_{\rm tor}(r,\lambda)
  =c_\eta\frac{(1+q^{-1})^{-2}}{\zeta_q(2)}
  =c_\eta\frac{q-1}{N}.                                                  \tag{2}$$
In the pairing-divided convention the omitted pairings $c_\eta$ must be reinserted. The contragredient copy uses the reversed pair. [Cai–Shu–Tian, (2-1) and §3B](https://msp.org/ant/2014/8-10/ant-v8-n10-p05-p.pdf)

The moving factor in the quotient of the raw triple times its dual by the two toric periods times their duals is
$$ (qN)^2\frac{\beta_{\rm tri}}{\beta_{\rm tor}(r,\lambda)^2}
     =\left(\frac{qN}{(q-1)c_\eta}\right)^2
     =\left(\frac{qh}{q-1}(1-\epsilon)(1-\epsilon^{-1})\right)^2.        \tag{3}$$
The index $qN$ belongs to each copy of the unnormalized source. Neither maximal CM packet is multiplied by that index. Equation (3) has valuation $4/\varphi(p^a)$. The displayed single local factor before squaring has valuation $2/\varphi(p^a)$. A paired global identity must retain the second amplitude unless its relation to the first at the specified $p$-place is independently known.

The normalized Gaussian newform brings no further moving factor through its adjoint norm. In the Rankin Euler product set $D_q(s)=\sum_{j\ge0}|a_{q^j}^{\rm un}|^2q^{-js}$ for unitary coefficients. The unramified recurrence gives $D_q(s)=\zeta_q(s)L_q(s,\mathrm{Ad})/\zeta_q(2s)$ at a spherical place. At the present supercuspidal place the normalized newvector has Kirillov function equal to the characteristic function of the units, so $D_q(s)=1$. Its adjoint factor $(1+q^{-s})^{-1}$ gives exactly the same quotient of three Euler factors. Equivalently, for additive measure $dy$ with $\operatorname{vol}(\mathbf Z_q)=1$, its Kirillov norm for $dy/|y|$ is $1-q^{-1}=L_q(1,\mathrm{Ad})/\zeta_q(2)$. For multiplicative probability Haar on units the norm is one and the regularizing multiplier includes $\zeta_q(1)^{-1}$. These are the same normalization. The remaining finite and archimedean tests and both marked global periods retain their own norms. [Schmidt, §2.4](https://math.ou.edu/~rschmidt/papers/gl2.pdf) [Global Petersson and Whittaker norms, §3.2, (3.3)–(3.4)](https://doi.org/10.1007/s00039-025-00714-0)
