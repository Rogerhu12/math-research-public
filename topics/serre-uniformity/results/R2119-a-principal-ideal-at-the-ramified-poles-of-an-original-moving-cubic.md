# A principal ideal supported at the ramified poles, and an isolated first-layer exclusion in the moving cubic family

Let $t=9u>0$ be odd and put $D_0=12u^2-1>1$. Let $F=\mathbf Q(\theta)$ with $\theta^3+t\theta^2-t=0$, and suppose all exponents $r_q=v_qD_0$ at its rational prime divisors are odd. Then $4t^2-27=27D_0$ is nonsquare. Let $E/\mathbf Q$ be non-CM with this cubic as its field of definition of a nonzero two-torsion point. Write $D=\operatorname{den}j(E)>1$ and $d_q=v_qD$, allowing the value zero also at $q\mid D_0$. Suppose $p>37,\ p\parallel u$. Denote the exponent of the $p$-primary part of $\mathrm{Cl}(F)$ by $p^c$, taking $c=0$ for the zero group.

If $p$ is an original exceptional prime, then the following statements cannot hold together:
* there is an integer $h$ such that $d_q\equiv ph r_q\bmod p^{c+1}$ for every $q\mid D_0$;
* all the other true poles satisfy $p^{c+1}\mid d_q$;
* the part of the actual denominator supported away from $D_0$ is at most $D^{2/3}$.

The exponent $c$ is unnecessary in either of these special cases:
1. If $D=D_0^e$ with $p\mid e$, the original $p$ is excluded. It suffices that some $r_q$ be prime to $p$ to deduce $p\mid e$ from the actual Tate condition. More generally this conclusion holds whenever the valuation vectors satisfy $b\,d_q=ph\,r_q$ for all $q\mid D_0$ with $b$ prime to $p$, and $D$ has no support outside $D_0$.
2. If $D_0=q^r$ has a single prime divisor with $p\nmid r$, then every nonintegral original curve of this cubic field whose only pole is $q$ has full mod-$p$ image. Its pole exponent can be as small as one multiple of $p$; no second normalizer layer, extra positive contact, class-number estimate or unit congruence in a quadratic field is required.

The pole in the single-prime case, if present, has odd exponent because the two-division sign is ramified there. When $D_0$ itself is prime, $D_0\equiv-1\bmod p$; the simple Tate residue condition at this possible rational pole therefore supplies no contradiction by itself. These implications do not assert that $12u^2-1$ assumes prime values infinitely often, or that an exceptional $E$ exists. They leave curves having additional denominator primes of arbitrary depth and unmatched ramified valuation vectors. The preceding [moving-cubic contact and class-number bounds](R2119-the-coefficient-contact-and-all-pole-depths-in-a-moving-two-division-cubic.md) give, in particular, $p\mid h_Fh_k$ at a surviving first layer. In the two special cases here the obstruction persists without any information about those two class numbers and at arbitrary $t$.

## The element with the required ramified valuations

The fixed element

$$
            V=\frac{3\theta-t}{3\theta+2t}
                 =\frac{3-4\theta^2}{3-\theta^2}\in F^\times

$$
has norm one. Indeed both numerator and denominator in the first expression have norm $-t(4t^2-27)$, by evaluating the defining cubic at $t/3$ and $-2t/3$. The second expression uses $t=\theta^3/(1-\theta^2)$.

At $q\mid D_0$, one has $q\nmid6t$. The polynomial has the simple residue root $t/3$ and the double residue root $-2t/3$. The first lifts to a linear place $\mathfrak l_q$; the quadratic factor is ramified, with place $\mathfrak r_q$, since the discriminant $t^2(4t^2-27)$ has odd valuation $r_q$. Both residue degrees are one. The numerator $3\theta-t$ is a unit at $\mathfrak r_q$, while $3\theta+2t$ is a unit at $\mathfrak l_q$. Their equal norms give, in integral ideal normalizations,

$$
      v_{\mathfrak l_q}V=r_q,\qquad v_{\mathfrak r_q}V=-r_q .

$$
At primes outside $3tD_0$ both norms are units. At $q\mid t,\ q\ne3$ one has $v_q(\theta)=v_q(t)/3$ at every place, by the one-segment Newton polygon. Both $3\theta-t$ and $3\theta+2t$ have valuation $v_q(t)/3$. At three $v_3(\theta)=v_3(t)/3\ge2/3$, so numerator and denominator of the second expression for $V$ both have valuation one. In particular no assumption on the residue class of $u$ at three is needed. Also $2\nmid3tD_0$. We have proved the equality of ordinary fractional ideals

