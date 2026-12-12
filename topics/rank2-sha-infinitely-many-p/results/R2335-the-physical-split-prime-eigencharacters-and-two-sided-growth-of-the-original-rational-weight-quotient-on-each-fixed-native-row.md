# R2335 — The physical split-prime eigencharacters and two-sided growth of the original rational weight quotient on each fixed native row

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-physical-split-prime-eigencharacters-and-two-sided-growth-of-the-original-rational-weight-quotient-on-each-fixed-native-row.md)。以下保留全部证明正文。

# The physical split-prime eigencharacters and two-sided growth of the original rational weight quotient on each fixed native row

Use the actual positive degree-$90$ target $C=s_{225}$ and reference $V=a_{5625}/a_{5625}(0)$, both on the marked $E_1$. Let $F_c$ in this note denote the corresponding physical section for $c=225,5625$, including the reference normalization when $c=5625$. Write $u_{c,n}=F_c^{(n)}(0)$, $a=\pi d/\operatorname{area}(\mathbf C/\Lambda)$, $b_{c,n}=|u_{c,n}|^2/(n!a^n)$ and $\mu_c=\langle F_c,F_c\rangle$. Let $\phi_c$ be the original Grossencharacter of $E_c$, using the CM embedding in which $\phi_c((\alpha))$ is $\alpha$ times a sixth root of unity at every ideal prime to its conductor. Thus the primitive central formula uses $\bar\phi_c^{\,2n+1}$.

For any split rational prime $\ell$ away from the fixed bad level, choose a generator $\pi$ above $\ell$ and let $B_\ell=P R_{\pi/\bar\pi}|_{\mathcal V}$ on the full old theta space $\mathcal V$, with $P$ its orthogonal projection. Then both physical sections are themselves eigenvectors and
$$
             B_\ell F_c=\phi_c((\pi))^{-1}F_c.                        \tag{1}
$$
The unit ambiguity in the generator does not affect this formula: the ideal is fixed and changing $\pi$ rotates its argument by a sixth root of unity. The [finite-rotation retraction](../notes/2026-12-11-a-retraction-for-all-finite-cm-rotation-relations-and-the-exact-hilbert-threshold.md) gave commuting normal operators and modulus $\ell^{-1/2}$. The [finite-order split-prime phases](../notes/2026-12-12-finite-order-split-prime-phases-and-logarithmic-moment-bounds-for-the-original-theta-energy.md) identify ray characters on simultaneous components. Formula (1) identifies the particular character of each actual row, using the [absolute physical central formula](../notes/2026-12-12-the-exact-global-weight-scale-and-the-full-ordinary-angular-convolution-square.md).

In consequence, for every fixed $6\mid M,b$, every $A>0$ and all sufficiently large $X$, the same dyadic interval and progression contain positive weights $n_+,n_-$ such that
$$
  \left|\frac{u_{225,n_+}}{u_{5625,n_+}}\right|>(\log X)^A,\qquad
  \left|\frac{u_{225,n_-}}{u_{5625,n_-}}\right|<(\log X)^{-A}.       \tag{2}
$$
The two quotients in (2) are the genuine rational ones. The same assertion therefore holds after fixing their valuations on any finite collection of compatible original principal balls around a nonzero rational weight. We also prove that, for $0<s<1$,
$$
 \frac1X\sum_{\substack{X<n\le2X\\ n\equiv b\bmod M}}
            b_{225,n}^s b_{5625,n}^{1-s}
          \ll_{C,V,M,s}(\log X)^{-s(1-s)} .                          \tag{3}
$$

## The exact analytic normalization and the single diagonal

For positive $6\mid n$, the absolute central formula of the cited source says that $L_K(\bar\phi_c^{\,2n+1},n+1)$ is a fixed nonzero scalar times
$$
            \left(\frac{4\pi_{\mathbf R}}{|a_{90}|^2}\right)^n
                                   \frac{|u_{c,n}|^2}{n!}.
