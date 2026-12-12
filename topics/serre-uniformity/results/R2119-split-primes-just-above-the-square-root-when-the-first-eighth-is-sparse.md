# Split primes immediately above the square-root scale when the first eighth is sparse

**Theorem (proved).** Let $K$ vary over imaginary quadratic fields of absolute discriminant $D\to\infty$. Suppose that on no subsequence are there $D^{u+o(1)}$ primitive integral ideals of norm at most $D^{u+o(1)}$ for any fixed $0<u<1/8$. Then for every fixed $\epsilon>0$, some fixed $0<\delta<\epsilon$ permits a dyadic interval

$$
        (T,2T]\subset[D^{1/2+\delta},D^{1/2+\epsilon}]
$$

containing $T D^{-o(1)}$ rational primes split in $K$, for all sufficiently large indices of the sequence.

In fact the argument applies whenever every vague limit of the prime measures in [the positive logarithmic convolution theorem](R2119-a-strictly-shorter-interval-of-split-primes-from-positive-logarithmic-convolution.md) vanishes on $(0,1/2)$ in its normalized variable. The primitive supply hypothesis is one sufficient condition. No hypothesis at the endpoint $u=1/8$ is required.

## 1. Reduction to a bounded initial mass

Use the notation and estimates of the positive logarithmic convolution theorem, with the normalized variable $t=4\log n/\log D$. Put $L=(\log D)/4$, $H=L(1,\chi_K)$, $a=1*\chi_K$, and

$$
 \mu_D=\frac1{HL}\sum_{n\ge1}\frac{a(n)}n\,\delta_{\log n/L},
 \qquad
 \nu_D=\frac1L\sum_{n\ge1}\frac{\Lambda(n)(1+\chi_K(n))}n\,
                                   \delta_{\log n/L}.
$$

We use the exact identity $t\mu_D=\mu_D*\nu_D$, the convergence of $\mu_D$ to Lebesgue measure on compact subintervals of $(1,\infty)$ by the Burgess hyperbola bound, and $M_D=1+\mu_D([0,2])\le D^{o(1)}$ by Siegel. The prime measures are locally bounded and any vague limit has the form $\psi(t)\,dt$ with $0\le\psi\le2$ almost everywhere. Convolution passes to limits of locally bounded measures on the nonnegative half-line.

In the present setting $\psi=0$ almost everywhere on $(0,1/2)$. Indeed, on any compact interval of exponents strictly between 0 and $1/8$, the primitive ideal count up to $Y$ has a uniform power saving relative to $Y$. Otherwise passing to a convergent subsequence of violating exponents yields the excluded supply. Split primes give primitive ideals of their rational norm. Dyadic summation, with the power-small contributions of ramified primes and higher prime powers as in the positive logarithmic convolution theorem, proves the assertion.

It suffices to prove that there exist $\eta>0$ and $c>0$ such that

$$
             M_D\,\nu_D([2+\eta,\,2+4\epsilon-\eta])\ge c.       \tag{1}
$$

Otherwise take a subsequence by an increasing compact exhaustion on which $M_D\nu_D(J)\to0$ on every compact interval $J\subset (2,2+4\epsilon)$. Pass further so $M_D$ is bounded or tends to infinity.

The unbounded case is ruled out by the proof of the positive logarithmic convolution theorem §3 with any fixed $[v,w]$ inside $(2,2+4\epsilon)$. To recall the details, take limits $\mu_D/M_D\to\sigma$, $\nu_D\to\psi\,dt$. The first limit is a probability supported on $[0,1]$ since the masses above 1 stay locally bounded before normalization. The identity $t\sigma=\sigma*(\psi\,dt)$ forces $\psi=0$ by positivity at the largest point of the support of $\sigma$, then $\sigma=\delta_0$. For every compact interval $J\subset(1,\infty)$ one has $\nu_D(J)\ll_J1/M_D$, by applying the convolution identity on $J+[0,\zeta]$ and using $\mu_D([0,\zeta])\sim M_D$ for a small fixed $\zeta>0$. Choose $\zeta$ with $v-\zeta>2$. In $\mu_D*\nu_D([v,w])$ the part with first variable $u\le\zeta$ is $o(1)$ by the assumed gap, the part $\zeta<u\le1+\zeta$ is $o(M_D)O(1/M_D)$, and the part $u>1+\zeta$ is $O(1)o(1)$. This contradicts the limiting mass $(w^2-v^2)/2$ of $t\mu_D$.

