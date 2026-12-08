# The order of a single torsion point throughout rational non-CM geometric isogeny classes

**状态：已证明。** 本条加强有限绝对次数下任意非CM有理几何同源类的界；下界中的 $p^2$ 构造是 Bourdon–Najman 的已知输入。

Let $E/\mathbf Q$ be a non-CM elliptic curve, $C/F$ an elliptic curve over a number field geometrically isogenous to $E$, and $D=[F:\mathbf Q]$. Write
$$
 C(F)_{\rm tors}\simeq\mathbf Z/n\oplus\mathbf Z/m,\qquad m\mid n .
$$
For every $\epsilon>0$ one has, uniformly in the field, the curves and the geometric isogeny degree,
$$
                      n^3m\ll_\epsilon D^{2+\epsilon}.                 \tag{1}
$$
In particular every torsion point has order $\ll_\epsilon D^{2/3+\epsilon}$. If its order is squarefree the bound is $\ll_\epsilon D^{1/2+\epsilon}$. For the maximum order $N(d)$ of a single such point over all fields of degree at most $d$, one has
$$
 \limsup_{d\to\infty}\frac{\log N(d)}{\log d}=
 \begin{cases}
  1/2 & \text{if all exceptional primes of non-CM }E/\mathbf Q\text{ are bounded},\\
  2/3 & \text{if the exceptional primes are unbounded}.
 \end{cases}                                                          \tag{2}
$$
In the second alternative points of exact order $p^2$ already attain the exponent along an unbounded sequence of primes. An exceptional residual prime suffices for this construction, without a normalizer hypothesis modulo $p^2$. A squarefree-order test alone has upper exponent at most $1/2$ in either alternative.

The input about rational sources is the established dichotomy for $p>37$ between full residual image and containment in the nonsplit Cartan normalizer. We use the independent full and bounded-small special-linear groups and their lattice index, proved in [the torsion growth proof over all singular moduli](R2119-the-torsion-growth-gap-over-all-singular-moduli.md), §§4.2–4.3. For exceptional primes we prove below the pure inertia and scalar estimates needed to charge the *same* change of lattice in two ways.

## 1. The orbit of an original source point

Fix an exceptional $p>37$, a decomposition group at $p$, and write $\Lambda=T_pE$, $V=\Lambda\otimes\mathbf Q_p$. There is a local field $K$ of absolute ramification index $e=12$ over which $E$ has good supersingular reduction. Here is a direct verification. Potentially multiplicative reduction gives on inertia the Tate eigenvalues $\epsilon\bar\chi_p,\epsilon$ with quadratic $\epsilon$; some element has distinct rational eigenvalues and nonzero trace, whereas a Cartan element with rational eigenvalue is scalar and all exterior elements have trace zero. Thus $j$ is $p$-integral. In a short integral model take $K=\mathbf Q_p(p^{1/12})$ and scale the equation by $(p^{1/12})^{v_p(\Delta)}$ in weights $4,6,12$. The inequalities $3v_p(c_4)\ge v_p(\Delta)$ and $2v_p(c_6)\ge v_p(\Delta)$, including zero invariants, give a good model. If the reduction were ordinary, the connected-étale sequence on the good model would give inertia eigenvalues $1,\bar\chi_p$ over $K$. The latter has order at least $(p-1)/12>2$ there, again giving the forbidden matrix.

Use the valuation normalized by $v(K^\times)=\mathbf Z$, so $v(p)=e$. Every nonzero geometric $p$-power torsion point is formal on the good supersingular model. The height-two multiplication series $[p](T)/T$ has distinguished polynomial of degree $p^2-1$ and constant term of valuation $e$. The valuations of the parameters of all the nonzero $p$-torsion points therefore sum to $e$. They are all equal. If there are two depths, the points of depth strictly larger than the minimum, together with the identity, form a nonzero proper $\mathbf F_p$-subspace by the formal group law. Thus there are $p(p-1)$ points of minimum depth. Their parameters have Galois-invariant product in $K$, and its valuation is an integer $t$ with $0<t<e<p$. Each of these points would have valuation $t/(p(p-1))$, whose denominator is divisible by $p$. Every point of $E[p]$ is defined over an extension of $K$ of degree prime to $p$, since the original residual image has order prime to $p$. This is impossible.

