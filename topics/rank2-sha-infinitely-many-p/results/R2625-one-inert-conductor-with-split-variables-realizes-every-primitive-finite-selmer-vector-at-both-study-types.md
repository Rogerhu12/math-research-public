# R2625 — One inert conductor with split variables realizes every primitive finite Selmer vector at both study types

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-inert-conductor-with-split-variables-realizes-every-primitive-finite-selmer-vector-at-both-study-types.md)。以下保留全部证明正文。

# One inert conductor with split variables realizes every primitive finite Selmer vector at both study types

Let $A:y^2=x^3+225$, $B:y^2=x^3+2025$, $K=\mathbf Q(\sqrt{-3})$, $p$ sufficiently large of **either** type and $n=p^m$, $m\ge1$. Write $s=\dim_{\mathbf F_p}\operatorname{Sel}_p(A/\mathbf Q)$. Choose a prime $q\equiv-1\bmod120n$ detecting $Q=(-9,36)$ on $B$ modulo $p$. Put $\epsilon=0$ or $1$ according as the finite row on the original residual group is zero or nonzero, and put $d=s+1-2\epsilon$.

**Theorem.** One may append $\binom d2$ good split primes simultaneously regular for $A,B,C$ with $C:y^2=x^3+25$, each with angular group of order $n$ after taking a quotient. Use the order-$n$ quotient also at $q$. Take the one actual marked $C$-source trace on $A$ over this product of groups. For every
$$
       y\in\operatorname{Sel}_{n}(A/\mathbf Q),\qquad
                \operatorname{ord}(y)=n,\qquad y_q=0,              \tag{1}
$$
there is a cyclic projection onto $G=\langle\sigma\rangle$ of order $n$, taking the generator at $q$ to $\sigma$, with the following properties. Write $F/K$ for its field and $D=F^{\langle c\rangle}$ for the degree-$n$ reflection field.

* The actual trace to $F$ has nonzero projection at every nonidentity character. The compact norm kernel in each CM component is generated freely over $R=O[G]/N_G$ by a point in the saturated orbit, whose coefficient augmentation in the transverse complex gives $y$ after scalar extension. Here $O$ denotes the component ring and $N_G$ the full norm.
* On one component the orbit index in this kernel has length $m(d-1)/2$. For $V=\ker(\operatorname{Res}_{D/\mathbf Q}A\to A)$ one has
$$
          \operatorname{rank}V(\mathbf Q)=n-1,\qquad
          \Sha(V/\mathbf Q)[p^\infty]\simeq(\mathbf Z/n)^{d-1}.     \tag{2}
$$
* The same projection works at every smaller depth with the coefficient reductions of $y$ and the corresponding smaller $n,m$.

One can choose $q$ killing **all** original finite rows at precision $n$, so that (1) includes every vector of order $n$ and $d=s+1$. Indeed take complex conjugation on the old and jointly evaluated $A[n]$ fields, choosing cocycles zero on complex conjugation, and prescribe the additional nonzero $B[p]$ point evaluation. To check independence, over the base containing the linear torsion and old fields the translations on the $A$ side are a submodule of copies of $A[n]$ with composition factors $A[p]$, whereas $B[p]$ is a distinct simple module. Its evaluation survives the linear base by the central scalar and the abelian division fields over $K$, as in [the single trace law](../notes/2026-12-12-the-exact-minimum-and-the-law-of-the-first-nonzero-single-inert-trace-on-the-original-curve.md). Thus one can adjust just the $B$ evaluation, and Chebotarev gives the assertion.

The comparison with [the cyclic construction over a second imaginary quadratic field](../notes/2026-12-12-every-usual-class-has-a-cyclic-splitting-field-of-its-period-and-an-exact-weil-chatelet-kernel.md) is useful. Here the base is the actual CM field, the auxiliary letters include one fully ramified inert letter, and the study prime need not split in any field. The norm relation at this inert letter is imposed before choosing the other characters.

## A rational alternating presentation

Work on the full product with the single norm at $q$ killed. Use [the transverse presentation and tangents](../notes/2026-12-12-alternating-integral-transverse-complexes-and-full-angular-tangents-after-any-even-number-of-inert-changes.md) and [the actual vector theorem](../notes/2026-12-12-the-actual-odd-single-inert-trace-is-a-unit-times-the-entire-pfaffian-vector.md). The latter applies also with any fixed set of simultaneously regular split coordinates retained throughout. Indeed use their group ring over the original norm quotient as the complete local base in its proof. Residual dimensions and the single probe are unchanged. The additional split letters in that proof can be chosen away from this fixed set. The mixed determinant comparison there already treats arbitrary missing split letters, and at the final specialization one forgets only the additional letters. The compact kernel vector therefore identifies with a unit times the signed Pfaffian vector in some alternating presentation over the full product.

