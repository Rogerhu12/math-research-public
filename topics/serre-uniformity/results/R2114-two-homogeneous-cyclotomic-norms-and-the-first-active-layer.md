# R2114 application: two homogeneous cyclotomic norms and the first active layer

**Status: proved under either of the explicitly stated class-group hypotheses.** This application retains the original curve, its actual pole primes, and every attained root level. The conclusions give necessary local depth conditions, a bound for the number of inactive primitive layers, and an active prime at every attained layer for the stated endpoint classes. They do not assert the class-group hypothesis for every prime or an absolute bound for all exceptional primes.

The unconditional primitive-layer input used below is proved in [R2114: primitive active primes and all 3-adic depths](R2114-primitive-active-primes-at-every-attained-layer.md). The present proof includes the homogeneous norm argument, its two analytic branches, the curvature calculation, the totally real class-group descent, and the first-layer argument.

Let $u,v$ be coprime distinct positive integers prime to 6, $S=u^2-v^2$, $D=u^2+v^2$. Consider the original non-CM curve $C:y^2=x^3-3S^2x+2DS^2$, its exceptional prime $p>37$, and an exponent $P=p^h$, $h\ge1$, for which $u=x^P,v=y^P$. The actual residual pole conditions give $p\equiv2\bmod3$ and $\ell\equiv\chi_{-3}(\ell)\pmod p$ at each $\ell\mid uv$. As in the companion note on primitive layers, level $t\le h$ and sign $\sigma$ use $X=x^{p^{t-1}},Y=\sigma y^{p^{t-1}}$. The primitive factor is $\Phi_p(X,Y)/p^{[X\equiv Y\bmod p]}$, where $\Phi_p(X,Y)=(X^p-Y^p)/(X-Y)$. Its prime factors are outside $6p$, have the full prescribed order $p^t$ or $2p^t$ for $x/y$, and their valuations equal their valuations in $S$. An active prime is one for which this valuation is prime to 3. We use only the actual residual pole congruences, so no lifting of an exceptional representation to level $P$ is implicit. Put $e=\chi_{-3}(xy)$, so $x\equiv ey\bmod p$. In this section assume $3\nmid h_p^-$, the relative class number of $\mathbf Q(\zeta_p)$. The criterion below has no condition on $x,y\bmod9$. For $a>0$ coprime to $p$ put
$
 d(a)=\min_{\ell\mid a}v_p(\ell^{(p-1)v_\ell(a)}-1),\qquad d(1)=+\infty,\qquad d_0=v_p(x-ey).
$
If a primitive factor on **either** sign at **any** attained level is free of active primes, then
$
 d_0\ge\max(d(x),d(y)).                                       \tag{8}
$
For every endpoint $a\in\{x,y\}$ supported on a single prime one has the sharper conclusion
$
 d_0=v_p(a^{p-1}-1).                                         \tag{9}
$
Failure of either necessary condition gives a separate active prime on each sign at each attained layer. In particular this holds if one endpoint is 1. Here and below the endpoints are coprime, distinct positive integers, so $d_0$ is finite.

For the proof fix $t$, put $m=p^{t-1}$, $X=x^m$, $Y=\sigma y^m$, $r=X/Y$, and use $K=\mathbf Q(\zeta)$, $\zeta=\zeta_p$, $\lambda=1-\zeta$, $j=3^{-1}\bmod p$. The equalities $r\equiv+1$ and $r\equiv-1\bmod p$ give the two cases. Put $A=(X-\zeta Y)/(1-\zeta)^b$, where $b=1$ in the first case and $b=0$ in the second. Inactivity means $\Phi_p(X,Y)/p^b$ is a cube. The conjugates of $A$ are pairwise coprime integers. A common prime would divide $pY$, but $(X,Y)=1$, and $A$ is a unit over $p$ in either case. Their product is that cube. Write $(A)=\mathfrak a^3$. The hypothesis on $h_p^-$ makes $\overline{\mathfrak a}/\mathfrak a$ principal, since its class is in the minus part of the 3-primary class group. Thus $\overline A/A$ is the cube of an element times a unit. On dividing by the complex conjugate, the quotient of conjugate units is a root of unity in $\mu_{2p}$ and hence a cube. As $2$ is prime to $3$, this gives $\mu^3=\overline A/A$ in $K$. The root is unique and satisfies $\bar\mu=\mu^{-1}$. This argument is the homogeneous form of the ideal argument in Dupuy, Proposition 4.1.

