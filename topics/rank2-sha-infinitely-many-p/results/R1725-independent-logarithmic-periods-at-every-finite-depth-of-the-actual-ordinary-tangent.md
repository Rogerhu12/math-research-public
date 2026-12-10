# R1725 — Independent logarithmic periods at every finite depth of the actual ordinary tangent

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-independent-logarithmic-periods-at-every-finite-depth-of-the-actual-ordinary-tangent.md)。以下保留全部证明正文。

# Independent logarithmic periods at every finite depth of the actual ordinary tangent

Let $q=\pi a$ be a sufficiently large ordinary study prime, with the original first logarithm read at $\pi$ and the theta values in the opposite sigma frame $s_a$. For $h\ge1$ let $U_h$ generate $E_1[a^h]$ over $\mathbf Z/q^h$, $C_a=s_a^{90}P_{225}(x^3)$, and $\Gamma_h(V)=-q^hZ(V)$. Set
$$
     L_h=\sum_{V\ {\rm primitive\ in}\ E_1[a^h]}
                           C_a(V)\log_\pi\Gamma_h(V).
$$
The numbers $1,L_1,L_2,\ldots$ are linearly independent over $\overline{\mathbf Q}$. These are the actual finite approximations: if $k_h=\eta_\pi^h/a^h$ is the algebraic cylinder scalar, the [complete ordinary tangent, equation (7)](../notes/2026-12-10-the-complete-ordinary-tangent-on-one-etale-fiber-of-a-fixed-differential-equation.md) gives
$$
                \log(1+q)m_\pi\equiv k_h L_h\pmod{q^h}.
\tag{1}
$$
The linear independence applies also to $1,k_1L_1,k_2L_2,\ldots$. It concerns exact characteristic-zero relations at finite depth. Convergence in (1) permits a zero limit of nonzero periods.

Put $G_h=(\mathbf Z/q^h)^\times/\mu_6$, $N=(q-1)/6$. This cyclic group has order $Nq^{h-1}$ and is the actual Galois group acting on the readings modulo multiplicative torsion. Indeed the connected ordinary formal parameter $T=-x/y$ of a primitive point has valuation $1/((q-1)q^{h-1})$ at $a$. This follows successively from the height-one Newton polygon for $[a]$; alternatively use the connected multiplicative coordinate over the completed unramified extension, where a generator maps to a primitive $q^h$-th root minus one. Since the global extension has degree at most $\varphi(q^h)$ by the CM action, inertia at $a$ realizes every scalar in $(\mathbf Z/q^h)^\times$. The actual sigma values descend as in the [opposite-ray Fourier transform](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md).

Consider
$$
 \Phi_h:\mathbf Q[G_h]\longrightarrow
       K(E_1[a^h])^\times\otimes_{\mathbf Z}\mathbf Q,\qquad
       [g]\longmapsto[\Gamma_h(gU_h)] .
$$
Rotations only supply roots of unity and this is an equivariant map. Write $e_N$ for the tame projector from the [first logarithmic term](../notes/2026-12-10-transcendence-of-the-marked-first-logarithmic-term-at-every-sufficiently-large-ordinary-prime.md), inflated here by taking the subgroups of order $r$ for every prime $r\mid N$. For $h\ge2$ let $P_q$ be the average over the subgroup of order $q$ of $G_h$. The projector onto the simple faithful summand is $e=e_N(1-P_q)$. For $h=1$ it is $e_N$. We shall show
$$
  \Phi_h\text{ embeds }e\mathbf Q[G_h]\simeq\mathbf Q(\zeta_{Nq^{h-1}}),
  \qquad
  e\sum_{g\in G_h} C_a(gU_h)[g]\ne0 .                               \tag{2}
$$
The first-level case is in the linked note.

For $h\ge2$ put $B=[q^{h-1}]U_h$, $T_h=T(U_h)$, $T_B=T(B)$, and let $\sigma=1+q^{h-1}$, a generator of the last subgroup of order $q$. At the opposite completion $v_a(T_B)=1/(q-1)>v_a(T_h)>0$. The difference $\sigma-1$ already annihilates every representation inflated from level $h-1$, so $(1-P_q)(\sigma-1)=\sigma-1$ exactly.

For the division readings use the same integral ordinary function
$$
 b(T)=2(D\log s_a)([2]T)/(D\log s_a)(T)=1+(9/5)T^6+O(T^7).
$$
For the opposite theta weights use the integral expansion $C_a(T)=35T^6+O(T^7)$. If $u=T(gU_h), v=T(gB)$, then $T(gU_h+gB)=u+v+O(uv)$ by the integral formal group law. For either integral function $f(T)=f(0)+cT^6+O(T^7)$, with $c$ a unit, the difference is
$$
          f(T(gU_h+gB))-f(u)=6c\,u^5v\ (1+\mathfrak m_a).
