# R3308 — A uniform two-point denominator gcd bound on the original CM curve from the independently checked four-term height inequality

**状态：已证明（以文内引用的 sharp higher abc 定理为输入的推论；单列该外部依赖）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-uniform-two-point-denominator-gcd-bound-on-the-original-cm-curve-from-the-independently-checked-four-term-height-inequality.md)。以下保留全部证明正文。

# A uniform two-point denominator gcd bound on the original CM curve from the independently checked four-term height inequality

Let $A:y^2=x^3+225$. For a number field $F$ and $R\in A(F)\setminus\{O\}$, write $d_v(R)=\max(0,-\operatorname{ord}_v x(R)/2)$ at finite places $v\nmid30$, using integral valuations. The value is the formal depth when $R$ reduces to $O$. For two such points put
$$
 \mathcal G_F(R,S)=\frac1{[F:\mathbf Q]}
       \sum_{v\nmid30}\min(d_v(R),d_v(S))\log Nv.
$$

For every $\epsilon>0$ there is a proper closed subset $Z_\epsilon\subset A^2$ over $\mathbf Q$, independent of $F$, such that for every $\nu>0$ there is a constant $C_{\epsilon,\nu}$ for which
$$
 \mathcal G_F(R,S)\le
  \epsilon\big(\widehat h(R)+\widehat h(S)\big)
      +C_{\epsilon,\nu}[F:\mathbf Q]^\nu(1+\log\operatorname{rd} F)      \tag{1}
$$
whenever $(R,S)\in(A^2\setminus Z_\epsilon)(F)$. On a fixed subgroup of $A(\overline{\mathbf Q})$ of finite rank, the exceptions for pairs are contained in finitely many points and translates of elliptic subgroups of $A^2$. In particular this last assertion applies on the full divisible hull of the original point lattice enlarged by its CM multiples and all torsion.

