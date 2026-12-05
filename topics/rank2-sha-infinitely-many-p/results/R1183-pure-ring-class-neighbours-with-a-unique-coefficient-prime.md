# R1183 — An order-$p$ ring-class neighbour with a unique coefficient prime and the exact original residual Sha rank

Fix the rational elliptic curve
$$
 E:\ y^2=x^3+17,\qquad K=\mathbf Q(\sqrt{-3}).
$$
Its full CM character and conductor $2\sqrt{-3}\cdot17$ are determined in [R290, §1](R290-jzero-original-schwartz-local-weil-and-full-weight-square.md), and the global root number is $+1$ by its local root-number product, also used in [R295](R295-jzero-original-ordinary-central-square-and-full-selmer-bridge.md). The explicit rational three-isogeny descent in [R294, §1–4](R294-jzero-exact-rank-two-by-rational-three-isogeny.md) gives exact rank two with the two independent points $P=(-2,3)$, $Q=(-1,4)$. Only the infinite order of $P$ is needed for the local detection below.

There are infinitely many distinct good primes $p$ and, for each of them, a prime $q\equiv2\bmod 3$ with
$$
 p=P^+(q+1)>q^{2/3},\qquad v_p(q+1)=1 ,
$$
such that the following statements hold. Let $\psi$ be the Hecke character of $E/K$, let $\vartheta$ be any order-$p$ ring-class character of conductor $q$, and let $A/\mathbf Q$ be the modular abelian variety of the primitive weight-two form $\theta(\psi\vartheta)$, taken with its coefficient integers acting. Its coefficient field $F=(K(\mu_p))^+$ has exactly one prime $\lambda\mid p$, totally ramified with residue field $\mathbf F_p$. Then
$$
 \operatorname{rank}_{O_F} A(\mathbf Q)=1,\qquad
 \#\Sha(A/\mathbf Q)<\infty,\qquad
 \dim_{\mathbf F_p}\Sha(A/\mathbf Q)[\lambda]
      =\dim_{\mathbf F_p}\Sha(E/\mathbf Q)[p].
 \tag{1}
$$
In fact the actual residual identification realizes the usual Selmer group of $A[\lambda]$ as the kernel of
$$
 \operatorname{Sel}_p(E/\mathbf Q)\longrightarrow E(\mathbf F_q)/p,
 \tag{2}
$$
and this localization maps $P$ to a nonzero element. All choices of $\vartheta$ lie in the same newform orbit. There is no extra prime at $p$ in this statement at which residual Sha could be supported. Formula (1) gives no upper bound on this unique finite group's $\lambda$-rank as the pair varies.

## A pure ring-class derivative average

