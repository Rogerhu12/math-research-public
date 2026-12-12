# R2730 — A natural quotient of genuine elliptic units at every large prime and the ramification test for the whole principal series

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-natural-quotient-of-genuine-elliptic-units-at-every-large-prime.md)。以下保留全部证明正文。

# A natural quotient of genuine elliptic units at every large prime and the ramification test for the whole principal series

Let $E/\mathbb Q$ be non-CM with a rational point $T$ of order three. Put $K_p=\mathbb Q(E[p])$, $V=E[p]$, and $G=\mathrm{GL}(V)$. For all sufficiently large $p$, Serre's open image theorem identifies $\mathrm{Gal}(K_p/\mathbb Q)$ with $G$. We construct units away from the fixed set of bad primes of $E$. Their scalar-weight-one part has a **natural two-dimensional quotient at every sufficiently large prime**. If a usual $p$-Selmer class is locally nonzero at $p$, the same units realize the entire $(p+1)$-dimensional principal series. Both assertions apply on one fixed curve of rank at least two. The first assertion requires no hypothesis on the localization of rational points.

## The function and its values

Use a short Weierstrass equation $y^2=x^3+Ax+B$ over $\mathbb Q$. Let $\ell_T=y-sx-b$ be the tangent at $T$ and put $g(X)=-\ell_T(X)/\ell_T(-X)$. The tangent cuts the flex three times, so

$$
\operatorname{div}(g)=3[T]-3[-T],\quad g(-X)=g(X)^{-1},\quad g(O)=1.
$$

For $z=-x/y$ at $O$ we have $g=1+cz+O(z^2)$ with $c=2s\ne0$. A horizontal flex would make $x^3+Ax+B-y(T)^2$ a cube of a monic linear polynomial. Comparing its quadratic and linear coefficients gives $x(T)=A=0$, hence $j=0$. Discard the finite primes of nonintegrality of the model, the expansion, and $c^{\pm1}$ in local first-jet arguments.

For $p>3$ and $v\in V$ put $u_v=g(v)$. Every $u_v$ is a unit outside the bad places of $E$. Indeed, on the abelian scheme at a good place over $K_p$ its special fiber is irreducible and preserved by inversion, so the vertical coefficient of $\operatorname{div}(g)$ equals its negative. The section $v\ne0$ avoids both horizontal sections $\pm T$ on reduction. Away from $3p$ this follows by prime-to-residue-characteristic torsion injectivity. Above $3$, $v$ stays of order $p$, whereas the reductions of $\pm T$ have order dividing three. Above $p$, the reductions of $\pm T$ have order three and the reduction of $v$ has order dividing $p$. The value at $O$ is already $1$.

Let $M=\mathbb F_p[V-\{0\}]$ be the permutation module with basis $[v]$. The map $[v]\mapsto [u_v]$ is $G$-equivariant into $K_p^\times/K_p^{\times p}$. Denote its image by $U$. Let $M_1$ and $U_1$ denote the eigenspaces where every scalar $a$ acts by $a$, with idempotent $e_1=(p-1)^{-1}\sum_{a\in\mathbb F_p^\times}a^{-1}[aI]$. Only odd scalar weights occur in $U$ since $u_{-v}=u_v^{-1}$.

### The two possible nonzero images

The map $[v]\mapsto v$ gives the exact sequence
$$
0\longrightarrow \operatorname{Sym}^{p-2}(V^*)\longrightarrow M_1
 \longrightarrow V\longrightarrow0 .
$$
Indeed $M_1$ has dimension $p+1$, one dimension for every line in $V$. Embed a homogeneous polynomial $h$ of degree $p-2$ by $h\mapsto\sum_{v\ne0}h(v)[v]$. Evaluation is injective since the separate degrees are less than $p$. Every monomial of $h(v)v$ has total degree $p-1$, and summation over $\mathbb F_p^2$ vanishes in $\mathbb F_p$, including for the unmixed monomials. This identifies the kernel by dimensions. The displayed symmetric power is irreducible. The diagonal torus separates its monomials, and the two unipotent subgroups generate all monomials from any one by binomial expansion since the degree is less than $p$. The extension is nonsplit. In fact $\operatorname{Hom}_G(V,M)=0$ by Frobenius reciprocity: the stabilizer of $e=(1,0)$ acts on $V^*$ without fixed vectors, by its upper unipotents and $\operatorname{diag}(1,d)$. Thus every proper nonzero submodule of $M_1$ is the displayed kernel. As soon as $U_1\ne0$, the standard projection factors uniquely through $U_1$, and $U_1$ is either $V$ or $M_1$.

