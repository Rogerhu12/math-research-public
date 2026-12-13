# R2902 — A rank-three curve with a narrow-class bound on the entire usual two-Selmer group and on odd-primary capitulation

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-rank-three-curve-with-a-narrow-class-bound-on-the-entire-usual-two-selmer-group-and-on-odd-primary-capitulation.md)。以下保留全部证明正文。

# A rank-three curve with a narrow-class bound on the entire usual two-Selmer group and on odd-primary capitulation

Consider the fixed curve
$$
 B:\quad y^2+xy=x^3+4x^2+105x .
$$
It has rank exactly three over $\mathbf Q$ and $\Sha(B/\mathbf Q)[2^\infty]=0$. For every totally real number field $K$ write $A_K=\mathrm{Cl}^+(K)[2]$ for the two-torsion of the narrow ideal class group and $S_K$ for the primes of $K$ over $3,5,7,59,109$. We prove the full usual Selmer bound
$$
 \dim_{\mathbf F_2}\mathrm{Sel}_2(B/K)
 \ \le\ 2\dim_{\mathbf F_2}A_K+|S_K|-1 .                         \tag{1}
$$
For $K/\mathbf Q$ Galois of odd order $G$ there is the stronger constituent-by-constituent inequality
$$
 [\mathrm{Sel}_2(B/K)] +[\mathbf1]
 \ \le\ [A_K]+[A_K^*]+[\mathbf F_2[S_K]]                         \tag{2}
$$
in the semisimple representation category over $\mathbf F_2$. The symbol $\le$ compares the multiplicity of each simple module. In particular these bounds do not contain a term proportional to the unit rank.

Suppose $K/\mathbf Q$ is cyclic of degree $p^b$ with $p$ a sufficiently large odd prime and each of the five bad primes has a single prime above it. If a class of order $p^a$ in $H^1(\mathbf Q,B)$ becomes trivial over $K$, then
$$
 \dim_{\mathbf F_2}\mathrm{Cl}^+(K)[2]\ \ge\
 \begin{cases}
 p^a-1 & \operatorname{ord}_p(2)\text{ even},\\
 (p^a-1)/2 & \text{in all cases}.
 \end{cases}                                                     \tag{3}
$$
The first case includes $p\equiv3,5\bmod 8$. There is a more precise requirement on the individual characters of $\mathrm{Cl}^+(K)[2]$ below. This uses a narrow ideal class invariant at the independent coefficient $2$, and applies in particular to any usual $\Sha$ class which actually capitulates in the indicated field.

For any fixed finite set $\mathcal P$ of distinct odd primes, let $\mathcal K$ be the compositum of the cyclotomic $\mathbf Z_p$-extensions of $\mathbf Q$ for $p\in\mathcal P$. There is a single finite layer beyond which $B(K)$, all $\mathrm{Sel}_{2^a}(B/K)$ and $\Sha(B/K)[2^\infty]$ are exactly unchanged by restriction in **all** larger finite layers of $\mathcal K$. In addition the kernel of $H^1(\mathbf Q,B)\to H^1(\mathcal K,B)$ is finite. The estimates do not assume BSD or finiteness of $\Sha$.

## Complementary local restrictions from a rational isogeny

The point $T=(0,0)$ defines $\phi:B\to B_1$ of degree two with dual $\widehat\phi$. The minimal discriminant at 2 is odd, since the displayed integral equation has discriminant
$$
 105^2(17^2-64\cdot105)=-105^2\cdot59\cdot109 .
$$
The real curve is connected. At 2 the point $T$ has nonidentity reduction, so its closure is the constant étale group of order two. The kernel of the dual is consequently $\mu_2$ over the local ring. These identifications survive arbitrary finite base change at 2. The local $\phi$-Kummer characters are unramified there by finite étale descent on the good abelian schemes. The local $\widehat\phi$-Kummer squareclasses are units there by flat descent, since $H^1(\mathcal O_v,\mu_2)=\mathcal O_v^\times/\mathcal O_v^{\times2}$. At a real place the local $\widehat\phi$-Kummer condition vanishes because its target is connected and a real isogeny has open compact image.

