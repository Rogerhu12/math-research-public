# R2236 — One fixed old point represents every ordinary class-group quotient element by a single tame cup

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-fixed-old-point-represents-every-ordinary-class-group-quotient-element-by-a-single-tame-cup.md)。以下保留全部证明正文。

# One fixed old point represents every ordinary class-group quotient element by a single tame cup

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and fix the nontorsion point $P=(-6,3)$. Take a sufficiently large split prime $p$, any $m\ge1$, and $N=p^m$. Use $T,T'$ for the two CM lines over $K$, $t_m$ for the marked basis of $T_m=T/NT$, and $F_m=K(T_m)$. Write $\Delta$ for its tame group, $F_m^0=F_m^\Delta$ for its wild subfield, $A_m$ for the ordinary tame $\omega$-part of the $p$-class group, and $B_m=A_m/ZA_m$ for the quotient with the whole strict character group $D_m$ of [R2152](../notes/2026-12-11-the-entire-artin-matrix-of-a-single-division-slot-and-its-higher-jordan-layers.md). Let $S$ consist of the original places above $2,3,5,p,\infty$. Set $S_N=\operatorname{Sel}_N(E/\mathbf Q)$ and identify $D_m$ with its strict subgroup by restriction to $K$ and projection to $T_m$. In this proof the dual of a finite group of exponent $N$ uses values in $R=\mathbf Z/N$.

Given **any** $b\in B_m$, there is a positive-density set of rational primes $q$, with markings as specified below, having the following properties. The prime $q$ is split in $K$, acts as $-I$ on $E[N]$, and satisfies $N\mid q-1$. Let $\theta_q$ be a primitive $R$-valued Dirichlet character of conductor $q$, written additively. There is a $\Delta$-invariant character $\alpha$ on $F_m$, unramified outside the primes above $q$, such that
$$
 \operatorname{cor}_{F_m/K}\alpha=\theta_q|_K.
$$
Let $a_m(P)$ be the $\mu_N$-Kummer radical of the opposite slot of $P$ on $F_m$, contracted with $t_m$. The ordinary ideal class obtained from
$$
                   \alpha\cup a_m(P)
                  \quad\text{on }F_m[1/(S,q)]                       \tag{1}
$$
by the Kummer sequence and projection to $B_m$ is exactly $b$. In (1) both the ordinary ideal before projection, modulo $NA_m$, and the absence of a wild transfer factor are part of the assertion. The field $F_m$, the point $P$ and the radical $a_m(P)$ are the same for every target. Only the tame conductor and its markings vary. The conclusion includes $m=1$.

In the finite Frobenius family constructed in the proof the elements (1) are uniformly distributed in $B_m$ when the Frobenius representatives are marked. In particular the relative probability $\rho_m(p)$ that this ordinary norm-ideal class has zero projection is
$$
    \rho_m(p)=\frac1{|B_m|},\qquad
    |\Sha(E/\mathbf Q)[p^m]|\ \le\ \frac1{p^m\rho_m(p)}.           \tag{2}
$$
Uniformity is conditional on the indicated lower-field Frobenius, so (2) has no unknown factor for the size of the lower splitting field. It does not assert a lower bound uniform in $p,m$ for the probability on the left.

## One column of the genuine finite pairing

Outside a fixed finite set of $p$ the point $P$ generates a summand $R$ in $S_N$. Indeed it is primitive in the rank-two rational point lattice at these primes. Its cyclic subgroup is free over $R$, hence a summand even in $S_N$: a homomorphism into $R$ defined on a subgroup extends over any finite group of exponent $N$, by divisibility of $\mathbf Q/\mathbf Z$ and identification of its $N$-torsion with $R$. Fix $\mu:S_N\to R$ with $\mu(P)=1$. We write $P$ also for its finite Kummer class. By the same extension property, the character evaluation on a given $b$ in $D_m^\vee$ extends from $D_m$ to some $\lambda:S_N\to R$.

Represent the group $S_N$ additively by continuous cocycles. For a cyclic basis element $s$ of order $p^e$, take a cocycle with coefficients $E[p^e]$ and include it in $E[N]$. This is possible by the coefficient sequence and vanishing of rational $p$-torsion: the image of $H^1(\mathbf Q,E[p^e])$ inside $H^1(\mathbf Q,E[N])$ consists exactly of the elements killed by $p^e$. Its preimage satisfies the point condition locally, since its image in the local Weil–Châtelet group is the same. Take the same restricted-ramification groups throughout.

Write $e$ for the additive Weil pairing. Choose cochains, additive in $s$, with
$$
                          d f_s=e(s\cup P).                        \tag{3}
