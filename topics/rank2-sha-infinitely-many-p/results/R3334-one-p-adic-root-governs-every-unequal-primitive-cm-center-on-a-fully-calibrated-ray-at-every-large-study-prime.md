# R3334 — One p-adic root governs every unequal primitive CM center on a fully calibrated ray at every large study prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-p-adic-root-governs-every-unequal-primitive-cm-center-on-a-fully-calibrated-ray-at-every-large-study-prime.md)。以下保留全部证明正文。

# One p-adic root governs every unequal primitive CM center on a fully calibrated ray at every large study prime

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and $p$ any sufficiently large rational prime, including the inert study primes. Put
$$
 s=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)\ge2,\qquad r=s-1 .
$$
Fix an integer $b\ge2$, set $\varpi=\zeta_{p^b}-1$ and $e=\phi(p^b)$, and use one CM coefficient place above $p$. Choose $A\ge b$ with $Ae\ge s+2$. All valuations are normalized by $v(\varpi)=1$. The coefficient ring for a raw partial value may be enlarged by a finite unramified extension before adjoining $\zeta_{p^b}$. Use the same original minimal period $\Omega$.

There exist $r$ distinct good degree-one strong marks $v_1,\ldots,v_r$ of mutually distinct rational characteristics, with $\psi(v_i)\equiv1\bmod p^A$ on both old components, and an additional good degree-one prime $w$ above a different rational characteristic, with the following properties. Each ray group on an individual mark has a quotient of order $p^b$. The $s$ old Selmer rows at these marks and the $s$ old dual rows are both bases of the respective dual spaces. At every strong mark all the other local quotient characters, including those supported only at $w$, have trivial Frobenius value. Each strong tuple can be fixed first. For every chosen primitive strong character $\eta_0$ of exact local order $p^b$ at each $v_i$, the value $\eta_0(w)$ can then be prescribed arbitrarily in $\mu_{p^b}$ on a positive-density family of genuine new marks $w$.

Fix primitive strong characters and one such $w$. Let $\sigma_w$ be a generator of its chosen local order-$p^b$ ray quotient. For a character $\kappa$ of this quotient let $C_\kappa=L(\psi\eta_0\kappa,1)/\Omega$ when $\kappa\ne1$. At the trivial character use the partial center
$$
 C_1=(1-\psi(w)\eta_0(w)/\mathrm Nw)\,L(\psi\eta_0,1)/\Omega .
 \tag{1}
$$

