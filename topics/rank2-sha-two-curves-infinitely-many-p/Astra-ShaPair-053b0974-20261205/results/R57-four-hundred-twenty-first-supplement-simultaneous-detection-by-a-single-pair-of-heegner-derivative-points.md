# R57.421. Simultaneous detection by a single pair of Heegner derivative points

Put $J=\mathbf Q(\sqrt{-311})$, $K=\mathbf Q(i)$, and take study primes $p$ sufficiently large and split in both fields. For each $d=137,219$ use the actual $E_d$, $N_d=32d^2$ and a fixed modular parametrization $X_0(N_d)\to E_d$ taking infinity to zero. Use compatible Heegner orientations over $J$; see [R57](R57-one-explicit-common-negative-rank-one-donor-field.md) for the splitting and the two companion rank-one theorems.

For every rational prime $q$ inert in both fields put $n=q+1$, $H_q=J[q]$ the ring class field of conductor $q$, and take a generator $\sigma$ of the cyclic group $C_q=\operatorname{Gal}(H_q/J[1])$ of order $n$. Write $P_d[q]$ for the Heegner point of conductor $q$, $S_q$ a transversal for $C_q$ over $J$, and put
$$
       U_{d,q}=\sum_{\gamma\in S_q}\gamma P_d[q],\qquad
       Z_{d,q}=\sum_{i=1}^{q} i\sigma^i U_{d,q}\in E_d(H_q).
$$
These points use no study prime. Omit the finitely many bad or marked primes throughout.

**Theorem.** For each such $p,d$, finiteness of the usual $\mathrm{Sha}(E_d/\mathbf Q)[p^\infty]$ is equivalent to
$$
  \exists q\text{ inert in }J,K,\quad e=v_p(q+1)>0,\qquad
                          Z_{d,q}\notin p^e E_d(H_q).                 \tag{1}
$$
In fact take any finite nonempty collection $\mathscr A$ of pairs $(d,p)$ at which the primary groups are finite. Write $r_p\in\{1,2\}$ for the number of rows chosen at $p$. There are integers $b_{d,p}\ge0$ such that for **arbitrary** $a_p>\max_d b_{d,p}$, among primes
$$
             q\text{ inert in }J,K,\qquad
                      q\equiv-1\bmod\prod_{p}p^{a_p},                \tag{2}
$$
a subset of relative natural density at least $\prod_p(1-3r_p/p)$ satisfies simultaneously
$$
               Z_{d,q}\notin p^{b_{d,p}+1} E_d(H_q)
                              \qquad ((d,p)\in\mathscr A).           \tag{3}
$$
The exponents in (3) do not grow with $v_p(q+1)$. Thus only the bit of nondivisibility at a bounded depth per pair is needed, not uniform primitivity. The same lower bound holds on specifying **exactly** $v_p(q+1)=a_p$ throughout. We will prove this with the depth obtained from any one initial witness per pair, possibly with a different splitting type in $K$.

## 1. The starting classes

