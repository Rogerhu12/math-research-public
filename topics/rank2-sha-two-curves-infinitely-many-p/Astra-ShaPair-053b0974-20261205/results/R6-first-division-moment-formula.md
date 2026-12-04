# R6. The original fourth divisibility at split primes from three first-division sums

**Status. Proved intermediate result.** The question asks for infinitely many study primes with finite usual primary Tate–Shafarevich group on one of the two fixed rank-two curves. The result below gives their actual CLS residue at a split prime and a necessary condition for its fourth divisibility.

Let $d=137,219$ separately. We use the entire marked orbit on $E_1:y^2=x^3-x$ of [R3](../../Astra-2Sha-a091f83b-20261203/results/R3-one-fixed-marked-function-for-two-critical-values.md), in its primitive real period $\beta$, with $\lambda=(1+i)^3$. Write $\partial=d/dz_E$ for the invariant derivative dual to $dx/(2y)$, $v=y/x$, and
$$
 P_b={\beta(1+\bar\lambda b)\over d\bar\lambda},\quad
 \gamma_b=\left({N(1+\bar\lambda b)\over d}\right),\qquad
 f_d(Z)=2\sum_{b\in\mathbf Z[i]/d}\gamma_b\,v(P_b+Z).
$$
Terms of zero Jacobi weight are omitted. This is the full logarithmic derivative of the minimal Robert unit in the convention $f_d=\partial\log R_d$. See [the minimal unsmoothed unit and its moments, (3), (8)](https://github.com/Rogerhu12/math-research-public/blob/119d0638ea05bfd790c5c394cc003e88db9a684e/topics/rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-4ec5e805-20261203/results/R6-one-fixed-rational-coleman-unit-and-minimum-mellin-order.md#L33). Indeed the involution $P_b\mapsto T_0-P_b$, $T_0=(0,0)$, preserves the signs and $v$, and reverses $\partial v$. The addition formula in R3 cancels its odd summand and identifies the remaining sum with $\partial\log R_d/2$. In particular $f_d$ is even. The normalization gives, for each odd $n>2$,
$$
 \partial^{\,n-1}f_d(O)=-4(\bar\lambda\sqrt d)^n(n-1)!\,c_n(d),
 \qquad c_n(d)=(\beta/\sqrt d)^{-n}L(\bar\psi_d^{\,n},n).          \tag{1}
$$
Here the two signed pole orbits and the original differential agree with [R3 and the central identity in R4](../../Astra-2Sha-a091f83b-20261203/results/R4-all-prime-third-digit-from-the-same-series.md).

Fix a sufficiently large good $p=\pi\bar\pi$ split in $\mathbf Q(i)$, and a place where the primary $\pi=\psi_1(\mathfrak p)$ has positive valuation. In the completed unramified coefficient ring take an ordinary formal-group isomorphism $\iota_p:\widehat{\mathbf G}_m\longrightarrow\widehat E_1$ and write $z_E(\iota_p(X))=\Omega_1\log(1+X)$; $\Omega_1$ is a unit. For a primitive $p$-th root $\zeta$, put $T=\iota_p(\zeta-1)$, of exact annihilator $(\pi)$. Let $\omega:\mathbf F_p^\times\to\mu_{p-1}\subset\mathbf Z_p^\times$ be the Teichmüller lift. Define for $1\le j\le3$
$$
 \mathcal G_j=\sum_{a\in\mathbf F_p^\times}\omega(a)^{-j}\zeta^{-a},
 \qquad
 M_j={\Omega_1^j\mathcal G_j\over p}
           \sum_{t\in\mathbf F_p^\times}\omega(t)^j
                     (\partial^j f_d)([t]T).                       \tag{2}
$$
Powers of $\zeta$ are indexed by residues, whereas the brackets on $E_1[\pi]$ denote integer multiplication.

**Theorem.** Put $m=p-1$, $A=m^2/2$, $C=m^2(m-3)/6$, and $U_{d,p}=-4(\bar\lambda\sqrt d)^p\Omega_1^{p-1}(p-1)!$. This last scalar is a unit. Each $M_j$ belongs to $p^2$ times the local integral coefficient ring. The following congruence uses only the first connected division group and derivatives of three fixed orders:
$$
 U_{d,p}c_p(d)\equiv C M_3+(A-3C)M_2+(3C-2A)M_1\pmod {p^4}.       \tag{3}
$$
Excluding the fixed primes from the period/differential comparison and CLS (18), the parity and usual descent hypotheses are checked for these curves in R4 cited above. For these rank-two curves, a nonzero right-hand side implies finiteness of the usual $\Sha(E_d/\mathbf Q)[p^\infty]$ by [CLS, Theorem 2.2 and (34)–(37), pp. 7–10](https://arxiv.org/pdf/0901.3832). In particular $v_p(c_p(d))<4$ precisely when (3)'s right-hand side is nonzero modulo $p^4$. All three individual sums are nonzero at every such prime. Their combination with $M_1$ in (3) has no proved uniform upper valuation here.

## Original integral measure and its two zero moments

The Amice transform $f_d(\iota_p(X))$ defines a bounded integral measure $\mu_d$ on $\mathbf Z_p$. The complete marked divisor is prime to $p$, and no shift $P_b$ reduces to a pole of $v$. Thus translation and the ordinary integral formal isomorphism give an integral expansion, including when we take a finite unramified extension for the marks. Applying $(1+X)d/dX$ to this transform corresponds to $\Omega_1\partial$. Formula (1) gives
$$
 \int_{\mathbf Z_p}x^{n-1}\,d\mu_d
   =-4(\bar\lambda\sqrt d)^n\Omega_1^{n-1}(n-1)!\,c_n(d).          \tag{4}
$$
For nonunits the integrand in (4) has valuation at least $n-1$.

For completeness the zero moments used in (3) concern this particular measure. Put $n_k=1+(p-1)p^k$. Transporting the formal isomorphism through $(x,y)\mapsto(dx,d^{3/2}y)$ gives $\Omega_{d,p}=\Omega_1/\sqrt d$, as the pulled-back differential scales by $d^{-1/2}$. By the one-variable main conjecture and specialization, $H_p((1+p)(1+T)-1)$ in CLS is divisible by $T^2$, since the original Mordell–Weil rank is two. For $n=n_k$, $v_p((1+p)^{n-1}-1)=k+1$. Interpolation in CLS Proposition 2.4, formula (28), gives
$$
 v_p((n_k-1)!\,c_{n_k}(d))\ge 2(k+1).
$$
The ordinary local period and the change of global period are units outside fixed primes. The local Euler factor $1-\psi_d(\mathfrak p)^{n_k}/p$ is a unit for $n_k>1$; since $n_k$ is odd, its primitive Hecke character has the same excluded ramified primes as the original. Thus no unbounded interpolation factor is discarded. These are the bounds already supplied by [CLS, Proposition 2.4, Theorem 2.5, (31)–(33)](https://arxiv.org/pdf/0901.3832) and R3–R4.

On $\mathbf Z_p^\times$ we have $x^{n_k-1}=\exp((n_k-1)\log_p x)$. Its uniform limit as $k\to\infty$ is $1$, and $(x^{n_k-1}-1)/(n_k-1)$ tends uniformly to $\log_p x$. By (4) and the nonunit estimate the integral on units has valuation at least $2(k+1)$ for all large $k$. Taking these two limits successively yields
$$
        \int_{\mathbf Z_p^\times}1\,d\mu_d
          =\int_{\mathbf Z_p^\times}\log_p x\,d\mu_d=0.            \tag{5}
$$
This proof does not require finiteness of the original primary group.

## Precision and the first-division formula

For $x\in\mathbf Z_p^\times$ set $y=x/\omega(\bar x)-1$ and $\ell=\log_p x=\log(1+y)$, so $y,\ell\in p\mathbf Z_p$. For $p\ge7$, the omitted terms of $\exp(m\ell)$ in degree at least four lie in $p^4$ because $r-v_p(r!)\ge4$ for $r\ge4$. Also $\ell^2\equiv y^2-y^3$ and $\ell^3\equiv y^3\bmod p^4$. Equation (5) consequently gives
$$
 \int_{\mathbf Z_p^\times}x^{p-1}\,d\mu_d
     \equiv A\int_{\mathbf Z_p^\times}y^2\,d\mu_d+
             C\int_{\mathbf Z_p^\times}y^3\,d\mu_d \pmod {p^4}.
$$
The nonunit error in (4) for $n=p$ is in $p^{p-1}$. Write $M_0=0$ and $M_j=\int_{\mathbf Z_p^\times}(x/\omega(\bar x))^j\,d\mu_d$. Each $M_j\in p^2$ by expanding $\exp(j\ell)$ and using (5). The binomial expansions of $y^2,y^3$ now prove (3).

To identify these $M_j$ with (2), the exact $j$-th moment on the disk $a+p\mathbf Z_p$ is
$$
 {1\over p}\sum_{b=0}^{p-1}\zeta^{-ab}\,
       \Omega_1^j(\partial^j f_d)([b]T).
$$
Indeed its indicator is the finite additive Fourier projector. Evaluate the differentiated Amice transform at $\zeta^b-1$ in the integral formal disk; invariant differentials transport the derivative, without substituting a torsion logarithm into a complex Taylor series. Multiply by $\omega(a)^{-j}$ and sum over nonzero $a$. The $b=0$ term vanishes as $1\le j\le3<p-1$, and the inner sum at $b\ne0$ equals $\omega(b)^j\mathcal G_j$. This proves (2). Replacing $\zeta$ by $\zeta^h$ multiplies the Gauss factor and the torsion sum by reciprocal units. In particular (2) includes its phase and all original marks.

## The three individual sums

For $j=2,3$, put $n=j+1$. Under any complex embedding identify the image of $T$ with $\beta u/\pi$, for $u\in(\mathbf Z[i]/\pi)^\times$, taking the conjugate prime and marking if the embedding conjugates $i$. View $\omega$ on $\mathbf Z[i]/\pi$ via its identification with $\mathbf F_p$. Since $j\ge2$, the antiholomorphic correction to $E_1^*$ disappears after differentiating the original identity $v(P)=-E_1^*(P)-E_1^*(T_0-P)$. Writing $E_n(P)=\sum_{\gamma\in\beta\mathbf Z[i]}(P+\gamma)^{-n}$, we get
$$
 \sum_{t\ne0}\omega(t)^j(\partial^j f_d)([t]T)
  =-4(-1)^j j!\sum_{b,t\ne0}^{*}\gamma_b\omega(t)^j E_n(P_b+[t]T),          \tag{6}
$$
where the star sums over all retained $b$ and over $t\in\mathbf F_p^\times$. The two terms coincide after $P_b\mapsto T_0-P_b,\ t\mapsto-t$, including the derivative sign. In particular no choice of half of the original divisor is involved.

The numerator of $P_b+[t]T$ with denominator $d\bar\lambda\pi$ is $\pi(1+\bar\lambda b)+d\bar\lambda u t$. The CRT and the primary choice of $\pi$ turn the last sum in (6) into
$$
 \left({d\bar\lambda\pi\over\beta}\right)^n
 \left({p\over d}\right)\omega(d\bar\lambda u)^{-j}
 \sum_{\substack{\alpha\ {\rm primary}\\ \gcd(\alpha,d\pi)=1}}
       \left({N\alpha\over d}\right)\omega(\alpha\bmod\pi)^j\alpha^{-n}.
                                                                    \tag{7}
$$
Each odd Gaussian ideal has exactly one primary generator. Thus (7)'s inner sum has an absolutely convergent nonzero Euler product, since $n>2$. The upper and lower bounds from the absolute Euler products depend only on $n$; removing primes and changing unitary finite characters does not affect their uniformity. Together with $|\pi|=\sqrt p$ and $|\mathcal G_j|=\sqrt p$ this yields, for the **algebraic** expression $A_{j,d,p}=M_j/\Omega_1^j$ given by (2) with that factor removed,
$$
                  |A_{j,d,p}|\asymp_d p^{j/2}\qquad(j=2,3)       \tag{8}
$$
at each complex embedding. Indeed a Galois automorphism changes the generator $u$, the primitive root $\zeta$, the faithful character $\omega$, and possibly the choice of the prime over $p$; the old CM marked orbit changes by its fixed quadratic sign (or its conjugate). The same argument applies to each conjugate. This proves the claimed individual nonvanishing. The chosen $p$-adic place still has $v_p(A_{j,d,p})\ge2$. The tame character values, first division point and Gauss sum lie in fields varying with $p$; divisibility at that place supplies no norm divisibility at all primes over $p$.

For $j=1$, the series in (7) is at its boundary of absolute convergence. Interpret $E_1^*(P)$ as the continuation of
$$
  K_1(P,0,s)=\sum_{\gamma\in\beta\mathbf Z[i]}
      \overline{P+\gamma}\,|P+\gamma|^{-2s}
$$
at $s=1$, for $P$ off the lattice. In its absolute convergence domain, termwise $\partial_P K_1(P,0,s)=-sK_2(P,0,s+1)$; continuation gives this identity at $s=1$. Here $K_a$ uses $\overline{P+\gamma}^{\,a}$ in the numerator. The continued derivative is legitimate at $w=0$ as well: in the two theta integrals over $[1,\infty)$ in (27), the terms and their $P$-derivatives have Gaussian decay on compact subsets away from the lattice (the zero dual-lattice term for $a=1$ is zero). This also follows by differentiating the continued theta integral for $K_1(P,0,s)$ there. See [Bannai–Kobayashi–Tsuji, Proposition 2.2, (27), and Appendix A, Lemma A.1, pp. 21–22, 51](https://arxiv.org/pdf/0711.1701).

Now do the same finite CRT changes of variables for $\Re(s)>1$ in the $K_2(P,0,s+1)$ sum and continue to $s=1$. With $S$ the primes of $I=\mathbf Q(i)$ dividing $2d\pi$, its last factor at $s=1$ is $L^S(1,\chi)$, where on a primary generator
$$
 \chi((\alpha))=\left({N\alpha\over d}\right)
             \omega(\alpha\bmod\pi)\,{\bar\alpha\over\alpha}.
$$
Indeed $\bar\alpha^2|\alpha|^{-2(s+1)}=(\bar\alpha/\alpha)(N\alpha)^{-s}$. All prefactors from (6), (7) remain nonzero at $s=1$. Both $L^S(s,\chi)$ and $L^S(s,\chi^2)$ are holomorphic at 1: split each series into the finite congruence cosets modulo $d\bar\lambda\pi$, obtaining finite linear combinations of $K_2$ and $K_4$, respectively, with harmless scaling factors. Holomorphy for positive index is Proposition 2.2. For real $s>1$, expand the logarithms of their Euler products. The inequality $3+4\cos\theta+\cos 2\theta=2(1+\cos\theta)^2\ge0$, applied at every unramified prime power, gives
$$
 (\zeta_I^S(s))^3\, |L^S(s,\chi)|^4\,|L^S(s,\chi^2)|\ \ge 1 .
$$
At 1 the zeta function has a simple pole, and the last factor is bounded. A zero of the middle $L$-function would force the product to tend to zero. Thus $A_{1,d,p}\ne0$, and (8)'s two-sided uniform estimate has been proved only for $j=2,3$.

## Opposite inertia and a period-free necessary condition

Let $F=\mathbf Q(i,E_1[8d])$, a fixed field containing all the old marks and the coefficients of $f_d$. We can increase the excluded fixed finite set to include its ramified primes. Embed $\overline{\mathbf Q}$ in $\overline{\mathbf Q}_p$ now at the **opposite** prime $\bar\pi$ of $I$. There the differential of $[\pi]$ is a unit, so its kernel on the good elliptic scheme is finite étale. Inertia fixes $E_1[\pi]$, the old marks, and $\mu_{p-1}$. Its action on $\zeta_p$ is the full $\mathbf F_p^\times$, since the local base is unramified and $\mathbf Q_p(\zeta_p)/\mathbf Q_p$ is totally ramified of degree $p-1$. Thus $A_{j,d,p}$ has the actual inertia orbit
$$
 \{\,\omega(h)^j A_{j,d,p}:h\in\mathbf F_p^\times\,\},
 \qquad \#\operatorname{Orb}={p-1\over\gcd(j,p-1)}.                \tag{9}
$$
Here all three scalars are nonzero. Their algebraic degrees grow even though $j$ is fixed. The ordinary period and (3) still live at the original selected place. In particular (9) does not give an action on (3) that fixes its $p$-adic period.

The period-free quotient
$$
        R={A_{1,d,p} A_{3,d,p}\over A_{2,d,p}^2}
         ={M_1 M_3\over M_2^2}\ \in F(\mu_{p-1})^\times           \tag{10}
$$
does descend past the first-division and Gauss extensions. Indeed a Galois automorphism fixing $F(\mu_{p-1})$ sends $T$ to $[a]T$ and $\zeta$ to $\zeta^b$ for $a,b\in\mathbf F_p^\times$. By reindexing the two sums in (2) it multiplies $A_{j,d,p}$ by $\omega(b/a)^j$, whose total exponent in (10) vanishes. The field $F(\mu_{p-1})$ can still vary with $p$.

At the original place put $I_r=\int_{\mathbf Z_p^\times}(\log_p x)^r\,d\mu_d$. We have $I_r\in p^r$ and $I_0=I_1=0$. For $k=m,1,2,3$, with $M_m=\int_{\mathbf Z_p^\times} x^m\,d\mu_d$, the exponential expansion gives
$$
 M_k\equiv {k^2\over2}I_2+{k^3\over6}I_3\pmod{p^4}.
$$
If $v_p(c_p(d))\ge4$, then $M_m\equiv0\pmod{p^4}$ by (4). Since $m=p-1$ is a unit, elimination yields
$$
 M_j\equiv {j^2(j-m)\over6}I_3\pmod{p^4} \quad(j=1,2,3).         \tag{11}
$$
All three individual sums then have valuation at least 3. If $v_p(I_3)=3$, the first digits $p^{-3}M_j\bmod p$ are in the ratio $1:6:18$, and the algebraic quotient in (10) satisfies $R\equiv 1/2\bmod p$ at this same place. If $I_3\in p^4$, (11) instead gives $M_j\in p^4$ for all three, and does not justify dividing their residues. For example the contrapositive gives an original CLS success whenever one $v_p(M_j)=2$, or whenever $v_p(M_2)=3$ and $R\not\equiv1/2\bmod p$ (including nonintegral $R$). No infinitude of these alternatives has been proved.

The finite formula concerns the natural weight-$p$ CLS value. In terms of the ordinary polylogarithm measure the fixed test weights $j$ are accompanied by the varying characters $\omega^{-j}$, of order $(p-1)/\gcd(p-1,j)$. For comparison the syntomic torsion-specialization theorem concerns extension coordinates in finite stages of a pro-object with graded pieces $\operatorname{Sym}^r H$; see [Bannai–Kobayashi–Tsuji, Lemmas 4.20, 4.22 and Theorem 4.23](https://arxiv.org/pdf/0711.1701). Formula (3) retains the ordinary period, the first division group and the three different tame weights. A comparison of their *combined* integral residue with a Frobenius trace of a fixed pure motive, or a proof that this combined residue survives for infinitely many $p$, is still open in this argument.
