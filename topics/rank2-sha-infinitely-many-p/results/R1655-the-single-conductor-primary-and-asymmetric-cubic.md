# R1655 — The single-conductor finite group and the asymmetric cubic

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-full-finite-group-of-the-single-trace-kernel-at-order-two-and-the-vanishing-test-for-its-asymmetric-cubic.md)。以下保留全部证明正文。

# The full finite group of the single trace kernel at order two, and the vanishing test for its asymmetric cubic

Keep $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-11})$, $S=\operatorname{Sel}_p(E/\mathbf Q)$, and suppose $\Sha(E/\mathbf Q)[p]\ne0$. The rational one-prime Heegner residue then vanishes for every admissible prime at the study prime $p$. Let $i$ be an initial prime as in [the index preservation theorem](../notes/2026-12-10-the-top-cyclic-digit-and-simultaneous-index-preservation-on-mixed-heegner-conductors.md). Write $D_i/F$ for the degree-$p$ field, $H_i$ for the kernel of trace on the restriction of scalars, $z=\sigma_i-1$, $\mathcal O=\mathbf Z_p[\zeta_p]$, and $d=\dim S$. The initial point $R_i$ is nontorsion of finite even order $b$, and we assume $2\le b\le p-3$. The hypothesis holds for all retained shifted pairs under the stated nonvanishing of the residual group. Let $x_i$ be the positive $z$-Kummer class of $R_i/z^b$, whose restriction over $D_i$ is the ordinary Kummer class of $pR_i/z^{b+1}$ on $E$. It belongs to $S^i=\ker L_i$ and is nonzero.

The full usual $p$-primary group of $H_i/F$ is finite. It has exactly $d-2$ elementary divisors as an $\mathcal O$-module; each has **even** length at most $b$. The completed Mordell–Weil lattice has rank one over $\mathcal O$. In particular
$$
               b=2\quad\Longrightarrow\quad
          \Sha(H_i/F)[p^\infty]\simeq(\mathcal O/(z^2))^{d-2}.       \tag{1}
$$
The residual elements lifting to $\operatorname{Sel}_{z^{b+1}}(H_i/F)$ form exactly the line $\mathbf F_p x_i$. The argument uses the finite condition at the initial ramified prime and the genuine higher isogeny pairing; no rational trivialization of a local coboundary there is needed.

There is an additional test at $b=2$. Take a new prime $j$ for which the two rational rows are independent on the rational Mordell–Weil group, the fixed negative twist generator is primitive, $D_j$ splits at the fixed old and study places, and $L_j(x_i)\ne0$. Write $b_i^{ij}$ for the $\chi_i$ component of the mixed first Bockstein and $x_{21}^{ij}$ for the **actual** class descended from $D_2^{(i)}D_1^{(j)}$. Then
$$
                     x_{21}^{ij}=0\quad\Longleftrightarrow\quad
                     b_i^{ij}=0\text{ on }\ker L_i\cap\ker L_j.     \tag{2}
$$
The forward implication uses the first two digits of an integral local pairing. The reverse uses [the three-prime reciprocity formula](../notes/2026-12-10-the-three-prime-kolyvagin-class-from-the-mixed-bockstein-and-a-finite-localization.md). In particular, (2) concerns the cubic with the repeated **initial** index, irrespective of the as-yet unprescribed component for $\chi_j$.

## A cocycle with exactly two nonzero coefficient layers available at the new place

Use the prime-to-$p$ trace $U=U_{ij}\in H_i(D_j)$ of the two-prime point. Both cyclic norms are zero. The signed one-prime residues vanish, so the two-prime derivative is zero in global cohomology: its negative class is finite and has zero localization at a prime where the rank-one twist generator is primitive. Hence $D_1^{(i)}D_1^{(j)}U=0$ in $E(D_iD_j)/p$. This step does not require independence of the two positive rows. On the old norm-zero lattice $D_1^{(i)}=p/z$ and the intersection with $p$ times the full Mordell–Weil lattice is $p$ times the norm-zero lattice. Consequently $C=D_1^{(j)}U/z$ is integral there.

