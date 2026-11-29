# R1080：原普通商晶体线的共轭与全局互反限制

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-29。

**本条结论已核清，主目标未完成。** 原HT(1,−p)晶体线由DDR/CEGM局部配方明确为L₁，真单位上两半线性类型给L∩cL=0；原regular二阶的商局部非零⇒奇部非零⇒通常全Sha[p∞]=0。usual有理Sel有非零p局部值时互反迫该商0且bq2 even，不能隐去此限制。

Take $K=\mathbf Q(\sqrt{-43})$, $E=389{\rm a}1$ and the original balanced system at $k=p+1$, $h=(p-1)/2$, $j=(p+1)/2$. Use the ordinary nonanomalous primes of R1080, inert in $K$, and the regular split starter $q$ of the odd second-derivative criterion. Write $F=K_p$, $k_F=\mathbf F_{p^2}$ and let $\mathbb F$ be the residual coefficient field containing $k_F$. Let $T=T(f_{p+1})(-h)\eta^{-1}$ be the original integral representation, $V=T/p$, and $W$ its rank-one ordinary quotient at $F$. Put $w=W/p$. If the first derivative vanishes, there is an implication for the genuine second coefficient:
$$
  {\rm pr}_w\,{\rm loc}_p(b_{q,2})\ne0
  \quad\Longrightarrow\quad b_{q,2}-cb_{q,2}\ne0
  \quad\Longrightarrow\quad \Sha(E/\mathbf Q)[p^\infty]=0 .
  \tag{1}
$$
As in the odd second-derivative criterion, exclude the finite exceptional set for the usual negative twist Selmer group. The first implication uses only the ordinary local representation, the finite local condition for the original geometric class, and the splitting of $p$ in the actual ring class layer.

### The local lattice

Use the Hodge–Tate convention in which the cyclotomic character has weight $1$. The ordinary quotient before twisting is unramified. The twisting characters have parallel weight $-h$ and opposite weights $j,-j$. Order the two embeddings of $F$ so that $W$ has labelled weights $(1,-p)$. Its residual character $w$ is the unramified ordinary quotient of $E[p]|_{G_F}$, by the original identification with $V$. The residual ordinary filtration is unique since its inertia characters are distinct. In the Tate-module convention $w({\rm Fr}_F)=\overline{a_p(E)}^2$, for arithmetic Frobenius. In particular $w$ is nontrivial, is different from the mod-$p$ cyclotomic character, and extends over $G_{\mathbf Q_p}$ through the actual residual ordinary quotient of $E[p]$.

Let $H^1_f(F,W)$ denote the inverse image of the rational crystalline extension space inside $H^1(F,W)$. This is a saturated rank-one lattice. Indeed $H^0(F,w)=0$ makes $H^1(F,W)$ torsion free, and the Bloch–Kato dimension formula gives one: precisely one labelled weight of $W$ is positive. The integral reduction injects $H^1_f(F,W)/p$ into $H^1(F,w)$ by saturation and the coefficient exact sequence. Denote its image by $L$.

Take any integral crystalline extension of $1$ by $W$. Twist it by the crystalline character with labelled weights $(p-2,2p-1)$ and with uniformizer image normalized to have residue $1$. Its reduction is trivial because the residual inertia exponent is
$$
  (p-2)+p(2p-1)=2(p^2-1).
$$
The two labelled weight pairs of the twisted extension are $(p-2,p-1)$ at the first embedding and $(p-1,2p-1)$ at the second. Thus its Serre weight, in the notation $V_{\vec d,\vec b}$ of Dembélé–Diamond–Roberts, is
$$
 \vec d=(p-2,p-1),\qquad \vec b=(1,p).
 \tag{2}
