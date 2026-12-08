# R1338 — 原比值的负有限部及正负素数幂读数

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-negative-finite-parts-and-both-prime-power-heegner-readings.md)。以下保留全部证明正文。

# A nonzero reference system at all sufficiently deep negative weights for the original Heegner quotient

Let $p>7$ be a sufficiently large inert study prime. Keep the fixed physical $B,E$ maps, original return markings and integral ratio $F$ of the [whole-disk comparison](R1296-the-canonical-and-opposite-weight-readings-of-the-original-integral-heegner-quotient.md). In the notation of the [complete first-shell integral](R1305-one-complete-first-shell-integral-for-the-original-heegner-derivative.md) put
$$
 d=p+1,\qquad L(z)=(1+\lambda z)V(z),\qquad a=-1/\lambda,\qquad Z=z/L(z)^d.
$$
Here $V(0)=1$, $V\equiv1\bmod p$, both $V,V^{-1}$ are overconvergent, and the $J_i(z)$ are the two original full, centered, tame sums divided by $pd$ on the scaled $z$ disk. In particular $J_i(0)=0$, $J_B(a)=0$ and $J_E(a)=-\alpha_{\rm old}\log_A(P_0)/p\ne0$. We use a different, finite-part negative-weight functional from the opposite Taylor coefficients at the same weights, which are zero.

For any integer $r\ge1$ define a meromorphic primitive in the *actual* $z$ disk by
$$
 D_{i,r}(0)=0,\qquad dD_{i,r}=Z^rJ_i(z)\,d\log Z,\qquad
 M_i(r)=\tfrac1d\operatorname{Res}_{z=a}\big(D_{i,r}\,d\log Z\big).
                                                                    \tag{1}
$$
Let $b$ denote the norm-one ratio defining the original arithmetic generator. Then
$$
           M_B(r)=F(b^{-dr}-1)\,M_E(r)\qquad(r\ge1).                 \tag{2}
$$
With $S_i(0)=-J_i(a)$ and $S_i'(0)$ the genuine positive first jet of the complete first-shell integral, put $\widetilde S_i(-r)=-r\binom{dr}{r}\lambda^r M_i(r)$. Along the negative powers $r=p^j$,
$$
          \widetilde S_i(-r)=S_i(0)-rS_i'(0)+O(|r|_p^2).            \tag{3}
$$
In particular the negative reference is nonzero for all sufficiently large $j$, at every such fixed $p$, with the exact valuation
$$
       v_p(M_E(p^j))=v_p\big(\alpha_{\rm old}\log_A(P_0)/p\big)-j .
                                                                    \tag{4}
$$
The true weight, the map, and the old component in (2) are the original ones. This gives a second family approaching the same derivative $F'(0)$. Cross-prime nonvanishing of that derivative is open.

## Removing the logarithmic residues and identifying the arithmetic value

Near $a$ choose any local parameter $w=Z^{-1/d}$, after splitting the leading unit. The choice differs between branches by a $d$th root of unity and does not change the following index. The full tame sum satisfies $[w^{dr}]J_i=0$ for every $r\ge1$. This is precisely the spherical opposite-weight vanishing in the whole-disk comparison: all $d$ genuine quotient isogenies of the predecessor give the same target inverse horizontal parameter in their own coordinates, and the rotated-parameter and common-parameter coefficients coincide at indices divisible by $d$. Their spherical trace has zero differential since $a_p(i)=0$. The rescaling of $w$ relative to the unscaled inverse horizontal parameter is a fixed nonzero scalar at $p$. Therefore $\operatorname{Res}_a Z^rJ_i\,d\log Z=-d[w^{dr}]J_i=0$. There is no pole at zero, since $J_i(0)=0$ and $r\ge1$, and no other pole on a slightly larger closed disk. Integrate the finitely many negative Laurent monomials at $a$, and the analytic remainder separately. The absent simple pole precludes a logarithm. Integration of the remainder overconverges on any slightly smaller radius greater than one. This proves existence and uniqueness of (1). It also shows that the reader uses two operations, first taking a primitive and then its finite part. Merely extracting the opposite Taylor coefficient before integration gives zero.

For $k=p^h>r$ let
$$
    Q_i(k,r)=\frac{[Z^{k-r}]J_i(z(Z))}{\lambda^k\binom{dk}k}.
