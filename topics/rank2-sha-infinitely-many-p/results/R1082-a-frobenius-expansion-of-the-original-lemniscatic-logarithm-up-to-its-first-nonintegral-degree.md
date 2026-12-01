# A Frobenius expansion of the original lemniscatic logarithm up to its first nonintegral degree

**已证明。** 对原超奇异高斯曲线，将原椭圆对数从次数一保留到 $p^2-1$，其模 $p$ 展开等于真二挠平移的单极原函数加上另一个固定第二类原函数在 $t^p$ 的明确校正。一进位项的尺度由 Wilson 公式确定。此式给出实际特征零对数的整截断。

Use $E:y^2=x^3-d^2x$, $d=137$, $t=-x/y$, $k=4d^2$ and $Y^2=1+kt^4$ with $Y(0)=1$. Let $p=4m+3$ be sufficiently large, $w=t^p$, $c_j=\binom{-1/2}{j}k^j$. In this statement $w$ is the Frobenius variable and is not the Lubin–Tate coordinate. With the original differential, set
$$
 H(v^4)=(1+kv^4)^{-1/2},\quad
 z(t)=\sum_{j\ge0}\frac{c_j t^{4j+1}}{4j+1},\quad
 S(v)=\sum_{j\ge0}\frac{c_jv^{4j-1}}{2(1-4j)}
       =\zeta(z(v))-\frac1{2v}.
$$
In the [actual two-centre comparison](R1082-a-positive-proportion-of-the-supersingular-residues-of-the-complete-137-robert-divisor.md), let $a$ be the single-pole normalization $Z=at^{-p}+O(t)$, and put $A(P)=Z(P+T_0)$, $T_0=(0,0)$. Then coefficients of $z(t)$ in degrees less than $p^2$ are integral, and
$$
 z(t)\equiv A(P)+a\left(\frac1{2w}-S(w)\right)\pmod{p,t^{p^2}} .
                                                                    \tag{1}
$$
The singular terms on the right in parentheses cancel. Only exponents strictly less than $p$ of $S(w)$ are read before substituting $w=t^p$; each of these coefficients is integral. The first omitted coefficient of $z$ is genuinely nonintegral: at degree $p^2$ its coefficient is $c_{(p^2-1)/4}/p^2$ of valuation $-1$. In fact $(p^2-1)/4=mp+(3p-1)/4$, which has exactly one base-$p$ carry on doubling.

Put $r=(3p-1)/4$ and $D=1+kt^4$. If $4j+1<p^2$ is divisible by $p$, its quotient is $4u+3<p$ with $j=up+r$. Since $r>(p-1)/2$, there is a carry and it pays the entire denominator. In the residue field the derivative of $z$ is
$$
 H(t^4)= D^{(p-1)/2}H(w^4).
$$
The polynomial
$$
 T(t)=\frac{a}{2w}\left(D^{(p+1)/2}\sum_{j=0}^m c_jt^{4j}-1\right)
$$
has exponents $1\bmod4$, positive and at most $2p-1$. For polynomiality one can use $\sum_{j=0}^m c_j t^{4j}\equiv1/Y\bmod t^{p+1}$, while $Y^p\equiv1\bmod t^{4p}$. The exact formula for $A$ gives
$$
 T(t)H(w^4)=A(P)+\frac{a}{2w}(1-H(w^4)).
$$
Thus $(TH(w^4))'=H(t^4)$. The polynomial $T$ has no $p$-multiple exponent: the only possible positive one in its range is $p\equiv3\bmod4$. Consequently $TH(w^4)$ has the same property since every exponent of $H(w^4)$ is a multiple of $p$. Integration in characteristic $p$ now determines every coefficient of $z$ apart from
$$
 B(w)=\sum_{4u+3<p}\frac{c_{up+r}}{p(4u+3)} w^{4u+3}.
$$

Here the ordinary ratio of factorials with one carry gives exactly
$$
 \frac{c_{up+r}}p\equiv\frac{c_r}p(2u+1)c_u,\qquad
 (c_r/p)c_m=2\bmod p.                                           \tag{2}
$$
For the first identity use $c_j=(-k/4)^j(2j)!/(j!)^2$. The prime-to-$p$ part of $(vp+b)!$ modulo $p$ is $(-1)^v v!b!$ for $v<p$. The carry gives high digits $2u+1$ in the numerator and $u,u$ in the denominator, with the extra fixed minus sign already present in $c_r/p$. For the second identity use $r=p-1-m$, $2r-p=2m+1$, and $(-k/4)^{r+m}=1$ in the residue field. Wilson gives $(c_r/p)c_m=-(2m+1)!(2m)!=-(2m+1)^{-1}=2$, because $((2m+1)!)^2=1\bmod p$. The polynomial identity $(1+ks)(\sum_{j\le m}c_js^j)^2-1=(4/a)s^{m+1}\sum_{j\le m}c_js^j/(4j+1)$ from the cited comparison gives $a=-2/(kc_m)$ by its leading derivative. Thus $c_r/p=-ka\bmod p$.

For the last summation use $(2u+1)/(4u+3)=1/2-1/(2(4u+3))$ and the characteristic-zero antiderivative
$$
 \int_0^w v^2 H(v^4)\,dv=\frac{Y(w)/w-2S(w)}{k}.
$$
Its derivative follows from $S'=-H/(2w^2)$, and its numerator has zero constant and no pole at the origin. Up to exponents $<p$ in $w$, (2) then yields
$$
 B(w)=\frac{c_r}{2p}\left(w^3H(w^4)-\frac{Y(w)/w-2S(w)}{k}\right)
     =-a S(w)+\frac{a}{2w}H(w^4).
$$
Adding $TH(w^4)$ proves (1). Both scales are those of the actual differential, and the sign of the Frobenius correction uses the true $T_0$-translate. This calculation does not assert a unit in any Selmer criterion.