In the integral short models obtained by $X=4x$ and $Y=8y+4x$, the curves are
$$
 B:\ Y^2=X(X^2+17X+1680),\qquad
 B_1:\ Y^2=X(X^2-34X-6431).
$$
At odd places the isogeny Kummer map on either target sends a nonzero point with $X\ne0$ to the squareclass of $X$, and sends $(0,0)$ to the class of the linear coefficient (respectively $1680$ or $-6431$). With integral quadratic coefficient and unit linear coefficient, $v(X)$ must be even: negative valuations give $2v(Y)=3v(X)$, and positive ones give $2v(Y)=v(X)$. The identity point contributes the trivial squareclass. Thus the only possible odd ramification for the $\phi$-Selmer characters lies over $59,109$. For $\widehat\phi$ the only possibly odd valuations lie over $3,5,7$, with total positivity imposed at every real place.

The everywhere finite-unramified quadratic characters of $K$ form $(\mathrm{Cl}^+(K)/2)^*$. Allowing one additional odd prime adds at most one bit, by tame inertia or by the valuation of the squareclass. On the dual side let $V^+(K)$ denote the totally positive squareclasses of everywhere even valuation. Put $D_K=\ker(\mathrm{Cl}^+(K)\to\mathrm{Cl}(K))$, an elementary two-group. For such a squareclass represented by $u$ write $(u)=\mathfrak a^2$. The narrow class of $\mathfrak a$ is well defined modulo $D_K$ even if the representative is changed by the square of an element of arbitrary signs. There is an exact sequence
$$
 0\longrightarrow \mathcal O_K^{\times,+}/\mathcal O_K^{\times2}
 \longrightarrow V^+(K)
 \longrightarrow A_K/D_K \longrightarrow0 .
$$
Surjectivity uses a positive generator of the square of a representative ideal. The kernel follows by removing the square of a principal generator of $\mathfrak a$. The dimension of the unit term equals $\dim D_K$ by the signature exact sequence and the unit theorem for totally real fields. Consequently $\dim V^+(K)=\dim A_K$. Relaxation at the primes over $3,5,7$ adds at most their number by valuation.

For odd Galois $G$ the same cancellation holds in the representation ring. Indeed the unit lattice modulo torsion, tensored with $\mathbf Q_2$, has character the real permutation character minus the trivial character, by Dirichlet's equivariant unit theorem (the real logarithmic representation has this character). Reduction of this lattice mod 2 preserves its Brauer character because $G$ has odd order. Including the torsion $\{\pm1\}$ gives $\mathcal O_K^\times/\mathcal O_K^{\times2}$ the same class as the signature space of the real embeddings. The kernel and cokernel of the signature map thus have the same classes; they are respectively the unit term above and $D_K$. Hence $[V^+(K)]=[A_K]$. Likewise $[\mathrm{Cl}^+(K)/2]=[A_K]$, by comparing the kernel and cokernel of multiplication by two on the finite class group through its finite 2-filtration. The relaxed prime contributions are submodules of the corresponding permutation modules.

Finally $B(K)[2]=\{0,T\}$ since the other two-torsion requires an imaginary quadratic extension of $\mathbf Q$. The initial kernel in the isogeny-Selmer sequence
$$
 B_1(K)[\widehat\phi]/\phi B(K)[2]\ \lhook\joinrel\longrightarrow\
 \mathrm{Sel}_{\phi}(B/K)\longrightarrow \mathrm{Sel}_{2}(B/K)
 \longrightarrow \mathrm{Sel}_{\widehat\phi}(B_1/K)
$$
is thus one trivial copy. The two local supports are disjoint. Adding the bounds and subtracting this kernel proves (1) and (2).

## Exact rank over the rationals

The points $P=(3,18)$ and $Q=(5,25)$ on the original equation, together with $T$, map by the dual isogeny descent to the squareclasses $3,5,105$. These are independent in $\mathbf Q^\times/\mathbf Q^{\times2}$. On the short model of $B_1$, the rational point $R=(-59,236)$ maps by $\phi$-descent to $-59$, independent of the class $-6431$ of the point generating $B_1[\widehat\phi]$. Consequently $\widehat\phi R$ is not twice a rational point of $B$: otherwise $R$ would differ from a $\phi$-image by a point of $B_1[\widehat\phi]$. On the other hand $\widehat\phi R$ has trivial dual descent class, so it is independent of $P,Q,T$ modulo $2$. This gives four independent elements of $B(\mathbf Q)/2$. Formula (1) gives the matching upper bound $5-1=4$. The asserted rank and full two-primary vanishing now follow from the usual Kummer sequence and the fact that rational two-torsion has dimension one.

