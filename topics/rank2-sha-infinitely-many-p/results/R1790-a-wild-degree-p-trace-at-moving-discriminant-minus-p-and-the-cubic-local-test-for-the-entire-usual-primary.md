# R1790 — A wild degree-p trace at moving discriminant minus p and the cubic local test for the entire usual primary

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-a-wild-degree-p-trace-at-moving-discriminant-minus-p-and-the-cubic-local-test-for-the-entire-usual-primary.md)。以下保留全部证明正文。

# A wild degree-p trace at moving discriminant minus p and the cubic local test for the entire usual primary

Use $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $N=24300$ and one fixed rational cusp-normalized modular parametrization $\phi:X_0(N)\to E$. For all sufficiently large primes
$$
                    p\equiv7\bmod 8,\qquad p\equiv2\bmod3,\qquad
                    p\equiv\pm1\bmod5,                               \tag{1}
$$
put $F=\mathbf Q(\sqrt{-p})$. This progression family is infinite, for example it includes primes in the class of $71$ modulo $120$. Here $2,3,5$ split in $F$, so we use an ordinary ideal marking at $N$. The study prime itself ramifies in $F$ and $E$ has good supersingular reduction there.

Write $F[c]$ for the ring class field and $Y[c]$ for the actual point of conductor $c$ with the compatible marking. There is a unique degree-$p$ subfield $D/F$ of $F[p]$. Put
$$
         P=\operatorname{Tr}_{F[p]/D}Y[p],\qquad
         G=\operatorname{Gal}(D/F)=\langle\sigma\rangle,\qquad
         z=\sigma-1,\qquad
         L=\ker\big(\operatorname{Tr}:E(D)^\wedge_p
                                      \longrightarrow E(F)^\wedge_p\big).
$$
The point $P$ belongs to $L$ in the completion. Denote by $D_w$ the unique completion over $p$. Use the integral valuation $v_w(p)=2p$ and $t=-x/y$ at the origin of $E$. Then $[p+1]P$ is in the formal group at $w$ and
$$
 \boxed{\quad
     \dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)\ge3
        \quad\Longrightarrow\quad
        P\in z^2 L\quad\Longrightarrow\quad v_w(t([p+1]P))\ge5 .
       \quad}                                                       \tag{2}
$$
The valuation, when finite, is always odd and at least three. Thus **one nonzero cubic coefficient**, namely $t([p+1]P)\not\equiv0\bmod\mathfrak m_w^4$, proves $\Sha(E/\mathbf Q)[p^\infty]=0$ at this $p$. This is the original usual primary. The argument requires no rank or nonvanishing hypothesis on the moving quadratic twist. We do not prove that the cubic coefficient is nonzero infinitely often.

The same conclusions hold for any imaginary quadratic field of fundamental discriminant $-ps$, $p\nmid s$, in which $2,3,5$ split, provided $p\equiv2\bmod3$ and $p$ does not divide the class number. Here $p$ must be sufficiently large independently of $s$. In particular $s<p/(\log p)^3$ suffices for the class number condition for all sufficiently large $p$. With arbitrary class number we give the direct-factor version at the end.

## The field and the wild local point lattice

The class number of $F$ is $O(\sqrt{ps}\log(2ps))$, by Minkowski and summing the divisor bound for the number of ideals of each norm. Thus it is less than $p$ for all large $p$ throughout the indicated range, which includes $s=1$. First assume just that the class number is prime to $p$. The kernel from conductor $p$ to conductor one is
$$
           (\mathcal O_F/p\mathcal O_F)^\times/\mathbf F_p^\times
                              \simeq(\mathbf F_p,+).
$$
The units $\{\pm1\}$ have trivial image. This proves uniqueness of $D$, and local reciprocity gives total ramification of degree $p$ over the ramified quadratic completion $F_{\mathfrak p}$. Indeed the displayed kernel is supplied by the local units. Their first principal units still map onto it and the second principal units are killed, since $\mathfrak p^2=(p)$. The local conductor exponent is two, the only lower break is one and the different exponent over $F_{\mathfrak p}$ is $2(p-1)$. Conjugation acts by inversion on the cyclic group, so $D_w/\mathbf Q_p$ is totally ramified dihedral of degree $2p$.