\tag{3}
$$
Indeed the increment itself is $v(1+\mathfrak m_a)$, and every higher binomial term acquires an additional factor of positive valuation, either $u$ or $v/u$. The indicated estimates hold on all primitive points and $u/T_h,\ v/T_B$ both reduce to $g\bmod q$.

In the case $f=b$ form the ratio $b(T(gU_h+gB))/b(u)$, which is one plus a quantity of valuation $5v_a(T_h)+v_a(T_B)>1/(q-1)$. Its logarithm has the same first term. This ratio is algebraically
$$
 \frac{\Gamma_h(2\sigma gU_h)\,\Gamma_h(gU_h)}
      {\Gamma_h(\sigma gU_h)\,\Gamma_h(2gU_h)} .
$$
Normalizing its opposite-place logarithm by $T_h^5T_B$ gives residual vector $(54/5)g^6$. Hence $e_N(\sigma-1)([2]-[1])$ has nonzero image under $\Phi_h$, since every nonempty tame subgroup average kills this faithful residual character and its denominator is a unit. This already belongs to $e\mathbf Q[G_h]$. Simplicity proves the injection in (2). In particular the native logarithms at level $h$ have at least $\varphi(Nq^{h-1})$ independent rational directions.

Apply (3) also to $C_a$. The difference of the coefficient vector along $\sigma$ and the identity, normalized by $T_h^5T_B$, now has residual vector $210g^6$. Passing between the right-translate of coefficients and multiplication by $\sigma^{-1}$ in the group ring changes only which generator of the last subgroup is used. The tame projection leaves a nonzero residual and this difference is already in the wild primitive part, proving the second assertion of (2).

For each fixed $H$, include all the readings for $h\le H$ into the common multiplicative tensor space of $K(E_1[a^H])$. Their native values are units by the division-jet computation at $\pi$. For every level $h$, the algebraic vector
$$
      v_h=\sum_{g\in G_h} C_a(gU_h)\otimes[\Gamma_h(gU_h)]
$$
has a nonzero component of exact order $Nq^{h-1}$ by (2) and scalar extension, where the Galois action is on the second tensor factor. The readings from smaller levels are fixed by the kernel of reduction to $G_{h-1}$ in this factor. Taking the largest index in any putative relation and projecting to that component proves algebraic linear independence of the finite list of vectors. By the $q$-adic logarithm theorem and its additive-coordinate assertion stated in the first-level note, the native period map is injective on their algebraic span, and its image has zero intersection with the algebraic multiples of $1$. Multiplying each sum by six gives precisely $L_h$. Since $H$ was arbitrary this proves the claim.

## Simultaneous conditional periods in every fixed wild cylinder

At $h\ge2$ let the prefixes $b$ run over the wild quotient of order $q^{h-2}$ at level $h-1$. Each prefix contains all tame scalars and its $q$ last wild children. The actual level-$h$ logarithmic reading on this cylinder, with its common basis logarithm removed, is
$$
 D_{h,b}=\sum_{\substack{g\in G_h\\ {\rm prefix}(g)=b}}
       C_a(gU_h)\log_\pi\{\Gamma_h(gU_h)/\Gamma_h(U_h)\}.
$$
The six rotations give a factor of six in the full marked cylinder. Equation (5) of the complete tangent note identifies $6k_hD_{h,b}$ modulo $q^h$ with the actual integral of $\log\langle x\rangle$ over the corresponding cylinder, with the labeling $g\mapsto gU_h$. This subtraction matters here because a proper cylinder can have nonzero mass.

All $q^{h-2}$ readings $D_{h,b}$ are linearly independent over $\overline{\mathbf Q}$, and their span is independent of $1$ and of all periods formed over the previous division field with algebraic coefficients and native unit arguments. For the latter assertion the group acts only on the multiplicative arguments inside their rational tensor space. Such arguments from the previous field are fixed by the last wild subgroup.

Indeed let $w_b$ be the vector of the true weights in prefix $b$, extended by zero. Write $M_b$ for their sum. The centered vector is $w_b-M_b[1]$. The operators $e_N$ and $\sigma-1$ both preserve wild prefixes. For each $b$, the reduction in (3) applied inside that prefix shows that $e_N(\sigma-1)w_b$ is nonzero on **every** last wild child there: within each child its leading coefficient vector is a nonzero scalar times the faithful tame character $g^6$. The subtraction at $[1]$ can affect only the identity prefix. Within that prefix $e_N(\sigma-1)[1]$ is supported on just two children. There are at least three children. Thus the centered identity-prefix vector still has nonzero primitive component, regardless of $M_b$. In any putative relation, restricting $e_N(\sigma-1)$ first to each nonidentity prefix forces all its coefficients there to vanish; the identity prefix then forces the last coefficient to vanish too. Now (2) and the same native logarithm injection prove the assertion. In particular a rank of $q^{h-2}$ is present in the exact finite readings even when all are compared with the same lower division field. Congruences through $q^h$ by themselves give no lower bound for their normalized limiting values.
