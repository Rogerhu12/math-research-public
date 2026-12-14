# R4412 — Eleven fixed inert Hecke operators separate the two genuine cubic Hida tangents at every large inert study prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-eleven-fixed-inert-hecke-operators-separate-the-two-genuine-cubic-hida-tangents-at-every-large-inert-study-prime.md)。以下保留全部证明正文。

# Eleven fixed inert Hecke operators separate the two genuine cubic Hida tangents at every large inert study prime

Let $K=\mathbf Q(\sqrt{-3})$ and $q=19,37$. Take the weight-one theta series of either nontrivial cubic ring-class character cutting out $H_q=K(\sqrt[3]q)$ over $K$. The two characters have the same induction. Write $g_{q,+},g_{q,-}$ for its two ordinary refinements in weight $1+s$ at a good rational prime $p$ inert in $K$. The sign labels their eigenvalues $+1,-1$ at weight one. We use the weight variable itself throughout. Set

$$
d_{q,\ell}=\tfrac12\left.\frac{d}{ds}
 (a_\ell(g_{q,+})-a_\ell(g_{q,-}))\right|_{s=0}.
$$

For **any eleven distinct fixed good primes** $\ell\equiv2\bmod3$, outside $p,19,37$, the two rows $(d_{q,\ell})_\ell$ have rank two over $\mathbf C_p$. This holds for every sufficiently large inert $p$ outside the chosen set. Such sets can be chosen with $\ell\equiv1\bmod 19\cdot37$. In this progression the same conclusion holds unchanged for the one-sided cubic theta series at either prime above each $q$ used in the original Fermat comparison. For either individual $q$, at most one good inert $\ell\ne p$ in the entire set of inert primes has zero derivative difference.

These are characteristic-zero assertions about actual good Hecke eigenvalues on the two ordinary branches. The study prime and the auxiliary primes play different roles.

## The two divisor coordinates in one cubic field

Put $F_q=\mathbf Q(\sqrt[3]q)$ with its real embedding, $c$ equal to complex conjugation and $\sigma$ a generator of $\operatorname{Gal}(H_q/K)$. We can use one $p$-adic embedding for both fields under which the local Frobenius acts as $c$. Indeed both real radicals have their unique roots in $\mathbf Q_p$ and $K_p$ is unramified quadratic. At any inert $\ell$ the polynomial $X^3-q$ has a unique root modulo $\ell$. The resulting degree-one prime of $F_q$ has a unique prime above it in $H_q$, with Frobenius $c$. Choose a fixed exponent $h$ of the ideal class group of $F_q$, and choose $t_\ell$ generating the $h$-th power of this degree-one prime. Define

$$
x_\ell=t_\ell^3/N_{F_q/\mathbf Q}(t_\ell),\qquad
y_\ell=\sigma x_\ell/\sigma^2x_\ell .
$$

The two vectors of their valuations at the three primes of $H_q$ above $\ell$ are $h(2,-1,-1)$ and $h(0,3,-3)$ up to a common reordering and the sign of the second vector. At every other finite prime they are units. Take a nontorsion norm-one unit $u\in F_q$, and write $y_u=\sigma u/\sigma^2u$. The numbers $u,y_u$ are multiplicatively independent modulo torsion. Conjugation fixes $u$ and inverts $y_u$; if $y_u$ were torsion, a nonzero power of $u$ would be fixed by $\sigma$ and would be a rational unit. In particular their $p$-adic logarithms are rationally independent. All logarithms here are of local units, so that the kernel on the algebraic numbers in question consists of roots of unity.

For the normalized $S_3$ theta series, Darmon–Lauder–Rotger, Theorem 2.3(b), identifies $d_{q,\ell}$ with one fixed nonzero linear functional $L_{q,p}$ applied to $(\log_p x_\ell,\log_p y_\ell)$. Also

$$
L_{q,p}(\log_p u,\log_p y_u)=0. \tag{1}
$$

Here is the normalization check. With $\psi$ the nontrivial projective cubic character, form the two projected logarithms of $z\in F_q^\times$ of norm one, using $\sum_{i=0}^2\psi^{-i}(\sigma)\sigma^i z$ in tensor notation and its image under $c$ on the **argument**. Their sum is $3\log_p z$. Their difference is $\pm(\omega-\omega^2)\log_p(\sigma z/\sigma^2z)$. This gives an invertible change of two coordinates. In these coordinates the DLR functional is the alternating determinant with the projected unit vector divided by the difference of the two unit entries. Its denominator is nonzero by the preceding independence. The projected logarithms of the normalized prime generator $t_\ell/h$ in tensor notation are those of $x_\ell$ divided by $3h$. The rational norm term is killed by the nontrivial cubic projector. The root-of-unity factor $\eta'_g(\tau_\ell)$ in DLR (30) is constant: the selected Frobenii at $p$ and at every $\ell$ are the same reflection $c$ in the actual $S_3$ representation. Changing the order of the branches changes the overall sign. This proves (1) and the common-functional assertion.

