# R1656 — One determinant for the three-prime classes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-one-determinant-for-the-three-prime-heegner-classes-and-the-top-divisors-of-the-single-prime-quotients.md)。以下保留全部证明正文。

# One normalized determinant for all the three-prime Heegner classes and the top elementary divisors of the single-prime quotients

Let $F=\mathbf Q(\sqrt{-11})$, $E:y^2=x^3+225$, $V=E[p]$, and $S=\operatorname{Sel}_p(E/\mathbf Q)$. Suppose $p$ is sufficiently large, $\dim_{\mathbf F_p}S=4$, and the two fixed rational points span the rational Mordell–Weil group at $p$. In particular the ordinary rational one-prime Heegner residues vanish. Keep the fixed primitive generator $T$ of the negative-twist Mordell–Weil line over $F$. Use auxiliary rational primes $i$ inert in $F$ and in the CM field, with $p\parallel\ell_i+1$, finite row $L_i$ nonzero on the rational points, and primitive negative row $T_i$. The degree-$p$ ring class fields are unramified at the study prime. In freely choosing additional primes we can require them split at all the fixed places. Call a pair eligible if its two finite rows are independent on the two-dimensional rational point space. For a triple in the determinant formula below all three pairs are eligible. The three finite rows may be dependent on $S$.

At each prime choose a place with rational residual Frobenius equal to the fixed reflection $c$ on $V$. Choose $v_+\ne0$ in its positive line. Write the finite evaluation of a positive class as $L_i(x)v_+$ on arithmetic Frobenius over $F$. A choice of generator of the cyclic ramified group determines a transverse class with inertia value $v_+$. Normalize this generator by requiring that the local invariant of the cup product of the finite class of $T$ with this transverse class, under the elliptic Weil pairing, is one. This is possible since the value of $T$ is nonzero in the opposite elliptic line. Use this very generator in all cyclic differences and Kolyvagin derivatives at this prime. Finally choose a volume on $S^\vee$ and write $\star(a,b,c)$ for the vector with $d(\star(a,b,c))=\det(a,b,c,d)$.

For a fixed prime $i$, let $Y_i(x)$ be the single-prime two-step Selmer cochain associated to $x\in S^i=\ker L_i$ in [the absolute Bockstein formula](../notes/2026-12-10-prescribing-the-absolute-and-relative-first-bocksteins-on-the-mixed-heegner-conductors.md). At an eligible $j$, on $\ker(L_i,L_j)$ let $y_i(j)$ be its finite value divided by the finite value of $T$. Its negative is the true obstruction coefficient $b_i^{ij}$. A linear extension of $y_i(j)$ to $S$ suffices throughout. Any two extensions differ by a combination of $L_i,L_j$. Let $u_{ij}$ be the unique negative switched class with singular coordinates $+1$ at $i$ and $-1$ at $j$ in the normalization by $T$. Put
$$
                 t_k^{ij}=u_{ij}(\operatorname{Fr}_{F,k})/
                                     T(\operatorname{Fr}_{F,k}).
$$
The numerator and denominator here are in the same one-dimensional elliptic line. Let $A_i(j)$ be the actual class from $D_2^{(i)}D_1^{(j)}$ and $X_{ijk}$ the actual class from $D_1^{(i)}D_1^{(j)}D_1^{(k)}$, with all the prime-to-$p$ traces and old markings of [the three-prime calculation](../notes/2026-12-10-the-three-prime-kolyvagin-class-from-the-mixed-bockstein-and-a-finite-localization.md).

There is a **single scalar** $c_p\in\mathbf F_p$, independent of all the auxiliary primes, such that
$$
 A_i(j)=c_p\star(L_i,L_j,y_i(j)),\qquad
 X_{ijk}=-c_p t_k^{ij}\star(L_i,L_j,L_k).                           \tag{1}
$$
The first equality holds for every eligible pair, including zero absolute obstruction. The second holds for every indicated triple, including $t_k^{ij}=0$ and triples of dependent finite rows. If there exists an initial admissible prime whose true trace has uniformizer order two as in [the single-prime calculation](../notes/2026-12-10-the-full-finite-group-of-the-single-trace-kernel-at-order-two-and-the-vanishing-test-for-its-asymmetric-cubic.md), then $c_p\ne0$.