Use A. Burungale, F. Castella, G. Grossi and C. Skinner (BCGS), [*Non-vanishing of Kolyvagin systems and Iwasawa theory*](https://web.math.ucsb.edu/~castella/Kolyvagin.pdf), Cambridge J. Math. 14 (2026), [DOI](https://doi.org/10.4310/CJM.260514224852), Theorem A, Corollary A and §1.1.2. Here $p>3$ is good ordinary; (Heeg) and (disc) hold by R57. The two Gaussian lines of $E_d[p]$ are distinguished on inertia at $p$ by the ordinary characters cyclotomic and trivial, and interchanged by complex conjugation. Thus the representation over $G_{\mathbf Q}$ is absolutely irreducible. Its invariants under the normal subgroup $G_J$ vanish, since otherwise it would factor through a group of order two. This verifies (tor) and the unconditional (irr) case.

Write $c_d(p)=\operatorname{corank}_{\mathbf Z_p}\mathrm{Sha}(E_d/\mathbf Q)[p^\infty]$. By restriction and the two idempotents for $J/\mathbf Q$ (also on Kummer local conditions by restriction and norm), the two coranks of the ordinary usual Selmer group over $J$ are $2+c_d(p),1$: use the original rank certificates and R57. Therefore
$$
                  \operatorname{ord}\kappa_{d,p}=1+c_d(p).
$$
In particular the primary is finite exactly when some single-prime class $\kappa_\ell$ is nonzero. Here $\ell$ is inert in $J$, good for $E_d$, and $s=\min(v_p(\ell+1),v_p(a_\ell(E_d)))>0$. Throughout the proof indices and coefficients for $\kappa$ refer to the row under discussion.

By BCGS (1.2)–(1.4) and the restriction isomorphism there, at any precision $1\le v\le s$ the reduction of $\kappa_\ell$ to $H^1(J,E_d[p^v])$ is zero if and only if the corresponding point $Z_{d,\ell}$ defined by the same derivative formula lies in $p^v E_d(J[\ell])$. This uses the actual Kummer injection over $J[\ell]$. The transversal and generator can be fixed in the construction; changing lifts changes the derivative by a multiple of $p^s$ by the trace relation, and changing the cyclic generator multiplies the derivative modulo $p^s$ by a unit, by reindexing the coefficients. For $q$ inert also in $K$, $a_q(E_d)=0$, so $s=v_p(q+1)$. This already proves the sufficiency in (1).

For each pair with finite primary, choose $\ell$ as above and take $v=b_{d,p}+1$ the **least** depth where its class survives. Call the reduction $z$. For the local argument we use two actual points $P^+,P^-$ in $E_d(J)$ primitive modulo $p$, one in each sign, available by the ranks. Their mod $p$ Kummer classes are nonzero of the indicated signs. Choose also one nonzero sign component $z^\epsilon$ of $z$. All signs are for the action on cohomology induced by complex conjugation.

## 2. Moving the witness

Let $q\ne\ell$ satisfy (2). At the prime of $J$ over $q$ require that the two points have nonzero finite local images modulo $p$ and that $z^\epsilon$ have nonzero localization modulo $p^v$. These requirements imply (3) at the pair, as we now show.

On $E_d[p^v]$ the rational Frobenius at $q$ has eigenvalues $1,-1$, with free lines, since its trace is zero and determinant is $-1$ modulo $p^v$. Its square is the identity. Thus unramified cohomology over $J_q$ identifies by Frobenius evaluation with $E_d[p^v]$. Under this identification the two points span: their reductions lie in opposite lines and are nonzero. The localization of $z$ is nonzero since sign projection commutes with localization at this inert prime. This argument uses the action of the nonidentity automorphism of $J/\mathbf Q$; any lift induces the same action.

Use B. Howard, [*The Heegner point Kolyvagin system*](https://doi.org/10.1112/S0010437X04000569), Compos. Math. 140 (2004), Lemma 1.7.3 and Proposition 1.7.4, as used in BCGS §1.1.2. At precision $p^v$ the class $\kappa_{\ell q}$ has transverse localization at $q$ whose inertia evaluation is the image of the unramified evaluation of $z$ under an automorphism; in particular it is nonzero. If (3) fails then the reduction of $\kappa_q$ vanishes, and the reverse relation at $\ell$ gives zero localization of $\kappa_{\ell q}$ there (inertia evaluation is injective on the transverse space).

Away from $\ell,q$ the local conditions for this class pair trivially with the Kummer points. Explicitly, away from $p$ the ordinary conditions are propagated from the discrete unramified or finite condition; for good primes this gives the unramified subgroup, and at the fixed bad primes the Kummer image is zero for sufficiently large $p$. At $p$ the ordinary filtration computes the Kummer condition. For clarity, the split CM lines give an integral ordinary direct sum; on the unramified quotient the Frobenius unit root is not 1 modulo $p$, since $a_p$ is even by rational 2-torsion and $|a_p|<p-1$. Thus the quotient has no discrete local invariants, and the propagated ordinary condition is contained in the image of cohomology of the positive line. The ordinary point classes lie in that image as well by the formal group and prime-to-$p$ reduction order. This line is isotropic for the Weil pairing.

Global reciprocity for the cup product with each point therefore forces the localization at $q$ to pair trivially with all unramified classes. But the unramified subgroup is its own annihilator by local Tate duality for the Kummer condition at a good prime away from $p$. A class in it has zero inertia evaluation, a contradiction.

## 3. Counting simultaneous tests

Let $L$ be the compositum of $J,K$, all $E_d[p^v]$ division fields in the tests, and the cyclotomic fields of order $p^{a_p+1}$. Enlarge it by the two fixed quadratic twisting fields for the original curves. Write $H=G_L$. For each pair and each of the three test classes, denote its coefficients by $T=E_d[p^w]$ ($w=1$ or $v$) and its sign by $\eta$.

Restriction on $H^1(J,T)$ to $H$ is injective. Indeed $\operatorname{Gal}(L/J)$ contains an element acting as $-1$ on this $T$ and central on the whole compositum. To see this use inertia at the two primes of $K$ above $p$, taking elements with cyclotomic value $-1$ modulo $p^{a_p+1}$. They fix all the indicated quadratic fields and other-prime torsion, unramified here. On each $p$-division factor they act respectively as $(-1,1)$ and $(1,-1)$ in Gaussian coordinates by good ordinary reduction and the CM splitting. The product is central, giving the assertion by inflation-restriction and the central element lemma (multiplication by $-2$ kills the quotient cohomology).

Thus the class gives a nonzero homomorphism $f:H\to T$ satisfying
$$
             f(xhx^{-1})=\eta(x)x f(h)\qquad (x\in G_{\mathbf Q}),
$$
where $\eta(x)=1$ for $x\in G_J$ and otherwise equals the indicated sign. This follows by equivariance of restriction; coboundaries vanish on $H$. Its image, after multiplication by the largest power of $p$ leaving it nonzero, is all of $E_d[p]$ by irreducibility.

Intersect the kernels of all these maps on $H$, obtaining a normal subgroup of finite index in $G_{\mathbf Q}$. Count in the resulting finite Galois quotient. Fix any Frobenius coset $gH$ permitted by (2), with or without exact valuations. The base sets have positive density by CRT and Dirichlet: complex conjugation supplies the two inert conditions and the varying prime-power moduli are coprime to the fixed discriminants. For each test $g^2$ acts trivially on $T$ since $g$ exchanges the Gaussian lines and has determinant $-1$ modulo $p^w$. A cocycle $\alpha$ representing the test therefore satisfies
$$
        \alpha((gh)^2)=\alpha(g^2)+(1+\eta(g)g)f(h).
$$
This is exactly the unramified Frobenius evaluation over $J$ outside finitely many primes. The linear part has image of order at least $p$ by the preceding paragraph and the two distinct eigenlines of $g$ modulo $p$. Therefore at most $1/p$ of this coset fails the test. At each $p$ the union bound costs at most $3r_p/p$. Across distinct primes the joint image of all the homomorphisms on $H$ is the product of its primary projections by the elementary primary decomposition of a finite abelian group. This proves the product lower bound in each coset. The simultaneous nonzero tests are conjugacy invariant by the sign action and equivariance, so Chebotarev proves the density claim.

The conclusion distinguishes a finite primary group from an infinite one by a relative-density gap at a bounded, but a priori unknown, depth. If G1 fails, for all sufficiently large study primes as above every $Z_{d,q}$ is divisible by $p^{v_p(q+1)}$ in the actual ring class group of points. No contradiction to that simultaneous divisibility has yet been deduced.