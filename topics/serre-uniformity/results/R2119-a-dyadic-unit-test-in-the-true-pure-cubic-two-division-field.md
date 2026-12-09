# A dyadic unit test and a Fermat point in the true pure cubic two-division field at the same coefficient prime

**覆盖校准（旧界，不计新增大素数消费者）：** 本文限定的实际二分域 $F=\mathbf Q(\sqrt[3]p)$，对全部原 Cartan 商及全部有理分母，已由 R2087、R1318、R1947/R2065 给绝对异常素数上界。本文必要条件仍成立，但这整个分支不是待关闭的无界 $p$ 余支；[完整前提核对及接续纠正](../notes/2026-12-09-the-prime-only-pure-cubic-field-is-an-already-bounded-branch.md)。

Let $E/\mathbf Q$ be non-CM, write $J=j(E)$, and let $p>37$ have attained nonsplit Cartan-normalizer level $p^a$, $a\geq1$. Assume that the actual cubic field of a nonzero two-torsion abscissa, with its real embedding, is

$$
             F=\mathbf Q(\theta),\qquad \theta=\sqrt[3]{p}.

$$
Put $L=F(\zeta_3)$. The statement applies to all sufficiently large $p$, with an effective absolute threshold, and to any $p>37$ for which $p\nmid h_F$. It allows arbitrary negative valuations of $J$ at its true poles. All tests below use the same possible exceptional prime as the defining radicand. The rotation field is unrestricted.

**The field data.** At 2 let $\mathfrak d_1,\mathfrak d_2$ have respective residue degrees 1 and 2. At the unique place above $p$ write $F_p=\mathbf Q_p(\theta)$. Set $h=h_F$. Choose a norm-one fundamental unit $\epsilon>1$ in the real embedding and a generator of norm one

$$
               (\kappa)=(\mathfrak d_1^2/\mathfrak d_2)^h.

$$
In the trace-zero lattice $\Lambda=\mathbf Z_p\theta\oplus\mathbf Z_p\theta^2$ put $U=\log_p\epsilon,\ V=\log_p\kappa$, where the logarithm kills prime-to-$p$ roots of unity. Let $\delta=\max\{e:U\in p^e\Lambda\}$; this is finite. Write $u=p^{-\delta}U$ and choose any primitive integral linear functional $\ell$ with $\ell(u)=0$. These choices can all be made from $p$ alone.

**The two conclusions.** There is a canonical rational parameter $s\neq0$ for the given two-division mark, and

$$
          J=\frac{6912p s^3}{(1+p s^3)^2},\qquad
          w=\frac{(1+s\theta)^3}{1+p s^3}\in F^\times .
                                                        \tag{1}

$$
If $v_2s\ne0$, put $\nu=0$. Otherwise $\nu=v_2(1+p s^3)$ belongs to $\{1,2,3,4\}$.

* If $\nu>0$, then

$$
                         V\in\mathbf Z_p U+p^a\Lambda .              \tag{2}

$$
In particular $p^a\mid\ell(V)$. After extending $u$ to any $\mathbf Z_p$-basis $u,v$ and writing $V=v_1u+v_2v$, the exact test (2) is

$$
       p^{\min(a,\delta)}\mid v_1,\qquad p^a\mid v_2.                \tag{3}

$$
For example, if the reductions of $U,V$ are independent, all four nonzero dyadic phases are excluded already at the first layer. If $\delta>0$ and $V\notin p\Lambda$, the same exclusion holds. The criterion is unaffected by changing the generator of the indicated ideal, or either choice of basis. It makes no assumption about the number of other bad primes.
* If $\nu=0$, set $b=\max(0,a-\delta)$. Then the actual $w$ is a $p^b$-th power in $F$. For any Legendre ratio $\lambda$ of the same three abscissas,

$$
                        \lambda,\ 1-\lambda\in L^{\times p^b}.       \tag{4}

$$
For $b>0$ this supplies a nonzero affine point $X^{p^b}+Y^{p^b}=1$ in the fixed field $L$ with $X^{p^b}=\lambda,\ Y^{p^b}=1-\lambda$. In particular every labelled good-reduction residue of these two ratios, at every place of $L$ of residue characteristic different from $p$, passes the corresponding finite-field power tests simultaneously. At a place of nonzero valuation, their unit parts after removal of $p^b$-divisible valuations pass as well. If $\delta\ge1$, there is already a specific nontrivial everywhere-unramified cyclic degree-$p$ extension of $F(\mu_p)$, split above $p$, obtained by adjoining $\epsilon^{1/p}$. Thus at $\nu=0$ and $a=1$ there is an unconditional alternative between this fixed field obstruction and the Fermat point with the actual $\lambda$. The alternatives can coexist.