## 2. The convolution logarithm

In the bounded case take limits $\mu_D\to\mu$, $\nu_D\to\psi\,dt$. As in the positive logarithmic convolution theorem,

$$
 \mu=m\delta_0+g(t)\,dt,\qquad g=1\ {\rm a.e.}\text{ on }(1,\infty),
 \qquad t\mu=\mu*(\psi\,dt).
$$

Here $m>0$. Otherwise the last identity and the prime gap below $1/2$ imply by induction over successive intervals of length $1/2$ that $\mu=0$. The same induction shows $g=0$ almost everywhere below $1/2$.

Let $f(t)=\psi(t)/t$ for $t>0$, extended by zero on the negative half-line and below $1/2$. It is bounded by 4. As locally finite measures,

$$
 \mu=m\left(\delta_0+\sum_{j\ge1}\frac{f^{*j}(t)}{j!}\,dt\right).
$$

Indeed the right side satisfies the same convolution identity by the product rule for multiplication by $t$, and uniqueness follows by induction on intervals of length $1/2$. All sums have only finitely many terms on each compact interval. Writing $G=g/m$, the ordinary formal convolution logarithm yields

$$
                    f=\sum_{j\ge1}\frac{(-1)^{j-1}}j G^{*j}.       \tag{2}
$$

One can work modulo measures supported beyond any fixed compact interval, where the positive-support part is nilpotent. This justifies the formal series identities without any global convergence requirement.

On $(1/2,1)$, $G=f$ almost everywhere. On $(1,\infty)$, $G=1/m$ almost everywhere, and (2) gives a continuous representative of $f$ there: all the convolution powers of order at least two are continuous by local boundedness and translation continuity in $L^1$. Each such power vanishes at its lower support endpoint. In particular $f(1+)=1/m$. The bound $f(t)\le2/t$ gives

$$
                                  m\ge\tfrac12.                    \tag{3}
$$

At $t=2$ all convolution powers of order at least four vanish, including the fourth at its endpoint. In the second power one argument belongs to $(1/2,1)$ and the other to $(1,3/2)$ apart from endpoints. In the third power all three arguments belong to $[1/2,1]$ apart from a null set. Put

$$
 I=\int_{1/2}^1 f(x)\,dx,\qquad
 T_3=\iint_{\substack{x+y+z=2\\ 1/2\le x,y,z\le1}}
                 f(x)f(y)f(z)\,dx\,dy,\qquad z=2-x-y .
$$

Thus $G^{*2}(2)=2I/m$, $G^{*3}(2)=T_3$, and

$$
                              f(2)=\frac{1-I}{m}+\frac{T_3}{3}.     \tag{4}
$$

## 3. A weighted triple overlap

We prove $f(2)>0$. This is immediate from (4) if $I<1$, so assume $I\ge1$. Write $w(x)=x f(x)/2$ on $[1/2,1]$, zero outside, and $s=\int_{1/2}^1w(x)\,dx$. We have $0\le w\le1$, $s\le1/2$, and

$$
       1\le I=2\int_{1/2}^1\frac{w(x)}x\,dx
                 \le2\log(1+2s)\le2\log2<\tfrac75.
$$

The first upper bound follows by moving mass to the leftmost interval of length $s$, since $1/x$ decreases. Consequently $s\ge(\sqrt{\mathrm e}-1)/2>8/25$.

On $x+y+z=2$ one has $xy+yz+zx\le4/3$, hence

$$
        \frac8{xyz}\ge 6\left(\frac1x+\frac1y+\frac1z\right).
