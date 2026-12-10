# The actual binary sign in a third-power conductor window at the conductor-two Gross factor

**Proved.** Let $p\equiv3\bmod 8$ be an attained prime, of a non-CM rational elliptic curve in the setting of the quarter-power binary-sign theorem. Write $\delta$ for the original binary permutation sign, $\chi_{-p}$ for the quadratic character of $\mathbf Q(\sqrt{-p})$, and
$$
 \theta=\delta\chi_{-p}^{\,b_p(\delta)},\qquad d=\operatorname{cond}(\theta).
$$
Here $b_p(\delta)$ is one if $p$ divides the conductor of $\delta$ and zero otherwise. In particular $p\nmid d$. Write $b_2(\theta)$ for the dyadic indicator of that theorem. Under its hypotheses, if
$\theta(-1)=(-1)^{b_2(\theta)}$, then for every $\epsilon>0$
$$
                         d\gg_\epsilon p^{\,1/3-\epsilon}.                 \tag{1}
$$
The implied constant can be ineffective. There is no restriction here on the actual quadratic Cartan field. We use the geometric, sign and height arguments of [the quarter-power theorem](R2119-the-original-binary-sign-alone-in-a-quarter-power-window-with-no-restriction-on-the-cartan-field.md), §§1 and 4. The analytic change is a mean square over progressions in the long variable.

## 1. A smooth progression mean square

Put $\chi(x)=(x/p)$. Fix $0<\kappa<1/12$. Suppose $Q\asymp d$, $(p,Q)=1$, $1\le d\le p^{1/3-\kappa}$, and
$$
      c\sqrt p\le X\le p^{1/2+\xi}\sqrt d                                \tag{2}
$$
for a fixed $c>0$ and sufficiently small $\xi>0$ depending on $\kappa$. For a compactly supported smooth $w$ on a fixed interval of $\mathbf R$, put
$$
 V=\sum_{a\bmod Q}\left|\sum_{x\equiv a\bmod Q}\chi(x)w(x/X)\right|^2 .
$$
There is $\eta=\eta(\kappa)>0$ such that
$$
                  V\ll_{\kappa,w,c} X+p^{-\eta}X\sqrt p/Q.                \tag{3}
$$
The implied constant uses finitely many smooth seminorms of $w$.

The diagonal in $V$ is $O(X)$. In the off-diagonal write $h=kQ$, $0<|k|\ll A=X/Q$. For large $p$, $|h|\ll X<p$. Put $B=p/X$ and $w_s(t)=w(t)\overline{w(t+s)}$. Poisson summation modulo $p$ expresses each shift as
$$
  {X\over p}\sum_{n\in\mathbf Z}\widehat w_{k/A}(n/B)
             \sum_{z\bmod p}\chi(z(z+h))e_p(nz),\qquad e_p(t)=e^{2\pi i t/p}.
$$
The zero-frequency inner sum is $-1$. Its total contribution in absolute value is $O(XA/p)$. For $n\not\equiv0\bmod p$ count solutions of $v^2=z(z+h)$ using the bijection
$$
                z=h(u+u^{-1}-2)/4,\qquad v=h(u-u^{-1})/4,\quad u\ne0.
$$
The inner sum divided by $\sqrt p$ equals $K(nh)$, where
$$
 K(t)=e_p(-t/2)\mathrm{Kl}_2(t^2/16;p),\qquad
 \mathrm{Kl}_2(s;p)=p^{-1/2}\sum_{u\ne0}e_p(u+s/u).
$$
We need a saving over $AB$ in the smooth double sum of $K(Qkn)$.

The requisite bilinear estimate, including its monodromy and stratification inputs, is proved in [the split quadratic Fourier bound](R2119-a-type-i-bound-for-the-fourier-transform-of-the-split-quadratic-character.md). Its kernel agrees at every nonzero argument. We use the following slightly weakened bound for fixed even $l$. That result gives, for a set of $M$ nonzero multipliers and coefficients of absolute value at most one, a bound
$$
   \ll_{l,\varepsilon}p^\varepsilon MN
                \left({p^{1+3/(2l)}\over MN^2}\right)^{1/(2l)}
$$
for $n\in[N,2N)$, when $10p^{1/l}\le N\le p^{1/2+1/(2l)}$. Take the multipliers $Qk\bmod p$ on each sign of $0<|k|\le C A$, a set of size $M\asymp A$, with zero coefficients allowed. The negative frequencies are handled by replacing the multipliers by their negatives. We have
$$
  AB^2={p^2\over QX}\gg p^{1+3\kappa/2-\xi},\qquad
  p^{1/3+\kappa/2-\xi}\ll B\ll_c p^{1/2}.
$$
Choose $l$ large in terms of $\kappa$, then choose $\rho>0$ sufficiently small in terms of $\kappa,l$. On dyadic intervals with $Bp^{-\rho}\ll N\ll Bp^\rho$ the theorem saves a fixed power of $p$ over $MN$. Uniformly in $s$ in a bounded set, $\widehat w_s(v)$ and each of its derivatives decay more rapidly than any inverse power of $1+|v|$. The tails $n>Bp^\rho$, including nonzero multiples of $p$, therefore contribute $O(ABp^{-2\rho})$ in normalized units, by taking enough derivatives. The small frequencies $0<|n|\ll Bp^{-\rho}$ cost $O(ABp^{-\rho})$.