For a point $P$ of exact order $p^j$, each of the $p^2$ roots above $P$ under multiplication by $p$ is again formal. The distinguished polynomial of $[p](T)-T(P)$ over the complete field containing $P$ has constant term of valuation $v(T(P))$; valuations are still normalized relative to $K$. Thus at least one preimage has valuation strictly less than $e/(p^2-1)$ whenever $v(T(P))\le e/(p^2-1)$. All preimages have the same valuation as that one: their formal differences are $p$-torsion of strictly greater depth, and addition of a deeper parameter preserves the shallower depth. Induction gives, for *every* source point $Q$ of exact order $p^t$,
$$
 v(T(Q))=\frac{e}{(p^2-1)p^{2t-2}},\qquad
 |\operatorname{Orb}_{I_K}(Q)|\ \ge\ \frac{(p^2-1)p^{2t-2}}{12}.       \tag{3}
$$
Indeed its field over $K^{\rm nr}$ has ramification index at least the reduced denominator, and its degree is the inertia orbit size. The same source-point bound also follows from the no-canonical-subgroup input used by Bourdon–Genao, Proposition 4, with Smith's ramification theorem. Here (3) follows from the bounded good reduction index and the prime-to-$p$ residual image.

In particular every cyclic subgroup $B\subset V/\Lambda$ of order $p^t$, $t\ge1$, has inertia orbit at least $(1+p^{-1})p^t/12$, by dividing (3) by the number $\varphi(p^t)$ of generators. At $t=0$ the line estimate $|\operatorname{Orb}(B)|\ge p^t/12$ remains true. By good reduction $I_K$ acts trivially on the $\ell$-adic Tate module of $E$ for every $\ell\ne p$. Its simultaneous image is supported in the single $p$-slot, for the original rational curve.

## 2. Scalars supported at the same prime

We also use a central subgroup supported only at $p$ which acts on a point of order $p^a$ with orbit at least
$$
                            (p-1)p^{a-1}/12.                            \tag{4}
$$
Here and below these groups lie in the adelic image over $\mathbf Q$. The principal part $1+p\mathbf Z_p$ was proved pure in §4.1 of the torsion growth source. Recall the argument. Rational wild inertia at $p$ acts trivially in all the other slots because $E$ is potentially good and its finite geometric inertia there has order dividing 24. Take a wild element with determinant $1+p$ and let $U$ be the closed normal subgroup of the adelic image generated by all its conjugates. The $p$-slot is $1+pA$ modulo $p^2$, with $\operatorname{tr}A=1$. The prime-to-$p$ residual image has scalar centralizer, since it contains a nonscalar nonsplit rotation and an exterior element (otherwise reducibility, or scalar complex conjugation, would result). Its average on $A$ gives $I/2$ in the first grade of $U$. Lift the finite residual group to a complement in the $p$-adic image by Schur–Zassenhaus. It normalizes the $p$-adic projection of $U$. Coprime fixed-point lifting takes the invariant first-grade scalar to an element of $U$ fixed by the whole complement: conjugation of the complement by an invariant coset representative gives another complement in the product of the next kernel and the finite group, and these complements are conjugate by the kernel. Finite-level Schur–Zassenhaus and compactness give the assertion in the limit. The integral centralizer consists only of scalars by successive reduction. This produces a pure scalar with first digit $1/2$ which generates $1+p\mathbf Z_p$.

For its prime-to-$p$ part, the residual image of $I_K$ is tame cyclic since the wild image at this level is trivial. By (3) its order is at least $(p^2-1)/12>2(p-1)$. It belongs to the nonsplit torus: a generator outside it squares to a scalar, hence would have order at most $2(p-1)$. Its scalar intersection therefore has order at least $(p-1)/12$, since the projective nonsplit torus has order $p+1$. In the $p$-adic image of this very $I_K$, lift the residual cyclic group to a finite complement to the principal pro-$p$ kernel. Any element of this complement with scalar residue is an integral scalar: its finite order is prime to $p$, and the unique Teichmüller lift of its residual scalar has the same reduction, so their quotient is prime-to-$p$ torsion in $1+pM_2(\mathbf Z_p)$ and is trivial. The adelic image is still pure at $p$. Together these central scalars give (4). It is unnecessary that the principal part lie in $I_K$ itself; the group generated by it and $I_K$ suffices and is supported at $p$.

## 3. Paying for both sides of an isogeny

Choose $F'/F$ of degree at most two over which a geometric isogeny from $E$ to $C$ is defined. This uses the action of $G_F$ on the rank-one group $\operatorname{Hom}(E,C)$. The resulting identification of rational Tate spaces sends the target integral lattice to a commensurable lattice $\Lambda'$ in $V$. Scale homothetically, carrying its specified torsion points along, and use elementary divisors on the source lattice to write
$$
 \Lambda=\langle e_1,e_2\rangle,\qquad
 \Lambda'=\langle p^{-c}e_1,e_2\rangle,\qquad c\ge0 .