$$
Here $|a_{90}|=4\pi_{\mathbf R}s_0/|\Omega_1|$, $s_0^2=15\sqrt3$ and $\operatorname{area}(\Lambda)=\sqrt3|\Omega_1|^2/2$, so $4\pi_{\mathbf R}/|a_{90}|^2=1/a$. Absolute squares introduce no weight-dependent phase, by the real physical Hermite row in that source. In particular there is a single constant $k_c\ne0$ such that
$$
 b_{c,n}=k_c L(1/2,\xi_n),\qquad
      \xi_n=\bar\phi_c^{\,2n+1}/N^{\,n+1/2}.
$$
For an integral ideal $(\alpha)$ prime to the fixed conductor $\mathfrak f_c$ its coefficient at the central point is
$$
 \frac{\xi_n((\alpha))}{\sqrt{N\alpha}}
        =\frac1{\phi_c((\alpha))}
                     \left(\frac{\bar\alpha}{\alpha}\right)^n.        \tag{4}
$$
This uses $6\mid n$ and $\phi_c((\alpha))\overline{\phi_c((\alpha))}=N\alpha$. The finite conductor of $\xi_n$ stays fixed because $2n+1\equiv1\bmod 6$. Complex conjugation on ideals identifies $\xi_n$ with its dual in their Dirichlet series. For the target all positive six-divisible derivatives are nonzero by [the fixed prime 19](../notes/2026-12-11-the-two-actual-unary-curvatures-and-nonzero-individual-first-coefficients-on-simultaneous-inert-weights.md). For the reference it suffices, and follows independently, that all sufficiently large such derivatives are nonzero. Fix one good ordinary prime $p$ as in [ordinary Euler separation](../notes/2026-12-10-ordinary-euler-separation-algebraic-independence-and-full-support-of-the-physical-inert-ratio.md), which already establishes a genuine finite old eigenphase for each physical row and distinguishes the two on a split ray. On each compatible tame class $b\bmod(p-1)$ the unit moment at $n=b+(p-1)k$ is the value of a restricted analytic function of $k\in\mathbf Z_p$: integrate $x^b\exp(k\log x^{p-1})$ against the bounded unit measure. Its value at positive integer weights is the full derivative times the nonzero ordinary period and the unit Euler correction (2) of that source. The branch cannot vanish identically by the positive first moment on every fixed compatible progression for the true reference, from the weight-one discrepancy calculation applied to this nonzero section. A nonzero restricted power series has only finitely many zeros in $\mathbf Z_p$ by Strassmann's theorem. There are finitely many tame classes. This proves the required eventual nonvanishing. The two self-dual functional equations therefore have sign $+1$ throughout all sufficiently large weights under consideration.

Fix $\beta=1$ or $\beta=\pi$ at a chosen good split prime and write $\eta=\beta/\bar\beta$. Fix a smooth nonnegative function $W$ supported inside $(1,2)$ with positive integral. We evaluate
$$
                   \frac1X\sum_{6\mid n}W(n/X)b_{c,n}\eta^n .        \tag{5}
$$
Use the symmetric smoothed approximate functional equation. For clarity, with $Q_c>0$ the fixed factor in the completed gamma factor, its cutoff can be written
$$
 V_n(y)=\frac1{2\pi i}\int_{(\sigma)}
       e^{z^2}\frac{\Gamma(n+1+z)}{\Gamma(n+1)}
                    (Q_c/y)^z\frac{dz}{z},\qquad \sigma>1 .
$$
The functional equation and reflection $z\mapsto-z$ give $L(1/2,\xi_n)=2\sum_{\mathfrak a}\xi_n(\mathfrak a)(N\mathfrak a)^{-1/2}V_n(N\mathfrak a)$: the completed $L$-function is entire at these nontrivial infinity types, the residue at zero is the central value, and the two reflected sums agree after conjugating ideals. This choice makes the cutoff smooth at the full scale of $n$. In particular for $x\asymp X$ on the support of $W$,
$$
 \left|\partial_x^j\{W(x/X)V_x(y)\}\right|
       \ll_{j,B,W} X^{-j}(1+y/X)^{-B}
