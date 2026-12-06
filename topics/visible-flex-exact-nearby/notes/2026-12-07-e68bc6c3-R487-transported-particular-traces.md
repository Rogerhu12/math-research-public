# Transport of the signed particular correction and material angular traces

Fix the physical point, original $\eta$ border, product space and orientations of [R517](../results/R517-one-frozen-auxiliary-profile-gives-the-exact-annular-operator-at-the-physical-phase-root.md). Use $B_*$ for this linear operator with $0\le j\le m$ and $B_b$ for [R512](../results/R512-two-finite-angular-material-borders-have-genuine-inverses-on-every-radial-mode.md) at $c=\nu=\kappa=0$. Both retain every meridional degree of freedom. Their true signed weak residuals are $f_*,f_b$, including the gauge components. Set $n_*=-B_*^{-1}f_*$, $n_b=-B_b^{-1}f_b$ and $h_\nu=-B_*^{-1}b_{\nu,*}$. The norm is material $H^1(d\tau\,d\theta/(2\pi))$ together with the Euclidean coordinates $(16\,\delta\eta,\delta\kappa)$. All changes below take place at the single analytically locked $c_*$ of R516.

The [reverse physical-parameter Taylor formula](2026-12-07-e68bc6c3-R487-reversed-locked-source.md) represents
$$
 f_*= f_b+c_* B_*1+\kappa_* B_* e_\kappa+\nu_*b_{\nu,*}+r .
$$
Its signed base body and two base cap jumps occur with exactly the original signs. The two gauge values agree because the center difference and the nonconstant fixed-time anchor annihilate a constant, and the gauges have no independent southern metric column. Keeping a redundant $10^{-15}$ gauge charge, the volume, multiplier conversion, cap change and cap derivative give
$$
 \|r\|<2.435295\,10^{-13}+1.724\,10^{-16}+4.804\,10^{-15}
                +4.692\,10^{-15}+10^{-15}<2.541980\,10^{-13}.
$$
Use the [complete operator change](2026-12-07-e68bc6c3-R487-analytic-label-locked-border.md), $\|B_*-B_b\|<5.694558\,10^{-7}$, together with the earlier [actual signed particular bound](2026-12-07-e68bc6c3-R487-final-radius-particular-response.md). Applying $B_*$ to
$n_*-(n_b-c_*1-\kappa_*e_\kappa+\nu_*h_\nu)$ gives $(B_b-B_*)n_b-r$. Consequently the following strict bounds hold.

| Maximum $j$ | $\|n_b\|$ | $\|n_*-(n_b-c_*1-\kappa_*e_\kappa+\nu_*h_\nu)\|$ | $\|n_*+c_*1+\kappa_* e_\kappa-\nu_*h_\nu\|$ |
|---:|---:|---:|---:|
| 3 | $6.140770\,10^{-8}$ | $1.356360\,10^{-9}$ | $6.276406\,10^{-8}$ |
| 7 | $5.205175\,10^{-8}$ | $8.775209\,10^{-10}$ | $5.292928\,10^{-8}$ |

There is also a strong material-space estimate. For $a_j=\sqrt{1+9j^2}$, evaluation at $t$ in the scalar interval norm $\int(|u'|^2+a_j^2|u|^2)$ has squared norm
$$
 G_j(t,t)=\frac{\cosh(a_jt)\cosh(a_j(T-t))}{a_j\sinh(a_jT)} .
$$
This follows by solving $(-\partial_t^2+a_j^2)G_j(\cdot,t)=\delta_t$ with Neumann endpoint conditions. Expanding in the physical material harmonics $\cos(3j\theta)$, Cauchy–Schwarz gives for every $k=0,1,2$
$$
 \|\partial_\theta^k z(t,\cdot)\|_\infty
 \le\left[\sum_{j=0}^m(2-\delta_{0j})(3j)^{2k}G_j(t,t)\right]^{1/2}\|z\|_{H^1}.
$$
Here $0^0=1$. Throughout the material interval $G_j\le\coth(a_jT)/a_j$. On the complete physical negative band the two turns are at $4.671418\ldots$ and $6.230920\ldots$ and $T>11.96$, so both distances from the old cuts exceed $4.66$. There
$$
 G_j(t,t)\le\frac{(1+e^{-9.32a_j})^2}{2a_j(1-e^{-23.92a_j})}.
$$
The resulting factors, in order $k=0,1,2$, are

| Sector | Entire material interval | Entire negative band |
|---:|---|---|
| $m=3$ | $1.477199,\ 5.951365,\ 43.891156$ | $1.044581,\ 4.208250,\ 31.035734$ |
| $m=7$ | $1.639304,\ 12.929286,\ 205.554428$ | $1.159202,\ 9.142386,\ 145.348930$ |

These estimates control the material angular derivatives of the displayed fields. A full R510 strong step also requires the radial and mixed derivatives and the coupling to the higher angular indices.

[Directed calculation](2026-12-07-e68bc6c3-R487-transported-particular-traces.mjs) · [Numerical receipt](2026-12-07-e68bc6c3-R487-transported-particular-traces-receipt.json)