$$
This gives a genuine equivariant quotient map on the local torsion spaces $V/\Lambda\to V/\Lambda'$ for each element preserving the target lattice. Its kernel is cyclic of order $p^c$. Fix a specified rational target subgroup of type $p^a,p^b$, $a\ge1$, $0\le b\le a$. For an arbitrary single point one may take $b=0$. Let $G_p^*$ be the subgroup generated by the $I_K$ image and the central scalars in §2. Let $J_p$ be the subgroup preserving $\Lambda'$ and fixing the specified points. These are compact groups; only an index lower bound is needed.

Take the preimage of a target point of order $p^a$. Every one of the $p^c$ lifts in $V/\Lambda$ has order at least $p^a$, and $J_p$ permutes that fiber. Thus (3) gives
$$
             [G_p^*:J_p]\ \ge\ (1-p^{-2})p^{2a-c}/12.                 \tag{5}
$$
The bound is harmless if $c>2a$. In the other direction, the target subgroup contains its entire $p^b$-torsion. Therefore $(g-1)\Lambda'\subset p^b\Lambda'$ for every $g\in J_p$. All such $g$ also preserve
$$
                \Lambda''=\langle p^{-c-b}e_1,e_2\rangle .
$$
Indeed $(g-1)p^{-c-b}e_1\in\Lambda'$, and $g e_2\in\Lambda$. The same holds for the inverse. Hence they stabilize the source cyclic subgroup $\Lambda''/\Lambda$ of order $p^{c+b}$. Its orbit under $I_K$ has size at least $p^{c+b}/12$ by (3). The central scalar subgroup $Z_p$ of §2 preserves every source line and every lattice. We may first pass to $Z_p J_p$ in $G_p^*$; its index is at least this line orbit. Then the separate index $[Z_pJ_p:J_p]$ equals $[Z_p:Z_p\cap J_p]$ and is at least (4). This uses multiplication of nested indices, without a divisibility assertion for the index of an arbitrary nonnormal subgroup. We obtain
$$
             [G_p^*:J_p]\ \ge\ (1-p^{-1})p^{a+b+c}/144.               \tag{6}
$$
The maximum of $2a-c$ and $a+b+c$ is at least $\lceil(3a+b)/2\rceil$. In particular the same distance $c$ which weakens (5) strengthens (6).

