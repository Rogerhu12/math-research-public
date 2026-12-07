# R1237：原完整标记读数由末四阶导数确定及其归一固定连接

**状态：已证明。** 会话 Astra-rank2-Sha-405cb21f-20261207，2026-12-07。

R1236 的实际函数 $W$ 在固定向量扩张上有总极界 $3p+2$、竖直次数至多二。在这个界内，任意两个候选若具有相同的二阶导数，或者相同的四阶导数，则其**全部原标记加权值相同**。这实际消除了末端积分的 Frobenius 自由项：它们由 $\mu_6$ 权逐项消掉，唯一可见的常数原函数槽再由已证明的原低阶零关系消掉。以下同时给出中心低 Frobenius 过滤到固定向量扩张连接的精确归一比较，含所有原扭点的值。

根逐项核对导数的总极增长、$D^pf=c\partial_u f$ 后的次数限制、逐级积分时的整极界、全部 $\mu_6$ 权及唯一例外槽。亦独立核 $D^2F=cv/3$ 的两次排常数、除以 $p$ 的 Leibniz 模式、$LB=x^p$ 的原整数首项，以及 $\iota_p$ 的两个算子与全部真实标记。比较引理允许选择更方便的完整原函数，并未证明其无穷素数非零。

Fix $K=\mathbb Q(\sqrt{-3})$, $E_0:y^2=x^3+1$, the original conductor $2\sqrt{-3}\,37$, and either $j=1$ or $3$. Write $T_b$ for the original primitive conductor marks, $a_T$ for the algebraic second-kind coordinates of their canonical torsion lifts to the universal vectorial extension, and $e_{T_b}=-w_j(b)^{-1}$. Work over a perfect residue field $k$ containing the reductions of these marks and the fixed coefficients, at a sufficiently large good prime $p\equiv5\bmod 6$. All the equalities below involving derivatives and pole bounds are on the special fibre. Define the actual functional
$$
 \mathcal A_j(f)=\sum_T e_T f(T,a_T).
$$
The [two original inert Selmer inequalities](../notes/2026-12-07-two-independent-first-layer-characters-and-the-middle-inert-coefficient.md) give finiteness of the entire usual $\Sha(E_j/\mathbb Q)[p^\infty]$ when the native $h_{3,j}(p)$ is nonzero. The [fixed deformation](R1235-two-integral-invariant-operators-on-one-fixed-deformation.md) and the [central symmetric-square calculation](R1236-the-relative-primitive-and-the-complete-fixed-vector-extension-source.md) express this same coefficient, up to the specified nonzero scalar and field Frobenius, by $\mathcal A_j(W)$.

## The bound and the original torsion coordinate

On the affine chart with second-kind coordinate $u$, the invariant derivative satisfies
$$
 Dx=2y,\qquad Dy=3x^2,\qquad Du=-x .
$$
For $f=\sum_m f_m(P)u^m$ with coefficients in $k(E_0)$, say its total pole bound is $M$ if every $f_m$ is regular off $O$ and has pole order at $O$ at most $M-m$. This convention assigns weight one to $u$. It bounds the coefficients individually. The Leibniz rule and $Du=-x$ show that $D$ increases this bound by at most one. The actual source is
$$
 v=y+xu,\qquad F=D^{p-4}(v^2),\qquad W=\widehat L^{\,2}F .
$$
Here $\widehat L$ is the integral divided order-$p$ operator of the central calculation, obtained in characteristic zero before reduction. Each application raises the total bound by at most $p$: the numerator is $D^p$ with lower invariant and vertical derivatives subtracted, and division by the constant $p$ does not enlarge the geometric pole divisor. Integrality on the chart then gives the same coefficient bounds after reduction. Since $v^2$ has bound six, $F$ has bound $p+2$ and $W$ has bound $3p+2$. The degree in $u$ stays at most two.

We use two marked facts. On $k(E_0)[u]$, $D^p=c\,\partial_u$ for some $c\in k^\times$. Indeed $D^p$ is a derivation, its restriction to $k(E_0)$ vanishes by supersingularity, and $D^pu=c\ne0$ by the central formula. The rational function $S=(-D^{p-2}x)/c$ has only the pole $O$ of order at most $p$ and $DS=1$. At the chosen marks,
$$
 S(T)=s\,a_T^p,\qquad s\in k^\times\text{ independent of }T .