Take any $t\in S^i$ independent of $x_i$, and suppose $t$ lifts to a global finite class of $H_i[z^n]$ for $n=b+1$. The single switched residual negative group is zero. Conjugation averaging allows the lift to be taken in the eigenspace projecting to the prescribed positive class. Its projection to order two has second cochain $Y_i(t)$ with $dY_i(t)=-\chi_i\cup t$. Choose a new Chebotarev prime with
$$
            L_j(t)=0,\qquad L_j(x_i)\ne0,\qquad
                  Y_i(t)(\operatorname{Fr}_{F,j})\ne0 .             \tag{3}
$$
Here the second coordinate is at a split place of $D_i/F$, so after $t$ vanishes its value is an unambiguous finite value in $V$. Its sign on the elliptic coordinate is negative. The prime is inert in both imaginary fields, has $p\parallel\ell_j+1$, has primitive negative $T$-row, and splits the new ring class extension at the fixed places. These conditions follow by precisely the translation and $[\chi_i,t]$ commutator in [the governing cochain proof](../notes/2026-12-10-prescribing-the-absolute-and-relative-first-bocksteins-on-the-mixed-heegner-conductors.md). Independent positive translations first give the two prescribed $L_j$ values. A translation supported only on $\chi_i$ commuted with a translation on $t$ changes the second value in the negative Frobenius line without changing these finite rows, or the negative-twist row. We impose no extra independence between the rows on the rational Mordell–Weil group in this choice.

The class of the $z^n$-Kummer cocycle of $C$ descends to a global class $Z$. In division-point notation take $z^n Y=C$ and use $gY-Y-\phi(g)$, where $\phi$ is inflated from $\operatorname{Gal}(D_j/F)$ and
$$
                          \phi(\sigma_j)=pU/z^{n+1}.
$$
This is integral since $n+1=b+2\le p-1$, and $N_jU=0$ verifies the cyclic cocycle relation. Its multiple by $z^n$ is the required coboundary of $C$. As usual one may perform this calculation in the completed Mordell–Weil lattice, reducing its integral identities at the finite torsion level. Away from $j$, $Z$ satisfies the finite local Kummer condition, by splitting at the initial and old places and unramified good reduction elsewhere. At $p$ the new field is split.

At $j$ the old ring class field splits; $H_i$ is the sum-zero product. The $p$-primary reduction group over $D_{j,w}$ has cyclic module $(\mathcal O/p)^2$, since the ramification is total and $E(\mathbf F_{\ell_j^2})$ has exponent $\ell_j+1$. In this group $zC=D_1^{(j)}U$ is zero by the scalar sum $p(p-1)/2$. Thus the reduction of $C$ has order at least $p-2$ in the old uniformizer filtration and is divisible by $z^n$. Choose the local division point over $D_{j,w}$. Inertia is trivial on its reduction. The inertia value $s$ of $Z$ is therefore the reduction of $-pU/z^{n+1}$. It lies in $H_i[z^2]$ and
$$
                       zs\in H_i[z]=V
$$
is a nonzero value in the positive Frobenius line. Indeed the integral operator $p/z^n=p/z^{b+1}$ applied to the lower trace is the ordinary Kummer numerator of $x_i$. The true reduction of $U$ is $g_j\operatorname{Fr}_{\ell_j}R_i$, and $\operatorname{Fr}_{F,j}-1=[-pg_j]$ on the good elliptic reduction. Consequently $zs=\operatorname{Fr}_{\ell_j} x_i(\operatorname{Fr}_{F,j})$, nonzero by (3). Applying $z$ once more gives zero in the residue $p$-primary group. The two adjacent layers and their relative orientations are retained here.