## The character requirement for capitulation at another prime

Let $G=\langle\sigma\rangle$ have order $p^b$. If $B(\mathbf Q)[p]=0$, then $B(K)[p]=0$ as a nonzero group of new $p$-torsion would have a nonzero invariant under the finite $p$-group. By inflation-restriction a capitulating class belongs to $H^1(G,B(K))$. The torsion has order prime to $p$, so we may use the lattice $L=B(K)/B(K)_{\rm tors}$ in computing this cohomology. Write $N=\sum_{g\in G}g$. In $\ker N$ on $L\otimes\mathbf Q$ let $J$ be the set of distinct indices $j\in\{1,\ldots,b\}$ for which the irreducible rational character of order $p^j$ occurs. The integral polynomial $f(X)=\prod_{j\in J}\Phi_{p^j}(X)$ annihilates $\ker N$ on the torsion-free lattice. On
$$
 H^1(G,L)=\ker(N:L\to L)/(\sigma-1)L
$$
it therefore acts both by zero and by $f(1)=p^{|J|}$. A class of order $p^a$ forces at least $a$ different indices in $J$. In particular the new rational rank is at least $\sum_{j\in J}\varphi(p^j)\ge p^a-1$. This argument only needs the displayed no-$p$-torsion condition.

Each irreducible rational constituent of order $p^j$ supplies every primitive character of that order once after extension to $\overline{\mathbf F}_2$ and reduction of the lattice, again by the Brauer character at odd order. The quotient $L/2L$ is accounted for by the ordinary Kummer map into $\mathrm{Sel}_2$. If each bad prime has just one prime above it, the prime permutation module in (2) is trivial on all nontrivial characters. For every $j\in J$ and every character $\chi$ of exact order $p^j$ it follows that
$$
 \dim (A_K)_{\chi}+\dim (A_K)_{\chi^{-1}}\ \ge 1,
$$
over $\overline{\mathbf F}_2$. More generally the right side is at least the multiplicity of the rational order-$p^j$ constituent in $L\otimes\mathbf Q$. Without a hypothesis on splitting the same inequality holds for all characters nontrivial on *each* of the decomposition groups at the five bad primes, since Frobenius reciprocity then removes their permutation modules. Summing over primitive characters in $J$ gives the second inequality of (3). If $\operatorname{ord}_p(2)$ is even, the order modulo every $p^j$ is also even. Its halfway power is the unique element of order two, $-1$. The two characters are therefore in the same $2$-Frobenius orbit, so their multiplicities in the rational finite-field module $A_K$ are equal. Each multiplicity must be at least one, yielding the first inequality in (3).

## A single stabilization field in all depths of a finite collection of odd cyclotomic towers

Every finite subfield $K\subset\mathcal K$ has odd degree and is unramified at $2$. The narrow Hilbert 2-class field of $K$ is unramified at every finite prime, whereas $K(i)/K$ ramifies at every dyadic place. Their intersection is therefore $K$. After composition with $K(i)$ the former gives an everywhere unramified abelian extension of $K(i)$ of the same degree. In particular
$$
 v_2 h^+(K)\le v_2 h(K(i)).
$$
Friedman's theorem, applied to the base $\mathbf Q(i)$ and the distinct odd primes $\mathcal P$, bounds the right-hand side independently of the depths. All finite subfields here are products of the finite layers in the individual towers, since these towers have pairwise coprime finite-layer degrees. Alternatively the odd-degree class transfer embeds a subfield's 2-class group into the rectangular layer's group. For the class-number result see E. Friedman, *Ideal class groups in basic $\mathbf Z_{p_1}\times\cdots\times\mathbf Z_{p_s}$-extensions of abelian number fields*, Invent. Math. 65 (1981/82), 425–440, [DOI](https://doi.org/10.1007/BF01396627). The narrow-field comparison also occurs with the possible intersection of order two in D. Dummit, E. Dummit and H. Kisilevsky, [Theorem 2](https://arxiv.org/pdf/1809.02185).

