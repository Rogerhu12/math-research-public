# The complete original fourth digit as one fixed coefficient kernel at the origin

Use $E:y^2=x^3+17$, $t=-x/y$, $z=17/y^2$, $\varpi=dx/(2y)$, the Abelian parameter $w=\int_O^P\varpi$ and the original $g$ of [R1139](../results/R1139-one-fixed-rational-elliptic-unit-has-the-original-cls-derivative.md). At a sufficiently large good split prime take $p=6h+1$, $\pi\bar\pi=p$ with $\pi=\psi(\mathfrak p)$, and normalize $v(p)=1$. Put $D=d/dw$. Let $W$ be the integral positive eigenparameter and $\Psi=\Psi_\pi\in\mathbb Z_p[z]$ the monic degree-$h$ Eisenstein polynomial of the nonzero connected $\pi$-torsion points modulo $\mu_6$. We use the exact jets and comparison
$$
 C_k=\sum_{P\in E[\pi]\setminus O}D^k(W^k g)(P),\qquad
 v(\kappa)<4\quad\Longleftrightarrow\quad v(9C_2+4C_3)<5
$$
from the [two derivative traces](2026-12-05-two-pure-derivative-traces-at-the-original-conductor.md) and the [one-centre calculation](2026-12-05-one-centre-for-the-complete-original-fourth-digit.md). The derivatives at $O$ of the original test functions in these degrees are zero.

Define the fixed rational power series and its coefficients by
$$
 \Phi(z)=(1-z)^{-2/3},\qquad
 B(z)=\sum_{j\ge0}\frac{(2/3)_j}{j!(6j+1)}z^j,\qquad
 c_j=[z^j]B(z)^{-3}.
$$
For $S_k=(W/t)^k$ set
$$
 R_2(z)=\frac{z}{17}S_2(z)g(z),\qquad
 R_3(z)=-\frac{z(1-z)}{17}S_3(z)g(z).
$$
Both belong to $z^2\mathbb Z_p[[z]]$. For $k=2,3$ put $d=(k+1)h$, let $T_k(z)$ be the distinguished remainder of $z^{d-1}R_k(z)$ modulo $\Psi^{k+1}$, and define $a_{k,m}=[z^{d-1-m}]T_k$ for $0\le m<d$, and zero for the other nonnegative $m$.

Then
$$
 \boxed{\quad
 9C_2+4C_3\equiv-17\sum_{m\ge0}
 \big(18a_{2,m}+24(2m+1)a_{3,m}\big)c_{m+1}\pmod{p^5}.
 \quad} \tag{1}
$$
The coefficients of the two finite vectors satisfy the separate bounds
$$
 v(a_{k,m})\ge\left\lceil(m+2)/h\right\rceil,\qquad
 v(c_j)\ge-\lfloor j/h\rfloor\quad(0\le j\le4h).
 \tag{2}
$$
Thus the same fixed kernel $c_j$ reads both complete traces. The finite vectors still depend on the prime through the angular coordinate and its nonzero kernel. Formula (1) supplies the local original test and leaves its horizontal nonvanishing open.

## Integral reciprocal interpolation on the punctured kernel

Write $A_k(1/z)=\sum_{m=0}^{d-1}a_{k,m}z^{-m}=z^{1-d}T_k(z)$. At the nonzero roots of $\Psi$ the difference $R_k-A_k(1/z)$ vanishes to order $k+1$. Indeed it is $\Psi^{k+1}$ times the distinguished quotient divided by $z^{d-1}$, a local unit denominator there. The functions
$$
 F_2=x^2 A_2(1/z),\qquad F_3=y A_3(1/z)
$$
have $O$ as their only possible pole because $1/z=y^2/17$. Since $t^2/x^2=z/17$ and $t^3/y=-z(1-z)/17$, their $k$-jets agree with those of $W^k g$ at all nonidentity kernel points.

To check the first valuation bound, adjoin $\lambda$ with $\lambda^h=\pi$, put $u=z/\lambda$ and consider the finite free complete algebra over its valuation ring defined by
$$
 V(u)=\lambda^{-d}\Psi(\lambda u)^{k+1}.
