# R2363 — The coherent quadratic toric form on all regular split auxiliaries and its exact two-prime test for the original Selmer group

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-coherent-quadratic-toric-form-on-all-regular-split-auxiliaries-and-its-exact-two-prime-test-for-the-original-selmer-group.md)。以下保留全部证明正文。

# The coherent quadratic toric form on all regular split auxiliaries and its exact two-prime test for the original Selmer group

Fix a sufficiently large prime $r$ and the elliptic curve $E=E_{225}$, of rank at least two. A regular auxiliary is a good prime $q\nmid 6r$ split in $K=\mathbf Q(\sqrt{-3})$ such that $6r\mid q-1$ and $r\nmid\#E(\mathbf F_q)$. Write $a_q=q+1-\#E(\mathbf F_q)$ and $u_q=a_q-2\in\mathbf F_r^\times$. There are infinitely many regular auxiliaries at each sufficiently large $r$: take degree-one prime generators in a ray class congruent to one at the old CM conductor and to $-1$ at $r$. Their CM traces are $-2\bmod r$ and their norms are one modulo $r$. Finitely many fixed old constants in [the cardinality formula](../notes/2026-12-12-the-actual-toric-augmentation-order-gives-the-cardinality-of-the-entire-auxiliary-primary-group.md) may be excluded throughout.

At each regular $q$ choose a generator of the order-$r$ quotient of its angular group. If $S$ is a finite nonempty set of regular auxiliaries put $\Gamma_S=\prod_{q\in S} C_r$. Push the **single** unaveraged toric sum of the fixed integer-valued definite quaternionic function $f$ at squarefree conductor $N=\prod_{q\in S}q$ to $\mathbf Z[\Gamma_S]$, calling its image $\Theta_S$. At every $q$ use the split translate of conductor $q$ in the cardinality formula. The ring class group maps onto $\Gamma_S$ by CRT and $r>3$. Its order is $\prod(q-1)/3$, with the old unit index three occurring only once in the composite conductor. Thus the coefficients are actual integer sums of the same $f$.

Let $I$ be the augmentation ideal over $\mathbf F_r$ and $s_r=\dim_{\mathbf F_r}\operatorname{Sel}_r(E/\mathbf Q)$. There is a coherent quadratic form, with variables $T_q=[1_q]-1$ for the chosen generators, whose restriction to each finite $S$ is
$$
          H_S=\Big(\prod_{q\in S}u_q^{-1}\Big)
                               \Theta_S \pmod{r,I^3}
          \ \in I^2/I^3 .
 \tag{1}
$$
More precisely, for every $S$,
$$
       \Theta_S\bmod r\ \in I^{\,\min(s_r,r-1)} .
 \tag{2}
$$
Whenever the first nonzero total degree $D$ in this algebra is less than $r-1$, $D$ is even. A nonzero coefficient of (1), including a mixed coefficient for **two different** auxiliaries, implies $s_r=2$ and $\Sha(E/\mathbf Q)[r^\infty]=0$. Nonzero quadratic detection anywhere in the full finite-support family is equivalent to detection at a conductor with one or two prime factors. If $\Sha(E/\mathbf Q)[r^\infty]$ is infinite, every one of the single- and two-prime readings below vanishes at that $r$. This is a sufficient simultaneous test; its success for infinitely many distinct $r$ remains open.

## Specialization on a primitive line

Over $\mathbf F_r$ the group algebra is $\mathbf F_r[T_q:q\in S]/(T_q^r:q\in S)$. Suppose its first nonzero homogeneous term is $P_D$ of degree $D<r-1$. There exists $b=(b_q)\in(\mathbf F_r^\times)^S$ with $P_D(b)\ne0$. Otherwise successive univariate interpolation on the nonzero elements would kill the polynomial, since its degree in each variable is less than $r-1$. Push the characters to the cyclic direction with exponents $b_q$, that is, substitute $T_q=(1+T)^{b_q}-1$. Its first surviving degree is $D$. After lifting to the integral cyclic group ring and evaluating at $\zeta_r$, the actual unaveraged toric sum has cyclotomic valuation $D$: coefficients below $D$ are divisible by $r$, of valuation $r-1$. This holds without an upper bound on the sizes of the original integer coefficients.

The resulting character is primitive at **every** $q\in S$. The nonzero toric period gives nonzero primitive Rankin value by Waldspurger. The two individual critical factors are consequently nonzero, and the same holds on the whole primitive order-$r$ orbit by equivariance. The cyclic degree-$r$ extension $F/K$ attached to this character is anticyclotomic, unramified outside $S$, and totally ramified at both places of every $q\in S$. Form the reflection field $L/\mathbf Q$ and the norm kernel $B$ as in [the polarization-kernel theorem](../notes/2026-12-12-the-full-original-prime-selmer-group-as-the-polarization-kernel-on-a-finite-usual-tate-shafarevich-group-at-density-one-primes.md). All its new forms now have analytic rank zero. The two conclusions needed here are
$$
        \operatorname{Sel}_r(E/\mathbf Q)
                 \simeq \ker(\Sha(B)\longrightarrow\Sha(B^\vee)),
               \qquad
        v_r\#\Sha(B)=D .                                           \tag{3}
