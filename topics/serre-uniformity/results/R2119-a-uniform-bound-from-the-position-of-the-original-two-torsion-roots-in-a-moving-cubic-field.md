# A uniform bound from the position of the original two-torsion roots in a moving cubic field

Let $t\ge3$ be any integer and $F_t=\mathbf Q(\theta)$, with $\theta^3+t\theta^2-t=0$. Let $E/\mathbf Q$ be non-CM and suppose its field of definition of a nonzero two-torsion point is isomorphic to $F_t$. Choose such an identification and align its three conjugates. Up to applying the same rational affine change to all three abscissae, write the actual two-torsion roots as

$$
               \rho_i=c\theta_i^2+(ct+a)\theta_i,\qquad
               [a:c]\in\mathbf P^1(\mathbf Q),\quad (a,c)=1.        \tag{1}

$$
Here $c=0$ includes a rational affine multiple of $\theta$. This parameter comes from the actual point and the basis $1,\theta,\theta^2$. No freedom to select a different point or an extra congruence on $E$ is required. Put

$$
 \begin{split}
  Q_t&=(4t^2-27)/3^{v_3(4t^2-27)},\\
  B&=|(4a^2-3c^2)(a^2-3c^2)|,\qquad M=\gcd(Q_t,B^2),\\
  h_b&=\log\max(|a|,|c|).
 \end{split}

$$
Both factors of $B$ are nonzero even at $c=0$. Let $N$ be any product of distinct-prime powers at truly attained nonsplit-Cartan normalizer levels of the original curve, all primes $>37$. Write $d_T$ for the degree of the compositum of their true quadratic normalizer-quotient fields and $D=\operatorname{den}j(E)$. The constants in the following statements are absolute and effective.

* If $M<Q_t$, then

$$
                       N\ll (1+\log M)\log(2+\log M).               \tag{2}

$$
In particular this branch is nonintegral. The same bound holds for the whole product $N$; there is no factor $d_T$.
* If $M=Q_t$, then $N\log(2N)\ll1+h_b$ when $D>1$, and $N/d_T\ll1+h_b$ when $D=1$. Consequently for all nonintegral inputs $N\ll(1+h_b)\log(2+h_b)$. For a single prime power this last bound holds for integral inputs as well.
* For any fixed $M_0$, the existence of **any** attained prime $p>37$ with $M\le M_0$ forces $t$ into an effectively computable finite set depending only on $M_0$. The height $h_b$ can be unbounded in this last assertion. In particular, uniformly for bounded $h_b$ and sufficiently large $t$, every prime $>37$ has full residual image.

The numerator, denominator, and prime support of $J=j(E)$ are otherwise unrestricted; $p$ can be coprime to $t$. The overlap $M$ only uses primes of $4t^2-27$ which also meet one of the four fixed quadratic root values in (1). The height of $J$ by itself may include the full cost of $t$, even when $b$ stays fixed.

## 1. One specified linear place above a discriminant prime

The cubic of $\theta$ has no rational root: an integral root $z\ne\pm1$ would give $t=z^3/(1-z^2)$, hence $|1-z^2|=1$ by coprimality, which yields no $t\ge3$. Formula (1) now follows by expansion of the abscissa in the cubic basis. The roots remain distinct. Their pairwise differences satisfy, for $\{i,j,k\}=\{1,2,3\}$,

$$
        \rho_i-\rho_j=(\theta_i-\theta_j)(a-c\theta_k).

$$
Put $\gamma_i=a-c\theta_i$ and $G=\prod\gamma_i=a^3+ta^2c-tc^3\ne0$. If $w_i^0,w_i$ denote the norm-one, trace-three marks from the original roots $\theta_i,\rho_i$ respectively, then

$$
      w_i=w_i^0\,\gamma_i^3/G,\qquad
      w_i^0=-\operatorname{disc}(\theta)/f_t'(\theta_i)^3,\qquad
      (w_i-1)^3=(J/256)w_i .                                      \tag{3}

$$
The first equality follows by scaling each difference in the discriminant and derivative. Directly, putting $I=t^2(a^2+3c^2)+9act$, one has