$$

The integration measure $dx\,dy$ with $z=2-x-y$ is invariant under permutations of the three coordinates. Multiplying by the three $w$'s and integrating therefore gives

$$
             T_3\ge18\int_{1/2}^1\frac{w(x)}x
                    \left(\int w(y)w(2-x-y)\,dy\right)dx.          \tag{5}
$$

For a fixed $x\in[1/2,1]$ the interval for $y$ is $[1/2,3/2-x]$, of length $1-x$, and reflection $y\mapsto2-x-y$ preserves it. Its $w$-mass is at least $s-(x-1/2)$. Applying $uv\ge u+v-1$ there and using nonnegativity gives the lower bound

$$
         \int w(y)w(2-x-y)\,dy
             \ge\big(2(s-(x-1/2))-(1-x)\big)_+=(2s-x)_+ .
$$

Inserting this in (5), and using $(2s-x)_+=2s-x+(x-2s)_+$, yields

$$
 T_3\ge18\big(s(I-1)+E\big),\qquad
 E=\int_{2s}^1 w(x)\,\frac{x-2s}{x}\,dx.                            \tag{6}
$$

Since $2s>1/2$, the $w$-mass above $2s$ is at least $s-(2s-1/2)=1/2-s$. Also $1/x\ge1$ on this interval. Moving that mass as far left as allowed by $w\le1$ gives

$$
                              E\ge\tfrac12(1/2-s)^2.                \tag{7}
$$

For $s\le1/3$, we have $E\ge1/72$, whereas

$$
       (1/3-s)(I-1)\le(1/3-8/25)\cdot(2/5)=2/375<1/72.
$$

For $s>1/3$, either $I>1$, in which case $s(I-1)>(I-1)/3$, or $I=1$ and $E>0$ by (7), since $s=1/2$ would force $w=1$ almost everywhere and $I=2\log2$. In all cases (6) gives the strict inequality

$$
                              T_3>6(I-1).
$$

Equations (3) and (4) imply $f(2)>0$. Continuity gives strictly positive prime density on an interval immediately to the right of 2, contradicting the vanishing of $\psi$ on $(2,2+4\epsilon)$. This proves (1).

## 4. Returning to rational primes

As in the positive logarithmic convolution theorem §4, higher prime powers and ramified primes contribute a power-small error on the fixed compact interval in (1). Since $M_D\le D^{o(1)}$, the reciprocal sum of split primes there is at least $D^{-o(1)}$. Pigeonholing among $O_\epsilon(\log D)$ dyadic intervals gives the asserted prime count. The fixed margin at both endpoints permits the entire selected interval to lie in $[D^{1/2+\delta},D^{1/2+\epsilon}]$, for example with $\delta=\eta/8$.

## 5. Consequence for actual exceptional sequences

Apply this to the setting of [the enhanced product bound](R2119-a-fixed-power-below-three-eighths-for-every-actual-enhanced-product.md) with $P=D^{\theta+o(1)}$, $\theta>1/4$, $D\to\infty$. The [sharp common-value theorem, §8](R2119-the-sharp-quarter-power-bound-for-the-entire-common-ideal-fibre.md) rules out the conclusion by taking $0<\epsilon<2\theta-1/2$. Thus on such a sequence the least primitive supply exponent must be strictly below $1/8$. More precisely, after passage to any subsequence with vague limits as above, $M_D$ stays bounded and $\int_0^{1/2}\psi(t)\,dt>0$. Otherwise the argument on that subsequence gives the same contradiction. A compact subinterval of $(0,1/2)$ then has positive limiting prime measure and yields full-exponent split primes at an exponent strictly between zero and $1/8$ on a further subsequence.

For integral $j$, and more generally when the product of the attained prime powers has square dividing every finite pole order, the enhanced product is the square of that product. On sequences with the stated initial sparseness this bounds the original product by $D^{1/8+o(1)}$. The proof requires no unproved prime conjecture. It leaves open the range with substantial prime measure below the first eighth.