$$
Here $z(Z)$ is the formal inverse at zero. The coefficient identity $[Z^k](../notes/Z^rJ_i)=k[Z^k]D_{i,r}$ and the [single-pole coefficient lemma](../notes/2026-12-08-the-moving-upper-band-and-all-fixed-offset-limits-of-the-six-heegner-moments.md) give
$$
                  \lim_{h\to\infty} Q_i(k,r)/k=M_i(r).             \tag{5}
$$
At each positive index $k-r$, the original whole-disk identity is the equality of the two coefficients with scalar $F(b^{d(k-r)}-1)$. There is no division by the reference here. Since $b^d$ is a principal unit, passing to the limit in (5) gives (2). The identity
$$
 \binom{d(k-r)}{k-r}\Big/\binom{dk}{k}
 =\frac{(k)_{\underline r}(pk)_{\underline{pr}}}{(dk)_{\underline{dr}}}
$$
in falling factorials shows that this binomial ratio divided by $k$ tends to $-1/(r\binom{dr}r)$. The sign follows by deleting the leading zero from each factorial, leaving the signs $(-1)^{r-1+pr-1-(dr-1)}=-1$. With
$S_i(n)=[Z^n]J_i(z(Z))/(\lambda^n\binom{dn}n)$ at positive integers this proves the finite, *iterated* limit
$$
                \lim_{h\to\infty} S_i(p^h-r)=\widetilde S_i(-r)
                      \quad\text{for every fixed }r\ge1 .           \tag{6}
$$

## Controlling the finite part at negative integers