The residue curve has $p+1$ points since $a_p(E)=0$. Its formal logarithm identifies $E(D_w)^\wedge_p$ with $\mathfrak m_w$, preserving every step of the valuation filtration. For detail, the formal $p$-series has all coefficients of degree less than $p^2$ divisible by $p$, by height two. Since $v_w(p)=2p<p^2-1$, for $u\in\mathfrak m_w$
$$
                     [p](u)/p\equiv u\bmod\mathfrak m_w^{v_w(u)+1}.
$$
Iterating gives the convergent logarithm $\lim_b p^{-b}[p^b](u)$ with this same leading term. Additivity follows by applying the formal group law before taking the limit. The identity on successive quotients gives bijectivity by completeness. All maps commute with Galois. The identical argument applies over $F_{\mathfrak p}$.

The trace of $\mathfrak m_w^j$ to $F_{\mathfrak p}$ is the ideal of exponent $\lfloor(j+2(p-1))/p\rfloor$. Indeed containment in the ideal of exponent $b$ is tested by multiplying by $\mathfrak p^{-b}$ and using the inverse different. In particular
$$
             \operatorname{Tr}\mathfrak m_w=\mathfrak p,\qquad
             \operatorname{Tr}\mathfrak m_w^2=\mathfrak p^2.          \tag{3}
$$
The first formula implies that the local point module modulo $p$ is free of rank two over $\mathbf F_p[G]$. Take two elements of $\mathfrak m_w$ whose traces form a $\mathbf Z_p$-basis of $\mathfrak p$. The map from two copies of the regular module to $\mathfrak m_w/p\mathfrak m_w$ is injective on the socle, since the norms of these elements remain independent by $\mathfrak p\cap p\mathfrak m_w=p\mathfrak p$. It is injective on the whole module by nilpotence of $z$, and the dimensions agree. In particular the invariant local point classes modulo $p$ come from $E(F_{\mathfrak p})/p$. This gives the ordinary local condition after descent, since $E(D_w)[p]=0$ and local restriction on $H^1(-,E[p])$ is injective.

## Auxiliary fields, norm equations and selection of primes

Take auxiliary rational primes $v$ inert in $F,K$ with $p\parallel v+1$, away from all levels and discriminants. Let $D_v/F$ be the degree-$p$ ring class subfield at $v$, and let $D_n$ be the compositum for a squarefree product $n$ of these primes, including $D_1=F$. The ring class description gives the product of all the degree-$p$ groups, including $G$ for $D D_n$. In particular the conductor-$v$ kernel has order $v+1$, and its whole prime-to-$p$ part is removed by the full trace to these fields. Each $v\mid n$ splits over $F$ in all the other factors, since its ideal is generated by a rational integer. The ramified prime $\mathfrak p$ also splits in every $D_n$ since its ideal class there has order dividing two.

Use the actual traces
$$
         R_n=\operatorname{Tr}_{F[n]/D_n}Y[n],\qquad
         U_n=\operatorname{Tr}_{F[pn]/DD_n}Y[pn] .
$$
Then $U_1=P$. In the completed point groups one has
$$
         N_v R_n=N_v U_n=0\quad(v\mid n),\qquad
                         N_p U_n=-R_n ,                            \tag{4}
$$
where $N_v,N_p$ sum over the corresponding degree-$p$ groups. Indeed at an inert prime every neighbor is downward and $a_v(E)=0$. At the ramified prime $p$ there is exactly one horizontal neighbor, given by the ideal $\mathfrak p$, and the other $p$ neighbors have the new conductor. This follows from the one invariant line in the free rank-one $\mathcal O_F/p\mathcal O_F$-module at the old conductor. The Hecke sum is zero, so removing the horizontal neighbor gives $-\operatorname{Fr}_{\mathfrak p}Y[n]$ before the remaining trace. Its action on $D_n$ is trivial as just noted. The same computations give (4) for compatible translates. Cusp torsion may be cleared once at the fixed level. The conductor-one Hilbert trace $R_1$ is torsion by Gross–Zagier and the analytic order two of $L(E,s)$, since $L'(E/F,1)=0$. This uses the classical split Heegner hypothesis at $N$. In particular $P$ has trace zero in the completion.