$$
This is the canonical torsion evaluation of the primitive in the linked central calculation. For $\nu\in\mu_6$ the actual weights and coordinates satisfy $e_{\nu T}=\nu^{-1}e_T$ and $a_{\nu T}=\nu^{-1}a_T$. Moreover
$$
 \sum_T e_T a_T^p=0. \tag{1}
$$
To see the last equality, $e_{T_b}^{1/p}=-w_j(b)$ since $p$ acts on $\mu_6$ by inversion. The characteristic-zero sum of $w_j(b)a_{T_b}$ is the actual weight-one shifted Eisenstein evaluation, proportional to the central value of the original $E_j$. It vanishes for both $j$ by the [fixed two marked rank-two lines calculation](../notes/2026-12-07-two-rank-two-lines-at-thirty-seven-and-their-common-theta-factor.md). Reduce this fixed tame identity and take the $p$th power. There is also a direct check from the previously established native lower gate: R1235 gives $F_1(E_0)=-\sum_Te_T D^{p-2}x(T)=0\bmod p$, while R1236 gives $D^{p-2}x(T)=a_T^p$. Thus (1) uses the original complete marked value.

## A comparison after at most four derivatives

Fix an integer $C$ independent of $p$. Let $f\in k(E_0)[u]$ have degree in $u$ less than $p$ and total pole bound at most $3p+C$. For $p$ sufficiently large in terms of $C$, and $1\le k_0\le4$,
$$
             D^{k_0}f=0 \quad\Longrightarrow\quad \mathcal A_j(f)=0 .       \tag{2}
$$
In particular one can compare any two bounded candidates by comparing their second or fourth derivatives on the whole affine chart.

First $D^pf=0$, hence $\partial_u f=0$. The degree assumption gives $f\in k(E_0)$. The constants of the nonzero derivation $D$ on this one-variable function field are $k(E_0)^p$: the extension over the $p$th powers has degree $p$. For $i=k_0-1$ the function $D^if/i!$ is consequently $R_i^p$. It has only pole $O$ and pole order at most $3p+C+i$. Subtract $S^iR_i^p$ from $f$ and continue with $i-1$. The hypotheses $DS=1$ and $i<p$ give $D^i(S^iR_i^p)=i!R_i^p$. This produces
$$
 f=\sum_{i=0}^{k_0-1} S^i R_i^p,\qquad R_i\in\mathcal L((3+k_0-1-i)O).       \tag{3}
$$
For the bound, take $p>\max(C,0)+4$. The top term has $R_{k_0-1}$ of pole order at most three. At a later step, differentiating the original $f$ $i$ times still gives pole order $<4p$. Each subtracted term with $h>i$ contributes to this derivative a constant multiple of $S^{h-i}R_h^p$, with bound
$$
 (h-i)p+(3+k_0-1-h)p=(3+k_0-1-i)p .
$$
Taking $p$th roots proves (3), including regularity away from $O$.

A basis of $\mathcal L(6O)$ has monomials $1,x,y,x^2,xy,x^3$ with pole orders $d=0,2,3,4,5,6$. The monomial of order $d$ transforms under multiplication by $\nu$ as $\nu^{-d}$. In the actual evaluation of an individual monomial $m_d$ in (3), the integrand
$$
 e_T S(T)^i m_d(T)^p=s^i e_T\big(a_T^i m_d(T)\big)^p
$$
acquires the factor $\nu^{i+d-1}$ under $T\mapsto\nu T$. Thus its sum over a $\mu_6$-orbit vanishes unless $i+d\equiv1\bmod6$. Bound (3) gives $i+d\le3+k_0-1\le6$. The only surviving possibility is $i=1,d=0$, since there is no elliptic monomial with one simple pole. Its complete sum vanishes by (1). This proves (2).

## The linear source

Here the linear comparison also has a short direct proof. Since $D^2v=6xv$ and $\partial_u v=x$,
$$
 D^4F=D^p(v^2)=2c\,xv=(c/3)D^2v .
$$
Thus $B=D^2F-cv/3$ satisfies $D^2 B=0$. By $D^p=c\partial_u$ it is independent of $u$. It has only pole $O$ of order at most $p+4$, and $DB$ is a $p$th power whose root has at most one simple pole for $p>5$. The root is therefore constant. Under $\mu_6$, $v$ has weight three in the convention above and $D$ increases weight by one. Consequently $DB$ has weight $p+5\equiv4\bmod6$ and this constant is zero. Now $B$ itself is a $p$th power whose root has at most one simple pole. Its weight $p+4\equiv3\bmod6$ forces it to vanish. Since $D$ commutes with $\widehat L$, we obtain
$$
 D^2W=(c/3)\widehat L^{\,2}v,\qquad
 D^4W=2c\,\widehat L^{\,2}(xv).                                   \tag{4}
