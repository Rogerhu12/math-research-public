# R57.397. All inert residue classes and almost full radius after a common integer extraction

Keep the four primitive rows $a=1,3,137,219$ with $I_a$ as in R391. At any sufficiently large inert $p$, set $N=p+1$ and write
$$
 s=Nn+r,\quad 4\mid s,\quad 0\le r\le p-3,\quad
        c_r(n)=v_p\binom{Nn+r}{n}.
$$
The integer family has the following **projective** interpolation on every progression. There are a nonzero scalar $C_p(s)$ independent of $a$, fixed units $v_{a,p}$, and series $J_{r,a}$ with
$$
 \begin{split}
 I_a(s)&=C_p(s)\,v_{a,p}\,a^s J_{r,a}(n),\\
 v_p C_p(s)&=2v_p(n!)+2c_r(n),\\
 J_{r,a}&\in O[[W]],
 \qquad v_p([W^h]J_{r,a})\ge\delta h,\quad
                 \delta=1-\frac{8}{p-1}.                              \tag{1}
 \end{split}
$$
More explicitly, we mean the **closed disk $|W|_p\le p^\delta$**: the valuations of the coefficients minus $\delta h$ tend to infinity. We allow a finite ramified enlargement for the indicated radius. We do not claim that a particular donor or all projective coordinates remain units on an arbitrary nonzero residue class.

Thus every $I_a(s)$ has the common square divisor
$$
 \prod_{\substack{p\ {\rm inert}\\p>p_0}}
                p^{2v_p(\lfloor s/(p+1)\rfloor!)+2c_{s\bmod(p+1)}
                                               (\lfloor s/(p+1)\rfloor)}.
                                                                         \tag{2}
$$
Only primes $p+1\le s$ enter. Moreover (1) bounds high differences after the same scaling. For example the determinant with $l$ rows indexed by distinct nonnegative $n_i$ and columns any $l$ monomials of one total degree $b$ in the four $v_{a,p}J_{r,a}$ has valuation at least
$$
       \delta\binom l2+\sum_{i<j}v_p(n_i-n_j).                             \tag{3}
$$
This is an assertion before dividing the projective rows by their respective contents. Each evaluation is obtained from the actual integers by (1), stripping $a^s$ in its coordinate and $C_p(s)^b$ in the homogeneous evaluation.

## 1. The projected section