Set $\alpha(r)=A/Y$. Define two functions along the actual cubic root by
$
 f(r)=
 \begin{cases}
 \alpha(r)(\mu+\zeta^j)^3,&r\equiv1\bmod p,\\
 \alpha(r)(\mu-1)^3,&r\equiv-1\bmod p .
 \end{cases}
$
Write $r_0=1,-1$ respectively, normalizing at $\mu(r_0)=1,\zeta^{-j}$; at $p$ these are the actual local analytic branches, because the residue field is $\mathbf F_p$ and has a unique cube root of each element. The integral factor $Yf$ is a unit outside primes of $Y$ and, in the second case, $p$. At primes dividing $A$, the negative valuation of $\mu$ cancels $v(A)$ exactly and at primes dividing $\bar A$ the summand added to $\mu$ is a unit. Elsewhere use
$
 \bar A+\zeta A=Y(1+\zeta)\quad (b=1),
 \qquad\bar A-A=Y(\zeta-\bar\zeta)\quad (b=0).
$
At $\ell\mid Y$, all $\ell\ge5$, $A$ is a unit. A prime of $K$ over $\ell$ contributes either zero or $3v_\ell(Y)$ to $Yf$: if the indicated linear factor vanishes modulo that prime, the other factor of the difference or sum of cubes is a unit. For $b=0$ the prime over $p$ contributes exactly 3 in uniformizer valuation, by the second identity and $\mu\equiv1\bmod\lambda$. This is the valuation of $f(-1)$. Indeed $Nf(-1)=p^3$; in the first case $Nf(1)=1$. Norms here are from $K$ to $\mathbf Q$. We obtain the exact positive rational number
$
 N(f(r)/f(r_0))=\prod_{\ell\mid y}\ell^{(3k_\ell-(p-1))m v_\ell(y)},
 \qquad k_\ell\in\{0,2,\ldots,p-1\}.                           \tag{10}
$
Here $k_\ell$ is the sum of residue degrees of the primes where the linear factor vanishes. These primes form a set stable under complex conjugation, because both the selected root and $\mu$ transform into their inverses. A conjugate pair contributes an even degree, and a self-conjugate unramified prime has even degree. This proves the parity assertion. The empty product equals 1.

At $p$, the same norm satisfies
$
 v_p\big(N(f(r)/f(r_0))-1\big)=v_p(r-r_0).                   \tag{11}
$
For $b=1$ put $\Delta=r-1$. The first-order calculation gives
$
 \frac{f(r)}{f(1)}
 =1+\Delta\,\frac{\zeta^j-\zeta}{(1+\zeta^j)(1-\zeta)}
   + O_p\big((\Delta/\lambda)^2\big).
