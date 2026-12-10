# The active children of the physical Hankel measure from one integrally corrected theta layer

Let $\mathcal F\in\mathcal O[[T]]$ be the bounded ratio for the actual target and rank-zero reference in the [native Hankel comparison](2026-12-10-a-quadratic-upper-bound-for-the-actual-hankel-numerator-ideals-from-a-cyclotomic-pole-of-the-native-measure.md). We work at a good marked prime outside the fixed normalization set. The coefficient DVR is unramified, with $v(p)=1$. Use $X=1+T$ and the physical coordinate on the principal group $\mathbf Z_p$. Suppose the usual primary group is infinite, so the mass and first moment of the ratio measure $\mu$ are zero. This note relates the first active depth and its active parent count to one invariant of the true target numerator. At inert primes this invariant has an integral extraction from a single full, oriented, finite quaternionic theta layer.

For $n\ge0$, $N=p^n$, put
$$
 \omega_n=X^N-1,\qquad
 \mathcal B_n=\mathcal O[[T]]/(\omega_n^2)
              =\mathcal O[X]/((X^N-1)^2).
$$
The equality uses monic distinguished division in $T$. Write $f_n$ for the image of $\mathcal F$. If $f_n\ne0$, let $\kappa_n$ be the largest integer $k$ for which $f_n\in p^k\mathcal B_n$ and put
$$
 \lambda_n=\operatorname{ord}_T(\overline{p^{-\kappa_n}f_n})
                    \quad\text{in }k[T]/(T^{2N}),\qquad 0\le\lambda_n<2N.
 \tag{1}
$$
Here the order is the least nonzero exponent, not a choice of a generator for a local eigenline. Multiplication by a bounded Iwasawa unit preserves $f_n=0$, $\kappa_n$ and $\lambda_n$: the quotient is finite free, and a residual unit has order zero at $T=0$. Inversion $X\mapsto X^{-1}$ also preserves both numbers. Thus the physical numerator gives exactly the same invariants when its actual marked denominator is a unit. The split statement applies to the bounded units-only measures with their original ordinary Euler normalization; it does not remove the inner-ball error from the finite positive-weight ratio.

Let $\lambda=\operatorname{ord}_T(\bar{\mathcal F}_0)$, where $\mathcal F_0$ is obtained by dividing the nonzero full series by the largest common power of $p$. If $\lambda<2N$ then $\kappa_n$ equals that global common valuation and $\lambda_n=\lambda$. At larger $\lambda$ the finite two-jet reading (1) can differ and retains the actual information.

## The digit estimate on the true measures

For $0\le j<N$ write
$$
 m_j=\int_{j+N\mathbf Z_p}d\mu,\qquad
 e_j=\int_{j+N\mathbf Z_p}\frac{t-j}{N}\,d\mu .
$$
In $\mathcal B_n$, where $\eta=X^N-1$ satisfies $\eta^2=0$, there is the exact expansion
$$
             f_n=\sum_{j=0}^{N-1}X^j(m_j+e_j\eta).
 \tag{2}
$$
Indeed $X^{j+Nu}=X^j(1+u\eta)$ there for every $u\in\mathbf Z_p$, first for nonnegative integer $u$ and then by continuity. The $2N$ indicated basis elements are an integral basis by monic division. Since $\int_{j+N} t\,d\mu=jm_j+N e_j$, (2) vanishes precisely when both original lower moments vanish on every depth-$n$ disk. In particular the first active depth $h$ in the [simultaneous-disk estimate](2026-12-10-simultaneous-active-disks-in-the-full-determinantal-ideal-of-the-ordinary-and-signed-hankel-ratios.md) is the first $n$ with $f_n\ne0$. It is finite since a nonzero bounded measure cannot have zero mass on every compact open disk. At $d=p^{h-1}$ one has
$$
       2d\le\lambda,\qquad
       2d\le\lambda_h<2pd,\qquad
       h\le 1+\lfloor\log_p(\lambda/2)\rfloor .
 \tag{3}
$$
In fact $f_{h-1}=0$ gives divisibility of $\mathcal F$ by $(X^d-1)^2$ in the integral Iwasawa ring, which persists upon division of a common power of $p$ by monic division. For the finite normalized $p^{-\kappa_h}f_h$ use the projection to the torsion-free $\mathcal B_{h-1}$ to see that its projection remains zero. In the residual truncated ring the required divisor is $T^{2d}$.

Write $\lambda_h=d b+\gamma$, with $0\le\gamma<d$, and write the base-$p$ digits of $\gamma$ as $\gamma_i$ for $0\le i<h-1$. For the number $s$ of genuinely active parents modulo $d$ we have
$$
                 s\ge\prod_{i=0}^{h-2}(\gamma_i+1).
 \tag{4}
$$
The empty product is one. More precisely, the proof gives a family of active parents in which at depth $j\le h-1$ there are at least $\prod_{i<j}(\gamma_i+1)$ occupied prefixes, each of the selected prefixes having at least $\prod_{j\le i<h-1}(\gamma_i+1)$ selected full descendants. All statements concern characteristic-zero activity.

To verify (4), express the unique representative in (2) by grouping $X$ powers modulo $d$. After normalization and reduction it has the form
$$
           \sum_{A=0}^{d-1} X^A G_A(X^d-1),\qquad \deg G_A<2p .