Use the perfect isogeny Weil pairing on $H_i[z^n]$ over $F$, identifying the dual trace quotient with the trace kernel by the cyclic difference as in the governing cochain calculation. It preserves finite local annihilators. The adjoint of $z$ is $\bar z=\sigma_i^{-1}-1=-\sigma_i^{-1}z$, and the resulting bottom-to-quotient pairing is a nonzero multiple of the elliptic Weil pairing, by absolute irreducibility of $V$ over $F$. At $j$ the finite lift of $t$ is unramified. Write its Frobenius value as $\bar z v$, using $L_j(t)=0$. The top coordinate of $v$ is a unit multiple of the negative nonzero value $Y_i(t)(\operatorname{Fr}_{F,j})$, by projection to the two-step representation. All torsion modules in this local computation are unramified and trivial over $F_j$, since $D_i$ splits there and $n\le p-1$. The local cup invariant pairs the inertia value with this Frobenius value, up to an invertible tame normalization. Moving the adjoint across gives the pairing of $zs$ with $v$. The positive and negative lines of elliptic $V$ pair perfectly under $e$, so the invariant is nonzero. But the two classes are global, and at every other place both are finite. Reciprocity gives a contradiction. This proves the asserted upper bound on the liftable residual subspace. The actual primitive point gives its entire line through every level.

## Finite elementary divisors and conjugation

There is no rational $z$-torsion. The $z^n$-Selmer group therefore identifies with the $z^n$-torsion of the full Selmer group. The sole indefinitely liftable residual line is supplied by the true point. Thus the Mordell–Weil rank and the Selmer corank are both one over $\mathcal O$, and the usual group is finite. Its $z$-kernel has dimension $d-2$, because the residual group $S^i$ has dimension $d-1$. No finite cyclic summand can have length $b+1$ or more, since it would give a second independent residual vector lifting to that level. All of the finite $z$-kernel is positive under conjugation.

The map $\sigma_i-\sigma_i^{-1}$ induces an isomorphism from the dual trace quotient to the trace kernel on $p$-completions: $\sigma_i-1$ induces the split-coordinate isomorphism, and $1+\sigma_i^{-1}$ is a cyclic unit. The skew map negates under conjugation. By functoriality and nondegeneracy of the Cassels–Tate pairing on the finite groups, the positive and negative parts of the full finite group accordingly have the same order. Each cyclic summand of length $e$ contributes alternating signs starting with a positive bottom grade, using the exactly skew uniformizer. More intrinsically, the $r$th ascending kernel grade embeds in the positive bottom via multiplication by this uniformizer to the power $r-1$; its sign is $(-1)^{r-1}$ and its dimension counts the summands of length at least $r$. The logarithmic excess of the positive part over the negative part thus counts exactly the summands of odd length. It is zero. This proves (1) and the general elementary-divisor claim.

## The asymmetric cubic

Use $b=2$ and a prime $j$ with the additional hypotheses of (2). If $b_i^{ij}=0$, apply the three-prime formula with arbitrary further $k$:
$$
                        0=-t_k L_k(x_{21}^{ij}).
$$
If the global class $x_{21}^{ij}$ were nonzero we could prescribe a nonzero value on it and a nonzero value on the independent negative class $u_{ij}$ at the same $k$, retaining the primitive $T$-row. The singular support of $u_{ij}$ makes it independent of $T$. This proves one direction.

For the other direction suppose $x_{21}^{ij}=0$ while $b_i^{ij}$ is nonzero. Choose $t\in\ker L_i\cap\ker L_j$ with $b_i^{ij}(t)\ne0$. Every $t\in S^i$ has a finite two-step lift because the switched negative group at the initial prime alone is zero. At the fixed $j$ its second coordinate $Y_i(t)(\operatorname{Fr}_{F,j})$ is nonzero by the absolute single-prime expression for $b_i^{ij}$.

