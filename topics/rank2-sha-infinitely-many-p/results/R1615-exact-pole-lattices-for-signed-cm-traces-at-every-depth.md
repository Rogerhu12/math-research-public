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