Fouvry, *Théorème de Brun–Titchmarsh; application au théorème de Fermat*, Invent. Math. 79 (1985), p.383, (1.1) and Théorème 1, proves that for every fixed nonzero integer $a$ there are $\gg X/\log X$ primes $q\le X,\ q\equiv2\bmod3$ with $P^+(q-a)\ge X^{\delta}$, $\delta=0.6687>2/3$. Use $a=-1$. By discarding $q<c_0 X$ for a sufficiently small fixed positive $c_0$, the prime number theorem leaves $\gg X/\log X$ primes, denoted $\mathcal Q_X$. Write $K_0=2X^{1-\delta}$, $R=X^{1/3}$. For each $q\in\mathcal Q_X$, $p=P^+(q+1)$ is unique and $k=(q+1)/p\le K_0$. In particular $p^2>q+1$. We do not require $p$ itself to have a prescribed splitting type in $K$. [Original scan, Göttingen State and University Library](https://gdz.sub.uni-goettingen.de/download/pdf/PPN356556735_0079/LOG_0027.pdf)

At each such inert $q$ outside the fixed bad set, $(O_K/q)^\times/\mathbf F_q^\times$ is cyclic of order $q+1$. Quotienting by the global units gives the ring-class group since $K$ has class number one. Its order-$p$ characters are all the nontrivial characters of its unique order-$p$ quotient. They are primitive at $q$ and trivial on rational ideles. At $q$ the unramified normalized character of $\psi$ has value $-1$ on the rational uniformizer, since $\psi((q))=-q$. The normalized Gauss sum of $\vartheta$ is $+1$ for the standard trace additive character: partition $\mathbf F_{q^2}^{\times}$ into rational rays. The trace-zero ray has order two in the torus quotient and hence character value one, and contributes $q-1$; the remaining rays contribute $1$ in total, using the zero sum of a nontrivial character. At the old places the unramified twists multiply to the character on the conjugation-stable conductor times different, which is trivial: rational ideals evaluate to one, and a ramified prime ideal squares to a rational ideal, while $\vartheta$ has odd order. Thus every $\psi\vartheta$ has sign minus. Its theta form has trivial nebentypus, since $\vartheta$ is trivial on rational ideles.

The derivative approximate functional equation is exactly the weight-two incomplete-gamma formula in [R1166 §2](R1166-negative-neighbour-selmer.md), with conductor length $c_Eq$, where $c_E$ is fixed. Work in the fixed Eisenstein integer lattice, rather than in a moving level-$p$ ray. For $0\ne b\in O_K$ primitive in any fixed integral basis, take one representative modulo units. For each ideal generator $n b,\ n\in\mathbf Z_{>0}$, the summand apart from the weight is $e(b)b/|b|^2$ times $\chi_K(n)/n$, where $\psi((b))=e(b)b$. Omit primes of the fixed conductor and $q$. The root-of-unity factor is bounded, and $e(n)=\chi_K(n)$ when prime to the old conductor. The weight is
$$
 V((n|b|)^2/(c_Eq)),\qquad V(x)=\int_x^\infty e^{-u}\,du/u .
$$
The auxiliary character depends only on the image of $b/\bar b$ in the norm-one torus, using $b\bmod\mathbf F_q^\times\mapsto b/\bar b$. This description also kills the global-unit ambiguity in the order-$p$ quotient. Average over all $p-1$ nontrivial characters. The factor is
$$
                 {p\,1_{\{(b/\bar b)^k=1\bmod q\}}-1\over p-1}.
 \tag{3}
$$
For $b=1$ the average is one. Dividing the derivative by $2\log q$, its rational-axis contribution converges uniformly to $L^{(2\cdot3\cdot17)}(1,\chi_K)>0$. Indeed $V(x)=\log(1/x)+O(1)$ near zero, and partial summation using bounded partial sums of $\chi_K(n)1_{(n,2\cdot3\cdot17)=1}$ bounds the normalized tail after $n>B$ by $O_E(1/B)$. Deleting multiples of $q$ gives a vanishing contribution uniformly. The exceptional directions with $b/\bar b\in\mu_6$ are exactly the rational axis and its ramified translate up to units: squares of the units give $\mu_3$, and $\sqrt{-3}/\overline{\sqrt{-3}}=-1$. The ramified translate is excluded by the conductor at 3. In particular for every remaining primitive $b$, $b^h-\bar b^h\ne0$ for all positive $h$.

Abel summation on the rational $n$-variable gives an absolute bound $C_E |b|^{-1}\exp(-|b|^2/(2c_Eq))$ for the full contribution of each $b$ after division by $2\log q$, before multiplication by (3). The term $-1/(p-1)$ over all $b$ costs $O_E(\sqrt X/p)=o(1)$ at each prime. For $|b|\le R$ and the indicator in (3), every contributing $q$ divides a nonzero integer
$$
       \prod_{1\le h\le K_0}\left|N_{K/\mathbf Q}(b^h-\bar b^h)\right| .
$$
Its log is $O(K_0^2\log(2R))$, hence for this particular $b$ there are $O(K_0^2\log(2R)/\log X)$ such distinct $q$. Summing $|b|^{-1}$ gives $O(R)$ in the fixed rank-two lattice. Dividing by $\#\mathcal Q_X\gg X/\log X$, the average absolute short contribution is
$$
                O_E\big(R K_0^2\log(2R)/X\big)=o(1).
$$
For the long range the $k$ admissible rays have preimage lattices of determinant $q$ relative to $O_K$. In a disk of radius $T$ a single such lattice has $O_K(1+T^2/q)$ primitive vectors: if only the line of a shortest vector meets the disk, there are at most two primitive elements; otherwise the shortest-vector length times the separation of parallel rows is the covolume, which gives that bound. Dyadic division by $T$ with the exponential cutoff shows
$$
             \sum_{\substack{|b|>R\$b/\bar b)^k=1\bmod q}}
               |b|^{-1}e^{-|b|^2/(2c_Eq)}
                   \ll_E K_0/R+K_0/\sqrt X=o(1)