$$
All the cochains can be taken unramified away from $S$. Indeed the finite Kummer condition is isotropic everywhere, so the image of the cup in the Brauer group is zero by local-global injectivity. The intervening kernel $\operatorname{Pic}(\mathbf Z[1/S])/N$ is zero. For a row of order $p^e$ do this first at $p^e$ with $P$ reduced to that level, and include the resulting $\mu_{p^e}$ cochain in $\mu_N$. Compatibility of the Weil pairings gives (3) with the required order bound on the cochain. This justifies additivity for mixed elementary divisors. All these cocycles and cochains factor through one finite Galois quotient. The group cochain convention has $d f(g,h)=g f(h)-f(gh)+f(g)$.

Here is the local trace calculation at a candidate prime. Fix a Frobenius representative $\gamma$ acting as $-I$ on $E[N]$, with $s(\gamma)=0$ literally for every chosen cocycle. Suppose $\theta_q$ is locally zero at all finite members of $S$. For every $y\in D_m$ let $y_{\mathbf Q}$ be the corresponding rational strict Selmer class. It remains strict on adjoining $q$ to the removed places: the group $H^1(\mathbf Q_q,E[N])$ vanishes by local duality and Euler characteristic since the invariants of both the representation and its Weil dual vanish. In the chosen cocycles its restriction at $q$ is identically zero. With a primitive angular normalization one then has, up to a common sign,
$$
 \operatorname{tr}_{\mathbf Q,c}
        (y_{\mathbf Q,c}\cup\theta_q\cup P)= f_{y_{\mathbf Q}}(\gamma)
                         \quad\text{in }R .                         \tag{4}
$$
On the right use a fixed primitive $\zeta_N$ and its reduction at the marked prime to express $\mu_N$ in $R$. For (4) commute the middle factor to the front and consider the compact cup of $y_{\mathbf Q,c}$ with $P$. Its global component has primitive $f_{y_{\mathbf Q}}$ by (3). Subtract this global coboundary in the compact cone. The local terms are the restriction of that primitive minus the compact trivialization of $y_{\mathbf Q}$ cupped with $P$, up to the common cone sign. After pairing with $\theta_q$ all the old local terms vanish since the character splits there. At $q$ use zero for the trivialization, giving the unramified cochain value $f_{y_{\mathbf Q}}(\gamma)$. Local invariant against a primitive tame character is an isomorphism on this one unramified $\mu_N$-coordinate. Choose the generator of the Dirichlet order-$N$ quotient so that this map, including the common sign, is the chosen identification with $R$. This is possible because its inertia maps onto $R$. It can equivalently be normalized by the marked power-residue character of the cyclic residue group and the local Artin convention. The tame calculation uses the same cochain mechanism as the [split auxiliary-prime computation](../notes/2026-12-10-one-split-prime-attaining-the-full-selmer-order-in-both-tame-directions.md); (3) and (4) here apply directly to the column of an actual point at precision $N$.

The left side of (4) also equals the directed trace over $K$ using the first projection $y$ and the opposite projection $x_m(P)$. To check the factor, restriction doubles the full rational compact trace. Over $K$ the two same-slot Weil contractions vanish, and the remaining two summands have equal traces by complex conjugation, with the original Weil order retained in each. Division by two gives the directed trace. Both projections of the rational class are strict whenever the first projection is strict. This argument uses an invariant Dirichlet direction and its symmetric point pairing. In particular its point diagonal can be varied.

## A single commutator moves this column by any functional

Let $L_0=\mathbf Q(E[N])$. Let $W/\mathbf Q$ be a finite Galois splitting-test field containing $K(\mu_N)$, $F_m^0$, its conjugate, and the $N$th roots of a finite generating set of the units of $F_m^0$ and all their conjugates. Include the $N$th roots of the rational primes in $S$ and their conjugates. One may take precisely their Galois compositum. Over $K(\mu_p)$ this is a $p$-extension: the two wild subfields are Galois $p$-extensions, the additional cyclotomic layers have $p$-power degree, and over the compositum with $\mu_N$ the radical extensions and their conjugates have $p$-power degrees. Write $L_1=L_0W$.

Over $L_0$ the simultaneous evaluations of all the cocycles of $S_N$ fill
$$
                          \operatorname{Hom}_R(S_N,E[N]).          \tag{5}
$$
Restriction is injective by the central scalar $-I$ in the division image (the scalar lemma, since $2$ is invertible). The joint image over the division field is an additive subgroup stable under the group algebra of the division image. This algebra contains the matrix units: the split tame Cartan contains a diagonal element whose two eigenvalues differ by a unit, and complex conjugation interchanges its two lines. Thus in a split basis the joint image is two copies of one subgroup of $S_N^\vee$. Any proper such subgroup would annihilate a nonzero element of $S_N$ by finite abelian duality, contradicting injectivity of restriction. This proves (5) without assuming $S_N$ free.