$$
for each fixed $j,B$, and $V_x(y)\to1$ uniformly in $x\asymp X$ for fixed $y$. These bounds follow by moving the contour to a fixed large positive line for $y\ge X$ or a fixed negative line for $y<X$, crossing the constant residue one there. Differentiating the gamma ratio on each line contributes $O_j(X^{-j}(1+|\operatorname{Im}z|)^{O_j(1)})$ relative to the usual bound $X^{\operatorname{Re}z}$ on $|\operatorname{Im}z|\le X^{1/4}$ by Stirling and its differentiated expansion. The omitted part is exponentially small by $e^{z^2}$ and the vertical Stirling bounds. The same contours yield $|y\partial_y V_x(y)|\ll_B\min(y/X,(y/X)^{-B})$ by removing the constant residue for small $y$.

For each nonzero ideal use one generator modulo the six units. In (5) the frequency is $\omega=(\bar\alpha/\alpha)\eta$. If $\omega^6\ne1$, its distance from each sixth root of unity is $\gg_\beta(N\alpha)^{-1/2}$. Indeed its primitive bottom vector in $\mathbf Z+\tau_*\mathbf Z$ has length $O_\beta(|\alpha|)$ since an integer independent of $\alpha$ clears the coordinates of $\beta\bar\alpha$. Apply the determinant separation between rational cusp directions to the six fixed directions. Repeated summation by parts on $n=6m$ therefore bounds the normalized average for this ideal by $O_{j,\beta}(1+X/\sqrt{N\alpha})^{-j}$. The ideal coefficient left outside the average has modulus $(N\alpha)^{-1/2}$. For $N\alpha\le X^{3/2}$ summing these errors is $O_A(X^{-A})$ with $j$ large enough, since there are $O(Y)$ ideals of norm at most $Y$ in this class-number-one field. For larger norms the rapid $y/X$ decay in the cutoff gives the same conclusion. This proves that only $\omega^6=1$ contributes to the limiting average.

We spell out this diagonal for the finite conductor of the actual curves. If $t=\alpha/\beta$, then $t/\bar t\in\mu_6$. Modulo multiplication of $t$ by a unit there are two possibilities, because $u/\bar u=u^2$ runs over $\mu_3$ for $u\in\mu_6$. Either $t$ is rational or $t$ is $\delta$ times a rational number, $\delta=\sqrt{-3}$. The latter has an odd valuation at the prime over three, as $\beta$ is a unit there and every rational number has even valuation there. An integral generator prime to the actual conductor, which includes that prime, cannot occur on this orbit. On the rational orbit the generator is an associate of $m\beta$ for a unique positive integer $m$: the two coordinates of the ideal generator $\beta=1$ or $\pi$ are primitive in $\mathcal O_K$, so a rational denominator must be one. The condition is precisely $(m,N\mathfrak f_c)=1$.

For these rational integers,
$$
           \phi_c((m))=m\chi_{-3}(m).
$$
At a split rational prime this follows from the product of the two conjugate eigenvalues. At an inert good rational prime $r$ the Euler polynomial of $E_c$ is $1+rT^2$, while the prime ideal $(r)$ has degree two, giving $\phi_c((r))=-r$. Multiplicativity completes the formula. In particular the surviving scalar series is the convergent series $\sum_{(m,N\mathfrak f_c)=1}\chi_{-3}(m)/m$, the nonzero value $L(1,\chi_{-3})$ times finitely many nonzero Euler factors. For the cutoff at $y=m^2N\beta$, its tail past $m>D$ is $O_c(1/D)$ uniformly in $n\asymp X$ for fixed $\beta$: the restricted periodic character has bounded partial sums, and the stated $y$-derivative bounds give total variation $O_c(1/D)$ for $V_n(m^2N\beta)/m$ on this tail. Taking $X\to\infty$ and then $D\to\infty$ is therefore legitimate.

Formula (4) shows that the limit of (5) is exactly its value for $\beta=1$ times $1/\phi_c((\beta))$. The two equal pieces of the functional equation, the integral of $W$, the density of six-divisible weights, the finite Euler factors and the physical scalar all cancel in this ratio. On the other hand the [moving-cusp calculation](../notes/2026-12-12-square-root-discrepancy-for-the-original-theta-energy-at-moving-split-prime-cusps-and-in-fixed-angular-progressions.md) identifies this same ratio by partial summation with $\langle R_\eta F_c,F_c\rangle/\mu_c$. Thus this covariance has the full modulus $\ell^{-1/2}$ when $\beta=\pi$. Since $B_\ell^*B_\ell=\ell^{-1}I$, equality in Cauchy–Schwarz forces (1), with its stated phase. This argument does not require the simultaneous eigenspaces in the old representation to have dimension one.

