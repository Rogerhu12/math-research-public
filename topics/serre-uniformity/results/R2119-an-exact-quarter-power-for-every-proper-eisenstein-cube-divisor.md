# An exact quarter power for every proper Eisenstein cube divisor

Let $\mathcal O=\mathbf Z[\omega]$ with $\omega$ a primitive cube root of unity. Use the complex absolute value. For any integer $c$ take a factorization
$$
                   c-\omega=\eta\xi^3,\qquad \eta,\xi\in\mathcal O .
$$

**Theorem.** Suppose $c^2+c+1$ has a prime divisor $q\ne3$ with $3\nmid v_q(c^2+c+1)$. For nonzero $a,b\in\mathcal O$ put
$$
     Y=\max(|a|,|b|),\qquad
     g=|\gcd(b\xi,a\bar\xi)|,\qquad
     A=|\eta|Y^3.
$$
Then
$$
 \boxed{\qquad
       Y\le\min(|\eta|g^2,\,2|\xi|/3)
       \quad\Longrightarrow\quad
       |\eta a^3-\bar\eta b^3|\gg A^{1/4}.
       \qquad}                                                    \tag{1}
$$
The constant is absolute and effective.

For every divisor $\tau\mid\xi$ such that $\xi/\tau$ is a nonunit, write $u+v\omega=\eta\tau^3$. Then
$$
                  \min(|v|,|2u-v|)\gg |\eta\tau^3|^{1/4}.          \tag{2}
$$
Thus one can remove an arbitrary nonunit cube from $c-\omega$ before testing both coordinates. On [the actual odd line](R2119-a-large-cube-in-the-eisenstein-order-of-conductor-p-with-both-small-residue-classes-prescribed.md), this works on all intermediate factors between the short factor and the original parameter, with no upper bound on the intermediate height except proper divisibility. For either of the short factors of [the simultaneous lower bounds](R2119-simultaneous-lower-bounds-for-the-two-coordinates-of-the-short-eisenstein-factor.md), (1) holds in particular for **all** $Y\le|\eta|$, since $\log|\eta|\ll H/p$ and $\log|\xi|\asymp H$ there. The prime required in the theorem exists by [the split-support bound](R2119-a-quadratic-lower-bound-up-to-logarithms-on-the-split-part-of-the-odd-cubic-unit-line.md).

## 1. A denominator estimate from the common divisor

We use (7), (8), (11) of [oriented uniqueness](R2119-uniqueness-for-the-oriented-cubic-source-character-at-small-rational-denominators.md). Here is the required consequence, with notation independent of the small-denominator threshold in that theorem.

Let $w=r-s\omega$ with $r,s$ coprime integers, $s>0$, let $v_0=c-\omega$ and put $U=|w|$, $V=|v_0|$. Assume $U<V$ and $v_0\bar w/(\bar v_0 w)$ a cube in $\mathbf Q(\omega)$. Define
$$
                         K=|\gcd(v_0\bar w,\bar v_0w)|.
$$
Then
$$
                    U\ll s^4\qquad\text{or}\qquad K\ll s^2.         \tag{3}
$$
Indeed suppose $U\ge C_0 s^4$ and $K\ge C_0s^2$ for a sufficiently large absolute $C_0$. The fraction $r/s$ is distinct from $c$ by $U<V$, and $|(w-\bar w)/w|\le1/4$, so the integer tests there apply with denominators $s,1$. They use only the common cube class and the small angle for these estimates. In particular $T_0\ne0$ and the first upper bound of (7) there is impossible at $n=0$ by $V>U$. Thus
$$
                    V\ge C^{-n-1}K U^{3n+2}/s^{6n+3}              \tag{4}
$$
holds at $n=0$, with $C>1$ an absolute constant fixed in those estimates.

Suppose (4) holds at $n-1$ for $n\ge1$. A zero $T_n$ would give $U^n\le C^{3n+2}s^{4n-4}$ by (8) and (11) there. If $T_n\ne0$, the other alternative to (4) would give $(KU^{n-1})^{3/2}\le C^{2n+1}s^{6n-3}$ as in (14) there. Both are impossible for $C_0$ large, so (4) holds for every $n$. Its right side tends to infinity, proving (3).

## 2. Passage to a primitive pair

Write $h=|\eta|$, $w_1=\eta a^3$, $w_2=\bar\eta b^3$ and $B=|w_1-w_2|$. The hypothesis at $q$ shows $\eta/\bar\eta$ is not a cube by the valuation at a prime above $q$, so $B>0$.

Suppose $B<\kappa A^{1/4}$ with $\kappa$ sufficiently small. Then $|a|=|b|$. Indeed otherwise $||a|^2-|b|^2|\ge1$ and $||a|^3-|b|^3|\ge Y$, giving $B\ge hY\ge A^{1/4}$. Thus $w_1/w_2$ has norm one. Take a primitive $w=r-s\omega$ as in §1 such that
$$
             w_1=t w,\qquad w_2=t\bar w
$$
for some $t\in\mathbf Q(\omega)^\times$. This is possible by Hilbert 90, clearing the rational denominator and content, and $s\ne0$ since $B>0$. The gcd of $w,\bar w$ divides $1+2\omega$ by primitivity, so $|t|\ge1/\sqrt3$. Hence
$$
      U=A/|t|,\qquad s=B/(\sqrt3|t|),\qquad
                U\le\sqrt3 h(2|\xi|/3)^3<V=h|\xi|^3.               \tag{5}
$$

Moreover
$$
                \frac{v_0\bar w}{\bar v_0 w}
                        =\left(\frac{b\xi}{a\bar\xi}\right)^3 .
$$
In lowest terms the numerator of the expression in parentheses has absolute value $Y|\xi|/g$. Cubing preserves coprimality, so the gcd in (3) satisfies
$$
                K=\frac{UV}{(Y|\xi|/g)^3}
                       =\frac{h^2g^3}{|t|}.
$$
Using $A=hY^3\le h^4g^6$ and (5) gives
$$
           \frac{U}{s^4}=\frac{9 A |t|^3}{B^4}\gg\kappa^{-4},
             \qquad
           \frac{K}{s^2}=\frac{3 h^2g^3 |t|}{B^2}\gg\kappa^{-2}.
$$
This contradicts (3) and proves (1).

Finally choose $a=\tau$ and $b=\pm\bar\tau$. Then $g\ge|\tau|^2$ since $\tau\bar\tau$ divides both arguments of the gcd, and $Y\le|\xi|/\sqrt3$ since every nonunit has norm at least three. The two signs in (1) give (2).