$$
           J=\frac{256 I^3}{\,t^2(4t^2-27)G^2\,},
        \qquad h(J)\ll 1+\log(2t)+h_b.                            \tag{4}

$$
For example the first two elementary symmetric functions of $\rho$ are $-at$ and $-c^2t^2-3act$.

Let $q\mid Q_t$ and $r=v_qQ_t$, with either parity. Then $q\nmid6t$. The relation $4t^2\equiv27\bmod q$ implies $q$ splits in the fixed quadratic field $K_0=\mathbf Q(\sqrt3)$. Choose $\tau\in\mathbf Q_q$ satisfying $4\tau^2=27$ and $v_q(t-\tau)=r$. Here and in what follows $v_q(q)=1$ on all geometric completions. Reduction of $f_t$ has a simple root at $\tau/3$ and a double root at $-2\tau/3$. The first lifts uniquely to $\theta_0\in\mathbf Q_q$ with $v_q(\theta_0-\tau/3)\ge r$: insert $\tau/3$ into the polynomial and use its unit derivative. Write the remaining roots as $c_0\pm h$. The sum of the three roots gives $v_q(c_0+2\tau/3)\ge r$, and the discriminant $t^2(4t^2-27)$, with the other two differences units, gives $v_q(h)=r/2$. This also applies when $q$ is unramified or completely split in the cubic splitting field. At the linear place $v_q(w_0^0)=r$.

We next select an integer $m_q$ at **every** $q\mid Q_t$, including places where the curve has no pole. Write $L=v_q(B)$. If $r\le2L$, choose $m_q=r$. If $r>2L$, all three $v_q(\gamma_i)$ coincide with the valuations obtained by substituting the limiting roots $\tau/3,-2\tau/3,-2\tau/3$. Indeed $v_q(a-c\tau/3)\le v_q(4a^2-3c^2)$, since $(\tau/3)^2=3/4$; similarly $v_q(a+2c\tau/3)\le v_q(a^2-3c^2)$, since $(-2\tau/3)^2=3$. Both right sides are at most $L<r/2$, and $a,c$ are integral. Denote the resulting nonnegative integers by $l,h_1,h_1$. Set $m_q=2h_1-2l$. By (3),

$$
                  v_q(w_0)=r-m_q>0 .

$$
If $J$ were integral at $q$, the root equation and unit constant term would give $v_q(w_i)=0$ for every $i$. Therefore $q$ is a genuine pole, its order $v_q(D)$ equals $v_q(w_0)=r-m_q$ by (3), and the original Tate condition gives $N\mid r-m_q$. In both choices we have proved

$$
 |m_q|\le \min(r,2v_q(B)),\qquad r-m_q\in N\mathbf Z_{\ge0}.
                                                                    \tag{5}

$$
If $M<Q_t$, at least one $r>2v_q(B)$; then $r-m_q\ge N$ and $r\ge N/2$. In particular $\log(2t)\gg N$. This source of height is a true pole of the same original curve.

## 2. Removing the unbounded field parameter from the exponent bound

Put $\alpha=2t+3\sqrt3$, so $\alpha\bar\alpha=4t^2-27$. The two factors have common ideal support only above 2 or 3 and their norm is odd, hence only 3 can occur. Its exponent $v_3(4t^2-27)$ is $0,2,$ or $3$, according as $v_3(t)=0,1,$ or at least $2$. Three ramifies in $K_0$, of residue degree one. Each $q\mid Q_t$ has precisely one of its two primes dividing $\alpha$, denoted $\mathfrak q$. By (5),

$$
 (\alpha)=\mathfrak a\,\mathfrak b^N,\qquad
 \mathfrak a=\mathfrak p_3^{v_3(4t^2-27)}
               \prod_{q\mid Q_t}\mathfrak q^{m_q}.

