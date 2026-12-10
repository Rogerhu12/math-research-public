# Removing the actual rotation field from the large-cusp CM comparison

**Proved.** Let $E/\mathbf Q$ be non-CM, $J=j(E)$ and $p$ a sufficiently large actual exceptional prime. Put $M=\mathbf Q(\zeta_3)$, $\epsilon=\chi_{-3}(p)=\pm1$ and $O=\mathcal O_M$. We impose **no condition** on the actual Cartan field $K$, which need not be $M$. Set
$$
                  x=J^{-\epsilon}.
$$
If the two-division sign field is $M$, also take each $x=U^{-\epsilon},V^{-\epsilon}$ where $U+V=16,\ J=27UV$. In the first row there is no restriction on that sign field either. Use the CM curve $A=A_1$, $A_x:y^2=z^3+x^2$, its character $\psi_0$, and the CM embedding of [the four-character theorem](R2119-four-actual-cm-character-spaces-from-one-archimedean-cusp.md).

Let $D=(O/p)^\times/\mathbf F_p^\times$ of order $n=p-\epsilon$ and let $\theta$ on $D$ have
$$
        \operatorname{ord}\theta=\begin{cases}n&\epsilon=-1,\\ n/2&\epsilon=1,\end{cases}
        \qquad \theta(\zeta_3)=\zeta_3^{-1},\qquad
        \Xi_\theta=\theta(\psi_0\bmod p).
$$
For some absolute $C$, if $\log^+|J|>Cp\log(2p)$ then every indicated $\theta$ and every applicable $x$ gives
$$
       \big(A(M(A[6p],E[6]))\otimes_O\overline{\mathbf Q}\big)
                                  [\,\kappa_x\Xi_\theta^{-1}\,]\ne0.       \tag{1}
$$
The brackets specify the character on $G_M$ acting on points. In particular the associated Hecke character is $\psi_{A_x}\Xi_\theta$. The quadratic twist by the variable $K$ is absent. Both splittings of $p$ in the **fixed reference** $M$ are included. The large-cusp condition is automatic for integral $J$ with $h_K=1$ for sufficiently large $p$ by [R2061, Part A (2)](R2061-mixed-period-lower-bounds-and-exclusion-of-the-fixed-cubic-matching-field.md).

## 1. The invariant line of the full normalizer

Let $T$ denote the original projective nonsplit torus of order $p+1$, and $N_T$ its normalizer. Unlike $D$, this torus is always nonsplit. Use the seed of [the four-character theorem, §§1–2](R2119-four-actual-cm-character-spaces-from-one-archimedean-cusp.md) from the newform $f_\theta$ of $\psi_0\Xi_\theta$. The calculation at 2 and 3 there works unchanged: the specified restriction to $\mu_3$ cancels the dyadic cubic inertia, and the remaining conductor exponent at three is two. The nebentype is trivial.

When $\epsilon=-1$ the local finite module at $p$ is the cuspidal $R_\theta$. Its $T$-invariants have dimension one. For $w\in N_T\setminus T$, the projective involutions $wt$, $t\in T$, are half split and half nonsplit. Indeed a representative is the map $z\mapsto u z^p$ with square $Nu$, and the quadratic character of the norm is nontrivial on the projective torus. The trace on the $T$-fixed line is the average of the character at these $wt$. Split elements give zero and nonsplit ones give $-2\theta(D[2]^*)$, writing $D[2]^*$ for the unique nonidentity involution. The average is $+1$ since $\theta$ is primitive.

When $\epsilon=1$ identify $D$ by the ratio of the two components. At $p$ the two inducing characters on inertia have the form $\theta,\theta^{-1}$ in this ratio convention, since the two CM primes give the two individual factors of $(O/p)^\times$. Both have conductor one and they are distinct. This gives the same new level $9p^2$ and the finite principal series $R_\theta=\operatorname{Ind}_{B_p}^{\mathrm{GL}_2(\mathbf F_p)}(\theta,\theta^{-1})$ by restriction to the maximal compact. Its restriction to $T$ is regular since $T$ acts regularly on the lines. Here nonsplit involutions have trace zero, and split ones have trace $2\theta(-1)$ by the two eigenlines. The same average is again $+1$, because a character of exact order $(p-1)/2$ has even exponent. Thus in both cases the **entire** normalizer fixes the $T$-line pointwise. For the opposite parity this calculation would give the quadratic character of $K$ instead.

## 2. First coefficient in the split reference case

Fix any actual $T$ relative to the standard upper unipotent $U_p$, and any nonzero frequency $b$ on $U_p$. Write $H_\theta=\operatorname{tr}(P_TP_{U_p,b})$ for the overlap of their lines in $R_\theta$. In the inert case [the first-coefficient theorem, (B)](R2119-the-two-true-torus-lines-and-a-uniform-cuspidal-first-coefficient.md) already supplies a member with $H_\theta\ge 1/(2(p+1))$. We show the same in the split case.

