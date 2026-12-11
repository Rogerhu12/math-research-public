# Odd valuations at every translated quadratic throughout an interval at a fixed rotation field

Let $E/\mathbf Q$ be non-CM with integral invariant $J$, $p>37$ an actual nonsplit-normalizer prime and $K$ its rotation field. Write
$$
 H=\log|J|,\qquad D_K=|\Delta_K|,\qquad e=\begin{cases}0 &p\equiv1\bmod4,\\1&p\equiv3\bmod4.\end{cases}
$$
For nonzero $w\in\mathbf Q$ put $R_2(w)=\prod_{q:\,v_q w\ \mathrm{odd}}q$, including all rational primes. Throughout fix a nonconstant $P\in\mathbf Q[X]$ of degree $l$ and take **any** integer $z$ with $J=P(z)$. In particular one can always take $z=J$.

**Theorem.** There is a constant $C_P$ such that if $p>C_P$ and $H\ge C_P p\log p$, the following holds simultaneously for every $t\in\mathbf Q$ and $r\in\mathbf Q^\times$ with
$$
  |t|\le |z|e^{-H/p},\qquad B=1+\log\operatorname{den}(t)+h(r)\le\sqrt p .
$$
Here $h$ is the absolute logarithmic height and the denominator is positive. Put $w=(z-t)^2-r$. The field $F=\mathbf Q(\sqrt w)$ is real quadratic and, with $R$ the ordinary regulator and
$$
  L_p=\begin{cases}
       \mathbf Q(\sqrt p)&e=0,\\
       \mathbf Q(\sqrt{-p\Delta_K})&e=1,
       \end{cases}
$$
one has
$$
 H\ll_P pR(L_p)\, B R(F)\log p\log(p(2+H)).                       \tag{1}
$$
In particular
$$
 R_2(w)D_K^{1+e}\gg_P\frac{p}{B^2(\log p)^8\log^4(2D_K)}.          \tag{2}
$$
At any fixed $K$ the height assumption is automatic for large $p$. Thus for each fixed nonzero $r$, the bound $R_2(w)\gg_{P,K,r} p/(\log p)^8$ holds at **every integer center** $t$ in the displayed interval. There is no factor of $\log(2+|t|)$ in this bound. The interval contains all integers up to $|z|^{1-\epsilon}$ in absolute value for every fixed $\epsilon>0$ and all sufficiently large $p$.

One consequence at any fixed binary sign $[J-1728]=[d]$ is the individual estimate
$$
             R_2(J-a)\gg_d\frac{p}{(1+h(a))^2(\log p)^8}            \tag{3}
$$
for every $a\in\mathbf Q\setminus\{1728\}$ with $h(a)\le \sqrt p/2$ and all sufficiently large $p$. Another consequence on the index-three family $J=6912c^3(1-c^3)$ of [the binary unit theorem](R2119-at-most-four-as-the-exponent-of-an-integral-binary-unit-at-large-height.md) is
$$
   R_2(c(c-1))\gg p/(\log p)^8,\qquad
   \prod_{\substack{q\equiv1\bmod3\\ v_q(c^2+c+1)\ \mathrm{odd}}}q
                           \gg p/(\log p)^8 .                       \tag{4}
$$
In (4) $K$ need not be specified.

## 1. A rank-two lattice for the translating parameter

Write $A$ for the leading coefficient of $P$. In the size range of the theorem $\log|z|=H/l+O_P(1)$. Thus $u=|z-t|\asymp |z|$ and $|r|\le e^B$ gives $w>0$. If $w$ were a rational square, $\operatorname{den}(\sqrt w)$ would be at most $\operatorname{den}(t)^2\operatorname{den}(r)$. Consequently the nonzero rational number $u-\sqrt w$ would have absolute value at least $e^{-4B}$. But it has absolute value $|r|/(u+\sqrt w)\ll e^B/|z|$, a contradiction. Hence $F$ is genuinely quadratic.

Take the real embedding with $\sqrt w>0$. Put
$$
            \gamma=(u+\sqrt w)/2,\qquad N_{F/\mathbf Q}\gamma=r/4.
$$
Then
$$
        H=l\log\gamma+\log|A|+O_P(e^{-H/p}).                       \tag{5}
$$
Indeed $u=|z|(1+O(e^{-H/p}))$, $\gamma=u(1+O(|r|/u^2))$, and $P(z)/(Az^l)=1+O_P(1/|z|)$. The last two errors are both $O_P(e^{-H/p})$ by the size range.

Write $\epsilon>1$ for the real fundamental unit of $F$ in this embedding. For any integers $i,j$ set
$$
        v(i,j)=(i\log\gamma+jR(F),\,Bi),\qquad \alpha=\gamma^i\epsilon^j.
$$
The lattice of these vectors has covolume $B R(F)$. Their Euclidean lengths satisfy
$$
                         h(\alpha)\ll \|v(i,j)\| .                  \tag{6}
