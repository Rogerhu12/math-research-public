# R3166 — Exponent-three old fields with common integral point norms at every split study prime and descent to all real reflection fields

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-exponent-three-old-fields-with-common-integral-point-norms-at-every-split-study-prime-and-descent-to-all-real-reflection-fields.md)。以下保留全部证明正文。

# Exponent-three old fields with common integral point norms at every split study prime and descent to all real reflection fields

Let $E:y^2=x^3+225$, $E_0:y^2=x^3+1$, $K=\mathbf Q(\sqrt{-3})$, and fix the real cube roots in one embedding. Choose any $t\ge1$ distinct odd primes $\ell_i\equiv2,5\bmod9$ other than $5$, and set
$$
 H_t=K(\sqrt[3]{15},\sqrt[3]{\ell_1},\ldots,\sqrt[3]{\ell_t}),\qquad
 F_t=\mathbf Q(\sqrt[3]{15},\sqrt[3]{\ell_1},\ldots,\sqrt[3]{\ell_t}).
$$
Then $\operatorname{Gal}(H_t/K)=C_3^{t+1}$, and $F_t=H_t^{\langle c\rangle}$ for ordinary complex conjugation $c$. Write $K_{p,\infty}/K$ for the anticyclotomic $\mathbf Z_p$-extension for a split prime $p$, with $K_{p,j}$ its degree-$p^j$ layer. Use the compositum over **all** split rational primes $p\ge7$:
$$
                      \mathcal H_t=H_t\prod_{p\equiv1\bmod3}K_{p,\infty},
            \qquad \mathcal F_t=\mathcal H_t^{\langle c\rangle}.                \tag{1}
$$
There exist $2^{t-1}$ $\mathcal O_K$-independent points in $E(H_t)$ which are honest elliptic norms from **each** finite subfield of $\mathcal H_t/H_t$. There also exist $2^{t-1}$ $\mathbf Z$-independent points in $E(F_t)$ which are honest norms from **each** finite intermediate field of $\mathcal F_t/F_t$, with the field traces in these generally non-Galois extensions. They can be indexed by the odd subsets of $\{1,\ldots,t\}$. All have trace exactly zero to $K$, respectively $\mathbf Q$. Here $F_t$ is real in the chosen embedding and its other embeddings may be complex.

In particular the set of study primes in (1) is independent of $t$ and of the selected old conductors. Following any fixed infinite sequence of distinct allowed $\ell_i$, the points for a given support can be kept as $t$ grows. Thus the union contains a subgroup of infinite rank all of whose elements are honest norms from every finite product of the split study towers over that union. The fields at old level have relative exponent three for every $t$. No uniform assertion of indivisibility of all these points modulo all the study primes is required.

## The old modular points and their independent cubic characters