There is a consequence at a different prime $i$ with nonzero trace $R_i$ of even order $2\le b_i\le p-3$. Let $H_i$ be its trace kernel and $\mathcal O=\mathbf Z_p[\zeta_p]$, with uniformizer $z_i=\sigma_i-1$. When $c_p\ne0$, its entire finite group over $F$ has the exact form
$$
            \Sha(H_i/F)[p^\infty]\simeq(\mathcal O/z_i^{b_i})^2.     \tag{2}
$$
In particular a single order-two trace makes this formula apply also to orders larger than two. It leaves open whether the original rational Tate–Shafarevich group has a nonzero divisible part.

## Reciprocity of the negative rows and exchange of auxiliary primes

The symmetric local Tate cup pairing on classes with coefficients in $V$ uses the alternating elliptic Weil pairing. Evaluate the global pairing of $u_{ij}$ and $u_{ik}$. At $i$ both are transverse for the same ramified local extension, so the contribution is zero. At the remaining two ramified places the contributions are $-t_j^{ik}$ and $-t_k^{ij}$. At every other place the classes are finite and the finite conditions are isotropic. Consequently
$$
                           t_j^{ik}=-t_k^{ij}.                        \tag{3}
$$
Also $u_{ji}=-u_{ij}$ by uniqueness. The normalization of the cyclic generator makes the $t_k$ in the three-prime formula exactly this $t_k^{ij}$.

For permuting the primes it suffices that any initial field be unramified at $p$. At a prime above $p$ the old trace kernel for an unramified cyclic extension has good reduction, by the étale local splitting into a sum-zero product. For a good abelian scheme, a division torsor of an integral point by the uniformizer is finite flat. The division-point descent used in the three-prime formula is effective also on this integral torsor over a new unramified extension: its twisting cochain $\phi$ consists of integral sections, its coboundary identity gives the descent isomorphisms, and the unramified extension of integer rings is finite étale. For a point given in the completed Mordell–Weil lattice one makes this construction at the finite torsion level, or uses the functorial local Kummer map at that level. The descended flat class satisfies the usual local Kummer condition since the first flat cohomology of the good abelian scheme over the integer ring vanishes by Lang's theorem and smooth lifting. At the fixed bad primes the residual local group is acyclic for all sufficiently large $p$, and the filtration with factors $V$ gives the same conclusion at the required finite uniformizer levels. Distinct auxiliary primes split in one another's ring class extensions because their prime ideals in $F$ have rational generators. These observations allow all the indicated permutations of a triple with the same global classes and same cyclic generators.

For a fixed eligible pair, the original two-prime cubic identities put $A_i(j)$ in the common kernel of $L_i,L_j,y_i(j)$. If $y_i(j)$ restricts to zero on the two-dimensional strict space, the three-prime formula gives $t_k^{ij}L_k(A_i(j))=0$ for every further prime $k$. A nonzero positive class and the negative class $u_{ij}$ can be given nonzero finite localizations simultaneously, also keeping $T$ nonzero, by their independent translation coordinates. Hence in this case $A_i(j)=0$. Otherwise define a scalar $c_{ij}$ by
$$
                         A_i(j)=c_{ij}\star(L_i,L_j,y_i(j)).
$$

Suppose first the four forms $L_i,L_j,y_i(j),L_k$ are independent. The first three finite row conditions on $X_{ijk}$ give a scalar $d_{ijk}$ with $X_{ijk}=d_{ijk}\star(L_i,L_j,L_k)$. The three-prime formula reads
$$
                        y_i(j)(X_{ijk})=t_k^{ij}L_k(A_i(j)).
$$
Exchanging the last two entries in the determinant gives $d_{ijk}=-t_k^{ij}c_{ij}$. If the same independence holds with $j,k$ exchanged and $t_k^{ij}\ne0$, applying this computation with their roles exchanged and using (3) gives $c_{ij}=c_{ik}$.