$$
For the finite-place contribution, $2\operatorname{den}(t)\operatorname{den}(r)\gamma$ is integral by the defining formula. The same multiple of its conjugate is integral, so multiplying additionally by $|\operatorname{num}(r)|$ clears the denominators of $\gamma^{-1}$ as well, by the norm formula. The finite contribution to the height is therefore $O(B|i|)$ independently of the size of the numerator of $t$. The two archimedean logarithms are the first coordinate and $i\log|r/4|$ minus that coordinate. This proves (6).

Choose a shortest nonzero vector $v_1$, which is primitive, complete it to a basis and adjust the second vector $v_2$ by a multiple of $v_1$ so its projection on the first has length at most $\|v_1\|/2$. Thus the sine of the angle is at least $\sqrt3/2$ and
$$
             \|v_1\|\|v_2\|\ll B R(F).
$$
Both lengths are absolutely bounded below, since $B\ge1$ and real quadratic regulators have a positive absolute lower bound. Express $v(1,0)$ in this basis. By the angle and length bounds its coefficients $b_i$ are $O_P(H)$ in absolute value. The corresponding positive real algebraic numbers $\alpha_i$ from (6) therefore satisfy
$$
 \gamma=\alpha_1^{b_1}\alpha_2^{b_2},\qquad
     \prod_{i=1}^2\max(1,h(\alpha_i))\ll B R(F).                   \tag{7}
$$
No class number is required, even when $\gamma$ is a nonunit.

## 2. Comparison at the actual prime

By §1 of [the square exclusion](R2119-a-square-of-the-binary-unit-is-impossible-at-fixed-negative-binary-sign.md), which only uses integrality and the actual normalizer at $p$ in that section,
$$
   \big|mR(L_p)-(p^2-1)H+12p\log p\big|\ll p^3e^{-H/p}
$$
for an integer $m\ll p^2(1+H)$ in absolute value. Replacing $H$ on the left by $l\log\gamma+\log|A|$ costs $O_P(p^2 e^{-H/p})$. The resulting linear form is nonzero. Otherwise exponentiation would give
$$
          (|A|\gamma^l)^{p^2-1}=\epsilon_{L_p}^m p^{12p},
$$
where $\epsilon_{L_p}$ is a fundamental unit. A valuation over $p$ normalized by $v(p)=1$ gives $v(|A|\gamma^l)=12p/(p^2-1)$, impossible since the left side belongs to $\tfrac12\mathbf Z$.

Apply the Baker–Wüstholz lower bound as in §2 of the same result, expanding $\log\gamma$ by (7). The field degree is at most four, there are at most five logarithms, and all coefficients have absolute value $O_P(p^2(1+H))$. The modified height product is $O_P(R(L_p) B R(F)\log p)$ by (7), since $|A|$ is fixed. A base equal to one may be omitted. Comparing with the upper error proves (1).

## 3. Odd valuations and applications

To prove (2) we may take $R_2(w),D_K\le p$, since otherwise it already holds. The discriminants of $F,L_p$ are bounded by $4R_2(w),4pD_K^e$ respectively. The real quadratic class number formula gives
$$
            R(F)\ll\sqrt{R_2(w)}\log p,\qquad
            R(L_p)\ll\sqrt{pD_K^e}\log p .
$$
Using (1) and $B\le\sqrt p$ first gives $H\ll_P p^5$, by monotonicity of $H/\log(p(2+H))$ for large $H$. Hence
$$
             H\ll_P p^{3/2} B\sqrt{R_2(w)D_K^e}\,(\log p)^4.
$$
The period bound in [R2065, (2)](R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md) gives $1+H\gg p^2/(\sqrt{D_K}\log^2(2D_K))$. This proves (2) and the height assertion at fixed $K$.

For (3), choose the signed squarefree representative $d$, so $J=1728+d z^2$ with $z\in\mathbf Z$. By the ramification observation of §3 of the square exclusion, $D_K\ll |d|$ also for positive $d$, since its proof uses only the binary permutation sign at ramification primes greater than three. Take $P(Z)=1728+dZ^2$, $t=0$, $r=(a-1728)/d$. Thus $B\ll_d 1+h(a)$ and $B\le\sqrt p$ for $p$ sufficiently large, by $h(r)\le h(a)+O_d(1)$. Since $J-a=d w$, (2) gives (3).

On the index-three family of (4), $J-1728=-1728(2c^3-1)^2$ has fixed sign class, so $D_K$ is absolutely bounded. Take $z=c$ and use the two polynomials $(c-1/2)^2-1/4$ and $(c+1/2)^2+3/4$ in (2). A prime other than three dividing $c^2+c+1$ gives a primitive cube root of unity in its prime field, hence is one modulo three. Removing three costs at most a factor of three, proving (4).
