# A power lower bound for every small-inertia conductor at arbitrary rational height

**Theorem (proved).** Write $D=|\operatorname{disc}K|$, $h_K=\#\operatorname{Cl}K$, $M=Df^2$ for the actual small-inertia data of [R66](R66-cubic-conductor-nonvanishing-and-tate-primes.md). With absolute constants,
$$
 M^3\,\frac{h_K^3}{\sqrt D}\gg \frac p{\log^3 p},\qquad
 M^3 D\log^3(2D)\gg\frac p{\log^3 p},\qquad
 M\gg\frac{p^{1/4}}{\log^{3/2}p}.                                  \tag{1}
$$
This holds for **every** rational $J=j(E)$, in particular with no bound on the number of poles. For a fixed field it gives $M\gg_K p^{1/3}/\log p$.

In the notation and the two congruence classes of [the moving sextic twists theorem](R2119-growth-of-the-small-inertia-conductor-and-frey-mazur-for-moving-sextic-twists.md), there is an absolute $c>0$ such that
$$
                     B\le c\,p^{1/6}/\sqrt{\log p}                   \tag{2}
$$
suffices for **all** mod-$p$ congruences to $A_n$ to be trivial for sufficiently large $p$. For partners with integral $j$, the sufficient range is $B\le c\sqrt p/\log p$. This strengthens the preceding logarithmic range by using a second independent original period.

## Two different comparisons for the same rational number

Put $H=1+h(J)$, $H_\infty=1+\log^+|J|$, $H_f=\log\operatorname{den}(J)$, so $H=H_\infty+H_f$. We can take $M<p$ since $h_K\ge1$ and $D\le M$ make all of (1) immediate otherwise. The [complex cusp estimate (1)](R2119-archimedean-elimination-with-many-cubic-frequencies-and-the-integral-discriminant-product.md) and the [all-poles estimate (1)](R2119-a-polynomial-denominator-bound-from-all-cubic-cusp-coefficients-at-once.md) give simultaneously
$$
                  H_\infty\ll p^{3/2}\sqrt M\log p,\qquad
                  H_f\le p M\log p .                                \tag{3}
$$
Use [R2065 (1), (10) and (11)](R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md) at the single prime $P=p$, with $G\le12$. Here $D\le M<p$, so $H\gg p$ absorbs the additive height terms. We obtain
$$
          pD^{1/4}\sqrt{H_\infty}\ll h_K H,\qquad
                    p^{4/3}D^{1/6}\ll h_K H.                         \tag{4}
$$
The first uses the shortest period on each elliptic curve. The second uses two independent periods on the original curve and the shortest principal CM period. Its left side is independent of $H_\infty$.

If $H_f\ge H/2$, compare the second inequalities in (3) and (4) and cube to obtain the first assertion of (1). If $H_\infty\ge H/2$, the first inequalities instead give
$$
             H_\infty\gg p^2\sqrt D/h_K^2,\qquad
                 M h_K^4 /D\gg p/\log^2 p .                          \tag{5}
$$
To deduce the same bound in (1), the ratio of $M^3 h_K^3/\sqrt D$ to $M h_K^4/D$ is $M^2\sqrt D/h_K\gg M^2/\log(2D)\gg1$, using the elementary class number upper bound. This proves the first inequality. Applying $h_K\ll\sqrt D\log(2D)$ again gives the second, and $D\le M<p$ gives the third. Thus a possible large finite denominator cannot be discarded in (4), but it can be charged in its entirety to the second estimate of (3).

## Consequences

Whenever $M h_K^4\log^2p/(Dp)$ tends to zero, eventually the second case above is impossible. In that range,
$$
               H\le2pM\log p,\qquad
           H_\infty\ll h_K^2 M^2\log^2p/\sqrt D .
$$
These follow by substituting the first case back in (4). In particular they constrain the relative archimedean size even when the original fraction has unbounded numerator and denominator.

For the sextic families the [previous proof, §§2–4](R2119-growth-of-the-small-inertia-conductor-and-frey-mazur-for-moving-sextic-twists.md) gives $D=3$, $h_K=1$, $M\le972B^2$ for every non-CM partner, independently of (2). This contradicts (1) under (2) with $c$ small enough. For integral partners $H_\infty=H$, so (5) applies when $M<p$, and $M\gg p/\log^2p$ also holds for $M\ge p$. The same substitution proves the stated larger range. The CM case is unchanged.