A fixed rational prime $\ell$ has only finitely many primes above it in $\mathcal K$. In the $\mathbf Z_p$ tower, $\ell=p$ is totally ramified, and $\ell\ne p$ has nonzero Frobenius projection in $\mathbf Z_p$ since $\ell^{p-1}$ is not $1$ as a rational integer. The decomposition subgroup projects to an open subgroup in each factor. A closed subgroup of a product of finitely many procyclic groups of *distinct* prime-power orders is the product of its projections, as can be checked in finite quotients. Hence the decomposition subgroup is open. Write
$$
 C_{\mathcal P}=\sup_{K\subset\mathcal K,\,[K:\mathbf Q]<\infty}
       \big(2\dim A_K+|S_K|-5\big)<\infty .
$$
Since the base has four independent Kummer classes and all transition degrees are odd, (1) bounds the total dimension of all new usual two-Selmer classes by $C_{\mathcal P}$. In particular a capitulating class of order $p^a$, for any $p\in\mathcal P$ with $B(\mathbf Q)[p]=0$, satisfies $p^a-1\le C_{\mathcal P}$. Indeed passage to its single $p$-tower suffices by restriction-corestriction on the remaining prime-to-$p$ degree, and the preceding rational rank lower bound applies there.

Restriction on two-Selmer groups in these odd-degree layers is injective and identifies the lower group with the invariants; the local Kummer conditions descend by restriction-corestriction. Their bounded dimensions have a maximum at a finite $K_0$. After $K_0$ every two-Selmer restriction is an isomorphism. The averages over the finite odd Galois groups split the Kummer sequence, in the sense that taking its trivial and complementary isotypical parts is exact. Thus no new rational rank and no complementary $\Sha[2]$ occurs. The same decomposition on $\Sha[2^\infty]$ gives no new two-primary class at any order, since any nonzero two-primary group contains an element of order two. Invariants descend by restriction-corestriction.

For integral point stability note that $B$ is non-CM: at $3$ its discriminant is divisible by $3$ and $c_4=17^2-48\cdot105$ is a $3$-adic unit, so its $j$-invariant is nonintegral. By Serre's open image theorem the entire torsion $B(\mathbf Q^{\rm ab})_{\rm tors}$ is finite. In detail the commutator contains $\mathrm{SL}_2(\mathbf Z_\ell)$ at all sufficiently large odd $\ell$, leaving no $\ell$-torsion. At each remaining $\ell$ the open image contains a principal congruence subgroup, whose commutators contain two opposite nonzero elementary transvections of sufficiently high level (commute diagonal elements with upper and lower unipotents). They can fix only a bounded finite subgroup of $B[\ell^\infty]$. Thus there is one exponent $t$ for the torsion in $\mathcal K$, and we may enlarge $K_0$ to contain that torsion. For $P\in B(\mathcal K)$ every $\operatorname{Gal}(\mathcal K/K_0)$-difference of $P$ is torsion by rational rank stability. Consequently $tP\in B(K_0)$. There are only finitely many cosets of $B(K_0)$ in its $t$-division preimage, since $B(K_0)$ is finitely generated and $B[t]$ finite. Enlarge $K_0$ one final time to contain representatives. Now $B(\mathcal K)=B(K_0)$ exactly, and the Kummer sequences with the proved stability of $\Sha[2^\infty]$ give simultaneous stability of $\mathrm{Sel}_{2^a}$ for every $a$.

Finally $H^1(\operatorname{Gal}(\mathcal K/\mathbf Q), B(\mathcal K))$ is finite. By inflation-restriction its two bounding terms are $H^1(\operatorname{Gal}(K_0/\mathbf Q),B(K_0))$, finite by the finite-group bound and finite generation, and continuous homomorphisms from $\operatorname{Gal}(\mathcal K/K_0)$ to $B(K_0)_{\rm tors}$, finite by topological finite generation. This is exactly the capitulation kernel on the full Weil–Châtelet group. The argument measures the restrictions of actual capitulating classes; existence of a tower principalizing an arbitrary original $\Sha[p^\infty]$ is a separate requirement. The constant $C_{\mathcal P}$ may depend on the set of primes.