$$
                   (V)=\prod_{q\mid D_0}
                          (\mathfrak l_q/\mathfrak r_q)^{r_q}.        \tag{1}

$$

## Comparison with the true pole and the local units

Write $w\in F^\times$ for the actual marked element of norm one and trace three, with $(w-1)^3=(J/256)w$. Suppose that $p$ were exceptional. The preceding moving-cubic theorem gives $p\equiv2\bmod3$, the original positive cubic contact and $v_pJ/3\ge1+1/3$; the mark is a local $p$-th power in the unique completion above $p$. The explicit norm-one units $1\pm\theta$ in that same theorem show that ordinary units of $F$ inject modulo $p$ into its local multiplicative group at $p$. These facts use $p\parallel u$.

Every pole order is a multiple of $p$ by Tate. At $q\mid D_0$ which is an actual pole, $d_q$ is odd: $k=\mathbf Q(\sqrt{4t^2-27})=\mathbf Q(\sqrt{J-1728})$ ramifies there and $v_q(J-1728)=-d_q$. At its three geometric labels the valuations normalized by $v(q)=1$ are $d_q,-d_q/2,-d_q/2$, by the equation for $w$ and its norm. The unique positive value belongs to the linear place: the inertia transposition permutes the quadratic pair. Equivalently the half-integral value cannot occur at the linear place. Thus

$$
            v_{\mathfrak l_q} w=d_q,\qquad
            v_{\mathfrak r_q} w=-d_q .

$$
If $q\mid D_0$ is not a pole, the mark is a unit there, and the same equation holds with $d_q=0$. Away from $D_0$ the only possible nonzero ideal valuations are above true poles; all such poles are odd primes, and their valuations are integral multiples of $p^{c+1}$ under the second hypothesis, since the possible rational valuations are $d_q$ and $-d_q/2$. At two $F$ has a unique place because $t$ is odd, so $w$ is a unit there by its norm.

It follows that $(w/V^{ph})=\mathfrak b^{p^{c+1}}$. The class of $\mathfrak b$ has $p$-power order, so $\mathfrak b^{p^c}$ is principal. Consequently $w/V^{ph}=u_0z^p$ with $z\in F^\times$ and $u_0$ an ordinary global unit. The left side is already a local $p$-th power at $p$. Injectivity of the ordinary units there gives $u_0\in F^{\times p}$ and hence $w\in F^{\times p}$.

The [original Fermat pole-mass theorem, (1)](R2119-the-denominator-mass-and-common-signs-of-the-original-fermat-phases.md) now requires strictly more than $2/3$ of $\log D$ on even-order poles unramified in the two-division field. It applies since $F$ is totally real, $p$ is a genuinely attained first layer and $w$ itself has the required global root. All poles over $D_0$ have odd order and are ramified, so the third hypothesis is impossible. One can in fact replace the mass away from $D_0$ by the smaller mass of the unramified even-order poles satisfying the two matching signs specified in the cited theorem.

In the first special case the valuation vectors match exactly, or after multiplying by $b$ prime to $p$. One may avoid the class group altogether in this case: $(w^b/V^{ph})=(1)$, this ordinary unit is a local $p$-th power, and unit injectivity makes it a global $p$-th power. Since $b$ is prime to $p$, the quotient group $F^\times/F^{\times p}$ then gives $w\in F^{\times p}$. In the latter case reduce $b^{-1}h\bmod p^c$ to an integer (take zero if $c=0$); the congruences hold at the required precision. For the second, write $d_q=pv$ as required of an actual pole and solve $hr\equiv v\bmod p^c$, possible since $p\nmid r$. There are no other true poles in either special case. This proves the claimed first-layer exclusions.

## Comparison with previous pole criteria

The [principal idèle criterion in the actual imaginary quotient field](R2119-principal-ideles-at-their-own-shallow-poles-and-all-original-quotient-fields.md) concerns generators at split Tate poles and the doubled character. The present element belongs to the actual real cubic two-division field, and its prescribed valuations lie at the linear and ramified quadratic places of that cubic. Its new use is to eliminate the ordinary class-group cost in producing a global root of this very marked element. The strict two-thirds pole-mass obstruction itself is the cited previous theorem; it is not counted as a new inequality here. No assertion of infinitely many prime values of the parameter polynomial is needed.
