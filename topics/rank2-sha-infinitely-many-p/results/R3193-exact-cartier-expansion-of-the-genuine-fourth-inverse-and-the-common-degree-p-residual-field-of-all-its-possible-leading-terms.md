# R3193 — Exact Cartier expansion of the genuine fourth inverse and the common degree-p residual field of all its possible leading terms

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-exact-cartier-expansion-of-the-genuine-fourth-inverse-and-the-common-degree-p-residual-field-of-all-its-possible-leading-terms.md)。以下保留全部证明正文。

# Exact Cartier expansion of the genuine fourth inverse and the common degree-p residual field of all its possible leading terms

Take the curve $A:y^2=x^3+225$, the original additive germ $G(z)=\sum a_nz^n$ over $K=\mathbf Q(\sqrt{-3})$ and a sufficiently large split prime $p$ as in [the inner polygon theorem](../notes/2026-12-13-the-exact-inner-newton-polygon-and-local-fields-of-the-zeros-of-a-single-fixed-fourth-inverse-on-the-original-curve.md). Use the same notation
$$
 e=p-1,\quad \gamma=1+p,\quad c_m=\frac{a_m}{(2^m-1)^4},\qquad
 m!a_m=\eta^m\frac{C_p(\gamma^m-1)}{1-\pi^{m+1}/p}\quad(e\mid m,\ m>0).
$$
Here $\pi$ is the connected CM generator, $\eta$ is the ordinary differential unit, and $d=\operatorname{ord}_0 C_p$ is finite and at least $2+\operatorname{corank}_{\mathbf Z_p}\Sha(A/\mathbf Q)[p^\infty]$. Put $\tau=[a_p(A)\bmod p]$ (Teichmüller lift). Then $\eta^e/\tau\in 1+pI$ in the completed unramified integer ring $I$, by the formal $p$-series comparison there. Define
$$
 B=\sum_{n\ge1}p^{n-1}c_{en}(1-\pi^{en+1}/p)X^n,\quad
 \mathcal C\sum h_nX^n=\sum h_{pn}X^n,\quad \Theta=X\frac d{dX}.
$$
All series on which we invert $\Theta$ have zero constant term. We use the unique inverse there.

There is a single explicit $\mathcal U\in X\mathbf Z_p[[X]]$ with $\mathcal C\mathcal U=\mathcal U$, independent of $G$ except for $\tau$, and a restricted Laurent series $\mathcal F(T)=\sum_{l\ge d-4}f_lT^l$ over $\mathbf Q_p$, $f_{d-4}\ne0$, with infinitely many nonzero terms, such that **for all** $r\ge0$,
$$
          \mathcal C^r B=\sum_{l\ge d-4} f_l p^{rl}\Theta^l\mathcal U.        \tag{1}
$$
The expansion converges locally uniformly on $|X|<1$, and after two Euler derivatives in the bounded coefficient norm. In particular
$$
       f_{d-4}^{-1}p^{r(4-d)}\Theta^2\mathcal C^r B
                     =\Theta^{d-2}\mathcal U+O_p(p^{-r})                    \tag{2}
$$
in that norm, with the error expressed in absolute value. This is unchanged asymptotically if the factor $1-\pi^{en+1}/p$ is omitted from $B$. The reductions of $\Theta^k\mathcal U$ for **every** $k\ge0$ generate exactly the same degree-$p$ function field over $\mathbf F_p(X)$. The passage from $d=2$ to $d>2$ changes a Cartier-fixed residual vector to one annihilated by Cartier. The desired strict bound $d<4$ means that at least one of the two negative powers in (1) actually occurs.

## A restricted interpolation of the factorial unit blocks

Let $u(Z)=-\prod_{i=1}^{p-1}(pZ+i)\in 1+p\mathbf Z_p\langle Z\rangle$ by Wilson's congruence. There exists $r_0(T)\in1+pT\mathbf Z_p\langle T\rangle$ satisfying
$$
   r_0(M)=\prod_{a=0}^{M-1}u(a)\qquad (M\in\mathbf Z_{\ge0}).
$$
Indeed the constant of $\log u$ lies in $p\mathbf Z_p$, and the coefficient of $Z^l$ for $l>0$ has valuation at least $l-v_p(l)$ by the individual linear factors. Interpolate the sum of the logs using
$$
  \sum_{a=0}^{M-1}a^l=\sum_{j=0}^l S(l,j)j!\binom M{j+1},
$$
where the Stirling numbers are integral, with the usual constant case. The loss in the Gauss norm valuation is at most $\lfloor\log_p(l+1)\rfloor$ from the denominators $j+1$. For $p\ge5$ the resulting terms for $l>0$ have valuation at least one and tend to zero in norm. Exponentiating the restricted sum proves the assertion. Put
$$
 R(T)=\prod_{j\ge0}r_0(p^jT)\in1+pT\mathbf Z_p\langle T\rangle,\qquad
 U_n=\frac{p^{n-1}\tau^n}{(en)!\,R(en)},\qquad
 \mathcal U=\sum_{n\ge1}U_nX^n .