### 1. Removing the class-number qualification for large primes

The auxiliary fact $h(\mathbf Q(\sqrt[3]p))<p$ is already [Hirakawa–Shimizu, Lemma 3.4(1), with footnote 7](https://arxiv.org/pdf/1912.04600v2#page=6), published as [Proc. Amer. Math. Soc., DOI 10.1090/proc/15306](https://doi.org/10.1090/proc/15306). It is not a new class-number assertion here. That lemma in fact supplies the qualification for every $p>37$; the following derivation separately proves the effective large-$p$ input used in this argument without a prime scan. The $p$-adic indivisibility conjecture about a fundamental-unit coefficient in the same article is not assumed.

We give the estimate to keep the threshold uniform also for discriminant $-27p^2$. Let $\Delta=|\operatorname{disc}F|=3f^2$; the index of the order $\mathbf Z[\theta]$ and the polynomial discriminant give $f\le3p$. Eisenstein and tame total ramification give $p^2\mid\Delta$. In particular $\log f=\log p+O(1)$. Write $M=\mathbf Q(\sqrt{-3})$, $A_M(n)$ for its number of ideals of norm $n$, and $\Phi(s)=\zeta_F(s)/\zeta(s)=\sum\alpha(n)n^{-s}$. On $\operatorname{Gal}(L/\mathbf Q)=S_3$ the standard character is induced by a nontrivial cubic character over $M$. Its Hecke ideal series, omitting the conductor, gives $|\alpha(n)|\le A_M(n)$ at every $n$, including at the ramified primes. One can alternatively compare the local factors in the original class-number calculation of Barrucand, Loxton and Williams. Since every ideal of $M$ is principal, counting the Eisenstein integers in the norm disk and dividing by six yields

$$
 \sum_{n\le y} A_M(n)=\frac{\pi}{3\sqrt3}\,y+O(1+\sqrt y).

$$
The implied constant is effective and absolute, by unit-area boundary boxes of a fixed lattice. Take $C=2\pi/\sqrt\Delta$. Louboutin's exact formula for a complex cubic field gives

$$
     C h R=\sum_{n\ge1}\frac{\alpha(n)}n e^{-nC}
             +C\sum_{n\ge1}\alpha(n)\int_{nC}^\infty e^{-v}\frac{dv}{v},
                         \qquad R=\log\epsilon .

$$
For completeness, this identity follows from the Dedekind zeta functional equations: $C^{-s}\Gamma(s)\Phi(s)$ is invariant under $s\mapsto1-s$. Apply the inverse Mellin transform to $\sum\alpha(n)e^{-nC}/n$, shift the contour past its pole at zero, and use that functional equation. The remaining Mellin kernel is $\Gamma(s)/s$, whose inverse is $\int_x^\infty e^{-v}\,dv/v$. The residue is $\Phi(1)=ChR$. These operations also give the displayed absolutely convergent formula directly.

By partial summation the first series is at most
$\pi(3\sqrt3)^{-1}\log(1/C)+O(1)$ for $C\le1$. The absolute value of the second is at most $C\int_C^\infty e^{-v}\sum_{n\le v/C}A_M(n)\,dv/v=O(1)$; no second logarithmic main term occurs. Therefore

$$
             h R\le\frac f6(\log f+O(1))
                  \le\frac p2(\log p+O(1)).                         \tag{5}

$$
The two nonreal conjugates of $\epsilon$ have magnitude $\epsilon^{-1/2}$, and $\mathbf Q(\epsilon)=F$. The polynomial discriminant of this integer is at most $64\epsilon^3$ in absolute value; hence $R\ge (2/3)\log p-O(1)$. Together these prove
$h\le(3/4+O(1/\log p))p$. In particular $p\nmid h$ for all sufficiently large $p$, effectively. This use of a strict constant below one permits $f=3p$.

The exact analytic formula is [S. Louboutin, *Class-number problems for cubic number fields*, Nagoya Math. J. 138 (1995), 199–208, §3, p. 201](https://doi.org/10.1017/S0027763000005249). For the original Euler coefficients and pure-field bounds see [P. Barrucand, J. Loxton and H. C. Williams, Pacific J. Math. 128 (1987), Table 2 and §4](https://msp.org/pjm/1987/128-2/pjm-v128-n2-p01-s.pdf).

### 2. Parametrizing the actual mark and its dyadic divisor

For distinct abscissas $r_1,r_2,r_3$ take the original marked element $T=(r_1-r_2)(r_1-r_3)/(r_2-r_3)^2$ in the field of $r_1$. From the [marked pole ideal theorem](R2119-the-marked-pole-ideal-in-the-cubic-two-division-field-and-a-quadratic-discriminant-bound.md), $w=-1/T$ satisfies $\operatorname{Tr}w=3,\ Nw=1,\ (w-1)^3=(J/256)w$. In this pure cubic field write $w=1+x\theta+y\theta^2$. The norm equation is exactly $x^3+p y^3=3xy$; $xy=0$ would force $w=1$ and $J=0$. Putting $s=y/x$ gives $x=3s/(1+p s^3)$, $y=3s^2/(1+p s^3)$, and substituting gives (1). Thus $s$ uses the unique real embedding and the positive real cube root, without a choice of scale for a Weierstrass model. Conversely, the three conjugates of $\theta-s\theta^2$ furnish a short cubic and have exactly this marked invariant for the real root. Indeed

$$
 (\theta_i-s\theta_i^2)-(\theta_j-s\theta_j^2)
             =(\theta_i-\theta_j)(1+s\theta_k)

$$
for the remaining root $\theta_k$. The possible $s$ are actual parameters on the fixed two-division family; (2)–(4) impose additional conditions when $p^a$ is attained.

At 2 the reduction of $X^3-p$ is separable of type $1,2$, so the two indicated completions are unramified. The function $W(z)=(1+z)^3/(1+z^3)$ satisfies $W(z)=W(z^{-1})$ and $w=W(s\theta)$. If $v_2s\ne0$ the numerator and denominator are units after making this inversion if necessary. For $s$ a 2-adic unit, $q_2=1+p s^3$ has valuation $\nu>0$. At the degree-one completion $1+s\theta$ has valuation $\nu$, since the complementary factor $1-s\theta+s^2\theta^2$ is odd. At the degree-two completion $1+s\theta$ is a unit since $\theta\bmod2$ is a primitive cubic root of unity. Hence the valuations of $w$ at the two places are exactly $2\nu,-\nu$. By (1), $v_2J=8-2\nu$. A true pole $q$ at an exceptional level has $p^a\mid q^2-1$, which excludes $q=2$. This proves $\nu\le4$, including the possible ordinary-reduction endpoint $v_2J=0$. Outside 2 the marked pole ideal theorem gives valuations divisible by $p^a$ at every prime of $F$; away from the true poles they are zero. In particular

$$
             (w)=(\mathfrak d_1^2/\mathfrak d_2)^\nu \mathfrak b^{p^a}
                                                                      \tag{6}

$$
for a fractional ideal $\mathfrak b$ prime to the primes over $2p$, once we verify $p$ is not a pole.

### 3. The attained layer at the unique place above $p$

If $v_ps\ge0$ take $j=1,t=s$. Otherwise take $j=2,t=1/(ps)$. Then $t\in\mathbf Z_p$ and $w=W(t\theta^j)$. From (1) (or the identity after replacing $s\theta$ by its inverse) one has $v_pJ=j+3v_p(t)>0$. In particular $p$ is not a pole. The [sharp own-prime cubic contact theorem](R2119-sharp-coefficient-prime-contacts-at-every-original-cartan-depth.md), equation (2), gives

$$
                           k=v_p(t)\ge a.                             \tag{7}

$$
It applies to both residues $j=1,2$. Potential supersingularity also forces $p\equiv2\bmod3$, since $J$ reduces to zero and $p>37$. The argument uses the original curve at its own coefficient prime. The cases with $v_pJ=1,2$ have already been excluded by (7).

The integral ring at this place is $\mathbf Z_p[\theta]$, since $X^3-p$ is Eisenstein and $\theta$ is a uniformizer. The valuation of a nonzero element of $\theta\mathcal O_{F_p}$ is at least $1/3>1/(p-1)$, so logarithm and exponential are inverse on principal units and this ideal. Every local unit has a unique prime-to-$p$ Teichmüller factor from $\mathbf Q_p$, and its logarithm belongs to $\theta\mathcal O_{F_p}$. For a norm-one unit its trace is zero, so its logarithm belongs to $\Lambda$, because the trace of $1,\theta,\theta^2$ is $3,0,0$. Conversely exponentiating $\Lambda$ gives trace-zero logarithms of norm-one units. The logarithm of $\epsilon$ cannot vanish: the local kernel on units consists of roots of unity and $\epsilon$ has infinite order. Finally

$$
       \log_p w
       =3\sum_{\substack{i\ge1\\3\nmid i}}
               (-1)^{i+1}\frac{t^i\theta^{ij}}{i}
       \ \in\ p^k\Lambda .                                          \tag{8}

$$
Indeed $v_p(t^i/i)\ge k$ for $k\ge1$; reducing $\theta^{ij}$ to the basis introduces only nonnegative powers of $p$. Thus $w\in F_p^{\times p^a}$. Merely intersecting a quadratic residue equation in $t\bmod p$ with two possible classes would add nothing here, since (7) is stronger.

### 4. The two ordinary-unit consequences

By (6), $\mathfrak b^h$ is principal, and its absolute ideal norm is one: both $(w)$ and $\mathfrak d_1^2/\mathfrak d_2$ have ideal norm one. Choose a generator $\beta$ with field norm $+1$, changing sign if necessary. The same sign adjustment gives $N\kappa=1$. Since the norm-one rational roots of unity in this field of odd degree consist of $1$, there is an integer $m$ such that

$$
                            w^h=\kappa^\nu \epsilon^m \beta^{p^a}.
                                                                       \tag{9}

$$
At $p$, all three factors are units. Taking logarithms and using (8) gives

$$
                         \nu V+m U\in p^a\Lambda .                    \tag{10}

$$
For $1\le\nu\le4$, $\nu\in\mathbf Z_p^\times$, giving (2), independently of the value of $\nu$ in that interval. In the displayed basis (2) is exactly (3). Testing it at a given level requires only logarithms modulo $p^a$: equivalently test whether $V\bmod p^a$ lies in the cyclic $\mathbf Z/p^a$-submodule generated by $U\bmod p^a$.

For $\nu=0$, (10) implies $p^b\mid m$, with $b=\max(0,a-\delta)$, so the right hand side of (9) is a $p^b$-th power globally. Since $(h,p)=1$, Bézout gives $w\in F^{\times p^b}$. Conjugation gives the same conclusion for each $w_i$. As $T_2/T_3=-\lambda^3$, the Legendre ratio is a $p^b$-th power in $L$, using $(3,p)=1$ and the odd exponent to remove the sign. Relabelling does the same for $1-\lambda$. The affine Fermat point has nonzero coordinates since the elliptic discriminant is nonzero. Ratios of the three abscissas are invariant under quadratic twists and changes of Weierstrass model. The reduction assertions follow directly from these identities in $L^\times$. For $b>0$ the $p^b$-th roots in $L$, when they exist, are unique, since $[L:\mathbf Q]=6<p-1$. The auxiliary fields in the two alternatives do not vary with $E$ or its poles for a given $p$.

Finally, if $\delta\ge1$, $\epsilon$ is a local $p$-th power in $F_p$ by the logarithm and the coprime Teichmüller factor. It is not a global $p$-th power in $F$ since it is a fundamental unit, and adjoining $\mu_p$ has degree prime to $p$; a norm argument preserves nondivisibility after this extension. Hence adjoining its $p$-th root gives the stated cyclic extension. Away from $p$ Kummer extensions of $p$-adic exponent $p$ by a local unit in residue characteristic different from $p$ are unramified: over the maximal unramified extension the residue field is algebraically closed and the derivative of $X^p-\epsilon$ is a unit at a root. At all places above $p$ it is split by the local power just proved. This field is totally imaginary, so no real places occur.

In particular, when $U,V$ are independent modulo $p$, every realised level has $\nu=0$ and (4) holds with $b=a$. In the opposite event the precise assertions are (2), (3), and the indicated exponent $b$. The tests do not assert that no such $\lambda$ can occur on a Fermat curve over the varying sextic field. Previously known obstructions from a rational marked point on a Mordell curve concern its elliptic division, whereas (4) concerns multiplicative division of these two specified quantities in the original two-division field. For integral $J$ previous exclusions in this pure cubic branch remain in force; the application with variable true poles is the scope here.

### 5. Scope relative to the existing unit-line results

[R1287](R1287-original-fixed-Legendre-unit-line-and-first-lift.md) fixes the five class-number-one CM two-division fields with $d=11,19,43,67,163$ and $p\equiv1\pmod3$. Its scalar Legendre unit line is a prior result. Here $F=\mathbf Q(\sqrt[3]p)$ varies with the same coefficient prime, and §3 forces $p\equiv2\pmod3$; the given Cartan quotient field is not restricted to that list or assumed equal to $M$. No CM unit basis or simultaneous $2p$ comparison has been substituted for (6)–(10). In any previously identified subcase where the two actual Legendre ratios were already global $p$-th powers, that implication is not counted again. The new data here are the explicit dyadic divisor, its two fixed ordinary logarithms, their full attained-depth congruence, and the resulting specified multiplicative divisions when that dyadic divisor vanishes.

The construction of auxiliary norm primes in Hirakawa's [complementary method, Proposition 4.1](https://arxiv.org/pdf/2007.11425v3#page=11) chooses a right-hand coefficient in a different norm equation. It does not show that an arbitrary original pole has that chosen coefficient, nor that the fundamental unit in this actual field avoids local $p$-divisibility. Neither replacement is used here.

