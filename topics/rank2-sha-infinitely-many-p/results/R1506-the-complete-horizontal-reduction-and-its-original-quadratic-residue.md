# R1506 — 原水平展开的全阶约化与同一二次首导的固定行列式

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-the-full-horizontal-reduction-and-its-characteristic-zero-determinants-for-the-first-robert-residue.md)。以下保留全部证明正文。

# The anticyclotomic quadratic residue in the complete reduction of one horizontal expansion

Use the fixed characteristic-zero expansion $H(w)=\sum h_nw^n$ at the marked elliptic curve $y^2=x^3+225$ and its marked level-$90$ orbit and smoothing subgroup from [the horizontal comparison](../notes/2026-12-09-two-characteristic-zero-horizontal-coefficients-for-the-first-quadratic-robert-residue.md), (9). Its constant term is zero. Fix any sufficiently large prime $p\equiv-1\bmod90$. Put $r=p+1$, $q=p^2$ and $a_p=\binom{(p-1)/2}{(p-2)/3}225^{(p+1)/6}\in\mathbf F_p^\times$. Let $W$ be the unramified integer ring used for this comparison, with residue field $k$. In the strict integral Honda Hodge basis the elliptic modular germ is $F_p(u)=\sum_{n\ge0}f_n u^n\in W[[u]]$. The full angular trace of the actual Robert function gives
$$
               f_0=0,\qquad f_r\in pW,\qquad
               A=\overline{f_r/p},\quad B=\overline{f_{2r}},\quad
               B\ne0\ \Longleftrightarrow\ s_p=0.                  \tag{1}
$$
The last condition gives the unit first local quadratic coefficient for the original Hamilton derivative. In particular it implies finiteness of the usual $p$-primary group. Its failure includes both positive finite and infinite valuations for this coefficient.

For *every* $m\ge1$ one has $p^{m-2}h_{mr}\in W$, with the convention $p^{-1}h_r$ at $m=1$. Its reduction satisfies
$$
 \overline{p^{m-2}h_{mr}}
   =a_p^{2m}(-1)^{m-1}m\binom{(p+1)m}{m}
                       \left(A+\frac{1-m}{2}\,B\right).
                                                                    \tag{2}
$$
This supplies the full hierarchy of coefficients on the marked angular residue, including indices exceeding the local residue characteristic. It follows that for $1\le m<p$ the scalars
$$
    U_m=\frac{(-1)^{m-1}}{m a_p^{2m}}\,\overline{p^{m-2}h_{mr}}
$$
are affine in $m$. The constant direction and the slope are the actual two local quantities in (1). In particular for $2\le m\le p-2$ one has
$$
 U_m^2-U_{m-1}U_{m+1}=B^2/4.
$$
At $m=2$ this gives a test involving three fixed coefficients and no residual Hodge-frame or binomial scalar in its formulation:
$$
 K_{p+1}=3h_{2(p+1)}^2-4h_{p+1}h_{3(p+1)}\in W,\qquad
 K_{p+1}\not\equiv0\bmod p\ \Longleftrightarrow\ s_p=0.             \tag{3}
$$
The product $h_{p+1}h_{3(p+1)}$ in this formula is integral even though the separate coefficient at $3(p+1)$ can have a $p$ in its denominator.

## The entire scaled Hodge functions

Retain $\pi_0=-p$ and $c=c_p\in W^\times$ from (10)–(12) of the horizontal comparison; its residue is $-a_p$. The Hodge functions $\Phi_0,\Phi_1$ of the Gross–Hopkins horizontal frame satisfy the polarizations and coefficient recursion there. Define $x=u^r/p$. We claim that
$$
         L_0(x)=\Phi_0(u),\qquad L_1(x)=\Phi_1(u)/u
         \quad\hbox{belong to } W[[x]],\qquad
         \bar L_0=1-x,\quad\bar L_1=1.                              \tag{4}
$$
In particular both constant terms are one. We give the coefficient argument, since knowing the first two Taylor terms over the fraction field alone does not give (4) in all degrees.

For $\ell_u(T)=\sum b_k T^{p^k}$ one has
$$
 \pi_0 b_k=b_{k-2}+u^{p^{k-1}}b_{k-1},\qquad b_0=1,\quad b_{-1}=0.
$$
Expand $b_k$ indexed by compositions of $k$ into steps of size one and two, starting at zero. A single step starting at $j$ contributes $u^{p^j}$, a double step contributes $1$, and every step introduces a denominator $\pi_0$. List the starting positions of the singles as $j_0<\cdots<j_{h-1}$. They satisfy $j_i\ge i$ and $j_i\equiv i\bmod2$; the double steps do not change parity. For $k=2n$ put $h=2a$. Such a term of $\pi_0^n b_{2n}$ has factor $\pi_0^{-a}u^D$ with $D=\sum p^{j_i}\equiv0\bmod r$. It becomes $(-1)^a p^{D/r-a}x^{D/r}$. For $a=0$ this is the constant one. For $a=1$ one has $D\ge p+1$ with equality precisely at positions $0,1$. For $a\ge2$ the smallest possible $D/r$ is $1+p^2+\cdots+p^{2a-2}>a$. Thus the only additional residue is $-x$, from the two initial singles followed by doubles.