For all exceptional $p>37$ dividing $n$, the groups $G_p^*$ form an actual direct product supported at precisely these slots. For a projection $\pi$ of the simultaneous adelic image dropping those slots, its kernel index over the image of $G_{F'}$ is at least the product of the preceding local lower bounds. Explicitly the intersection with $\prod G_p^*$ is contained in $\prod J_p$; no independence between the remaining global slots and the exceptional images has been assumed. On the remaining primes use the full $\mathrm{SL}_2(\mathbf Z_\ell)$ factors and the finitely many fixed-depth special-linear factors at $\ell\le37$, all in the projection of $G_{\mathbf Q}''$. On a subgroup of target type $\ell^a,\ell^b$, the standard pointwise stabilizer in $\mathrm{SL}_2(\mathbf Z_\ell)$ has index $(1-\ell^{-2})\ell^{2a+b}$, by fixing a primitive vector and then the upper unipotent parameter modulo $\ell^b$. Haar measure on $\mathrm{SL}_2(\mathbf Q_\ell)$ is invariant under any $\mathrm{GL}_2(\mathbf Q_\ell)$-conjugation, whose tangent determinant is one. Hence using the target lattice instead of the source does not decrease this lower bound on index, apart from the fixed product of small-prime congruence indices. For the full slots the product of $1-\ell^{-2}$ is bounded below by $1/\zeta(2)$.

For $a_p=v_p(n)$, $b_p=v_p(m)$, let $R$ be the product of the exceptional primes $>37$ dividing $n$. The exact index identity for $\pi$, (5) and (6) now give
$$
  2D\gg
   \prod_{\ell\mid n,\ \ell\nmid R}\ell^{2a_\ell+b_\ell}
   \prod_{p\mid R}
       \frac{1-p^{-1}}{144}\,p^{\lceil(3a_p+b_p)/2\rceil}.            \tag{7}
$$
Empty products are one. All constants before the explicit exceptional factors are absolute; the fixed small-prime constants use Arai's uniform fixed-prime theorem on the rational source. Since $R\le n$, the product of the factors $144/(1-p^{-1})$ is $\ll_\eta n^\eta$ for any $\eta>0$. This proves (1) after taking $\eta$ sufficiently small. If the order of the prescribed point is squarefree, use $b=0$, $a=1$ on every corresponding slot in exactly the same argument. Its cost at an exceptional prime is at least a constant times $p^2$ by the integer ceiling, and (7) proves the squarefree assertion. More particularly the loss in passing from the exponent $2a$ at a full slot to $\lceil 3a/2\rceil$ at an exceptional slot for a single point is exactly $\lfloor a/2\rfloor$ in this estimate. It only affects the part of the order divisible by prime squares.

## 4. Sharp alternatives

If the exceptional primes are uniformly bounded, use a fixed cutoff above their bound and the full and fixed-small Haar estimate in §3 on *all* primes. It gives $2D\gg n^2$ for a point of order $n$, hence $N(d)\ll\sqrt d$ with constant depending on that cutoff. Conversely over $\mathbf Q(E[t])$ a fixed non-CM $E/\mathbf Q$ has points of all orders $t$, but this degree can be as large as $t^4$ and on its own would only give exponent $1/4$ for a single point. Instead choose just one primitive point $P_t$ of order $t$. Its Galois orbit has size at most the number of primitive vectors, at most $t^2$. Thus $[\mathbf Q(P_t):\mathbf Q]\le t^2$ and $N(t^2)\ge t$. This gives the unconditional lower exponent $1/2$.

Suppose instead that there are arbitrarily large exceptional $p$ for non-CM rational curves. The following construction is the one in Bourdon–Najman, *Sporadic points of odd degree on $X_1(N)$ coming from $\mathbf Q$-curves*, arXiv:2107.10909 (2021), §3, Theorem 3.1; we give its direct torsion-point verification here. [Primary source](https://web.math.pmf.unizg.hr/~fnajman/Qcurves_final.pdf#page=8). For any such $E,p$ let $K_0=\mathbf Q(E[p])$, of degree at most $2(p^2-1)$. Choose independent $P_1,P_2\in E[p](K_0)$ and form $\phi:E\to C=E/\langle P_1\rangle$ over $K_0$. Take $Q$ with $[p]Q=P_2$. The point $\phi Q$ on $C$ has exact order $p^2$ since $\phi(P_2)\ne0$. Every $K_0$-conjugate of $\phi Q$ belongs to $\phi(Q+E[p])$, a set of *exactly $p$* points. Consequently
$$
 [K_0(\phi Q):\mathbf Q]\le 2p(p^2-1),\qquad
          \operatorname{ord}_{C(K_0(\phi Q))}(\phi Q)=p^2.
$$
This gives lower growth exponent $2/3$, attained along an unbounded sequence of square orders of primes; (1) gives the matching upper exponent. This proves (2). Establishing the smaller exponent for general non-CM classes, or excluding the second alternative, remains open.

Bourdon–Genao, *Uniform polynomial bounds on torsion from rational geometric isogeny classes*, arXiv:2409.08214v2, Theorem 1, bounds the single-point exponent by $D^{2+\epsilon}$ throughout the rational geometric isogeny classes, including CM. Their Proposition 4 and Theorem 7 treat a rational source and apply Smith's ramification theorem before changing lattice. Our assertion (1) concerns all isogenous non-CM target lattices at once, and the second line of (2) is realized by a target which can differ from the rational source. [Primary source, v2 (2025)](https://arxiv.org/html/2409.08214v2)

Bourdon, *On the Finiteness of Isolated $j$-invariants for $X_1(N)$*, arXiv:2608.19354v1 (2026), Theorem 4, already proves exponent $d^{1/2+\epsilon}$ and cardinality $d^{1+\epsilon}$ for non-CM curves with rational $j$. Theorem 12 uses the Bourdon–Najman construction to deduce generalized Serre uniformity from sufficiently strong single-point bounds over all number fields. The rational-$j$ bounds and the $p^2$ lower construction are not new claims here. Our upper bound (1) applies on every target lattice and allows nonrational target $j$, with arbitrary isogeny degree. [Primary source](https://arxiv.org/html/2608.19354v1).

For the preceding cardinality bound over finite absolute degree see [the almost-linear torsion theorem](R2119-an-almost-linear-torsion-bound-in-rational-geometric-isogeny-classes.md). For the special-linear product, fixed small primes and determinant-one Haar calculation see [the torsion growth proof over all singular moduli](R2119-the-torsion-growth-gap-over-all-singular-moduli.md), §§4.2–4.3. All occurrences of the coefficient $p$ in the sharp examples are true original exceptional coefficients of rational non-CM curves.