$$
This polynomial is monic and integral with unit constant coefficient, since every root of the Eisenstein polynomial $\Psi$ has valuation $1/h$. In this algebra $u$ is a unit. The elements $1,u^{-1},\ldots,u^{1-d}$ form an integral basis: the inverse satisfies the reversed equation with unit leading coefficient and generates the same algebra. The convergent evaluation $R_k(\lambda u)$ belongs to $\lambda^2$ times the algebra. Its coefficients in this basis are $a_{k,m}\lambda^{-m}$ by the remainder construction. Each has valuation at least $2/h$. The $a_{k,m}$ belong to $\mathbb Q_p$, giving the ceiling in (2). For the other bound, the only possible denominator divisible by $p$ among $6j+1$ for $j\le4h$ occurs at $j=h$, while $(2/3)_j/j!$ is integral throughout. Each factor of $p$ in a denominator of the Taylor coefficients of $B^{-3}$ therefore costs at least $h$ degrees.

## Finite parts at the pole of the test

Write $a=4$ for the pole order of $x^2$ or $a=3$ for that of $y$. In the integral algebraic parameter $t$, the monomial with index $m$ in $F_k$ before inclusion of its coefficient has order $-(6m+a)$ with integral Laurent coefficients. For $t=t(w)$ the inverse formal logarithm,
$$
 v([w^n]\,t(w))\ge-\lfloor(n-1)/(p-1)\rfloor\quad (n\ge1).
$$
This follows from $[w^n]t(w)=D^nt(O)/n!$ and the integral invariant derivation. Products and integer powers of the unit $t(w)/w$ preserve the corresponding coefficient bound. Consequently the coefficient of $w^{-j}$ in the indicated monomial has valuation at least $-\lfloor(6m+a-j)/(p-1)\rfloor$ whenever $6m+a\ge j$. The $\mu_6$ weight requires every positive pole order $j$ to be congruent to $a$ modulo six, so $j\ge a$. After multiplying by $a_{k,m}$, equation (2) proves that every Abelian principal coefficient $u_j$ of $F_k$ has valuation at least one.

Let $Z_j$ be the normalized elliptic functions with principal parts $w^{-j}$ at $O$ as in the [fixed-support trace](2026-12-05-fixed-torsion-support-for-the-full-window-hecke-trace.md). Here all indices satisfy $j\ge3$, and each $F_k$ equals a constant plus $\sum_j u_j Z_j$. Write $\operatorname{fp}_O$ for the constant term in $w$. Comparing constant terms at $O$ in the differentiated distribution under $[\pi]$ gives the exact identity
$$
 \sum_{P\in E[\pi]\setminus O}D^kF_k(P)
 =\sum_j\pi^{j+k}u_j\operatorname{fp}_O D^kZ_j
       -k![w^k]F_k. \tag{3}
$$
The first sum vanishes modulo $p^5$. Indeed $j+k$ is a positive multiple of six, between $6$ and $4(p-1)$ inclusive. With $s=j+k$, the finite part of $D^k Z_j$ is an integer multiple, up to sign, of $G_s=[w^{s-2}]x(w)/(s-1)$, by differentiating the normalized Weierstrass expansion. The integral Laurent expansion of $x$ with initial pole order two gives
$$
 v(G_s)\ge-\lfloor s/(p-1)\rfloor-v_p(s-1).
$$
For $s=6$ this lower bound is zero for sufficiently large $p$. For $s\ge12$ in the indicated range it is at least $-5$. This proves the asserted divisibility term by term in (3). The punctured-kernel interpolation therefore gives $C_k\equiv-k![w^k]F_k\pmod{p^5}$.

## One fixed kernel for both finite parts

At $O$ one has
$$
 w^6=zB(z)^6/17,\qquad
 dw/w=\frac{\Phi(z)}{6B(z)}\,dz/z,\qquad
 (1+6z\,d/dz)B=\Phi .
$$
The expansions $x\sim w^{-2}$ and $y\sim-w^{-3}$ fix the factors
$$
 x^2/w^2=17(1-z)^{2/3}/(zB^2),\qquad
 y/w^3=-17/(zB^3).
$$
Take residues of $x^2 z^{-m} w^{-2}\,dw/w$ and $y z^{-m} w^{-3}\,dw/w$. The parameter $z$ has order six at $O$, giving a factor six in either residue. With $\theta=z\,d/dz$, this yields
$$
 [w^2]x^2 z^{-m}=17c_{m+1},\qquad
 [w^3]y z^{-m}=-17[z^{m+1}]\Phi B^{-4}
                    =17(2m+1)c_{m+1},
$$
since $\Phi B^{-4}=(1-2\theta)B^{-3}$. Substitution in (3) proves (1).
