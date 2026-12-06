# One rational identity coordinate for the two individual principal derivatives on a composite conductor

Use the R99 composite-division and Fourier-phase supplements. The two factors of the canonical trace (1) may be any ordered pair from the two original signed sections. Use the same positive integer $C$ clearing all three products and discard its prime divisors. Write $X_\alpha^{d,d'}$ for this trace. Define
$$
                  Y_\alpha=X_\alpha^{137,137}+3X_\alpha^{219,219}.
                                                                        \tag{1}
$$
This is a single finite alphabet of **rational integers**, independent of the finite conductor. Indeed the uniform alphabet proof for each pair uses its two fixed polarizations, which may coincide. For a diagonal pair the composite reflection reduces to $\overline{X^{d,d}_\alpha(c)}=X^{d,d}_\alpha(-1/c)$. The actual $P_d$ is even (its supported indices are multiples of four), and reindexing $a\mapsto ca$ exchanges the two equal original factors. Hence $X^{d,d}_\alpha(-1/c)=X^{d,d}_\alpha(c^{-1})=X^{d,d}_\alpha(c)$.

**The original pure scales.** Fix a good split prime $q=\pi\bar\pi$, with chosen ordinary place $\pi$, and put $\lambda=\bar\pi$. Write $M_d$ for the actual Mellin transform on the units projected to the principal branch, and $a_d=M'_d(0)$. In the complete finite Amice Fourier formula at conductor $q^J$ use $Q_J=k_J/\pi^J,\ \zeta_J=e_{q^J}(t_J)$ in the notation of R87. If $A_{d,\alpha}(x)=P_{d,\mathrm{ar}}(xS_{\alpha,d})$, then $P_{d,\mathrm{ar}}(bQ_J)=A_{d,\pi^J}(D_d k_J b)$. Formula (2) of the composite reflection supplement has absolutely calibrated eigenvalue $\epsilon_{d,q}^J\pi^J/\sqrt{q^J}$ on this side. Changing the Fourier index gives exactly
$$
 \lambda^J m_{d,a,J}=\epsilon_{d,q}^{\,J}
             A_{d,\lambda^J}\!\big((2it_J/k_J)\,a\big),                 \tag{2}
$$
where the multiplier is read as the corresponding rational unit residue on the opposite cyclic line. The common connected-generator and root-of-unity choices affect this multiplier on both rows together. The change of index preserves the complete sum; for each diagonal trace the prefactor squares to one. These are the original signed measures.

In particular the principal functions $M_d^\iota M_{d'}$, $\iota(T)=(1+T)^{-1}-1$, have coefficients in $\mathbf Q_q$, for all three ordered pairs here, without assuming that each individual $M_d$ is $\mathbf Q_q$-valued. Indeed the original unit ratio tables $n_{J}^{d,d'}$ are the unaveraged pushforwards of the unit-restricted product measures. In the identity R99 (1), every value $C\lambda^{J}V_{J,c}$ equals the difference of two canonical Gaussian coefficients with their recorded $\epsilon$-factors and a power of the unit $\lambda$. Thus the compatible cell values all lie in $\mathbf Z_q$ at $\pi$. Taking the principal quotient gives the asserted rationality of the full transforms. In particular $a_{137}^2,a_{137}a_{219},a_{219}^2\in\mathbf Q_q$. If $a_{219}\ne0$, their ratio $a_{137}/a_{219}$ is in $\mathbf Q_q$.

For every sufficiently large $q\equiv1\bmod4,\ q\equiv-1\bmod3$, the unit $-3$ is a nonsquare modulo $q$. Consequently
$$
 v_q(a_{137}^2+3a_{219}^2)=\min_d v_q(a_d^2),\qquad v_q(0)=+\infty.   \tag{3}
$$
For two nonzero terms of equal valuation divide by $a_{219}^2$ and reduce the unit ratio in $\mathbf Q_q$; unequal valuations and zero terms are immediate. Thus the principal transform of the *unit restrictions* underlying (1) has order exactly two if either original derivative is nonzero, and order at least four if both vanish. R32 and the R90 correction identify the individual simple-zero case with finiteness of the corresponding original usual $q$-primary group under their sufficiently-large split-prime hypotheses.

**One packet, retaining the two different Euler operators.** Choose any finite packet of such distinct primes $q_i$ with $q_i\not\equiv1\bmod q_k$ for all $i\ne k$, and a choice of orientation $\lambda_i\mid q_i$. Such packets can be extended inductively by imposing $-1\bmod q_k$ on a larger prime together with the fixed classes modulo 12; the previous primes are smaller than the new one. One may instead use the R99 Fuchs family with separated odd Sylow subgroups. For $\alpha=\prod_i\lambda_i^{J_i}$, use the explicitly **wild** quotient
$$
     G=\prod_i (1+q_i\mathbf Z_{q_i})/(1+q_i^{J_i}\mathbf Z_{q_i}),
                      \qquad |G|=\prod_i q_i^{J_i-1}.
$$
It is cyclic. Push $Y_\alpha$ to $y_\alpha\in\mathbf Z[G]$ by summing over all removed labels. This removes every tame character in each individual packet factor, with its genuine full fibre multiplicity. The augmentation vanishes by the composite deletion laws down to $X_1=0$. Since $y_\alpha^\#=y_\alpha$, its class in $I/I^2\simeq\mathbf Z/|G|$ is equal to its negative. The group order is odd, so $y_\alpha\in I^2$ integrally at every prime.

For $i\ne k$ the operator deleting the $q_i^{J_i}$-factor on row $d,d$ has the genuine first term
$$
 P_{i,1,d}=(\bar\lambda_i+\lambda_i)
     -\epsilon_{d,q_i}\big([s_i]+[s_i^{-1}]\big),\qquad
      s_i=\lambda_i/\bar\lambda_i
$$
on the retained unit labels. Its second term is $P_{i,2,d}=(\bar\lambda_i+\lambda_i)P_{i,1,d}-(q_i-1)$, with the $(q_i-1)$ first-fibre correction. All subsequent terms obey the recurrence with coefficients $(\bar\lambda_i+\lambda_i,-q_i)$. At a different study prime $q_k$ the extrapolated scalar $P'_{i,0}=(1-q_i^{-1})\,\mathrm{id}$, together with the actual $P_{i,1,d}$, gives exactly this recurrence also at index two. Its two-by-two scalar companion is invertible modulo $q_k$. Choose a common multiple $L>0$ of the finite orders of all these companion matrices modulo $q_k$. For all $J_i>0$ divisible by $L$,
$$
       P_{i,J_i,d}\equiv (1-q_i^{-1})\,\mathrm{id}
                      \pmod{q_k} \quad (i\ne k).                        \tag{4}
$$
This is an operator congruence with both original horizontal translations retained; it follows by initial-state periodicity before evaluation of those translations. The scalar on the right is a unit. It is common to both rows. This argument uses no conjecture about Frobenius equidistribution on an additional cover.

**Exact denominators.** Let $g$ be a compatible full generator of the cyclic group $G$, and choose any two compatible generator exponents $b_1,b_2$, units modulo $|G|$. Set $L_u=[g^{b_u/2}]-[g^{-b_u/2}]$, with $1/2$ interpreted on this odd group. Let $Q_\alpha$ be the unique augmentation-zero solution to $L_1L_2 Q_\alpha=y_\alpha$ over $\mathbf Q$, and let
$$
                         z_\alpha=Q_\alpha(1)\in\mathbf Q.
$$
Write $e_k=\min_d v_{q_k}(C a_{d,q_k}^2)$. For all $J_i>0$ divisible by $L$, and sufficiently large $J_k$ if $e_k<\infty$,
$$
 v_{q_k}\big(\mathrm{den}_{\mathbf Z} z_\alpha\big)
       =\begin{cases}
            J_k-1-e_k,& e_k<+\infty,\\
            0,&e_k=+\infty .
         \end{cases}                                                     \tag{5}
$$
There are no other denominator primes. In particular, as the packet levels tend to infinity on this progression, the rational denominators are bounded exactly when both original usual primary groups are infinite at **every** chosen study prime. For an arbitrary packet containing successes, the same single composite coefficient records the separate exact growths. The threshold in (5) may depend on $q_k$.

Here are the local details. Let $M=q_k^{J_k-1}$, $\kappa=1+q_k$, $T=[\kappa]-1$ in the wild $k$-th quotient. Its local augmentation quotient modulo $I^3$ is $\mathbf Z_{q_k}[T]/(T^3,MT)$. Both unaveraged pure diagonal tables $w_{d,J}$ lie in $I^2$. Set $u_{d,J}=[T^2]w_{d,J}\bmod q_k^{J-1}$, in the normalization (1). The finite unit measure has quadratic coefficient $-a_d^2$, since each individual unit mass vanishes. The two diagonal annular Euler factors in the R99 bilateral formula are both $+1$; and (2) supplies the same $C$ on both curves. Inflation of a parent vector represented by $T^2$ times an integral polynomial gives at quadratic order $q_k$ times the parent coefficient, since the full coset norm has augmentation $q_k$. Therefore at $\pi_k=\bar\lambda_k$ we have
$$
 u_{d,J}\equiv -C\lambda_k^{\,J}a_d^2+
                  \pi_k u_{d,J-1}\pmod{q_k^{J-1}}.
$$
The initial group at $J=1$ is trivial. It follows that
$$
 u_{d,J}\equiv -C\lambda_k^{\,J} a_d^2
       \sum_{\nu=0}^{J-2}(\pi_k/\lambda_k)^\nu \pmod{q_k^{J-1}},
$$
with a common unit multiplier apart from $C$. Changing the wild generator multiplies both quadratic coefficients by the same unit square. Projection of $y_\alpha$ to this quotient acts on the respective $I^2/I^3$ coefficients by the *augmentations* of their respective products of the other deletion operators. By (4) these two products are units congruent to one another modulo $q_k$. The nonsquare argument (3), including the equal-valuation case, therefore shows that the resulting quadratic coefficient has valuation $e_k$ when $J_k-1>e_k$, and is zero modulo $q_k^{J_k-1}$ when both derivatives vanish. This proves the claimed primary order of the class of $y_\alpha$ in $I/I^3$: the complement of the $q_k$-Sylow-quotient averaging idempotent has $I=I^3$. At a prime not dividing $|G|$ augmentation alone implies $I=I^3$.

Finally multiplication by $L_1L_2:I\to I^3$ is an integral isomorphism onto its image $I^3$, because each generator change acts unimodularly on the augmentation lattice. It follows that the least common denominator of the whole $Q_\alpha$ equals the additive order just calculated. In fact this is already the denominator at its identity coordinate: $y_\alpha\in I^2$ implies $([g]-1)Q_\alpha$ is integral, so every coordinate differs from the identity by an integer. This use of the **second** primitive is important. The third centered inverse is anti-invariant by inversion and its identity coordinate is always zero.

For the diagonal progression $J_i=J$ divisible by $L$, the full-generator Haar estimate gives one compatible pair for the packet with
$$
 |z_\alpha|\ll B_Y\prod_i(q_i-1)\sqrt{|G|}
                 \big(\log(2|G|)\big)^2 J\log^2(J+2)
$$
where $B_Y$ bounds the complete alphabet in (1). This pays the actual tame fibre sizes. If both derivatives vanish at all chosen primes, the rational reading is integral. The estimate permits nonzero integers there and proves no successful prime outside an arbitrary exceptional set.
