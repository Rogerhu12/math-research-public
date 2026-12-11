# A dihedral vanishing theorem for the full Selmer lifting obstruction

Use the hypotheses and notation of [the multiplicative tower](R2119-exact-multiplicative-descent-throughout-the-noncyclic-tower.md) at level $i\ge2$. In particular the second local projective field is noncyclic. Write $H=H_i$ and
$$
                  0\longrightarrow C\longrightarrow M
                       \longrightarrow B=\mu_p\longrightarrow0
$$
for the fundamental residual module. Use the full $[p]$-Selmer condition of $J_r$ projected to this module, and denote by $\mathcal S_M$ the resulting group over $H$. Write $\mathcal S_C,\mathcal S_B$ for the groups with local conditions pulled back and projected respectively. All spaces in the theorem are taken in one indicated auxiliary sibling type $W_l/pW_l$ or a direct sum of those types. The symbols for dimensions include the full type, without division by its rank.

Let $F=F_{\mu,i}$ be the multiplicative space of the multiplicative tower, $F^0=\mu\bar S_{i-1}$ its old subspace, and $\pi$ the projection from $\mathcal S_M$ to $\mathcal S_B$. Put
$$
       U=F/F^0,\quad Z=\mathcal S_B/F,\qquad
       L=(F\cap\pi\mathcal S_M)/F^0 .
$$

**Theorem.** One has $F^0\subset\pi\mathcal S_M$, $F\subset\mathcal S_B$, and the global obstruction pairing for lifting to $\mathcal S_M$ vanishes identically on $F\times F$. There is a natural equivariant injection
$$
                          U/L\ \hookrightarrow\ Z^\vee .                   \tag{1}
$$
Here the dual is the ordinary $\mathbf F_p$-linear dual, with the contragredient action. In particular
$$
             \dim L+\dim Z\ \ge\ \dim U .                                  \tag{2}
$$
If there are no additional multiplicative Selmer classes in these types, every member of $F$ lifts to the full Selmer group over $H$ itself. In general a failure to lift costs a dual quotient of the unmarked multiplicative Selmer space. The lifts in (1) need not be the particular lifts of [the higher rank alternative](R2119-a-lower-level-multiplicative-subspace-and-the-external-rank-cost-at-every-higher-level.md), which become Selmer after one restriction.

In the notation of the multiplicative tower, per sibling multiplicity the right hand side of (2) is
$$
                   n(s-k-1)+|I|+|S|-2s+1,\qquad s=p^{i-1}.
$$
In particular for $i\ge3$ it is $(j+O(1))p^{i-2}$ uniformly in $i$.

## 1. The global endpoint conditions

The full conditions are self-annihilating for local Tate duality by the principal polarization and self-adjoint Hecke idempotent. The line $C$ is identified with $\mathbf F_p$ by the actual cuspidal class, and $B$ with its Cartier dual by the Weil pairing. The pulled-back and projected conditions annihilate each other exactly by the cohomology sequences and duality. At $p$ the projection is the $h$-Kummer condition by $[p]=hq$. At $r$ the projection is all of $H^1(H_v,\mu_p)$ by split toric reduction: the localized $M$ condition is the torus line on cohomology, mapping isomorphically to that group as in §1 of [the fixed-field theorem](R2119-exact-fixed-field-variation-of-a-common-actual-selmer-subspace.md). At every other finite place the full condition is unramified by good reduction and its projection is the unramified subgroup, since the residue Galois group has $p$-cohomological dimension one.

The inclusion for $F^0$ follows from actual evaluation over $H$. To check the second inclusion it remains only to test the nonroot rows of $F$ at the finite places away from $p,r$. The row sums over each initial line vanish because all the powers occurring in the theorem of the multiplicative tower are positive. At a place of potentially good reduction, a prime-to-$p$ extension suffices for good reduction since the inertia on an auxiliary small full torsion frame detects the finite inertia. Use §4 of [the away-from-$p$ theorem](R2119-all-auxiliary-primes-and-depths-for-additive-differences-over-an-initial-line.md). The modular-unit ratios at good marked endpoints are units, giving the condition by descent.

For a denominator prime use the split Tate parameter after the prime-to-$p$ base changes of that section, doing the initial auxiliary path first. The valuation of the parameter before the $p$-chain is divisible by $p^i$, and all the transported auxiliary lines retain their multiplicative or nonmultiplicative types on the chain. At each terminal elliptic curve the valuation of the modular-unit ratio of the two last lines is the parameter valuation times a constant depending only on those types, with denominator dividing $r$. Indeed the discriminant of a Tate parameter has that parameter's valuation, and quotient by an $r$-line multiplies the valuation by $r$ or $1/r$. The pullback differential factors in the discriminant formula are units away from $r$. If the first $p$-line is multiplicative, the final parameter valuation remains divisible by $p^2$. Otherwise all steps are nonmultiplicative and the final valuation is the same over the whole initial subtree, since it is the initial valuation divided by $p^i$. The stated row sums therefore give valuations divisible by $p$ in all cases. This proves $F\subset\mathcal S_B$.

