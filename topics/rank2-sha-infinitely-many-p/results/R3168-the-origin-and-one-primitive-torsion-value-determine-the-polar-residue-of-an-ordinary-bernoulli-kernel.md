# R3168 — The origin and one primitive torsion value determine the polar residue of an ordinary Bernoulli kernel

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-origin-and-one-primitive-torsion-value-determine-the-polar-residue-of-an-ordinary-bernoulli-kernel.md)。以下保留全部证明正文。

# The origin and one primitive torsion value determine the polar residue of an ordinary Bernoulli kernel

Let $p>3$, $T$ be an ordinary multiplicative coordinate, $[c]T=(1+T)^c-1$, and $\ell=\Omega\log(1+T)$ with $\Omega$ a unit in the ordinary unramified coefficient field. All Gauss norms below are on smaller closed disks about zero, and a bounded series has uniformly bounded coefficients. Consider a meromorphic kernel $J=A/\ell$ with $A$ analytic on the open unit disk. For an integer $c>1$, $p\nmid c$, suppose
$$
           J_c(T)=J(T)-cJ([c]T)
$$
is bounded. Let $\beta_c$ be its bounded additive Amice measure. The multiplicative pseudomeasure used in the original Bernoulli test is
$$
             B_c=\frac{x^{-1}\beta_c|_{\mathbf Z_p^\times}}{1-[c]}.
$$
The symbol $[c]$ in this group algebra denotes the point mass. For every finite multiplicative character $\chi$ with $\chi(c)=1$ there is an exact formula
$$
        \Omega\int_{\mathbf Z_p^\times}\chi(x)x^{-1}\,d\beta_c(x)
                  =-\log_p c\ D_A(\chi),                              \tag{1}
$$
where $\chi$ is extended by zero on nonunits. The distribution $D_A$ has additive Amice transform $A$. Its value on $\chi$ is the ordinary **finite additive Fourier sum** of $A(\zeta-1)$ over roots of unity of order dividing the conductor; there is no local derivative on the right.

If $c$ generates $\mathbf Z_p^\times$ topologically, $A$ has one value $a_j$ on the points of exact order $p^j$, and $a_0=A(0)$. In the native angular coordinate $X=[1+p]-1$ the coefficient of $X^{-1}$ in $B_c$ is
$$
              \frac{\log_p(1+p)}{\Omega}
                     (1-p^{-1})(a_0-a_1).                              \tag{2}
$$
The factor multiplying the difference has valuation zero. Thus a first-layer unit difference gives exactly the simple pole with unit coefficient required by the [fourth-order test for the original usual primary](../notes/2026-12-09-an-elliptic-bernoulli-hurwitz-series-with-integral-coefficients-at-inert-primes-and-the-original-ordinary-fourth-order-test.md), provided that the smoothing is integral. For the genuine $J=1/t_E$, $\ell=z$ in its marked Igusa chart, $a_0=1$ and $a_1=0$: its other algebraic poles are prime-to-$p$ torsion and $J$ is regular at the nonzero connected $p$-torsion. For $J=1/\ell$ the two values are both one and the smoothed measure is zero.

## The distribution identity and all shells

The power series identity is
$$
                    A(T)-A([c]T)=\ell(T)J_c(T).