$$
The latter may be fractional; its positive and negative exponents together have log norm cost at most $\log27+\log M$. Both ideals are principal since $K_0$ has discriminant 12 and Minkowski's class bound is $\sqrt{12}/2<2$. Choose a generator $z$ of $\mathfrak a$, balancing its two real absolute values by powers of the fixed unit $2+\sqrt3$. The total logarithmic contribution of its denominators is at most $\log M$ and its two real logarithms differ by $O(1)$, whence $h(z)\ll 1+\log M$. Fix a fundamental unit $\epsilon$ in $K_0$. Reducing the residual unit exponent modulo $N$, and absorbing a sign into the $N$-th power since $N$ is odd, gives

$$
       \alpha=z\,\epsilon^j\gamma^N,\quad 0\le j<N,\qquad
       h(\gamma)\ll 1+\frac{\log(2t)+\log M}{N}.                   \tag{6}

$$
No bound on a regulator or class number from the varying cubic field enters.

At the usual positive real embedding,

$$
  \log|\alpha/\bar\alpha|=\log\frac{2t+3\sqrt3}{2t-3\sqrt3}

$$
is nonzero and is $O(t^{-1})$ for $t\ge6$; smaller $t$ are absorbed by an absolute constant. Equation (6) expresses it as the sum of the logarithms of the absolute ratios $z/\bar z,\epsilon/\bar\epsilon,\gamma/\bar\gamma$ with integer coefficients $1,j,N$. These positive algebraic numbers have degree at most two. The published Baker–Wüstholz bound for a nonzero linear form, omitting zero logarithms or coefficients, gives, writing $T=\log(2t)$ and $M_1=1+\log M$,

$$
                  T\ll M_1\left(1+\frac{T+\log M}{N}\right)
                               \log(2N).                            \tag{7}

$$
For instance this is the fixed-degree three-logarithm bound with factors $\max(1,h)$ for each base. [Baker–Wüstholz, *Logarithmic forms and group varieties*, J. reine angew. Math. **442** (1993), 19–62](https://doi.org/10.1515/crll.1993.442.19)

If $M<Q_t$, (5) gives $T\gg N$, and always $\log M\le \log Q_t\le 2T$. Hence $N\ll M_1\log(2N)$, yielding (2). If $M=Q_t$, then $T\ll 1+\log M\ll1+h_b$, and (4) gives $h(J)\ll1+h_b$. For $D>1$, any pole $q$ obeys $N\mid v_qD$ and $N\mid q^2-1$, so $h(J)\ge\frac12 N\log(N+1)$. For $D=1$, [the true quotient-field period bound (1)](R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md) gives $N/d_T\ll 1+h(J)+\log d_T$. The logarithm of the true degree can be absorbed: $d_T\le2^{\omega(N)}\le N^{\log2/\log41}$, so $\log d_T=o(N/d_T)$ for unbounded $N$. This proves the height statements, including all individual prime powers for which $d_T\le2$.

Finally (5) gives the exact rational integer relation

$$
   4t^2-27=CZ^N,\quad C=3^{v_3(4t^2-27)}
                      \prod_{q\mid Q_t}q^{m_q}>0,\quad
   Z=\prod_{q\mid Q_t}q^{(r-m_q)/N}\in\mathbf Z_{>0}.

$$
Both numerator and denominator of the rational $C$ are at most $27M$. For $Z=1$ this bounds $t$ directly. For $Z>1$ and $N\ge41$, Schinzel–Tijdeman's Corollary 1 applies to the fixed rational polynomial $(4X^2-27)/C$, which has two simple roots. As $C$ runs through the finite set of rational numbers of the indicated height, it gives an effective finite set of $t$'s. [Schinzel–Tijdeman, Acta Arith. **31** (1976), 199–204, p. 199](https://matwbn.icm.edu.pl/ksiazki/aa/aa31/aa3129.pdf#page=1)

The criterion uses the two-division-root parameter and the actual overlap $M$. It applies to mixed and independently varying denominator exponents, and to either parity of every $r_q$. For instance for every $t$ there are infinitely many parameters with $M=1$, by choosing $c$ divisible by $Q_t$ and $a$ coprime to $c$; primes of $Q_t$ then divide neither quadratic factor. This only describes genuine two-division families and asserts no existence of exceptional primes. When the overlap and root-parameter height are both allowed to grow, these estimates leave an unbounded range.