## Supersingular primes

Fix a good supersingular $p\ge5$ and a completion $K$ of $K_p$ at $p$. Serre's Proposition 12 gives tame ramification index $e=p^2-1$. In the height-two formal group all nonzero $v\in V$ have $v_p(z(v))=1/(p^2-1)$. This follows from the Newton polygon of $[p](Z)/Z$, whose constant term is $p$, whose first unit coefficient has degree $p^2-1$, and whose intermediate coefficients are divisible by $p$. The map $v\mapsto z(v)\bmod\mathfrak m_K^2$ is injective and $\mathbb F_p$-linear by the formal group law. Hence every product of powers of $u_v$ has first jet $c\sum_v n_v z(v)$. A principal unit which is a $p$th power has zero first jet, because its root has residue $1$. This proves directly that $U\to V$, $[u_v]\mapsto v$, is well-defined and onto.

We record the size of the local ramification. In any $p$-adic field $L$ of absolute ramification index $e$ containing $\mu_p$, a unit $1+d$ of depth one defines a degree-$p$ Kummer extension with sole upper and lower jump $pe/(p-1)-1$. Indeed $(1+Y)^p-(1+d)$ is Eisenstein, its root $Y$ is a uniformizer, and for $\sigma\ne1$ the difference $\sigma(Y)-Y$ has normalized valuation $pe/(p-1)$. At the supersingular prime the resulting jump is $p(p+1)-1$.

For comparison, $\#E(\mathbb F_p)=p+1$ and every nonzero class of $E(\mathbb Q_p)/p$ can be represented, after multiplication by a $p$-unit, by a point $P$ in formal depth one. Here the formal logarithm is an isomorphism on $p\mathbb Z_p$. A formal parameter $y$ of a $p$-division point of $P$ has $v_p(y)=1/p^2$ by the Newton polygon. Thus $K(y)/K$ has degree and ramification index $p^2$, with translations by $V$ as Galois group. In its normalized valuation $v(y)=p^2-1$ and $v(\sigma y-y)=p^2$ for every $\sigma\ne1$, by the formal addition law and the valuations of $z(v)$. If $\pi$ is a uniformizer of $K$, $\pi/y$ is a uniformizer upstairs and
$$
v\bigl(\sigma(\pi/y)-\pi/y\bigr)=2.
$$
The extension realizing the finite local condition has sole upper and lower jump $1$.

## Ordinary primes

Let $p$ be good ordinary. After some finite unramified extension $D/\mathbb Q_p$ the connected and étale parts of the ordinary finite flat group $\mathcal E[p]$ have respective forms $\mu_p$ and $\mathbb Z/p$. One obtains the first identification by Cartier duality, after trivializing the étale unramified characters. Put $L=D(\mu_p)$, $e(L)=p-1$, and let $C\subset V$ be the connected line. Then $C$ is rational over $L$. For $0\ne v\in C$ the height-one Newton polygon gives $v_L(z(v))=1$. The unit representing $e_1[u_v]$, formed with any integer lifts of its coefficients, has first jet $c z(v)$ in $L$. This follows from $z([a]v)\equiv a z(v)\bmod\mathfrak m_L^2$. Its radical extension over $L$ has jump $p-1$.

On the other hand $B=L(E[p])$ has upper ramification trivial above $1$ over $L$. Indeed the inverse image of a fixed generator of $\mathbb Z/p$ is a finite flat $\mu_p$-torsor over $\mathcal O_D$. The fppf Kummer sequence and $\operatorname{Pic}(\mathcal O_D)=0$ represent it by a unit of $D$. Removing a $p$th power of a Teichmüller unit makes it $1+d$ with $d\in p\mathcal O_D$. If $v_D(d)\ge2$ the unit is already a $p$th power in $D$, by its logarithm. If $v_D(d)=1$, a root minus one has $v_p=1/p$ by its Newton polygon. In the extension over $L$ of degree $p$, its normalized valuation is $p-1$, the difference from each nontrivial conjugate has valuation $p$, and $\pi_L$ divided by the root minus one is a uniformizer whose conjugate difference has valuation $2$. This proves the break bound for $B/L$. Consequently $e_1[u_v]$ cannot become a $p$th power in $B$, nor in $K_p$. The principal-series argument now supplies the natural quotient $U_1\to V$ also at every sufficiently large ordinary prime.

