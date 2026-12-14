# R4303. Transporting the opposite phases along a geodesic strip

Use a smooth fixed material metric in a Fermi rectangle with
$$
 G=A(s,z)^2ds^2+dz^2,\quad A>0,\qquad A(s,0)=1,\quad A_z(s,0)=0 .
$$
Use $K_t$ for the actual second forms, $d_t=-\det_G K_t$, $(a_t,b_t,c_t)$ their triples in $A^{-1}\partial_s,\partial_z$. Require $c_t\ne0$. The forms need not have exactly the same determinant or satisfy Codazzi in this fixed metric. Put
$$
 C_t=(\nabla_s K_t)_{zz}-(\nabla_z K_t)_{sz}.
$$
For a positive constant $\rho_0$ use $\phi=s$, $\rho=\rho_0 A^2$ and $\omega_t=K_t(J\nabla\phi,\cdot)$ with the positive quarter turn $J$. Then
$$
 \rho\omega_t=\rho_0 A((K_t)_{sz}\,ds+(K_t)_{zz}\,dz),\qquad
 d(\rho\omega_t)=\rho_0(A_s(K_t)_{zz}+A C_t)\,ds\wedge dz .
$$
Indeed $\Gamma^s_{sz}=A_z/A$ and $C_t=\partial_s(K_t)_{zz}-\partial_z(K_t)_{sz}-(A_z/A)(K_t)_{sz}$.

Take a fixed smooth target $d_*$ and $0<h<1$ with $h^2/\rho^2>\max(0,d_*)$. In R4291 set
$$
 \beta=\rho^{-2}-d_*,\qquad r=\frac{1-h^2}{\rho^2\beta}.
$$
At every clock use the actual R4275 first profile $F_t=f/c_t$ and its actual R4283 first-phase primitive. For the **additional** two-mode construction replace only $a_t$ by $a_t+(d_t-d_*)/c_t$. The modified determinant is $-d_*$, so $\kappa=\rho/2$ and $\mu=h/2$ are time independent. The two required forms are $(\rho\omega_t\pm h\,ds)/2$. Apply R4283's rectangular integration to both with $z_0=0$. The entire error is a common multiple of $ds$, with absolute coefficient at most
$$
 m_t=\tfrac12\rho_0\left|\int_0^z(A_s(K_t)_{zz}+A C_t)(s,v)\,dv\right|.
$$
The resulting phase functions can be chosen to differ by exactly $hs$. In R4283's error formulas use the derivative translating both secondary phases equally. Their difference angle in the mixed primitive of R4291 then has no discrepancy. The local length is $A/N$.

Using the physical $a_t$ instead of the surrogate costs at most $|d_t-d_*|/|c_t|$ in leading curvature. The leading additional metric residual in unscaled units is exactly
$$
 2\frac{d_t-d_*}{c_t}(W-c_t W_p^2/2)\, e^1\otimes e^1
$$
where $e^1=A\,ds$. This follows by subtraction in $E(F_t+u)-E(F_t)$, so no first-profile height enters the charge. The actual curvature can instead be tested directly.

Let $|\mathcal K|\le M^2$ and $|\partial_s\mathcal K|\le L$ for the Gaussian curvature of $G$. Along a normal segment of length $w=|z|$, write $k=\sup|(K_t)_{zz}|$ and $C=\sup |C_t|$. Then
$$
 m_t\le \frac{\rho_0}{2}\cosh(Mw)\big(kLw^3/6+Cw\big).
$$
In fact $A_{zz}=-\mathcal K A$ with the stated initial values gives $|A|\le\cosh(Mw)$ by the twice integrated equation and positive iteration. Differentiating gives the same equation for $A_s$ with zero initial data and forcing bounded by $L\cosh(Mw)$. The corresponding positive majorant is $Lw\sinh(Mw)/(2M)$ by direct differentiation, with its continuous value at $M=0$. Integrate using $\sinh(Mw)\le Mw\cosh(Mw)$. This shows the cubic dependence of the first term. In particular for a common isometric motion with $A_s=0$, both extra phase forms close at all active clocks.

This estimate is for the indicated Fermi coordinates. An approximate coordinate construction needs a separate discrepancy test. Physical bounds still require the slow derivatives and the actual nonlinear realization. No parameter estimates on an entire B or pressure arc are presumed.