The one-sided conductor-$q$ inducing ray character $\xi$ differs from an anticyclotomic cubic character by a rational cubic Dirichlet twist: in character notation $\xi=(\xi\xi^c)^2(\xi/\xi^c)^2$. The product is the norm pullback of a cubic Dirichlet character of conductor $q$. The quotient cuts out $H_q$: it is the nontrivial anticyclotomic cubic character of ring conductor $q$ (the norm-one quotient of the split ray group at $q$ is cyclic). The Kummer field displayed above has precisely that conductor, since $q\equiv1\bmod9$ is a cube locally at $3$. Thus one may apply DLR to the rational standard $S_3$ representation, diagonalize its order-three subgroup after scalar extension, and twist the ordinary families back by the fixed Dirichlet character. The twist at $\ell\equiv1\bmod q$ is one, and the labeling of the two refinements at $p$ changes by at most a row sign. The field in this argument is the projective Artin field. The Fermat elliptic curve $y^2=x^3-432q^2$ has full two-division field $K(\sqrt[3]{2q^2})$.

## Simultaneous rank and the eleven-prime bound

For each selected $\ell$, stack the logarithm pairs for $19$ and $37$ into one four-entry column. All $44$ resulting logarithms are rationally independent even modulo the span of the logarithms of global units. More precisely, a rational relation with a combination of unit logarithms, after clearing denominators, gives a product which is torsion at the marked prime and hence torsion as an algebraic number. The fields $H_{19}$ and $H_{37}$ are linearly disjoint over $K$ by their different ramification. In their compositum the primes above the prime of $K$ over $\ell$ form a $3$ by $3$ array. The valuation of the product on this array is the sum of a function of each of the two coordinates. Both functions have sum zero. If their sum vanishes everywhere, each is zero. The two valuation patterns in each coordinate are linearly independent, so all four exponents at this $\ell$ are zero. This argument applies separately to all eleven primes.

Adjoin the two columns $(\log u_{19},\log y_{u_{19}},0,0)^t$ and $(0,0,\log u_{37},\log y_{u_{37}})^t$, in the same embedding. The four unit logarithms are rationally independent as well: an equality modulo torsion between products from the two fields descends, after a fixed power, to their intersection $K$, whose units are finite. The independence inside each pair was proved above.

The resulting $4$ by $13$ matrix has rank four. Otherwise the $p$-adic Waldschmidt–Masser theorem, in Dasgupta's Theorem 5.1, applies since $3<52/17$. It produces nonzero rational left and right subspaces of dimensions $a,b$ which pair to zero and satisfy $a/4+b/13>1$. Any vector of the right space involving a prime column precludes even one nonzero rational left vector by the valuation calculation. Hence $b\le2$. A nonzero linear combination of the two unit columns involves at least one pair of independent logarithms, so its rational left annihilator has dimension at most two. This contradicts the dimension inequality. Applying the block-diagonal map with rows $L_{19,p}$ and $L_{37,p}$ now gives rank two. By (1) both unit columns become zero. The eleven actual Hecke columns therefore supply this whole rank. In particular at most ten columns of the infinite normalized table can lie in any specified $\mathbf C_p$-line.

For one curve take its unit column and the two prime columns of any distinct inert primes. In this $2$ by $3$ matrix every nonzero rational left vector has a nonzero pairing with every nonzero rational right vector, by the two private divisors and unit independence. With $1<6/5$ the same theorem gives rank two. Thus the two prime columns cannot both lie in the kernel (1). More generally the rational relation space amongst the normalized derivatives on any finite prime set has dimension at most one: two independent relation vectors in the prime columns could replace the two individual prime columns in this argument.

## What the original projection reads

After $p$-depletion write $F(s)=(g_+(s)+g_-(s))/2$, $D(s)=(g_+(s)-g_-(s))/2$, so $F(0)=g^{[p]}$, $D(0)=0$. At inert good $\ell$, the derivative of the mean eigenvalue vanishes, and the derivative of its half-difference is $d_{q,\ell}$. Differentiating the genuine eigen-equations gives

$$
T_\ell(0)D'(0)=d_{q,\ell}g^{[p]},\qquad
T_\ell(0)F'(0)=-T_\ell'(0)g^{[p]} .
$$

The prime-to-$p$ weight-dependent Hecke operator is differentiated in the second identity. The norm-centered average which produces the original anticyclotomic logarithm uses $F'$. Applying a single auxiliary Hecke operator to $D'$ instead gives a multiple of the undeformed source; its original paired zero mass remains zero. The uniform independent columns above supply true nonzero first derivatives on the source. To conclude finiteness of a usual primary one still needs a mixed-period comparison in which those columns survive the original projection with an independently nonzero term.

## Sources

H. Darmon, A. Lauder and V. Rotger, *First order $p$-adic deformations of weight one newforms*, §2.2, (14)–(17), (21)–(26), Theorem 2.3(b), (30), and the $S_3$ example in §2.3. https://web.mat.upc.edu/victor.rotger/docs/DLR4.pdf

S. Dasgupta, *Ranks of matrices of logarithms of algebraic numbers I*, §5, Theorem 5.1, including the $p$-adic proof. https://msp.org/ent/2023/2-1/ent-v2-n1-p05-p.pdf

See also the December 14 note *One fixed norm-one sequence for each original Fermat cubic and the all-depth inert supercongruences equivalent to vanishing of its Rubin quadratic coefficient*, for the original normalized reading.