For any two $j,j'$ at which $c_{ij},c_{ij'}$ are defined, a single fresh $k$ joins both comparisons. Choose $L_k$ independent on the two rational points from each of the at most three old rows and outside the two three-dimensional spans $\langle L_i,L_j,y_i(j)\rangle$ and $\langle L_i,L_{j'},y_i(j')\rangle$. These are finitely many proper linear exclusions, with count bounded absolutely and $p$ large. Require nonzero values on $T,u_{ij},u_{ij'}$; their singular supports give independence when the two primes are distinct. Finally choose the single-anchor cochain value $y_i(k)$ on $\ker(L_i,L_k)$, avoiding the two proper lines that make one of the determinants with $L_j$ or $L_{j'}$ zero. This last choice can be made independently of all the degree-one conditions by the commutator of the $\chi_i$ translation and a positive-class translation in the absolute Bockstein proof. Thus the common scalar $c_i$ is well-defined. There is at least one nonzero restricted $y_i(k)$ for every $i$ by the same construction, independently of whether its real cubic point vanishes.

Take now an eligible pair $i,j$ and a $k$ with $L_i,L_j,L_k$ independent, $t_k^{ij}\ne0$, and both $y_i(k),y_j(k)$ independent of the three finite rows. The two absolute cochain evaluations are freely adjustable by separate character commutators. Apply the determinant calculation using $(i,k)$ and $(j,k)$ as the old pairs. Equations (3), $u_{ji}=-u_{ij}$, and the common normalization of the three derivatives show that interchanging $i,j$ changes both $t_k^{ij}$ and the determinant vector by a sign. Hence $c_i=c_j$. For two ineligible anchors choose an intermediate auxiliary prime with rational row independent from each, proving independence of the anchor without any pairwise restriction. This proves the first formula of (1). A single order-two anchor gives a nonzero scalar by taking $L_j(x_i)\ne0$ and $y_i(j)|_{\ker(L_i,L_j)}\ne0$ and using the exact asymmetric cubic test.

## Triples including a degenerate absolute coefficient

For a triple of independent rows the preceding computation establishes the second formula of (1) if some permutation $(a,b,c)$ has $\det(L_a,L_b,y_a(b),L_c)\ne0$. There is an independent fourth-prime relation when all the tested determinants vanish.

For four auxiliary primes let $\kappa_{ijkh}$ be the ordinary descent of the complete product of their four first Kolyvagin derivatives on the four-prime point. Every one-coordinate cyclic norm is zero and $(\sigma_v-1)D_1^{(v)}=p-N_v$, so the reduction modulo $p$ is invariant and ordinary Kummer descent is unique. At places away from the four primes its usual finite condition follows from the same unramified descent as above, with the multiplication-by-$p$ division torsor.

At one of the four primes $v$, the other three cyclic fields split completely. Take the product of the other three derivatives before descending from $D_v$. Write $P$ for its value on the full four-prime point, with the complete prime-to-$p$ traces retained. Locally the reduction of $D_1^{(v)}P$ in the $p$-primary group vanishes since its scalar is $p(p-1)/2$ and the group has exponent $p$. Consequently a local $p$-division point for $D_1^{(v)}P$ exists over the ramified extension already. In the global descent the correcting cocycle on the chosen inertia generator is $P$, by $(\sigma_v-1)D_1^{(v)}P=pP$. Thus the singular value of the Kummer class is $-\operatorname{red}_v P$. The original lower-neighbor specialization, with every other derivative commuting with reduction, makes this
$$
    -g_v\operatorname{Fr}_{\ell_v}\operatorname{red}_v
         \left(\prod_{s\ne v}D_1^{(s)}R_{\mathrm{lower}}\right)
     =\operatorname{Fr}_{\ell_v}X_{\widehat v}(\operatorname{Fr}_{F,v})
     =L_v(X_{\widehat v})v_+ .
$$
Here $g_v=(\ell_v+1)/p$, squared arithmetic Frobenius is $[-\ell_v]$ on the good elliptic reduction, and $X_{\widehat v}$ is the positive ordinary three-prime class omitting $v$. Changing the old prime above $v$ by cyclic translation preserves its invariant residual class. Pairing with the fixed finite class $T$ and summing the global local invariants gives
$$
                        \sum_{v\in\{i,j,k,h\}}L_v(X_{\widehat v})=0. \tag{4}
