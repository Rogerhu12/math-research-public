# R11 — Gaussian divisor sums for the complete original 219 product

**状态：已证明，中间结果。** 对原坐标给出完整恒等式及有限反例；无界研究素数上的非消失尚未证明。

Use the full [R3 auxiliary family](R3-the-four-colours-and-original-219-brandt-product.md) with $Q=1\bmod8$, outside the fixed finite exceptions, and put $T=(97^3/(5\cdot7\cdot17^2\cdot109))^8$. For positive odd $b<\sqrt{219}\,Q$ with $Q\nmid b$ set $m_b=(219Q^2-b^2)/2$. Let $\chi_8=(2/\cdot)$, $\chi_{-4}=(-4/\cdot)$ on odd positive integers. For an odd integral ideal $\mathfrak a\subset\mathbf Z[i]$ let $u+iv$ be its unique generator with $u$ odd, $v$ even, $u+v=1\bmod4$. Define
$$
 \epsilon(\mathfrak a)=(-1)^{(u+v-1)/4},\qquad
 A(m)=\sum_{d\mid m}\chi_{-4}(d),\qquad
 D(m)=\sum_{N\mathfrak a=m}\epsilon(\mathfrak a).
$$
Then the original complete quantity of R3 satisfies the exact identity
$$
 \boxed{\quad \mathcal B_Q =
       T\,\prod_{\substack{0<b<\sqrt{219}\,Q\\ b\ \mathrm{odd},\,Q\nmid b}}
               b^{\,E_b}\pmod Q,\qquad
 E_b=-4\chi_8(b)A(m_b)-4(1-\chi_8(b))D(m_b).\quad}                 \tag{1}
$$
There is no square or undetermined sign in (1). The character $\epsilon$ is a quadratic multiplicative character of odd Gaussian ideals of modulus dividing 8. Indeed products of primary generators stay primary, and the real-plus-imaginary coordinate of a product is $(u+v)(u'+v')-2vv'\equiv(u+v)(u'+v')\bmod8$. This explains why computation of the exponents only needs a single fixed finite character in addition to an ordinary Dirichlet divisor sum.

## A single coordinate with the two exceptional rows included

Let $\beta$ be a normalized R3 norm-$Q$ quaternion and $J=A i+B j+C k$ one of the 48 R3 orientations. Put $J'=\bar\beta J\beta=A'i+B'j+C'k$, an integral quaternion of squared norm $219Q^2$. Over the chosen split residue of the quaternion algebra, write $\beta=u v$ and $\bar\beta=w x$ as rank-one column-row products. The row $x$ is $x_\beta$ and $x u=0$. As $u$ is proportional to $(-x_2,x_1)^\top$, $xJu$ is a fixed nonzero scalar times $F_J(x_\beta)$. In particular it is nonzero by R3 inertness. Thus
$$
                    J'\bmod Q=w(xJu)v
$$
is primitive at $Q$, with image and kernel both equal to $\ker\beta$. Conversely, from any primitive-at-$Q$ integral pure quaternion $J'$ with this norm, the unique normalized $\beta$ with this given column kernel can be recovered. Existence and uniqueness on column kernels follow by adjugating the row parametrization of R3 (adjugation preserves the normalization). Then $J=\beta J'\bar\beta/Q^2$ is integral. At $Q$ take source and target Smith bases of $\beta=\operatorname{diag}(Q,1)$; in the source basis $J'=\left(\begin{smallmatrix}a&b_0\\c&-a\end{smallmatrix}\right)$, with $a,c\in Q\mathbf Z_Q$ and $b_0$ a unit. Its square gives $Q^2\mid c$, so the recovery matrix $\left(\begin{smallmatrix}a/Q&b_0\\c/Q^2&-a/Q\end{smallmatrix}\right)$ in the target basis is integral. Other primes follow directly from the expression. This proves a bijection on oriented marks. The dyadic transported colour of $J'/Q=\beta^{-1}J\beta$ is $c(J)+h(\beta)$, by R3. Modulo eight it is just the residue of $J'$.