$$
for each $q$. Thus outside $o(\#\mathcal Q_X)$ exceptional $q$ the normalized orbit average is bounded away from zero. For a sign-minus orbit at least one derivative is nonzero. Gross–Zagier–Kolyvagin for a simple weight-two modular quotient then gives actual $O_F$-rank one and finite usual Sha, and every conjugate factor has analytic rank exactly one, as in R1166. No algebraicity of a derivative is assumed.

## Exact local comparison

All characters $\vartheta^u$, $u\in(\mathbf Z/p)^\times$, are conjugate over $K$. The coefficient field of $\theta(\psi\vartheta)$ is the maximal real subfield $F$ of $K(\mu_p)$. To check equality, after fixing $K$, equality of two induced systems forces equality of an inducing character with the other or its conjugate. The latter has the opposite infinity type, so the original $\vartheta$'s must coincide. The coefficients are real by conjugating ideals. The compositum has degree $2(p-1)$ for $p>3$, so the orbit size $p-1$ proves the claim. At any good $p$ the inertia in $K(\mu_p)$ is the cyclotomic factor of order $p-1$. Its intersection with global complex conjugation is trivial because conjugation is nontrivial on $K$; its image is the whole $\operatorname{Gal}(F/\mathbf Q)$. Thus $p$ is totally ramified, uniquely so, even when $p$ is inert in $K$.

At the unique $\lambda$, reduction of the induced representation gives $W=A[\lambda]\simeq E[p]$. After adjoining $K$ to the local coefficients (an unramified extension of degree at most two) this follows by reducing $\vartheta\equiv1\bmod(\zeta_p-1)$. The result descends to $\mathbf F_p$ by absolute irreducibility and Brauer–Nesbitt. Here $E[p]$ is absolutely irreducible over $G_\mathbf Q$ for all sufficiently large good $p$: over $K$, after splitting coefficients one has the two distinct CM characters, nonidentical on the inertia above $p$ (cyclotomic and unramified in the split case and the two conjugate level-two fundamental characters in the inert case), and conjugation exchanges them. Stable lattices at this prime are consequently homothetic, by scaling a lattice inclusion until its reduction is nonzero and using Nakayama. One may use an $O_F$-saturated model in the rational isogeny class, as in R1166.

At all primes outside $p,q$ the usual conditions of $E$ and $A$ match. At a good prime they are the unramified conditions. At a fixed bad prime the CM inertia is finite and has no invariant line over $\mathbf Q_p$ on the full two-dimensional $E$ space. Indeed this potentially good representation has determinant trivial on inertia and a nonidentity finite inertia element, which has no eigenvalue 1; the order is prime to sufficiently large $p$. The same holds for the unramified local twist of its CM lines, hence the propagated residual finite conditions are zero. At $p$ both abelian varieties have good reduction since only $q$ was added to the fixed level. The finite flat models of the same $W$ over $\mathbf Z_p$ are uniquely isomorphic by Raynaud's theorem, since the base absolute ramification is $1<p-1$. Ramification of the coefficient field does not change the base. Both local Kummer lines/spaces are therefore the same image of flat $H^1(\mathbf Z_p,\mathcal W)$, by the good-reduction isogeny Kummer sequence and Lang's theorem. For a nonprincipal global coefficient ideal one may choose an element with $\lambda$-valuation one, then take just its $p$-primary kernel and Kummer factor. [Česnavičius, *Selmer groups as flat cohomology groups*, especially §§2,5 and Raynaud Th. 3.3.3 cited there](https://www.imo.universite-paris-saclay.fr/~kestutis.cesnavicius/selmer-flat.pdf)

At $q$, $E$ is supersingular and unramified with trace zero and determinant $q\equiv-1\bmod p$; thus the residual rational Frobenius has eigenvalues $1,-1$. Both $H^1_{\rm unr}(\mathbf Q_q,W)$ and its singular quotient have dimension one. The former is the original point condition. For the new representation over the unramified extension of coefficient rings above, write $\varpi=\zeta_p-1$, $V$ for the induced local representation and $D=V/T$ for its discrete quotient. Inertia acts diagonally by $\zeta_p,\zeta_p^{-1}$ for a tame generator, so $D^I=D[\varpi]$, $V^I=0$, and $D^{G_q}$ is its one-dimensional Frobenius $+1$ eigenspace. The propagated finite condition at $q$ is exactly the boundary of $D^{G_q}/\varpi$, since the characteristic-zero unramified subgroup is zero. Lifting an eigenvector by division by $\varpi$, its boundary at that inertia generator is the invertible diagonal matrix with entries $1,-1\bmod\varpi$ applied to the nonzero vector. Choose the rational Frobenius lift so that its square is the reciprocity lift of the rational uniformizer over the unramified quadratic field. The ring-class character is one on that uniformizer. In diagonal inertia coordinates and after a unit rescaling of one basis vector the Frobenius matrix is $\left(\begin{smallmatrix}0&-q\\1&0\end{smallmatrix}\right)$, since its square is $-q$. A lift of the residual $+1$ vector is $(1,1)/\varpi^2$; its Frobenius difference has coordinates $(-q-1,0)/\varpi^2$ and belongs to the lattice since $v_\varpi(q+1)=p-1\ge2$. Its tame inertia value in residual coordinates is $(1,-1)$. Thus the new condition is the pure singular line with zero Frobenius coordinate, transverse to the old unramified line. These two lines are isotropic: the nonzero tame class lifts the generator of tame inertia, with zero Frobenius coordinate, into the one-dimensional $-1$ eigenspace on which the Weil pairing with itself is zero. The same computation descends over the unramified coefficient extension.

Finally, for all but $o(X/\log X)$ reservoir primes $q$, the single fixed $P=(-2,3)$ has nonzero class in $E(\mathbf F_q)/p$. Otherwise $P\bmod q$ has order dividing $k=(q+1)/p$ in the group of order $q+1$ with $v_p(q+1)=1$. Some $1\le h\le K_0$ then has $hP\equiv O\bmod q$. For the fixed integral model this forces $q$ to divide the denominator of $x(hP)$; every $hP$ is nonzero and the logarithm of this denominator is $O_E(h^2)$ by the height comparison $\hat h(hP)=h^2\hat h(P)$. Summing in $h$, at most $O_E(K_0^3/\log X)=o(X/\log X)$ such $q$ can occur.

In the local two-dimensional Tate space at $q$, the Weil pairing and local cup product give a nondegenerate symmetric form. Poitou–Tate for the usual self-dual conditions outside $q$ says the image of the globally $q$-relaxed Selmer group is its own orthogonal complement. This image is thus a line, and equals the old unramified line since it contains the detected $P$. Intersecting with the transverse new condition gives the strict kernel at $q$, which proves (2) and a drop of exactly one in residual Selmer dimension. The original dimension is $2+\dim\Sha(E)[p]$, the new one is $1+\dim\Sha(A)[\lambda]$; global rational residual torsion is zero in both. This proves (1) for all but $o(X/\log X)$ primes in the specified positive-size reservoir. Since $p\ge X^\delta$, the research primes obtained are unbounded. The dimensions describe ordinary Tate–Shafarevich groups; equality of dimensions is not a canonical comparison of their two different Mordell–Weil lines.


The original printed page 383 was read directly from the Göttingen scan, including the definition of $A_a^*(x,\delta)$ and Theorem 1; its stated progression is $q\equiv2\pmod3$ for every fixed nonzero $a$. The short- and long-range estimates above are new applications to the specified original CM character, rather than an assumption of nonvanishing in each ring-class branch.
