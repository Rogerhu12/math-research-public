# R2701 — A single sequence of cyclic Taylor determinants for the entire split product and its exact complex defect

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-single-sequence-of-cyclic-taylor-determinants-for-the-entire-split-product-and-its-exact-complex-defect.md)。以下保留全部证明正文。

# A single sequence of cyclic Taylor determinants for the entire split product and its exact complex defect

Use the two degree-$360$ sections $S_A,S_C$ of [the fixed integer table](../notes/2026-12-11-one-fixed-integer-brandt-table-and-a-product-of-residue-directions-detecting-every-usual-primary.md), with exactly its Néron variable, its clearing integer $d_0$, its $\lambda=\sqrt{-3}$ and its primary $\pi$ over a large split prime $q$. Put
$$
 a_n=[z^{6n}]S_A(z),\qquad b_n=[z^{6n}]S_C(z),\qquad
 F_h(X)=\sum_{j=0}^h(a_{h-j}b_j-b_{h-j}a_j)X^j .
$$
These are rational coefficients: the rigidified quotients are defined over $K=\mathbf Q(\lambda)$, the series of reduced sigma in the Néron variable is rational (the weight-two correction vanishes by rotation), and both sections are real. The other powers of $z$ vanish by the six rotations.

Let $L\ge1$ be any fixed integer bound for the absolute values of the whole finite integer table. In the Laurent polynomial ring define
$$
 R(Y,X)=\sum_{k=-L}^L X^k\prod_{\substack{-L\le j\le L\\j\ne k}}
                                      \frac{Y-j}{k-j}.
$$
Let $U_h$ be the cyclic shift on $h$ letters and set, independently of any primality condition,
$$
 D_h(\xi)=\det R(d_0\lambda\xi F_h(U_h),U_h)\in K,\quad
              \xi\in\mu_6,\qquad D_h=D_h(1).
$$
Then for $6h=q-1$, with $\alpha_B$ as in the table and $\alpha_1$ the Frobenius of $E_1:y^2=x^3+1$ at $(\pi)$,
$$
 \boxed{\quad \xi=\frac{\pi}{\alpha_B}\frac{\bar\pi}{\bar\alpha_1},\qquad
     w_q(j)\equiv d_0\lambda\xi F_h(j^6)\pmod\pi,\qquad
                   Z_q\equiv D_h(\xi)\pmod\pi .\quad}                \tag{1}
$$
In particular on $\pi\equiv1\bmod720$ we use just $D_h$. Indeed both Frobenius characters give $\pi$ there, by their old conductors (for $E_1$ one can also use its rational $2$-torsion over $K$ and its rational point of order three over $\mathbf Q$ to fix the unit).

Write $c_h$ for the cyclic coefficient vector of $F_h$ modulo $X^h-1$, so in particular its zeroth entry is zero. In the complex embedding, for all sufficiently large integers $h$,
$$
 \boxed{\quad 1-|D_h|^2\ \asymp_{L,d_0}\
 h\,\|(1-U_h)^{L+1}c_h\|_2^2
       \ \le\ \exp(-6h\log h+O(h)).\quad}                             \tag{2}
$$
The rational number on the left is strictly positive whenever the original table at such a prime on the indicated ray has a nonzero entry. Nevertheless it always vanishes modulo $q$ on this ray. This distinction matters for the remaining congruence.

## The whole list of exponents in the residue field

At $(\pi)$ take a common Igusa isomorphism from the formal group of $E_1$ to the multiplicative formal group, with derivative $u$ in the Néron parameter. Work over the completed maximal unramified extension. For $S=S_A,S_C$ write $\mu_S$ for the measure with Amice series
$$
                         S(u^{-1}\log(1+T)).
$$
Here the composition is a formal series first. Integrality follows from the integral ordinary sigma in the formal parameter and the fixed rigidified rational functions, away from a fixed finite set. The argument in [the connected sigma calculation](../notes/2026-12-10-the-exact-opposite-ray-fourier-transform-of-every-ordinary-cylinder-of-the-original-section.md) identifies its values at $\zeta^x-1$ with the rigidified values $f_S(x)$ in (4) of the fixed table, with the same primitive $q$-th root $\zeta$ and corresponding generator of $E_1[\pi]$ for both slots. Evaluation at torsion uses the integral composite, not substitution into the formal logarithm followed by complex Taylor evaluation. The moments are
$$
                      \int x^i\,d\mu_S=u^{-i}S^{(i)}(0).
$$
All Taylor coefficients needed up through $q-1$ are integral at $q$, since these factorials are units.

By finite additive orthogonality, the value before the antisymmetric projection is
$$
              V_q(j)=\bar\pi\iint {\bf1}_{x+jy\equiv0\bmod q}
                                      \,d\mu_{S_A}(x)d\mu_{S_C}(y).
