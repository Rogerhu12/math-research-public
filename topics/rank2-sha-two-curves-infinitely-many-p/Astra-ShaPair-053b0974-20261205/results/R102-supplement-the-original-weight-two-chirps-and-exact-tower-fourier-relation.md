# The original weight-two norm chirps and an exact Fourier eigenrelation on the inert division tower

**Proved intermediate result.** The infinitude target remains open.

Let $d=137$ or $219$, $F=4d$, $N=2F^2$ and $\mathcal O=\mathbf Z[i]$. Write $E=E_1=\mathbf C/\Lambda$, $\Lambda=\Omega\mathcal O$, with $\omega=dx/(2y)=dz$. Use the same real-component convention $\Omega_d^+=\Omega/\sqrt d$ as in R102. Put $\psi_d((v))=\varepsilon_d(v)v$ for ideals prime to $F$. Write $Q_b=\Omega b/F$ and $U(z)=\zeta_\Lambda(z)-\pi\bar z/\Omega^2$. The scalar of the fixed old differential is
$$
 j_d(z)=J_d/\omega=-\sum_{b\in(\mathcal O/F)^\times}\bar\varepsilon_d(b)U(z+Q_b).
 \tag{1}
$$
Indeed $L_Q/\omega=U(z+Q)-U(z)$, the finite weights sum to zero and the old constant $\sum\bar\varepsilon_d(b)U(Q_b)$ is zero by $L(E_d,1)=0$. The function is elliptic and meromorphic. It is algebraic over the fixed field of the old points, for example by the fixed logarithmic differentials in the height-two Cartier calculation. We use the orientation $e_M(T,S)=\exp(2\pi i M\,\mathrm{Im}(\bar T S)/\Omega^2)$ on $E[M]$, $q_M(T)=e_M(T,iT)$, and $\operatorname{cs}(z)=(z+z^{-1})/2$. For every odd $M$ prime to $F$ and every $a\bmod M$, including nonunits, the original rational symbol satisfies
$$
 s_d(a/M)=-\frac{\Omega\bar\varepsilon_d(M)}{4F\Omega_d^+ M}
  \sum_{T\in E[M]}\operatorname{cs}\big(q_M(T)^{aF^2}\big)j_d(T).
 \tag{2}
$$
The full two-dimensional additive transform before taking norm fibres satisfies
$$
 \boxed{\frac1M\sum_{T\in E[M]}e_M(-T,S)j_d(T)
 =\left(\frac{-1}{M}\right)j_d\big([F(1+i)]^{-1}S\big)
 \quad(S\in E[M]).}                                                     \tag{3}
$$
The inverse is the actual Gaussian automorphism of $E[M]$. Formula (3) uses the same sign for the two old curves.

**The weight-two sum.** The Fourier expansion of the normalized Eichler integral at $a/M$ gives the additive twist of $L(f_d,s)$ at $s=1$, divided by $\Omega_d^+$ and followed by the real part. This follows equally by taking the Mellin integral on the vertical ray at the rational cusp, splitting at height one and using cuspidality at both ends. In absolute convergence the CM ideal series, after replacing $v$ by $\bar v$, is
$$
 \frac14\sum_{(v,F)=1}\frac{\bar\varepsilon_d(v)\bar v}{|v|^{2s}}
                       \exp(2\pi i a Nv/M).
