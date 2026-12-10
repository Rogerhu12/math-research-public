# R1615 — Exact pole lattices for signed CM traces at every depth

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-an-exact-global-pole-lattice-for-the-signed-cm-traces-of-every-depth-and-the-horizontal-constant-term.md)。以下保留全部证明正文。

# An exact global pole lattice for signed CM traces of every depth and the horizontal constant term

**Proved.** On the original marked quaternionic curve of discriminant ten, keep the canonical point $x$, its two CM axes and the horizontal coordinate $Z$ of the [first-orbit constant term](../notes/2026-12-10-the-horizontal-constant-term-of-all-principal-parts-and-two-coefficients-of-the-first-hecke-polynomial.md). Work at a sufficiently large good prime, over completed unramified integers $O$, with $v(p)=1$. In the *same marked residue disk* let $Y_s$ be the level-$s$ CM deformations for the given embedded quadratic algebra, with order of conductor $p^s$. At split primes these are the primitive $p^s$-roots in Serre–Tate coordinates; at inert primes use the quasi-canonical lifts of level $s$ with the fixed special-fiber embedding. The first layer is the actual first orbit, with the two axes omitted in the split case. The convention uses a fixed target marking, so when describing a layer by isogenies one transports the source marking back by its corresponding Frobenius power.

Write
$$
 \chi=\chi_{-3}(p),\quad e_s=(p-\chi)p^{s-1},\quad
 S_h=\sum_{s=1}^h e_s,\quad S_0=0.
$$
For a meromorphic germ $f$ with integral Laurent expansion in a good algebraic parameter $T$ at $x$, put
$$
 {\cal E}_h(f)=[Z^0]f+
             \sum_{s=1}^h \chi^s\sum_{y\in Y_s} f(y).
$$
These are **sums**, not averages. Let $V_N$ consist of such germs with pole order at most $N$. For every $h,N\ge0$ the exact fractional ideal is
$$
 \boxed{\qquad {\cal E}_h(V_N)
       =p^{\,h-\lfloor(N+S_h)/e_{h+1}\rfloor}O .\qquad}             \tag{1}
$$
The equality holds also for the much smaller module of global sections of $\mathcal O(Nx)$ on a smooth proper good model over $O$. Thus at $h=0$ it gives the exact denominator of the constant term even for **global rational functions with no other poles**. For every fixed germ as above,
$$
                   [Z^0] f=-\sum_{s\ge1}\chi^s
                                         \sum_{y\in Y_s} f(y)       \tag{2}
$$
with convergence over the unramified base. At depth $h$ one has at least $h$ digits for all orders $N<e_{h+1}-S_h$ simultaneously. In particular $h=1$ includes all subcritical principal parts of the first-orbit theorem and extends far beyond the first denominator.

## Polar divisor and norms

Use $u=q-1$ in the split disk and the strict Honda parameter in the inert disk. These changes from $T$ are integral with unit linear term. Write $Z=c\,B/A$ with $c$ a base unit, $B=u+\cdots$, $A(0)=1$. At split primes $A=1$, $B=\log(1+u)$. The zeros of $B$ other than zero have valuations $1/e_s$ and are precisely $Y_s$, by the multiplicative logarithm. The lower Newton polygon of $B/u$ has consecutive vertices $(p^h-1,-h)$, directly from the coefficients $(-1)^{l-1}/l$ in degree $l-1$.

At inert primes take $A=\Phi_0$, $B=\Phi_1$ as in the [horizontal comparison](../notes/2026-12-10-the-all-orders-horizontal-reduction-and-a-global-cartier-primitive-for-the-heegner-differential.md). The [Honda coefficient expansion](../notes/2026-12-09-the-full-horizontal-reduction-and-its-characteristic-zero-determinants-for-the-first-robert-residue.md) gives the following lower vertices, $a\ge0$:
$$
       A:\quad(1+p+\cdots+p^{2a-1},-a),\qquad
       B/u:\quad(p+\cdots+p^{2a},-a),
$$
using empty sums for $a=0$. Indeed the exponent before removal of $u$ is a sum of distinct $p^{j_i}$ with $j_i\ge i$ and $j_i\equiv i\bmod 2$, starting with $i=0$. With $2a$ or $2a+1$ terms respectively the coefficient is $(-p)^{-a}$, and the minimum degree comes uniquely from consecutive positions starting at zero. The displayed slopes increase strictly; all other terms of the same valuation lie strictly to the right. The expansions converge on the open disk. Hence $A$ has $e_s$ roots at valuation $1/e_s$ for odd $s$, and $B/u$ has $e_s$ at that valuation for even $s$, with no others.

