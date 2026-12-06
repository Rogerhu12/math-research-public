# Seven full pure critical values give a rational test for the second supersingular coordinate

**Proved intermediate result.** The infinitude target remains open.

Let $d=137,219,\ p\equiv3\bmod4$ be sufficiently large and good for the fixed data, $q=p^2,\ m=q-1,\ K=\mathbf Q_{p^2}$. Write $D_d=\dim_{\mathbf F_p}\mathrm{Sel}_p(E_d/\mathbf Q)$. Use the actual odd Robert quotient, its old trace and twelfth power, Gaussian conductor generator $f_d$, integer smoother $v>1,\ v\equiv1\bmod f_d$, and original real period $\Omega_d^+=\Omega/\sqrt d$. In the invariant logarithm $z$ normalized by the minimal Néron differential use the precise coefficients of the original raw Coleman unit $f$,
$$
 h_k=[z^{k-1}]\,\frac{d}{dz}\log f(\exp_E z).
$$
Use [the original full Robert source](R102-supplement-the-cyclotomic-action-on-the-three-original-moment-rows.md) and [the second integral local coordinate](R102-the-second-integral-local-coordinate-and-the-complete-degree-two-test.md). For odd $k>2$ the same complete lattice evaluation as in (5) of [the integral mixed-row result](R102-supplement-the-integral-mixed-coleman-row-and-critical-carry.md), now with zero transverse differentiation, is
$$
 h_k=24(v^2-v^k)(f_d/\Omega_d^+)^k L(\bar\psi_d^k,k).                \tag{1}
$$
It follows by the logarithmic derivative of the translated Robert function, the full old ray sum, and its smoothing. The complex lattice sum converges absolutely for these exponents. The factor 24 comes from the twelfth power and the odd quotient. The complete Hecke L-function is used in (1); neither an old Euler factor nor the good inert Euler factor is removed. At $k=1$ the original central value vanishes; it is not needed in the finite formula below.

For $n=1,p$ define
$$
 T_n=\sum_{j=0}^3 (-1)^{3-j}
 \binom{n+jm-1}{3-j}\frac{p^j}{n+jm}\,h_{n+jm},\qquad
 W_{d,p}=\frac{\overline{T_1}-(1+p)T_p}{p\bar f_d}.                \tag{2}
$$
The bar on an algebraic coefficient is Gaussian conjugation. The binomial coefficient of $h_1$ vanishes. Thus the seven exponents are $q,2q-1,3q-2,p,q+p-1,2q+p-2,3q+p-3$. Here these are Hecke-character exponents and highest-critical indices, with associated modular weights one higher. We prove
$$
 W_{d,p}\in\mathbf Q,\qquad
  W_{d,p}\equiv R(z_{d,1})/\bar f_d\pmod{p^3\mathcal O_K},
 \quad
 v_p W_{d,p}\le2\ \Longrightarrow\ 
           \Sha(E_d/\mathbf Q)[p^\infty]=0 .                        \tag{3}
$$
Each $W_{d,p}$ is nonzero in characteristic zero for all sufficiently large $p$. As a result $W_{137,p}^2+W_{219,p}^2$ is a strictly positive rational number with valuation $2\min_d v_p W_{d,p}$. A valuation below six suffices for at least one original row. No horizontal upper estimate of that valuation is implied.

## Matching the physical and Lubin–Tate coordinates

In the minimal equation take $\tau=-x/y_E$, so that the Néron differential has leading term $d\tau$. Supersingularity and $a_p=0$ give $\mathrm{Fr}_p^2=[-p]$ on the special fibre, whence $[-p]_E(\tau)\equiv\tau^q\bmod p$ as a series, with characteristic-zero linear coefficient $-p$. Set $g(T)=-pT+T^q$. There is a unique strict integral series $u(T)$ with $u(g(T))=[-p]_E(u(T))$: at coefficient $T^k,\ k\ge2$, the new denominator is $(-p)^k+p$, of valuation one. The previously known integral terms give a numerator divisible by $p$, since the $q$-power map commutes with every residual polynomial over $\mathbf F_q$. The inverse series is integral as $u'(0)=1$. The unique solution with derivative $i$ also gives $u(iT)=[i]_E u(T)$. In characteristic zero, the normalized logarithm $L(T)$ of $g$ equals $\log_E(u(T))$: they have derivative one and obey $L(g)=-pL$. Thus the $h_k$ in (2) carry no separately chosen $p$-adic period. In particular (1) gives their absolute relative normalization across weights. On a prescribed first primitive division point take its $u^{-1}$-coordinate $t$, so $t^m=p$, and take the unramified involution over $\mathbf Q_p$ fixing $t$. It induces Gaussian conjugation on $K_0=\mathbf Q(i)$. Choosing a different first primitive point changes the physical marking; the displayed calculations use the original point throughout.