Use R394 notation, including the two old labels of the periods $A,C$ in that proof. On each marked curve expand the integral series in R287 as
$$
       F(B(U))/K(U)=\sum_{r'=0}^{N-1} U^{r'}Y_{r',a}(-U^N/p),
       \qquad S=-U^N/p .
$$
In particular the coefficient of $S^k$ in $Y_{r,a}$ has valuation at least $k$. Put $x=S/G(S)^N,\ L=D-NSD'+NSDE'/E$ and
$$
     K^{(r)}_{n,a}=\kappa^r(-p\kappa^N)^n H^\natural_{1+r+Nn,a}.
$$
The expansion $A F=\sum H_{1+s,a}^\natural q^s,\ q=\kappa U/G(S)$ of R286–287 gives
$$
  \sum_{n\ge0}K^{(r)}_{n,a}x^n=G(S)^r D(S)Y_{r,a}(S),\qquad
 K^{(r)}_{n,a}=[S^n]G^{Nn+r} L Y_{r,a}.
$$
The second formula uses the logarithmic Jacobian of $x$. These equalities at the origin are formal. For $r=0$ the definition of $Y$ here already includes the rescaling of R394.

Write $G=(1-S/s_0)G_0$. The rational summands for division by
$(-1/s_0)^n\binom{Nn+r}n$ are now
$$
 P_k(W)=[S^k]G_0^{NW+r} L Y_{r,a},\qquad
 f_k(W)=(-s_0)^k P_k(W)
     \frac{\prod_{i=0}^{k-1}(W-i)}{\prod_{i=1}^k(pW+r+i)}.                 \tag{4}
$$
At $W=n$ the sum is finite.

## 2. Cancellation on every sector

In the larger disk the only possible poles occur at $-m$, $m\ge1$, from $k\ge pm-r$. Up to a common nonzero factor depending only on $m,r,p$, the residue is
$$
                      \binom{k+m-1}{Nm-r-1}s_0^k P_k(-m).
$$
Indeed remove $p(W+m)$, and use factorials of $pm-r-1$ and $k-pm+r$ for the remaining denominator at that point. The indicated binomial vanishes at $0\le k<pm-r$. As in R394 (4), summing over $k$ gives up to a nonzero constant the residue at $S=s_0$ of
$$
                    x^m G^r D Y_{r,a}\,\frac{dx}{x}.
$$
All the fixed-order operations converge by the bounds below. On this neighborhood, for the $N$ inverses of $U^N=-pS$,
$$
 G^r D Y_{r,a}=\frac1N\sum_i
       (G/U_i)^r A(B(U_i))F(B(U_i)).
$$
Compute each residue in the common source coordinate $z=q(B_{\rm in})$ of R394 (6)–(7). Then $x=c z^{-N}$ and $G/U_i=\kappa/q(B_i)=c' z$, with both constants independent of $i$. The remaining branch sum is precisely $\sum_i A(B_i)F(B_i)=0$ by R394 (5)–(6). Thus the total residues vanish even in the nonzero sectors. Dropping the factor $G^r$ would not give this calculation.

## 3. Radius and normalization

Here are quantitative bounds, in the Gauss valuation $v(W)=-\delta$. Put $\epsilon=1/(p-1)$. By the exponent bounds of R287 used in R393, for $D-(1-S)$, $E-1$ there is no term below degree $p-1$ and the coefficients at $i\ge p-1$ have valuation at least $(1-\epsilon)i$. Indeed the initial loss $a'$ is at most one for the first terms and for $a'\ge2$ the lower index $(p^{2a'-1}-1)/(p+1)$ exceeds $a'(p-1)$. Inverting $E$ preserves these bounds. The tail formula for $D/(1-S/s_0)$ shows that $G_0-1$ has degree $i>0$ coefficient of valuation at least
$(1-\epsilon)\max(i,p-1)$.
In $L$ the single low positive term is $pS$ and the coefficient bound is $(1-2\epsilon)i$, since a high term may be shifted up by one by multiplication by $1-S$.

For $G_0^{NW+r}$ use the binomial index $j$. The Gauss loss is at most $j(\delta+\epsilon)\le j$, so on a product of $j$ positive-degree coefficients of $G_0-1$ it costs at most $\epsilon$ times the sum of their respective $\max(i,p-1)$. Consequently $v_{\rm G}P_k\ge(1-2\epsilon)k$. In (4) the falling numerator costs $\delta k$, the denominator $(1-\delta)\lfloor(k+r)/p\rfloor$ since $v(pW)=1-\delta<1$. For $k>0$
$$
 v_{\rm G} f_k\ \ge\ 
      6\epsilon k-8\epsilon\lfloor(k+r)/p\rfloor\ \ge\ 2\epsilon k .
$$
For the last inequality the floor is zero at $k<3$ and is at most $k/2$ otherwise. The residue at $-m$ has valuation at least
$(1-2\epsilon)k-1-\epsilon(k-1)$, since the denominator after removing $W+m$ has valuation $1+v_p((pm-r-1)!)+v_p((k-pm+r)!)$. Such a pole occurs only when $k\ge3$. Subtract all simple fractions as in R394 §3. Each subtracted fraction still has Gauss valuation at least $2\epsilon k$, for large $p$; the remaining denominators have poles only at radius $p$. Thus the corrected terms converge in Gauss norm to a series $J_{r,a}$ bounded by 1. For nonnegative integers we can reorder the subtracted sums since $v_p(n+m)\le\log_p(n+k)$ and the residues decay exponentially. Their sum is zero by §2, proving exactly
$$
        K^{(r)}_{n,a}=(-1/s_0)^n\binom{s}{n} J_{r,a}(n).
$$

By the normalization calculated in R393 (8), before specializing $s$ to a multiple of $N$, we have
$$
 H^\natural_{1+s,a}
     =b_{a,p}\,\beta_1^s\frac{\sqrt a\,\pi^s L_a[s]}{\Omega^{2s+1}},
$$
with $b_{a,p}$ a fixed unit for that curve at $p$. Indeed every remaining $s$-dependent marking phase is trivial since $4\mid s$ and $f_a/\bar f_a\in\mu_4$; the common factor is the one in R286 and R289 (3). Thus take $v_{a,p}=4a^2/b_{a,p}$ and
$$
 C_p(s)=\frac{s!}{2^{s/2}(\kappa\beta_1)^s}
                    \left(\frac1{ps_0}\right)^n \binom{s}{n}.
$$
As $s-n=pn+r$ with $0\le r<p$, $v_p((s-n)!)=n+v_p(n!)$; this proves (1) and (2).

Finally each monomial after scaling is a power series whose degree $h$ coefficient has valuation at least $\delta h$. Expand the determinant by its monomial exponents. The surviving exponent sets are distinct and sum to at least $\binom l2$; each alternating determinant of powers is divisible over $\mathbf Z$ by the Vandermonde polynomial in the nodes. The infinite sum converges by the same estimate, proving (3). No hypothesis of nonvanishing of the determinant, and no assumed upper bound on the extra content at the other primes, is included.
