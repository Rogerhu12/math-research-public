# A height bound for the positive contacts on the full original composite Cartan level

For a non-CM elliptic curve $E/\mathbf Q$, write $J=A/B$ in lowest terms, $B>0$, $T=A-1728B$, and $H=\log\max(|A|,B)$. Take any nonempty set of original nonsplit-normalizer primes greater than 37. Denote their actual quotient fields by $K_p$. For each choose an attained exponent $h_p\geq1$ and put
$$
 N=\prod p^{h_p},\qquad t=\omega(N).
$$
At level $p^{h_p}$ the action preserves an unramified quadratic Cartan up to the involution, with quotient character $\chi_{K_p}$. The choice includes the maximal exponents. For $q\nmid6N$ define
$$
 X=\sum_{v_q(A)>0,\;3\nmid v_q(A)}v_q(A)\log q,\quad
 Y_{\rm lin}=\sum_{v_q(T)>0,\;2\nmid v_q(T),\;q\ {\rm unramified\ in\ every}\ K_p}v_q(T)\log q.
$$
All sums over $q$ below are over rational primes. Set
$$
 d=2\left\lfloor {N/\sqrt2-2\over2}\right\rfloor,\quad
 C(H,d)={H\over12}+C_0+\log(d+H+20),\qquad G={d-2\over4},
$$
where $C_0$ is an effective absolute constant. We prove
$$
 G X\le 3\cdot2^{t-1}C(H,d),\qquad
 G Y_{\rm lin}\le 2\cdot2^{t-1}C(H,d).                       \tag{1}
$$
For one actual prime at its first level, put $N=p$, and let $Y_{\rm ram}$ use the other odd-contact terms, i.e. the primes ramified in $K_p$. Then
$$
 G Y_{\rm ram}\le(p+1)C(H,d).                               \tag{2}
$$
In particular, uniformly as an actual $p\to\infty$,
$$
 {X\over H}+{Y_{\rm lin}\over H}=O(1/p),\qquad
 {Y_{\rm lin}+Y_{\rm ram}\over H}\le {\sqrt2\over3}+o(1).     \tag{3}
$$
The integer $d$ in (3) is $d(p)$, so the excluded primes are just $2,3,p$.

Here are consequences for the original Serre problem with unconstrained positive-contact supports and arbitrary original $K$. For $m\ne0$, let $c_3(m)$ and $c_2(m)$ be the positive cube-free and squarefree remainders, respectively: $|m|=c_j(m)u^j$ with $v_\ell c_j(m)\in[0,j-1]$. Fix $\delta>0$. There is an effective absolute bound depending on $\delta$ for all original exceptional primes as soon as either
$$
 \log c_3(A)\ge\delta H
 \quad\hbox{or}\quad
 \log c_2(T)\ge(\sqrt2/3+\delta)H.                           \tag{4}
$$
In particular all non-CM curves with integral cube-free $J$, and all with integral squarefree $J-1728$, satisfy absolute Serre uniformity. The nonintegral case is included whenever its height satisfies either displayed condition. For a single prime with fixed quotient field $K$ one can replace the coefficient $\sqrt2/3+\delta$ by $\delta$ at the cost of a bound depending also on $K$. For the full composite level the contribution to $\log c_3(A)$ outside $6N$ is bounded by (1); this retains every original exponent on the same curve, even when the quotient fields differ. In particular for $N=P(E)$ and any $\epsilon>0$, $N^{1-\epsilon}(X+Y_{\rm lin})\ll_\epsilon 1+H$. The quantities $X,Y_{\rm lin},Y_{\rm ram}$ count full valuations at positive contacts, not just their radicals.

The comparison of a torsion graph with an automorphism after reduction, and the use of its evaluation determinant, were proposed by Lucas Hamada in the independent manuscript *ABC implies Serre's uniformity conjecture*, Dec. 2026, §§2–6. Its identifier on its own platform is distinct from the arXiv record with the same digits. The argument below reconstructs the needed order-zero estimate, using the published Moret–Bailly/Bost slope formula directly. It also proves the composite-level assertion, the orientation count for a composite, and the applications (4). The graph degree bound for a nonsplit module and the height bound for each prime alone in R1838 do not supply the positive-contact estimates. R2106 has the extra positive-square $c_4$ hypothesis, R2053 a signed local numerator identity. No ABC inequality or estimate on solutions of $a+b=c$ enters.