$$
Only the singular value is needed in (4). The unspecified finite local part pairs trivially with $T$.

The actual negative classes have a compatible additive relation. The singular coordinates of $u_{ij}+u_{jk}-u_{ik}$ cancel, leaving a globally finite negative class. At $k$ the two transverse summands have identical singular value and lie in precisely the same transverse line, so they cancel locally. The remaining finite value gives $u_{ij}+u_{jk}-u_{ik}=t_k^{ij}T$. In particular at a fourth prime
$$
                       t_h^{ij}+t_h^{jk}-t_h^{ik}=t_k^{ij}.         \tag{5}
$$
It follows by alternating the four entries of the determinant that the expressions $-c_p t_c^{ab}\star(L_a,L_b,L_c)$ obey exactly (4), using (5).

Given the prescribed $i,j,k$, choose $L_h$ outside the span of their finite rows and make $h$ rationally independent from each of them on the old point space. Every triple formed by replacing one of $i,j,k$ by $h$ then has three independent rows. We may make its required determinant test nonzero using $y_i(h),y_j(h)$ on the pairs involving $h$. Indeed on $\ker(L_a,L_h)$ each exclusion from another old row is one proper line; there are at most two such lines for each $a$. The absolutely prescribable cochains use the separate $\chi_i,\chi_j$ commutators and preserve all the finite row choices. Thus the three terms in (4) belonging to triples containing $h$ are already known, giving the proposed equality for $L_h(X_{ijk})$. If the old three rows are independent, this one evaluation determines the vector on their common kernel line. If they are dependent, the proposed determinant is zero and we may vary $L_h$ over all the allowable functionals outside finitely many proper subspaces. The resulting $L_h$ span the dual, so $X_{ijk}=0$. This proves the remaining cases of (1).

## Lifting all the true cubics to the penultimate level

In a fixed single-prime module with trace of order $b=b_i$, each $A_i(j)$ belongs to the image on the residual group of $\operatorname{Sel}_{z_i^{b-1}}(H_i/F)$. To see this, use the integral point $C=D_1^{(j)}U_{ij}/z_i$ of the single-prime proof. The cocycle descending its $z_i^n$-Kummer class for $n=b-1$ uses
$$
                  \phi(\sigma_j)=pU_{ij}/z_i^{n+1}.
$$
Its residual projection is $-A_i(j)$, by the calculation of the ordinary Kummer numerator $pD_1^{(j)}U_{ij}/z_i^2$ in that proof. At $j$ the reduction of $C$ lies in the socle of $(\mathcal O/p)^2$ and is divisible by $z_i^n$. The entire inertia obstruction is the reduction of $-pU_{ij}/z_i^{n+1}$. On specializing it becomes $-g_j\operatorname{Fr}_{\ell_j}pR_i/z_i^b$, which vanishes in the $p$-primary reduction group of exponent $p$. The resulting unramified class is finite there. The other places satisfy the true local conditions as above. This proves the lifting assertion.

For $c_p\ne0$, as $j$ ranges the first equality of (1) gives every line of $S^i$ except possibly the kernel line on the old rational point space. Indeed for a given vector outside that line select $L_j$ killing the vector and nonzero on the old rational kernel. The cochain commutator realizes any linear form on $\ker(L_i,L_j)$ and in particular one with exactly the desired kernel. These classes span $S^i$. Thus every residual class lifts to order $b-1$. The single-prime calculation shows that the finite group has two cyclic elementary divisors of even lengths at most $b$, and that the indefinitely liftable line is furnished by its actual primitive point. Both finite lengths are at least $b-1$ by the spanning and the structure of the Selmer group as a module over the discrete valuation ring. Evenness now gives (2).

## 补证：Strict decrease from a higher single-conductor elementary divisor

完整补证原稿见 [来源笔记](../notes/2026-12-10-strict-decrease-in-the-order-on-many-mixed-conductors-from-a-higher-elementary-divisor-of-the-single-trace-kernel.md)。以下保留全部证明正文。

