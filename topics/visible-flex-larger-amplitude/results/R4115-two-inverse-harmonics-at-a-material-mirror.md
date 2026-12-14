# R4115. Two inverse harmonics at a material mirror

This gives an energy and frequency choice for the mirror missed by the gate in R4047. Work at a reflection label in an orthonormal material frame with reflection changing the second sign and second form $\operatorname{diag}(-m,v)$, $0<m,v<k$. Put $C=m+v$ and choose unit phase covectors
$$
 \xi_\pm=(\sqrt m,\pm\sqrt v)/\sqrt C .
$$
In R3895 take the rows of $P$ to be these covectors, $c=-C$, and the same smooth mean-zero profile $F$ in the two inverse angles. Define
$$
 \alpha=\frac{k-m}{k+m},\qquad \beta=\frac{k-v}{k+v}.
$$
For a positive Jacobian and leading absolute principal curvatures at most $k$ **at every angle pair**, the exact condition is
$$
 -\beta\le F''/C\le\alpha .
$$
Indeed at equal second derivatives $tC$ the leading second form is diagonal with entries
$$
 -m\frac{1+t}{1-t},\qquad v\frac{1-t}{1+t}.
$$
This follows from R3895's fast Hessian. The two equal extrema suffice by its derivative monotonicity and the stated bounds give $\Delta>0$. Conversely positivity at equal derivatives first gives $|t|<1$, and the diagonal test yields both inequalities. Reflection interchanges the rows. The equal profiles therefore preserve the mirror without a zero collar.

The mean addition is $\lambda\operatorname{diag}(m,v)$, where for scale $e$
$$
 \lambda=2e^2\langle(F')^2\rangle/C,\qquad
 \sup\lambda=2e^2 C\left(\frac{\pi}{\sqrt3(\alpha^{-1}+\beta^{-1})}\right)^2 .
$$
This uses the exact fast Gram identity of R3895 and R2425's sharp bound on a mean-zero slope with one-sided derivative bounds, approached by the centered triangular slopes with smoothing. For equal energies this also saturates the intermediate Cauchy bound in R3851 in closure. Here $a=2k(k^2-mv)/((k^2-m^2)(k^2-v^2))$. Indeed with $d_1=d_2=d$ its coefficient on $d$ is
$$
 a\left(1+\frac{k^2+mv}{k(m+v)}\right)
 =(\alpha^{-1}+\beta^{-1})/C.
$$
The factor in parentheses exceeds two. The supporting triangle alone would overestimate this equal allocation.

### A short profile for computation

If $\alpha\ge(\sqrt2+1/2)\beta$, use
$$
 F''/C=\beta(\sqrt2\cos x+\tfrac12\cos(2x)).
$$
Writing $w=\cos x$ gives $\beta((w+1/\sqrt2)^2-1)$, proving feasibility. The periodic primitive has slope $C\beta(\sqrt2\sin x+\sin(2x)/4)$, so $\lambda=(33/16)e^2 C\beta^2$. This exceeds twice the largest pure sinusoid energy at the same scale. For the reversed inequality with $\alpha,\beta$ interchanged, reverse the sign and use $\alpha$ in place of $\beta$. Attenuation by $s\in[0,1]$ preserves feasibility and multiplies the energy by $s^2$. Strict slack on a compact patch is still needed for derivatives of the amplitudes, the carrier mismatch and physical realization.

### The sign at the new mirror peak

For illustration consider the diagonal input of [the pressure test](https://github.com/Rogerhu12/math-research-public/actions/runs/49233788995), at local clock $.668$, radius $.6071304347826086$ and angle zero. Take rounded numbers as parameters, not enclosures of the underlying surface. The initial pair is $(m,v)=(.49731,2.30155)$, the moving pair $(M,V)=(2.14399,.53385)$, and the diagonal residual is $(u,w)=(.24424,.19424)$ ppb. With the moving height free, the remaining linear functional is $Vu+Mw$ since it annihilates $(-M,V)$. Both weights are positive, so positive moving energy alone cannot cancel this residual. For an initial wave the needed coefficient in ppb is
$$
 \frac{Vu+Mw}{Vm+Mv}\in(.104,.107).
$$
At $k=3$ and $e=1/23000$ the largest initial pure sinusoid gives below $.093$ ppb, whereas the two-harmonic profile permits above $.187$ ppb, by the formulas above. Thus the same frequency admits a strictly attenuated pair for this frozen input. This comparison leaves the shared initial choice across clocks and all finite-scale errors open.