$$
We check the conductor changes in (3). At each ramified $q$ the local norm is surjective because $E(\mathbf Q_q)$ is $r$-divisible by regularity. The $r$-primary part of the rational component group of $B_K$ at those places is zero: it is the Frobenius-fixed part of $E[r]$, as computed on the tame augmentation lattice in the cardinality formula. At every other place the same unramified norm and component calculations apply. For the required torsion assertions, any good ramified $q$ rules out new prime-to-$q$ torsion since these torsion fields are unramified there. New $q$-torsion is excluded by complex conjugation, the CM span and the Weil pairing as in the polarization-kernel theorem. In this argument a dihedral field of degree $2r$ cannot contain $K(\mu_q)$ for any of the indicated $q$. The full CM integer order, the determinant form on the augmentation lattice, the quadratic descent of the $r$-primary group, and the prime-to-$r$ symmetric isogeny $B^\vee\to B$ are unchanged.

For normalization of the Rankin value, the local squared period at each new split $q$ is $q/(q-1)^2$ with unit mass on local compact units. The square of the full ring class denominator is $\prod(q-1)^2/9$. Thus the conductor part left in the formula for the unaveraged square is $1/\prod q$, up to the **fixed** old nonzero normalization. In particular no factor divisible by $r$ is introduced. The CM rank-zero BSD calculation over $K$ and the period determinant therefore give the second equality of (3) exactly. The finite group has square $r$-primary order by the prime-to-$r$ symmetric isogeny and Cassels–Tate duality. Hence $D$ is even and $s_r\le D$. If (2) were false, the preceding procedure applied to its first nonzero term would contradict that inequality. In particular every $\Theta_S$ has zero constant and linear parts modulo $r$. This argument allows an arbitrary number of auxiliaries without assuming nonvanishing of any of the mixed central values in advance.

## Distribution and the coefficients on one or two primes

For $S\ne\varnothing$ and $q\notin S$ a further regular auxiliary, the genuine conductor trace gives
$$
  \mathrm{pr}_S\Theta_{S\cup\{q\}}=
             (a_q-[\mathfrak q]-[\mathfrak q]^{-1})\Theta_S,
 \tag{4}
$$
where $\mathfrak q$ is either place of $K$ above $q$, read in $\Gamma_S$. Indeed the $q+1$ local Hecke neighbors consist of the two split horizontal neighbors, indexed by the two ideals over $q$, and the $q-1$ descending neighbors, indexed by the compact unit ratios modulo $q$. The spherical Hecke sum on $f$ is $a_q f$. At the existing nonempty conductor the global units are already $\{\pm1\}$, so the latter $q-1$ neighbors are counted once per old class in the new unaveraged class sum. Pushing by the angular class maps gives (4). At conductor one an extra index three occurs in passing to the first ring class group, and the old trace there is zero for the target.

The group element and its inverse sum to two modulo $I^2$. Since $\Theta_S\in I^2\bmod r$, (4) gives compatibility in (1), in fact after the same normalization modulo $I^4$. Let $A_i^{(q)}$ be the integral coefficients of $\Theta_{\{q\}}$ and $A_{ij}^{(q,t)}$ those of $\Theta_{\{q,t\}}$. In (1) the coefficients of $T_q^2$ and $T_qT_t$, respectively, are exactly
$$
 \frac{\sum_i\binom{i}{2}A_i^{(q)}}{u_q},
     \qquad
 \frac{\sum_{i,j}ij\,A_{ij}^{(q,t)}}{u_q u_t}\pmod r .
 \tag{5}
$$
The sums use any integer representatives of the residue labels. These formulas give all coefficients of (1) on every finite support. In particular diagonal vanishing alone does not remove a mixed term. Whenever (1) is nonzero, a primitive vector $b$ on its one- or two-prime support detecting its value gives an actual rank-zero auxiliary with $v_r\#\Sha(B)=2$ by (3). The ordinary rank lower bound for the fixed curve then proves the stated conclusion. When all coefficients in (5) vanish, the first nonzero degree on any support is at least four for $r\ge7$, by the parity already proved.

The same trace argument shows that if the entire family has no term below some degree $d$, its degree-$d$ terms after normalization are compatible under coordinate projections. Any such nonzero term with $d<r-1$ can be detected using at most $d$ primes, by restricting to the support of a surviving monomial and then to a primitive direction. A simultaneous disappearance of the first and second terms on all pairs thus has a precise meaning in the unaveraged, integral family.