## 2. The alternating obstruction and its coefficient action

There is a natural alternating pairing
$$
              \mathcal P:\mathcal S_B\times\mathcal S_B\longrightarrow
                           \mathbf F_p,\qquad
              \operatorname{rad}\mathcal P=\pi\mathcal S_M.                 \tag{3}
$$
We specify carefully the equivariance and which semisimplicity is used. Apply the construction in §2 of [the parity theorem](R2119-parity-and-a-second-independent-copy-in-the-common-actual-selmer-space.md) over $H$, first on the entire group before projecting to sibling types. In the set of permitted ramification include the places above $p,r,\infty$. The conditions at the other places are unramified on all three modules, so this is the required restricted Galois cohomology calculation. The argument there concerning the kernel and alternation needs only the exact endpoint sequence with its symplectic pairing, the local annihilator conditions, and Poitou–Tate duality. It applies with the toric condition at $r$ as well and does not require the extension $H/\mathbf Q$ to have prime-to-$p$ degree.

More explicitly, for $a,b\in\mathcal S_B$ choose a global cochain lift $\tilde a$ to $M$ and local Selmer cocycle lifts $A_v$ projecting to the specified cocycle at the indicated places. Put $t_a=d\tilde a$, choose $de_{ab}=t_a\cup b$ in $\mu_p$-valued cochains, and sum
$$
                  \operatorname{inv}_v
                    ((\tilde a_v-A_v)\cup b_v-e_{ab,v})                    \tag{4}
$$
over those places, identifying $(1/p)\mathbf Z/\mathbf Z$ with $\mathbf F_p$. Independence follows by global reciprocity and the annihilator property. The degree-two local kernel of $t_a$ is detected by pairing with locally trivial $B$ classes. Once it vanishes one takes a global cocycle lift and the remaining condition is the Poitou–Tate test for correcting its local errors by a global $C$ class. This gives the radical statement. The transposition identity of the parity theorem reduces the symmetrization to local pairings of two full Selmer lifts, which vanish by self-annihilation. Thus the form is alternating since $p$ is odd.

The value in (4) is fixed under simultaneous transport of both arguments by $\operatorname{Gal}(H/\mathbf Q)$. The cup product uses the Galois-equivariant evaluation $C\otimes B\to\mu_p$. The transported Brauer class has the same invariant at the transported place, including for an automorphism acting nontrivially on the roots of unity. No extra determinant character remains on the value. The local conditions are all transported with the arguments. This checks the action on the pairing without choosing a primitive root to identify its cohomological coefficient with a trivial module.

The auxiliary projective group alone has order prime to $p$. Each indicated sibling type has an invariant perfect symmetric form over $\mathbf F_p$: in the auxiliary permutation module use the dot product on the sibling-difference summand. The complementary fiber constants are orthogonal and split since the fiber size is prime to $p$. By absolute simplicity its endomorphism ring is $\mathbf F_p$. Thus its isotypic summand is orthogonal to every other type, and on the chosen type the pairing factors as that symmetric form times an alternating form on the multiplicity space. In particular the radical statement restricts to each chosen type. The independent projective $p$-group action, including the residual normalizer, preserves the alternating form on the multiplicity space.

## 3. A cyclic module with inversion

Let $D=\langle g,\sigma\rangle$ be a finite dihedral group with $\sigma g\sigma^{-1}=g^{-1}$. On every $D$-stable subquotient $Y$ of the regular cyclic permutation space $\mathbf F_p[\langle g\rangle]$, every $D$-invariant alternating form is zero, even if $p$ divides the order of $g$.

Indeed every stable subspace for $g$ is an ideal of the cyclic group ring $R=\mathbf F_p[X]/(X^{\operatorname{ord}(g)}-1)$, so is generated by one element. The same cyclicity holds for a subquotient. Choose a generator $v$ for $Y$ and write $\sigma v=u v$ with $u\in R$. Let $*$ denote $g\mapsto g^{-1}$ on $R$. Since $\sigma^2=1$ we have $u^*u v=v$. For an invariant alternating form $P$ and any integer $k$,
$$
  P(v,g^k v)=P(uv,g^{-k}uv)=P(v,g^{-k}u^*u v)=P(v,g^{-k}v)
                             =-P(v,g^k v).
$$
As $p$ is odd and the translates of $v$ span, this proves the claim.

Now the projective group at level $p^i$ contains the unramified nonsplit Cartan
$$
                   (\mathcal O_{p^2}/p^i)^\times/
                              (\mathbf Z/p^i)^\times