Write $a_k=[T^{k-1}](d/dT)\log f(u(T))$, using the integral Coleman unit on the physical disc. These coefficients are integral. In the logarithm of $g$ the only exponents allowed are $1\bmod m$, by the actual Teichmüller action. Write $L(T)=T+\lambda T^q+\mu T^{2q-1}+\nu T^{3q-2}+\cdots$. Then
$$
 \lambda=-\frac1{p-p^q},\qquad v_p(\mu),v_p(\nu)\ge q-3.            \tag{4}
$$
Indeed the coefficient equations for $\mu,\nu$ divide by a number of valuation one. The former takes $\lambda q(-p)^{q-1}$ in the numerator; the latter takes $\lambda\binom q2(-p)^{q-2}$ and $\mu(2q-1)(-p)^{2q-2}$. No further logarithm coefficient enters the prefix considered here.

## The first-layer computation

In the local two-coordinate result let
$A=t^{-p}e_{\omega^p}^{\rm field}\log z_{d,1}$,
$B=\overline{t^{-1}e_\omega^{\rm field}\log z_{d,1}}$,
and $R=(B-(1+p)A)/p$. The projectors are applied on the actual raw field unit, before scalar extension. The series of the raw logarithm converges on every strict subdisc because each derivative coefficient $a_k$ is integral. For $n=1,p$, evaluation on the actual first division orbit gives precisely
$$
 t^{-n}e_{\omega^n}^{\rm field}\log z_{d,1}
   =\sum_{l\ge0}\frac{p^l a_{n+lm}}{n+lm}.                         \tag{5}
$$
The constant logarithm disappears. Every term with $l\ge4$ is in $p^4\mathcal O_K$ for $p\ge11$. For $4\le l\le6$ inspect $n-l\bmod p$. For $l\ge7$, $p+l(p^2-1)<p^{l-3}$, as follows already at $l=7$ and then inductively. This bounds each denominator including those divisible by powers of $p$.

For $l\le3$, set $N=n+lm$ and substitute $z=L(T)$. Up to the terms from $\mu,\nu$, division by $N$ gives exactly
$$
 \frac{a_N}{N}=\sum_{b=0}^l
 \frac1{N-bm}\binom{N-bm}{b}\lambda^b h_{N-bm}.
$$
This is coefficient extraction in the primitive $\sum h_j L(T)^j/j$. The omitted terms are harmless modulo $p^4$, also after multiplication by $p^l$. To bound their loss, induction in $l\le3$ gives $v_p h_{n+lm}\ge-l$. Indeed in the undivided derivative formula the coefficient multiplying $h_{N-bm}$ is integral times $\lambda^b$: for $b>0$ use $(N/b)\binom{N-bm-1}{b-1}$, with $b$ a unit. In the exact substitution the terms from (4) contain at most one accompanying $\lambda$ and integral factors with possible division by at most $p^2$ from the primitive; they have positive valuation more than enough for the induction and for the bound $p^4$. Every index here has valuation at most two (the only exceptional large denominator is $n+m=q$ for $n=1$).

Regroup the truncated expression by $j=l-b$, and replace $p\lambda$ by $-1\bmod p^{q-1}$, retaining the same $p^4$ accuracy by the preceding estimates. The weight for $h_{n+jm}$ contains the sum $\sum_{b=0}^{3-j}(-1)^b\binom{n+jm}{b}=(-1)^{3-j}\binom{n+jm-1}{3-j}$. This proves (5) equals $T_n\bmod p^4$, and proves the congruence of (3). The local two-coordinate theorem gives $v_p R(z_{d,1})\ge D_d-1$; the parity theorem and Cassels–Tate pairing give the asserted conclusion when $v_p W_{d,p}\le2$.

The old trace in (1) defines the logarithmic differential over $K_0$. More explicitly, the complete old Galois orbit gives the divisor and rational differential over $K_0$, the odd ratio is formed over $K_0$, and its normalization scalar disappears under differentiation. Consequently $h_k\in K_0$. Since the real curve has real conjugate-paired Euler factors, (1) gives $h_k/f_d^k\in K_0\cap\mathbf R=\mathbf Q$. The conductor ideal of the rational CM curve is conjugation invariant, so $\bar f_d/f_d\in\mu_4$. Both $m$ and $p+1$ are divisible by four. It follows term by term that $\bar T_1/\bar f_d$ and $T_p/\bar f_d$ are rational. To see characteristic-zero nonvanishing, write $b=v|f_d|/\Omega_d^+>1$. Indeed the real positive period for $E_1$ is bounded by $2\pi$, for example by the usual real period integral and comparison with $\int_0^1dt/\sqrt{t(1-t)}$; $\Omega_d^+=\Omega/\sqrt d$. The absolutely convergent Hecke series gives $L(\bar\psi_d^k,k)\longrightarrow1$ as $k\to\infty$, by dominated convergence applied to $\sum_{\mathfrak a\ne1}(\mathrm N\mathfrak a)^{-k/2}$. Thus $|h_k|/(24b^k)\to1$. The single term of exponent $p+3m$ has nonzero coefficient; all other exponents are at most $1+3m$. The ratios of the seven rational combinatorial weights in (2) to the top weight have polynomial growth in $p$. The sum of magnitudes of the other terms divided by the top magnitude is $O_d(p^{C}b^{-(p-1)})$; hence the top term cannot cancel for large $p$.