The arithmetic input is exactly the [independently checked SharpHigherABC statement](https://math.mit.edu/~drew/abc/#SharpHigherABC) with three and four coordinates, in each case taking both fields equal to $F$ and relative degree bound one. For the four-coordinate inequality the exceptional homogeneous polynomial is allowed. No comparison of a general-variety Vojta declaration is required. Formula (1) controls the overlap of the short reduction relations that occur in the original elliptic prime sieve. Splitting of a halving field by itself supplies no pair of short global points with a large value of $\mathcal G_F$.

## A dominant four-term map

Use the function
$$
                     u(B)=-x(B)^3/225,\qquad 1-u(B)=y(B)^2/225 .
$$
It has a single pole at $O$ of order six and its zeros are precisely $(0,\pm15)$, two nonzero three-torsion points. Indeed their horizontal tangent lines meet the cubic with multiplicity three. We have $h(u(B))=6\widehat h(B)+O_A(1)$ for the absolute logarithmic height. At every $v\nmid30$, the positive valuation of $u$ is a multiple of three, the positive valuation of $1-u$ is a multiple of two and the pole order is $6d_v(B)$. For $x\ne0,1$ in $F$, let $r_F(x)$ be the normalized sum of $\log Nv$ over the finite places with $x$ outside the three-point integral units, that is, $\operatorname{ord}_v x\ne0$ or $\operatorname{ord}_v(1-x)>0$. For $x=u(B)$,
$$
             r_F(x)\le \tfrac13 h(x)+\tfrac12 h(1-x)+\tfrac16h(x)+O(1)
                       \le h(x)+O(1).                                   \tag{2}
$$
The finitely many excluded rational primes contribute a uniform constant. Each positive or negative valuation sum, with its multiplicity, is bounded by the corresponding absolute height.

Fix $J\ge1$. For $0\le j<J$, set $x_j=u([3^j]R)$, $y=u(S)$ and use the four nonzero coordinates
$$
                    (x_j y,\;x_j(1-y),\;1-x_j,\;-1).                    \tag{3}
$$
They sum to zero. The first three coordinates define a dominant rational map $A^2\dashrightarrow\mathbf P^2$: on its dense open image the two scalar coordinates can be recovered as $x_j=(a+b)/(a+b+c)$ and $y=a/(a+b)$, and the two maps from $A$ to $\mathbf P^1$ are nonconstant. For a given error parameter $\eta>0$, SharpHigherABC gives a nonzero homogeneous polynomial in three variables. Its zero locus therefore pulls back for each $j$ to a proper closed subset after adding the indeterminacy locus. Adjoin the loci where (3) is undefined or a coordinate is zero. The finite union is still proper and defined over $\mathbf Q$. Its choice is independent of $F$ and of $\nu$ by the quantifier order of that theorem.

Let $H_j$ be the absolute projective height of (3), and let $D_0$ denote the same sum as $\mathcal G_F$ with both positive depths truncated to one. The radical of (3) is contained in the union of the supports counted by $r_F(x_j)$ and $r_F(y)$. Every good place counted by $D_0$ occurs in both supports because $[3^j]R$ and $S$ both reduce to $O$. Write $B_\nu(F)=[F:\mathbf Q]^\nu(1+\log\operatorname{rd} F)$. By (2) the four-term inequality gives
$$
                  H_j\le(1+\eta)(h(x_j)+h(y)-D_0)+O_{\eta,\nu}(B_\nu(F)).
                                                                         \tag{4}
$$

## Accounting for the missing height

In (3), homogenizing the two scalar coordinates separately gives sections of bidegree $(1,1)$ with a single common zero $(x_j,y)=(0,\infty)$. At a nonarchimedean absolute value the deficit of the local log maximum in (3) relative to $\log^+|x_j|+\log^+|y|$ is exactly
$$
                        \min(\log^+|x_j|^{-1},\,\log^+|y|).
$$
Indeed when $|x_j|\ge1$, either $|y|$ or $|1-y|$ attains $\max(1,|y|)$, and the coordinate $-1$ covers the remaining integral case. When $|x_j|<1<|y|$, the local maximum of (3) is $\max(1,|x_j y|)$. At the archimedean places the deficit is at most the same expression plus $\log2$, since $\max(|y|,|1-y|)\ge\frac12\max(1,|y|)$.

For each good finite place, at most one $x_j$ can have positive valuation. If $[3^j]R$ reduces to one of $(0,\pm15)$, then $[3^{j+1}]R$ reduces to $O$, and so do all subsequent multiples. Thus the sum of the deficits over $j$ at that place is at most $\log^+|y|$. At each remaining place, the zero sets of any two functions $u\circ[3^j]$, $u\circ[3^l]$ on $A$ are disjoint over $\overline{\mathbf Q}$ for the same reason. This gives a field-independent local bound for the smaller of the two quantities $\log^+|x_j|^{-1}$ and $\log^+|x_l|^{-1}$. Concretely the map $A\to(\mathbf P^1)^2$ defined by these two functions has proper closed image avoiding $(0,0)$. In the affine neighborhood of $(0,0)$ take a polynomial $f(X,Y)$ over $\mathbf Q$ vanishing on the image with $f(0,0)\ne0$. If both arguments have absolute value at most one, the identity $f(x_j,x_l)=0$ bounds $\max(|x_j|,|x_l|)$ from below by a positive constant depending only on the rational coefficients and the base place. This works also in all extensions of that absolute value. Taking the largest of the finitely many such local bounds, all but one deficit are bounded at a given place. Since the normalized local weights above a fixed rational place sum to one when the absolute values extend the usual rational normalizations, we conclude
$$
           \sum_{j<J}\big(h(x_j)+h(y)-H_j\big)\le h(y)+O_J(1).           \tag{5}
$$

Rearrange (4), sum it and use (5). Since $h(x_j)=6\cdot9^j\widehat h(R)+O(1)$, this yields
$$
 D_0\le \frac{6}{J}\widehat h(S)
       +\frac{6\eta}{J}\sum_{j<J}9^j\,\widehat h(R)
       +6\eta\widehat h(S)+O_{J,\eta,\nu}(B_\nu(F)).                    \tag{6}
$$
Choose $J$ large and then $\eta$ small in terms of $\epsilon$, so that all coefficients in (6) cost at most half the required tolerance.

## Restoring multiplicities and the exceptional set

For $x=u(R)$ sharpen (2) by retaining the saved multiplicity at its poles:
$$
 r_F(x)+\frac1{[F:\mathbf Q]}
  \sum_{\substack{v\nmid30\\d_v(R)\ge1}}(d_v(R)-1)\log Nv
                    \le h(x)+O(1).                                       \tag{7}
$$
This is the same three disjoint supports count, before the pole orders were discarded. In the three-coordinate case the exceptional polynomial is $1$. Apply SharpHigherABC to $(x,1-x,-1)$, whose height is at least $h(x)$. Equations (7) and the resulting lower bound for $r_F(x)$ bound the displayed sum by $\eta' h(x)+O_{\eta',\nu}(B_\nu(F))$ for every fixed $\eta'>0$. Since $\mathcal G_F-D_0$ is at most that sum, take $\eta'$ small enough to finish (1). The proof is symmetric in the two points at the level of its conclusion.

Finally, apply the [finite-rank Mordell–Lang theorem of McQuillan](https://geodesic.mathdoc.fr/item/IM_1995__120_2_144272/) to each component of the intersection of $Z_\epsilon$ with the product of the fixed finite-rank group. The Zariski closure of this intersection is a finite union of point or elliptic subgroup translates in $A^2$. Every elliptic subgroup lies in the kernel of some nonzero map $(R,S)\mapsto[\alpha]R+[\beta]S$ with $\alpha,\beta\in\mathbf Z[\omega]$, by the isogeny decomposition of $A^2$. Thus the exceptions on that group are covered by finitely many fixed affine CM relations and finitely many points, independently of the division fields in which the points are evaluated.