Use the isomorphism $f:X_0(36)\to E_0$ carrying the cusp at infinity to the identity, and let $\omega$ be a primitive cube root of unity in $K$. For each odd support $S$, put $N_S=\prod_{i\in S}\ell_i$. A result in the proof of [Cai, Shu and Tian, Theorem 1.1, Proposition 2.8 and the end of Section 2](https://arxiv.org/pdf/1412.1950) gives a choice of
$$
        d_S=\prod_{i\in S}\ell_i^{\epsilon_i},\qquad\epsilon_i\in\{1,-1\},
$$
for which the actual point
$$
  z_d=\sum_{\sigma\in\operatorname{Gal}(B_S/K)}
                          [\chi_d(\sigma)^{-1}]\,\sigma f(P_0)
      \quad\in E_0(K(\sqrt[3]{d}))^{\chi_d}                            \tag{2}
$$
has infinite order. Here $B_S$ is the ring class field of conductor $6N_S$, $P_0$ their genuine CM point on $X_0(36)$, and $\chi_d(\sigma)=\sigma(\sqrt[3]{d})/\sqrt[3]{d}$. Replacing some of the $\ell_i$ by their inverses to use the paper's $\ell_i^*$ changes only the signs allowed in this display. Their genus trace is nontorsion, their sum of (2) over the characters is a nonzero multiple of that trace, and the terms with a missing prime in the support are zero by the genuine inert Hecke relation. This supplies at least one term on each prescribed odd support. The source proves this nonvanishing on the fixed curve $E_0$ before any study-prime operation.

The cube classes of $15,\ell_1,\ldots,\ell_t$ are independent in $K^\times/(K^\times)^3$ by valuations at $5$ and the distinct inert primes $\ell_i$. This proves the field and fixed-field assertions above. The characters $\chi_{d_S}$ are distinct, since their nonzero supports are distinct. In the point space over $K$ modulo torsion the eigenspaces for these characters have direct sum by semisimplicity. Consequently the points (2) are independent over $\mathcal O_K$.

The isomorphism from $E_0$ to $E$ over $K(\sqrt[3]{15})$ sends $(x,y)$ to $(15^{2/3}x,15y)$. The transferred points $D_S$ are again independent, and their field characters are $\chi_{15}^2\chi_{d_S}$, using $[\omega](x,y)=(\omega x,y)$ on both curves. These characters are all nontrivial even on the factor at $15$ and remain pairwise distinct. Summing each actual point over $H_t/K$ gives zero as $1+\omega+\omega^2=0$ in the CM endomorphism ring.

## The study-prime trace survives the old weighted sum

Fix any split $p\ge7$. All $\ell_i$ are inert, so the old conductor $6N_S$ is prime to $p$. The good ordinary curve $E_0$ has unit root $\alpha\in\mathbf Z_p^\times$ of $X^2-a_p(E_0)X+p$. Follow one descending $p$-path above $P_0$, and at every depth apply the same old character sum as in (2). Carry out the distribution in the full ring class fields $B_{S,b}$ of conductors $6N_Sp^b$; the old tame factors need not be split separately.

Over $B_S$ the relative projective group is the split ratio group $(\mathbf Z/p^b)^\times$. Indeed the order-conductor exact sequence gives this quotient since the units of the nonmaximal old order are just $\{\pm1\}$. Its prime-to-$p$ subgroup has order $p-1$. The native $K_{p,b-1}$ is contained in $B_{S,b}$ by conductor divisibility from the ring class field of conductor $p^b$, and it is disjoint from $B_S$ by total ramification. The fixed field of that relative tame subgroup is therefore exactly $B_SK_{p,b-1}$, with no assumption that $p\nmid[B_S:K]$. Take the relative tame trace of the genuine descendant first, and then carry out the weighted sum over $\operatorname{Gal}(B_S/K)$ acting trivially on $K_{p,b-1}$. The result $A_b$ is an actual point of $E_0(K(\sqrt[3]{d})K_{p,b-1})$ in its old $\chi_d$-slot. This order of traces makes the old action canonical before applying any further wild trace.

At $b=1$ the two omitted horizontal edges carry the actions of the two prime ideals above $p$, inverse on the ring class group. Let $\xi=\chi_d(\operatorname{Fr}_{\mathfrak p})$ for either split prime, with the opposite choice inverting $\xi$. Removing these two edges, and subsequently the single backward edge, gives the fixed-curve recurrence
$$
 A_0=(p-1)z_d,\quad A_1=(a_p(E_0)-[\xi]-[\xi^{-1}])z_d,\qquad
                \operatorname{Tr} A_{b+1}=a_p(E_0) A_b-A_{b-1}
                    \quad(b\ge1).                                    \tag{3}
$$
Here $[\xi]+[\xi^{-1}]$ is the same rational integer $2$ or $-1$ on either CM slot. The Hecke action on the map normalized at infinity on $X_0(36)$ has no additive constant, since $T_p[\infty]=(p+1)[\infty]$. Equivalently, an additive constant would vanish under the nontrivial old projector. All sums and traces in (3) are integral.

Ordinary stabilization $Z_b=\alpha^{1-b}(A_b-\alpha^{-1}A_{b-1})$ gives a trace-compatible system in the completed lattices. Its bottom point is
$$
                 Z_1=\alpha^{-1}(\alpha-\xi)(\alpha-\xi^{-1})z_d,      \tag{4}
$$
where the symmetric product gives an unambiguous scalar in $\mathbf Z_p$. The formula is the [wild trace operator with both old horizontal edges](../notes/2026-12-13-honest-simultaneous-point-norms-from-the-product-of-the-ordinary-wild-towers-and-complete-local-surjectivity-at-short-inert-primes-over-one-fixed-old-field.md). Here it is a unit for **every** split $p\ge7$.

To see this, use the two rational cubic twists of $E_0$ with parameters $d,d^{-1}$, represented by $E_0^{(u)}:y^2=x^3+u^2$ for $u=d,d^{-1}$. They have good reduction at $p$. Over $K(\sqrt[3]{u})$ their isomorphism from $E_0$ is $(x,y)\mapsto(u^{2/3}x,uy)$. Its Galois cocycle is $[\chi_u^2]$. At a chosen split $p$-adic embedding the two ordinary unit eigenvalues of the two twists, one for each curve, are consequently $\alpha\xi$ and $\alpha\xi^{-1}$ in some order. One obtains this also by reducing at the chosen $\mathfrak p$ and acting on the unit-root line with the two reciprocal twisting characters. If either factor in (4) were nonunit, one twist would have unit root $1\bmod p$. Its trace would be $1\bmod p$, giving $p\mid\#E_0^{(u)}(\mathbf F_p)$. But $(0,u)$ is a rational point of exact order three on this twist and remains of that order at the good prime $p$. The group order would be a positive multiple of $3p$, whereas the Hasse bound gives $p+1+2\sqrt p<3p$ for $p\ge7$. This contradiction proves the unit assertion, including $\xi=1$.

Dividing the compatible completed system by the scalar in (4) therefore gives bottom $z_d$ itself. Passing to $H_t$ and applying the fixed isomorphism gives bottom $D_S$ on $E$. For a finite own layer $H_tK_{p,j}/H_t$ the quotient of point groups by the integral trace is killed by $p^j$. Consequently membership of $D_S$ in the $p$-completed trace image gives an honest algebraic preimage, including all torsion issues. This holds at every indicated $p$, regardless of the divisibility index of $z_d$ in its old Mordell–Weil lattice.

## All mixed fields and the genuine real subfields

The extension $H_t/K$ ramifies only at the fixed old primes $2,3,5,\ell_i$ (allowing a redundant $2$). Each split study prime is therefore independent of $H_t$, and its native wild tower is disjoint by total ramification. The product over the different study primes has Galois group $\prod_p\mathbf Z_p$ over $H_t$ by coprime degrees at finite levels. Its finite subfields are precisely products of primary levels. For such a product of degree $n=\prod_p n_p$, transport a preimage of $D_S$ at the $p$-layer to the product. Its total trace is $(n/n_p)D_S$. A Bézout combination, since the $n/n_p$ have greatest common divisor one, gives exactly $D_S$. This proves the simultaneous integral assertion over $H_t$. The same proof applies after passage to the union of the old fields, because any finite set of the points and any chosen own-level preimages are already defined at a finite old level and all the study towers remain disjoint over the old union.

Over $F_t$ complex conjugation preserves each transferred character space. Indeed it acts on the old cubic Galois group by inversion and on $\mathcal O_K$ by its nontrivial involution. From each $D_S$ the two actual points
$$
        D_S+cD_S,\qquad [\sqrt{-3}](D_S-cD_S)
$$
are $c$-fixed, and at least one is nontorsion since $D_S$ is. Choose such a $P_S\in E(F_t)$. Distinct support spaces remain independent, giving the claimed $\mathbf Z$-rank. These points are still universal norms over $H_t$ since conjugation and CM carry every construction into the same finite mixed field. They have zero trace to $\mathbf Q$: the conjugates of $P_S$ over $\mathbf Q$ can be represented by $\operatorname{Gal}(H_t/K)$ and the sum in its nontrivial cubic type vanishes.

For a finite mixed wild group $G$, the Galois group over $F_t$ of the corresponding top field $H_t\prod K_{p,j}$ is $G\rtimes\langle c\rangle$ with inversion action. Every intermediate subgroup containing $c$ is $(G'\rtimes\langle c\rangle)$ for $G'\subset G$, by multiplying elements in the conjugation coset by $c$. The same description at finite quotients handles all finite intermediate fields of $\mathcal F_t/F_t$. Let $J$ be such a reflected field of degree $n$ over $F_t$, and $\widetilde J=JH_t$. From an actual $Q\in E(\widetilde J)$ with $\operatorname{Tr}_{\widetilde J/H_t}Q=P_S$, the point $Q+cQ$ in $E(J)$ has trace $2P_S$ down to $F_t$. One may compute the trace in $J/F_t$ using all wild elements as coset representatives, which proves this identity also in the non-Galois case. The restriction of $P_S$ itself has trace $nP_S$. As $n$ is odd, a Bézout combination gives a genuine preimage of $P_S$ under this reflected trace.

Finally, for each fixed $t\ge2$ the entire short-prime local-surjectivity argument of the preceding wild norm theorem applies with this $H_t$ and the fixed conjugation-stable $\mathcal O_K$-span of the selected points. It gives complete two-slot local point surjectivity on every wild fiber above one $H_t$-place, at $\gg_{t,\lambda}P^{\lambda-1}/\log P$ short inert primes for almost every split $P<p\le 2P$ and $32/17<\lambda<2$. This horizontal supply concerns sizes of the auxiliary primes. The universal norm statement (1) itself has no exceptional split primes. The cubic points are in specified nontrivial old characters, so the construction leaves the original usual-primary finiteness over $\mathbf Q$ open.