$
This follows from $\alpha=1+\Delta/\lambda$ and the binomial series for the unique cube root of $\bar\alpha/\alpha$. The error has valuation $>v_p(\Delta)$. The displayed coefficient is integral and its trace is $(j-1)/2\pmod p$, a unit. This recovers Dupuy, Corollary 2.2 and §6, with $r$ only required to be $p$-integral. For $b=0$ one can remove the apparent pole before expanding:
$
 f(r)=\frac{(\zeta-\bar\zeta)^3}
 {(r-\zeta)^2(1+\mu+\mu^2)^3},\qquad
 \frac{f'(r)}{f(r)}=-\frac{1+\mu}{\mu^2(r-\zeta)} .
$
Around $r=-1$ the ratio $f(r)/f(-1)$ has integral Taylor coefficients because the indicated denominators and $3\mu^2$ are units. The logarithmic derivative is $1\bmod\lambda$. Its trace is $-1\bmod p$, since the reduction of every conjugate of an integral element at the totally ramified prime is the same. Multiplication over the $p-1$ embeddings now proves (11) also for this sign.

By (11), the norm in (10) reduces to 1 at $p$, so raising it to the $p-1$ power preserves the valuation of its distance from 1. Equation (10) gives a lower bound $t-1+d(y)$. Since $v_p(r-r_0)=t-1+d_0$, this proves the $y$ inequality. The original primitive form is symmetric up to simultaneous sign after interchanging $x,y$, yielding the $x$ inequality. If $y$ is supported on a single prime, the integer $3k_\ell-(p-1)$ is even and lies strictly between $-p$ and $2p$. It is nonzero since $3\nmid p-1$, hence a $p$-unit. The valuation obtained from (10) is then exact. The same argument works whenever exactly one prime in the endpoint attains the minimum defining $d(y)$. Indeed each multiplier $3k_\ell-(p-1)$ is a $p$-unit and a product with a unique shallowest principal-unit factor has precisely that depth. Interchanging the endpoints gives the other half of (9).

For the matched two-division fields previously identified, at the original $p$ the input $3\mid v_p S$ is already paid. If $3\nmid h$ and one endpoint is a prime power $a$ with $v_p(a^{p-1}-1)=h$, every sign at every attained layer has a primitive active prime. Indeed elementary lifting gives $v_p S=h+d_0$, whereas inactivity and (9) would give $v_p S=2h$. Both endpoints may be arbitrarily large in this criterion. The assumption $3\nmid h_p^-$ remains in force.

Reference: Benjamin Dupuy, *A class number criterion for the equation $(x^p-1)/(x-1)=py^q$*, Acta Arithmetica 127 (2007), 391–401, Corollary 2.2, Propositions 4.1–4.2, §§5–6. [Published paper](https://www.impan.pl/shop/en/publication/transaction/download/product/83678).


## Cancellation between the two signs at one layer

Suppose the minimum defining $d(y)$ is attained at just one prime, and all other primes in $y$, if any, have depth at least $d(y)+2$. This includes every prime-power $y$. At every level $t$ for which $d_0+t-1\ge2$, at least one of the two primitive factors has a genuine active prime. The same holds with $x$ in place of $y$. Thus whenever $p^2\mid x-ey$, this reaches the original first layer. Even if $p^2\nmid x-ey$, it reaches every attained layer above the first. The assumption $3\nmid h_p^-$ still applies.

To prove the assertion, use the common parameter $R=(x/(ey))^m$, and expand the two normalized rational norms $M_+(R),M_-(-R)$ at $R=1$. Subscripts here refer to the two residues of $r$ at $p$. Their coefficients of $R-1$ are exactly
$
 c_+=-j,\qquad c_-=p+1,\qquad j=(p+1)/3 .
$
In fact for $1\le a<p$ one has
$
 \operatorname{Tr}(\zeta^a/(1+\zeta))
    =(p(-1)^{p-a}-1)/2
$
by expanding $2/(1+\zeta)$ as the alternating sum of the first $p$ powers of $\zeta$. For $c_+$, write $\chi_j=-(\zeta+\cdots+\zeta^{j-1})/(1+\zeta^j)$, use $j^{-1}\equiv3\bmod p$, and note that $3a<p$ for $1\le a<j$. The alternating signs sum to 1 in the trace formula because $j$ is even. This gives $\operatorname{Tr}\chi_j=(j-1-p)/2=-j$. For $c_-$ take the trace of the logarithmic derivative at $-1$, including $d(-R)/dR=-1$. The result is $-\operatorname{Tr}((\zeta^{2j}+\zeta^j)/(1+\zeta))=p+1$, since $j$ and $2j$ are both even and lie strictly between 0 and $p$. Consequently, writing $s=v_p(R-1)=d_0+t-1$,
$
 v_p\big(M_+(R)^3M_-(-R)-1\big)\ \ge\ 2s.                    \tag{12}
$
Before taking the norm the worst second-order error is $O_p((R-1)^2/\lambda^2)$. Multiplying conjugates preserves the lower valuation $2s-2/(p-1)$ of the remainder after removing the rational linear term. The rational remainder has integral valuation, hence valuation at least $2s$. This also applies to the product in (12), whose linear term vanishes exactly.

If both factors at this level were inactive, (10) would give the product in (12) as $\prod_{\ell\mid y}\ell^{m v_\ell(y) C_\ell}$ with
$
 C_\ell=3(3k_{\ell,+}+k_{\ell,-})-4(p-1),\qquad
 0<|C_\ell|\le8(p-1)<p^2 .
$
Indeed $C_\ell\not\equiv0\bmod3$. Raising the product to $p-1$ preserves its depth, also when it equals 1. The uniquely shallowest factor then has depth at most $t-1+d(y)+1$; all other factors have greater depth. Hence the depth of the product is at most $t-1+d(y)+1$. By (9) and its unique-minimum version, $d(y)=d_0$. Equation (12) gives $2s\le s+1$, contradicting $s\ge2$. All conclusions count distinct primitive primes from distinct layers.


## Distinct missing layers and the same global norm

Retain the hypotheses above. Suppose more generally that $u=a^{2^kP}$, $v=b^{2^kP}$ for coprime distinct positive $a,b$, with $k\ge0$. Assume that at least one of $a,b$ is a prime power. Of the $(k+2)h$ distinct orders
$
 2^i p^t,\qquad 0\le i\le k+1,\quad 1\le t\le h ,
$
at least $(k+2)h-2$ occur as the exact order of $a/b\bmod q$ at an active prime $q\mid S$ outside $6p$. In particular if $k=h=1$, some active $q$ satisfies $q\equiv1\bmod p$. This last criterion can rule out a specified original prime even when the product of the active primes is arbitrarily large.

Here is the local injectivity needed for the count. For each $r_0=1,-1$, let
$
 g(T)=\log N\big(f(r_0\exp T)/f(r_0)\big),\qquad H(T)=g(T)/T .
$
The zero value in the quotient is filled by the derivative. For $T,U\in p\mathbf Z_p$,
$
 v_p(H(T)-H(U))=v_p(T-U).                                    \tag{13}
$
For the branch $r_0=-1$, the integral power series before substitution $r=-\exp(T)$ may be reduced modulo $\lambda$ through degree two. The ratio in each conjugate reduces to $((1+\exp T)/2)^{-2}$; this follows directly from the expression with $1+\mu+\mu^2$, since $\mu$ reduces to the constant 1 as a formal function of $r+1$. Taking the $p-1$ conjugates gives $g''(0)\equiv1/2\bmod p$.

For $r_0=1$, write $A_1=1/\lambda,\ B_1=1/\bar\lambda=1-A_1,\ W=\zeta^j/(1+\zeta^j),\ t=\exp(T)-1$. The logarithm of one conjugate factor is
$
 3\log\big(W(1+A_1 t)^{1/3}+(1-W)(1+B_1 t)^{1/3}\big).
$
With $C=WA_1+(1-W)B_1=\chi_j$, its second $T$-derivative at zero is $(C-C^2+2A_1B_1)/3$. Indeed $WA_1^2+(1-W)B_1^2=C-A_1B_1$, since $A_1+B_1=1$. Now $C$ is integral and $C\bmod\lambda=(1-j)/2=1/3\bmod p$. Furthermore $\operatorname{Tr}(A_1B_1)=(p^2-1)/12$, by Dupuy, Proposition 2.3, or by twice differentiating the geometric sum. Thus $g''(0)\equiv-7/54\bmod p$. On either branch the linear coefficient $g''(0)/2$ of $H$ is a unit for $p>37$.

For convergence and uniform injectivity, the coefficient of $t^i$ in $f(r_0(1+t))/f(r_0)$ lies in $\lambda^{-i}\mathcal O_{K_p}$, by the binomial series on the first branch and the integral series on the second. Substitution $t=\exp(T)-1$ gives valuation at least $-n/(p-1)$ in degree $n$: a term arising from $i$ factorials with total index $n$ loses at most $(n-i)/(p-1)$ from those factorials. The logarithm loses at most another $\lfloor\log_p n\rfloor$. Summing the conjugates preserves the resulting bound. For $n\ge3$,
$
 -n/(p-1)-\lfloor\log_p n\rfloor>2-n .
$
Consequently after dividing each higher term of $H(T)-H(U)$ by $T-U$ its valuation is positive on $p\mathbf Z_p$. Together with the unit linear coefficient this proves (13).

Without loss of generality let $b=\ell^v$. Put $L=\log(a/(\chi_{-3}(ab)b))\in p\mathbf Z_p$; it is nonzero by the distinctness of the endpoints. Evaluate at exponents $m=2^j p^{t-1}$ with $0\le j\le k$, $1\le t\le h$. For either local branch choose the actual sign so $r=r_0\exp(mL)$. Whenever this sign's factor is inactive its argument is in $K$, and (10) gives
$
 H(mL)=(3k_\ell-(p-1))\,v\,\log_p(\ell)/L.                  \tag{14}
$
Here the $p$-adic logarithm on rational units kills their Teichmüller parts. The valuation of $v\log_p(\ell)$ equals $d(b)$; one inactive level already gives $v_p(L)=d(b)$ by (9), with the common factor $v_p(m)$ cancelling on both sides. Thus $v\log_p(\ell)/L$ is a unit. Because $H(mL)\equiv H(0)\bmod p$, (14) fixes $k_\ell\bmod p$ independently of $m$, and $0\le k_\ell<p$ fixes it as an integer. If two exponents on this branch were inactive, the right side of (14) would be identical for both, contradicting (13). In applying these norm identities with dyadic powers, the pure-power description (10) uses $v_\ell(|Y|)=m v_\ell(b)$. No additional sign or coefficient comes from the degree of the layer.

For $j=0$ retain both signs. Outside $6p$ they give the two distinct exact orders $p^t,2p^t$. For $j\ge1$ retain only $\sigma=-1$. Since $2^j$ is even this always uses $r_0=-1$, and the exact order is $2^{j+1}p^t$. The elementary order calculation also shows that such a prime has $v_q(S)=v_q(\Phi_p(a^m,-b^m))$: passage to the endpoint exponent only multiplies by powers of 2 and $p$, which are units at $q$. Each branch can lose at most one of its retained exponents. This proves the count. If either endpoint equals 1, (8) already gives every one of the orders.

For endpoints with more primes one may replace the allowance of one missing exponent per branch by $((p+1)/2)^{s-1}$, where $s=\min(\omega(a),\omega(b))\ge1$. Use the endpoint with $s$ primes. For each fixed set of all $k_\ell$ except the coefficient of a prime attaining its minimum $d$, reduce the equality $L H(mL)=\sum_\ell(3k_\ell-p+1)v_\ell(b)\log_p\ell$ modulo $p^{d+1}$. The left side is independent of $m$ modulo $p^{d+1}$, since (8) implies $v_p(L)\ge d$ for an inactive exponent. This fixes the remaining coefficient modulo $p$ and hence as an integer. Injectivity (13) permits at most one exponent for this whole coefficient vector. The other coefficients are even and have $(p+1)/2$ possible values each. The bound counts permitted missing levels, and is informative when the number of retained exponents exceeds it.


## An original ideal-class criterion in a fixed totally real field

The sufficient condition $3\nmid h_p^-$ can be replaced by a test on an ordinary class group and the original pole ideals. Set $K=\mathbf Q(\zeta_p)$, $L=K(\zeta_3)$, $F=L^+$. Let $\iota$ be the involution of $F/\mathbf Q(\zeta_p)^+$ induced from the automorphism of $L/K$ inverting $\zeta_3$. Form the subgroup of $\mathrm{Cl}(F)$ generated by all primes above $2,3,p$ and all primes dividing the original endpoints. If the quotient has no nontrivial homomorphism to $\mathbf F_3$ on which $\iota$ acts by $-1$, every conclusion in this note holds, including (13) and the count over the whole tower. To test inactivity at a particular factor one may also divide by the classes of every prime above $X^2-Y^2$ for that factor. The test with only the common pole set is enough throughout the tower. If finitely many different exponents are being compared, one may also add any prime satisfying that latter congruence at every exponent in the comparison. No numerical hypothesis on $h_p^-$ is made in this version.

Here is the descent. At an inactive primitive factor put $w=\bar A/A$, as before. If $w$ is already a cube in $K$, its unique root is exactly the $\mu$ used above. Otherwise $w$ is still a noncube after the quadratic extension $L/K$. Adjoin a root $\mu^3=w$ to $L$, obtaining $E/L$ cyclic of degree 3. At any finite prime away from 3, the valuation of $w$ is a multiple of 3, so this extension is unramified there. At the primes over 3, the companion primitive-layer theorem (its unconditioned Stickelberger calculation) implies that $x$ and $y$ are units congruent to $1$ or $-1\bmod9$. For dyadic roots use the same result applied at that pair; their power relative to $a,b$ is prime to 3. Thus $r\equiv1$ or $-1\bmod9$. The specialization of $w$ there is a root of unity of order dividing $2p$: one substitutes $r=1$ or $-1$ before reducing, and $1\pm\zeta$ are both 3-adic units. The correction in $1+9\mathcal O_{K,3}$ is a cube, by the logarithm in this unramified extension of $\mathbf Q_3$. Hence the primes above 3 actually split in $E/L$.

At $p$, $w$ is a unit, since $A$ and $\bar A$ are both units. It is a cube already over $K_p$, as cubing is invertible on both its residue-field units and its principal units. At a pole prime $\ell\mid xy$ the reduction of $r$ is 0 or $\infty$. At $\ell\mid X^2-Y^2$ it is $1$ or $-1$; this includes 2. In all cases outside $3p$, the reduction of $w$ is again that of a root in $\mu_{2p}$, because $\zeta$ retains exact order $p$ in the residue field. The prime therefore splits in the cubic extension, by Hensel lifting.

Complex conjugation acts by $c(\mu)=\mu^{-1}$, since every conjugate of $w$ has absolute value 1. It commutes with the cubic rotation, because $c$ inverts both $\mu$ and $\zeta_3$. Its fixed field $E^+$ is totally real: for each embedding the equality $\overline{\sigma(\mu)}=\sigma(\mu^{-1})$ holds, and the same commutation holds on the cyclotomic base. The extension $E^+/F$ is cyclic of degree 3. More explicitly, $\operatorname{Gal}(E/F)=C_3\times\langle c\rangle$, and $\operatorname{Gal}(E/L)=C_3$. At a finite prime the inertia subgroup has trivial intersection with $C_3$, since $E/L$ is unramified. Its order therefore divides 2, so it lies in the unique subgroup $\langle c\rangle$, and its image in $\operatorname{Gal}(E^+/F)$ is trivial. At every listed splitting prime the same argument applies to the full decomposition subgroup. This proves that $E^+/F$ is everywhere unramified and all listed primes of $F$ split completely. The direct-product structure is essential to this deduction. The involution of $L/K$ extends fixing $\mu$, since $[K(\mu):K]=3$; this extension commutes with $c$, and inverts the cubic Galois group. By ordinary class field theory the nonzero character of $E^+/F$ gives precisely an anti-invariant quotient of the kind excluded by the stated hypothesis. This proves the replacement. Conversely a failed norm test with an inactive factor produces this particular unramified cyclic cubic extension and prescribes its splitting at the original pole ideals.


## A primitive active prime at the first layer and at each attained layer

Use either class-group hypothesis above. If one of $x,y$ is a prime power, every $1\le t\le h$, including $t=1$, has at least one active prime of exact order $p^t$ or $2p^t$ for $x/y$. The same conclusion holds with arbitrarily many pole primes if, at either endpoint, the minimum in $d$ occurs once and all the other depths are at least two greater. In particular a proposed original $p$ is excluded if no active divisor of $S$ outside $6p$ is $1\bmod 2p$ and either of these conditions on the endpoints holds. The size of the product of active divisors is unrestricted.

For $m=p^{t-1}$, put $X=x^m,Y=y^m$. The two positive normalized factors at the two original signs satisfy
$
 \frac{\Phi_p(X^2,Y^2)}p=
 \frac{\Phi_p(X,Y)}{p^{[X\equiv Y\pmod p]}}\,
 \frac{\Phi_p(X,-Y)}{p^{[X\equiv-Y\pmod p]}}.                  \tag{15}
$
Indeed $X\equiv\pm Y\bmod p$, $p\nmid 2XY$, and the polynomial identity follows by multiplying the two difference quotients. If both original factors are cubes, one is on the branch $r_0=1$ at exponent $m$, and the left side is a cube on that same branch at $2m$. Here $2m$ is used only to evaluate (15) and the norm. The hypotheses for the class-group argument at the auxiliary pair follow from those at the original pair. In particular inactivity of either original factor already gives $x,y\equiv\pm1\bmod9$ by the primitive-layer theorem, and $X^2-Y^2$ divides $X^4-Y^4$ if the larger set of splitting primes is used. Formula (14) and injectivity (13) forbid these two different arguments on the same branch when one endpoint is a prime power. Endpoints equal to 1 already satisfy the stronger conclusion (8).

For the second assertion suppose $y$ has the unique shallow prime $\ell_0$ and put $L=\log_p(x/(ey))$. If both factors are inactive then $v_p(L)=d(y)$ by the unique-minimum calculation after (12). For each of $m,2m$ we have
$
 H_+(mL)=\sum_{\ell\mid y}(3k_{\ell,m}-p+1)\,
                        v_\ell(y)\log_p(\ell)/L .
$
The coefficient $k_{\ell_0,m}$ is fixed modulo $p$ by reducing this identity, since $H_+(mL)\equiv H_+(0)\bmod p$. It lies in $[0,p-1]$, so $k_{\ell_0,2m}=k_{\ell_0,m}$. All remaining summands have valuation at least two, and hence the difference of the two values of $H_+$ has valuation at least two. By (13) its valuation is exactly $v_p(mL)=s$. This rules out $s=1$; for $s\ge2$ the two original norms in (12) already rule out joint inactivity. If the shallow endpoint is $x$, interchange the endpoints in the homogeneous factors. Their positive norms and the two possible exact orders are unchanged.

More generally retain the dyadic endpoints and write $s_0=\min(\omega(a),\omega(b))\ge1$. If none of the $(k+2)h$ orders in the preceding count occurs at an active prime, at each $t$ both factors for $j=0$ and the physical minus factors for $1\le j\le k$ are cubes. Start with the matched factor at exponent $p^{t-1}$. Applying (15) successively gives matched cubes also at $2^j p^{t-1}$ for **every** $1\le j\le k+1$. At the auxiliary exponent, any common splitting places used in the class test remain valid by divisibility. All $(k+2)h$ exponents are distinct. The count on the single matched branch therefore forces
$
             (k+2)h\le ((p+1)/2)^{s_0-1}.
$
This tests the absence of all the indicated orders. The earlier two-branch count gives the number of individual orders present.


## Combined count and the remaining quantifier

When the common root endpoints are $a,b$ with $u=a^{2^kp^h}$ and $v=b^{2^kp^h}$, and one endpoint is a prime power, the proved counts give at least $\max\{h,(k+2)h-2\}$ distinct active prime divisors of the original $S$. Indeed the first-layer argument supplies at least one of the two distinct orders $p^t,2p^t$ for each $t$, while the isometry argument bounds the missing orders in the full retained set by two. Different exact orders are witnessed by different rational primes. The same first-layer conclusion with $h$ distinct active primes holds for the unique shallow endpoint with gap at least two.

The unbounded-support case is reduced only when the actual original active primes fail these exact-order requirements. If the class test fails, or all these necessary prime orders and depth conditions are present, the corresponding original curves remain in the open problem. No density assertion or auxiliary choice of a prime is used to delete them.

Source history: the full research note at commit `6be9235fd92c252166b9c3a4c0ebcf925365fee5`, blob `41831162ebdbc8e6282517aaf6e10b1e807ae9a3`, was read in full; this formal text makes the decomposition-group descent explicit and records the combined count. Benjamin Dupuy's published paper cited above is used only for the stated norm identities and is not invoked as a theorem on all homogeneous endpoints.
