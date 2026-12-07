# The complete short elliptic primitive and its dyadic exceptional denominator

Let $E:y^2=x^3+1$, $\eta=dx/(2y)$ and $D=d/\eta$. The polynomial identities below hold at all primes $p=6l-1\ge5$. For the original tame-coordinate test take the ray and the fixed ordered marks in the [fourth-digit calculation](2026-12-07-the-fourth-tame-place-digit-and-its-two-short-binomial-blocks.md). Set $k=l-1$, $m=(p-1)/2$, $u=x^{-3}$,
$$
 b_r=(-1)^r4^{-r}\binom{2r}r,\quad C_k(u)=\sum_{r=0}^k b_r u^r,\quad
 H_k(u)=\sum_{r=0}^k\frac{b_r u^r}{6r+1},\quad
 A(u)=\sum_{r=0}^m\frac{b_r u^r}{6r+1}.
$$
All these coefficients are integral at $p$: the first positive $r$ with $6r+1=0\bmod p$ is $(5p-1)/6>m$. Write $S_p$ for the odd primitive with $DS_p=1$ and its only pole at $O$ of order $p$, and $C_p$ for its leading coefficient in the parameter $-x/y$. The [rational-primitive construction](2026-12-07-rational-primitive-for-the-inert-plus-four-coefficients.md) gives $S_p(T)=C_p a_T^p$ for fixed prime-to-$p$ torsion $T\ne O$, where $a_T=\mathcal E_1^*(T)$. Fixed algebraic numbers below are reduced at the same place as the marks. The global equalities involving $S_p$ take place in the special fibre.

## Two lengths of the original elliptic integral

Let $\gamma=3(2k+1)b_k$, a unit at $p$. Then
$$
 C_p=\gamma^{-1},\qquad S_p=-\frac{y x^{(p-3)/2}}{\gamma}\,C_k(x^{-3}),
 \qquad x^m H_k(x^{-3})=\frac{\gamma}{2}(S_p^2-C_p^2 x^p).       \tag{1}
$$
Indeed $2(1+u)C_k'+C_k=(2k+1)b_k u^k$. In characteristic $p$, $D(yx^{(p-3)/2}C_k)=-3x^{3k}(C_k+2(1+u)C_k')=-\gamma$. This is an odd polynomial in $x,y$ since $(p-3)/2-3k=1$. Its sole pole is at $O$, of order $p$. A difference of two such primitives is a $p$th power whose root has at most a single simple pole. Such a root is constant, so the odd normalization gives the first formula for $S_p$ and comparison of leading terms gives $C_p=1/\gamma$.

Next $H_k+6uH_k'=C_k$ gives $D(x^mH_k(x^{-3}))=-yx^{(p-3)/2}C_k=\gamma S_p$. Subtract $\gamma S_p^2/2$. The result is a $p$th power with its only pole at $O$ of order at most $2p$, so its root belongs to $\langle1,x\rangle$. The $\mu_6$-character of $x^m$ agrees with that of $x^p$ and is nontrivial, since $m\equiv p\equiv2\bmod3$. The constant vanishes and the coefficient at $x^p$ is $-\gamma C_p^2/2$ from the leading term of $S_p^2$. This proves (1).

For any marked $T$ with finite nonzero $x_T,y_T$ this identifies the complete short polynomial as well as the long one:
$$
 H_k(x_T^{-3})=\frac{C_p}{2x_T^m}(a_T^2-x_T)^p,\qquad
 A(x_T^{-3})=-\frac{C_p y_T^p}{x_T^{(3p-1)/2}}
                 (a_T+x_T^2/y_T)^p.                                \tag{2}
$$
The second identity is (8) of the fourth-digit calculation, where the dyadically averaged primitive is evaluated at the same mark. To see an exact common endpoint, take $R=(0,1)$ and $D_0=(-1,0)$. Their sum is $T=(2,-3)$. Oddness and $\mu_3$ give $a_{D_0}=a_R=0$, and the addition formula gives $a_T=(1-0)/(0+1)=1$. Consequently
$$
 H_k(1/8)=-C_p2^{-(p+1)/2}=A(1/8) \pmod p,                        \tag{3}
$$
since the second expression in (2) gives $-C_p2^{-(3p-1)/2}$ and the exponents differ by $p-1$.

## The exceptional antiderivative coefficient after a true dyadic translation

In characteristic zero the boundary $R_{p,*}$ in (11) of the fourth-digit calculation satisfies an exact primitive identity. For $v=1/x,\ \tau=-y/x^2$ and $V=x^2/y$, put $f(v)=v+v^4$, so $\tau^2=f(v)$ and $\eta=dv/(2\tau)$. Its formula gives
$$
 \frac{R_{p,*}(P)}{V(P)^p}=\frac12\sum_{r=0}^{m}\binom mr
                  \frac{x(P)^{3r+1-2p}}{3r+1-2p}
       =-\frac12\int_0^{v(P)} f(v)^m\,dv.                          \tag{4}
$$
Indeed the derivative of the middle expression is $V^{-p}\eta=-f(v)^m dv/2$, and it vanishes at $O$. For a genuine dyadic point $(d,0)$, $d^3=-1$, addition gives
$$
 x(P+(d,0))=\frac{d(x+2d)}{x-d},\quad
 y(P+(d,0))=-\frac{3d^2y}{(x-d)^2},\quad
 V(P+(d,0))=-\frac13(1+2dv)^2 V(P).
$$
Set $t=1+2dv$. Up to a constant unit at $p$, the differential of the translated (4) is $F(t)^m t^{-2p}\,dt$, where
$$
 F(t)=(t-1)^4-8(t-1)=(t-1)(t-3)(t^2+3).
$$
Indeed $f((t-1)/(2d))=-F(t)/(16d)$. The degrees of $F^m$ range from zero through $2p-2$. The unique integration denominator divisible by $p$ is $-p$, for the coefficient of $t^{p-1}$. For every prime under consideration
$$
                         [t^{p-1}]F(t)^m\equiv0\pmod{p^2}.           \tag{5}
$$
To prove this integral assertion take $d=-1$ so $16^{-1}F(t)=f((1-t)/2)$. The coefficient on the left divided by $16^m$ is
$$
 \sum_{r=l}^{m}\binom mr 2^{-(m+3r)}
                          \binom{m+3r}{p-1}.
$$
The term $r=k$ has $m+3k=p-3$, and the first contributing term, at $r=l$, has $m+3l=p$. The maximum is $2p-2$. For $m+3r=p+e$ with $0\le e\le p-2$, one has
$\binom{p+e}{p-1}/p=\binom{p+e}{e}/(e+1)\equiv1/(e+1)\bmod p$.
Here $2(e+1)\equiv6r+1\bmod p$ and $\binom mr\equiv b_r\bmod p$. Thus the preceding sum divided by $p$ is congruent to
$2^{1-m}(A(1/8)-H_k(1/8))$, which vanishes by (3). After integration the coefficient of the unique $t^{-p}$ term therefore still belongs to $p\mathcal O$. Its multiplicative normalizations in the translation of (4) are all $p$-units. The other Laurent terms in that translation and the truncated logarithm in (14) of the fourth-digit calculation remain in the original coordinate test. This calculation supplies one extra digit on that genuine exceptional coefficient. It gives no cross-prime nonvanishing assertion for the full test.