The scalar $-I$ extends to $L_1$ as the identity on $W$: it fixes $K(\mu_p)$, and its order two forces its action on the intersection with the Galois $p$-extension there to be trivial. This lift centralizes $\operatorname{Gal}(L_1/L_0)$ by its action on $W$. Consequently (5) still holds over $L_1$: a loss would yield a nonzero quotient of the evaluation module on which the lift acts both by $-1$ and trivially. Using (5), adjust a lift of the specified scalar to make all $s(\gamma)=0$. The cochain values at that lift define an initial column in $S_N^\vee$.

On the kernel over $L_1$ all coefficient actions are trivial. For two elements with respective evaluation maps $s\mapsto\mu(s)v$ and $s\mapsto\nu(s)w$, take $v,w$ with $e(v,w)$ a generator, where $\nu\in S_N^\vee$. The commutator changes no cocycle evaluation. By (3) its modification of the $s$-entry of the column is, up to the adjustable common sign,
$$
                       \mu(s)\nu(P)+\nu(s)\mu(P).
$$
Indeed the two cross terms are the negative of $e(s(h_1),P(h_2))$ and the positive of $e(s(h_2),P(h_1))$; alternation of the Weil pairing gives the displayed **sum** after orienting $v,w$. The scalar acts trivially on $\mu_N$, and all cocycles vanish on the adjusted lift, so multiplying that lift by the commutator adds exactly this value. For any desired increment $\lambda'$ choose
$$
                \nu=\lambda'-\tfrac12\lambda'(P)\mu .
$$
Its displayed column is precisely $\lambda'$. Every increment in $S_N^\vee$ is therefore achieved with one commutator, including its value on $P$ itself. Unlike varying two short basis rows simultaneously at full precision, this use of a primitive full-order point incurs no extra elementary-divisor factor.

Chebotarev gives a positive-density set of primes with the prescribed marked Frobenius in the common governing field. Their action on $W$ is trivial. They avoid $S$, are split in $K$, and have $N\mid q-1$ by the determinant on $E[N]$. The rational primes in $S$ are $N$th powers modulo $q$, so the Dirichlet character of conductor $q$ splits at the old places. Equations (3)–(5) consequently prescribe (4) on all of $D_m$, including when $D_m$ has finite-level characters not lifted from an integral strict class.

More explicitly take the lower finite quotient recording $L_1$ and all simultaneous cocycle translations, and fix the lift of the scalar there on which these translations are zero. Over this element the lifts in the full finite governing quotient form a coset. The $f_s$ restrict to homomorphisms on its kernel and change by addition on this coset. The one-commutator calculation shows that the translation image is $S_N^\vee$. Thus the fibers of the column map have equal size, also after restriction to $D_m$. Here marked Frobenius probability means the Chebotarev distribution on elements: at an unramified rational prime give equal weight to conjugation by each element of the governing group, then condition on the fixed lower element. This convention amounts to choosing compatible markings of the auxiliary primes; it avoids treating separate angular generators as separate rational primes. Chebotarev makes the distribution uniform on the coset. Each specified element still gives positive natural density of underlying rational primes allowing the indicated markings.

## Integral transfer at the chosen conductor

The $p$-class group of $F_m^0$ is trivial. Its cyclic extension of $K$ is totally ramified at the unique connected prime and unramified everywhere else, by the one-slot CM character. To check the class assertion, the normal closure of a nontrivial unramified abelian $p$-extension at the top would be a finite $p$-extension of $K$ still unramified over the top. In this closure an inertia group at the connected prime maps isomorphically onto the downstairs cyclic group. All conjugate inertia groups generate the Galois group modulo its Frattini subgroup: otherwise there would be an everywhere unramified degree-$p$ extension of $K$, which has class number one. Their images there are the same cyclic line, hence the group is cyclic. In that cyclic group the quotient by inertia would again be everywhere unramified over $K$, a contradiction.

Write $q=\lambda\bar\lambda$ in $K$ and choose one prime of $F_m^0$ over each. They have degree one over the corresponding base places. On their local units prescribe the two tame characters of $\theta_q|_K$ under the degree-one identifications, and use zero at all other primes. These prescriptions annihilate global units: by the choice of $W$ the units reduce to $N$th powers at the selected primes. The ray class sequence and the prime-to-$p$ class number give an $R$-valued global character $\alpha^0$ on $F_m^0$ realizing the prescriptions and unramified away from these two primes. Its transfer to $K$ agrees with $\theta_q|_K$ on both inertia groups by the local norm and transfer compatibility for characters. The difference is everywhere unramified and $K$ has class number one. Restrict $\alpha^0$ to $F_m$ and multiply by $(p-1)^{-1}$ in $R$. The result $\alpha$ is $\Delta$-invariant and its transfer to $K$ is exactly $\theta_q|_K$. It has order $N$.