To identify these roots geometrically, the level-$s$ quasi-canonical modulus in the unramified quadratic case is a uniformizer over the strict unramified base of degree $(p+1)p^{s-1}$; see [Yu, On the moduli of quasi-canonical liftings, Theorem 2′ and its height-two special case](https://www.numdam.org/article/CM_1995__96_3_293_0.pdf) and [Wewers, Canonical and quasi-canonical liftings, §§3–4](https://smf.emath.fr/system/files/filepdf/AST_2007__312__R1_67-86.pdf). Each such deformation is fixed by the units of the order acting through the specified special-fiber embedding, since these units lift. By equivariance of the [Gross–Hopkins period map, Theorem 1](https://arxiv.org/pdf/math/9401220) its period must be one of the two axes: that open subgroup contains a unit with distinct eigenvalues. The two axes use the same embedding at every level; conjugating the embedding by relative Frobenius can interchange the axes but preserves the pair. The $e_s$ conjugates at this valuation therefore exhaust the preceding count. In particular the residues of $d\log Z$ on $Y_s$ are $\chi^s$ for both types, with residue one at the center.

The Wronskian $W=B'A-BA'$ has constant term one and is a unit of $O[[u]]$. In the split case it is $1/(1+u)$. In the inert case it is analytic without zeros on the open disk: $A,B$ have no common zeros by the polygons, and the period map is étale by the same theorem. If any coefficient had negative valuation the Newton polygon on a sufficiently large closed subdisk would give a zero. This proves integrality and the unit assertion.

Consequently
$$
          u\,\frac{d}{du}\log Z=\frac{W}{D},\qquad D=A B/u.
$$
The lower vertices of $D$ in both cases are $(S_j,-j)$ for $j\ge0$: in the inert case the two lists of segments merge in order of their distinct slopes. Denote the coefficient at a vertex by $d_j$, so $v(d_j)=-j$.

## The residue on the outer annulus and optimality

Take the annulus with $1/e_{h+1}<v(u)<1/e_h$, with no upper bound when $h=0$. The constant Laurent coefficient of $fW/D$ there equals $\mathcal E_h(f)$ by the residue theorem on the disk: the center contributes $\operatorname{Res}_x f\,d\log Z=[Z^0]f$, and the other poles are exactly the indicated simple logarithmic poles if not canceled by $f$. Equivalently subtract their principal parts and the one at zero before expanding on the annulus. The coefficient lies over the unramified base. At radius $v(u)=r$ in this annulus, the Gauss valuation is at least
$$
                      h-(N+S_h)r,
$$
since $d_hu^{S_h}$ strictly dominates $D$, $W$ is a unit and $f\in u^{-N}O[[u]]$. Letting $r$ decrease to $1/e_{h+1}$ and using integrality of the value group of the base gives the inclusion in (1).

Let $k=\lfloor(N+S_h)/e_{h+1}\rfloor$. For $k=0$, the constant function one gives $1+\sum_{s\le h}\chi^s e_s=(\chi p)^h$. For $k\ge1$ put $n=k e_{h+1}-S_h$. We show that **every** integral germ with exact pole $n$ and unit leading coefficient attains valuation $h-k$. Write $f=u^{-n}b(u)$ with $b(0)$ a unit, and on the annulus expand
$$
 \frac{fW}{D}=d_h^{-1}u^{-k e_{h+1}}bW
               \sum_{i\ge0}(-R)^i,\qquad
 R=\frac{D}{d_hu^{S_h}}-1 .
$$
At the limiting radius $r=1/e_{h+1}$ the only term of $R$ of Gauss valuation zero is $(d_{h+1}/d_h)u^{e_{h+1}}$: the vertical difference of the adjoining vertices is one and the coefficient valuations are integral. All other terms have strictly positive Gauss valuation there. In $bW$ only the constant survives. Thus in the constant coefficient the only contribution of valuation $h-k$ is
$$
                   d_h^{-1}b(0)(-d_{h+1}/d_h)^k.
$$
This argument uses the limiting weights on individual products, not convergence of the geometric series at the endpoint. The series converges at any one interior radius, and every other contribution to its constant coefficient has valuation at least $h-k+1$ by discreteness.

Finally $e_{h+1}-S_h\ge e_1$ since $p>2$. Take $p$ large enough that $e_1\ge 2g+1$ for the fixed smooth proper curve of genus $g$. For every $n$ above, the section sequence for $(n-1)x\subset nx$ surjects onto the line of leading coefficients over $O$: $H^1((n-1)x)=0$ by duality on the special fiber and proper cohomology and base change. Equivalently the vanishing follows by the multiplication-by-$p$ sequence and Nakayama. Choose leading coefficient one in the algebraic parameter $T$. The change to $u$ preserves the leading unit. This proves (1) on global sections as well. Formula (2) follows since the bound tends to infinity for fixed $N$.

For example, outside a fixed finite set the exact common denominator of the horizontal functional on global sections through order $N$ has local exponent $\lfloor N/(p-\chi)\rfloor$ at every marked prime. This is a statement about the whole module. The special row selected by the original elliptic map is not an arbitrary leading coefficient at a jump. In particular (1) does not force the required individual Heegner residue to be a unit for infinitely many primes.


## 补证：The sharp odd-shell coefficient of the original elliptic logarithm

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-sharp-odd-shell-of-the-actual-inert-heegner-logarithm-and-the-extra-unweighted-digit.md)。以下保留全部证明正文。