We give the descent detail needed to vary the exponents over $\mathbf Z_p$. Use the two CM components together, meaning coefficients $\mathcal O=\mathcal O_K\otimes\mathbf Z_p$, with the involution $*$ conjugating $\mathcal O$ and inverting angular labels. For each generator $\tau_i$ use the fixed coordinate
$$
                 z_i=\sqrt{-3}\,(\tau_i-\tau_i^{-1})/2 .
$$
The coefficient ring is obtained by unramified scalar extension from its fixed ring. In fact the generator differences are integral power series in these $z_i$ over $\mathcal O$ since their linear coefficients are units. An invariant element can be lifted to a power series over $\mathbf Z_p$ by averaging any lift with its involute. Also each element is the sum of an invariant and $\sqrt{-3}$ times an invariant, uniquely by the two projections. At augmentation all $z_i=0$ the fixed ring is $\mathbf Z/n$.

Complex conjugation acts semilinearly on the compact complex, with square the identity in the derived category. It preserves the local conditions, including the transverse truncation at $q$. This gives invariant minimal bases. Explicitly lift the action to a semilinear chain map $L$ on a minimal model. Its square is homotopic to the identity and hence equal to the identity residually. The map $L(L^2)^{-1/2}$ by the binomial series is a semilinear involution homotopic to $L$ (the correction minus identity is a chain multiple of $L^2-1$). Lift invariant residual bases and average. Residual bases exist by scalar descent, or by pairing the two split components. In these bases the differential $M'$ is invariant. An invertible row multiplier $U$ making $UM'$ alternating can also be taken invariant. Indeed the alternating construction uses twice the residual paired duality map modulo the maximal ideals. After scalar normalization this map is the extension of the rational Tate duality map, since the two inducing lines pair across the cosets by the determinant pairing and the local trace maps are compatible, as in [the common constant coordinates](../notes/2026-12-12-the-exact-minimum-at-all-real-norm-depths-and-its-slope-for-the-original-divisible-primary.md). Normalize the multiplier accordingly and replace it by $(U+U^*)/2$. It stays invertible by reduction and both summands make the differential alternating.

The resulting matrix has size $d$ by the one transverse change. In the complex at augmentation over $\mathbf Z/n$, $y$ lies in its degree-one kernel because its localization at $q$ vanishes. This identification is on the quotient coefficient module before embedding into the permutation module by $\sigma_q-1$. Its rational fixed part therefore uses ordinary rational descent. The vector is primitive in the free source since it has order $n$.

Choose the regular split coordinates so their first derivatives on this residual space form a basis of the alternating matrices. This is possible by the tangent span in the actual vector theorem, choosing a basis from the spanning list. The span over the residue field of a CM component implies the rational span in the fixed coordinates by extension of scalars. Concretely the first derivatives in invariant bases are rational, and multiplication by the scalar-coordinate changes does not change the rank after extension. Changing the minimal bases acts by common invertible left and right changes on all linear terms, so the rank of their span is unchanged. Thus $\binom d2$ such letters suffice, also when $d=1$.

## Choosing the projection by a convergent correction

Lift the invariant alternating matrix to power series over $\mathbf Z_p$ in all $z_i$. Choose the last basis vector to lift $y$. Its constant column is divisible by $n$ and can be made zero by adding multiples of the norm at $q$ to the lift, keeping alternation. Indeed $N_q$ has an invariant power series lift with constant $n$, by summing symmetric powers of the generator. Such changes do not change the split linear terms. All other constant entries are divisible by $p$.

Use $z=z_q$ on the cyclic quotient and exponent parameters $x_i\in\mathbf Z_p$ for the other generators, mapping them to $\sigma^{x_i}$. The substitutions are integral power series with linear terms $x_i z$. Thus the full linear alternating coefficient is an affine function of $x$ with unimodular linear part. Write $U_0$ for the first $d-1$ coordinates. Prescribe this linear coefficient on $U_0$ to be a fixed unimodular alternating matrix $J$, and its last column above the diagonal to be $\gamma\in p\mathbf Z_p^{d-1}$. The required $x=x(\gamma)$ is affine integral in $\gamma$. The resulting matrix is
$$
                \begin{pmatrix}
                   A_0+zC(z)&z b(z)\\
                    -z b(z)^t&0
                \end{pmatrix},
              \qquad A_0\equiv0\bmod p,\quad C(0)=J,\quad b(0)=\gamma .
                                                                    \tag{3}