$$
and its reflection, where $\mathcal O_{p^2}$ is the unramified quadratic integer ring. This follows from the full residual rotations as in [the transverse rank alternative](R2119-a-transverse-rank-alternative-from-the-second-field-selmer-classes.md), a residual reflection, and the full principal group by the noncyclic hypothesis. The Cartan is cyclic of order $ns$ by Teichmüller decomposition and the logarithm on principal units. Its action on the $p^i$ lines is regular since each primitive vector is a unit of the quadratic ring. The reflection acts by inversion on the Cartan since an element times its conjugate is scalar. These actions may be taken trivial on the auxiliary sibling group by independence.

The sphere span on multiplicities is the permutation module of these lines modulo constants by [the multiplicative sphere relations](R2119-exactly-one-relation-on-each-higher-sphere-of-multiplicative-projections.md). The action has no scalar multiplier: the multiplicative values are the actual modular-unit ratios transported with the isogeny paths. The root is independent and already in the radical of (3). The rest of $F$ is stable under the stated dihedral group by its definition using all places and all sibling inputs. On each multiplicity space the preceding cyclic argument therefore proves $\mathcal P(F,F)=0$.

## 4. Lifting and the remaining cost

By (3), (4) pairs $F$ with $\mathcal S_B$ with left kernel $F\cap\pi\mathcal S_M$. It vanishes on $F$ in the second argument by §3. This proves (1) and (2), equivariantly even for the wild action. The dimension formula uses the multiplicative tower and the old dimension $2s-1$ in §1 of [the good multiplicative calculation](R2119-exact-local-multiplicative-descent-at-every-good-exceptional-level.md). For the estimate, writing $s=pA$, the numerical formula in the noncyclic multiplicative tower gives $k=(p-3+d/p+O(1/p))A+O(1)$, and the two support sizes are at most $n$ each. This proves the estimate for $i\ge3$.

There is a refinement distinguishing which lifts still belong to the indicated marking space after restriction. Use $\mathcal S_C^+$ for the classes of $H^1(H_i,C)$ in the chosen types becoming endpoint Selmer over $H_{i+1}$. Write
$$
              Z_C^+=\mathcal S_C^+/(\mathcal S_C+B_i).
$$
Here $B_i$ is the additive derivative space, distinct from the coefficient $B$. It lies in $\mathcal S_C^+$ by actual Kummer evaluation at the next level. Define $L^{\rm mark}\subset L$ by requiring a full Selmer lift whose restriction to $H_{i+1}$ belongs to $B_{i+1}+\bar S_i$. Then
$$
                         L/L^{\rm mark}\hookrightarrow Z_C^+ .             \tag{5}
$$
Indeed for a representative $a$ of an element of $L$, take both a full Selmer lift and a lift given by (1) of the higher rank alternative at $m=i+1$. Their difference is a uniquely defined additive class for those choices since $\mu_p(H_i)=1$. It belongs to $\mathcal S_C^+$. Changing the first lift changes it by $\mathcal S_C$, and two choices of the second differ by $B_i$. To see the latter, their difference after restriction belongs to the additive kernel of the simultaneous marking module by [the elementary-divisor theorem](R2119-all-elementary-divisors-of-the-simultaneous-actual-marking-lattice.md), and is fixed over $H_i$. The corresponding fixed space of additive derivatives is $B_i$ by the rooted orbit calculation. The comparisons also hold before restriction in the specified types: the restriction kernels are inflated from the projective $p$-tower with trivial auxiliary action, as in the higher rank alternative. For an old representative the two lifts can be chosen equal in $\bar S_{i-1}$. Hence the difference modulo the stated denominator gives a linear map on $L$. Vanishing means precisely that one may change the first lift by a Selmer additive class to put its restriction in the required marking space, proving (5).

For $i\ge3$ keep $V_i,Q_i$ of the higher rank alternative and put
$$
        D_i^{(2)}=\ker\big(\mathrm{Sha}(H_i,J_r)[p]\longrightarrow
                                                  \mathrm{Sha}(H_{i+2},J_r)[p]\big)
$$
in the same types and localization. Combining (1) and (5) gives
$$
      \operatorname{rank} Q_i+\dim D_i^{(2)}+\dim Z+\dim Z_C^+
                                 \ \ge\ \dim V_i+\dim U .                  \tag{6}
$$
In fact the full lifts defining $L^{\rm mark}$ become actual Kummer classes over $H_{i+2}$. Choose lifts on a basis of this space. Modulo $\bar S_{i-1}$ they are independent of $V_i$ by their multiplicative projections. All these classes map into $D_i^{(2)}$, with kernel of dimension at most $\operatorname{rank} Q_i$ by Kummer injectivity and saturation. This gives (6). It leaves open whether any of the costs in (6) must be absent.