## 1. An injective evaluation at the actual graph

Write $R_N=\mathbf Z/N$. Let $\gamma\in\mathrm{SL}(E[N])$ have characteristic polynomial $x^2-sx+1$, where $s$ equals $-1$ or $0$ in $R_N$. Require the reduction of $\gamma$ to be nonscalar at every $p\mid N$. Set $D_0=\{0\}\times E+E\times\{0\}$, $\Gamma=\{(u,\gamma u):u\in E[N]\}$ in $X_0=E^2$, and $L=\mathcal O(dD_0)$ rigidified at the origin (tensor by the inverse of the origin fibre). The characteristic-zero evaluation $H^0(X_0,L)\to\bigoplus_{x\in\Gamma} L(x)$ is injective. The statement is geometric, so extend scalars to an algebraic closure. We supply the numerical divisor argument, including the composite congruence.

Let $\pi:X_0\to Y=X_0/\Gamma$ and factor $[N]=\psi\pi$. Numerically a line bundle on $X_0$ corresponds to a symmetric integral matrix via the product principal polarization and $M\mapsto\phi_M$. Indeed $\operatorname{End}E=\mathbf Z$, duality is transposition, and the two axes and the pullback of $[0]$ by addition give an integral basis. Their intersection numbers give the self-intersection $2(ac-b^2)$ for the matrix with diagonal $a,c$ and off-diagonal $b$. For any integral curve $D$ on $Y$, $\phi_{\pi^*D}$ kills $\Gamma$, since translation by its elements leaves the quotient map fixed. Hence $a+b\gamma=b+c\gamma=0$ on $E[N]$. In each local factor, $1,\gamma$ stay linearly independent modulo $p$ and therefore extend to an independent direct summand in $M_2(\mathbf Z/p^{h_p})$ (some two-coordinate minor is a unit). Thus the matrix has the form $N\left(\begin{smallmatrix}u&v\\v&w\end{smallmatrix}\right)$.

In addition $u+w+sv=0\bmod N$. To see this use the commutator pairing of a line bundle whose translations by $\Gamma$ lift to its theta group. The pullback from $Y$ has commuting lifts, so its commutator on $\Gamma^2$ is trivial. The commutator of $\mathcal O_E(N[0])$ on $E[N]$ is the primitive Weil pairing or its inverse according to convention. Its pullbacks from the two projections and the addition map have respective exponents $1,\det\gamma,\det(1+\gamma)$ on $\Gamma$. Raising these bundles to powers $u-v,w-v,v$ gives the correct numerical class; a $\operatorname{Pic}^0$ factor has trivial commutator. This proves the claim since $\det(1+\gamma)=2+s$ and the Weil pairing is perfect over $R_N$. The use of the same integer $s$ in all factors is essential here.

The matrix after division by $N$ is positive semidefinite (intersection with translated elliptic curves of rational slope is nonnegative). Its trace $\nu=u+w$ is positive. Thus $|v|\le\nu/2$ and $\nu+sv$ is a positive multiple of $N$ at most $3\nu/2$. In particular $\nu\ge2N/3$. Let $M_Y=\psi^*\mathcal O(D_0)$. Intersections after pullback give
$$
 M_Y\cdot D=N\nu,\qquad D^2=2(uw-v^2)\le\nu^2/2 .
$$
For $\mu=\mathrm{mult}_0 D\ge1$ we have $D^2\ge\mu(\mu-1)$: blow up at zero, use adjunction (the arithmetic genus drops by $\mu(\mu-1)/2$), and observe that the normalization has genus at least one, as an abelian variety contains no rational curve. Therefore $\nu\ge\sqrt2(\mu-1)$. If $\mu\ge\sqrt2N/3$, this yields $N\nu\ge(\sqrt2N-3)\mu$; if $\mu\le\sqrt2N/3$, the same inequality follows from $\nu\ge2N/3$. It holds also for $\mu=0$ and extends by addition to effective divisors. The divisor of a nonzero section vanishing at every point of $\Gamma$ pushes forward to an effective divisor with multiplicity at least $N^2$ at zero ($\pi$ is étale) and intersection $2dN^2$ against $M_Y$. This is impossible for $d<N/\sqrt2-3/2$. In particular the specified $d$ works. Riemann–Roch on the two factors gives $\dim H^0(X_0,L)=d^2$.