# Strict decrease in the order on many mixed conductors from a higher elementary divisor of the single trace kernel

Let $E:y^2=x^3+225$ and $F=\mathbf Q(\sqrt{-11})$. Use an admissible initial prime $i$ as in [the single trace-kernel calculation](../notes/2026-12-10-the-full-finite-group-of-the-single-trace-kernel-at-order-two-and-the-vanishing-test-for-its-asymmetric-cubic.md). In particular $p>5$ is sufficiently large, $\Sha(E/\mathbf Q)[p]\ne0$, $p\parallel\ell_i+1$, the rational row is nonzero and the fixed negative-twist generator is primitive at $\ell_i$. Write $b$ for the uniformizer order of the nontorsion trace $R_i$ and assume $2\le b\le p-3$. Write $z=\sigma_i-1$ and $\mathcal O=\mathbf Z_p[\zeta_p]$. The usual group of the trace kernel $H_i/F$ is finite; let $e$ be the largest elementary-divisor length of $\Sha(H_i/F)[p^\infty]$ over $\mathcal O$. The single-prime calculation shows that the number of these divisors is $\dim\operatorname{Sel}_p(E/\mathbf Q)-2$, and that $2\le e\le b$, with $b,e$ even.

There are infinitely many new primes $j$ at which the actual mixed traces satisfy
$$
  \#\{a\in\mathbf F_p^\times:
                      b_{ij,a}\le b+2-e\}\ \ge p-2-b .              \tag{1}
$$
The order of a torsion trace is taken to be infinite. In particular $e\ge4$ gives a strict decrease by at least two on every counted conductor. When the initial shifted estimate is $b<(p-1)/2$, at least half the nonzero slopes, up to an absolute additive constant, undergo this decrease. At $e=2$ the bound gives preservation. Both the initial elementary divisors and the mixed orders in (1) concern the actual points and the usual local conditions.

## A finite lift selected by the elementary divisor

Let $S^i$ be the positive single switched residual Selmer group, and $x_i$ the nonzero class of the primitive point $R_i/z^b$. Choose $t\in S^i$, independent of $x_i$, lifting to the usual $z^e$-Selmer group. Such a vector exists by the definition of the largest finite elementary divisor, since the divisible residual line is the line of $x_i$. Choose a global finite lift and project by conjugation to the eigenspace containing its residual vector. Its second coefficient is the single-prime cochain $Y_i(t)$ with $dY_i(t)=-\chi_i\cup t$. This coefficient is unique locally on the row where $t$ vanishes, since the switched negative Selmer group at this one prime is zero.

As in the single-prime calculation one can take infinitely many auxiliary $j$ with $p\parallel\ell_j+1$, nonzero reduction of the negative-twist generator, and
$$
        L_j(t)=0,\qquad L_j(x_i)\ne0,\qquad
                Y_i(t)(\operatorname{Fr}_{F,j})\ne0 .
$$
Use independent positive translations for the first two prescriptions and the commutator of the additive character $\chi_i$ with a translation on $t$ for the third. The second coordinate at $j$ is in the opposite elliptic Frobenius line. The new ring class extension can be required split at the old bad and study places. Independence of $L_i,L_j$ already on the two rational points is unnecessary for this choice.

Let $U$ be the complete trace of the two-prime point to $D_iD_j$. Its two cyclic norms are zero. The finite cyclic identity is $pU=\sum_{a\ne0}R_a$ in the completed lattice, where $D_a$ is fixed by $\sigma_i\sigma_j^a$ and $R_a$ is its trace. Write $z_j=\sigma_j-1$. On the $j$-norm-zero lattice $D_1^{(j)}=p/z_j$. We therefore have, as an identity of rationalized point lattices,
$$
                           D_1^{(j)}U=\sum_{a\ne0}R_a/z_j .          \tag{2}
$$
Every use of an individual quotient on the right below is after its integrality has been checked.

## Removing the exceptional slopes inside the same cocycle