We explain the selection of auxiliary primes because $F$ in the case $s=1$ now lies in the division field. The image on $E[p]$ over $F$ contains the squares of the CM Cartan and an interchange of its two characters over $\overline{\mathbf F}_p$. Indeed for $s=1$, $F$ is the quadratic subfield of $\mathbf Q(\mu_p)$, so over $F$ the determinant is constrained to be a square. The full CM Cartan over $K$ at sufficiently large $p$ has surjective norm, allowing this condition also on the interchange coset. For a general $F$ the Cartan squares are still present by the at most quadratic restriction over $K$, and interchange is present because $F\ne K$. Thus the representation over $F$ is absolutely irreducible and contains a central scalar different from one. This is the same large-prime CM input as in [the rational residue calculation](../notes/2026-12-10-one-rational-mordell-weil-residue-for-all-the-study-primes-on-a-heegner-orbit.md). In particular there is no residual elliptic torsion in any abelian extension of $F$, as otherwise the whole irreducible two-dimensional representation would factor through an abelian group.

For any two nonzero global classes of opposite reflection signs in $H^1(F,E[p])$ one can choose a fresh auxiliary prime detecting both by finite localization. One can also test just one class. To see this, restrict to $F(E[p],\mu_{p^2})$. Restriction remains injective by the central scalar argument on the division field and the fact that the further cyclotomic kernel has trivial scalar conjugation. The simultaneous vector translations of independent classes fill the copies of $E[p]$ by absolute irreducibility and the matrix units. Opposite signs ensure independence. The residual division field together with $F$ has degree prime to $p$, so the cyclotomic degree-$p$ step above $\mu_p$ can be prescribed independently. Choose a rational Frobenius restricting to complex conjugation on the residual division field and with cyclotomic value $-1+p\bmod p^2$. It is inert in both $F,K$. Varying the lift by translations varies its square on the two classes through the corresponding opposite eigenlines of $E[p]$, since the square changes by one plus the conjugation action on translations. This gives both required nonzero evaluations at the prime of $F$, as $p$ is odd. Chebotarev in a finite normal closure realizes the choices, outside any prescribed finite set. This works for classes with singular conditions at previously chosen primes as well.

## A triangular array of actual derivatives

For generators $\tau_v$ and $\sigma$ use
$$
            D_1(g)=\sum_{i=0}^{p-1} i g^i,\qquad
            D_2(g)=\sum_{i=0}^{p-1}\binom i2 g^i,\qquad
            D(n)=\prod_{v\mid n} D_1(\tau_v).
$$
We use three rows of point classes modulo $p$.
$$
                 D(n)R_n,\qquad D_1(\sigma)D(n)U_n,\qquad
                                     D_2(\sigma)D(n)U_n .             \tag{5}
$$
Denote their Kummer descents to $F$, whenever invariant, by $b_{0,n},b_{1,n},b_{2,n}$ respectively. There is unique descent by inflation-restriction and the absence of residual torsion. The first row always descends. The second descends wherever the first row vanishes, by (4) and $(g-1)D_1(g)=p-N_g$. The third descends wherever both preceding rows vanish, since $(g-1)D_2(g)=N_g-D_1(g)\bmod p$. In these statements we use Kummer injectivity to pass from vanishing of a lower descended class to vanishing of the corresponding point class. Each inert direction gives invariance directly from (4).

The sign of a descended class is $(-1)^{1+j+\omega(n)}$ in row $j$, with $\omega(n)$ the number of auxiliary primes. Conjugation gives the negative of a translate on the original orbit, by the Heegner conjugation rule and the Fricke eigenvalue $-1$. The first derivatives change sign modulo $p$ under inversion. The second changes by a first derivative, which has vanished when the third row is used. Translates have no effect on invariant classes.

Every defined class is ordinary away from $n$. At $p$ use complete splitting of $D_n$ at $\mathfrak p$, (3) and the local descent proved above. At unramified good primes away from $p$ use restriction to inertia. At fixed bad places the local $H^1$ is zero for all sufficiently large $p$ since they split in $F$ and the fixed local point groups have no $p$-quotients, by local duality and the Euler characteristic.