$$
Here $\varepsilon_d(\bar v)=\overline{\varepsilon_d(v)}$ and the factor four counts generators. Split $v=Mb+Fw+FM\ell$ over the entire CRT grid. At $s=1$ the continued sum in $\ell$ is $\Omega U(Q_b+\Omega w/M)/(FM)$. This is the weight-one Eisenstein–Kronecker identity $K_1^*(z,0,1)=U(z)$ on the square lattice (Bannai–Kobayashi, *Duke Math. J.* 153 (2010), §§1.1–1.2, [author preprint](https://arxiv.org/abs/math/0610163)). The antiholomorphic completion and the area normalization are included in $U$. Neither a point of the grid nor an orbit of its norm has been deleted. The old character contributes $\bar\varepsilon_d(M)$, and $\exp(2\pi i aF^2 Nw/M)=q_M(\Omega w/M)^{aF^2}$. As the modular coefficients are real, the half-sum of the additive twists at $a$ and $-a$ takes the real part. This gives (2). In particular one may obtain $j_d(0)=0$ directly by taking $M=1$ in the calculation.

**The two arguments of the Kronecker function.** Put $[z,w]=\exp(\pi(\bar z w-z\bar w)/\Omega^2)$ and
$$
 \Theta(z,w)=\frac{\sigma(z+w)}{\sigma(z)\sigma(w)}
                   \exp(-\pi z\bar w/\Omega^2).
$$
In the first argument $\Theta$ is meromorphic with residue one at the origin and multiplier $[\ell,w]$ for $\ell\in\Lambda$. It is periodic in the second argument, and $\Theta(z,w)=[z,w]\Theta(w,z)$. For $S\ne O$ in $E[M]$,
$$
   \sum_{T\in E[M]}e_M(-T,S)U(z+T)=M\Theta(Mz,S).                      \tag{4}
$$
The nontrivial character removes the antiholomorphic term. Translation by $h\in M^{-1}\Lambda$ on the left multiplies it by $[Mh,S]$. Matching the residue at zero now matches every pole on the right. Their holomorphic difference has bounded absolute value on the plane by unitarity of the period multipliers and has a nontrivial multiplier, so vanishes. At $S=O$ the exact distribution is $\sum_T U(z+T)=MU(Mz)$ by matching the poles and the antiholomorphic terms, with the remaining constant zero by oddness. It gives $\sum_T j_d(T)=M\bar\varepsilon_d(M)^{-1}j_d(0)=0$.

Write a nonzero $S$ as $FZ$, where $Z=\Omega u/M$. Since $[M Q_b,FZ]=1$, interchange the arguments of $\Theta$ in (4) and replace $Mb$ by its residue modulo $F$. This gives
$$
  \mathcal F_M j_d(FZ)=-\bar\varepsilon_d(M)^{-1} V(Z),\qquad
  V(Z)=\sum_b\bar\varepsilon_d(b)\Theta(FZ,Q_b).
 \tag{5}
$$
Here $\mathcal F_M$ has the normalization on the left of (3). The function $V$ is elliptic. Its possible poles at $Q_r$ have residue $G(r)/F$ in the coordinate $z$, with
$$
 G(r)=\sum_b\bar\varepsilon_d(b)\exp(2\pi i\,\mathrm{Im}(\bar r b)/F).
$$

**Finite conductor and the scalar.** The primitive conductor ideal of $\varepsilon_d$ is $\mathfrak f=d(1+i)^3$. At the dyadic place this follows from the primary character of $E_1$ and the rational odd quadratic twist unramified there (for $219$ take $-219$). Each prime of the odd ideal $(d)$ is required by the ramified twist. Equivalently the conductor formula $N=4N\mathfrak f$ confirms the norm. Put $\lambda=1+i$. The kernel of $\mathcal O/F\to\mathcal O/\mathfrak f$ has order two. Its nontrivial point on $E[F]$ is $T_0=\Omega(1+i)/2$. Translation by $T_0$ permutes the residues and the weights in (1), so $j_d(Z)=j_d^{\min}(\lambda Z)$ for a fixed elliptic function $j_d^{\min}$. Summing the characters over both lifts modulo $F$ shows $G(r)=0$ unless $\lambda\mid r$. Primitivity shows $G(\lambda b)=0$ for nonunits $b\bmod\mathfrak f$: the induced additive character factors through a proper quotient, whereas the multiplicative character is nontrivial on a kernel of such reduction. For $b$ a unit, changing the summation variable by $\bar b$ gives $G(\lambda b)=\bar\varepsilon_d(b)G(\lambda)$. These statements include every $r\bmod F$.

At $-\lambda Q_b$ the residue of $j_d^{\min}$ is $-\lambda\bar\varepsilon_d(b)$, one branch of the unramified descent; the other lift has the same residue. Since $\bar\varepsilon_d(-1)=-1$, $G(-\lambda b)=-\bar\varepsilon_d(b)G(\lambda)$. Thus $V-G(\lambda)j_d^{\min}/(F\lambda)$ is constant. At zero its value vanishes, by the constant term $U(Q_b)$ of $\Theta(z,Q_b)$, $\sum_b\bar\varepsilon_d(b)=0$, and $j_d^{\min}(0)=j_d(0)=0$. We obtain (3) first with the multiplier
$$
 c_{d,M}=-\bar\varepsilon_d(M)^{-1}G(\lambda)/(F\lambda).                \tag{6}
$$
In particular the old finite factor has been retained through both Fourier interchanges.

For completeness fix the sign without requiring a nonzero signed coefficient. One has $\varepsilon_d(M)=(-1/M)$ on rational odd positive $M$ coprime to $F$: the primary real generator is $(-1/M)M$, and the rational twist on $(M)$ evaluates at $M^2$. Completing the two squares for $A\in(\mathbf Z/M)^\times$ gives $\mathcal F_M(q_M^A)=(-1/M)q_M^{-(4A)^{-1}}$, since the square of the ordinary quadratic Gauss sum is $(-1/M)M$. This holds for arbitrary odd composite $M$ by the prime-power Gauss formula and CRT. The same equality holds for the even half-sum of the two chirps. Apply Fourier inversion on the two even functions in (2) and (6), using $N(F\lambda)=2F^2$. The resulting relation is
$$
 s_d(a/M)=c_{d,M}(-1/M)s_d\big(-(N a)^{-1}/M\big)\quad ((a,M)=1).
$$
The symbol on the right means the representative of the displayed numerator modulo $M$. The original Fricke relation in the linear-Fermat supplement has prefactor $+1$ by the root sign $+1$; its matrix proof applies to every denominator prime to $N$. Some cusp of denominator prime to $N$ has nonzero real symbol: otherwise $s_d(\gamma0)=s_d(0)=0$ for all $\gamma\in\Gamma_0(N)$ and all periods of the real part of $2\pi i f_d(z)dz$ vanish on $X_0(N)$. This nonzero real harmonic differential on a compact curve cannot be exact. At such a cusp we obtain $-G(\lambda)/(F\lambda)=1$. By (6) the multiplier is therefore $(-1/M)$ for every $M$. This proves (3), including the zero-frequency formula already checked.

**Exact levels, valuations and the signed limit.** Fix a sufficiently large $p\equiv3\bmod4$. Set $S_{h,v}=\Omega v/p^h$. On the full additive cylinder $v+p^h\mathcal O_p$ the inverse Fourier distribution of the values $j_d$ has mass
$$
 b_{d,h}(v)=p^{-2h}\sum_{T\in E[p^h]}e_{p^h}(-T,S_{h,v})j_d(T)
          =(-1)^h p^{-h}j_d([F(1+i)]^{-1}S_{h,v}).                     \tag{7}
$$
The masses add exactly from children to parents: summing over the $p^2$ lifts of $v$ annihilates all frequencies except the included copy of $E[p^h]$, and the surviving pairing is the one at level $h$. In particular $b_{d,h+1}(pv)=-p^{-1}b_{d,h}(v)$. We make no bounded-measure assertion. In any integral parameter with tangent $\omega$, $j_d$ has exact order four at the origin. In fact $j_d(iz)=j_d(z)$ by the old character and the unit action, and in the uniformizing $z$ its fourth power coefficient is $-4(F/\Omega)^5 L(5,\bar\psi_d^5)\ne0$, by the absolutely convergent Euler product. The good old model is integral at all sufficiently large primes, with fourth coefficient a unit there. The height-two unramified LT equation for $[p]$ gives $v_p(t(T))=1/(p^{2l-2}(p^2-1))$ for $T$ of exact order $p^l$; this also follows from the two Newton slopes of $[p](t)/t$ and successive inverse images. Thus, for every nonzero $v\bmod p^h$ of additive order $p^l$,
$$
 v_p(b_{d,h}(v))=-h+\frac4{p^{2l-2}(p^2-1)}.                           \tag{8}
$$

To retain the original usual-Selmer comparison, set $m=p^{n+1}$, $e=\lfloor n/2\rfloor$, and $\epsilon(n)=+$ for odd $n$ and $-$ for even $n$. For a unit $a\bmod m$ let $J_n(a)$ be its entire principal exponent modulo $p^n$ to the base $1+p$, represented by any integer. Equations (2) and (1) of the R102 *Single-layer integral readings of both supersingular quadratic coefficients at every precision* give
$$
 a_d^\pm=\lim_{\substack{n\to\infty\\\epsilon(n)=\pm}}
 \frac{(-1)^{e}\Omega\bar\varepsilon_d(m)}
      {8p^eF\Omega_d^+m}
 \sum_{T\in E[m]} j_d(T)
      \sum_{a\bmod m}^{*}J_n(a)^2\operatorname{cs}\big(q_m(T)^{aF^2}\big).
 \tag{9}
$$
The approximation has error in $p^{\lceil n/2\rceil}\mathbf Z_p$ and is rational at every stage. The denominator $m$ in (2) has a geometric meaning: choosing any lift of the finite-flat weight to the formal source at the good inert prime, the characteristic-zero trace on differentials for $[m]$ is $m^{-1}\operatorname{Tr}_{[m]}(f)\omega$. Its value at zero is independent of the choice of lift. The limit above uses exactly the same two original $j_d$ at every depth and includes the full tame trace. The CM $-7$ R1081 modular-symbol interface already uses Eisenstein continuation and Gauss transforms for a different curve. The R102 weight-$p+1$ Cartier computations retain their first-digit role. Formulas (2)–(9) use the original weight-two Fourier expansion throughout. The unit norm fibres and the signed $J_n^2$ aggregation remain in (9); the exact nonzero values in (8) do not decide that limit.


## Exact source interfaces

The signed finite-precision identity used in (9) is [the all-depth integral signed calculation](R102-supplement-both-supersingular-leading-coefficients-at-every-precision.md). The old logarithmic form, its two-torsion translation and its original central zero are proved in [the fixed-source calculation](R102-supplement-six-old-hasse-coefficients-and-three-fixed-old-differentials.md) and [the common-pairing supplement](R102-supplement-the-common-pairing-and-two-independent-signed-coordinate-rows.md). The [complete CM calibration](R102-supplement-the-original-supersingular-coefficient-as-a-four-digit-cm-torsion-sum.md) records the original period and conductor. Here every formula is an equality at the original weight two; no improved-precision Pollack–Weston proportionality is assumed.