$$
The product converges in the Tate algebra. Since $M=en$ is even, $(pM)!=p^MM!\,r_0(M)$ and $R(M)=r_0(M)R(pM)$. Thus $U_{pn}=U_n$ exactly, and $v_p(U_n)=s_p(en)/e-1\ge0$ by the digit sum formula. In particular $U_1$ is a unit.

## The exact expansion and descent

Set
$$
 \mathcal F(T)=(\eta^e/\tau)^T R(eT)
               \frac{C_p(\gamma^{eT}-1)}{((2^e)^T-1)^4}.                   \tag{3}
$$
The exponential arguments are in $pT I\langle T\rangle$. After division by $T\log(2^e)$ the expression $(2^e)^T-1$ is a restricted unit with constant one. The numerator composition converges in the restricted algebra since its inner series has norm at most $1/p$. Thus (3) has the asserted order, initially over $I[1/p]$. The moment identity now reads $[X^n]B=U_n\mathcal F(n)$. In particular $\mathcal F(p^r)=[X^{p^r}]B/U_1\in K_\pi=\mathbf Q_p$. Starting at $l=d-4$, successively subtract the lower terms and divide by $p^{rl}$ at $p^r$. The limits give $f_l\in\mathbf Q_p$ by closedness.

This coefficient identity and $U_{p^rn}=U_n$ prove (1). For $l\ge0$ the coefficient norm of $\Theta^l\mathcal U$ is one, while the two possible integrations have at most quadratic real coefficient growth in $p$-adic absolute value as a function of $n$. This gives convergence and (2). The Euler factor omitted from $B$ would give an error at index $n$ of valuation at least
$$
          en-4(v_p(2^e-1)+v_p(n))
$$
by the moment formula. At $n=p^rm$ the lower bound grows at least as fast as $ep^r/2$ uniformly for $m\ge1$ and large $r$. This survives the normalization in (2).

## Infinitely many Cartier eigenvalues really occur

If (3) were a Laurent polynomial, the sequence $[X^{p^r}]B$ would satisfy a monic constant recurrence in $r$ with rational coefficients, obtained by multiplying the shift factors $S-p^l$ over its support. The entries are in $K$, so this would hold in the complex embedding too. Yet the [archimedean ideal sum](../notes/2026-12-13-one-positive-rational-sequence-has-every-original-ordinary-order-as-an-exact-denominator-slope-and-a-simultaneous-smooth-part-threshold.md) gives $a_m=(6/90)(90/\Omega)^{m+1}(1+O(7^{-m/2}))$ for $6\mid m$ tending to infinity. Since $|\pi|=\sqrt p$ there,
$$
      \lim_{r\to\infty}|[X^{p^r}]B|_\infty^{1/p^r}
                =p\left(\frac{90\sqrt p}{16|\Omega|}\right)^e>1
$$
for large $p$. This contradicts the at-most-exponential growth in $r$ of a constant recurrence. Each $\Theta^l\mathcal U$ is a nonzero eigenvector of $\mathcal C$ with eigenvalue $p^l$. Even over $\mathbf C_p$ the iterates $\mathcal C^j B$ satisfy no finite linear relation over the constants. Indeed, evaluation at coefficient $p^r$ would give a vanishing combination $\sum b_j\mathcal F(p^jT)$ at $T=p^r$ for all $r$. Clearing the possible pole at zero and using analytic uniqueness forces $\sum b_j(p^l)^j=0$ for infinitely many $l$.

## The residual field

Write $V=\widetilde{\mathcal U}$ and use $z^e=-\bar\tau X$. With $W=\sum_{j\ge0}z^{p^j}$ one has
$$
                  V=W^e,\qquad V(1-V)^e=-\bar\tau X.                      \tag{4}
$$
In fact the surviving indices have $s_p(en)=e$. If the digits are $d_j$, repeated separation of the multiples of $p$ in the factorial gives
$$
   \frac{(en)!}{p^{n-1}}\equiv(-1)^{n-1}\prod_j d_j!\pmod p
$$
because the sum of the successive quotients by powers of $p$ is $n-1$. In $W^e$ the multinomial coefficient is $e!/\prod d_j!$ with no carries. Multiplication by $(-\bar\tau)^n$ gives exactly the same coefficient as $\widetilde U_n$. Now $W-W^p=z$ proves (4). The rational map in (4) has degree $p$ and is separable, so $[\mathbf F_p(X,V):\mathbf F_p(X)]=p$ and $\Theta$ preserves that field.

Over $\mathbf F_p(z)$ the equation $W-W^p=z$ is irreducible. It has no rational root by the pole at infinity, and its splitting group is a subgroup of the prime order translation group. On this extension $\Theta=e^{-1}z\,d/dz$ and $W'=1$. For $k\ge1$ the polynomial $\Theta^k W^e$ in $W$ has degree $e-1$ with leading coefficient $e^{1-k}z$, by induction. Thus it is outside $\mathbf F_p(z)$, hence outside $\mathbf F_p(X)$. The prime degree proves the field assertion. Cartier fixes $V$ and kills all its positive Euler derivatives in characteristic $p$. None of these residual statements alone bounds the initial index in (1) as the prime varies.