Here is the local comparison needed at an added auxiliary prime $v$. Whenever $b_{j,n}$ and $b_{j,nv}$ are defined, the singular value of the latter is the finite value of the former up to an invertible map on the elliptic vector lines preserving the rational Frobenius eigenvalues. We give details so that the wild coordinate does not require invoking a tame formula at $p$. Work over the preceding field, which splits at $v$. Let $Z$ be the point in (5) at the larger conductor before applying $D_1(\tau_v)$. Then $N_vZ=0$. By conductor specialization at $v$,
$$
           \overline Z=\frac{v+1}{p}\operatorname{Fr}_v
                   \overline{W_{j,n}}
$$
up to a translate, where $W_{j,n}$ is the corresponding point of (5) at the preceding conductor. This is the inert neighbor specialization, as in [the mixed local comparison](../notes/2026-12-10-the-split-tame-heegner-trace-reads-the-original-inert-scalar-at-every-precision.md). Indeed reduction of each downward neighbor is Frobenius of the old marked point, with the old level including any $p$-isogeny away from $v$. More directly, at a good inert $v$ the source CM curve has supersingular reduction, every subgroup of order $v$ specializes to the unique local subgroup of rank $v$, and the marked quotient is Frobenius. The remaining trace over the conductor-$v$ factor contributes $(v+1)/p$. This calculation commutes with the old translations, including the wild ones. The lower point class is invariant modulo $p$, so a translate is harmless.

The $p$-part of $E(\mathbf F_{v^2})$ is $E[p]$ since $\operatorname{Fr}_v^2=-v$ and $p\parallel v+1$. The local finite Kummer value of the old point at squared Frobenius is $-(v+1)/p$ times its reduced $p$-component. The reduction of $D_1(\tau_v)Z$ has zero $p$-component, by the factor $\binom p2$. To descend its Kummer cocycle, the correction at a lift of $\tau_v$ is $Z$ because $(\tau_v-1)D_1(\tau_v)Z=p Z$. Thus on a tame inertia generator the singular value reduces to the negative of the $p$-component of $\overline Z$. Explicitly for a division point $B$ of $D_1(\tau_v)Z$ the corrected value is $\tau_v B-B-Z$. Inertia fixes the reduction of $B$, the displayed correction is a cocycle by $N_vZ=0$, and reduction is injective on $E[p]$. These calculations may be made with actual points clearing fixed cusp torsion. They prove the comparison.

In particular a nonzero negative finite value gives a positive singular class at the new prime. This is because the vector remains on the same Frobenius eigenline, while conjugation acts by inversion on the tame $p$-inertia quotient. That singular line pairs perfectly with the positive finite line by local Tate duality. Both finite sign lines are one-dimensional.

## Vanishing in the three rows

Suppose $d=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)\ge3$. Regard this group as a positive subspace over $F$. Each condition of vanishing at an auxiliary prime costs at most one dimension, since the positive finite line is one-dimensional.

Whenever a negative class in (5) is nonzero, there is a contradiction provided that its support has size less than $d$ and the same row is defined after adding a fresh prime. Indeed choose a nonzero positive old class vanishing at its support. Choose the new prime detecting it and the negative class simultaneously. The new singular class pairs nontrivially there with this positive old class, and at the old support the latter is zero. Everywhere else the classes are finite. This contradicts global reciprocity. A nonzero positive class gives a nonzero negative class one step farther along the row by choosing a fresh prime detecting it.

Apply this first to $b_{0,n}$ with two auxiliary primes. It is negative and admits one more prime. The positive test class remains available even after the two old conditions, since $d\ge3$. Thus these two-prime classes all vanish. A one-prime class in this row is positive and would give a nonzero two-prime class, so also vanishes. At empty support we already have the zero Hilbert trace.

Consequently $b_{1,n}$ exists through two auxiliary primes. At one prime it is negative, so testing at a fresh second prime proves vanishing at every one-prime support. The empty support is positive, and the same comparison proves $b_{1,1}=0$. Now $b_{2,n}$ exists at empty support and every one-prime support. At empty support it is negative. The test at a single fresh prime gives $b_{2,1}=0$.

