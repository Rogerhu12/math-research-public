# R1256 — A complete linear-logarithm formula and the two exact short elliptic primitives

The original curves are \(E_j:y^2=x^3+37^j\), \(j=1,3\). For their tame test take a sufficiently large prime \(p\equiv5\pmod{222}\) and the complete original marks and inverse weights of [R1254](R1254-the-full-fourth-tame-digit-and-its-two-short-binomial-blocks.md). All identities of polynomials and differential connections below hold more generally for \(p\equiv5\pmod6\). No mark, cubic phase or dyadic fibre is replaced by an independently chosen one.

Write
\[
 E_0:y^2=x^3+1,\quad \eta=dx/(2y),\quad D=d/\eta,\quad
 k=(p-5)/6,\quad l=k+1,\quad m=(p-1)/2,
\]
and at \(O\) take \(s=x^{-1/2}=z+O(z^7)\), \(u=s^6\), with \(z=\int\eta\). Set
\[
 b_r=(-1)^r4^{-r}\binom{2r}{r},\quad b(u)=(1+u)^{-1/2},\quad
 H(u)=\sum_{r\ge0}\frac{b_ru^r}{6r+1},\quad z=sH(u),
\]
\[
 C_k(u)=\sum_{r=0}^k b_ru^r,\qquad
 H_k(u)=\sum_{r=0}^k\frac{b_ru^r}{6r+1},\qquad
 A(u)=\sum_{r=0}^m\frac{b_ru^r}{6r+1},\qquad
 \gamma=3(2k+1)b_k.
\]
All displayed truncated polynomials are integral at \(p\). The bare original coefficient is
\[
 g^-_{p-1}=\mathcal K_k(H^{-p}),\qquad
 \mathcal K_h(U)=-6\sum_{T/\mu_6}w_j(T)^{-1}x_Ty_T
 [u^h]\frac{b(u)U(u)}{1-x_T^3u}.
\]
It is automatically in \(p^2\). By R1251–R1252, a nonzero third digit on either fixed curve gives rank exactly two and trivial entire usual \(\Sha[p^\infty]\).

**The new statements are exact identities for the complete original source.** Its third digit has formula (B6), where every occurrence of a finite logarithm is linear and only its reduction modulo \(p\) is needed. The full short polynomial \(H_k\), as well as \(A\), has a fixed marked interpretation (B8). They agree at the genuine six-torsion point \((2,-3)\), which pays an extra factor of \(p\) on the unique exceptional denominator after the original dyadic translation. Section 4 gives a characteristic-zero connection for both entire short polynomials. Their omitted product tails are not discarded in any conclusion.

The special-fibre odd primitive \(S_p\) is characterized by \(DS_p=1\) and its only pole at \(O\), of order \(p\). Its leading coefficient is \(C_p\) in the parameter \(-x/y\). The [previous rational primitive proof](../notes/2026-12-07-rational-primitive-for-the-inert-plus-four-coefficients.md) gives \(S_p(T)=C_p\mathcal E_1^*(T)^p\) at the fixed prime-to-\(p\) torsion marks. The dyadic primitive in R1254 (8) is a different averaged function.

## A full boundary identity for the original third digit

Write $m=(p-1)/2$. The entire short binomial sum satisfies
$$
 (1+u)^{m+1}C_k(u)=1+3(2k+1)b_k u^l A(u)\pmod p,\qquad
 C_k(u)=\sum_{r=0}^k b_r u^r.                                      \tag{B1}
$$
Indeed $2(1+u)C_k'+C_k=(2k+1)b_k u^k$ exactly, while $A+6uA'=(1+u)^m\bmod p$. Since $l=1/6\bmod p$, derivatives of the two sides agree. The constants are one and the degrees at most $(2p-1)/3<p$. Thus the complete $C_k(x_T^{-3})$ also reduces to R1254 (8).

