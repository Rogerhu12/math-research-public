# Global reciprocity for the moving division point on 389a1

Use the curve, field, points $Y,W,U$, operators and moving place of the [first ramified jet](2026-12-07-moving-reduction-and-the-first-ramified-heegner-jet-on-389a1.md). Thus $K=\mathbf Q(\sqrt{-7})$, $H=K[\ell]$, $n=\ell+1$, $G=\langle\sigma\rangle$, $p^a\parallel n$, $W=p^w X$ in $E(H)$ with $0\le w\le a$ maximal, and $\bar X\in E(\mathbf F_\ell)$ has order $p^s$. The new input here is a global restriction on the actual division point picked out in that note. Write $q=p^w$ and suppose $w>0$. For the local pairings and bounds below assume also $q\mid a_\ell(E)$, including $a_\ell=0$. The construction of the descended class and its inertia evaluation do not require this last assumption.

Take $p$ sufficiently large as in [R1225](../results/R1225-the-second-inert-heegner-quotient-and-the-exponent-of-the-whole-primary-group.md). In particular $E(H)[p]=0$. Further discard the finite exceptions to the rank-one negative twist calculation of R230: for a fixed generator of a finite-index subgroup $P_-\in E(K)^-$, its Kummer class generates $\mathrm{Sel}_q(E/K)^-\simeq\mathbf Z/q$. Indeed the twist has algebraic and analytic rank one and finite Sha, and we exclude the primes dividing its index or Sha. These exclusions are independent of $\ell,w$. We only use this rank-one input for the upper bound on the second quotient.

## The descended second class

Since $(\sigma-1)U=\binom n2Y-\sigma W$ is divisible by $q$, the Kummer class of $U$ over $H$ is $G$-invariant. Inflation–restriction is an isomorphism
$$
 H^1(K,E[q])\ \xrightarrow{\sim}\ H^1(H,E[q])^G
$$
because $E(H)[q]=0$. Write $\xi$ for the unique descent. For $g\in\operatorname{Gal}(\bar K/K)$ put $Z_g=(gU-U)/q\in E(H)$, using global uniqueness. Then for $qA=U$ a cocycle is $gA-A-Z_g$; the cocycle identity for $Z_g$ follows by uniqueness. In particular
$$
 Z_\sigma=\frac{\binom n2}{q}Y-\sigma X .
\tag{1}
$$
The sign of $\xi$ under complex conjugation is negative. In fact inversion sends $D_2$ to $D_2-(n-1)D_1+\binom n2(N-1)$. Use $cY=-\sigma^kY$, $NY=0$, $W\equiv0\bmod q$ and $\sigma U\equiv U\bmod q$.

At any finite place $v\nmid\ell$ the class has the usual local Kummer condition. Here is the descent check even when the unramified local degree is divisible by $p$. Its image in $H^1(K_v,E)$ restricts to zero in the unramified extension $H_u/K_v$ and so belongs to $H^1(\operatorname{Gal}(H_u/K_v),E(H_u))[q]$. On the connected Néron subgroup that cyclic cohomology vanishes: modulo the maximal ideal this is Lang's theorem on the connected special fiber (inflate to the algebraic closure); on the formal kernel each successive quotient is an additive residue-field module with vanishing cyclic $H^1$ and surjective trace. Successively correcting a cocycle by coboundaries, with corrections in progressively deeper formal subgroups, solves it in the complete formal group. The remaining component group has order prime to $p$. At $389$ the curve has multiplicative reduction and the geometric component order is fixed; all other primes are good. Hence the indicated $q$-torsion is zero. The complex place contributes nothing.

At the moving place choose the unique $A_0\in E_1(H_{\mathfrak l})$ with $qA_0=U$, possible because $q$ is prime to $\ell$. Use it as the local division point of $U$. The local cocycle is zero on $\operatorname{Gal}(\bar K_\ell/H_{\mathfrak l})$. A lift of $\sigma$ in inertia has value in $E[q]$ whose reduction, by (1), is exactly
$$
                       \bar X.
\tag{2}
$$
Reduction is injective on $E[q]$. In particular the local class factors as an inflated cyclic cocycle, is transverse for this very ring class extension, and its order is $p^s$. For the last assertion, inertia acts trivially on $E[q]$ and generates $\operatorname{Gal}(H_{\mathfrak l}/K_\ell)$, so principal cocycles cannot change (2). This calculation supplies the global meaning of the translation missing from the formal division branch.