$$
Modulo $\pi$ the indicator is $1-(x+jy)^{q-1}$. The constant part contributes zero since $a_0=0$. Interchanging the two rows gives $V_q(j^{-1})$. The binomial expansion, with $-(q-1)!\equiv1$, gives
$$
           V_q(j)-V_q(j^{-1})\equiv\bar\pi\,u^{-(q-1)}F_h(j^6).
$$
Finally $u^{q-1}\equiv a_q(E_1)\equiv\bar\alpha_1$. Indeed the first surviving term of multiplication by $q$ on the reduced elliptic formal group has coefficient $a_q(E_1)$ in degree $q$, by Frobenius followed by Verschiebung $[a_q(E_1)]-\mathrm{Fr}$. Matching it with $T^q$ in the multiplicative group proves the assertion. This gives the weight in (1).

The weight is constant on each fiber of the sixth power map, either by the rotations or by (1) and $q>2L$. Write $v(x)$ for its integer value at $j^6=x$. The product of the six preimages of $x$ is $-x$, and $\sum_x v(x)=0$ by inversion. Consequently
$$
        Z_q=\prod_{x^h=1} x^{v(x)}
          =\prod_{x^h=1} R(d_0\lambda\xi F_h(x),x)\pmod\pi .
$$
This is exactly the determinant, since all cyclic eigenvalues occur once. Only a fixed interpolation degree was used. There is no omission of directions, even if a direction has no chosen small representative.

## Complex calculation with the same interpolant

For real $y$, put $s=\sin^2(\theta/2)$ and
$$
 B(\theta)=\sum_{n=0}^L b'_n s^n,\qquad
 b'_n=\frac{(-4)^n}{(2n)!}\prod_{j=0}^{n-1}(y^2-j^2).
$$
Then $R(y,e^{i\theta})=B(\theta)-iB'(\theta)/y$, extending at zero. Indeed for integer $|y|\le L$ this is the finite cosine expansion and its derivative. To verify it directly,
$$
        B''+y^2 B=(y^2-L^2)b'_L s^L
$$
by differentiation and the ratio of successive coefficients. At those integers the right side is zero, and $B(0)=1$, $B'(0)=0$. Both interpolated parts have degree at most $2L$ in $y$.

For $0<|y|\le1/2$ all $b'_n$, $1\le n\le L$, are negative, of size comparable to $y^2$ with constants depending only on $L$. Thus on $0\le\theta\le\pi_{\mathbf R}$,
$$
  -\frac{d}{d\theta}|R(y,e^{i\theta})|^2
     =-2B'(\theta)(y^2-L^2)b'_L s^L/y^2
                     \asymp_L y^2 s^L\,\frac{ds}{d\theta}.
$$
Integrating and using evenness gives uniformly on the circle
$$
             1-|R(y,x)|^2\asymp_L y^2 |1-x|^{2L+2}.                 \tag{3}
$$
This includes $y=0$.

Both fixed theta sections satisfy $|S(z)|\le C\exp(C|z|^2)$ by boundedness in the invariant metric. Cauchy's estimate on $|z|=\sqrt h$, applied to $S_A(z)S_C(tz)-S_C(z)S_A(tz)$ for $|t|=1$, gives
$$
                \sup_{|x|=1}|F_h(x)|\le\exp(-3h\log h+O(h)).
$$
At $x^h=1$ the polynomial $F_h(x)$ is purely imaginary by reversal, so $y=d_0\lambda F_h(x)$ is real and uniformly small. Apply (3) at every eigenvalue. The sum of the defects is $o(1)$, whence the product defect is comparable to their sum. Cyclic Parseval gives (2). If the difference vector vanishes, $F_h$ vanishes at all $x^h=1$ other than possibly one, and also at $1$ by reversal. The remainder modulo $X^h-1$ is then zero over $\mathbf Q$, forcing all weights zero by (1) and the bound. In particular [fixed active directions](../notes/2026-12-12-deleting-even-one-fixed-orbit-makes-the-split-product-uniform-independently-of-the-complete-usual-primary.md) give infinitely many strictly positive defects on the old ray.

## Which congruence remains

Conjugation of $D_h$ replaces the input $Y$ by $-Y$ in the rational matrix formula. At the interpolation nodes modulo $\pi$ this inverts each factor. Thus $D_h\bar D_h\equiv1\bmod q$ on the old ray. More precisely
$$
 Z_q^{720}=1\quad\Longleftrightarrow\quad
          \frac{D_h^{360}-\bar D_h^{360}}{\lambda}\equiv0\pmod q .
$$
The test now uses a single rational sequence. The complex estimate (2) concerns the norm defect, which vanishes residually without any assumption on the usual primary. One still has to disprove the last displayed congruence on the [avoidance progressions (9)](../notes/2026-12-11-two-multiplicative-differences-of-one-global-sequence-at-every-index-and-the-complete-ordinary-symbol.md) for every finite avoidance set, or equivalently for arbitrarily large finite initial sets. A finite set of successful primes for the original curve would force the congruence throughout one such progression.
