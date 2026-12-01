# The elliptic components of the 137 shear tests

**已证明。** 对两个实际的 $137$ 局部剪切逐项投到原属角色，结果恰是原完整角系数乘以显式单位。未投影的同一剪切还含非椭圆成分。在保留原 $K$ 环类角色和固定 Gaussian 外部标记的比较中，单位层给出四个规范的有理椭圆等源类，其中只有原 $E_{137}$ 能有至少二秩。

Put $r=137$, $k=\mathbf F_r$, $K=\mathbf Q(\sqrt{-7})$, $I=\mathbf Q(i)$ and $H=KI$. Order the four places over $r$ by the two places of $K$ and, within each pair, in the same order of the places of $I$. Use the [actual shear table](R1082-a-primitive-double-steinberg-component-at-the-two-fixed-primes-over-137.md) and the [complete two genus rows](R1082-the-two-genus-rows-of-one-quartic-katz-measure-at-the-doubly-inert-ring-prime.md). The original table uses the complete functional on $(u,v;u',v')$ with its four Euler factors on the masked strata. Write $\chi$ for the quadratic character of $k^\times$, extended by zero. The study prime exceeds $137$.

## The fixed toric projection of one shear

For $a\in k^\times$ let $f_a(u,v)=\chi(u(u+av))$. The unit-ratio torus scales $v/u$. Its exact projector to the $\chi$-line at this pair of places gives
$$
       e_\chi f_a=-\frac{\chi(a)}{r-1}\chi(uv).
$$
On either coordinate axis a nontrivial character averages to zero. On the units the relevant Fourier coefficient is $(r-1)^{-1}\sum_{t\ne0}\chi(t)\chi(1+at)=-\chi(a)/(r-1)$. Thus the projected value of each actual double test is $\chi(ab)/(r-1)^2$ times the original target. All four primes, the entire moving Hall trace and the center correction are present since projection commutes with the complete linear functional. Simultaneously conjugating a torus, its character and its test leaves this specification unchanged after pullback. Applying only the shear to the residue function gives the unprojected table.