For $k=2n+1$ one has $h=2a+1$ and a term of $\pi_0^{n+1}b_{2n+1}/u$ equals $\pi_0^{-a}u^{D-1}$ with $D\equiv1\bmod r$. Equality $(D-1)/r=a$ occurs precisely for the singleton at $j_0=0$. Indeed the least value for $a\ge1$ is $p+p^3+\cdots+p^{2a-1}>a$. The remaining terms have positive valuation after the change of parameter. For each fixed degree $D$ the finitely many contributing sets of single positions eventually remain fixed when double steps are appended. Taking the even and odd coefficient limits defining $\Phi_0$ and $\Phi_1$ proves (4).

## Formal inversion and the coefficient formula at all orders

In characteristic zero the exact comparison of the marked modular functions is
$$
 F_p(u)=\Phi_0(u)^{-1}H(w),\qquad
              cw=u L_1(x)/L_0(x).
$$
All powers of $L_0,L_1$ belong to the zero residue class of degrees modulo $r$ in $u$. Thus projecting the complete equality onto this residue class gives
$$
 \sum_{m\ge0}p^{m-2}c^{-mr}h_{mr}z^m
     = L_0(x)\sum_{m\ge0}p^{m-2}f_{mr}x^m,\qquad
 z=(cw)^r/p=x\bigl(L_1(x)/L_0(x)\bigr)^r.                         \tag{5}
$$
The right hand side is in $W[[x]]$ by (1), including the constant and linear terms. The series $z$ in $x$ has leading coefficient one and integral inverse. This proves the coefficient integrality in (2). Using (4), reduction of (5) gives on the right
$$
          (1-x)(A x+B x^2),\qquad z=x/(1-x)^{p+1}.
          \tag{6}
$$
Here and below $x=x(z)$ denotes the inverse expansion at zero, not a chosen value on another branch.

Let $y=x/(1-x)$; then in characteristic $p$, $z=y(1+y)^p$. Consequently $z\,d/dz=y\,d/dy$ on the series in $y$. Put $P(z)=x(1-x)=y/(1+y)^2$, $Q(z)=x^2(1-x)=y^2/(1+y)^3$. The identities
$$
              P=z\,dx/dz,\qquad 2Q=P-z\,dP/dz
$$
give $[z^m](A P+B Q)=(A+(1-m)B/2)[z^m]P$. To compute the latter coefficient, solve $x=z(1-x)^{p+1}$ first over $\mathbf Z[[z]]$ and then reduce. Lagrange inversion applied before reduction gives the integer
$$
 [z^m](z\,dx/dz)=(-1)^{m-1}\binom{(p+1)m}{m-1}
     \equiv (-1)^{m-1}m\binom{(p+1)m}{m}\pmod p .
$$
The second step uses the exact denominator $pm+1$, a $p$-unit for every $m$. This applies even if $p\mid m$. The residual change of scale is $\bar c^{mr}=a_p^{2m}$, since $c\equiv-a_p\bmod p$, $a_p\in\mathbf F_p^\times$ and $r=p+1$. Equations (5) and (6) now prove (2).

If $m=\sum d_j p^j$, set $d_{-1}=0$. The binomial factor in (2) is zero exactly when the addition $m+pm$ has a carry, by Kummer's theorem. When every $d_j+d_{j-1}<p$, Lucas's theorem gives its precise residue as $\prod_j \binom{d_j+d_{j-1}}{d_j}$. The extra factor $m$ in (2) is retained, including when the lowest digit vanishes. In particular the binomial residue is one for $1\le m<p$, proving the assertions concerning $U_m$ and (3).

There is also a simultaneous reading of one characteristic-zero determinant at a general index. Define $K_n=3h_{2n}^2-4h_n h_{3n}$. Whenever $n=m(p+1)$ with $1\le3m<p$,
$$
                 p^{4m-4} K_n\in W,\qquad
                 \overline{p^{4m-4}K_n}
                       =3m^4 a_p^{8m}\,B^2 .                         \tag{7}
$$
Indeed the three normalized entries have affine arguments $m,2m,3m$. Their second consecutive product difference at step $m$ is $m^2B^2/4$, and reversing the three factors in the definition of $U$ contributes $12m^2 a_p^{8m}$. This proves (7).

The residue of the complete scaled series in (5) also has a geometric interpretation. The equation $z=y(1+y)^p$ defines a degree-$p+1$ rational map, with a tame branch in the formal parameter at $y=0$. Over $k(y)$ its pullback is the rational function $Ay/(1+y)^2+By^2/(1+y)^3$. A nonzero $B$ is equivalent to a pole of order three at $y=-1$. If $B=0$ this is a pole of order two when $A\ne0$, and the zero function when $A=0$. These statements concern the reduction of the original scaled characteristic-zero series. The argument does not determine at how many primes the order-three pole occurs.
