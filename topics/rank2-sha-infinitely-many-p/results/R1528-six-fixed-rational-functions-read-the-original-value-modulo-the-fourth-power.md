# R1528 — 六种固定有理函数读取原值的模p四次幂检验

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-six-fixed-rational-functions-for-the-fourth-digit-test-on-the-curve-with-coefficient-225.md)。以下保留全部证明正文。

# Six fixed rational functions for the fourth-digit test on the curve with coefficient 225

Let $E:y^2=x^3+225$ over $K=\mathbf Q(\sqrt{-3})$, let $\delta^2=-3$, and use $\nu=dx/(2y)$. The additive uniformization has $x(s)=\wp(s)$, $y(s)=\wp'(s)/2$. We retain the whole original primitive orbit $\mathcal A$ of $\Omega/90$ of size $648$ and
$$
 T_p=\delta^{-1}\sum_{A\in\mathcal A}D^{p-2}x(A),\qquad D=d/\nu .
$$
Here $p$ is a sufficiently large good prime, with a place chosen in the fixed old division field. We give six expressions involving $p$th powers of fixed rational functions. A single fixed rule for taking Laurent coefficients applied to their weighted sum gives $\delta T_p/(6(p-1)!)$ modulo $p^4$. On the inert branch the roots which occur in a one-variable finite logarithm also have an exact description and an integral lift. We give the lift and its boundary contribution explicitly.

Fix $e^3=-225$, let $T_i=(e,0)$, and write $T_j,T_k$ for the other two nonzero points of $E[2]$. Put
$$
 \tau(s)=-\frac{y(s)}{(x(s)-e)^2-3e^2},\qquad
 Q(X)=1+12X+48X^2,\qquad
 \mathcal B(X)=\sum_{j\ge0}\frac{[x^j]Q(x)^{-1/2}}{2j+1}X^j .
$$
Thus $\tau=s+O(s^3)$, $\tau^{-2}=4(x(2s)-e)$, $(D\tau)^2=Q(e\tau^2)$ and
$s=\tau\mathcal B(e\tau^2)$. Let $(a,d_a)$ be the $648$ pairs from the primitive dyadic projection in [the derivation of the three pencil maps](../notes/2026-12-09-three-dyadic-pencil-maps-and-four-digits-from-fixed-division-coordinates-for-the-native-holomorphic-trace.md). To recall their marking, average the translated zeta functions at the six rotations $vA$ of each $A\in\mathcal A$ with coefficients $v^p/6$. Take the additive character of $E[2]$ transforming $\tau$ by its sign. The resulting differential descends along $\tau$ and has residues $d_a,-d_a$ at $a,-a$; choose one in each pair. The numbers $e a^2$ are distinct. All these data lie in $K(E[180])$, with the residues fixed separately for $p=1,5\bmod 6$. Write $b=(p-1)/2$. The exact coefficient formula there gives
$$
 \frac{\delta T_p}{6(p-1)!}
    =\sum_a d_a a^{-p}\left.
       [\,\mathcal B(ea^2v^2)^{-p}\,]_{\deg_v<d}\right|_{v=1},
 \qquad
 d=\begin{cases}p& p\text{ inert},\\p-1&p\text{ split}.\end{cases}       \tag{1}
$$
In the split case the omitted top term vanishes in the true old sum. The coefficients of $\mathcal B(ea^2v^2)$ and of its formal logarithm in degrees $<d$ are integral at the study prime. This includes the divided term in degree $p-1$ on the inert branch by the vanishing Cartier image of $\nu$.

## Six fixed functions and the coefficient functional

For a meromorphic elliptic germ $H$ put $\langle H\rangle_s=[s^0]H(s)=\operatorname{Res}_{s=0}H(s)\,ds/s$. The variable $s$ is the normalized additive parameter at the origin. With several variables apply this operation independently in each one. For a list of positive integers $\mathbf m=(m_1,\ldots,m_j)$ define on $\mathbf P^1\times E^j$ the fixed rational function
$$
 R_{a,\mathbf m}(v;P_1,\ldots,P_j)
      =\frac1{av}\prod_{h=1}^j
                   \left(1-\frac{av}{\tau(P_h)}\right)^{m_h} .