# The sharp odd shell of the actual inert Heegner logarithm and the extra unweighted digit

**Proved.** Use the inert [signed CM trace formula](../notes/2026-12-10-an-exact-global-pole-lattice-for-the-signed-cm-traces-of-every-depth-and-the-horizontal-constant-term.md), including its notation $A=\Phi_0,B=\Phi_1,D=AB/u,W=B'A-BA'$ in the strict Honda coordinate $u$. Write $Z=c B/A$ with $c$ a unit. The actual elliptic logarithm on the marked disk, with the full old projection for $C:y^2=x^3+225$, is
$$
     G=\sum H_n Z^n,\quad H_1=0,\quad \operatorname{ord}G=7,\quad
            g=[u^{p+2}]G=c^{p+2} H_{p+2}.
$$
Here the last equality follows from $Z=cu+O(u^{p+2})$ and the absent linear term. Retain $e=p+1$, $e_s=ep^{s-1}$, $S_h=\sum_{s\le h}e_s$. The marked CM orbits $Y_s$ are in the one fixed target disk. For any tame-invariant integral weight $R\in O[[u^e]]$ put
$$
      E_h(R)=\sum_{s=1}^h(-1)^s\sum_{y\in Y_s}
                          R(u(y))G(y)/u(y).
$$
No constant term at the center is needed here. Let $\sigma$ be arithmetic Frobenius on the completed unramified base.

For all $j\ge1$ one has
$$
 \begin{aligned}
 E_{2j}(R)&\in p^{j+1}O,\\
 E_{2j-1}(R)&\equiv
       (-1)^j p^j\,\sigma^{2j-2}(g)\,[u^{d_j}]\,R W
                                             \pmod{p^{j+1}},\\
 d_j&=2(1+p+\cdots+p^{2j-3}),\qquad d_1=0 .                       \tag{1}
 \end{aligned}
$$

In particular at **every even conductor depth** $2j$ the single, unsigned sum
$$
 \sum_{y\in Y_{2j}} u(y)^{d_j-1}G(y)
             \equiv (-1)^{j+1}p^j\sigma^{2j-2}(g)\pmod{p^{j+1}}     \tag{2}
$$
has valuation $j$ exactly in the original unit case. Indeed subtract the two rows of (1) using $R=u^{d_j}$ and $W(0)=1$. On the other hand
$$
                   E_{2j-1}(1)\in p^{j+1}O\quad (j\ge2).            \tag{3}
$$
Thus the unchanged inverse-uniformizer weight has an extra digit, and using only that weight in (2) for $j\ge2$ would always miss the unit. For $j=1$ the second-layer sum in (2) equals the first-layer sum modulo $p^2$.

## Outer residue through the first possible digit

The residue calculation in the signed trace formula still applies on each compact subdisk: the elliptic logarithm converges there, without a uniform integrality requirement as the radius increases. Hence $E_h(R)$ is the constant coefficient on the annulus just outside $Y_h$ of
$$
                         G\, R W/(u D) .
$$
Consider a term of $G$ in degree $n\ge7$. Its coefficient has valuation at least $-b$, $b=\lfloor\log_{p^2}(n/7)\rfloor$ by the [supersingular logarithm bound](../notes/2026-12-10-the-full-wild-trace-zero-lattice-and-the-native-inert-heegner-coefficient-at-conductor-p-squared.md). Its contribution thus has valuation at least
$$
                h-b+\left\lceil\frac{n-1-S_h}{e_{h+1}}\right\rceil, \tag{4}
$$
by the outer-radius estimate, using the order $n-1$ rather than a pole.

In particular (4) tends to infinity with $n$. The ceiling is always nonnegative. If $h=2j$ and $b\le j-1$ this suffices; for $b=j+a$, $a\ge0$, the ceiling is at least $a+1$ since $7p^{2j+2a}-1>S_{2j}+a e_{2j+1}$. The latter follows from $S_h<2p^h$, $e_{h+1}<2p^{h+1}$ for large $p$, directly for $a=0$ and by geometric growth thereafter. For $h=2j-1$ and $b\ge j$ use $7p^{2j+2a}-1>S_{2j-1}+(a+1)e_{2j}$ instead, giving valuation at least $j+1$. Thus for odd $h$ only $b=j-1$, $n\le S_h+1$ can contribute modulo $p^{j+1}$.