For the full lift set $P=[bH^{-p}]_{\le k}$, $a=[u^k]P$, $D_*=[(1+u)b(H'/H)H^{-p}]_{\le k-1}$. Differentiation gives
$$
                2(1+u)P'+P=(2k+1)a u^k-2pD_* .
$$
Through degree $k-1$ one can differentiate $bH^{-p}$ before truncating; degree $k$ on the left is $(2k+1)a$. Multiply by $(1+u)^m/2$ and integrate:
$$
 (1+u)^{m+1}P(u)
 =1+3(2k+1)a\,u^l\sum_{r=0}^m\binom mr\frac{u^r}{6r+1+p}
  +\frac p2\int_0^u(1+t)^m\big(P(t)-2D_*(t)\big)\,dt.              \tag{B2}
$$
The integral is a polynomial antiderivative with zero constant. Its denominators are at most $m+k+1<p$. The boundary denominators in (B2) are six times integers in that range.

Put $U_T=x_T^{-3}$, $V_T=x_T^2/y_T$, and
$$
 R_{p,*}(T)=\frac1{2y_T^p}\sum_{r=0}^m
                 \binom mr\frac{x_T^{3r+1}}{3r+1-2p},\qquad
 {\cal I}_{p,j}(B)=\sum_{T/\mu_6}w(T)^{-1}V_T^p
                     \int_0^{U_T}(1+t)^m B(t)\,dt.
$$
Now $1+U_T=y_T^2/x_T^3$ gives $x_Ty_T(x_T^3)^k/(1+U_T)^{m+1}=V_T^p$. In the boundary term $V_T^p U_T^l=x_T^{(3p-1)/2}/y_T^p$; reversing $r$ in (B2) sends $6r+1+p$ to $-2(3r+1-2p)$. With
$$
 {\cal R}_{p,j}=\sum_{T/\mu_6}w(T)^{-1}R_{p,*}(T),\qquad
 {\cal V}_{p,j}=\sum_{T/\mu_6}w(T)^{-1}V_T^p,
$$
R1254 (3) thus becomes
$$
 -g^-_{p-1}/6={\cal V}_{p,j}-3(2k+1)a\,{\cal R}_{p,j}
                     +\frac p2 {\cal I}_{p,j}(P-2D_*).               \tag{B3}
$$
The scalar boundary has an exact unmarked CM normalization:
$$
 a=[z^{p-1}]x(z)^{-2}=\frac{\delta^{p+1}-1}{4}[z^{p-1}]x(z),
 \qquad \delta=\sqrt{-3}.                                          \tag{B4}
$$
The first equality is residue change with $x^{-2}=s^4$. For $R=(0,1)$, addition gives $x(z+R)+x(z-R)=4/x(z)^2$. Summing $x(z+U)$ over $E[\delta]$ gives $\delta^2 x(\delta z)$ since the two sides have the same principal parts and constant Laurent term. This proves (B4).


On the two original rank-two lines one has
$$
                                {\cal R}_{p,j}\in p\mathcal O.       \tag{B5}
$$
Indeed $R_{p,*}$ reduces to $R$ of R1254 (8). By the dyadic distribution this is $R(T)=C_p\big(\frac13\sum_{D\in E[2]\setminus\{0\}}\mathcal E_1^*(T-D)\big)^p$. The identity for its complete weighted sum before the $p$th power is in characteristic zero. In fact after summing on **all** four $D$, the inner sum is independent of the dyadic mark of $T$. On the three nonzero dyadic marks in each original fibre the cubic weights add to zero. Removing $D=0$ therefore gives minus the actual mass $\sum_T w(T)\mathcal E_1^*(T)$, which is **exactly** zero on both curves, as proved in the [ordered central mass calculation](../notes/2026-12-07-the-exact-rank-zero-central-value-from-the-same-ordered-thirty-seven-isogenies.md). The weighted summands are invariant under $\mu_6$, so division by six gives the orbit sum. As $w^p=w^{-1}$ and $C_p$ lies in the prime field, reduction proves (B5).

In particular the complete third digit uses only one power of a finite logarithm, reduced modulo $p$. Explicitly
$$
 \begin{aligned}
 C_1&=[b\log A]_{\le k},&
 D_0&=[(1+u)b A'/A]_{\le k-1},&
 D_1&=[(1+u)b(A'/A)\log A]_{\le k-1},\\
 -g^-_{p-1}/6
 &={\cal V}_{p,j}
 -3(2k+1)\big(b_k-p[u^k]C_1\big)\,{\cal R}_{p,j}
 +\tfrac p2{\cal I}_{p,j}(C_k-2D_0)
 -\tfrac {p^2}2{\cal I}_{p,j}(C_1-2D_1)
 \pmod {p^3}.                                                      \tag{B6}
 \end{aligned}
$$
Through degree $k$, $A=H$ in characteristic zero. Hence $P=C_k-pC_1\bmod p^2$ and $D_*=D_0-pD_1\bmod p^2$ by expansion with unit denominators. In (B3) the error in replacing $a$ by $b_k-p[u^k]C_1$ has valuation at least two and multiplies (B5). The term $p[u^k]C_1$ also multiplies (B5), so only $C_1\bmod p$ enters there. These facts account for every term of the third digit. The first term of (B6) is a sum of $p$th powers of fixed algebraic numbers with their actual character weights. The logarithm is truncated before the polynomial antiderivatives and marked evaluations. One may compute $R_{p,*}=R_{p,1}+2pR_{p,2}+4p^2R_{p,3}\bmod p^3$ with $(3r+1)^d$ replacing $3r+1-2p$ in the definition of $R_{p,d}$. These denominators are units in the stated range. The residual boundary divided by $p$ and the marked antiderivatives in (B6) still require a cross-prime argument.

## Two lengths of the original elliptic integral

Let $\gamma=3(2k+1)b_k$, a unit at $p$. Then
$$
 C_p=\gamma^{-1},\qquad S_p=-\frac{y x^{(p-3)/2}}{\gamma}\,C_k(x^{-3}),
 \qquad x^m H_k(x^{-3})=\frac{\gamma}{2}(S_p^2-C_p^2 x^p).       \tag{B7}
$$
Indeed $2(1+u)C_k'+C_k=(2k+1)b_k u^k$. In characteristic $p$, $D(yx^{(p-3)/2}C_k)=-3x^{3k}(C_k+2(1+u)C_k')=-\gamma$. This is an odd polynomial in $x,y$ since $(p-3)/2-3k=1$. Its sole pole is at $O$, of order $p$. A difference of two such primitives is a $p$th power whose root has at most a single simple pole. Such a root is constant, so the odd normalization gives the first formula for $S_p$ and comparison of leading terms gives $C_p=1/\gamma$.

Next $H_k+6uH_k'=C_k$ gives $D(x^mH_k(x^{-3}))=-yx^{(p-3)/2}C_k=\gamma S_p$. Subtract $\gamma S_p^2/2$. The result is a $p$th power with its only pole at $O$ of order at most $2p$, so its root belongs to $\langle1,x\rangle$. The $\mu_6$-character of $x^m$ agrees with that of $x^p$ and is nontrivial, since $m\equiv p\equiv2\bmod3$. The constant vanishes and the coefficient at $x^p$ is $-\gamma C_p^2/2$ from the leading term of $S_p^2$. This proves (B7).

For any marked $T$ with finite nonzero $x_T,y_T$ this identifies the complete short polynomial as well as the long one:
$$
 H_k(x_T^{-3})=\frac{C_p}{2x_T^m}(a_T^2-x_T)^p,\qquad
 A(x_T^{-3})=-\frac{C_p y_T^p}{x_T^{(3p-1)/2}}
                 (a_T+x_T^2/y_T)^p.                                \tag{B8}
$$
The second identity is R1254 (8), where the dyadically averaged primitive is evaluated at the same mark. To see an exact common endpoint, take $R=(0,1)$ and $D_0=(-1,0)$. Their sum is $T=(2,-3)$. Oddness and $\mu_3$ give $a_{D_0}=a_R=0$, and the addition formula gives $a_T=(1-0)/(0+1)=1$. Consequently
$$
 H_k(1/8)=-C_p2^{-(p+1)/2}=A(1/8) \pmod p,                        \tag{B9}
$$
since the second expression in (B8) gives $-C_p2^{-(3p-1)/2}$ and the exponents differ by $p-1$.

## The exceptional antiderivative coefficient after a true dyadic translation

In characteristic zero the boundary $R_{p,*}$ in (B3) satisfies an exact primitive identity. For $v=1/x,\ \tau=-y/x^2$ and $V=x^2/y$, put $f(v)=v+v^4$, so $\tau^2=f(v)$ and $\eta=dv/(2\tau)$. Its formula gives
$$
 \frac{R_{p,*}(P)}{V(P)^p}=\frac12\sum_{r=0}^{m}\binom mr
                  \frac{x(P)^{3r+1-2p}}{3r+1-2p}
       =-\frac12\int_0^{v(P)} f(v)^m\,dv.                          \tag{B10}
$$
Indeed the derivative of the middle expression is $V^{-p}\eta=-f(v)^m dv/2$, and it vanishes at $O$. For a genuine dyadic point $(d,0)$, $d^3=-1$, addition gives
$$
 x(P+(d,0))=\frac{d(x+2d)}{x-d},\quad
 y(P+(d,0))=-\frac{3d^2y}{(x-d)^2},\quad
 V(P+(d,0))=-\frac13(1+2dv)^2 V(P).
$$
Set $t=1+2dv$. Up to a constant unit at $p$, the differential of the translated (B10) is $F(t)^m t^{-2p}\,dt$, where
$$
 F(t)=(t-1)^4-8(t-1)=(t-1)(t-3)(t^2+3).
$$
Indeed $f((t-1)/(2d))=-F(t)/(16d)$. The degrees of $F^m$ range from zero through $2p-2$. The unique integration denominator divisible by $p$ is $-p$, for the coefficient of $t^{p-1}$. For every prime under consideration
$$
                         [t^{p-1}]F(t)^m\equiv0\pmod{p^2}.           \tag{B11}
$$
To prove this integral assertion take $d=-1$ so $16^{-1}F(t)=f((1-t)/2)$. The coefficient on the left divided by $16^m$ is
$$
 \sum_{r=l}^{m}\binom mr 2^{-(m+3r)}
                          \binom{m+3r}{p-1}.
$$
The term $r=k$ has $m+3k=p-3$, and the first contributing term, at $r=l$, has $m+3l=p$. The maximum is $2p-2$. For $m+3r=p+e$ with $0\le e\le p-2$, one has
$\binom{p+e}{p-1}/p=\binom{p+e}{e}/(e+1)\equiv1/(e+1)\bmod p$.
Here $2(e+1)\equiv6r+1\bmod p$ and $\binom mr\equiv b_r\bmod p$. Thus the preceding sum divided by $p$ is congruent to
$2^{1-m}(A(1/8)-H_k(1/8))$, which vanishes by (B9). After integration the coefficient of the unique $t^{-p}$ term therefore still belongs to $p\mathcal O$. Its multiplicative normalizations in the translation of (B10) are all $p$-units. The other Laurent terms in that translation and the truncated logarithm in (B6) remain in the original coordinate test. This calculation supplies one extra digit on that genuine exceptional coefficient. It gives no cross-prime nonvanishing assertion for the full test.


## 4. The characteristic-zero connection of both complete short polynomials

This identity does not merely identify their reductions. Over characteristic zero put
\[
 \Phi_p=x^mH_k(x^{-3}),\qquad
 \Sigma_p=-\frac{yx^{m-1}}{\gamma}C_k(x^{-3}),\qquad
 \nabla_p=D-p\,\frac yx.
\]
The binomial recurrence and \(H_k+6uH_k'=C_k\) give exactly
\[
 \boxed{\quad \nabla_p\Sigma_p=1,\qquad
                   \nabla_p\Phi_p=\gamma\Sigma_p.\quad}             \tag{B12}
\]
For the first equation direct differentiation gives
\[
 D\bigl(yx^{m-1}C_k(x^{-3})\bigr)
 =p\frac yx\,yx^{m-1}C_k(x^{-3})
   -3x^{m-2}\bigl(C_k+2(1+u)C_k'\bigr).
\]
The last term is \(-\gamma\), since \(m-2=3k\). For the second,
\[
 D(x^mH_k)=p\frac yx\,x^mH_k-yx^{m-1}(H_k+6uH_k'),
\]
which is the asserted equation.

On the fixed auxiliary curve
\[
 \mathscr C:Y^2=1+s^6,\qquad x=s^{-2},\quad y=-Y/s^3,\quad D=Y\,d/ds,
\]
let \(W_p=sH_k(s^6)\). Then (B12) has the equivalent entire polynomial form
\[
 DW_p=Y C_k(s^6),\qquad D^2W_p=\gamma s^p,\qquad
 W_p(0)=0,\quad DW_p(0)=1.                                        \tag{B13}
\]
Indeed \(D(YC_k)=3s^5(C_k+2(1+s^6)C_k')=\gamma s^p\).
This supplies a single fixed differential expression for the family; its exponent and its truncated solution still depend on \(p\). The germ
\(\log(W_p/s)\) agrees with \(\log H(s^6)\) through degree \(6k=p-5\). Equality of those jets is not asserted to be equality of Coleman values at the marked points.

## 5. Independent checks and the remaining original residue

The root independently formed the exact central binomial integers, reduced them modulo \(p^3\), exponentiated the original \(H^{-p}\) and checked every coefficient of the untruncated polynomial identity (B2). This does not create \(P\) from its differential equation. The same [standalone script](../scripts/check_native_short_boundary.js) separately evaluates both full polynomials in (B9), and expands the original quartic \(F(t)^m\) to check the integral congruence (B11).

| \(p\) | coefficients of (B2) checked mod \(p^3\) | \(H_k(1/8)=A(1/8)\pmod p\) | \([t^{p-1}]F^m\bmod p^2\) |
|---:|---:|---:|---:|
| 11 | 8 | 6 | 0 |
| 17 | 12 | 12 | 0 |
| 23 | 16 | 13 | 0 |
| 29 | 20 | 14 | 0 |
| 41 | 28 | 13 | 0 |
| 47 | 32 | 40 | 0 |
| 71 | 48 | 2 | 0 |
| 227 | 152 | 201 | 0 |

All 316 coefficients and all endpoint and exceptional-denominator checks passed. The small primes test the universal algebra and do not expand the ray of the original \(37\) arithmetic statement.

The complete weighted boundary divided by \(p\), the remaining Laurent terms after a dyadic translation, and the actual marked integrals in (B6) remain part of the third-digit test. None is set to zero by this result. Nonvanishing of the full native residue for infinitely many different study primes, or another fixed-curve route, is still required.

The complete source proofs, independently reviewed above, are retained in [the fourth-digit research note](../notes/2026-12-07-the-fourth-tame-place-digit-and-its-two-short-binomial-blocks.md) and [the short primitive research note](../notes/2026-12-07-the-complete-short-elliptic-primitive-and-its-dyadic-exceptional-denominator.md).
