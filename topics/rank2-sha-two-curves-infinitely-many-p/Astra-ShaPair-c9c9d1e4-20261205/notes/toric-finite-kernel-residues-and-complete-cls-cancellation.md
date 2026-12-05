# Finite ordinary kernel moments at a fixed old residue

For $d=137,219$, an exact characteristic-zero residue computes all powers of the additive coordinate on the **specified finite** étale kernel. Applied to the two-digit test in R38, the old-point jet orders are at most three, even at the origin. We identify the surviving moment after the four moving orders in the other variable are combined.

Use $p=\pi\alpha$ with $\pi$ connected, $\alpha=\bar\pi$, $m=p-1$, $\delta=d(1+i)^3$, and the square lattice $\Lambda$ for $E:y^2=x^3-x$. Write $U(z)=\zeta_\Lambda(z)-\bar z/\mathcal A$, $\mathcal A=\operatorname{area}(\Lambda)/\pi_{\mathbf R}$, $Y(W)=\pi U(W)$, and $k_b(z)=\zeta_\Lambda(bz)-\bar b\zeta_\Lambda(z)$. Keep the actual $P=P_b\in E[\bar\delta]$ and signs $\gamma_P$. All retained marks are nonzero. The fixed functions $g_{r,P}$ of [053b R12](../../Astra-ShaPair-053b0974-20261205/results/R12-centered-gaussian-harmonic-test-for-original-cls-digits.md) have poles of order at most $r+1$ at $E[\delta]$. Translation by $D\in E[\delta]$ multiplies them by $\langle\bar\delta P,D\rangle$. Put $P'=[\pi^{-1}]P$ on the old group. Write $\Theta_{-P',0}(T,v)=e^{\bar P'v/\mathcal A}\Theta(T-P',v)$.

### Exact finite-kernel differential

For $n\ge0$ put
$$
 D_{n,\alpha}(z)=\alpha(-1)^n n![T^n]e^{-\pi\zeta_\Lambda(z)T}
                                              \Theta(\alpha z,T)\,dz.
