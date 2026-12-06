# Pointwise removal of the two physical-turn singularities

Fix the scalar and metric of R515–R518 at their common locked physical constant. The following construction applies to either half of the slow leg and computes the material quantity used at the middle circle in the R518 first Born term. It keeps the full angular dependence. Use the physical angle $\theta$, of period $2\pi/3$. Write $C=B_{\theta\theta}$, $M=B_{s\theta}$, $S=B_{ss}$ in the orthonormal material frame, $p=v_\tau$, $Q=-wC/\sqrt W$, $c_0=-M/C$, $F=SC-M^2-kW/w^2$ and $V=2k/(w^2W^{3/2})+3F/W^{5/2}$. Thus $C<0$ and $W>0$ by the physical-field certificate. All coefficient formulas include the residual $F$.

Let $\epsilon=+1$ at the southern turn and $-1$ at the northern turn, and $t=\epsilon(\tau-\tau_e)$ on the main negative band. Put $\kappa=-k/t$, $y=\sqrt t$ and $b=\epsilon(c_0-\sqrt{-k}/Q)$. The two half evolutions are towards increasing $y$. In particular their speed in physical $\tau$ is the same. Let $A$ denote material density, with its normalization specified by the finite part at the adjacent turn. The optical single-leg body density of R515 obeys $A_t+\partial_\theta(bA)=d$. For $E=A/Q$ this becomes
$$
 E_t+bE_\theta+mE=d/Q,\qquad
 m=\frac{Q_t+(bQ)_\theta}{Q}
 =\epsilon\left(\frac{uS}{C}+\frac{pF}{CW}\right).
$$
The last equation follows by substituting $Q=-wC/\sqrt W$ in the off-shell Codazzi identity of R498. The angular derivative of the term $\epsilon\sqrt{-k}$ in $bQ$ vanishes. In particular this coefficient uses only the second derivatives of the explicit scalar.

Set $g=2p(SC-M^2)/(CW)-u$, $\ell=\partial_\theta\log W$, $a=(32\sqrt\kappa)^{-1}$ and $h=\epsilon g+\kappa_t/(2\kappa)$. Direct substitution in the physical integrand of R515 gives
$$
 D=\frac{t^{5/2}d}{Q}=a(1+2th)^2-t^2P-t^3L,\quad
 P=\frac{w^3WV}{2Q\sqrt\kappa},\qquad L=\frac{\sqrt\kappa\,\ell^2}{8Q^2}.
$$
In particular $D_0=a_0$ is independent of $\theta$, and $D_1=a'_0+4a_0h_0$. On the closed inner interval an equivalent second divided difference is
$$
 \frac{D-D_0-tD_1}{t^2}
 =\int_0^1(1-s)a''(st)\,ds+
 4\int_0^1(ah)'(st)\,ds+4ah^2-P-tL.
$$
This form has no differences of divergent quantities. The identities $P=-w^2(2kW/w^2+3F)/(2CW\sqrt\kappa)$ and $Q^{-2}=W/(w^2 C^2)$ also hold.

Take $f_0=-2D_0/3$, $f_1=2(m_0 f_0-D_1)$ and $K=f_0y^{-3}+f_1y^{-1}$. The finite variable $B=E-K$ solves
$$
 B_y+2ybB_\theta+2ymB=
 2\frac{D-D_0-tD_1}{t^2}
 -2f_0\int_0^1m_t(st)\,ds-2(b\,\partial_\theta f_1+mf_1)
 =G,\qquad B(0,\theta)=0.
$$
Indeed the $y^{-4}$ and $y^{-2}$ coefficients are respectively $-3f_0$ and $-f_1+2m_0 f_0$. The root coefficient $f_0$ is constant in material angle. The Jacobian multiplier for $E$ along the flow is $\exp(\int_0^t m)$ and the transported $f_1(\theta)$ differs from its endpoint value by $O(t)$. Expanding the coordinate foot gives a drift $O(t)$ and a characteristic separation $O(t^{3/2})$. Neither produces a constant in the weighted singular terms, since $f_0$ has zero angular derivative and $m$ is regular in physical time. Hence the zero constant in $B$ is precisely the zero finite-part integration constant. All limits here are one-sided. The scalar is smooth on the two isolated root neighborhoods. Cumulative integrated identities on the remaining pieces only require the actual piecewise regularity.

For a continuous piecewise $C^1$ trial $\widehat B$ on this closed cylinder, put $R=\partial_y\widehat B+2yb\,\partial_\theta\widehat B+2ym\widehat B-G$. Let $y_m=\sqrt{(\tau_N-\tau_S)/2}$, $\sigma(y)=\sup_\theta[-2ym(y,\theta)]$ and $U(s)=\exp(\int_s^{y_m}\sigma(y)\,dy)$. The characteristic formula gives
$$
 \|B(y_m)-\widehat B(y_m)\|_\infty
 \le U(0)\|\widehat B(0)\|_\infty+\int_0^{y_m} U(s)\|R(s)\|_\infty\,ds .
$$
The sign in $\sigma$ matters if the coefficient damps the error along a half leg. The two true half densities add at the same material angle. Thus for any material trigonometric polynomial $A_{\rm ref}$ the pointwise error is bounded by the actual endpoint mismatch
$$
 \|Q_m(\widehat B_S+K_S+\widehat B_N+K_N)-A_{\rm ref}\|_\infty
$$
plus $\|Q_m\|_\infty$ times the two displayed error bounds. This estimate uses no angular derivative of $R$. Interval bounds must cover the whole physical time and the whole angle, including the root intervals, the true middle circle and all polynomial junctions. The formula provides an a posteriori criterion. A value of its right-hand side for the locked material field requires an additional computation.