## The fixed negative point and two bounds

Let $F$ denote arithmetic Frobenius of the reduction over $\mathbf F_\ell$; Frobenius over $K_\ell$ is $F^2$. Since $q\mid n,a_\ell$, $F^2=1$ on $E[q]$. The $F=\pm1$ summands are free cyclic of order $q$ (both eigenvalues occur modulo $p$, and $2$ is invertible). The Weil pairing pairs them perfectly and is trivial on each summand. The finite local Kummer class of $P_-$ has Frobenius value
$$
                 -\frac{n+a_\ell}{q}\bar P_- .
\tag{3}
$$
Indeed take $qR=\bar P_-$ over the algebraic closure of the residue field. The identity $F^2-a_\ell F+\ell=0$ on that elliptic curve gives $(F^2-1)R=(a_\ell/q)F\bar P_--(n/q)\bar P_-$. Good reduction and $\ell\nmid q$ identify this computation with the unramified local Kummer class. Denote the order of (3) by $p^t$.

The global cup product of $\xi$ with the Kummer class of $P_-$ has sum of local invariants zero. Away from $\ell$ both classes are finite, hence orthogonal for local Tate duality. At $\ell$ the pairing of an unramified cocycle with a transverse one is the Weil pairing of its Frobenius value with the other's value on a tame generator, up to inversion or raising to a unit depending on the generator. Indeed when $E[q]$ is trivial over $K_\ell$, an unramified class is a homomorphism from the unramified quotient and the inertia homomorphism factors through tame inertia modulo $q$. The finite–singular Tate pairing is evaluation on these two generators followed by the Weil pairing, by the residue isomorphism $H^2(K_\ell,\mu_q)\simeq\mathbf Z/q$. The image of the chosen tame generator generates the $p$-part of $G$, so no nonunit occurs. Consequently,
$$
 e_q\!\left(\bar X,\frac{n+a_\ell}{q}\bar P_-\right)=1,\qquad
                       s+t\le w.
\tag{4}
$$
This use of reciprocity needs just the existence of the fixed global point. For $a_\ell=0$, writing $p^r$ for the $p$-part of $\operatorname{ord}(\bar P_-)$, one has $t=\max(0,r-a+w)$ and $s\le\min(w,a-r)$. The analogous consequence for a general eligible $\ell$ uses (3) with its actual factor $n+a_\ell$.

Since the moving class is purely transverse of order $p^s$, $p^s\xi$ belongs to the original negative Selmer group and has zero localization at $\ell$. Therefore for some $k\in\mathbf Z/q$
$$
 p^s U\equiv kP_-\pmod{qE(H)},\qquad p^t\mid k .
\tag{5}
$$
Indeed take the coefficient of $p^s\xi$ in the fixed Kummer generator and apply (3). It follows that the order of $U$ modulo $qE(H)$ divides $p^{s+w-t}$, whence $U\in p^{\max(0,t-s)}E(H)$ by the absence of $p$-torsion. Combining with R1225 and the moving first-jet bound gives
$$
 a-w+s\ \le\ v_p(\operatorname{ord}B_\ell)\
             \le\ \min(a,a-t+s).
\tag{6}
$$
In particular if $t=w$, then $s=0$, $\xi=0$, and $v_p(\operatorname{ord} B_\ell)=a-w$. Even in the supersingular case, all the apparent local translations in the first-jet calculation can thus be removed by the localization of one fixed global point.

## Prescribing the fixed-point side in the actual Frobenius family

For each sufficiently large $p$, each $a\ge1$ and any independent rational points $P_1,P_2$ spanning a fixed rank-two subgroup on this curve, one can prescribe simultaneously the finite Kummer values of $P_1,P_2$ on the positive line and $P_-$ on the negative line modulo $p^a$, up to coordinates on those lines and conjugacy, for positive-density sets of inert $\ell$ with $p^a\parallel \ell+1$ and $p^a\mid a_\ell$. Here one can prescribe these data before knowing $w$. This is a Chebotarev assertion for congruences on $a_\ell$, not an assertion of $a_\ell=0$.