The same phase calculation also holds for the full convergent first-layer expressions: $L(T)$ has rational coefficients and only degrees $1\bmod m$, so substitution preserves the Gaussian phase of every $h_{n+lm}$. Formula (5) then shows $F(z_{d,1})/\bar f_d,\ R(z_{d,1})/\bar f_d\in\mathbf Q_p$. This is a statement about the original two local rows in their fixed physical frame. It adds no bound on their valuations.

## A higher congruence between the weights $p$ and $p^2$

For the same two original sources,
$$
               \overline{h_q}-h_p \ \in\ p^{D_d+1}\mathcal O_K,
               \qquad h_p,h_q\in p^{D_d}\mathcal O_K.               \tag{6}
$$
Here is an integral argument on the entire local unit module. Factor any raw $f(u(T))/f(0)=\prod_{j\ge1}(1-b_jT^j)$ with $b_j\in\mathcal O_K$, by successive coefficient matching. Its ghost coefficients are $a_n=-\sum_{j\mid n}j b_j^{n/j}$. Thus $a_q\equiv\overline{a_p}\pmod{p^2}$, since $b_1^{p^2}\equiv\overline{b_1}^{p}\bmod p^2$ and $b_p^p\equiv\overline{b_p}\bmod p$. Also $\bar a_1\equiv a_p\bmod p$. By (4), $h_p=a_p,\ h_1=a_1,\ h_q=a_q-q\lambda a_1$, and $-q\lambda\equiv p\bmod p^2$. Therefore
$$
   H=(\overline{h_q}-(1+p)h_p)/p^2
$$
is integral on raw units. Take the coefficient Frobenius before extending $H$ linearly over $\mathcal O_K$. Its two numerator terms on the $\chi=\omega^p$ branch have respective principal characters $\rho'(\gamma)=\bar\gamma^{q}$, $\rho(\gamma)=\gamma^p$. Both send $\mathfrak m$ into $(p)$, and $\rho'-\rho$ sends $\mathfrak m^a$ into $(p^{a+1})$ for $a\ge1$: the difference on a principal generator minus one is divisible by $p^2$, and it is zero on coefficient-ring constants. For any coefficient $b$ and local unit $u_0$,
$$
 H(bu_0)=\rho'(b)H(u_0)+(1+p)\frac{\rho'(b)-\rho(b)}{p^2}\,h_p(u_0).
$$
In the original signed-minor expansion $b_i\in\mathfrak m^{G-1}$, where $G=D_d,D_d+1$. If $G=D_d$, every column has $h_p(u_i)\in p\mathcal O_K$ by the genuine finite local condition. If $G=D_d+1$ its extra coefficient power pays the same digit. Hence $v_pH(z_d)\ge D_d-1$, and (6) follows from the genuine weight-$p$ bound. In particular, if $h_p,h_q\in p^4\mathcal O_K$ but $\overline{h_q}-h_p\notin p^5\mathcal O_K$, then $D_d<4$; the same parity argument forces vanishing of the original usual $p$-primary group.

For the $137$ row, mother R1082, [the weight-$p^2$ arithmetic-point calculation](../../../rank2-sha-infinitely-many-p/results/R1082-the-value-of-weight-p-squared-and-the-leading-digit-of-the-true-arithmetic-point-second-derivative.md) (blob e8754e1da56da20fbd696962e85fd081734905be), already identifies $h_q/p^2\bmod p$ with the second arithmetic-point digit, and [the three mixed critical values](../../../rank2-sha-infinitely-many-p/results/R1082-three-mixed-gaussian-critical-values-of-linear-weight-read-the-first-digit-at-weight-p-squared.md) (blob 97f4b943ce29f9d81e288af5cc3003c336de25bf) compute that same digit. Formula (6) identifies it, with conjugation in the common physical frame, with the digit of $h_p$. These tests of the first digit cannot be counted independently. The seven-value rule retains the full third-power congruence on the other integral first-layer coordinate.