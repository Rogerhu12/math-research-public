# The Kummer self-pairing of the rational cusp generator and its precise torsion loss

Use [the rational cusp generator](R2119-the-exact-rational-cuspidal-subgroup-of-the-original-normalizer-away-from-six.md) on $J=\operatorname{Jac}(X_{\rm ns}^+(p))$ for $p>37$. Thus $e=(p-1)/2$, $a$ is primitive modulo $p$, $\tau$ acts on the cyclotomic field by $a$, $B=p(p+2)$ and
$$
      m=\gcd\left(e,\sum_{t=1}^e t\log_a t\right)_{(6)'},\qquad k=e/m .
$$
Write $c_i=\tau^i c_0$ with $c_0$ the cusp of norm label one. Put $G=G_1$ for [the division-function unit](R2119-unconditional-line-kummer-classes-with-exact-local-powers-and-ray-relations.md) and
$$
 \operatorname{div}G=\sum_i l_i c_i,\quad
 H=\prod_{i=0}^{e-1}(\tau^iG)^i,\quad
 D=\frac1m\operatorname{div}H=\sum_i d_i c_i,\quad Q=[D].
$$
Indices in sums are represented by $0,\ldots,e-1$.

**Theorem (proved).** For $v_p(p)=1$ the local ordinary Kummer evaluation at this rational torsion generator satisfies
$$
 v_p(t_Q(Q))\equiv -12B\sum_i i d_i
             \equiv -6Bk\sum_i i^2 l_i\pmod m .                   \tag{1}
$$
Thus the largest divisor of $m$ for which $v_p t_Q$ on $J(\mathbf Q)$ descends to its torsion-free quotient after reducing the values is
$$
                         m_0=\gcd\left(m,k\sum_i i^2 l_i\right).     \tag{2}
$$
For this modulus the descended map is onto. This computes the loss for the specific evaluation on the whole rational group. A single cyclic free Hecke orbit can still have the full abstract Eisenstein quotient of order $m$ by [the orbit theorem](R2119-merel-depth-on-one-rational-hecke-orbit-of-the-original-jacobian.md).

## 1. Removing the moving function

Work over $\mathbf Q_p$, writing $K=\mathbf Q_p(\zeta_p)$, $C=K^{\{\pm1\}}$, $v_K(p)=2e$. For a function $f$ and a cusp divisor $A$ let $f[A]$ denote the product of the leading coefficients at the cusps with the exponents in $A$. Use the Tate parameters $q^{1/p}$ at the cusps. Over $K$ they are available by the Tate description and width $p$, and transported choices differ only by $p$-th roots of unity. We suppress such roots in the leading-coefficient identities below. They have valuation zero and residue one. The tame-symbol product formula gives
$$
                f[\operatorname{div} g]=\pm g[\operatorname{div} f]
$$
when using leading coefficients at common support and usual values elsewhere.

Represent $Q$ by a rational divisor $Z$ disjoint from the cusps. This is possible since the curve has a $\mathbf Q_p$-point by §3 of the rational cusp proof, and by moving divisors. Write $Z=D+\operatorname{div} f$ with $f$ over $C$, by descent of a principal divisor. Since $\tau D-D=k\operatorname{div}G$,
$$
                      \tau f=\mathrm{const}\ f/G^k .
$$
By Hilbert 90 choose $Y\in C^\times$ with $\tau Y/Y=G(Z)^{-1}$, using the constant norm of $G$. The Kummer formula in §2 of the same proof gives $t_Q(Q)$ represented by $Y^e H(Z)$. Put
$$
                        W=Y^k f[D] .
$$
Weil reciprocity with $H$ gives $H(Z)=\pm H[D] f[D]^m$, whence
$$
             v_p(t_Q(Q))\equiv
               \frac{v_K(H[D])}{2e}+\frac{v_K(W)}{2k}\pmod m .      \tag{3}
$$
The sum on the right is integral, and we will also see its terms are integral away from two.

Now $\tau(f[D])=f[\tau D]G[\tau D]^{-k}$ since the constant disappears in degree zero. Moreover
$$
  \frac{f[\tau D]}{f[D]}
       =f[\operatorname{div}G]^k
       =\pm\left(\frac{G(Z)}{G[D]}\right)^k .
$$
Consequently
$$
                \frac{\tau W}{W}=\pm (G[D]G[\tau D])^{-k}.          \tag{4}
$$
In particular $U=G[D]G[\tau D]$ is a unit. Since $\zeta_p-1$ has tame multiplier $a$, reduction in (4) gives $v_K(W)\equiv-k\log_a\bar U\bmod e$, the sign being killed modulo $e$. Thus $k\mid v_K(W)$ and
$$
                     \frac{v_K(W)}{2k}\equiv
                             -\frac12\log_a\bar U\pmod m.            \tag{5}
$$

## 2. The leading terms and the cancellation at even $e$

Write $\lambda=\zeta_p-1$ and $A_i$ for the number of $t\in\mathbf F_p^\times$ with $t^2=\pm a^i$. At $c_i$ an angular generator has preimage of norm $\pm a^{-i}$. Hence the purely angular points in the norm-one orbit defining $G$ are exactly $\zeta_p^t$ for these $t$. For $g_i$ the leading coefficient of $G$ there, the division-function expansion gives
$$
      v_K(g_i)=12B A_i,\qquad
      \log_a\overline{g_i/\lambda^{12B A_i}}
                           \equiv 6B A_i i\pmod m .                 \tag{6}
$$
Indeed at a purely angular point the leading coefficient is $(1-\zeta_p^t)^{12B}$ up to a signed $p$-th root of unity, since $p+1\equiv1\bmod p$. At any other point it is a signed $p$-th root of unity by the Tate theta product. Now $2\log_a t\equiv i\bmod m$, proving (6).

If $e$ is odd, $A_i=2$ for all $i$. Thus $v_K$ of the leading coefficient of $H$ is constant, giving $v_K(H[D])=0$. Also
$$
                 \log_a\bar U=\sum_i d_i (12Bi+12B(i+1))
                                 =24B\sum_i i d_i\bmod m
$$
by (6), using $\sum d_i=0$. This proves the first equality of (1) in this case.

If $e$ is even then $A_i=2+2(-1)^i$. The leading coefficient of $H$ at $c_i$ has valuation
$$
              \sum_{j=0}^{e-1}j\,12B A_{i-j}
                        =\text{constant}-12Be(-1)^i
$$
since $\sum_j j(-1)^j=-e/2$. In particular the first term of (3) is $-6B\sum_i(-1)^i d_i$. Since $A_i+A_{i+1}=4$, the uniformizer powers again cancel in $U$ and
$$
           \log_a\bar U=24B\sum_i (i+\mathbf1_{i\ {\rm odd}})d_i\bmod m .
$$
The extra terms from (3) and (5) cancel by $\sum_i d_i=0$. This proves the first equality for both parities.

Finally $m d_i=\sum_j j l_{i-j}$. For a fixed $t$ the representative of $t+j$ wraps by $e$ for the last $t$ values of $j$. Using $\sum l_i=0$ therefore gives
$$
         m\sum_i i d_i
                 =\frac e2\sum_t(t^2-et)l_t.
$$
As $m$ is odd and divides $e$, this proves the second equality of (1).

## 3. Passing to the full free group

The [rational torsion theorem](R2119-all-rational-torsion-on-the-original-normalizer-away-from-six-p-is-cuspidal.md) shows that the part of $J(\mathbf Q)_{\rm tors}$ supported at primes dividing $m$ is generated by $Q$. Thus (1) gives exactly (2), since $6B$ is a unit modulo $m$. The [CM degree-one divisor](R2119-a-cm-divisor-of-degree-one-and-nonvanishing-in-the-original-rational-support.md) and the rational trace calculation give a rational class with evaluation $-72\bmod m$, proving surjectivity after reduction.