$$
Any $\widetilde W$ satisfying the same degree and pole bounds with $(c/3)\widehat L^{\,2}v$ as its second derivative therefore has $\mathcal A_j(\widetilde W)=\mathcal A_j(W)$. The same comparison holds using $D^4$ in (2). Formula (4) permits reconstruction from a source linear in $u$ without choosing the last two constants of integration. Deciding whether the resulting complete marked value is nonzero for infinitely many inert primes remains open.

## The fixed connection on the low Frobenius filtration

There is also an exact identification of the filtered constants used above with a fixed connection and its original marked values. It is valid on the central elliptic curve. Use the scalar integral operator $L=D^p/p$ on $E_0$ in characteristic zero and reduce its action modulo $p$. Here the supersingular identity $D^p=0$ on the scalar special-fibre function field makes $L$ well defined on reductions of integral functions: changing a lift by $ph$ changes its image by $D^ph\equiv0$. It commutes with $D$. Over an open set, the same argument works for regular functions and defines a connection on the Frobenius pushforward of the scalar structure sheaf.

In detail the product rule gives
$$
 -L(r^p)=(Dr)^p,\qquad
 -L(r^p f)=(Dr)^p f-r^p L(f).
$$
For the first formula apply $D^p/p$ to $p$ factors $r$. The terms putting all $p$ derivatives on a single factor sum to $r^{p-1}D^p r$, which reduces to zero. The terms giving exactly one derivative to each factor give $(p-1)!(Dr)^p$. The total coefficient of every other derivative pattern is divisible by $p$ after the division: if the numbers of factors differentiated $i$ times are $m_i$, it is $(p-1)!\,p!/\!\left(\prod_i m_i!\prod_i(i!)^{m_i}\right)$ and all denominator factorials are units. The second formula follows because $D^i(r^p)=0$ modulo $p$ for $0<i<p$.

Set $B=D^{p-2}x$, so $DB=-c$, $D^2B=0$ and $B(T)=a_T^p$. Then
$$
                       L B=x^p.                                     \tag{5}
$$
Indeed $D L B=L D B=0$ shows that $L B$ is a $p$th power. Its only possible pole is $O$ of order at most $2p$. Hence it is a linear combination of $1$ and $x^p$. Its $\mu_6$-type excludes the constant. At $O$ the leading coefficient of $LB=D^{2p-2}x/p$ in a Néron parameter is $(2p-1)!/p\equiv((p-1)!)^2\equiv1\bmod p$, proving (5).

For any $H(P,u)=\sum_{i=0}^{r}h_i(P)u^i$ with $r<p$ let
$$
 \iota_p(H)=\sum_{i=0}^{r} h_i^p B^i\in k(E_0).
$$
For polynomials regular at the marked lifts this gives the simultaneous equalities
$$
 -L\iota_p(H)=\iota_p(DH),\qquad
 D\iota_p(H)=-c\,\iota_p(\partial_u H),\qquad
 \iota_p(H)(T)=H(T,a_T)^p .                                       \tag{6}
$$
In the first equality, $L(B^i)=i B^{i-1}LB$ for $i<p$. To see this, apply the divided binary product rule to $B^{i-1}B$. For a cross term to survive, the first factor must receive at most $i-1$ derivatives and the second at most one, since $D^2B=0$. This accounts for fewer than $p$ derivatives. Now use (5), $Du=-x$, and the preceding product rule with $h_i^p$. The other two equalities follow directly from $DB=-c$ and the original tame torsion relation.

Over $k(E_0)^p$ the image of degree at most $r$ is exactly $\ker D^{r+1}$ for $r<p$, by successive differentiation with $DB=-c$. Locally the underlying filtration on $F_*\mathcal O_{E_0}$ has rank $r+1$. Indeed the Cartier identity for the invariant differential gives local regular primitives with derivative one. They differ on overlaps by $p$th powers, and their powers of degree at most $r$ form a basis for the filtration. Its rank-two term is a nonsplit extension of $\mathcal O$ by $\mathcal O$: a splitting would give a global regular primitive with derivative one on a proper elliptic curve. Formula (6) specifies the connection on the full rational filtration, including its scale at the chosen marks. The map also applies to $W$ since its vertical degree is two. Its scalar representative can have pole order growing quadratically with $p$; (6) does not give a fixed scalar function whose complete value settles the horizontal prime condition.