$$
Each factor in a numerator has simple poles at $E[2]$ as an elliptic function when $v$ is generic. At $v=1$ its zeros are the four original dyadic preimages of $a$. All the rational functions in this display are independent of $p$ on each of the two branches.

Use the following coefficients.
$$
\begin{array}{c|rrrrrr}
 \mathbf m&(1)&(1,1)&(2)&(1,1,1)&(1,2)&(3)\\ \hline
 c_{\mathbf m}&1&1&-1&1/6&-1/2&1/3
\end{array}
$$
Set $j_p=1$ if $p$ is inert and $j_p=2$ if $p$ is split. Then
$$
 \frac{\delta T_p}{6(p-1)!}
  \equiv
 \sum_a d_a\sum_{\mathbf m}c_{\mathbf m}\,[v^0]\!
       \left(\frac{v^{j_p}}{1-v}
          \left\langle R_{a,\mathbf m}(v;P_1,\ldots,P_j)^p
                                    \right\rangle_{s_1,\ldots,s_j}\right)
                         \pmod {p^4}.                              \tag{2}
$$
Here $1/(1-v)$ is expanded at zero. The elliptic Laurent coefficients are taken on each coefficient of the Laurent polynomial in $v$. Only total degree at most $p-1$ in the numerators is read on the inert branch, and at most $p-2$ on the split branch. In particular (2) retains the boundary in mixed products of logarithms.

To prove it, let $H=1/\tau(s)$. Formal change of variables in a residue gives, for every integer $n\ge1$,
$$
 \langle H^n\rangle_s
   =\operatorname{Res}_{t=0}t^{-n}d\log(t\mathcal B(et^2))
   =n[t^n]\log\mathcal B(et^2).                                   \tag{3}
$$
Consequently $\left\langle\log(1-avH)\right\rangle_s=-\log\mathcal B(ea^2v^2)$. Do every subsequent finite-series calculation in the quotient by $v^d$ from (1). By (3) the Laurent constant of each $H^n$ needed there is integral; this statement uses $d=p-1$ on the ordinary branch. Set $A=(1-avH)^p$, $U=A-1$. Every surviving coefficient of $U$ has its binomial factor in $p\mathbf Z_p$. In particular $\langle U^j\rangle_s$ belongs coefficientwise to $p^j$ in the truncated ring. Expanding $\log(1+U)$ and then its averaged exponential modulo $p^4$ gives
$$
 1+\langle U\rangle+
 \frac{\langle U\rangle^2-\langle U^2\rangle}{2}
 +\frac{\langle U\rangle^3-3\langle U\rangle\langle U^2\rangle+
                                2\langle U^3\rangle}{6}.
$$
All factorials or logarithmic denominators which occur have index $<p$, since the $v$-adic order of $U$ is positive. The exact expression before this expansion is $\exp(\langle\log A\rangle)=\mathcal B(ea^2v^2)^{-p}$. With $M_h=\langle A^h\rangle$, the display becomes
$$
 M_1+M_1^2-M_2+\frac{M_1^3-3M_1M_2+2M_3}{6}.
$$
Use independent $s$-variables for each factor of a product of the $M_h$. For any polynomial $F(v)$,
$$
 [v^0]\frac{v^{j_p}}{1-v}\,v^{-p}F(v)=\sum_{n=0}^{p-j_p}[v^n]F(v).
$$
This identity effects exactly the truncation of (1), even though $F$ itself can have much higher degree. Absorbing $a^{-p}v^{-p}$ into the displayed rational functions proves (2).

For example the actual first logarithm on the inert branch satisfies
$$
 2p[\log\mathcal B(ea^2v^2)]_{<p}\big|_{v=1}
 \equiv 2-
 \left\langle(1+aH)^p+(1-aH)^p\right\rangle_s
                         \pmod {p^2}.                              \tag{4}
$$
Indeed $\binom p n/p=(-1)^{n-1}/n\bmod p$ for $1\le n<p$ and the paired signs retain exactly the even powers. Formula (2) performs the corresponding second and third operations without dropping any terms across their common total-degree boundary.