## The local order

The two vanishings at empty support mean that $D_1(\sigma)P$ and $D_2(\sigma)P$ belong to $p E(D)^\wedge_p$. For a trace-zero point these are exactly the tests for $P\in z^2L$. Indeed $(\sigma-1)D_1(\sigma)P=pP$ and the divided point is still trace zero. After the first division the second-moment test becomes the first-moment test of the quotient by $(\sigma-1)D_2(\sigma)=N_p-D_1(\sigma)\bmod p$. This proves the first implication of (2).

By (3) trace induces an isomorphism $\mathfrak m_w/\mathfrak m_w^2\to\mathfrak p/\mathfrak p^2$. Thus every local trace-zero logarithm is in $\mathfrak m_w^2$. Since $\sigma$ is wild, $\sigma-1$ raises the valuation by at least one there and on every subsequent filtration step. Hence $z^2L$ has local logarithms of order at least four. Every reflection acts by $-1$ on $\mathfrak m_w/\mathfrak m_w^2$ by tame inertia of order two, whereas a rotation acts trivially. As $P$ goes to the negative of a translate up to torsion, the first nonzero logarithmic term of $P$ must have odd order. This raises the bound four to five, and the general trace-zero bound two to three. Multiplication by $p+1$ clears the residue group without changing the formal valuation, and the formal logarithm preserves the leading term. This proves (2). Since $E$ has rank two and no $p$-torsion, the Kummer exact sequence finishes the asserted usual-primary consequence.

## Arbitrary class number when the wild inertia splits off

Allow arbitrary class number in the discriminant $-ps$ statement. Suppose the order-$p$ inertia subgroup in $\operatorname{Gal}(F[p]/F)$ maps isomorphically onto a degree-$p$ quotient. Use any such quotient $D/F$ and the full trace to it. Then all assertions of (2) hold for this choice.

Here is how to arrange the auxiliary quotients and keep the full localization freedom. Choose ideals $\mathfrak a_i$ representing a basis of $\operatorname{Cl}(F)[p]$, with $\mathfrak a_i^p=(\alpha_i)$. At each auxiliary $v$ require the reductions of all $\alpha_i$ to be $p$-th powers at the prime of $F$ over $v$, avoiding their supports. Then the degree-$p$ inertia at $v$ splits off the ring class group. Indeed for an extension of finite abelian groups with kernel the conductor group $B$ and quotient $\operatorname{Cl}(F)$, the intersection $B\cap p\operatorname{Pic}(\mathcal O_v)$ modulo $pB$ is the image of the connecting map from $\operatorname{Cl}(F)[p]$ to $B/pB$. This map sends the chosen basis precisely to the residue classes of $\alpha_i$ up to inversion. Its vanishing allows extension of a nonzero mod-$p$ character of $B$ to the whole group. Choose $D_v$ accordingly. The different chosen degree-$p$ fields, including $D$, have product Galois group by their separate inertia groups.

For the additional residue conditions require rational Frobenius to agree with complex conjugation on $F(E[p],\{\alpha_i^{1/p}\}_i)$ including conjugate radicals. Its square acts trivially, so the required power residues follow. This is compatible with $-1+p\bmod p^2$ on roots of unity and arbitrary residual elliptic translations. Indeed over $F(E[p])$ the radicals, higher cyclotomic step and vector translations carry scalar conjugation by $u^2,1,u$, respectively, with $u$ a scalar in the Cartan squares and these three weights distinct for large $p$. Thus the elementary abelian images separate. One can first enforce the cyclotomic prescription and then vary translations as before. The resulting primes give both required local evaluations.

The ramified prime $\mathfrak p$ still splits in every $D_n$ and each inert prime still splits in the other factors. The full trace computation (4) is unchanged. In conductor specialization the kernel of projection to the product of chosen degree-$p$ quotients maps onto the preceding kernel, because the new inertia surjects onto its designated quotient. Its fibers have order $(v+1)/p$ regardless of the class number. Thus no class number factor has entered the local comparison. The rest of the argument applies verbatim.