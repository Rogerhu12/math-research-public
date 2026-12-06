# R140. A relative Weil symbol for the full original one-variable angular row

This calculation takes place in characteristic zero before the reduction of the group logarithm. It also gives the separable finite-field calculation of the preceding old-projection result. It uses the calibrated source on both original Hamilton tables.

Let $(d,d',\ell,\delta)=(137,1,137,11-4i)$ or $(219,3,73,3-8i)$, and write $P_1=U$, $P_3=U\cdot[1+i]^*U$ as in R134. On $E_1:y^2=x^3-x$ with $\omega=dx/(2y)$ retain the corresponding $I=E[\delta]$, its actual quadratic sign $\chi$, $B_0(Z)=P_{d'}(\delta Z)$, $R=P_{d'}(\bar\delta Z)/B_0(Z)$, and $\kappa$. Put $S=P_d/B_0$. In the $137$ row the signs, scalar and theta frame are those of the R136 old Legendre projection. In the $219$ row they are those of R139. The old unit $L$ has divisor $\sum_{s\in I^\times}\chi(s)[s]$ and $L(O)=1$. Writing $r_A=\operatorname{Res}_A(R\omega)$, the exact differential identity in both rows is
$$
 S\,\omega=\kappa\sum_A r_A\,d\log L(Z-A).
$$
All $A+s$ for the points used here lie in a coset of $I$ by a nonzero two-torsion mark. The $r_A$ are actual algebraic residues. This identity is proved by comparing the simple poles and then taking the full $I$-translation trace to annihilate the possible holomorphic summand.

## A single kernel for all angular inputs

Fix one good auxiliary $Q=\pi\bar\pi\equiv1\bmod8$. Work in a number field containing all the arithmetic values and points used below. Use the original R87 opposite generator $T_*$ for $P_d$ on $\mathcal T=E[\bar\pi]$ (transported by the odd-kernel isomorphism of the doubled frame). Set $G=\mathbf F_Q^\times/\mu_4$. For arbitrary scalars $J(a)$, $a\ne0\bmod Q$, or more generally values in a commutative coefficient algebra over this field, let
$$
 v_{[a]T_*}=J(a)P_{d',\mathrm{ar}}(\delta[a]T_*),\qquad
 v_O=-\sum_{T\ne O}v_T .
$$
Define the rational function, with its displayed constant normalization, by
$$
 f_J(Z)=-\sum_{T\ne O}v_T\frac{y(Z)+y(T)}{x(Z)-x(T)}.                  \tag{1}
$$
Then the following equality holds in the coefficient algebra:
$$
 \boxed{\ \sum_{a\ne0}J(a)P_{d,\mathrm{ar}}([a]T_*)
       =\kappa\sum_A r_A\sum_{s\in I^\times}\chi(s) f_J(A+s).\ }       \tag{2}
$$
The fields of the $T$-weights may be much larger than the field of an old mark.

For the proof use the tangent vector dual to $\omega$ to read $T+\epsilon v_T$ on $E$ over the dual numbers. At $T\ne O$ the fraction in (1) has a simple pole of residue $+1$ after multiplication by $\omega$; it is regular at $-T$. At $O$ its residue is $-1$. Hence the relative divisor of $1+\epsilon f_J$ is $\sum_T([T+\epsilon v_T]-[T])$, with total tangent sum zero. The divisor of $L(Z-A)$ is disjoint from these sections. Its relative Weil reciprocity identity is
$$
 \sum_{T\in\mathcal T}v_T D_z\log L(T-A)
                  =\sum_{s\in I^\times}\chi(s) f_J(A+s).                 \tag{3}
$$
This identity can also be proved directly, including its sign, by the residue theorem for $f_J(Z)\,d\log L(Z-A)$. At $A+s$ the residues are the right-hand terms, and the residues at $T$ are the negatives of the left-hand terms. Multiplying the individual linear identities by the exact $\kappa r_A$ and summing gives (2). The balancing term at $O$ has zero contribution because $S(O)=0$. At every other point the fixed theta section ratio gives $P_{d,\rm ar}(T)=P_{d',\rm ar}(\delta T)S(T)$; this is the ordinary arithmetic ratio of two sections of the same index and characteristic used in R136 and R139. Neither $r_A$ nor $v_T$ is used as a multiplicity in an ordinary divisor.

## The group ring, both generator phases and the study-prime reduction

One may take $J(a)=[a]$ in the full group ring. Write $\Xi$ for either side of (2) with that choice and $\mathcal M=\sum_{b\ne0}P_{d',\rm ar}(bT_{d'})[b]$, using the original matched reference generator $T_{d'}=(d/d')T_*$. R132 and R134 give, in the same full group ring,
$$
 \mathbf H_Q=\frac{[i_Q/\delta_X]}{2 A_d e s_Q\bar\pi}\ \Xi\,\mathcal M^\#,
        \qquad (A_{137},A_{219})=(-2,-1),\qquad e=(Q/\ell).            \tag{4}
$$
Here $i_Q=i\bmod\bar\pi$, $\delta_X=\delta\bmod\bar\pi$, and $s_Q$ is the signed original horizontal factor of the indicated row. The involution inverts the angle. Indeed for each $a$ exactly four $b$'s have any one prescribed angular quotient; all four reference values agree by the original $i$-invariance. This gives precisely the factor $1/2$ after applying the factor 2 in the original depth-one formula. The Kummer coordinate or reference generator is not renormalized independently.

Let $j:G\to\mathbf Z/m$ be a group logarithm, $m\mid(Q-1)/4$ odd, supported on study primes away from the fixed old, lattice and model exclusions. Take any integer lifts $J(a)$ of $j([a])$. With $\epsilon_{d'}=(Q/d')$ (equal to 1 when $d'=1$), augmentation of $\Xi$ is zero and that of $\mathcal M$ is $\epsilon_{d'}\bar\pi-1$. Therefore the original logarithm satisfies
$$
 \sum_{x\in G}j(x)H_Q(x)=
 \frac{\epsilon_{d'}\bar\pi-1}{2 A_d e s_Q\bar\pi}
        \ \kappa\sum_A r_A\sum_{s\in I^\times}\chi(s) f_J(A+s)
                              \pmod m.                                    \tag{5}
$$
No inversion of the Euler numerator is made. The exact $J(a)$'s are inserted in (2) before any reduction. At a study prime away from the fixed set, all new arithmetic section values at the $Q$-division points are integral by the original good-model theta normalization, and the old residues have only fixed denominators. In (1) none of the old $A+s$ specialize to $T$ or $-T$, since their orders have nonzero two-part and all the involved torsion orders are prime to the study prime. Thus (5) has an integral reduction at every such place and is independent of the lifts. Descent of the displayed answer follows also directly from (4), whose left side is the genuine Gaussian table.

For the separable characteristic-$Q$ formula one can instead use the R139 weights $w_x(T)$ in (1), balance at $O$, and apply (3) in the indicated good fibre. Frobenius permutes the velocities at the division points. The construction uses the full relative divisor even when its individual velocities do not belong to $\mathbf F_Q$. This finite-field use and the characteristic-zero construction leading to (5) are distinct. In particular an additive equality in characteristic $Q$ alone does not recover a logarithm modulo $m\mid Q-1$.

The relative divisor in (1) is supported on the auxiliary division points, with the actual reference theta determining its velocities, and its evaluations in (3) are at the three old cosets for $219$ or the single one for $137$. Formula (5) gives no identification with a prescribed nontorsion Mordell–Weil endpoint, and no bound on the order of the reduced angular product as $Q$ varies.

## Dependencies, review and scope

The actual source identities and absolute scales are those of [R132](R132-the-original-hamilton-table-as-a-signed-unary-theta-correlation.md), [R134](R134-the-original-219-by-3-table-as-a-signed-jacobi-correlation.md), and R133/R135. The fixed-old differential is proved in [R139](R139-the-original-219-section-on-the-two-old-isogeny-orbits.md), using the [R136 old projection](R136-supplement-the-original-trace-on-fixed-old-legendre-orbits.md) for the 137 row. The root and the separate global reviewer read the entire proof, including the residues at T and O, the factor four in the group ring, both original Euler numerators, and the study-prime integral reduction. This gives an identity for the whole original angular row and its group logarithm. It does not prove that either angular product is nonidentity along the needed auxiliary progressions.