## Separating the true target from its true reference

Write $\lambda_{c,\ell}=1/\phi_c((\pi))$ and $\Delta_\ell=\lambda_{225,\ell}-\lambda_{5625,\ell}$. The ratio of the two Hecke characters is the nontrivial cubic character of the twist, up to conjugating its values. In fact $5625/225=25$ and the change of model has scaling parameter $\sqrt[3]{5}$ since $(\sqrt[3]{5})^6=25$. Its Galois conjugates multiply this parameter by cubic roots of unity acting faithfully through the CM automorphisms on the Tate module. The element $5$ is not a cube in $K$ by its valuation at five. Thus in the cubic extension $K(\sqrt[3]{5})/K$ this character is nontrivial. Conjugate prime ideals have conjugate phase. The prime ideal Mertens estimate in its fixed ray classes gives
$$
         S(Y)=\sum_{\substack{\ell\le Y\\\ell\ {\rm split,\ good}}}
                    |\Delta_\ell|^2=\log\log Y+O(1).
$$
Indeed each split rational prime occurs twice among prime ideals; the average of $|1-\chi|^2$ over a nontrivial cubic character is two. Degree-two ideals give a bounded reciprocal-norm sum.

Use the polynomial comparison and the fixed progression extension in the finite-order phases theorem. In each of its prime blocks set
$$
            W_j(n)=\sum_{\ell\ {\rm in\ block}\ j}
                         \operatorname{Re}(\overline{\Delta_\ell}\eta_\ell^n).
$$
The coefficients are $O(\ell^{-1/2})$, the sum of their squares is bounded in each block, and all the degree, coefficient and tail estimates there still apply. For an individual physical row its product Poisson model now has exact complex mean $\lambda_{c,\ell}$ in coordinate $\eta_\ell^n$ by (1) and (3) of the retraction calculation. At any fixed real $t$ the model logarithmic exponential moment over all the blocks is
$$
  t M_c+\tfrac14t^2 S(Y)+O_t(1),\qquad
  M_c=\sum_{\ell\le Y}\operatorname{Re}
                         (\overline{\Delta_\ell}\lambda_{c,\ell}).
$$
The variance correction to $|\Delta_\ell|^2/2$ is $O(\ell^{-2})$, and the Taylor remainders are $O_t(\ell^{-3/2})$. Here $Y=X^\Delta$ for sufficiently small fixed $\Delta>0$ depending on the test. In particular $M_{225}-M_{5625}=S(Y)$ exactly.

The positive block polynomials $U_{L_j}(t,W_j)$ transfer these moments, up to bounded positive factors, to the two genuine energy-weighted dyadic sums on the same progression. For their product $T$ this gives
$$
 \frac{\sum_{n\ {\rm in\ row}} b_{225,n}T(n)}
      {\sum_{n\ {\rm in\ row}} b_{5625,n}T(n)}
                   \asymp_{C,V,M,t}\exp(t S(Y)).
$$
Every sufficiently large positive six-divisible reference derivative is nonzero by the fixed-prime argument above. Since the ratio is a positive weighted average of $b_{225,n}/b_{5625,n}=|u_{225,n}/u_{5625,n}|^2$, choosing $t>2A$ gives the large quotient in (2). Interchanging the target and reference, or taking $t<-2A$, gives the small quotient. Fixing native valuations follows from continuity at the chosen compatible positive weight, as in the finite-order phases theorem.

Finally take $t_1=-2(1-s)$ for the target and $t_0=2s$ for the reference. The two products $T_1,T_0$ satisfy $T_1^sT_0^{1-s}\gg_s1$ pointwise. Hölder bounds the mixed moment by a constant times the corresponding powers of the two weighted polynomial averages. Their logarithmic exponent is
$$
 s t_1 M_{225}+(1-s)t_0 M_{5625}
      +\tfrac14\big(s t_1^2+(1-s)t_0^2\big)S(Y)
                =-s(1-s)S(Y).
$$
This proves (3). The local set held fixed in (2) can be arbitrary and finite. Producing a new prime with finite principal-derivative valuation requires an estimate with that prime moving.