Put $B=b+2-e$. Suppose the left set in (1) has size $s\le p-3-b$ and denote this set by $I$. Take the integral operator $P=\prod_{a\in I}(\sigma_i\sigma_j^a-1)$ on the actual points. It kills $R_a$ on every removed line. On each remaining line all factors are associates of $z$, and $z_j$ is also an associate of $z$ there. Indeed $\sigma_i=\sigma_j^{-a'}$ on the line $a'$ and $a-a'\ne0$ for all $a\in I$. Each nonzero surviving $R_{a'}$ is divisible by $z^{B+1}$ in its own norm-zero lattice. Equation (2) thus proves that
$$
                            C=P D_1^{(j)}U/z^{B+s}
$$
is integral in $H_i(D_j)\otimes\mathbf Z_p$. All of the summands of its displayed expression are there: their $i$-norm vanishes by the nonzero slopes, and the old kernel is saturated in the completed Mordell–Weil group. Define the cyclic correcting cocycle by
$$
                 \phi(\sigma_j)=pPU/z^{B+s+e}
                              =pPU/z^{b+2+s}.
$$
It is integral because $p$ has old uniformizer order $p-1$ and $b+2+s\le p-1$. Its $j$-norm vanishes; multiplying by $z^e$ gives the coboundary of $C$. The descent $gY-Y-\phi(g)$ for $z^eY=C$ defines a class in $H^1(F,H_i[z^e])$. It is finite at every place other than $j$, by local splitting or unramified descent on the good abelian scheme, as in the single-prime calculation.

At $j$, reduction of $H_i$ on the $p$-part over the ramified $j$-extension is the split sum-zero product $(\mathcal O/p)^2$. Inertia acts trivially on the reduction of the actual upper point and of its translates. The operator $D_1^{(j)}$ reduces to the scalar $p(p-1)/2$, which kills the residue $p$-group. Hence $z^{B+s}C$ has zero reduction and $C$ has locally a $z^e$-division since $B+s+e\le p-1$. The singular value of the descended class is the reduction of $-pPU/z^{b+2+s}$. To cancel the factors in this expression **before** specializing a division, write the integral operator as $(p/z^{b+2+s})P$. Reduction is functorial for this integral old cyclotomic endomorphism. The operator $P$ becomes $z^s$ on the whole vector of old translates, while the point becomes $g_j\operatorname{Fr}_{\ell_j}R_i$ with $g_j=(\ell_j+1)/p$. Commuting the integral polynomial in $z$ with $z^s$ gives the singular value
$$
                    s_j=-g_j\operatorname{Fr}_{\ell_j}
                                      \operatorname{red}_j(pR_i/z^{b+2}).
$$
In particular $z^2s_j=0$ and $zs_j=\operatorname{Fr}_{\ell_j}x_i(\operatorname{Fr}_{F,j})$ is nonzero in the positive elliptic line. The identity uses squared Frobenius $[-\ell_j]$ and the ordinary Kummer numerator $pR_i/z^{b+1}$ for the primitive class.

Pair this global descent with the chosen true finite $z^e$ lift of $t$, using the isogeny Weil pairing and the cyclic identification of the dual quotient. At $j$ the latter is unramified. Its Frobenius value is $\bar z v$, where $\bar z=\sigma_i^{-1}-1$ and the top coefficient of $v$ is a nonzero multiple of the negative value of $Y_i(t)$, since $L_j(t)=0$. Adjointness transfers $\bar z$ to $zs_j$. The elliptic Weil pairing is nonzero on these two nonzero opposite lines. This gives a nonzero local invariant at $j$, whereas the finite conditions at all other places have zero pairing. Global reciprocity contradicts the assumed bound on $s$ and proves (1).

In dimension four, if the normalized cubic in [the common determinant formula](../notes/2026-12-10-one-determinant-for-the-three-prime-heegner-classes-and-the-top-divisors-of-the-single-prime-quotients.md) has nonzero scalar, one has $e=b$ at every initial conductor under consideration. Formula (1) then gives the absolute bound two on its counted mixed conductors. In the absence of this cubic input, (1) still rules out loss-free mixing whenever the initial finite group has a cyclic summand of length at least four.