For clarity, write $V=E[p]$. The fields $K$ and $\mathbf Q(E[p^m])$ are disjoint over $\mathbf Q$ for all $m$ and large $p$: the full linear image has only one quadratic quotient, through the determinant (its special linear subgroup is perfect), giving the quadratic field of conductor $p$. Over $K(E[p^{a+1}])$ the simultaneous translations on $p^a$-division points of these three independent points fill $E[p^a]^3$. To check this first modulo $p$, the scalar $2I$ is central in the finite linear Galois group and acts as $2$ on $V$. Sah's lemma gives $H^1(\operatorname{Gal}(K(E[p^{a+1}])/K),V)=0$. Thus the three Kummer classes remain linearly independent on that field, excluding the fixed prime divisors of their saturation index. The translation image there is a $\mathrm{GL}_2(\mathbf F_p)$-submodule of $V^3$. A proper submodule is killed by some nonzero scalar row $V^3\to V$: $V^3$ is a direct sum of copies of the simple standard module with endomorphism ring $\mathbf F_p$. This contradicts the independence. Reduction of the level-$p^a$ translation image is therefore $V^3$, and Nakayama proves fullness at level $p^a$.

Choose a rational Frobenius lift with nontrivial restriction to $K$ and matrix $A=\operatorname{diag}(1,-1+p^a)\bmod p^{a+1}$. Its determinant and trace give the required two congruences. For division points $R_i$ of order of division $p^a$, write $gR_i=\epsilon_i R_i+z_i$, where $\epsilon_1=\epsilon_2=1$, $\epsilon_-=-1$. Changing a lift permits three independent arbitrary $z_i\in E[p^a]$ by the preceding translation result. Then $g^2R_i-R_i=(A+\epsilon_i)z_i$ at this level. This runs freely over the positive line for each rational point and over the negative line for the twist point. Chebotarev gives the claim in the finite Galois field obtained by adjoining the indicated points and torsion. In particular an auxiliary prime can satisfy the necessary restriction (4) even at full division depth. These prescribed finite Kummer values do not determine the class $\xi$ itself or force a nonzero $B_\ell$ for infinitely many $p$.

## Arbitrary moving trace and the exact observer distribution

The evaluation (2) also handles $q\nmid a_\ell$. Write
$$
 d=\min(w,v_p(a_\ell)),\qquad
 p^t=\operatorname{ord}\left(\frac{n+a_\ell}{p^d}\bar P_-\right).
$$
For $a_\ell=0$ take $d=w$, and for $d=0$ set $t=0$. On $T=E[q]$, $F^2-1=a_\ell F$ since $q\mid n$. Consequently $T^{F^2=1}=E[p^d]$ and $T/(F^2-1)T$ identifies with $E[p^d]$ by multiplication by $p^{w-d}$. Apply this multiplication to the Frobenius value of the $q$-Kummer cocycle of $P_-$: if $qR=\bar P_-$, then $p^d(p^{w-d}R)=\bar P_-$. The computation of (3) at level $p^d$ gives exactly $-((n+a_\ell)/p^d)\bar P_-$. The unramified–singular Weil pairing agrees, since $e_q(X_0,T_0)=e_{p^d}(X_0,p^{w-d}T_0)$ for $X_0\in E[p^d]$, $T_0\in E[q]$. Thus (4) strengthens to $s+t\le d$ and (5), (6) remain true for all good inert $\ell$ and every $w>0$ under the same fixed large-$p$ assumptions.

The coefficient $k$ in (5) is unique modulo $q$ because the Kummer class $\eta$ of $P_-$ has order $q$ already over $H$ (inflation–restriction). Put $d_k=\min(w,v_p(k))$, including $d_k=w$ if $k=0$. In fact
$$
        v_p(\operatorname{ord}B_\ell)=a-d_k+s.
\tag{7}
$$
By R1225 the divisibility depth of the actual $U$, truncated at $a$, is $a-b$. It is at most $w$ by the moving bound, or simply by $(\sigma-1)U=\binom n2Y-\sigma W$. Therefore the order of $\xi$ is $p^{w-a+b}$, including the case $w=a$ and $U$ divisible beyond $a$. Its order is at least the order $p^s$ of the moving localization; $p^s\xi=k\eta$ has order $p^{w-d_k}$. This proves (7). In particular $s\le d_k$, as follows also by multiplying the relation by $p^{w-s}$. For $p\nmid a_\ell$ one has $s=t=0$ and $U\equiv kP_-\bmod qE(H)$ on the complete ring class field at every available division depth.