$$
The additive Amice correspondence identifies series analytic on the open disk with distributions on the locally analytic functions on $\mathbf Z_p$. It sends substitution by $[c]$ to pushforward by $x\mapsto cx$. The factor $\log(1+T)$ acts on distributions by evaluation on the derivative of a test function: this follows by differentiating $x\mapsto(1+T)^x$ and injectivity of the transform. See [Schneider and Teitelbaum, *p-adic Fourier Theory*, introduction and §2](https://ems.press/journals/dm/articles/8965041). Apply the identity to $f(x)=\chi(x)\log_p x$ on the units, zero elsewhere. The function is locally analytic, $f'(x)=\chi(x)/x$ on units, and $f(x)-f(cx)=-(\log_p c)\chi(x)$. This proves (1). For a locally constant test the finite Fourier identity follows by expressing the test itself as a linear combination of $x\mapsto\zeta^x$ on the appropriate quotient.

At any $p$-power torsion point, $\ell=0$ and boundedness of $J_c$ gives $A(T)=A([c]T)$. For a full generator the action is transitive at each exact order. The unit indicator has Fourier evaluation
$$
        D_A(\mathbf1_{\mathbf Z_p^\times})
          =A(0)-p^{-1}\sum_{\zeta^p=1}A(\zeta-1)
          =(1-p^{-1})(a_0-a_1).
$$
In this branch $1-[c]=1-(1+X)^s$ with $s=\log_p c/\log_p(1+p)$ a unit. Dividing (1) by the linear coefficient $-s$ proves (2). Every nontrivial tame component has an integral invertible denominator. With the same generator define
$$
         m_j=p^{-j}\sum_{i=0}^j\varphi(p^i)a_i .
$$
The test $f(x)=\log_p(x/p^j)$ on $p^j\mathbf Z_p^\times$, extended by zero, similarly gives
$$
       \Omega\int_{p^j\mathbf Z_p^\times}x^{-1}\,d\beta_c
                 =-(\log_p c)(m_j-m_{j+1})
                 =-(\log_p c)(1-p^{-1})(m_j-a_{j+1}).                \tag{3}
$$
Thus the successive first-order polar readings recover all the radial torsion values after specifying $a_0$.

## What happens to bounded theta series and finite powers of the logarithm

Let $\mathcal B$ be the ring of bounded analytic functions on the ordinary open disk, over the coefficient field. Suppose a kernel belongs to $\mathcal B[\ell,\ell^{-1}]$. A single bounded smoothing at any $c>1$, $p\nmid c$, forces
$$
                        J=r/\ell+F,\qquad F\in\mathcal B,              \tag{4}
$$
and the multiplicative pseudomeasure $B_c$ is bounded on the whole unit group. This conclusion uses just the one ordinary place. In particular taking an ordinary integral theta section of nonzero constant, dividing its holomorphic series by $z$, and allowing finitely many further powers of $z$ times bounded theta inputs cannot provide the auxiliary pole (2). The Gaussian complex growth of such theta inputs would otherwise be favorable.

To prove (4), write $J=\sum_{i=-m}^d F_i\ell^i$. Its smoothing has coefficient $G_i=F_i-c^{i+1}F_i([c]T)$ on $\ell^i$. At the lowest negative power, multiplication by $\ell^m$ and evaluation on all $p$-power torsion gives $G_{-m}(\zeta-1)=0$ everywhere. A nonzero bounded power series has only finitely many zeros in the open disk over the discretely valued coefficient field, by Weierstrass preparation after removing its content. Equivalently, over an arbitrary complete extension, a bounded function divisible by every successive cyclotomic factor and vanishing at the origin is zero: dividing by the monic bounded products $((1+T)^{p^n}-1)$ preserves boundedness with unchanged supremum norm, whereas on every smaller disk these products tend uniformly to zero. Thus $G_{-m}=0$. Repeat at every negative power. Comparing additive Taylor coefficients in $F_i(T)=c^{i+1}F_i([c]T)$ shows that $F_{-1}$ is constant; for $i<-1$ the only candidate is a multiple of $\ell^{-i-1}$, which is unbounded unless zero.

For $i\ge1$ the norm of $\ell$ tends to infinity as the radius tends to one. Every nonzero bounded $G_i$ has Gauss norms tending to its finite positive supremum. Multiplicativity of those norms makes the highest nonzero positive power strictly dominate on all sufficiently large disks, contradicting boundedness of $J_c$. Thus $G_i=0$ for positive $i$, and again the Taylor comparison forces $F_i=0$. This proves (4). The pole term $r/\ell$ disappears under smoothing. If $\mu_F$ is the bounded measure of $F$, then $x^{-1}\beta_c|_{\mathbf Z_p^\times}$ is $(1-[c])x^{-1}\mu_F|_{\mathbf Z_p^\times}$, proving the boundedness assertion. This argument also shows directly that any nonzero smoothing requires
$$
             \|A\|_\rho\ge\|\ell\|_\rho\,\|J_c\|_\rho \qquad(0<\rho<1)
$$
whenever $A=\ell J$ is analytic: $[c]T$ preserves the disk, and the identity above and the Gauss norm prove it.

## Sharpness at logarithmic growth

Suppose $c$ is a full generator. Put $L_\rho=\|\log(1+T)\|_\rho$. Among kernels for which $A=\ell J$ is analytic and
$$
                \|A\|_\rho\le C(1+L_\rho),                             \tag{5}
$$
the torsion values classify all kernels with bounded smoothing modulo $\mathcal B$. The possible sequences are **all** sequences $(a_j)_{j\ge0}$ in the coefficient field with $|a_j|_p=O(p^j)$. Two such kernels with identical torsion values differ by a bounded function. This is a local classification; it does not require or produce a single rational characteristic-zero kernel for varying $p$.

Necessity of the size bound follows by evaluation at radius $p^{-1/\varphi(p^j)}$ for $j\ge1$, where $L_\rho=p^{j-1-1/(p-1)}$. If all values vanish, $A/\ell$ is analytic on the disk since the zeros of $\ell$ are precisely the simple zeros $\zeta-1$ for all $p$-power roots. Now (5) and multiplicativity of the Gauss norm bound this quotient on the whole disk. Conversely adding a bounded function to $J$ does not change the values.

Here is an explicit representative for any sequence satisfying the stated bound. Put $L=\log(1+T)$ and
$$
     Q_j(T)=\frac{p^j L}{(1+T)^{p^j}-1},\qquad
     Q_j^*(T)=Q_j(T)+\tfrac12p^j L .
$$
The zeros of the denominator are removable. The values of $Q_j^*$ are one through torsion level $j$ and zero above that level. Define
$$
       A(T)=a_0 Q_0^*(T)+
                \sum_{j\ge1}a_j\big(Q_j^*(T)-Q_{j-1}^*(T)\big).
                                                                         \tag{6}
$$
The correction linear in $L$ is important at the full growth $|a_j|_p=O(p^j)$. On compact disks $Q_j^*=1+O((p^jL)^2)$ for large $j$, by the Taylor expansion of $y/(\exp y-1)+y/2$. Thus (6) converges there and gives exactly the prescribed torsion values.

For a uniform bound put $b_j=p^{-j}L_\rho$ (a real norm) and $R_0=p^{-2/(p-1)}$. If $b_j<R_0$, then $\|[p^j]T\|_\rho\le b_j$ and the above expansion gives $\|Q_j^*-1\|_\rho\le C_p b_j^2$. To see the first inequality, substitution by a zero-constant nonconstant analytic function $V$ satisfies $\|L(V)\|_\rho=\|L\|_{\|V\|_\rho}\ge\|V\|_\rho$: on radii in the value group this follows from the nonconstant reduction of normalized $V$ and the Gauss norm, and smaller-radius limits give the rest. Use $V=[p^j]T$. Conversely $b_j\ge R_0$ implies $\|[p^j]T\|_\rho\ge R_0$, since below $R_0$ the logarithm preserves norm. Hence $\|Q_j^*\|_\rho\le C_p b_j$ there, by its quotient formula. At adjacent indices separated by the threshold one still has $\|Q_j^*\|_\rho\le C_p\max(1,b_j)$. It follows that each summand of (6) costs at most $C_p'(1+L_\rho)$: when $b_{j-1}<R_0$ use $p^j b_{j-1}^2\le pR_0 L_\rho$, and otherwise use $p^j\ll_p L_\rho$ and the two bounds just given. Consequently (5) holds.

Finally $(Q_j^*/\ell)(T)-c(Q_j^*/\ell)([c]T)$ is $p^j/\Omega$ times the bounded series
$$
 \left(\frac1Y-\frac{c}{(1+Y)^c-1}+\frac{1-c}{2}\right)
          \bigg|_{Y=(1+T)^{p^j}-1} .
$$
The parenthesized series is integral since its two principal terms cancel, and its constant is zero. Under $|a_j|_p=O(p^j)$ all smoothed summands of (6) therefore have uniformly bounded coefficient norms. Their already established convergence on compact disks gives boundedness of the smoothed limit. This proves the classification.

For use in the original problem the distinction is that (2) needs unequal values already on the origin and first connected layer. The critical-growth construction (6) makes this possible at each given prime, while (4) excludes all bounded-theta Laurent-logarithmic attempts at once. A global auxiliary with improved complex coefficient growth and this first-layer difference at infinitely many split primes would require an additional arithmetic construction.