We prove (3) from the original coefficient kernel. On a fixed radius $R>1$ slightly decreased as in the first-shell calculation, $V^t=\exp(t\log V)$ for $t\in\mathbf Z_p$. For $n\ge1$ put
$$
 B_n(t)=\lambda^{-n}[z^{n-1}](../notes/J_i'(z)V(z)^{dt}),\qquad
 c_n(t)=\frac{\prod_{s=1}^{n-1}(t-s)}{\prod_{s=1}^{n}(pt+s)} .
$$
Uniformly in $t\in\mathbf Z_p$, $B_n(t)$, its first two derivatives and its Taylor error divided by $|t-t_0|_p^2$ after linear truncation are bounded in norm by $C R^{-n}$. This follows by the exponential series in the Tate algebra, shrinking $R$ to ensure $\|\log V\|_R<p^{-1/(p-1)}$. At every positive integer $m$ the *finite* Lagrange formula is $S_i(m)=\sum_{n=1}^m B_n(m)c_n(m)$.

Fix first $r\ge1$. In a rational individual term $c_n$ the point $t_0=-r$ is regular if $n<pr$. If $n\ge pr$, remove the unique denominator $pt+pr=p(t+r)$ by considering $g_n(t)=(t+r)c_n(t)$. For $n<pr$ use $g_n=c_n$. The possible poles in *different* terms cannot be discarded individually. Define their residue and finite part by
$$
 (b_n,e_n)=
 \begin{cases}
 (0,B_n(-r)g_n(-r)),& n<pr,\\
 (B_n(-r)g_n(-r),(B_n g_n)'(-r)),&n\ge pr .
 \end{cases}                                                        \tag{7}
$$

We give the growth and exchange estimates explicitly. In $g_n(-r)$ the numerator consists of nonzero consecutive integers $-(r+1),\dots,-(r+n-1)$. The denominator consists of the consecutive integers $1-pr,\dots,n-pr$, omitting zero if present, and a factor $p$ in that case. For each $p^a$ the two counts of divisible integers differ by at most three, using the floor count on an interval and the one possible deletion. No nonzero integer in these intervals exceeds $p(n+r)+1$ in absolute value. Hence $|g_n(-r)|_p\le p(p(n+r)+1)^3$. The logarithmic derivative of $g_n$ is a sum of reciprocal nonzero factors from these intervals, with numerator multipliers $1$ or $p$; its norm is bounded by $p(n+r)+1$. These estimates and the bounds for $B_n$ give one polynomial in $n+r$ times $C R^{-n}$ for both terms of (7), with coefficients depending only on $p,R,J_i$.

Take $k=p^h>2pr+2$. For $1\le n\le k-r$, every integer $r+s$ in a numerator at $-r$ is $<k$, and every nonzero denominator integer $s-pr$ has ordinary absolute value $<k$. The products $g_n(-r+k)/g_n(-r)$ have factors $1-k/(r+s)$ and $(1+pk/(s-pr))^{-1}$. They all have norm one and their increments have norm at most $|k|_p(p(n+r)+1)$. The first-order product error is at most $|k|_p^2(p(n+r)+1)^2$. This follows from the nonarchimedean product formula for factors with increments of norm $<1$ and the geometric remainder for each inverse factor. For $n<pr$ only the constant order is needed. For $n\ge pr$, divide by $k$ after expanding $B_n g_n$ through first order. It follows that
$$
 S_i(k-r)=k^{-1}\sum_{n\ge pr}b_n+\sum_{n\ge1}e_n+O_r(|k|_p) .
                                                                    \tag{8}
$$
Extending the sums past the finite upper endpoint is legitimate: the omitted terms are bounded by $R^{-n}$ times a polynomial in $n+r$, and division by $|k|_p=p^{-h}$ is dominated by that exponential tail for $n>p^h-r$. The finite existence in (6) now forces the full sum $\sum_{n\ge pr}b_n=0$. In particular $\widetilde S_i(-r)=\sum e_n$. No exchange of a pole limit with an unbounded, unregularized series is used.

Finally take $r=p^j$. For $1\le n<r$ the numerator and denominator integers $s$ in the comparisons at $0$ all satisfy $v_p(s)<j$. The exact expression
$$
 \frac{c_n(-r)}{c_n(0)}=
  \frac{\prod_{s=1}^{n-1}(1+r/s)}{\prod_{s=1}^{n}(1-pr/s)},
 \qquad c_n(0)=(-1)^{n-1}/n
$$
shows that $c_n(-r)=c_n(0)-r c_n'(0)+O(|r|_p^2(n+1)^3)$. The first derivative is the same one as in the positive first-shell comparison. Multiplying by the Taylor expansion of $B_n$ gives a uniform $C R^{-n}(n+1)^3 |r|_p^2$ error, increasing the constant if necessary. For $n\ge r$, use (7) and the count bound already proved: now $n+r\le2n$, so the entire negative finite-part tail is bounded by $R^{-n}$ times a fixed polynomial in $n$ and its sum is $o(|r|_p^2)$. This includes the exceptional terms $n\ge pr$ with their derivative. The tails of the positive constant and linear coefficient series obey the same bound. Summation proves (3). Since $\binom{dp^j}{p^j}\equiv1\bmod p$, (4) follows. This argument first fixes $r$ and sends $h$ to infinity, then sends $j$ to infinity with $r=p^j$. It neither asserts a common analytic weight disk across the denominator poles nor extends the vanishing of a single opposite Taylor coefficient to these finite-part integrals.

For a sufficiently deep $r=p^j$ the measured ratio is therefore exactly $F(b^{-dr}-1)$ and
$$
 \lim_{j\to\infty}
 \frac{M_B(p^j)}{(b^{-dp^j}-1)M_E(p^j)}=F'(0).
$$
If the usual primary group is infinite, the numerator in (2) has at least the additional $2(v_p(b^d-1)+j)$ digits relative to the denominator. Conversely violation of this necessary bound for an admissible $p$ is a genuine finiteness test there. The argument supplies a nonzero reference throughout the eventual negative sequence, without proving the required violation for infinitely many different primes.

## Nonzero genuine opposite Taylor coefficients at the complementary prime-power weights

There is another negative sequence for which the ordinary opposite Taylor coefficient itself gives the arithmetic value. Take $q=p^j$ and $r=q/d\notin\mathbf Z$. Choose a $d$th root of $a$ with the same branch as $w=Z^{-1/d}=(1+\lambda z)V(z)/z^{1/d}$ near $z=a$. Define $a^{-q/d}=(a^{1/d})^{-q}$. For these indices write
$$
 T_i(-q/d)=\frac{(-1)^{q-1}a^{-q/d}}{\binom{q/d}{q}}\,
                              [w^q]J_i(z(w)).
                                                                    \tag{9}
$$
Changing the $d$th root multiplies the two factors by reciprocal roots of unity. This coefficient is a common scalar times the order-$q$ coefficient of the actual centered first-shell trace in the original opposite horizontal parameter. Subtracting the value at the endpoint does not affect it for $q>0$. One has
$$
  T_B(-q/d)=F(b^{-q}-1)\,T_E(-q/d),\qquad
  T_i(-q/d)=S_i(0)-(q/d)S_i'(0)+O(|q|_p^2)\quad(j\to\infty).
                                                                    \tag{10}
$$
In particular the actual opposite Taylor reference in parameter $w$ satisfies
$$
           v_p([w^{p^j}]J_E)=v_p(\alpha_{\rm old}\log_A(P_0)/p)
                     \quad\text{for all sufficiently large }j.      \tag{11}
$$
Unlike the zero spherical coefficients, these prime-power coefficients have tame index $p^j\equiv(-1)^j\bmod(p+1)$. Both parities give eventual nonzero coefficients.

To prove this, fix $q$ and take $h>j$ tending to infinity with $h\equiv j\bmod2$. Then $m=(p^h-q)/d$ is a positive integer and tends to $-q/d$ $p$-adically. At the latter weight $c_n(-q/d)$ has no pole for any $n$, since $d\nmid pq$. Furthermore for $n\le m$ its absolute value equals that of $c_n(m)$. In a numerator the difference term $m-s=(p^h-q-ds)/d$ has the same valuation as $-(q+ds)/d$ since $0<q+ds<p^h$ for $s<n$. In a denominator $pm+s=(p^{h+1}+ds-pq)/d$ has the same valuation as $(ds-pq)/d$ since the latter numerator is nonzero and $|ds-pq|<p^{h+1}$ in ordinary absolute value. For either arithmetic progression $q+ds$ or $ds-pq$, a consecutive block of $n$ indices meets a given residue class modulo $p^b$ with count differing from $n/p^b$ by at most one, because $p\nmid d$. Each nonzero progression value has ordinary absolute value $\le d n+p q+1$. Hence $|c_n(-q/d)|_p$ is bounded by a polynomial in $n+q$, independent of $j,h$ at fixed $p$. The common exponential bounds for $B_n$ now justify termwise passage through the expanding finite sum. It gives
$$
       \lim_{h\to\infty} S_i((p^h-q)/d)=\sum_{n\ge1}B_n(-r)c_n(-r).
\tag{12}
$$
Since $m\to-r$, the original positive coefficient identity already gives the first equality of (10) for the two limits.

For the exact evaluation use rising factorials to obtain
$$
 c_n(-r)=(-1)^{n-1}\frac{(1+r)_{n-1}}{(1+r-q)_n}
       =(-1)^{n-1}\frac{(r+n-q+1)_{q-1}}{(1+r-q)_q}.
$$
The denominator is nonzero because $r$ is not an integer. With $\theta=z\partial_z$ this turns the series in (12) into
$$
   \frac{\lambda^{-1}}{(1+r-q)_q}
   \left[(\theta+r)_{\underline{q-1}}\,(J_i' V^{-q})\right]_{z=a}.
$$
Overconvergence permits the indicated finite differential operator. Inverting
$w=\lambda(z-a)V(z)/z^{1/d}$ at $a$ gives by Lagrange
$$
 [w^q]J_i(z(w))
    =\frac{\lambda^{-q}}q[t^{q-1}]
          (a+t)^r (J_i'V^{-q})(a+t)
    =\frac{\lambda^{-q}a^{r-q+1}}{q!}
          \left[(\theta+r)_{\underline{q-1}}(J_i' V^{-q})\right]_{a}.
$$
Together with $a\lambda=-1$ and $(1+r-q)_q=q!\binom rq$ this proves (9). In particular the relative phase and the entire $p$-adic size of the factorials are explicit before passing to a ratio.

Finally for $n<q=p^j$, all nonzero integers $s$ in the products for $c_n$ have $v_p(s)<j=v_p(r)$. The same product expansion as in the proof of (3) gives the constant and first-order terms of $B_n(-r)c_n(-r)$ with error bounded by $C R^{-n}(n+1)^3|r|_p^2$. For $n\ge q$ the count estimate in (12) is polynomial in $n$ independently of $j$, so the whole tail and the positive jet tails are $o(|q|_p^2)$. This proves the second equality in (10). The generalized binomial $\binom{p^j/d}{p^j}$ reduces to $1$ modulo $p$: approximate its upper argument by nonnegative integers in $\mathbf Z_p$ and apply Lucas to their $j$th digit, which equals the first base-$p$ digit of $1/d$, namely one. Equation (11) follows. The first-shell integral, the meromorphic finite parts in (1), and these nonzero opposite Taylor references use the same original ratio. None of the three reference nonvanishing statements asserts a nonzero derivative for infinitely many study primes.

## The positive member of the fixed-angle pair

The same prime powers $q=p^j$ give a positive reading on the cover $z=y^d$ using the *same* first-shell root $y=a^{1/d}$ and $w=Z^{-1/d}=L(y^d)/y$. In addition to the genuine opposite Taylor coefficient, the original arithmetic ratio now has the following genuine endpoint integrals:
$$
  T_i(q/d)=-a^{q/d}\binom{q-q/d}{q}\,
            \operatorname{FP}\int_0^a w^q\,dJ_i,\qquad
  T_B(q/d)=F(b^q-1)T_E(q/d).                                        \tag{12a}
$$
The integral is taken in $y$ from $0$ to the indicated root. The finite part is the unique meromorphic primitive near $0$ with zero constant term, evaluated at the upper endpoint. Globally on this scaled disk, $J_i(y^d)$ and $L(y^d)$ overconverge. The only possible finite pole of $w^q\,dJ_i$ is at $y=0$. Its residue vanishes because all exponents in that differential are $-q-1\bmod d$ and $d\nmid q$. Its primitive can therefore be given by integrating its Laurent polynomial principal part and its overconvergent regular part with that normalization. Terms with a positive $y$ exponent have their ordinary analytic primitive. No choice of logarithm is involved.

To verify (12a) put $r=q/d$ as in (9) and $x=z/a$. The exact quotient is
$$
 c_n(r)=(-1)^{n-1}\frac{(1-r)_q}{(n-r)_{q+1}},\qquad
 \frac{q!}{(n-r)_{q+1}}=\sum_{j'=0}^q\frac{(-1)^{j'}\binom q{j'}}{n-r+j'} .
$$
The second identity follows by partial fractions and holds in characteristic zero, since none of the denominators vanish. The right side is the value at $1$ of the zero-constant primitive of $x^{n-r-1}(1-x)^q dx$, defined on $x^{1/d}$ even when negative powers occur. Summing the convergent fixed-$q$ series yields
$$
 \sum_{n\ge1} B_n(r)c_n(r)
 =\lambda^{-1}\binom{q-r}{q}\operatorname{FP}
       \int_0^1 x^{-r}(1-x)^q(J_i'V^q)(ax)\,dx.
$$
In this display $V^q$ is kept in the integrand; the factor $(1-x)^q V(ax)^q=L(ax)^q$ and $a\lambda=-1$ give exactly the value on the right of (12a). Termwise integration is valid because the possible denominators $dn-q+dj'$ are nonzero integers of size at most $C_{p,q}(n+1)$ and the coefficients decay exponentially.

Now take $h$ of opposite parity to $j$ and $m=(p^h+q)/d$, which is a positive integer. For $h$ sufficiently large, at each $n\le m$ the comparisons of $c_n(m)$ with $c_n(r)$ have numerators $q-ds\ne0$ of absolute value $<p^h$ for $s<n$, and denominators $pq+ds<p^{h+1}$ for $s\le n$. This gives equality of their norms. The arithmetic-progression count proof in (12) works with the signs changed and yields the same polynomial bound in $n+q$. Hence $\lim_{h\to\infty}S_i((p^h+q)/d)=T_i(q/d)$, with the full arithmetic comparison in (12a). Sending $j$ to infinity gives
$$
                  T_i(q/d)=S_i(0)+(q/d) S_i'(0)+O(|q|_p^2) .       \tag{13}
$$
For $n<q$ the factors again have $v_p(s)<j$ and the uniform first-order error is unchanged. The $n\ge q$ tail is exponentially small by the same count. Finally
$\binom{q-q/d}q=(p/d)\binom{qp/d-1}{q-1}$ has valuation one, as the remaining lower $j$ digits are all $p-1$ in both binomial arguments. Thus along these positive powers the *unscaled* reference integrals have eventually the exact valuation $v_p(\alpha_{\rm old}\log_A(P_0)/p)-1$.

These two integral and coefficient constructions yield the symmetric reading
$$
       \frac d{2q}\big(T_i(q/d)-T_i(-q/d)\big)\longrightarrow S_i'(0)
                                     \quad (q=p^j,\ j\to\infty).     \tag{14}
$$
For $i=B$ this is the original numerator jet whose comparison with $\alpha_{\rm old}\log_A(P_0)/p$ gives $d\log_p(b)F'(0)$. Its positive and negative terms are calculated on the two true angular prescriptions at the same study prime. The integral in (12a) depends on the marked Hecke deformation; the fact that the opposite Taylor reference and the positive integration reference are both eventually nonzero does not bound the valuation of their corresponding original numerators across primes.