The order $p^s$ admits a separate readout by comparing reductions of the actual $D_2Y$ with $\bar P_-$ at *other* good primes. For fixed $p,\ell,w$ choose an inert rational observation prime $r\ne p,\ell$ with arithmetic Frobenius on $E[p^{w+1}]$ conjugate to $\operatorname{diag}(1,-1+p^w)$. Every such $r$ splits over $K_r$ in $H/K$: rational Frobenius is outside the index-two cyclic subgroup of the generalized dihedral group, hence squares to the identity. All reductions can therefore be taken in $\mathbf F_{r^2}$. On $Q\in E(\mathbf F_{r^2})$ use the actual finite Kummer evaluation
$$
 C_r(Q)=\frac{a_r}{q}F_r Q-\frac{r+1}{q}Q\quad\in E[q].
$$
As in (3) this is $q$-Kummer evaluated on $F_r^2$. Impose also that $C_r(\bar P_-)$ has order $q$, a positive-density additional condition by the Frobenius argument above. Since $\xi$ and $\eta$ have negative sign, both Frobenius values lie in the same cyclic negative line. Define the unique $\lambda_r\in\mathbf Z/q$ by
$$
 C_r(\bar U)=\lambda_r C_r(\bar P_-).
$$
This is independent of the prime chosen in $H$ above $r$, since $\sigma U\equiv U\bmod q$ and conjugation changes both classes by the same sign. The complete set of these observation ratios, *with equal relative densities*, is
$$
          \{\,z\in\mathbf Z/q:p^s z=k\,\}.
\tag{8}
$$
In particular its cardinality is exactly $\operatorname{ord}(\bar X)$. A discrepancy between two observed ratios proves $s>0$, and in that event (1) of the first-jet note implies $b>0$. This readout uses marked CM reductions and a fixed global generator rather than a choice of local division branch. The existence of a discrepancy for infinitely many $p$ remains open.

Here are the Galois details verifying both directions and the density in (8). Put $R=\mathbf Z/q$. Quadratic restriction identifies the two negative classes with classes over $\mathbf Q$ in the twist $T'=E[q]\otimes\chi_K$. On the Galois group of $L=K(E[p^{w+1}])$ the two cocycles are homomorphisms to $E[q]$. Restriction there detects every $R$-linear relation: over $K$ this follows by the central scalar $2I$ and inflation–restriction as above. Write the first class as $\eta$, the second as $\xi$. The order of $\xi$ modulo $R\eta$ is exactly $p^s$: its localization is transverse of order $p^s$, $R\eta$ is finite there, their intersection is zero, and $p^s\xi=k\eta$. Finite and transverse intersect trivially because the first is unramified and an inflated class of this totally ramified extension is detected by inertia. Since $\eta$ has order $q$, all row relations between the two classes are the multiples of $(-k,p^s)$.

View the image of the pair of translation homomorphisms as a space of two-by-two matrices over $R$, with columns the two translations. It is stable by left multiplication by $\mathrm{GL}_2(R)$, hence by all matrix units: use differences of transvections to obtain the off-diagonal units and products to obtain the diagonal ones. Thus the two rows independently range over one common submodule $L_0\subset R^2$. Its ordinary row annihilator is exactly the global relation submodule just computed. Double annihilation returns $L_0$, as is seen by putting any submodule of $R^2$ into elementary-divisor form over $R$. Therefore
$$
                 L_0=\{(u,v):p^s v=ku\}.
$$

Fix an actual rational Frobenius lift $g$ with the specified linear action $A$ in a chosen basis and nontrivial restriction to $K$. Its squared cocycle evaluations for the two twisted classes are $(1-A)$ times their $g$-evaluations. Modulo $q$ this keeps twice the negative row. Varying $g$ over all lifts adds every pair of rows from $L_0$ to this row, each equally often in the finite joint cocycle extension. The squared evaluation already belongs to $L_0$, since $g^2$ acts trivially on $T'$ and $p^s\xi=k\eta$. Thus the negative-row pairs $(u,v)$ range uniformly over precisely $L_0$. Given any $u\in R^\times$, the possible $v/u$ are exactly the $p^s$ solutions of $p^s z=k$, with equal multiplicities. A change of basis, or conjugating $g$ in the full finite extension, changes both Frobenius evaluations by the same isomorphism, preserving primitivity and the ratio. Chebotarev consequently gives equal relative densities $1/p^s$ under the two stated observation conditions, proving (8).