For the local comparison, rational three-torsion excludes anomalous primes for large $p$. Indeed $p\mid \#E(\mathbb F_p)$ would force $\#E(\mathbb F_p)=p$ by Hasse, whereas three divides $\#E(\mathbb F_p)$. Thus the nonzero local finite class is again represented up to a unit multiple by a rational formal point of depth one. A formal division root $y$ of this point with $v_p(y)=1/p$ exists by the height-one Newton polygon (take one of the $p$ roots in the open unit disc). Over $L$ it generates a totally ramified cyclic degree-$p$ extension since all connected translations are rational. Its jump is $1$, by the same uniformizer $\pi_L/y$ and the valuation of the connected translations. The full splitting field of the point over $L$ is the compositum of this field and $B$, and has upper ramification trivial above $1$ by the quotient property of upper numbering.

## Consequence for the usual local condition

Suppose $U_1=V$. The Kummer extension $K_p(\sqrt[p]{U_1})/K_p$ then has group $V^*(1)\simeq V$ by the Weil pairing. Its quotient map on the absolute Galois group of $K_p$ is equivariant, hence descends to a class $x\in H^1(\mathbb Q,V)$ by inflation-restriction. Indeed $H^i(G,V)=0$ in all degrees since the central element $-I$ acts by $-1$. The direction of Kummer duality here uses the equality $U_1=V$. From a mere surjection $U_1\to V$ one only obtains a copy of $V$ inside the Kummer Galois group.

At good $q\ne p$ the class is unramified by the unit property and good reduction, hence finite. At each fixed bad $q$, $H^1(\mathbb Q_q,V)=0$ for all sufficiently large $p$: the local torsion group contributes no $p$-torsion for such $p$, and local duality and the Euler characteristic give the assertion. At $p$ the class is outside the finite condition. At a supersingular prime any nonzero class in $U_1$ has nonzero first jet since $U_1\to V$ is an isomorphism. The local splitting field therefore has a degree-$p$ quotient of jump $p(p+1)-1$, which the finite extension of jump $1$ cannot contain. At an ordinary prime the splitting field over $L$ contains the root of a first-jet unit of jump $p-1$, while every finite class splits in an extension over $L$ of upper breaks at most $1$. This also distinguishes $x$ from zero.

For all sufficiently large $p$, $E(\mathbb Q_p)[p]=0$ by the reduction-order argument and torsion-freeness in formal depth one. Thus $H^1(\mathbb Q_p,V)$ has dimension two and its finite condition is a self-annihilating line. For any usual Selmer class $s$, global reciprocity applied to $s$ and $x$ makes their local pairing at $p$ vanish, as all other local contributions vanish. Since the localization of $x$ is outside the finite line, the localization of $s$ must be zero. We have proved
$$
\operatorname{loc}_p\operatorname{Sel}_p(E/\mathbb Q)\ne0
   \quad\Longrightarrow\quad U_1=M_1,\qquad \dim U_1=p+1 .
$$
In particular one rational point nondivisible in $E(\mathbb Q_p)$ suffices. The argument also determines why the natural quotient supplied by the first jets does not itself bound the unramified multiplicity or the strict part of the usual Selmer group.

## How many other scalar weights genuinely occur?

There is an unconditional lower bound at every sufficiently large $p$, independently of its reduction type. Put $F=\mathbb Q(E_{\mathrm{tors}})$, containing $\mathbb Q^{\mathrm{ab}}$ by the Weil pairings and Kronecker-Weber. Habegger's theorem gives a constant $c_E>0$ with $h(\beta)\ge c_E$ for $\beta\in F^\times$ outside the roots of unity. There is also a fixed $H>0$ such that $h(g(R))\le H$ at all torsion points where it is defined and finite. For example the height machine applied to an ample divisor $m[O]-g^*[\infty]$ for $m>3$ bounds $h(g(R))$ above by $m\hat h(R)+O(1)$ after a fixed normalization of the symmetric height.

Fix $0\ne P\in V$, choose $A=\lfloor\epsilon p^{2/3}\rfloor$ for a sufficiently small fixed $\epsilon>0$, and consider $g([a]P)$ for $1\le a\le A$, $3\nmid a$. All their subset products are distinct even in
$$
 F^\times/\bigl(F^{\times p}(\mathbb Q^{\mathrm{ab}})^\times\bigr).
$$
To see this, a collision gives a product of functions $f=\prod_{a\le A}g([a]X)^{n_a}$ with $n_a\in\{-1,0,1\}$ not all zero, $3\nmid a$ on its support, and $f(P)=u\beta^p$ with $u\in(\mathbb Q^{\mathrm{ab}})^\times$, $\beta\in F^\times$. For every $\sigma$ fixing $\mathbb Q^{\mathrm{ab}}$,
$$
 h(\sigma\beta/\beta)=p^{-1}h(\sigma f(P)/f(P))\le 2HA/p<c_E