**Theorem.** There is a unit $z_*\in1+\varpi^2\mathcal O'$ in the indicated coefficient ring such that for all the $p^b$ genuine weak characters,
$$
 v(C_\kappa)=r+v(\kappa(\sigma_w)-z_*),\qquad
 v(C_\kappa-C_{\kappa'})=r+v(\kappa(\sigma_w)-\kappa'(\sigma_w))
       \quad(\kappa\ne\kappa').
 \tag{2}
$$
In particular at most one of these centers vanishes; this includes (1). With a fixed polynomial representative of the integral ray element, $z_*$ is uniquely determined by its zero on the indicated disc. The distance data in (2) are independent of that representative. The statements need no upper bound on $s$ relative to $p$.

For $\kappa\ne1$ put $m=v(\kappa(\sigma_w)-1)$ and $h=v(1-\eta_0(w))$, allowing $+\infty$. Write $G_\xi$ for the entire usual discrete Selmer group on the $\psi\xi$ line of the genuine CM twist and $\xi^\dagger=(\xi^c)^{-1}$ for the conjugate inverse finite character. If $m\le h$ one has $G_{(\eta_0\kappa)^\dagger}=0$. If $m>h$ it has socle dimension one, and its exact length is
$$
       v(\kappa(\sigma_w)-z_*)-h .
 \tag{3}
$$
Here length $+\infty$ denotes one divisible copy. For finite length this determines the entire cyclic elementary divisor. In particular if the primitive strong center vanishes, every nontrivial weak twist has nonzero primitive center of valuation $r+m$ and the length in (3) is $m-h$.

There is a uniform nonvanishing refinement which only uses the primitive strong center. Put $L_0=\operatorname{length}G_{\eta_0^\dagger}$, allowing $+\infty$. Among the $b$ possible finite depths $h=1,p,\ldots,p^{b-1}$, at most one can give any collision of the two quantities $h+L_0$ and $m>h$. At every other finite depth, all nontrivial weak characters, of every order up to $p^b$, have nonzero primitive center and
$$
 \operatorname{length}G_{(\eta_0\kappa)^\dagger}
  =\begin{cases}
    0,&m\le h,\\
    \min(L_0,m-h),&m>h .
   \end{cases}
 \tag{4}
$$
Thus two prescribed distinct finite depths, for instance $1,p$ at $b\ge3$, can be realized on two positive-density families of weak primes independently of $L_0$. For at least one whole family (4) holds without a single exceptional weak character. No assumption on the group $\Sha(E/\mathbf Q)[p]$ is used.

## Choosing the genuine primes with the required reciprocity constraints

Let $S=\operatorname{Sel}_p(E/\mathbf Q)$ and fix a basis. The old residual CM Selmer over $K$ on one coefficient line is $k\otimes_{\mathbf F_p}S$, with $k=\mathbf F_p$ at split primes and $k=\mathbf F_{p^2}$ at inert primes. At the latter this follows by semilinear quadratic descent, and at split primes by the exchange of the two components. Over the original division field the joint evaluations of the rational classes range over $E[p]^s$. Indeed restriction is injective on $S$ by the central scalar $-1$. The evaluation image is a submodule of a sum of copies of the absolutely irreducible rational residual representation, with endomorphism field $\mathbf F_p$. Schur's lemma and the independence of the classes give the full sum. For a degree-one prime of $K$ with completely split old division, taking the two CM coordinates of this joint evaluation gives the two old and Tate-dual rows, up to fixed nonzero identifications. At inert study primes one row uses the $k$ coordinate and the other its conjugate on the rational basis. Thus one can arrange each residual row and its dual to be a nonzero multiple of a prescribed rational coordinate row: at split $p$ impose that coordinate in both components, at inert $p$ prescribe that vector using the subfield $\mathbf F_p$ in $k$. Do this in turn for the $s$ different coordinate rows. [The old evaluation and descent computations](../notes/2026-12-13-one-fully-split-prime-transfers-the-original-residual-tate-shafarevich-group-throughout-the-two-sided-ray-family-and-an-euler-product-counts-all-study-primes-simultaneously.md).

Here are the field intersections needed to keep these full evaluations while imposing the stronger reciprocity conditions. Given previously chosen strong marks, let $\pi_i$ be generators of their prime ideals. For the next mark impose full splitting in the old $p^A$ division field and in the $p^b$th roots of the preceding $\pi_i$. The latter extensions are taken after adjoining $\mu_{p^b}$. One may include the conjugates as well. All fields are finite Galois over $K$. The resulting new ray characters have trivial Frobenius at the preceding marks because the residues of the $\pi_i$ are $p^b$th powers. To make earlier strong characters trivial at a later strong mark, additionally impose splitting in their cyclic ray fields. There is no such requirement when choosing the last, weak mark.

First the joint residual evaluation translations remain unrestricted over the compositum of these division, radical and abelian ray fields. Over $K(E[p])$ the latter compositum is a $p$-extension. The scalar $-1$ in the old CM Cartan lifts to an element of order two over its cyclic subgroup, since $p$ is odd. Its determinant fixes $\mu_{p^b}$: it has order dividing two and is one modulo $p$. This lift fixes every chosen radical root since its ratio to that root is a $p$-power root of unity fixed by the lift, and the square of the lift is one. It centralizes the kernel over $K(E[p])$: the division and ray actions are abelian, and on the radical splitting field it fixes both the chosen roots and $\mu_{p^b}$. On the joint residual evaluation translations over the old division field it acts by $-1$. A common quotient would therefore be a $p$-group acted on both trivially and by $-1$ in a vector group. It is trivial. Chebotarev now imposes the independent row while preserving all the indicated splittings.

For the weak mark we additionally require that its Frobenius have an arbitrarily prescribed image in the product of the strong order-$p^b$ ray fields. To see the compatibility even with the radical splitting above, let $H$ be the compositum of the old finite division and Selmer evaluation fields and the radical splitting fields of the $\pi_i$. At any strong prime all old division and evaluation fields are unramified: the old classes satisfy the unramified local condition at these good primes. Thus inertia in $H$ at that prime acts solely by a translation on the $p^b$th roots of the specified elements of $K$. Choose an element over $K$ whose action on $\mu_{p^b}$ is a scalar $t$ with $t-1$ a $p$-adic unit, which exists for every sufficiently large $p$. Conjugation raises each such translation to its $t$th power. Therefore all this inertia belongs to the commutator subgroup of $\operatorname{Gal}(H/K)$, and every abelian subextension is unramified at every strong prime. The product of the one-prime strong ray fields is abelian and its inertia at the individual strong primes generates the whole group. This uses the class number one of $K$, its unit group of order six, and the residue description of the ray group. Its intersection with $H$ is trivial. Consequently one may impose the last independent row, the full reverse radical splittings, and any prescribed simultaneous Frobenius vector in the strong ray quotients. Chebotarev supplies positive density of degree-one prime ideals; their underlying split rational primes form a positive-density set if either suitable orientation is counted. This proves all the prime-existence assertions, including deep old splitting at the strong marks.

## Divisibility on the strong coordinate faces

Use the integral raw partial CM center $\Theta$ on the product of the $s$ chosen one-sided ray quotients. Its evaluation omits all $s$ Euler factors, including those at any coordinates given the trivial character. In particular its all-ramified evaluations are the primitive centers without any varying period or Gauss-sum correction. The coefficient ring $\mathcal O_0$ before the cyclotomic evaluations is unramified at $p$ up to fixed denominators discarded once for the curve. This follows from the partial Kronecker values on prime-to-$p$ torsion of the good old CM curve. At a product of distinct degree-one ideals the same construction groups the partial sums by the individual residue projections, since the ray quotients are independent. [The integral one-sided and product Euler specialization](../notes/2026-12-13-the-integral-functional-equation-on-the-two-sided-primitive-ray-quotient-its-full-reciprocal-coefficient-rectangle-and-the-one-sided-origins-of-the-pure-jets.md).

Set $X_i=[\sigma_{v_i}]-1$ and $Y=[\sigma_w]-1$. On the whole face $X_i=0$ the omitted Euler factor at $v_i$ is the constant $1-\psi(v_i)/\mathrm Nv_i$. Indeed every remaining strong or weak quotient character has trivial Frobenius there by the prime construction. This constant belongs to $p^A\mathcal O_0$, since $\bar\psi(v_i)\equiv1\bmod p^A$. Hence on every strong face the *entire* image of $\Theta$ is divisible by $p^A$ in its integral group ring.

In each coordinate use the unique polynomial representative with degree less than $p^b$, in the variables generator minus one. The monic cyclotomic group relation is $(1+X)^{p^b}-1$. Setting one $X_i$ to zero keeps the unique representatives in the other variables. Therefore every monomial missing some $X_i$ has coefficient divisible by $p^A$. We obtain in integral polynomials
$$
        \Theta=X_1\cdots X_r W+p^A B .
 \tag{5}
$$
No bound on the degree of the reduction of $\Theta$, no restriction on the number of marks, and no interpolation in the residue field are needed.

Evaluate $X_i=y_i$ at their primitive strong characters, so all $v(y_i)=1$. Write $D=\prod_i y_i$, and
$$
                 f(Y)=\Theta(y_1,\ldots,y_r,Y)/D .
 \tag{6}
$$
Equation (5) makes $f$ integral since $Ae>r$. The exact usual local comparison at each active full-order mark gives component length one and a residual line transverse to the old unramified condition. With all $s$ marks active, old and dual rows are bases. The relaxed old structure acquires no classes by Poitou–Tate duality and the strict old kernel is zero. Hence the whole new discrete Selmer group is zero, including at the dagger-twisted marks, and the primitive central value has valuation exactly $s$. With only the $r$ strong marks active the same comparison gives residual dimension one, both before and after $\dagger$. Consequently the strong-only primitive center has valuation $r+L_0\ge r+1$, with $+\infty$ allowed. At the trivial weak character the extra Euler factor in (1) has valuation at least one, since the old division splits at $w$. It follows that
$$
                v(f(0))\ge2,\qquad v(f(\zeta_{p^b}-1))=1
 \tag{7}
$$
for any primitive evaluation of the weak quotient. The equal-order local argument uses the finite flat comparison at $p$ for both ordinary and supersingular reduction. Its conversion to an exact center uses the rank-zero equivariant theorem of Burungale–Flach, its CM zero-center converse, and the unit period comparison for the Serre tensor lattice. [The local conditions, integral period and exact rank-zero conversion](../notes/2026-12-13-supersingular-inert-mark-minima-and-independent-exact-cm-central-values-along-the-same-prime-arithmetic-progressions-at-distinct-study-primes.md), [Burungale–Flach, Theorem 1.2](https://arxiv.org/pdf/2206.09874#page=6), and [Burungale–Tian, Theorem 3.1](https://arxiv.org/pdf/2506.03465v2#page=5).

## All weak characters, including every exceptional digit

Integrality and (7) imply $f'(0)$ is a unit. For $x,x'\in\varpi\mathcal O'$ with $x\ne x'$, the divided difference reduces to $f'(0)$ modulo $\varpi$. It follows that $v(f(x)-f(x'))=v(x-x')$. By Hensel's lemma the polynomial $f$ has exactly one root in $\varpi\mathcal O'$, of valuation at least two (or the zero root), using $v(f(0))\ge2$. Write it as $z_*-1$. Both formulas of (2) follow from (6), including the axis as normalized in (1).

At a nontrivial weak character the residual local condition is the old unramified line for $h<m$ and transverse for $h\ge m$. Its component contributes $\min(h,m)$, while each strong mark still contributes one. This follows by taking a global generator of $w$ for the local uniformizer: the weak character is one on it, and the strong part gives the finite multiplier $\eta_0(w)$ up to inversion. A weak inertia generator has depth $m$. On a lift of a local invariant of largest order, the normalized inertia coordinate is nonzero modulo $\varpi$ precisely when $m\le h$. The argument works for the dagger branch, with conjugate marks and inverse multipliers. The independent old rows then give socle dimension zero or one, respectively. The exact order formula for a nonzero primitive center and the zero-center converse yield (3), including the infinite case. The discrete modules here are cofinitely generated over the coefficient DVR, so a nonzero one-dimensional socle gives precisely one cyclic elementary divisor or one divisible copy. [The sharp integral weak-line and component calculation](../notes/2026-12-13-sharp-integral-transfer-from-a-genuine-one-sided-cm-ray-to-unequal-two-sided-branches-and-positive-density-realization-of-every-local-depth.md).

If $C_1=0$, the root is $z_*=1$ and substitution gives the asserted exact valuations immediately. For finite $h$ the omitted factor in (1) has valuation exactly $h$: the nontrivial strong root of unity has depth at most $p^{b-1}<e$, while the old good Euler multiplier is one modulo $p$. Thus $v(z_*-1)=h+L_0$. If $m\ne h+L_0$ the distance in (2) is exactly $\min(m,h+L_0)$. A tie with $m>h$ is possible only if $L_0=p^j-p^i$ for $0\le i<j\le b-1$. For a fixed positive integer $L_0$ this determines $i=v_p(L_0)$ and then $j$ uniquely; for $L_0=+\infty$ no tie occurs. This proves (4) and its uniform two-family consequence.

There is also an intrinsic finite description even at that possible collision depth. Choose any true weak character $\kappa_*$ maximizing $d_*=v(\kappa_*(\sigma_w)-z_*)$, including the trivial character among the choices. For all other characters,
$$
 v(C_\kappa)=r+\min\{d_*,v(\kappa(\sigma_w)-\kappa_*(\sigma_w))\}.
$$
The ultrametric inequality proves equality also at equal distances, by maximality of $d_*$. For exponents $a\ne a'$ modulo $p^b$ the distance between the corresponding roots has valuation $p^{v_p(a-a')}$. Thus the full list is determined by one closest true character and one depth. Only that character can have an infinite depth.

Earlier [regular-auxiliary exceptional-twist control](../notes/2026-12-12-at-most-the-original-selmer-dimension-many-exceptional-twists-in-a-full-prime-power-ray-family.md) bounds the number of long elementary divisors by $s$ through a matrix on an auxiliary ray. The [minimum augmentation degree on regular supports](../notes/2026-12-12-the-minimum-degree-of-the-genuine-joint-toric-period-equals-the-full-original-selmer-dimension.md) varies the regular anticyclotomic supports. Here the singular, fully split usual rows and the simultaneous reverse Frobenius splittings produce (5) in the actual CM partial-value ring. After fixing the strong characters this gives an isometry and a single root for all the primitive values and ordinary Selmer elementary divisors. Choosing the strong support uses the original dimension $s$, so this does not determine the set of study primes at which the original usual primary group is finite.