The induced model on the lines has a fixed line of the unipotent action on the base and a free orbit on the other $p$ lines. Thus every nonzero frequency has multiplicity one. Denote the specified half orbit by $\mathcal O$ and put $K_0(s)=\sum_{\theta\in\mathcal O}\theta(s)$ on $D$. Then $\sum_s|K_0(s)|\le n2^{\omega(n)}$: write the exponents as $2j$ with $j$ a unit modulo $n/2$ in a specified nonzero class modulo three. Möbius exclusion for primes other than three expresses this as at most $2^{\omega(n)}$ coset sums on the dual of $D$, each of total absolute value $n$. We claim
$$
                  \sum_{\mathcal O} H_\theta
             =\frac{|\mathcal O|}{p+1}
                            +O(2^{\omega(n)}/\sqrt p).             \tag{2}
$$
Indeed,
$$
       p(p+1)H_\theta=\sum_{t\in T,\ v\in\mathbf F_p}
                 e_p(-bv)\operatorname{tr}_{R_\theta}(tU_p(v)).
$$
At $t=1$ this gives $p$ by the identity and nontrivial unipotent values $p+1,1$. As in the inert proof, after an affine change carrying $b$ to another nonzero frequency, the nonidentity $t$ are represented by matrices with rows $(y,d)$ and $(1,y)$ for $y\in\mathbf F_p$, $d$ a fixed nonsquare. No product there is scalar; the nontrivial unipotents contribute $-1$ in total from $v(4y+v)=-4d$. Nonsplit regular elements contribute zero. On split regular elements the trace is $\theta(s)+\theta(s^{-1})$ by the two fixed lines, where $s$ is an eigenvalue ratio. For fixed $s\in\mathbf F_p^\times$ other than $\pm1$, the equation is
$$
                  (2y+v)^2=(2+s+s^{-1})(y^2-d).
$$
It forces split regularity since the discriminant is the nonzero square $(2y+v)^2((s-1)/(s+1))^2$. This smooth conic has two simple poles of $v$ at infinity, giving additive sum $O(\sqrt p)$ by the same Weil estimate as in the cited theorem. For $s=-1$ impose $v=-2y$ and $-(y^2-d)$ square; the conic $z^2=-(y^2-d)$ gives the same bound after subtracting the complete linear sum, with the double angle counted. The $K_0$ bound now proves (2). Since $|\mathcal O|=\varphi(n/2)/2=p^{1-o(1)}$, the claimed member exists.

## 3. Actual low weights and CM maps

For the $J$ row take $N=3p$; for the other rows take $N=6p$. Use the rational isogeny map to $X_0(9p^2)$ of the four-character theorem with this $N$ (now $9p^2=N^2$ or $N^2/4$). Its differential in the standard frame is $2\pi i f_\theta(\tau/N)d\tau/N$. The finite $3$-type is $W_3$ on the three pair partitions. At $N=6p$ the $2$-type is $1\oplus\mathrm{St}_2$.

The period and Hom calculation of §§1–2 there applies in both cases. To make explicit the odd width case, form the same function
$$
 h(a)=\frac{(\psi_0\Xi_\theta)((a))}{6Na}
$$
on elements of $O$ prime to $3p$, zero elsewhere. Its finite part is periodic modulo $NO$ by the conductor. Use [the simultaneous period theorem](R2119-a-simultaneous-integral-period-lattice-for-the-full-level-cm-theta-rows.md) with $m=4N$ and row $h'(2a)=h(a)/2$, supported on $2O$ modulo $4NO$ (zero away from this image). Its theta series equals the seed since $N_{M/\mathbf Q}(2a)/(4N)=N_{M/\mathbf Q}(a)/N$. This support is stable under CM torsion scalars. For the scalar $u_\sigma$ on $A[3m]$, congruent to one at $2(1-\zeta_3)$, the period conjugation substitutes $\bar u_\sigma^{-1}$ and conjugates coefficients. The scalar is again $\theta^\sigma(u_\sigma)$ since $\bar u_\sigma^{-1}$ and $u_\sigma$ agree projectively at $p$.

In particular the trace-dual construction and differential injectivity there give maps in $\operatorname{Hom}(J_X,A)\otimes_O\overline{\mathbf Q}$, $J_X$ the product of component Jacobians of $X(N)$, with arithmetic action $\Xi_\theta^{-1}$ (exterior coefficients fixed). The normalized period conjugates preserve the collection of translates over the half orbit. The same statements follow for $N=6p$ with $m=N$. For the split case too, $\theta$ ranges over one coefficient orbit over $M$, by its exact order and fixed restriction to $\mu_3$.