For completeness, in applying the unweighted theorem to the $k$-dependent smooth coefficient, write it on each dyadic interval as its endpoint value plus the integral of its $n$-derivative against initial segment indicators. The integral of the supremum over $k$ of this derivative is $O(1)$, by the uniform Fourier decay. For each integration parameter the coefficients of the $k$'s are permitted to depend on that parameter. Any initial segment is the difference of two sums up to an endpoint. Decompose each such sum backwards into intervals $[T/2^{j+1},T/2^j)$ and bound the part below $Bp^{-\rho}$ trivially. Floor and endpoint errors are $O(A\log p)$. Each application of the theorem on the remaining intervals has a fixed-power saving over its trivial size; decreasing $\rho$ below half that saving absorbs the factor $p^\rho$ at the longest interval and the logarithms. These choices give $O(ABp^{-\eta})$ for the full double sum. Its prefactor $X/\sqrt p$ gives (3), since $AB=p/Q$.

## 2. Pairing with the transverse rows

We record how the smooth estimate enters the CM average. The off-axis principal rows in §1 of the quarter-power theorem have $x$-scale $X$, $y$-length $Y\ll X/\sqrt p$, $Q=32d$, and (2), with an arbitrarily small truncation power $\xi$. The $x$-scale here is the scale of $(x^2+py^2)^{1/2}$; the support in $x$ may contain zero. An occupied row has $X\gg\sqrt p$. After separation of its smooth archimedean weight the row block is bounded by sums of the shape
$$
 {1\over X}\left|\sum_{a\bmod Q}G_a
                         \sum_{x\equiv a\bmod Q}\chi(x)w(x/X)\right|,
 \qquad
                \sum_{a\bmod Q}|G_a|^2
                  \ll_\varepsilon p^\varepsilon Q(Y+Y^2/\sqrt d).        \tag{4}
$$
The separation can be made on the fixed rectangle
$(x/X,y\sqrt p/X)$ using smooth cutoffs and a Fourier series. Its coefficients decay to every order, so the finitely many seminorms in (3) can be summed. The archimedean cutoff from the approximate functional equation has uniform derivative bounds on fixed dyadic rectangles after the scale $1/X$ has been extracted, as in the quarter-power argument.

The transverse estimate in (4) is §2 of that theorem. In particular it is uniform for bounded coefficients in $y$. Its odd local computation uses the complete sum of the quadratic character of $(a^2+py^2)(a^2+pz^2)$. At $q\mid d,\ q>2$ this is $O(\sqrt q)$ when $q\nmid(y-z)(y+z)$, and $O(q)$ in general. Dyadic conditions cost an absolute factor. The two diagonals $z=\pm y$ cost $O(QY)$. For the remaining pairs put $u=y-z,\ v=y+z$; both are nonzero of size $O(Y)$. Split every divisor of the squarefree odd conductor dividing $uv$ between coprime factors $a_1\mid u,\ a_2\mid v$. There are $O(Y^2/(a_1a_2))$ such pairs, and summing their weights $(a_1a_2)^{1/2}$ costs $d^\varepsilon Y^2$. This gives the second term in (4).

Put $Y_0=X/\sqrt p$. Then $Y+Y^2/\sqrt d\ll p^\xi Y_0$. Cauchy, (3) and (4) give
$$
 {1\over X}\left|\sum_a G_a\sum_{x\equiv a(Q)}\chi(x)w(x/X)\right|
 \ll p^{(\varepsilon+\xi)/2}
            \left((Q/\sqrt p)^{1/2}+p^{-\eta/2}\right).
$$
The saving $\eta$ in (3) can be chosen uniformly for all sufficiently small $\xi$, since $AB^2$ has the fixed margin $3\kappa/2$ before truncation. Choose $\xi,\varepsilon$ small after this choice. The off-axis average, including its logarithmically many blocks, thus saves a fixed power of $p$.

## 3. The arithmetic conclusion

Under the stated sign, the rational-axis contribution of the exact conductor-two Gross family has magnitude $\gg_\varepsilon p^{-\varepsilon}$ by the real-axis evaluation in the quarter-power theorem and Siegel's lower bound; the omitted Euler factors cost $p^{o(1)}$. The off-axis estimate proves that at least one central value in this family is nonzero whenever $d\le p^{1/3-\kappa}$ and $p$ is sufficiently large. Section 4 of the quarter-power theorem applies the rational reflection of the order-one constituent at $p\equiv3\bmod 8$. Its rank implication and height comparison exclude the attained point. Absorbing finitely many small $p$ proves (1).

### Analytic references

- É. Fouvry, E. Kowalski, P. Michel and W. Sawin, [*Bilinear forms with trace functions*](https://arxiv.org/abs/2511.09459), (2025), Theorem 1.3(1) and Remark 1.4(1), for the general method.
- N. M. Katz, [*Gauss sums, Kloosterman sums, and monodromy groups*](https://web.math.princeton.edu/~nmk/Katz-GKM.pdf), (1988), Chapter 11, geometric monodromy of the Kloosterman sheaves.