$$
In particular the upper endpoint $p$ in the second gap is retained. The local crystalline-lift weight criterion and the equality of the crystalline and Artin–Hasse weight spaces apply to this actual lift. The criterion here is local and requires no auxiliary global automorphy assumption. Dembélé–Diamond–Roberts §2.2 gives the lift criterion and §8.3 treats the scalar tame signature $(p-1,p-1)$. For (2), the positive embedding of the given subcharacter gives the additional $J=\{0\}$ in their table, while $J_{\max}=\{1\}$. The list (IIb$'_1$), (IIb$'_2$), (IIc$'$) shows that (2) can occur only on $L_1$. Calegari–Emerton–Gee–Mavrides, Theorem 3.5.3, proves the Artin–Hasse recipe used in that list; the local comparison for crystalline lifts and maximal $J$ is recalled in their §3.3 and in Dembélé–Diamond–Roberts §2.2. Since $L_1$ and the saturated image $L$ both have dimension one, $L=L_1$. Reversing the initial embedding order exchanges the indices.

### The residual conjugation

Let $M/F$ be the unramified splitting field of $w$, of degree prime to $p$, and let $l$ be its residue field. Local class field theory identifies the two-dimensional extension space after extending coefficients with the equivariant additive homomorphisms on $1+p\mathcal O_M$ modulo $1+p^2\mathcal O_M$. The valuation quotient is trivial under $\operatorname{Gal}(M/F)$, so contributes nothing since $w\ne1$. The order of the residue unit group is prime to $p$, and $p$th powers of principal units are precisely $1+p^2\mathcal O_M$. Formula (14) in Dembélé–Diamond–Roberts §8.3 gives the two lines on these actual units. With $G=\operatorname{Gal}(l/k_F)$, $\mu=w|_{\operatorname{Gal}(M/F)}$ in the arithmetic convention and $\widetilde\tau_i:l\to\overline{\mathbf F}_p$ extending $\tau_i$, generators have values proportional to
$$
 1-p[a]\longmapsto
 \sum_{g\in G}\mu(g)^{-1}\widetilde\tau_i(g a^p).
 \tag{3}
$$
Here the Artin–Hasse input has exponent one and may be replaced by its linear term modulo $p^2$; $-p$ is a common uniformizer choice. Formula (3) is $\tau_i\circ{\rm Frob}_p$-semilinear in the scalar $k_F$. Both generators are nonzero by their Lemma 8.1, and the semilinear types are distinct.

Take an arithmetic Frobenius lift in $G_{\mathbf Q_p}$ restricting to the nontrivial automorphism of $F/\mathbf Q_p$. Its action on $H^1(F,w)$ acts through the given extension of $w$ on the target and through inverse Frobenius on the argument of a unit homomorphism. The former is a scalar and the coefficient field stays fixed. The latter swaps the two $k_F$-semilinear types in (3). In particular $c_{\rm loc}L_1=L_0$ and $L\cap c_{\rm loc}L=0$. Two representatives of the nontrivial local coset act identically on cohomology, since their ratio is an inner action with its accompanying coefficient transport. The same coset computes restriction of the global action of complex conjugation at this unique place of $K$: adjust the global representative by an element of $G_K$ to preserve the fixed prime, then apply inner invariance globally. This uses the $\mathbf Q_p$-defined residual ordinary quotient; the characteristic-zero twist $W$ need not have an action of $c$.

### Application to the whole split layer

The prime $(p)$ is principal with rational generator and away from the conductor $q$, so its ring class Artin symbol is the identity. In particular the full ring-class coefficient system at $F$ has trivial regular action. On restricting the original Shapiro class the coordinates in the group-element basis are the original localizations at the individual primes over $p$, transported with coefficients. All are in the integral finite local condition: the geometric rational class satisfies the Bloch–Kato finite condition at each good $p$ place, and the integral condition is its full inverse image. Its projection to $W$ remains finite by functoriality. Equivalently the full ordinary projection lies in $H^1_f(F,W)\otimes_{\mathcal O}\mathcal O[C_q]$ before any residual $X$-operation.

After reduction and passage to $\mathbb F[X]/X^3$, all coefficients therefore belong to $L$. If $b_q=0$, the global socle equation gives locally $X^2{\rm pr}_w{\rm loc}_p(b_{q,2})$ in $H^1(F,w)\otimes_{\mathbb F}\mathbb F[X]/X^3$. The coefficient belongs to $L$. Ring-class inversion acts by $+1$ on $X^2/X^3$, and local conjugation carries its cohomological value to $c_{\rm loc}L$. A nonzero value thus has nonzero odd projection. The global reciprocity theorem for the odd second derivative gives (1).

One may choose a normal-basis generator $a$ of $l/k_F$ as a single residual unit probe after fixing the two embeddings. Indeed the nonzero $k_F$-linear twisted Frobenius sum $\sum_g\mu(g)^{-1}g$ takes a normal-basis generator to a nonzero vector when the values of $\mu$ lie in $\mathbf F_p^\times$, as they do for $w({\rm Fr}_F)=\overline{a_p(E)}^2$. Applying the same observation to $a^p$ shows (3) is nonzero there. Such a unit detects every nonzero vector of $L$. This statement specifies the residual integral local test; comparison of the rational modular-form logarithm with a primitive generator of the finite lattice, and nonvanishing of the complete left toric quadratic coefficient, require further input.

### Global reciprocity with a usual local Kummer line

Write $w^+=w^{-1}(1)$, the residual connected line of the original ordinary elliptic curve. The finite Kummer subspace of $H^1(F,V)$ is the image of $H^1(F,w^+)$, and this map is injective. Indeed $H^0(F,w)=0$. Good ordinary reduction and $\widetilde E(k_F)[p]=0$ imply surjectivity of the formal group onto $E(F)/pE(F)$. Division of any such formal point in its height-one formal group puts its Kummer class in the indicated image. Both spaces have dimension two over $\mathbb F$, by the local Euler characteristic and the absence of invariants of $w,w^+$. The same assertions over $\mathbf Q_p$ give one-dimensional spaces. In particular a formal point of parameter $p$ over $\mathbf Q_p$ supplies a genuine nonzero $c_{\rm loc}$-even local test, since the formal logarithm on $p\mathbf Z_p$ has derivative a unit and is an isomorphism there.

For any nonzero even class $y$ in $H^1(F,w^+)$ the annihilator of $y$ in $H^1(F,w)$ is a $c_{\rm loc}$-stable line. If it contained $L$, it would also contain the independent line $c_{\rm loc}L$. Hence it intersects $L$ trivially. The Weil pairing agrees with rank-one duality after projecting the first argument to $w$ and inserting $w^+$ in the second.

Suppose that a usual rational Selmer class has nonzero localization in $E(\mathbf Q_p)/p$ and that the second coefficient at the regular starter is defined. At every place of $K$ other than $p$, $b_{q,2}$ is unramified, or the entire local cohomology vanishes, as at $q$ and $389$. The socle injections defining it preserve unramifiedness at an unramified place: on inertia the ring action is trivial and the $X^2$ coefficient injects on $H^1$ there. Its global pairing with the rational Selmer class therefore has only the term at $p$; this term must be zero. The preceding argument forces $\operatorname{pr}_w\operatorname{loc}_p b_{q,2}=0$. Then $b_{q,2}$ lies in the usual Selmer group over $K$ because the kernel of that local projection is the finite Kummer space. Since the negative usual Selmer group is zero, $b_{q,2}$ is even. Conversely, odd nonvanishing of this coefficient forces a nonzero projection to $w$ by this same kernel argument, whether or not a rational Selmer class with nonzero localization has been chosen. Thus a nonzero odd second coefficient at a regular starter can occur only if the localization of the entire usual rational residual Selmer group vanishes. In particular both fixed independent rational points would have to be locally divisible by $p$. This additional restriction does not apply to detection of a nonzero even class at a good auxiliary prime.

[Dembélé–Diamond–Roberts, §§2.2 and 8.3, (13)–(14)](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/serre-weights-and-wild-ramification-in-twodimensional-galois-representations/58CBCE9CC2568B368ADA26B550AD5070). [Calegari–Emerton–Gee–Mavrides, §3.3 and Theorem 3.5.3](https://math.uchicago.edu/~emerton/pdffiles/explicitBDJ.pdf).