At the standard cusp let $t=\exp(2\pi i\tau/N)$. As in §3 there, project the seed to the primitive translation character with coefficient one in $t\,dt/t$. This is a line by local multiplicity one. The $3$-factor acts on the modular cube root $j^{1/3}$ by $\zeta_3^{-N/3}$ under translation by $N/3$, and on this coefficient by $\zeta_3$. The cube root character restricted to the actual marking over $M$ is $\kappa_J$. Consequently the retained pullback weight at three is
$$
               \kappa_J^{-\epsilon}\quad (N=3p),\qquad
               \kappa_J^{\epsilon}\quad (N=6p).
$$
These are restrictions of the indicated abstract lines even if $J$ is a cube. In the second case project also onto either binary cyclic line; the first coefficient gains a factor $1/2$ and the character a factor $\kappa_{U/V}^{\pm1}$, as in the cited proof. Because $J=27UV$ the resulting two weights are exactly $\kappa_{U^{-\epsilon}},\kappa_{V^{-\epsilon}}$. At $p$ project to $T$-invariants. By §§1–2 this gives the trivial weight even on the full actual group and first coefficient at least $1/(4(p+1))$ for some member, for each chosen low row.

## 4. Descending without the original $p$-division field

Fix one row. Take all translates of the seeds, projected to its stated physical lines, over the whole half orbit. The span descends by coefficient conjugation to an $M$-subspace of $\operatorname{Hom}(J_X,A)\otimes_O M$ by the preceding period calculation: the low characters have values in $M$ and the $T$-average is rational. Its actual maps after clearing denominators are defined over $M(A[p])$ by the arithmetic action. Every such map is invariant under the full $p$-normalizer by §1 and differential injectivity.

Write $P_0$ for the given full marking, $c$ for its standard cusp and $Z$ for $[P_0]$ minus the average of the cusps on its component. Clearing by the number $d$ of those cusps gives an integral class; $d\le|\mathrm{GL}_2(\mathbf Z/N)|$. For
$$
                         L=M(A[6p],E[6])
$$
the action of $G_L$ preserves the component by the Weil pairing and changes $P_0$ only by a normalizer element at $p$. This carries the cuspidal average to itself. Hence all the indicated maps take $dZ$ to $A(L)$. The action on the evaluations over $G_M$ is precisely $\Xi_\theta^{-1}\kappa_x$ for the selected maps at $\theta$, by (6) of the four-character theorem.

If (1) fails for one member, it fails for all by the single coefficient orbit. Take the quotient $q:J_X\to B$ by the identity component of the common kernel, over $M(A[p])$. It is isogenous over that field to a power of $A$ and $q$ itself is normalizer invariant: the image of each difference of the corresponding automorphism and the identity is connected and killed by all the maps. Thus $q(dZ)$ is rational over $L$ and torsion, since its image under the resulting finite-kernel map to a product of copies of $A$ is torsion. By Manin–Drinfeld and rationality of full cusps over the cyclotomic field,
$$
                         d q([P_0]-[c])\in B(L)_{\rm tors}.
$$
There is no claim that an arbitrary cusp stays fixed under the normalizer.

Choose the two Linnik primes $\ell_1,\ell_2$ as in §4 of the four-character theorem, each $-1$ modulo $6p$ and of polynomial size. Residue degrees in $L$ divide 24: the six-torsion has exponent of action dividing 24, and on $A[p]$ the square of each Frobenius is $-\ell_i I=I$. No Frobenius condition involving $K$ is required. The same good-reduction and rational Tate-module argument gives torsion multiplier $(\ell_1^{12}-1)(\ell_2^{12}-1)$. After the factor $d$ the multiplier is still polynomial.

Connected kernel now supplies a single integral cycle for all selected differentials as in (7) there. The row denominators and the coefficients at every conjugate satisfy the same polynomial bounds as in §5 there: the replacement $m=4N$ only changes the norm shell for index $j$ to norm $4j$ and the input denominator to $12N$. The finite averages have polynomial denominators and total absolute weight at most one. Hence with $|t|=\exp(-(\log|J|+O(1))/N)$ and sufficiently large $C$, all conjugates over $M$ of the normalized common period of the chosen projected seed are smaller than the reciprocal of their common polynomial denominator. It must vanish by the algebraic norm. But before the multiplier the cusp integral has first term of modulus at least $|t|/(4(p+1))$ and tail $O(p^{C_1}|t|^2)$ for an absolute $C_1$. This is a contradiction, proving (1).

The statement concerns large archimedean cusps. In particular it does not use a lower bound for $\log^+|J|$ in terms of the absolute height in the nonintegral case.