Now $C'=D_1^{(j)}U/z^2$ is integral. Indeed the $z$-Kummer class of $D_1^{(j)}U/z$ over $D_j$ restricts over $D_iD_j$ to the ordinary Kummer class of $pD_1^{(j)}U/z^2$. It equals minus the restriction of $x_{21}^{ij}$, by $zD_2^{(i)}=-\sigma_iD_1^{(i)}+\binom p2$ and integral first division. Restriction is injective on the residual group, since there is no invariant residual torsion over $D_iD_j$. Thus this Kummer class is zero, proving the second division. Descend the $z^2$-Kummer class of $C'$ using $\phi(\sigma_j)=pU/z^4$. At $j$ the reduction of $C'$ is killed by $z^2$ so is $z^2$-divisible locally for $p>5$. Its singular value $s$ again has $zs=\operatorname{Fr}_{\ell_j}x_i(\operatorname{Fr}_{F,j})\ne0$. The finite second-level lift of the chosen $t$ has zero first value and nonzero opposite-sign second value. The identical local pairing gives a contradiction, completing (2). This comparison uses a global dual lift rather than equating two representatives of the zero local cohomology class at $i$.

## 补证：Exact first integral mixed coefficient

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-exact-first-integral-mixed-coefficient-detected-from-a-single-trace-kernel.md)。以下保留全部证明正文。

# The exact first integral mixed coefficient detected from a single trace kernel

Use $F=\mathbf Q(\sqrt{-11})$, $E:y^2=x^3+225$, and a single admissible initial prime $i$ satisfying the hypotheses of [the strict decrease theorem](../notes/2026-12-10-strict-decrease-in-the-order-on-many-mixed-conductors-from-a-higher-elementary-divisor-of-the-single-trace-kernel.md). Write $b$ for the order of its nontorsion true trace, $e$ for the largest finite elementary-divisor length of the single trace kernel $H_i/F$, and $x_i$ for its genuine primitive-point residual class. Thus $2\le e\le b\le p-3$ and $e,b$ are even. Use the exactly skew parameters $w_i=\sigma_i-\sigma_i^{-1}$ and $w_j=\sigma_j-\sigma_j^{-1}$. For an auxiliary $j$ with $p\parallel\ell_j+1$, nonzero $T$-row, and $L_j(x_i)\ne0$, put
$$
     d_j=\operatorname{ord}_{w_i}
           \bigl((p/w_j)U_{ij}\bigr)\quad\text{in }
                            H_i(D_j)\otimes\mathbf Z_p .
$$
Here $U_{ij}$ is the centered full two-prime trace, of geometric sign negative, and $p/w_j$ is integral on the $j$-norm-zero lattice. Its ratio to $D_1^{(j)}=p/(\sigma_j-1)$ is a cyclic unit, so this order is also the order in the strict decrease theorem. Take the value $+\infty$ for zero.

Then the exact minimum of these actual orders, over the new primes, is
$$
                            \min_j d_j=b+1-e.                        \tag{1}
$$
It is attained by every prime in the positive-density Chebotarev prescription used for the highest finite elementary divisor in the strict decrease theorem. In particular, in the extreme case $e=2$ its value is $b-1$. The primitive residual class at any minimizing prime $j$ is positive, independent of $x_i$, and lifts through the full terminal finite length $e$. If $y_i(j)$ denotes the finite coefficient of the single-prime two-step lift on the strict space at $j$, this residual class is killed by **both** $L_j$ and $y_i(j)$.

To prove the lower bound, it suffices to consider finite $d=d_j<b$. The point $C=(p/w_j)U_{ij}/w_i^d$ is integral and primitive at $w_i$. Its Kummer class at $w_i$ over $D_j$ is nonzero. For each $1\le n\le b-d$ its $w_i^n$-Kummer class descends to $F$ by the correcting cocycle with generator value
$$
                (1+\sigma_j^{-1})^{-1}pU_{ij}/w_i^{n+d}.
$$
This follows directly by applying $\sigma_j-1$ to $C$; the inverse of $1+\sigma_j^{-1}$ is integral on the point lattice for odd $p$. The correcting cocycle sums to zero and is integral for these values of $n$. Its projection to the first level has the same nonzero residual class $\eta_j$ by the choice of compatible division points, independently of $n$. The projection over $D_j$ is the ordinary $w_i$-Kummer class of $C$.

