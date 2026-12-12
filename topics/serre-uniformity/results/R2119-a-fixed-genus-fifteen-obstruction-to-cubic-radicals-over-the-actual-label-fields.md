# A fixed genus-fifteen obstruction for the individual cubic radicals

Use the actual unmodified good profiles and fields of [the sixteenth-root theorem](R2119-equivariant-sixteenth-roots-of-the-raw-theta-quotients-give-large-cubic-values.md), including its $X,v,r_i$ and cubic field $F$ for the omitted label of the pair $(i,i+1)$. Write $\omega$ for a primitive third root of unity, $L=K\mathbf Q(E[2],\omega)$ and
$$
                    w_i=\omega^2\frac{r_i-\omega}{r_i-\omega^2}.
$$
These numbers are defined and nonzero because $r_i^3\ne1$.

**Theorem (proved).** For every fixed number field $M$, for all sufficiently large actual exceptional $p$ (depending on $M$), **none of the three $w_i$ is a cube in $LM$**, for any retained profile. The field $L$ varies with the source. In particular, allowing fields of bounded absolute discriminant and bounded degree in place of $M$ makes no difference, by Hermite finiteness.

Enlarge $M$ once to its Galois closure. If $F\not\subset M$, the three conjugates over $\mathbf Q$ of the generator $v$ stay conjugate over $M$. Indeed $[FM:M]=[F:F\cap M]$ as $M/\mathbf Q$ is Galois. If $F\subset M$, we will instead only need finiteness of $M$-points. In either case $[LM:FM]$ divides the power of two $[L:F]$.

## 1. The fixed curve

Suppose $w_i$ is a cube in $LM$. If $y^3=w_i$, then $Z=y+y^{-1}$ satisfies
$$
             Z^3-3Z=w_i+w_i^{-1}
                    =-\frac{P_{16}(v)+4}{P_{16}(v)+1}.              \tag{2}
$$
A cubic polynomial over $FM$ having a root in $LM$ must have a root in $FM$ by irreducibility or factorization. Thus (2) has a solution with $Z\in FM$. We obtain a point over $M$ or a degree-three point over $M$ with three distinct images on the $v$-line.

Let $C$ be the smooth projective model. Projection $\pi$ to the $v$-line has degree three: each root of $P_{16}+1$ gives a simple pole of the right side of (2), so any point above it has ramification index divisible by three. Equivalently, a rational-function root in $\overline{\mathbf Q}(v)$ is impossible by the pole order, proving geometric irreducibility. The sixteen simple poles contribute $32$ to Riemann–Hurwitz. To check the rest, $Z^3-3Z$ has finite critical values $\pm2$. The corresponding $P_{16}$ values are $\mp2$. The polynomials $P_{16}\pm2$ have only double roots except for simple roots at $v=\pm2$ of $P_{16}-2$. This follows from $x^{16}+x^{-16}\mp2=(x^{16}\mp1)^2/x^{16}$ and the ramification of $v=x+x^{-1}$. Thus only two further simple branch points occur, since a quadratic base ramification cancels an index-two branch in the normalization. At infinity the right side tends to $-1$, a regular value. Consequently $2g(C)-2=-6+32+2$ and $g(C)=15$. By height growth our obtained points avoid the finitely many branch and singular fibres for large $p$.

## 2. The cubic-point obstruction

By G. Faltings, [*The general case of S. Lang’s conjecture* (1994), pp. 175–182](https://doi.org/10.1016/B978-0-12-197270-7.50012-7), the Zariski closure of the $M$-points of a subvariety of an abelian variety over $M$ is a finite union of translates of abelian subvarieties. In particular the genus-fifteen curve has only finitely many $M$-points, by embedding into its Jacobian if there is one. On this curve there are also only finitely many degree-three points with three distinct images under $\pi$ and avoiding the branch fibres. Here is a direct proof using Faltings' theorem on subvarieties of abelian varieties. Let $D$ denote the effective degree-three divisor of the conjugates of such a point. The divisor class determines $D$ uniquely. In fact, if $|D|$ moves, a rational function of degree at most three has pole divisor bounded by $D$. Any nonconstant function of degree at most six on $C_{\overline{\mathbf Q}}$ factors through $\pi$: otherwise the two functions generate the full field because $[\overline{\mathbf Q}(C):\overline{\mathbf Q}(v)]=3$ is prime, and their birational image in $\mathbf P^1\times\mathbf P^1$ has arithmetic genus at most $(3-1)(6-1)=10$. Factoring through $\pi$ forces a complete fibre among the poles, impossible for $D$.

If infinitely many such divisors occur, their $M$-rational classes in $W_3\subset\operatorname{Pic}^3(C)$ are infinite. Use any one $M$-rational class to identify the Picard torsor with the Jacobian. By Faltings' theorem some such class $[D]$ belongs to a translate $[D]+B$ of a positive-dimensional abelian subvariety contained in $W_3$. For every geometric point $b\in B$ take effective divisors representing $[D]+b$ and $[D]-b$. Their sum moves in $|2D|$, since a fixed effective divisor has only finitely many effective subdivisors. Thus a nonconstant rational function has pole divisor bounded by $2D$. The same factorization argument forces a whole fibre of $\pi$ in $2D$, again impossible because the three images are distinct and every fibre meeting $D$ is unramified. This proves finiteness.

The unbounded heights of the sixteenth-root theorem contradict this finiteness along any sequence of such actual profiles with $p\to\infty$. Hence no $w_i$ is a cube for sufficiently large $p$.