$$
It is elliptic in $z$ by cancellation of multipliers. Equivalently its coefficient is $\alpha(-1)^n n![T^n]e^{k_\alpha(z)T}\Xi(\alpha z,T)$, where $\Xi(Z,T)=e^{-\zeta_\Lambda(Z)T}\Theta(Z,T)$ has rational elliptic coefficients by [Bannai–Furusho–Kobayashi, Definition 3.5 and Proposition 3.7](https://www.math.nagoya-u.ac.jp/~furusho/paper/BFK.pdf). At any $W\in E[\alpha]-\{O\}$,
$$
                       \operatorname{Res}_{W}D_{n,\alpha}=Y(W)^n.             \tag{1}
$$
Indeed at $z=W+w$ the multiplier of $\alpha W$ contributes $e^{\pi\bar W T/\mathcal A}$. The exponent becomes $-Y(W)T-\pi(\zeta(W+w)-\zeta(W))T$ and the principal term of $\Theta(\alpha w,T)$ is $1/(\alpha w)$. Coefficient extraction is valid since $\Theta(v,T)-1/v-1/T$ is holomorphic at the double origin. These kernel poles are simple. The only other possible pole is $O$, where $e^{-\pi\zeta(w)T}$ must be kept. Thus the moment with any rational factor regular on the nonzero kernel is minus the sum of the residues at $O$ and its other poles.

The version incorporating $[\delta]$ and its full old pole orbit is
$$
 \boxed{
 G_{r,P}(T):=\sum_{W\in E[\alpha]-\{O\}}g_{r,P}(W)e^{-Y([\delta]W)T}
 =-\alpha\delta\operatorname{Res}_{w=0}
       g_{r,P}(w)e^{-\pi\zeta_\Lambda(\delta w)T}
                              \Theta_{-P',0}(T,\delta\alpha w)\,dw .}         \tag{2}
$$
Apply the residue theorem coefficientwise to $\alpha g_{r,P}(z)e^{-\pi\zeta(\delta z)T}\Theta(\alpha z,\bar\delta T)\,dz$. Its multipliers cancel and its residues at the nonzero kernel points give the left side. All other poles lie at $D\in E[\delta]$, disjoint from the nonzero kernel for large $p$. Let $D'=[\alpha]D$. At $z=D+w$, the factor $e^{-\pi\zeta(\delta w)T}$ is common since $\delta D$ is a period. Combining the other period multiplier for $\alpha D-D'$ leaves $e^{-\bar D'\bar\delta T/\mathcal A}$. The old sum satisfies
$$
 \sum_D\langle\bar\delta P,D\rangle e^{-\bar D' Z/\mathcal A}\Theta(D'+v,Z)
 =\delta e^{\delta\bar P'v/\mathcal A}\Theta(Z/\bar\delta-P',\delta v).     \tag{3}
$$
In the continued lattice sum for $K_1(Z,D'+v,1)$, the finite transform in $D'$ restricts $\gamma$ to $\bar\delta(-P'+\Lambda)$ because $\langle\bar\delta P,D\rangle=\langle\bar\delta P',D'\rangle$. First work in the absolute domain and continue as in [R36](../results/R36-the-complete-original-quadratic-cls-digit-from-taylor-coefficients.md). At $s=1$ the scalar is $N\delta/\bar\delta=\delta$. Multiplication by $e^{Z\bar v/\mathcal A}$ proves (3), and $Z=\bar\delta T$, $v=\alpha w$ gives (2). In particular the old Fourier transform cancels the pole $1/T$ identically. The right side has $T$ based at the nonzero old point $-P'$.

Compare the bounded-degree pushforwards in [a091 R51](../../Astra-2Sha-a091f83b-20261203/results/R51-fixed-rational-traces-and-the-original-ordinary-first-digit.md) and the limiting array of tame residues for a different Coates–Wiles reading in [421b R68 (10)–(11)](../../Astra-TwoSha-421b40c0-20261203/results/R68-all-depth-original-ordinary-trace-from-fixed-tame-residues.md). Here (1),(2) are exact for every specified finite $\alpha,n$. The complete first-digit polynomial at these old marks has meanwhile been computed in [93e0 R25](../../Astra-ShaPair-93e06dda-20261205/results/R25-single-explicit-elliptic-polynomial-for-the-original-ordinary-digit.md), commit `5ea0f80a5af0f5350dfdbcd86b05ca32a29624c0`; this note makes no claim of priority for eliminating the first-digit moving nodes.

### Two original digits, including the pole at the origin

Use [R38](../results/R38-transport-of-both-cls-digits-at-the-missing-resonant-coefficient.md) at $c=-\kappa/\pi$. Since $-(\mathcal L+c)=Y/(\pi\tau)$, after reindexing by $[\delta]$ the two readings are
$$
 T_s=\pi^s Q_s(\mathcal L-\kappa/\pi)
 =\sum_{W\ne O}\tau([\delta]W)^{-s}\sum_{r=0}^s
    {s\choose r}\pi^rY([\delta]W)^{s-r}g_{r,d}(W),\qquad s=2,3 .
$$
R38 (2) gives, modulo $\pi^2$,
$$
 \binom{T_2/\pi^2}{T_3/\pi^2}
 =\begin{pmatrix}2&-2/(3\kappa)\\9\kappa/2&0\end{pmatrix}
       \binom{Q_2}{\pi Q_3}.
$$
Its determinant is $3$; the two **complete sums** modulo $\pi^4$ recover both original digits. Define
$$
 \sum_{h=1}^{4-r}c_{s,r,h}Z^{h-1}
   =\sum_{i=0}^{3-r}{s/m-1\choose i}(Z-1)^i,\qquad n=hm-r.
$$
Pointwise $\tau^{-s}=\alpha^{-1}Y^{m-s}(Y^m/\alpha)^{s/m-1}$ with principal-unit power. Truncation is integral on the genuine points since $Y^m/\alpha\equiv1\bmod\pi$. Hence
$$
 T_s\equiv\sum_{P,r,h}\gamma_P {s\choose r}\pi^r
        \alpha^{-h}c_{s,r,h}(-1)^n\partial_T^n G_{r,P}(0)\pmod{\pi^4}.       \tag{4}
$$
After multiplication by $\pi^r$, keep just $0\le j\le3-r$ from the exponential in (2). The terms for $\pi^r\partial_T^nG(0)$ are
$$
 -\alpha\delta {n\choose j}(-1)^j\pi^{r+j}\operatorname{Res}_{w=0}
       g_{r,P}(w)\zeta(\delta w)^j\,
       \left.\partial_T^{n-j}\Theta_{-P',0}(T,\delta\alpha w)\right|_{T=0}dw.
                                                                            \tag{5}
$$
[Bannai–Kobayashi, Corollary 2.17](https://arxiv.org/pdf/math/0610163) proves integrality in formal parameters of the translated theta after subtraction of its second-variable pole. The first argument is based at $-P'\ne O$. The second-variable pole is independent of $T$. In an integral formal parameter at $w=0$, $\partial_T$ is an integral invariant derivation, or $\Omega^{-1}(1+X)d/dX$ in the multiplicative chart. Its positive derivatives are integral series regular in $w$. Its zeroth derivative may have a simple pole of integral coefficient. Substitution of $[\delta\alpha]$ has unit linear term. Also $\zeta(\delta w)$ has an integral Laurent series in the same formal parameter with at most a simple pole by R38 (4). Every omitted term in (5) thus has integral residue times $\pi^{r+j}$ for $r+j\ge4$. The sole source of a denominator $1/(n+1)$ from an exponential times $1/T$ was already removed by (3). In a retained term $n-j>0$; the first two factors have total pole order at most $r+1+j\le4$. This needs at most the third jet in $w$ even at the origin. The other order $h(p-1)-r-j$ is still unbounded.

### Cancellation when all four orders are recombined

Let $\beta=\Omega\tau_1$. After subtracting the second-variable simple pole, $\Theta_{-P',0}(\Omega\log(1+X),\delta\alpha w)$ defines a bounded measure $\eta_{P',w}$ coefficientwise in a formal parameter at $w$. The removed term is independent of $X$ and contributes nothing to positive moments or to the measure on units. The derivative in (5) is $\Omega^{-(hm-r-j)}\int x^{hm-r-j}\,d\eta_{P',w}$. Its part from $p\mathbf Z_p$ vanishes at the precision in question. On the units put $Z=(x/\beta)^m\in1+\pi\mathcal O$. Since $\alpha\Omega^m=\beta^m$, the sum over $h$ satisfies
$$
 \sum_h c_{s,r,h} Z^h {hm-r\choose j}
 ={mZ\partial_Z-r\choose j}
 \left[Z\sum_{i=0}^{3-r}{s/m-1\choose i}(Z-1)^i\right]
 \equiv {s-r\choose j} Z^{s/m}\pmod{\pi^{4-r-j}} .
$$
Indeed $j$ differentiations lose at most $j$ factors of $Z-1$. The external $\pi^{r+j}$ pays the loss. The right side vanishes for $j>s-r$. Grouping by $\ell=r+j$ makes the sign $(-1)^\ell$. Apart from the common binomial coefficient, the sum of all old factors is
$$
 \sum_{r=0}^{\ell}{\ell\choose r}g_{r,P}(w)\zeta(\delta w)^{\ell-r}
       = e^{-\delta\bar P w/\mathcal A}\partial_P^\ell\Theta(P,\delta w).
$$
This is the binomial inverse of the fixed-kernel identity in [053b R11 (3)](../../Astra-ShaPair-053b0974-20261205/results/R11-period-free-etale-formula-for-original-cls-digits.md) using the minimal coordinate. For every $\ell\ge1$ it is regular in $w$: the simple pole $1/(\delta w)$ is independent of $P$. The measure restricted to units is regular in $w$ too, so the full residue for that $\ell$ is zero. For $\ell=0$ the surviving residue is its value at $w=0$ divided by $\delta$. As a result,
$$
 T_s\equiv-\alpha\beta^{-s}\sum_P\gamma_P
       \int_{\mathbf Z_p^\times}(x/\omega(\bar x))^s\,d\eta_{P',0}(x)
       =-\frac{\alpha\chi}{4\beta^s}M_s\pmod{\pi^4}.                        \tag{6}
$$
The finite part as $w\to0$ is $\zeta(-P'+z)+\bar P'/\mathcal A$, up to a constant of mass at $x=0$. Permuting $P$ to $P'$ gives the sign $\chi=(p/d)$. Reflection fixes $(x/\omega(\bar x))^s$, and the even part of the complete original signed $U(P+z)$ sum is $-f_d(z)/4$. This gives the sign and factor in (6). Its last equality for the original $T_s$ also follows **exactly** from R11 (4). The finite formula therefore creates no independent Bernoulli term, including at $B_{p-3}$, and no second scalar from the higher old-point jets. The surviving original bounded moment still requires horizontal arithmetic control.