At $j$ reduction of $(p/w_j)U_{ij}$ vanishes: $D_1^{(j)}U_{ij}$ reduces to $p(p-1)/2$ times the residue point and the latter has exponent dividing $p$. Thus the reduction of $C$ is killed by $w_i^d$ and locally $w_i^n$-divisible over $D_j$, since $n+d\le p-1$. Its descended class at this place is transverse. The singular value is the corrected reduction of $-pU_{ij}/w_i^{n+d}$, with an additional factor $1/2$ from the $j$-cyclic unit on reduction. By the complete neighbor formula this is zero whenever $n+d\le b$, since $pR_i/w_i^{n+d}$ is then $p$ times an integral lower point. Thus all these local classes are zero. At all other places they are finite by the integral descent of the strict decrease theorem. The nonzero $\eta_j$ therefore belongs to the single switched residual space; its negative sign space is zero. Since $C$ has geometric sign $(-1)^d$ and its $w_i$-Kummer reverses sign, $d$ is odd. To check the descended sign one may restrict to $D_j$: the restriction on residual $V$-cohomology is injective since $E(D_j)[p]=0$.

As $\eta_j$ is locally zero at $j$ and $L_j(x_i)\ne0$, it is independent of $x_i$. Its lift at $n=b-d$ implies $b-d\le e$, the largest length of any finite summand (the actual rank-one point supplies the unique infinitely liftable line). Combining odd $d$ with even $e,b$ yields $d\ge b+1-e$. On the other hand the direct $e$-level pairing in the strict decrease proof, before introducing the product of exceptional slopes, shows $d_j\le b+1-e$ at its prescribed primes. This proves (1). For equality the constructed lift is at $n=e-1$. The projection of the level-$e$ Selmer group to the residual group is the same as the projection at $e-1$, since every finite summand has even length. Thus $\eta_j$ lifts to length $e$.

We give the second vanishing at a minimizing prime, because it concerns the actual cochain at the new place. Use the same descended cocycle $Z$ for $n=2$ even when $2+d=b+1$. It is integral and at all places other than $j$ it is finite. At $j$ its restriction to $D_j$ vanishes, so it is transverse. Its residual class $\eta_j$ is zero locally at $j$. Take a global finite two-step lift $Z_0$ of $\eta_j$ (it exists as just proved). Choose the conjugation eigenspace projecting to the positive residual class. The descent $Z$ can also be projected to that eigenspace, preserving its transversality and the residual class. The difference $Z-Z_0$ comes from a global bottom $V$-class $\delta$ of negative elliptic sign, by the cohomology sequence. At each $v\ne j$ this class is locally finite for the single switched structure. Indeed an element of $H^1(F_v,H_i[w_i])$ whose inclusion at the second level is locally Kummer has zero image in $H^1(F_v,H_i)$, hence was Kummer at the first level. This says transverse at $i$, ordinary finite elsewhere. At $j$ the old split representation is trivial so that the inclusion of the bottom is injective on cohomology and preserves the finite and transverse decompositions.

Let $u_{ij}$ be the negative class transverse at $i,j$ with normalized singular coordinates $+1,-1$. Its existence uses only the primitive $T$-rows, independent of the positive Mordell–Weil rows. Subtract the multiple of $u_{ij}$ whose singular coordinate at $j$ matches that of $\delta$. The result is a negative class with the single switched local conditions at $i$ and finite at $j$, hence zero. Thus $\delta$ is purely transverse at $j$. Both $Z$ and the bottom difference are transverse at $j$, while $Z_0$ is finite there; consequently $Z_0$ is zero locally there. Its first coefficient is $L_j(\eta_j)=0$ and its second finite coefficient is $y_i(j)(\eta_j)=0$, as required. No equality between arbitrary representatives of the zero local class at the initial ramified place has been used.