$$
The constant block $A_0$ can be singular. We solve for a kernel vector $(zZ(z),1)^t$. Its first equations after cancellation of $z$ read
$$
                      (A_0+zC)Z+b=0 .                             \tag{4}
$$
The last follows by alternation since $z$ is regular in the power series ring. With $D_0 f=(f-f(0))/z$, all positive-degree equations in (4) are equivalent to
$$
                Z=-C^{-1}D_0 b-C^{-1}A_0 D_0 Z.                    \tag{5}
$$
This is a contraction on integral series for fixed $\gamma$. The remaining equation is $\gamma=-A_0 Z(0)$.

We check the second contraction since coefficients vary with the chosen field. If two inputs agree modulo $p^l$ with $l\ge1$, the coefficients of index $i$ of $C,b$ agree modulo
$$
                  p^{\max(0,l-\lfloor\log_p(i+1)\rfloor)} .
$$
Indeed before cancelling $z$, at degree $j$ the difference of the generator powers is estimated by $\binom{x-x'}j=(x-x')\binom{x-x'-1}{j-1}/j$ in the generator-difference variable, then by integral substitution. Products and inversion of $C$ preserve the estimate by monotonicity. In the term of the iteration of (5) with $j$ factors $A_0$, its constant uses indices at most $j+1$, so its difference has valuation at least
$$
             j+\max(0,l-\lfloor\log_p(j+2)\rfloor)\ \ge\ l
$$
for $p\ge5$. This is the coefficient argument of [the compact-line calculation](../notes/2026-12-12-a-full-cyclic-heegner-field-of-the-exact-order-for-every-divisible-usual-class.md) with one shift per degree. Hence the map $\gamma\mapsto -A_0 Z(0)$ improves congruence by one digit. Its fixed point solves (4). For $d=1$ take the empty solution. The exponents reduced modulo $n$ give a genuine projection, and the kernel vector specializes with constant $y$ and last coordinate one.

## The resulting arithmetic

After that substitution the single transverse complex computes the compact norm kernel for the cyclic field. Indeed at $q$ all fresh split fields have trivial Frobenius over $K$, inertia from $q$ maps onto $G$, and the local transverse model is the one with generator difference $\sigma-1$. At any retained split place the residual local cohomology vanishes whether or not that generator maps to zero. At the remaining places the finite models commute with this derived base change. The permutation map by $\sigma_q-1$ projects to multiplication by $\sigma-1$, so the actual vector projects to the actual trace under corestriction.

At every order $p^j$, $1\le j\le m$, the parameter $z$ has valuation $1/\varphi(p^j)$ in the normalization $v_p(p)=1$. The upper block divided by $z$ is invertible in that DVR since $A_0$ is divisible by $p$. Hence the kernel is one-dimensional and the actual point is nonzero there by the projected vector theorem. Its content in the primitive DVR is $(d-1)/2$ by the alternating Smith form. This use of the vector theorem is independent of the chosen alternating presentation: two minimal representatives are related by invertible basis changes, and on a DVR the signed Pfaffian vector has content half the torsion length for corank one. On the cyclic order the formal solution generates the whole integral kernel, since it does so rationally and has a unit coordinate. The kernel is filled by completed points by saturation. The index of the actual vector in this free module is the determinant valuation of its multiplier, the sum of the primitive contents $m(d-1)/2$ by taking the field norms.

Finally use the kernel vector as the last basis vector in (3) by a triangular congruence. The remaining block is $A_0+z C(z)$. Over $\mathbf Z_p[[z]]$ its cokernel is free of rank $d-1$ over $\mathbf Z_p$, with $z$ acting into $p$ times that lattice. For example the determinant is distinguished up to a unit, the reduction is $z$ times an invertible matrix, and injectivity of the reduced differential excludes $p$-torsion. On this lattice after CM extension $\sigma-1$ acts into $p$ times the lattice. The norm acts as $n$ times an automorphism by the binomial formula, since for $j\ge2$ the factor $\binom nj(\sigma-1)^{j-1}/n$ maps into $p$ times the lattice. Thus the terminal torsion over the cyclic order is exactly $(O/n)^{d-1}$. The terminal duality and reflection comparison of [the real norm formula](../notes/2026-12-12-the-entire-real-norm-kernel-at-prime-power-depth-and-the-index-of-one-original-inert-orbit.md) identifies the underlying rational primary as in (2): both slots together give two copies over $\mathbf Z_p$ and $\sqrt{-3}$ interchanges the two reflection signs. Point ranks follow from the same decomposition. Every calculation persists in each smaller order by projection. This proves the theorem. The original primary can still contain divisible classes, since the projections depend on the desired vector.