## 2. A determinant of values at torsion sections

Use a number field large enough for the whole torsion under consideration and for semistable reduction, enlarged to a Galois extension when counting its primes. Bost's Moret–Bailly model theorem for a symmetric rigidified ample bundle and a prescribed finite set of points gives a model $(\mathcal X,\mathcal L)$ on which those points are sections. Write $\mathcal V=\pi_*\mathcal L$ here for the sections over the arithmetic base, with the $L^2$ metric for Haar probability. The torsion fibres have normalized Arakelov degree zero. The normalized slope of $\mathcal V$ is
$$
 -\tfrac12 h_F(E^2)+\tfrac14\log\bigl(d^2/(2\pi)^2\bigr)
       =-h_F(E)+\tfrac12\log(d/(2\pi)).
$$
The formulas and base-change compatibility are Bost, *Intrinsic heights of stable varieties and abelian varieties*, §4.3.2, Thm. 4.10, as stated with all four properties in Pazuki, *Theta height and Faltings height*, BSMF 140 (2012), Thm. 3.4(i)–(v), [published article](https://www.numdam.org/articles/10.24033/bsmf.2623/). We use the arbitrary-semistable-reduction form of that theorem, which allows the given torsion points in the model; the good-reduction-only version would be insufficient here. A change of standard Faltings normalization changes only $C_0$.

At the places where $E$ has obtained good reduction we may and do use the smooth proper elliptic model on each factor. Here is the compatibility of the lattices used below. On the product abelian scheme the algebraic extension is $\mathcal O(dD_0)$ tensored by the inverse of its origin fibre. The theorem of the cube extends on this scheme: the trivialized cubical relation on its generic fibre has a vertical divisor, locally a multiple of the sole special fibre, and the rigidification at the zero section makes that multiple zero. The same uniqueness applies to a rigidified line-bundle comparison. This model has finite flat polarization kernel also for the square of $\mathcal L$ (indeed the kernel is the whole $2d$-torsion), and every marked point extends by properness. Thus it satisfies the finite-place Moret–Bailly conditions. To enforce this model at any chosen finite collection of good places, glue it to an existing Moret–Bailly model. Both generic identifications, their bundles, rigidifications, sections and cubical data agree on an open base obtained by removing finitely many primes, by spreading out. Around each of the chosen primes use the proper model on an open disjoint from the other removed primes and glue on the common open. All the required conditions are local on the arithmetic base. Alternatively equality of the resulting section and fibre lattices is the independence statement in Thm. 3.4(iii). After a further base extension Thm. 3.4(iv) identifies the section lattices isometrically. In particular local Smith valuations can be computed on the good model and divided by the ramification index.

From §1 select $d^2$ graph points giving an invertible matrix over the number field, once for all its places. Its determinant is a nonzero map from $\det\mathcal V$ to the tensor of the selected fibres. All finite local determinant orders are nonnegative by evaluation of integral sections. At any finite place its order is at least the sum of the Smith exponents of the **full** evaluation on $\Gamma$, since this sum is the valuation of the ideal of maximal minors. Thus a local lower bound on that sum holds simultaneously for our single determinant, with no need to choose new rows at different primes.

At a complex embedding write $E(\mathbf C)=\mathbf C/(\mathbf Z+\tau\mathbf Z)$ in a fundamental domain, $y=\Im\tau$. For every row evaluating at $x\in E^2$ the norm as a functional for the $L^2$ source norm is at most $C(d+y)$ for a numerical $C$. In holomorphic frames on the polydisc centered there the squared fibre metric is $\exp(-\pi d(|z_1|^2+|z_2|^2)/y)$ with frame norm one at its center. This follows by removing the real part of a holomorphic function from the log metric with the specified invariant curvature. Use in each factor the radius $\rho=\frac14\min(1,\sqrt{y/d})$. The disc is embedded (the shortest nonzero period has length one), the metric is $\ge e^{-\pi/8}$ and probability Haar measure is Euclidean volume divided by $y^2$. The mean-value inequality in two discs gives a functional norm at most $e^{\pi/16}y/(\pi\rho^2)\le 16 e^{\pi/16}\max(y,d)/\pi$. Hadamard's inequality bounds the determinant norm by this to the $d^2$ power.

The normalized degree formula for this nonzero morphism now gives
$$
 \sum_{v\ {\rm finite}}\frac{[F_v:\mathbf Q_q]}{[F:\mathbf Q]}\,
    \frac{s_v}{e_v}\frac{\log q}{d^2}
 \le h_F(E)-\tfrac12\log(d/(2\pi))
       +\log(16e^{\pi/16}\max(y,d)/\pi)                        \tag{5}
$$
where $s_v$ denotes the sum of full-matrix Smith exponents. To check the sign, the normalized sum of the determinant orders equals the degree of the target line minus that of the source plus the average logarithm of its archimedean norm. The target degree is zero. All conjugates of the rational invariant $J$ have the same fundamental-domain $y$ (including boundary equivalences).

In the normalization $\|dz\|^2=y/\pi$, use $Q=e^{2\pi i\tau}$ and $\Delta(Q)=Q\prod_{n\ge1}(1-Q^n)^{24}$. The product formula on the discriminant relative to any rational invariant differential, using the semistable local models, gives $12h_F(E)=\log B-\log(|\Delta(Q)|y^6)-6\log(4\pi)$. An alternative standard normalization has an additive absolute constant. The inequalities $12h_F(E)\le H+O(1)$ and $y\le H+20$ follow directly. For $y\le2$ use compactness on $\sqrt3/2\le y\le2$ and the convergent product, and for $y>2$ use $|j|\gg |Q|^{-1}$ from $E_4=1+240\sum\sigma_3(n)Q^n$, $|\Delta(Q)|\asymp |Q|$. All implied constants are effective, since $|Q|\le e^{-\pi\sqrt3}$ and the tails are bounded by geometric series. This proves the upper bound $C(H,d)$ in (5), with a fixed computable $C_0$.

## 3. The local determinant divisor at a positive contact

Work over the integers of a strictly henselian unramified local field at $q\nmid6N$; all arguments descend to finite extensions. For a minimal short equation $y^2=x^3+ax+b$ at a potentially good place write $n=v_q(\Delta)$. If $q$ is counted in $X$, then $v_q(b)=n/2$ and $v_q(J)=3v_q(a)-n$ is a positive integer not divisible by 3. If $q$ is counted in either $Y$, then $v_q(a)=n/3$ and $v_q(J-1728)=2v_q(b)-n$ is odd and positive. The equalities follow from the discriminant formula since $q>3$. Put $e=12/(12,n)$ and $u=en/12$. Adjoin $z$ with $z^e=q$ and change $x=z^{2u}x', y=z^{3u}y'$. This gives a discriminant-unit equation. In the cubic-contact case $e=3$ or 6 and its constant term is the unramified unit $q^{-n/2}b$. Its linear coefficient vanishes modulo $z^m$ for
$$
 m=e\,v_q(J)/3.
$$
In the quartic-contact case $e=4$, the linear term has unramified unit coefficient $q^{-n/3}a$, and the constant term vanishes modulo $z^m$ for $m=e\,v_q(J-1728)/2$. In particular both $m$ are integers.

Inertia sends $z$ to $\zeta_e z$. On the new coordinates the descent is the coordinate automorphism with factors $\zeta_e^{2u},\zeta_e^{3u}$ composed with the coefficient Galois action. On the special fibre this automorphism has order $e$ as $(u,e)=1$. Its action is faithful on every $E[p]$ in question: the nonidentity automorphisms among these multiplications have at most four geometric fixed points. On the truncated model modulo $z^m$ the curve agrees with the unramified equation obtained by dropping the vanishing coefficient. Its $N$-torsion is finite étale and all its sections are defined over the strictly henselian unramified base. Consequently the coefficient action is trivial on the reduced torsion sections, and the **same** generator on all factors acts on $E[N]$ as the indicated group automorphism on these sections modulo $z^m$. At a cubic contact take an order-three generator of inertia or its inverse, squaring an order-six generator when necessary. Its characteristic polynomial is $x^2+x+1$ in every factor (for instance use the order-three CM action after good reduction and finite étale specialization). At a quartic contact take a generator or its inverse; its square is $-1$ and its polynomial is $x^2+1$. It is nonscalar modulo every $p$, since its determinant is one, its order is $3$ or $4$, and a determinant-one scalar over $\mathbf F_p$ has order at most two. In each case the two simultaneous inverse generators are distinct.

We give the finite-place estimate on the proper good product model over a discrete valuation ring with uniformizer $z$. Let $Z$ denote the graph of the automorphism on the residue abelian surface, and $I$ the ideal of its graph in the truncated model viewed inside the proper model. Locally $I=(z^m,g)$, where $\bar g$ is a nonzerodivisor cutting out $Z$; this follows by pulling back the zero section under the smooth difference map over the truncated base. Off $Z$ the ideal is the unit ideal. The dimension on the special fibre is, for $0\le j<d/2$,
$$
 h^0(L_s(-jZ))=d^2-2jd,\qquad H^1(L_s(-jZ))=0.
$$
Indeed use the automorphism on one factor to turn $Z$ into the diagonal. The numerical class of $L_s(-jZ)$ is $(d-2j)(D_1+D_2)+j\,\mathrm{add}^*[0]$, which is ample, with self-intersection $2(d^2-2jd)$. This equality may also be seen by the theorem of the square for the sum and difference maps. The symmetric ample bundle has no higher cohomology: pull back along multiplication by arbitrarily large integers prime to the characteristic, split the pullback on cohomology by normalized trace, and apply Serre vanishing to the corresponding high tensor power. Riemann–Roch gives the dimension.

For each $b$ with $1\le b<d/2$, global sections of $I^b\mathcal L$ reduce onto $H^0(L_s(-bZ))$. To verify the lifting, set $F_i=(I^b:z^i)\mathcal L$ for $0\le i\le mb$. Its image in $\mathcal L_s$ is $L_s(-(b-\lfloor i/m\rfloor)Z)$. In fact local generators for the colon ideal are $z^{\max(m(b-j)-i,0)}g^j$ for $0\le j\le b$: to divide by one more $z$, combine the terms whose $z$-exponent is zero into a single multiple of the smallest corresponding power of $g$, and reduce modulo $z$. The multiplier is itself divisible by $z$ since $\bar g$ is regular. This proves the generator formula inductively. The kernel of reduction on $F_i$ is $zF_{i+1}$. At $i=mb$ one has $F_i=\mathcal L$, with $H^1=0$ by the special-fibre vanishing, properness and Nakayama. The short exact sequences for the kernels and images then prove the surjectivity and $H^1(F_i)=0$ in descending order, including $i=0$.

At every graph section its evaluation sends $I$ into $(z^m)$, hence sends $I^b\mathcal L$ into $(z^{mb})$ in the whole target. These sections span a space of dimension at least $d^2-2bd$ upon reduction into the source lattice modulo $z$ (already so in $H^0(L_s)$). In Smith bases this forces at least that many invariant factors to have valuation $\ge mb$. Sum that lower bound for the $m$ successive indices $m(b-1)<i\le mb$ for each $b$. The sum of all invariant-factor valuations is at least
$$
 m\sum_{1\le b<d/2}(d^2-2bd)=m\,d^2\,{d-2\over4}=m d^2G.   \tag{6}
$$
This computation remains valid after finite extension of local fields, with $m$ multiplied by the relative ramification index. Local freeness of the sections and restrictions on the proper model follows from the same special-fibre vanishing. After enlarging the unramified base and then passing to a common extension with the Moret–Bailly field, ratios $s_v/e_v$ in (5) are unchanged. Thus a prime above $q$ where our chosen $\gamma$ is one of the two true inertia generators contributes at least $(m/e)G\log q$ times its normalized local degree to (5). The field can be chosen Galois and to contain all relevant roots of unity and good models. One can equivalently do the local computation after a compositum with these local extensions, since the comparison uses normalized valuations.

## 4. The orientations, the two remainders, and the remaining indices

For each factor of $N$ write its unramified quadratic Cartan algebra as $\mathcal O_{p^2}/p^{h_p}$. Its norm-one subgroup contains exactly two elements of order three when $p\equiv2\bmod3$, and none otherwise. This follows by reduction, since its reduction kernel is a $p$-group, Hensel lifting the two simple roots of $x^2+x+1$; in the case $p\equiv1\bmod3$ the nontrivial scalar roots do not have norm one. Every determinant-one element of the normalizer outside the Cartan has square $-1$, since it is $a$ times conjugation with $\det=-\mathrm N(a)$. Therefore at a cubic contact both generators belong to every Cartan. If one component has no such elements, there are no such $q$. Otherwise take the $2^t$ tuples of root choices; identify a tuple with its global inverse. Each tuple is a qualifying $\gamma$ in §1. For a given place over $q$ the two inverse choices form a single pair in this set. For the representative of that pair, (6) contributes $v_q(J)G\log q/3$ times the normalized local degree at the place. Apply (5) to one representative for each of the $2^{t-1}$ pairs and sum. At **each** place the two simultaneous inverse generators are counted by precisely one representative, even if the representative changes from place to place. The local degrees total one over each rational prime. This gives the cubic inequality without independence of the $K_p$. If the quotient fields all equal $K$, conjugation acts simultaneously via $\chi_K$ on all components, so in that case the representative can actually be chosen the same above the given rational $q$.

At a quartic contact unramified in every $K_p$, both true inertia generators are Cartan elements in every component. There are now exactly two possible norm-one square roots of $-1$ when $p\equiv3\bmod4$, and none otherwise. The same pair argument with depth $v_q(J-1728)/2$ proves the second inequality in (1). The determinant, trace and simultaneous sign are established for the actual inertia. We have not assumed the existence of a global order-three or order-four endomorphism on $E$. The at most $2^{t-1}$ pairs encode the possible orientations at the contact places. They are not a claim that all of them occur.

For (2) use only the single residual prime. At a ramified quartic contact the two true order-four generators are outside the torus. The determinant-one elements there are precisely $a\sigma$ with $\mathrm N(a)=-1$, a set of size $p+1$. Each is globally eligible for the generic injectivity lemma, since it has trace zero and is nonscalar. For every place above the indicated $q$, exactly two of the $p+1$ candidates are the actual generators. Sum (5) for the $p+1$ candidates: no independence of places is necessary, since the degrees over each rational prime sum to one and each place is counted twice. The local weight is $2(v_q(J-1728)/2)$, proving (2).

For all selected primes, R1838 (1) at a single prime power over its actual quadratic field gives $p^{h_p}\ll 1+H$ with one absolute effective constant. In particular $N$ divides $\mathrm{lcm}(1,\ldots,\lfloor C(1+H)\rfloor)$, and $\log N\ll 1+H$ by the elementary Chebyshev bound. For instance the prime-power sum $\psi(2m)-\psi(m)$ is at most $\log\binom{2m}{m}\le2m\log2$ and summing over dyadic scales proves the bound. Since $G\gg N$ for $N\ge41$ and $2^{\omega(N)}\ll_\epsilon N^\epsilon$ (bound each factor 2 by $p^\epsilon$ outside a finite set), (1) proves the stated full-product consequence.

For a single prime $p$, $d=p/\sqrt2+O(1)$. There is an effective absolute bound $p\ll1+H$, by the original Cartan isogeny/period bound R1838 (1) over the actual quadratic quotient field of degree two and by $12h_F\le H+O(1)$. In the nonintegral case one can instead use $H\ge p\log2$. Thus along any putative unbounded sequence of primes $H\to\infty$ uniformly, and $\log(d+H+20)/H=o(1)$ effectively. Inequalities (1) and (2) give (3). Finally,
$$
 \log c_3(A)\le X+2\log(6p),\qquad
 \log c_2(T)\le Y_{\rm lin}+Y_{\rm ram}+\log(6p).
$$
In the second bound one may substitute $\log|\mathrm{disc}(K)|$ for $Y_{\rm ram}$ **when bounding the remainder**: the remainder uses each ramified prime with exponent at most one. The effective small errors in (3) prove (4) and its fixed-field variant. If $B=1$ and $A$ is cube-free, $\log c_3(A)=H$ for $|A|\ge1$. If $B=1$ and $T$ is squarefree, $\log c_2(T)=\log|J-1728|=H+o(1)$ as $|J|\to\infty$; bounded $|J|$ is covered by $p\ll1+H$. This proves the integral assertions.

One nonintegral consequence needs no a priori comparison of the sizes of numerator and denominator. Suppose $A$ is cube-free and the genuine quadratic squareclass of $J-1728$ equals $-3$. Then $1728B$ and $1728B-A>0$ have the same quadratic squareclass, since $3(1728-J)$ is a rational square. Write these integers as $c u^2,c v^2$ with $u,v>0$ and common squarefree $c$. Non-CM ensures $A\ne0$, hence $u\ne v$, and
$$
 |A|=c|u-v|(u+v)\ge c u=\sqrt{1728cB}.
$$
Therefore $\log|A|\ge\tfrac12\log B$ and the cubic half of (4) applies with $\delta=1/2$. No restriction on the pole support, on either sign of $J$, or on $K$ occurs in this consequence.

If a putative sequence with $p\to\infty$ survives (3), its positive cubic-contact mass is $o(H)$ and its odd $1728$-contact mass outside $6p$ is at most $(\sqrt2/3+o(1))H$. Large integer cube factors of the numerator, large square factors of the shifted numerator, and large denominators can all occur. These estimates do not bound the heights, and they leave absolute Serre uniformity open.

## 5. The original ramification pattern at every odd quartic contact

There is a joint version at the odd $1728$ contacts for which some of the chosen fields are ramified and others are unramified. For each $q\nmid6N$ with $b_q=v_q(T)>0$ odd, put
$$
 L_q=\prod_{p\mid N:\ q\text{ unramified in }K_p}p^{h_p},\qquad
 R_q=N/L_q .
$$
Then for all the chosen original levels together,
$$
 \sum_q L_q b_q\log q
 \le {N\over G}\,4^t\prod_{p\mid N}(1+1/p)\, C(H,d)
 \ll_\epsilon N^\epsilon(1+H).                               \tag{7}
$$
The contribution from contacts where $R_q\le N^{1-\delta}$ is consequently $\ll_{\epsilon}N^{-\delta+\epsilon}(1+H)$ for every $\delta>0$. For a sequence with $N\to\infty$ it is $o(1+H)$ on taking $\epsilon<\delta$. The weight $L_q$ is computed separately at each actual rational prime with its original Cartan fields.

To verify (7), let $n_p=p^{h_p}$. The Cartan over $\mathbf Z/n_p$ has at most two determinant-one square roots of $-1$ (the linear choices). Its complementary coset has $s_p=n_p(1+1/p)$ such roots: write the element as $a\sigma$ with $\mathrm N a=-1$. The unit norm from the unramified quadratic algebra is onto, by residue-field surjectivity followed by the trace on successive principal-unit quotients. Dividing the two unit-group orders gives exactly $s_p$. All the roots in these lists have trace zero, determinant one and nonscalar reduction; in the linear case the list of size two exists only for $p\equiv3\bmod4$. A uniform independent random *choice of matrices* can now be made without any independence of the Galois representations. When both lists exist, give each list probability $1/2$ and use the uniform measure inside it. When only the complementary list exists give it full probability. All resulting CRT tuples qualify for §§1–2.

At any place over a counted $q$ there are exactly two actual inverse generators among all tuples. The linearity pattern is the one used in $L_q$, since a quartic cyclic inertia group has generator in the Cartan precisely when the original quotient character is unramified. The probability of matching one of the two generators is at least
$$
 2\prod_{p\mid L_q}\frac14\prod_{p\mid R_q}\frac1{2s_p}
 \ \ge\ {2L_q\over 4^t N\prod_{p\mid N}(1+1/p)} .
$$
Each match contributes $G b_q\log q/2$ times its normalized local degree. Take the expectation of the determinant inequality (5) for these finitely many graphs, then sum the local degrees over $q$ as in (2). This proves the first bound. The earlier $\log N\ll 1+H$ applies. Furthermore $4^t\prod_{p\mid N}(1+1/p)\ll_\epsilon N^\epsilon$ by absorbing each local factor into $p^\epsilon$ outside an effective finite set. This gives the second bound and the concentration assertion.

## Root audit, references and an effective dependence on the margin

The initial 24906-character proof was read completely by root; the Kummer worker also read it completely, and the global worker independently checked the divisor argument, the colon-ideal calculation, the Smith sum and the Moret–Bailly slope calculation. Root and Kummer separately checked the final 2730-character weighted-ramification appendix. Root read [Pazuki, Theorem 3.4(i)–(v), author version, pp. 12–13](https://pazuki.perso.math.cnrs.fr/index_fichiers/Theta%20Height%20and%20Faltings%20Height%20BSMF2012.pdf#page=12), including existence with an arbitrary finite set of sections, the degree of each torsion fibre, independence of models, scalar-extension compatibility and the exact slope. The graph idea is attributed to [Hamada's independent manuscript](https://hexagonmath.org/pdf/2612.00794v1#page=2); no theorem asserted in that manuscript is used as an unproved premise here.

The use of a single nonzero minor in Section 2 is essential. All its chosen rows are actual torsion fibres defined over one number field. Their degrees are zero, and its order at every finite place is at least the valuation of the full ideal of maximal minors. Hence the Smith contributions at different places can be added. No selection of different nonzero determinants at different primes is made. The proper good model is matched to the arithmetic section lattice before these valuations are taken. In the local calculation the equality is $m/e=v_q(J)/3$ or $v_q(J-1728)/2$, so changing the good-reduction field adds no factor to the normalized mass.

For the composite, the congruence from the theta pairing is an actual congruence modulo $N$, because the characteristic polynomial of the selected graph element has the same integer trace in every primary factor. All $2^{t-1}$ simultaneous inverse pairs can be summed even if the representations have nontrivial intersections. The weighted averaging in (7) is a product probability measure on a finite set of chosen matrices, not a statement that the original Galois images are independent.

One can make the margin dependence in (4) uniform: for $0<\delta\le1$, its bound may be taken to have the shape
$$
                 p\le C\left(1+\delta^{-1}\log(2/\delta)\right),             \tag{8}
$$
where $C$ is an effective absolute constant. To check this without assigning an unverified numerical constant, [R1838, (1)](R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md) supplies fixed computable $a,b>0$ with $p\le aH+b$. Thus for $p\ge2b$ one has $H\ge p/(2a)$. The function $\log(x)/x$ decreases for $x\ge e$, so uniformly on this range
$$
 \frac{C_0+\log(d+H+20)+\log(6p)}{H}
                         \le C_1\frac{\log(2p)}p .
$$
Use $G=p/(4\sqrt2)+O(1)$ in (1) and (2), with effective absolute error in this equality. The two respective right sides of (4), after comparison with the remainders, then give
$$
 \delta\le C_2\frac{\log(2p)}p
$$
for all $p$ beyond a fixed computable threshold. The elementary monotonicity of $x/\log(2x)$ for $x\ge2$ bounds such $p$ by $C_3\delta^{-1}\log(2/\delta)$, after increasing $C_3$ to cover that threshold and $p<2b$. This proves (8). The coefficient $\sqrt2/3$ is required only in the second alternative of (4).

The statements concern the actual original exceptional primes and, in (1) and (7), their attained Cartan depths. They place no a priori bound on $H$. The possibility that almost all of $A$ is a cube and almost all of $T$ is a square, together with arbitrary denominator height, remains in the original problem.