We need the following coefficient identity on that annulus for $h=2j-1$ and any integral series $V$:
$$
                  \operatorname{CT}_{\rm ann}(V/D)
                  \equiv (-p)^h [u^{S_h}]V \pmod{p^{h+1}} .         \tag{5}
$$
Indeed $D$ has leading vertex term $(-p)^{-h}u^{S_h}$, from the consecutive positions of the $2j$ singles for $A$ and $2j-1$ singles for $B$ in the [Honda expansion](../notes/2026-12-09-the-full-horizontal-reduction-and-its-characteristic-zero-determinants-for-the-first-robert-residue.md). The difference between the true vertex coefficient and this one has strictly larger valuation, which is enough.

Put $D=(-p)^{-h}u^{S_h}(1+J)$ and expand the inverse geometrically. Each term of $J$ has positive Gauss valuation at a radius with $r=v(u)$ just above $1/e_{h+1}$. A negative power in $J$ has coefficient divisible by $p$, thus has Gauss valuation at least $1-S_hr$. Any product involving one such term, after the exterior shift $u^{-S_h}$, still has positive Gauss valuation since $2S_hr<1$. For products without negative powers only degrees through $S_h$ in $J$ matter. All their coefficients are divisible by $p$. To see this, a Honda product with $2a$ and $2b+1$ singles in $A$ and $B$ has valuation $-a-b$. In degrees of $D$ at most $2S_h$, necessarily $a\le j$ and $b\le j-1$, since the next minimum degrees exceed $2S_h$. Equality $a+b=h$ requires both maxima. Changing any position from the consecutive minimum increases the last position of the affected list by at least two. This costs at least $p^{h-1}(p^2-1)>S_h$ in degree. Thus only the specified product survives. This proves (5).

## The genuine logarithm at the retained exponents

Write $t=t(u)$ for the integral elliptic parameter over the unramified base, choosing the parameter on $C$ itself defined over $\mathbf Z_p$. One has
$$
             pG(u)+(\sigma^2 G)(u^{p^2})\in pO[[u]].               \tag{6}
$$
Indeed $[-p]$ reduces to the square of Frobenius on $C$ by the trace-zero Frobenius polynomial. Thus $[-p]t(u)\equiv(\sigma^2t)(u^{p^2})\bmod p$. Applying the formal logarithm preserves this congruence: for a perturbation $pH$ the term of binomial order $k\ge1$ is divisible by $p^k/k$ since $i l_i$ is integral for logarithm coefficients $l_i$. This gives (6).

For $h=2j-1$, $P=p^{2j-2}$, iterating (6) gives
$$
          p^{j-1}G\equiv(-1)^{j-1}(\sigma^{2j-2}G)(u^P)
                                 \pmod{p,\ u^{S_h+2}},
$$
where both truncations are integral by (2) of the supersingular logarithm bound. Now $(S_h+1)/P=p+2+d_j/P< p+3$. The series $R W$ has degrees divisible by $e$: $A,B/u$ are in $F[[u^e]]$, so the same invariance holds for $W$. In extracting degree $S_h+1$ of the product with the right side, only original exponents $1\bmod e$ can enter since $P\equiv1\bmod e$. The exponent one is absent. This leaves just $p+2$, with remainder $d_j$. Apply (5) to the truncated $p^{j-1}G R W/u$ and divide by $p^{j-1}$. The discarded terms are harmless by (4). This gives (1) with the sign $(-1)^{h+j-1}=(-1)^j$.

Finally the exponents in each of $A$ and $B$ are sums of *distinct* powers of $p$. Each is zero or one modulo $p$. A nonzero coefficient in $W=B'A-BA'$ thus has degree congruent to $-1,0$ or $1\bmod p$. Since $d_j\equiv2\bmod p$ for $j\ge2$, its coefficient in $W$ vanishes even before reduction. This proves (3).

In the normalization of the [unweighted logarithm](../notes/2026-12-10-unweighted-frobenius-traces-of-the-actual-neighbors-and-linear-length-polynomials-for-every-local-digit.md), $u$ is a tame eigenparameter up to a tangent unit. Its first-orbit ratio to any other such parameter is invariant and a unit. Thus for $j\ge2$ the sum from $s=2$ through $2j-1$ with signs $(-1)^s$ and weight $G/u$, divided by $e$, gives the first-orbit logarithm average modulo $p^{j+1}$ in this normalization. For $j=1$ use $s=2$ alone. In particular these values recover the actual local index truncated at $j+1$. Formula (2) tests its first digit at arbitrarily deep conductors individually. None of these repetitions is an assertion of nonvanishing as the study prime varies.
