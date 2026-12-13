# Two integral auxiliary isogeny projectors reach the moving inverse character and identify its precise first digit with the adjacent old Hecke value

Keep $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $f=90$, and the original $D=\partial G$. For $r\ge5$, $r\equiv5\bmod6$, write $b_r=P_r(O)$ for the algebraic number from the [principal-part spectrum](2026-12-13-the-entire-old-principal-part-spectrum-and-a-unit-on-every-fixed-positive-etale-moment-of-the-original-first-derivative-in-its-unit-class.md). The principal parts of $P_r$ are $(-1)^{r+1}f^{-1}t(d)(\bar z/A_\Lambda)^r/z^2$ at $-T_d$, with zero average. For every sufficiently large ordinary prime $p=\pi\bar\pi$ set $e=p-1$, $r=p-2$ and choose a generator $T$ of $E[\pi]$. Then $b_{p-2}$ is integral at $\bar\pi$, and on the étale $\pi$-line
$$
  (-c)^{p-2}\,\widetilde{D_\omega(T)}
      =t(\pi)^{-1}\widetilde{\pi}^{\,2}\widetilde b_{p-2}
                       \qquad\text{at }\lambda^c.                    \tag{1}
$$
Here $\omega$ is the character tautological at the place $\lambda$ over $\pi$, $D_\omega(T)=\sum_{a\ne0}\omega(a)D([a]T)$, and $c$ is the nonzero additive residue from the [étale coordinate](2026-12-13-a-fixed-finite-set-of-rational-torsion-translates-gives-an-exact-connected-tame-leading-term-and-an-opposite-etale-unit-at-every-large-split-prime.md). Thus the auxiliary $t$ in the [interchanged pair of marked valuations](2026-12-13-a-real-two-coordinate-descent-and-a-single-original-fourier-row-recover-every-truncated-valuation-of-the-marked-ordinary-moment-at-both-conjugate-primes.md) is zero if and only if this actual moving old coefficient is a $\bar\pi$-unit. This tests the character $\omega$ itself, including when $p-1$ has small prime factors.

## Simultaneous weight separation at the moving index

Use $F_r=E_1^*(X)^rD(X)$. In its principal parts $z^{-a}(\bar z/A_\Lambda)^j$, every pair satisfies
$$
           1\le a<e,\qquad 0\le j\le e-1.                            \tag{2}
$$
Indeed the pole at any old nonzero point has order at most two, while $D$ vanishes to order five at the origin and the largest possible pole there is of order $r-5=p-7$. At $j=e-1$ the sole exponent actually present is $a=2$, since its coefficient is $(-1)^rD$. Let $\mathcal V_r$ be the span of the constant component and the spectral components of $F_r$ under the old-class-preserving isogenies. The characteristic-zero weights on this span are $(a,j)$ and the constant norm weight. Absent pairs, in particular $(1,e-1)$, are omitted.

Choose a primitive root $g\in\mathbf F_p^\times$. By CRT choose integral $\alpha,\beta\equiv1\bmod f$, both prime to $p$, such that their pairs $(\alpha,\bar\alpha),(\beta,\bar\beta)$ at $\lambda^c$ reduce to $(g,1),(1,g)$. The operators $I_\alpha,I_\beta$ multiply a weight $(a,j)$ by $\alpha^a\bar\alpha^{-j},\beta^a\bar\beta^{-j}$. Their residual eigenvalue pair is $(g^a,g^{-j})$. All these pairs are distinct by (2); the norm weight gives $(g,g)$ and could collide only with $(1,e-1)$, the missing weight. For each target component and each competing component choose one of the two operators on which their eigenvalues differ by a unit. Multiply the corresponding Lagrange factors $(I-\theta_{\rm other})/(\theta_{\rm target}-\theta_{\rm other})$. This is the **exact characteristic-zero** projector on this span and all coefficients are integral at $\bar\pi$. This step handles the moving dimension directly. A fixed-exponent denominator estimate would not suffice.

## Integrality of the evaluations of the exact projectors

For any integral $\delta$ prime to $fp$ let $\mathrm{CT}_O$ select the coefficient of $z^0(\bar z/A_\Lambda)^0$ at the origin. Then
$$
                      \mathrm{CT}_O I_\delta F_r
                          \text{ is integral at }\bar\pi .             \tag{3}