Colour zero is **equivalent** to all three coordinates being $\pm3\bmod8$ here. In the R3 congruence at the identity argument one must match $(-1,3A,3B,3C)$ with a doubled Hurwitz unit modulo $8O_2$. The real coordinate forces a half-integer unit of real part $-1/2$; the congruence then reduces to coordinatewise equality modulo eight, giving the necessity. The half-integer unit with the required three independent signs gives the converse. The same test applies to $J'/Q$. Thus the exponent $4\mathbf1_{c(J)=h(\beta)}-1$ is a function of the congruence classes of the recovered mark $J'$ alone.

Read just its coordinate $B'$. It is proportional to the trace pairing of $J'$ with left $j$: $\operatorname{tr}(J'j)=-2B'$. The factorization above gives $B'$ modulo $Q$ as a fixed scalar depending on $\beta$, times $F_J(x_\beta)$. This scalar vanishes exactly if $v j w=0$, equivalently $j$ preserves $\ker\beta=\langle w\rangle$. There are two such lines, the two distinct eigenspaces of $j$. The corresponding actual generators are $a_0\pm b_0 j$, where $a_0^2+b_0^2=Q$, $a_0=1\bmod4$, $b_0>0$ even. In fact $4\mid b_0$ since $Q=1\bmod8$. Both thus have old label $h=0$, and their left rows are the two eigenrows $(1,\pm i)$. Their actual product is $R_0(1,i)R_0(1,-i)$. Since $F_J(1,i)F_J(1,-i)=-4(219-B^2)$, and the 48 exponents sum to zero, this equals $\prod_{J}(219-B^2)^{4\mathbf1_{c(J)=0}-1}$. The five positive integers $50,98,170,194,218$ occur with total exponents $4,-4,-16,24,-8$, respectively, by the 48 integer triples. This gives exactly $T$ in (1).

For every other $\beta$, $Q\nmid B'$ for all its marks and its scalar cancels in the product because the exponents at this $\beta$ sum to zero. Conversely every integral triple with squared sum $219Q^2$ and $Q\nmid B'$ is primitive at $Q$. We may orient each such mark by $B'>0$ without changing the complete product. To check the sign, all the exponents are odd. Under $\beta\mapsto i\beta i^{-1}$ and $J\mapsto iJi^{-1}$, the original $A>0$ orientation is preserved and $B'$ changes sign. Each paired orbit of generators therefore contributes 48 sign changes in total. The two omitted $j$-axis generators form one paired orbit. At a fixed generator $\beta=a_0+b_0i$, the involution $J\mapsto iJi^{-1}$ pairs the 48 marks and gives 24 sign changes. These counts are even. This proves the claimed exact sign.

## The two Gaussian coefficients

Fix its positive coordinate $B'=b$. The remaining signed coordinates obey $A'^2+C'^2=219Q^2-b^2=2m_b$; they are odd. Each such representation corresponds to an odd Gaussian ideal of norm $m_b$ and one of four unit multiples of $(1+i)(u+iv)$, whose coordinates before this unit are $u-v,u+v$. There are $A(m_b)$ ideals by the elementary sum-of-two-squares factorization of Gaussian ideals.

When $b^2=1\bmod16$, colour zero is impossible and each weight is $-1$. This gives $-4A(m_b)$. When $b^2=9\bmod16$, one has $m_b=1\bmod8$, hence $4\mid v$ and $u=1\bmod4$. The two coordinates $u-v,u+v$ agree modulo eight. The weight is 3 if $u+v=5\bmod8$ and $-1$ if $u+v=1\bmod8$. Unit multiplication does not change this test involving $\pm3$ on both coordinates. Thus the weight on each of the four associates is $1-2\epsilon(\mathfrak a)$, giving $4A(m_b)-8D(m_b)$. Combining the alternatives proves (1).


**A single coefficient.** For odd $b$, $Q=1\bmod8$ gives $m_b=5\bmod8$ when $b^2=1\bmod16$ and $m_b=1\bmod8$ when $b^2=9\bmod16$. Thus $\chi_8(b)=-\chi_8(m_b)$. On conjugate Gaussian ideals of norm $m$ we have $\epsilon(\overline{\mathfrak a})=\epsilon((m))\epsilon(\mathfrak a)=\chi_8(m)\epsilon(\mathfrak a)$. Summing shows $D(m)=\chi_8(m)D(m)$, including cancellation of the whole coefficient when the sign is negative. In particular (1) is exactly
$$
          E_b=4\big(\chi_8(m_b)A(m_b)-2D(m_b)\big).
$$
The coefficients $D$ are multiplicative. For an odd rational prime $l$ the full rule for its prime powers is

| $l$ | $D(l^k)$ |
|---|---|
| $l=1\bmod8$ | $(k+1)\epsilon(\varpi)^k$ for either Gaussian prime over $l$ |
| $l=5\bmod8$ | 1 for even $k$, zero for odd $k$ |
| $l=3\bmod4$ | $\chi_8(l)^{k/2}$ for even $k$, zero for odd $k$ |

For the split rows use $\epsilon(\varpi)\epsilon(\bar\varpi)=\epsilon((l))=\chi_8(l)$ on a positive rational odd integer. For an inert prime the Gaussian prime has norm $l^2$. This gives the table, without an appeal to a reciprocity law for quartic symbols.

## Trace-zero ray checks

Even the additional ray restriction $p\mid a_Q(E_1)$, corresponding to the allowed $z=\pm i\bmod p$, need not make the product in (1) without $T$ into a $p$th power. Here are actual old Brandt products, also directly reproducible by the R3 quaternion-and-48-forms code.

| $p$ | $Q$ and sum of two squares | $T\bmod Q$ | product without $T$ | $\mathcal B_Q$ | power-residue values $T^{(Q-1)/p}$, product without $T$ to that power, $\mathcal B_Q^{(Q-1)/p}$ |
|---:|---|---:|---:|---:|---|
| 13 | $313=13^2+12^2$ | 78 | 214 | 103 | $294,1,294$ |
| 17 | $2857=51^2+16^2$ | 544 | 2688 | 2345 | $1604,1,1604$ |
| 61 | $7321=61^2+60^2$ | 4279 | 5661 | 5551 | $6751,6743,15$ |
| 29 | $8353=87^2+28^2$ | 5213 | 1176 | 7739 | $7065,2587,791$ |
| 13 | $20593=143^2+12^2$ | 13220 | 4043 | 9625 | $14642,9251,12981$ |

All five $Q$ are $1\bmod24$ and satisfy $(73/Q)=-1$. In the last row use $i\mapsto1728\bmod20593$; the true four row counts are $4934,5220,5220,5220$. The first and last rows even have the same $p=13$, with different behavior of the product without $T$. The formulas identify a single explicit varying multiplicative quantity. No horizontal nonvanishing conclusion for unbounded study primes follows from these finite evaluations.

To reproduce the power-residue columns directly from the original quaternion expression, append the following to the Python block defining `product_at` in [R3, §5](R3-the-four-colours-and-original-219-brandt-product.md). Each square root of $-1$ is supplied.

```python
for p, q, s in [(13, 313, 25), (17, 2857, 896), (61, 7321, 121),
                (29, 8353, 2688), (13, 20593, 1728)]:
    counts, original = product_at(q, s)
    seed = pow(pow(97, 3, q) * pow(5 * 7 * 17**2 * 109, -1, q), 8, q)
    remaining = original * pow(seed, -1, q) % q
    print(q, counts, seed, remaining, original,
          [pow(x, (q - 1) // p, q) for x in (seed, remaining, original)])
```