## The moving polynomial on the supersingular fiber

Now suppose $p$ inert. Write $f_n=[X^n]\mathcal B(X)/\sqrt{Q(X)}$ and let $P^\circ(X)=\sum_{n=0}^{b-1}f_nX^n$. This polynomial and $f_b$ are integral at $p$. Over the good characteristic-zero model let
$$
 X(R)=\frac{x(R)/e-1}{12},\qquad
 g^\circ(R)=\frac{y(R)}{6e^2}P^\circ(X(R)).
$$
For $R=2P-T_i$ the addition formula gives $X(R)=e\tau(P)^2$ and $y(R)=6e^2\tau(P)D\tau(P)$. The identity $2X\mathcal B'+\mathcal B=Q^{-1/2}$ implies
$$
 [\,2XQ\partial_X+(Q+XQ')\,](\mathcal B/\sqrt Q)=1 .
$$
When applied to $P^\circ$, the left side differs from one in just the next two degrees. The omitted diagonal coefficient at degree $b$ is $(2b+1)f_b=p f_b$; the coefficient kept at degree $b+1$ is $48(2b+1)f_{b-1}$. It follows that in characteristic zero
$$
 dg^\circ(R)=\tfrac12\left(1+pX(R)^b(-f_b+48f_{b-1}X(R))\right)\nu(R).
                                                                    \tag{5}
$$
This keeps the divided top coefficient as an actual characteristic-zero number.

Write $C_p$ for the rational function in [the marked Cartier calculation](../notes/2026-12-09-fixed-torsion-differentials-after-cartier-descent-and-the-complete-weighted-hamilton-germ-at-an-inert-prime.md), uniquely normalized by its sole principal part $T^{-p}$ in the marked Honda coordinate, oddness, and $dC_p=-a_p\nu$, where
$$
 a_p=\binom b{(p-2)/3}\,225^{(p+1)/6}\ \bmod p\quad\text{is nonzero}.
$$
Its addition formula adds the $p$th power of the line slope to $C_p(P)+C_p(Q)$. At each fixed nonzero prime-to-$p$ torsion point $B$ it has value $Z(B)^p$, with $Z(B)=-(D^2\psi_m)(B)/(2m^2(D\psi_m)(B))$ for an annihilating integer $m$. In particular $C_p$ vanishes at all three nonzero points of $E[2]$.

Equation (5) gives the *entire function identity* on the special fiber
$$
                \overline {g^\circ}(R)=-C_p(R)/(2a_p).             \tag{6}
$$
In fact both sides have derivative $\nu/2$, with their only possible pole of order at most $p$ at $O$. The difference is a $p$th power with a root having at most a simple pole at $O$, hence constant on the elliptic curve. Both sides are odd. Thus $P^\circ$ reduces to a polynomial of exact degree $b-1$; by (6) its roots are simple. They are exactly the values $X(R)$ as $R$ runs modulo negation through the $p-3$ zeros of $C_p$ outside $E[2]$. No repeated or unmarked residue roots are added. At an original point $P$ above $a$,
$$
 \overline{P^\circ}(ea^2)=
 \frac{-Z(2P-T_i)^p}{2a_p\,a\,D\tau(P)}.                            \tag{7}
$$
At the good primes in question this denominator is a unit since the old odd component has order $45$. Thus the product of the root factors at an old mark has a fixed-torsion Frobenius value.

There is no common transformation $R\mapsto uR+T$ with $u\in\mu_6$ describing arithmetic Frobenius on all $p$ points of this zero fiber. Its Abel sum is zero since its divisor differs from $p[O]$ by a principal divisor. Such a transformation would give $[p]T=0$ and hence $T=O$ on the geometric supersingular fiber. The zero set is stable under $\omega$. Arithmetic Frobenius conjugates this action to $\bar\omega$, whereas $u$ commutes with it. All the zeros would then be annihilated by $\omega-\bar\omega$, impossible for $p>3$. This only rules out this specific common affine description.

## The integral residue of the truncation at one fixed point

Let $S$ be the set of the $b-1$ roots of $P^\circ$ in characteristic zero. By (6) they lift the distinct roots on the special fiber after unramified extension. For $\xi\in S$ choose any point $R_\xi$ with $X(R_\xi)=\xi$, and put $h(R)=12e^2/(x(R)-e)$. Thus $h(R_\xi)=e/\xi$. The elementary-symmetric data of a log coefficient in degree $j$ include the power sums of $h(R_\xi)$. For every $1\le j\le b$ there is the exact identity
$$
 2\sum_{\xi\in S} h(R_\xi)^j
  =-4^j\langle(x(s)-e)^j\rangle_s
   +(p-1)e^b f_b\,\mathbf1_{j=b} -h(T_j)^j-h(T_k)^j.              \tag{8}
$$
In this formula $T_j,T_k$ denote the other two fixed two-torsion points, independently of the exponent.

To check (8), apply the residue theorem on the characteristic-zero elliptic curve to $h^j\,d\log g^\circ$. At $O$ the factor $h^j$ vanishes. The zeros of $g^\circ$ away from $T_i$ give the moving pairs and $T_j,T_k$. Near $T_i+s$ one has
$$
 x(T_i+s)=e+\frac{3e^2}{x(s)-e},
 \quad h(T_i+s)=4(x(s)-e),\quad X(T_i+s)=\frac{e}{4(x(s)-e)} .
$$
Integrating (5) at that point gives
$$
 d\log g^\circ(T_i+s)=\frac{ds}{s}
 \left(1-(p-1)f_b(e/4)^b s^{p-1}+O(s^{p+1})\right).
$$
As $h^j$ has pole order $2j\le p-1$, only its fixed Laurent constant and the displayed boundary in the top degree contribute. This proves (8). In particular this calculation permits division by $p$ in an integral binomial difference before reducing; it never divides an unknown lift of (7) by $p$.

For completeness the residue formula specifies the boundary modulo $p$ itself:
$$
                    f_b=-e^{(p+1)/2}/a_p\pmod p.                   \tag{9}
$$
Indeed the Honda additive coordinate agrees with the characteristic-zero additive expansion through these orders (its logarithm first differs at $p^2$). The normalized expansion and sixth-root weight give $C_p(T)=T^{-p}-a_p T+O(T^{5p})$. The slope at the pair $(T,T_i)$ is $y/(x-e)=-T^{-1}-eT+O(T^3)$. The addition formula gives $C_p(T_i+T)=-a_pT-e^pT^p+O(T^{3p})$. Hence in $d\log C_p(T_i+T)$ the coefficient after its leading $dT/T$ in relative degree $p-1$ is $-e^p/a_p$. Comparison with (6) and (8) gives (9), using $4^{(p-1)/2}=1\bmod p$.

Finally the roots $T_j,T_k$ in (8) give the two root factors of $Q(e t^2)$ after $X=e t^2$. Thus the last two terms in (8) cancel those from $\tfrac12\log Q(e t^2)$. In degree $b$, $\log(\mathcal B/\sqrt Q)$ differs from $\log P^\circ$ by $f_bX^b$, whereas division by the exponent $2b=p-1$ in the root sum in (8) contributes $-f_bX^b$. This recovers (3) including that last coefficient. The same characteristic-zero computation can be performed in independent elliptic variables because the total degree cut bounds each separate pole order by $p-1$.

The test in (2) uses the original usual-primary bounds of [the Coates–Liang–Sujatha comparison at both reduction types](../notes/2026-12-09-one-coates-liang-sujatha-critical-value-at-both-reduction-types-of-the-curve-with-coefficient-225.md). A value nonzero modulo $p^4$ gives a finite usual primary group, and at an inert prime gives its vanishing. The universal quantifiers in (2) concern the rational functions and the Laurent-coefficient rule. In the elliptic variables that rule uses $ds/s$ in the additive uniformization. Replacing it by the Laurent constant in the algebraic parameter $\tau$ would change (3). Formula (2) establishes neither an algebraic de Rham realization for the whole rule nor a lower bound for its nonzero values as $p$ varies.