The class (1) has tame type $\omega$. The local Brauer invariants over members of $S$ vanish by the tame stabilizers of R2152. At a prime of $K$ above $q$, Frobenius on $T_m$ is the pure tame element $-1$. Thus its decomposition group in $F_m/K$ also has nontrivial tame character. This both kills the Brauer component and kills the permutation module of primes over $q$ after applying $e_\omega$. Kummer and Brauer local-global injectivity identify (1) with a unique class of $A_m/NA_m$ as in [R2232](../notes/2026-12-12-one-fixed-point-removes-the-old-line-from-the-ordinary-class-group-quotient-at-every-split-study-prime.md), this time with the extra $q$ included. Its projection $w_q(P)$ to $B_m$ satisfies
$$
 Y_y(w_q(P))=\operatorname{tr}_{K,c}(y_c\cup\theta_q|_K\cup x_m(P)).
$$
This is the same first-Chern-class and transfer calculation as in R2232; the unique compact lifts now include the two new places, where $H^0$ and $H^1$ of $T_m$ vanish. Formulas (4) and (5) therefore prove the target and distribution assertions. The projection depends only on $\theta_q$ and the fixed markings, even if the two primes of the wild field used to construct its transfer lift are changed.

An explicit ordinary representative uses the degree-$N$ cyclic extension of $F_m$ cut out by $\alpha$. For $f$ representing $a_m(P)$, write $(f)=\mathfrak d^N$ outside $S,q$. Choose $b'$ of norm $f$ and an ideal $\mathfrak c$ with $(b')=j\mathfrak d\,\mathfrak c^{1-\sigma}$ there. Up to the common determinant convention, $\operatorname{Nm}\mathfrak c$ represents (1). The local Brauer vanishing ensures existence of the norm, and the cyclic splitting-bundle argument in R2232 proves the formula, also without $\mu_N\subset F_m$. Projection from the $S,q$-inverted class to the ordinary component at the **base** is unique by the stabilizers above.

## Precision, the fixed radical field, and the numerical threshold

Every realization at precision $p^m$ is simultaneous at the smaller precisions. Corestrict its $\alpha$ from $F_m$ to $F_j$ and reduce the coefficients at $p^j$ for $1\le j<m$. The point radical reduces to the restriction of the smaller radical. The projection formula with norm on ideals carries its class to $w_{q,j}(P)$, representing the image of $b$ in $B_j$. The resulting downstairs characters still transfer to $\theta_q|_K\bmod p^j$. This assertion concerns one finite window.

Choose once the fixed field $J_m=F_m(f^{1/N})$ at this precision, using any one root. It has degree $N$ over $F_m$. Indeed over $\mathbf Q(E[N])$ the translation image (5) on the primitive point $P$ fills $E[N]$, so its contraction with $t_m$ gives all of $\mu_N$ on that field's absolute Galois group. The Kummer polynomial of $f$ is irreducible there and therefore over $F_m$. In $J_m$ the cup vanishes after inverting $S,q$, since the second factor is zero. Thus every element of $B_m$ has an ordinary lift in $A_m/NA_m$ whose extension to $J_m$ modulo $N$ is generated by primes above $S$ and this one $q$. The variable $q$ may be chosen from a positive-density set disjoint from any prescribed finite set. The deletion of $q$ in the radical field is important. At the base the stabilizer $-1$ removes the $q$-primes on the tame component. On the torsor of opposite division roots this Frobenius acts by an affine reflection with one fixed root and pairs of other roots. A degree-two branch over the base prime can have trivial first-slot decomposition group after this extension. Thus the same ordinary deletion at the root field does not follow from the base argument.

Finally (2) follows from the uniformity and the bound $|B_m|\ge p^m|\Sha(E/\mathbf Q)[p^m]|$ of [R2225](../notes/2026-12-12-a-height-bound-for-ordinary-artin-coverage-and-a-linear-multiplier-criterion.md). At $m=1$, $\rho_1(p)>p^{-3}$ would force $\Sha(E/\mathbf Q)[p]=0$, since its dimension is even for this rank-two curve by the established parity and Cassels–Tate pairing. At a fixed $p$, a strict inequality $\rho_m(p)>p^{-3m}$ at any $m$ excludes a positive divisible corank: that corank is even, and a corank at least two would already give $|\Sha[p^m]|\ge p^{2m}$. These thresholds involve the entire ordinary quotient. The construction supplies its exact distribution for each prime and precision. It leaves open the required uniform lower bound on the zero rate for infinitely many study primes.