On the unit stratum the coefficient of any nontrivial character $\theta$ at one place is $(r-1)^{-1}$ times a root of unity times the Jacobi sum $J(\theta^{-1},\chi)$. For $\theta=\chi$ its absolute value is one. For $\theta\ne\chi$ the Gauss multiplication formula shows that its norm has no prime divisor away from $r$. Each such coefficient is a study-prime unit. At two nontrivial characters all axes are already killed. The four residue characters are
$$
             (\theta^{-1},\theta;\ {\theta'}^{-1},\theta').
                                                        \tag{1}
$$
Averaging over global units retains precisely the characters trivial on those units. For example, every diagonal $\theta=\theta'$ trivial at $-1$ is retained. It is the pullback of the Gaussian ratio character, which annihilates all Gaussian units since $i/\bar i=-1$. There is such a character of order $68$. Thus each individual shear has a genuine nonelliptic constituent, even after imposing global units. This is a statement about its character expansion; a given Katz evaluation of a particular constituent can itself vanish. Multiplicity one for one fixed toric Hom compares vectors after imposing that fixed character. It cannot turn a nonzero value of the whole unprojected expansion into a nonzero value after $e_\chi\otimes e_\chi$.

## Rational elliptic constituents

Here the elliptic comparison retains the actual weight-two Gaussian infinity type and allows a finite anticyclotomic ring-class character over $K$. A Gaussian rational elliptic curve with this CM type, up to rational isogeny, is a quartic twist of $y^2=x^3-x$. In particular its finite factor relative to the fixed Gaussian Hecke character takes values in $\mu_4$ and is anticyclotomic. This also follows from the rational twist classification of $j=1728$. A CM curve with nonmaximal endomorphism order has its canonical isogeny up to the maximal order defined over its field of definition, since the kernel is invariant under conjugation. A different CM field cannot give this comparison: restriction to $H$ produces a sum of characters, and the two embeddings in the infinity type of either summand are grouped by $I$. The only imaginary quadratic subfields are $I,K$, with different groupings. A non-CM elliptic curve cannot become an induced sum of these one-dimensional characters over the fixed number field $H$.

Locally a quartic Gaussian factor has components $(A,A^{-1})$, and a $K$-ring factor has components $(D,D^{-1})$. At the four places their product is
$$
       (AD,A^{-1}D;\ AD^{-1},A^{-1}D^{-1}).
$$
Equating to (1) first gives $D^2=1$ and then $\theta'=\theta$, with $\operatorname{ord}\theta\mid4$. Multiplication by the common quadratic sign exchanges the Gaussian quadratic twist and the $K$ genus label; it preserves the product on $H$. At a ramified or omitted place outside $r$, an additional character whose pullback to $H$ is canceled by a $K$ character must be retained if seeking to identify an individual elliptic realization rather than the product. The following four canonical *Gaussian-only* realizations use the given Gaussian tame marking at all other primes. In particular a fixed $K$ genus twist absorbed simultaneously into the elliptic factor cannot be excluded using the four local entries alone.

The cyclic Kummer extension $I(\sqrt[4]{r})/I$ has exact degree four by the valuations at $r$. At the two places above $r$ it has tame conductor one and inverse unit characters. Away from $2r$ it is unramified. At $2$, choose $\sqrt r$ in $\mathbf Q_2$ congruent to $5\bmod8$ (lift the root $13\bmod16$ using $r\equiv9\bmod32$). Adjoining its square root to $\mathbf Q_2$ is the unramified quadratic extension. The fourth-root character over $I$ is therefore unramified at $2$. Since $I$ has class number one, the character and its powers give exactly the four indicated diagonal characters, up to inversion. Twisting the coefficients of the Weierstrass equation gives their canonical rational elliptic realizations
$$
            G_e:\quad y^2=x^3-r^e x,\qquad e=0,1,2,3 .
$$
Here the row for $e=0$ on the all-unit stratum requires the four original Euler deletions. Zero-coordinate strata of a shear are treated separately by their ideal valuations and have no power to recover an omitted character projector.

The curve $G_0$ is the rank-zero congruent-number curve and $G_2=E_{137}$ is the original rank-two curve. For both odd $e$, the elementary $2$-isogeny descent gives $\operatorname{rank}G_e(\mathbf Q)\le1$. Indeed the squareclasses of $x$ on $G_e$ are among $\{\pm1,\pm r\}$. On the isogenous curve $y^2=x^3+4r^e x$ they are positive, supported on $2,r$, and contain $r$ from the rational point of order two. The class $2$ would require $n^2=2u^4+2r^e v^4$ with coprime integers $u,v$. If just one of $u,v$ is odd, the right side has $2$-valuation one. If both are odd it is $20\bmod32$ since $r^e\equiv9\bmod16$. Hence the isogenous image has order two. The descent identity $\operatorname{rank}G_e=\dim\operatorname{im}\alpha+\dim\operatorname{im}\hat\alpha-2$ proves the bound. See the explicit descent in [Izadi et al., Proposition 2.3 and Theorem 2.4](https://doi.org/10.1017/S0004972715000465). The point $(-4,22)$ on $G_1$ is nontorsion. At $3,7$ the good supersingular groups have sizes $4,8$, respectively. The full rational torsion has order dividing four and the sole rational point of order two is $(0,0)$. The duplication numerator $(x^2+r)^2$ excludes a rational point of order four. Thus $G_1$ has rank one. The exclusion of a second eligible rank-two curve requires only the proved upper bound for $G_3$.

The four-curve assertion concerns the total product (1) with its prescribed markings, using a Gaussian-only representative. There are infinitely many equivalent ways of writing a product after changing **both** factors by the same auxiliary quadratic character from $\mathbf Q$. Their cancellation on $H$ does not supply the auxiliary twisted Heegner point or its own marked Euler system. An application to one individual elliptic curve therefore keeps its actual ring character and all conductors fixed.