$$
for large $p$. Thus $\sigma f(P)/f(P)$ is a root of unity in $K_p$. The image on $K_p$ of the group fixing $\mathbb Q^{\mathrm{ab}}$ is $\mathrm{SL}_2(\mathbb F_p)$, the commutator of $G$. It fixes all roots of unity in $K_p$. These ratios therefore define a character of $\mathrm{SL}_2(\mathbb F_p)$ in a group of roots of unity, and this character is trivial since $\mathrm{SL}_2(\mathbb F_p)$ is perfect for $p\ge5$. Transitivity gives $f(v)=f(P)$ at all $p^2-1$ nonzero $v\in V$.

The function $f$ is nonconstant. For the largest retained $a$, choose $X$ in the inverse image of $T$ under $[a]$ with prime-to-three part of exact order $a$. This can be done by adding a point of exact order $a$ to the unique order-three solution. No positive $a'<a$ sends $X$ to $\pm T$, so the divisor of $f$ is nonzero at $X$. Moreover $\deg f\le 3\sum_{a\le A}a^2<p^2-1$ with the stated choice of $\epsilon$. The constant fiber obtained above is impossible.

The cyclic scalar orbit of $[u_P]$ in $K_p^\times/K_p^{\times p}$ therefore has dimension at least $\#\{a\le A:3\nmid a\}/\log_2 p$. The scalar group splits over $\mathbb F_p$, so at least $r\gg_E p^{2/3}/\log p$ distinct odd weights occur. This further implies
$$
 \dim_{\mathbb F_p} U\ \gg_E\ p^{4/3}/(\log p)^2 .
$$
Indeed for each $1\le k\le p-2$ the scalar-$k$ component $M_k$ has irreducible kernel $\operatorname{Sym}^{p-1-k}V^*$ in its quotient onto $\operatorname{Sym}^k V$, given by $[v]\mapsto v^k$. Surjectivity follows from Vandermonde or binomial expansion. The polynomial-summation and monomial proofs above apply with complementary degrees $p-1-k,k$. The sequence is nonsplit by the same stabilizer argument: an invariant form of degree $k<p$ under the upper unipotents is a multiple of the $k$th power of the second coordinate, which scales nontrivially under $\operatorname{diag}(1,d)$. Here symmetric powers in degree $k<p$ identify with the dual of the corresponding symmetric power of the dual. Every occurring weight thus contributes at least $k+1$ dimensions, and the smallest $r$ positive odd weights contribute $r(r+1)$. This bound counts actual classes of units modulo $p$th powers.

## A fixed curve

One can take the first Eroshkin specialization $t=-11$ in Dujella, Peral and Tadić, §§5.1–5.2, whose reduced coefficients are $[0,100352409,0,-15100698522624000,0]$. They give three free generators and a rational point of order six. This curve has no complex multiplication. In their original model $y^2=x^3+a(t)x^2+b(t)x$, $a(-11)\equiv16\bmod 11$ and $11\mid b(-11)$, so $c_4=16(a^2-3b)$ is an $11$-adic unit while the discriminant is not. Its $j$-invariant is nonintegral. Taking twice a point of order six gives $T$. Elkies's theorem supplies infinitely many supersingular primes for this very curve, and the ordinary argument treats the other sufficiently large primes as well.

The dimensions above concern the radical space of units. A bound for the entire usual $\Sha(E/\mathbb Q)[p^\infty]$ still requires control of the classes that vanish on localization at $p$.

## References

- J.-P. Serre, *Propriétés galoisiennes des points d'ordre fini des courbes elliptiques*, Invent. Math. 15, Proposition 12 and the open image theorem. <https://doi.org/10.1007/BF01405086>
- N. D. Elkies, *The existence of infinitely many supersingular primes for every elliptic curve over $\mathbb Q$*, Invent. Math. 89 (1987). <https://doi.org/10.1007/BF01388985>
- P. Habegger, *Small height and infinite nonabelian extensions*, Duke Math. J. 162 (2013), Theorem 1. <https://arxiv.org/abs/1109.5859>
- A. Dujella, J. C. Peral and P. Tadić, *Elliptic curves with torsion group $\mathbb Z/6\mathbb Z$*, Glas. Mat. Ser. III 51 (2016), §§5.1–5.2. <https://arxiv.org/abs/1503.03667>
