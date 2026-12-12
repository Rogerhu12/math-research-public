# R2728 — A single integral torus character and the full Brandt array in global CM point reductions

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-single-integral-torus-character-and-the-full-brandt-array-in-global-cm-point-reductions.md)。以下保留全部证明正文。

# A single integral torus character and the full Brandt array in global CM point reductions

Use the original curves $A,B,C$ of coefficients $225,2025,25$, $K=\mathbf Q(\sqrt{-3})$, the old cubic character $\Omega$ and the [bounded integral Brandt table](../notes/2026-12-12-one-bounded-cubic-brandt-table-and-the-exact-prime-support-of-a-single-multiplicative-angular-residue.md). A fixed refinement of the old level and two embeddings of the *same* fixed imaginary quadratic field $K'\ne K$ give the following construction for every sufficiently large $q$ split in $K$ and inert in $K'$. Write $X_q$ for the indefinite Shimura curve from switching the definite algebra at $q,\infty$, and $J_q$ for its Jacobian, componentwise if needed.

There is one integral character $c_q$ of the connected geometric Néron torus at $q$, with integral graph monodromy norm $\langle c_q,c_q\rangle\ll q$. For each $g\in\mathbf F_q^\times$ there is a genuine global degree-zero CM point combination $\mathcal P_q(g)$, with coefficients in $\mathcal O_K$, in $J_q(K'^{\rm ab})$ and in the connected local group. Each CM conductor is $\ll q$. All the points, coefficients, and the character at this $q$ are independent of the study prime. No divisibility hypothesis on $q+1+a_q(B)$ occurs.

Let $p>3$, $m=p^h\mid q-1$, and $L:\mathbf F_q^\times\to\mathbf Z/m$ be a surjective logarithm. Let $H$ be any $p$-group quotient of the split angular group, write $[g]$ for its label, and let $O$ be a completed CM coefficient ring above $p$. In $(O/m)[H]$ put
$$
        \mathcal H_{q,H}=\sum_{g\in\mathbf F_q^\times}
                 L\big(c_q(\operatorname{red}\mathcal P_q(g))\big)[g],
$$
where evaluation and $L$ are applied linearly to the coefficient tensor; the individual multiplicative readings below belong to $\mathbf F_q^\times$. There is a fixed positive rational number $s^2\ne1$ such that, whenever $L(s^2)\bmod p\ne0$,
$$
                        (\mathcal H_{q,H})=(T_{q,H})                    \tag{1}
$$
for the full old cubic table sum, in the indicated finite group ring. In particular this geometric array generates the reduced *usual original Selmer Pfaffian* ideal wherever $A,C$ are regular and $p$ satisfies the fixed exclusions of the bounded table comparison. This includes the entire ring and all its augmentation quotients. We give the unit multiplier explicitly as a finite convolution.

## Two embeddings with identical horizontal values

Use $D=K+Kj$, $j^2=-d_0$ with $d_0>0$, in the global matrix coordinates of [the divisor tensor construction](../notes/2026-12-12-one-global-cm-divisor-tensor-whose-toric-reduction-recovers-the-split-brandt-product.md). Choose fixed $u_1>0$ with $M=d_0+3u_1^2$ and $K'=\mathbf Q(\sqrt{-M})\ne K$. On the smooth rational conic
$$
                         d_0+3u_2^2=s^2 M
$$
the point $(u_1,1)$ gives the usual rational parametrization by lines; choose another rational point with $s\notin\{0,1,-1\}$. Both $u_i\sqrt{-3}+j$ embed $K'$ into $D$. Write $z_i^\pm=u_i\sqrt{-3}\pm\sqrt{-d_0-3u_i^2}$ for their two fixed lines. At a chosen prime of $K$ above $q$ the reductions are $a_i,a_i^q\in\mathbf F_{q^2}\setminus\mathbf F_q$, away from fixed exceptions. Both products $a_i a_i^q$ equal $d_0$. Their nonzero constants
$$
    c_i=-\frac{(a_i-a_i^q)^2}{a_i a_i^q}
           =4(d_0+3u_i^2)/d_0\bmod q
              \quad\text{satisfy}\quad c_2/c_1=s^2\bmod q .             \tag{2}
$$
This equal product, together with the monic leading coefficients, gives identical norm readings at both horizontal nodes.

## An integral harmonic extension with controlled norm

Use the neat old level of [the two-copy component calculation](../notes/2026-12-12-the-brandt-tangent-product-on-cerednik-drinfeld-components-and-a-component-class-of-exact-minus-euler-order.md), so that projective vertex stabilizers are trivial. Once and for all add principal projective level at a large auxiliary prime $r$ where the algebra and original level are unramified. The old form is pulled back. Each former vertex has distinct lifts indexed by $\mathrm{PGL}_2(\mathbf F_r)$: in the projective adelic double-coset description two representatives in this level fiber agree precisely via the old projective stabilizer. The $\mathrm{PSL}_2(\mathbf F_r)$ shifts preserve the reduced-norm class. Choose $|\mathrm{PSL}_2(\mathbf F_r)|$ larger than the whole number of old packet representatives plus one. For each old representative $x$ choose an individual lift $v_x$ to a positive vertex, keeping these lifts pairwise distinct, and leave at least one unmarked positive vertex in each occupied norm class. This is done by right translations at $r$ alone, with fixed representatives $h_x$ away from the new varying $q$. These are lifts of the old packet, with its original multiplicities and weights; the full packet at the refined level is not being re-summed. Projection of every $q$-neighbor carries its pulled-back $f$ to its exact original value. All the old horizontal and downward coordinates at $q$ remain available.

We recall the elementary connectivity estimate at this fixed level. For two vertices $v,w$ on the two copies and a good $q$, the number of edges from $v$ to $w$ is zero unless their norm classes are compatible under the norm of the $q$-neighbor correspondence. If compatible, this number is $\gg q$ for every sufficiently large $q$, uniformly in the vertices. Indeed on functions on the fixed definite set, the one-dimensional automorphic characters are the characters of reduced norm, hence span the functions of the finite norm class. The spherical $T_q$ on this subspace is $q+1$ times the translation of norm classes. The orthogonal projection of $\mathbf1_w$ onto this subspace is the positive mass proportion of $w$ on its own norm class and zero elsewhere. On the orthogonal complement Jacquet–Langlands and the weight-two Ramanujan bound give operator norm at most $2\sqrt q$: the commuting spherical operators are unitarily diagonalized with the fixed positive masses. Evaluating a vector at one of finitely many vertices costs a fixed constant. Thus $(T_q\mathbf1_w)(v)$ equals the asserted positive multiple of $q+1$ with error $O(\sqrt q)$ on compatible classes. This is the usual definite Brandt spectral calculation; see also [Charles–Goren–Lauter, §6](https://www.math.mcgill.ca/goren/PAPERSpublic/FinalRamanujan.pdf#page=14). Each resulting bipartite norm block has all possible pairs as edges, with these multiplicities.

Orient the edges from the positive to the negative copy. At a marked $v_x$ prescribe, on the $q-1$ downward edges,
$$
                              e_{x,t}=f(w_{x,t}),\qquad
                              t\in\mathbf F_q^\times,                    \tag{3}
$$
where $w_{x,t}$ is its negative endpoint. On its two horizontal edges prescribe integers summing to $-\sum_{t\ne0,\infty}f(w_{x,t})$, for instance one zero and the other this sum. Their sizes are $O(\sqrt q)$: the full neighbor sum is $a_q(B)f(v_x)$, with $|a_q(B)|\le2\sqrt q$, and the two subtracted entries are bounded. The prescriptions on different marked positive vertices use distinct edges and every marked output has zero total divergence.

In each occupied block choose an unmarked positive vertex $v_*$. At each negative $w$ cancel the divergence due to all previously assigned edges by assigning the required opposite sum on edges from $v_*$ to $w$. Its absolute size is $O(q)$ because the number of originally prescribed entries is $O(q)$, all bounded away from a fixed number of horizontal edges of size $O(\sqrt q)$. There are $\gg q$ available parallel edges, so this sum can be distributed integrally with each entry $O(1)$. The total prescribed flow into the block was zero, so the new divergence at $v_*$ is zero. Assign zero on unused edges. The resulting integral cycle $c_q$ is the desired character of the split Néron torus over the unramified quadratic completion. There are $O(q)$ edges; all coefficients are bounded except for fixedly many of size $O(\sqrt q)$. This proves its asserted norm bound in the neat graph with unit edge lengths. It realizes (3) integrally for general $q$; it need not be a global Hecke eigencharacter.

## A group-ring identity before extracting any coefficient

For each $g\in\mathbf F_q^\times$ choose $b_g\in K$ integral at the relevant fixed vertex orders and giving the ratio $g$ between the split residues, with $N b_g\ll q$. Use the index-$q$ lattice argument of the divisor tensor construction, applied to the finite list of refined markings $h_x$ (one common order of $K$ suffices). The two fixed lines of $b_g K' b_g^{-1}$ for **each of the two embeddings** determine genuine global CM points $P_{x,g,i}^\pm$. They have reductions $g a_i,g a_i^q$ in the same smooth component $v_x$ and conductors dividing $c_0 N b_g$ for a fixed $c_0$, by the conductor and uniformization proof there. Set
$$
  D_{x,g}=[P_{x,g,2}^+]+[P_{x,g,2}^-]-[P_{x,g,1}^+]-[P_{x,g,1}^-],
             \qquad \mathcal P_q(g)=\sum_x \Omega(x)[D_{x,g}] .
$$
Each divisor has multidegree zero in the special fiber, so no period or component lift is needed to evaluate its toric reduction. Put $Q_i(v)=N_{\mathbf F_{q^2}/\mathbf F_q}(1-v a_i)$. The rational trivializing function on $v_x$ is
$$
              \frac{N(z-g a_2)}{N(z-g a_1)},
$$
where the notation denotes the product of the two conjugate linear polynomials. It has value exactly $1$ at $0$ by $a_1a_1^q=a_2a_2^q$, and exactly $1$ at infinity by the leading terms. At $t\in\mathbf F_q^\times$ it has value $Q_2(g/t)/Q_1(g/t)$. On all other components take constant trivializations. Pairing the multiplicative gluing constants with the cycle $c_q$, with the consistent global sign, now gives
$$
 L\big(c_q(\operatorname{red}\mathcal P_q(g))\big)
        =\sum_{t\in\mathbf F_q^\times}\theta_q(t)
                   L\!\left(Q_2(g/t)/Q_1(g/t)\right),\qquad
 \theta_q(t)=\sum_x\Omega(x) f(w_{x,t}).                                 \tag{4}
$$
In particular the freely completed edges contribute no factor. The left side has only the same old cubic character as the original table, with no logarithmic outer weights on the CM points.

The original conductor labeling and the old representatives give exactly $T_{q,H}=\sum_t\theta_q(t)[t]$, using the original angular orientation; a simultaneous Artin inversion gives the reversed formula. Passing (4) to the group ring gives the *element* identity
$$
   \mathcal H_{q,H}=T_{q,H}\,\mathcal K_{q,H},\qquad
   \mathcal K_{q,H}=\sum_{v\in\mathbf F_q^\times}
                         L\!\left(Q_2(v)/Q_1(v)\right)[v].                \tag{5}
$$
Indeed putting $g=t v$ in the sum gives the convolution, including all prime-to-$p$ fibers prior to quotienting. The augmentation of the explicit kernel is $L(s^2)$ since
$$
       \prod_{v\in\mathbf F_q^\times}Q_i(v)
         =(1-a_i^{q-1})(1-(a_i^q)^{q-1})=c_i .
$$
The ring $(O/m)[H]$ is local, so this kernel is a unit whenever that augmentation survives modulo $p$. This proves (1). Integral reduction of the bounded table's Pfaffian identity then gives the asserted comparison on its regular supports.

Finally $s^2$ is a fixed nontorsion rational. For each sufficiently large $p$ its Kummer class over $K(\mu_p)$ has order $p$, as is seen at a prime with nonzero valuation on $s$. The prime conditions $K'$ inert and $s^2$ a non-$p$th power can be added to the marked angular tests by the disjointness and commutator proof in the divisor tensor construction. At a successful original primary its optimal angular orders are attained with the new kernel a unit at arbitrarily large prescribed depths. The use of the refined level and the unconstrained integral cycle also gives (5) for all other sufficiently large split/inert $q$ of the two indicated fields, regardless of the Euler factor of $B$. A nonzero higher angular coefficient of (5) alone does not determine whether its first coefficient is nonzero.