$$
Grouping in this way is an integral change of basis. A nonzero $G_A$ implies that at least one of the children of this particular $A$ has nonzero original mass or first moment by (2). In characteristic $p$, $X^d-1=T^d$. With $b_0=\min_A\operatorname{ord}G_A$, read the coefficients of degree $b_0$ in the $G_A$ as $c_A$. Then $C(X)=\sum_{A<d}c_A X^A$ is nonzero of degree $<d$. The full order is $db_0+\operatorname{ord}_{X=1}C$, so $b_0=b$ and $\operatorname{ord}_1 C=\gamma$.

For any polynomial of degree $<p^v$ with exact multiplicity $\gamma$ at one, its monomial support has at least $\prod(\gamma_i+1)$ entries. Split it as $\sum_{a<p}X^a C_a(X^p)$. For the least multiplicity $u$ among the nonzero $C_a$ at one, retain the leading coefficients $\xi_a$ at that degree. As above the total order is $pu+\operatorname{ord}_1(\sum_{a<p}\xi_a X^a)$. Thus the latter order is $\gamma_0$ and $u=\lfloor\gamma/p\rfloor$. A degree-$<p$ polynomial of multiplicity $\gamma_0$ must have at least $\gamma_0+1$ nonzero monomials: the ordinary binomial-coordinate Vandermonde on any at most $\gamma_0$ distinct indices has full column rank in its first such number of rows. On those surviving residues apply the same argument to $C_a$ and iterate. This proves both assertions, including the counts within their selected prefixes. Algebraically the bound is sharp, as $(X-1)^\gamma$ shows by its digit factorization. Other data of the specific section might strengthen it.

Combining with the true positive tail gives
$$
 \limsup_m \frac{v_{\mathfrak p}J_m(L)}{m^2}
       \le
 \frac{p^{h-1}\tau+(p^{h-1}-1)/(p-1)}
      {\prod_{i<h-1}(\gamma_i+1)},\qquad \tau=1+v_pL .
 \tag{5}
$$
Only the first active level and the genuine finite numerator invariant enter this estimate. In particular the assertion on $s$ does not require multiplication by the reference to preserve a list of individual parent masses.

## Recovering the invariant from the original inert quaternionic layer

Use the oriented signed comparison at a good admitted inert $p$; retain its integral units, including the unit comparing the true target and the true reference. Write $\tau_0$ for the finite group generator corresponding to $X$ in that source. Put
$$
 \Psi_H=(X-1)\prod_{1\le i\le H}\Phi_{p^{2i-1}}(X),
 \qquad P_H=\prod_{1\le i<H}\Phi_{p^{2i}}(X),
 \qquad P_H\Psi_H=X^{p^{2H-1}}-1 .
$$
At even vertex depth $2H$ and principal group of order $p^{2H-1}$ the actual unnormalized coefficient polynomial $b_H$ of the [oriented toric comparison](2026-12-10-the-two-oriented-toric-old-lines-and-the-complete-mellin-transform-of-the-fixed-coefficient-144-vector.md) is $P_H a_H$ in the full finite group ring. Its integral $a_H\bmod\Psi_H$ is the image of a bounded unit times the native numerator or its inversion, with the original reference unit included when written in ratio form. Here only this already identified native row is used. To recover $a_H$ first use this exact divisibility in $\mathcal O[X]/(P_H\Psi_H)$: multiplication by the monic $P_H$ identifies $\mathcal O[X]/(\Psi_H)$ with its principal ideal there. In particular there is no division by a zero divisor on a lower layer.

In the target $\mathcal B_n$ every integer $\ell>n$ gives exactly
$$
 \Phi_{p^\ell}(X)
      =\sum_{j=0}^{p-1}(1+\eta)^{j p^{\ell-1-n}}
      =p\left(1+\frac{p-1}{2}p^{\ell-1-n}\eta\right) .
 \tag{6}
$$
The factor in parentheses is a unit. Consequently every lift ambiguity from $a_H\bmod\Psi_H$ has image divisible in the whole $\mathcal B_n$ by at least $p^{H-\lfloor(n+1)/2\rfloor}$ whenever the exponent is nonnegative. The remaining factors in $\Psi_H$ are retained and integral. For $f_n\ne0$, taking
$$
                       H\ge\lfloor(n+1)/2\rfloor+\kappa_n+1
 \tag{7}
$$
therefore recovers both $\kappa_n$ and the exact order $\lambda_n$ by a single corrected raw theta layer: apply (2) and (1) to the image of any lift, with the known unit or inversion immaterial. Equivalently, one can increase $H$ until a nonzero digit is found before the guaranteed error, without assuming $\kappa_n$ known in advance. If the finite reading remains zero modulo the currently proved precision it gives only a lower bound on its valuation.

At primitive characters the integral Pollack factor, the bounded theta comparison unit and the inversion convention are all present in this procedure. Neither a unit of one raw coefficient on a fine cylinder nor fixed-prime equidistribution gives a uniform value of $H$ in (7), a bound on the digits of $\gamma$, or a positive lower bound for their product divided by $d$ as $p$ varies. Those would be further arithmetic information on this particular curve.