$$
In the trace over $\delta$-division points, only $O$ can be an old pole since $(\delta,f)=1$. Every other point has prime-to-$p$ order and stays disjoint from $O$ and the old poles on reduction. Its completed zeta value is $p$-integral. To see uniformity in the order, use the algebraic addition formula for $E_1^*([k]Q)$ iterated to $[n-1]Q=-Q$ for $n=\operatorname{ord}(Q)$. This solves for $n E_1^*(Q)$ by sums of chord and tangent terms. Unequal points with distinct $x$-coordinates stay distinct after reduction on prime-to-$p$ torsion, and nonvertical tangents have unit denominator for $p>3$. Two-torsion has completed zeta zero. Thus the possibly large prime-to-$p$ orders in the projectors cause no integrality loss. The rational old function $D$ is also integral at those points.

At $O$ the most negative exponent of $F_r$ is $-(p-7)$. Its constant coefficient uses only the regularized leading expansions through relative degree $p-7$. These are $p$-integral. For instance take $w=x^{-1/2}$ with $dz=(1+225w^6)^{-1/2}dw$. Integrating and reverting this series through degree $p-5$ involves only denominators $<p$. Substitution into $\wp(z)=w(z)^{-2}$ and one integration for the holomorphic zeta give all the required coefficients of $zE_1^*(z)$ at second variable zero; the nonzero denominators there are again $<p$. The series of the fixed rational $D$ starts in degree five, and its coefficients through degree $p-2$ require the same logarithm reversion through at most degree $p-2$. All denominators remain prime to $p$. The zero-th coefficient is unchanged by replacing $z$ with $z/\delta$ in the local trace. This proves (3).

Products of the two integral auxiliary operators are such traces, since $I_{\delta_1}I_{\delta_2}=I_{\delta_1\delta_2}$. By (3) every projected constant coefficient is integral, in particular $b_{p-2}$. To handle the permutation of old labels by $\pi$, choose a further $\kappa\equiv\pi\bmod f$, prime to $p$, by CRT. Apply (3) with one more $I_\kappa$. On each exponent pair the old permutation alone is $I_\kappa$ divided by the unit $\kappa^a\bar\kappa^{-j}$, and the norm on constants is a unit too. All the permuted projected constant coefficients are therefore still integral.

Now multiply $\mathrm{CT}_O I_\pi F_r$ by $\bar\pi^r$. Every component with $j<r$ is zero on reduction, as is the constant component. The sole surviving component is exactly $t(\pi)^{-1}\pi^2b_r$. On the source side, the regularized term at $O$ disappears. At $[a]T\ne O$, $\widetilde{-\bar\pi E_1^*([a]T)}=ac$. Finally $a^{p-2}=a^{-1}$ is the reduction of the actual $\omega(a)$ at $\lambda^c$. This gives (1).

## Which old value occurs

The coefficient need not be identified by a period convention. With $\Lambda=\Omega\mathcal O_K$, $\widehat t(w)=\sum_d t(d)\langle T_d,w\rangle$ and $A_\Lambda=\mathrm{area}(\mathbf C/\Lambda)/\pi_{\rm real}$, the exact absolutely convergent formula in the invariant analytic coordinate is
$$
           b_r=-\frac{r!}{f A_\Lambda}
                       \sum_{w\in\Lambda\setminus0}
                          \widehat t(w)\frac{\bar w}{w^{r+1}}.         \tag{4}
$$
Indeed $\partial_{\bar z}^{r+1}P_r$ equals $(-1)^r r!\pi_{\rm real}(f A_\Lambda^r)^{-1}\sum_d t(d)\partial_z\delta_{-T_d}$. For the Haar-normalized Fourier coefficient the delta contributes $1/\mathrm{area}$, and the multipliers of $\partial_z,\partial_{\bar z}$ on $\langle z,w\rangle$ are $\bar w/A_\Lambda,-w/A_\Lambda$. Division yields (4), including its sign. The zero coefficient vanishes by the trace eigenvalue.

For $r=p-2$ the term is $\bar w^p/(w\bar w)^{p-1}$. At old units, $\widehat t(\Omega d)$ is the old Gauss constant times $t(\bar d)^{-1}=t(d)$ in the primitive old normalization. More generally the local shell factors at the old modulus are exactly the ones in the principal-part calculation, and (4) keeps them explicitly without a primitivity convention. Away from that fixed modulus the underlying Hecke character is $\bar\psi^p$, because $p\equiv1\bmod6$. The right-hand side therefore reads its critical argument $p-1$, adjacent to the original [normalized weight-$p$ value at $p$](2026-12-13-one-fixed-power-series-and-its-prime-index-cubic-divisibility-test-for-the-whole-usual-primary-on-the-original-rank-two-curve.md). Its characteristic-zero nonvanishing holds by the same absolutely convergent Euler product. Formula (1) neither supplies a unit at infinitely many of the varying indices nor identifies the complementary $t$ with the original $m$.
