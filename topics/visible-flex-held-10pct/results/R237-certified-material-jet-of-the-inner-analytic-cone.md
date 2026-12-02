# R237. A certified 387/388-mode material port and an exact join to the analytic cone

**Proved.** At the interior shoulder cut $s_m=1.5949426040405668$, take the R224 analytic cone of the signed curve 9ce5681d and the original keep material chart. Write $Y_b(\psi)=\partial_s^bY(s_m,\psi)$ for $b=0,1,2$. There is a specified real trigonometric port $P=(P_0,P_1,P_2)$, with odd horizontal modes through 387 and even vertical modes through 388. The following upper bounds hold on the entire circle for $\sum_{j=1}^3\|\partial_\psi^d(Y_{b,j}-P_{b,j})\|_\infty$. Rows give the material radial derivative, columns the material angular derivative.

| $b$ | $d=0$ | $d=1$ | $d=2$ |
|---:|---:|---:|---:|
| 0 | $2.90604\,10^{-15}$ | $7.51137\,10^{-13}$ | $4.24307\,10^{-10}$ |
| 1 | $8.62723\,10^{-14}$ | $3.06263\,10^{-11}$ | $1.70949\,10^{-8}$ |
| 2 | $1.06881\,10^{-11}$ | $5.02160\,10^{-9}$ | $3.05949\,10^{-6}$ |

Every port restricted to the earlier 175/176 modes incurs respective uniform errors larger than $1.35177\,10^{-11}$, $9.77736\,10^{-10}$ and $6.59548\,10^{-8}$ in the **vertical components** of the three successive radial jets. An inner shoulder ending in the stated $P$ has an explicit finite-width correction giving exactly the analytic cone's complete Cartesian two-jet. The numerical increment for that correction below is conditional on the matching finite port. The underlying unmarked metric and the four marked disks of R212 are fixed throughout.

## Recovering the conical jets in the common material chart

Let $\Gamma(\xi)$ be the actual lab Fourier curve, $h=|\Gamma'|$, $\mu=\langle h\rangle$, $R=.295$, $E=1+W^2$ for the stored $W$, and $\theta_0=\xi+q(\xi)$ with $q'=h/\mu-1$, $q(0)=0$. Use the Frenet frame $T,N_F,B$, signed coefficients $a=-1/(\mu\kappa)$ and $d=-\sqrt{E-a^2}$, $A=(aN_F+dB)/\sqrt E$, and $n=(dN_F-aB)/\sqrt E$ at the starting curve. Let $C=\mu\kappa d/\sqrt E$ and $b$ be the signed R218 ruling slope. For an explicit evaluation write
$$
 P_*=\Gamma'\cdot\Gamma',\quad D=\Gamma'\times\Gamma'',\quad H=D\cdot D,\quad Q=E\mu^2H-P_*^3,\quad
 b=-{\sqrt E\,\mu P_*h\over H}
 \left({D\cdot\Gamma'''\over\sqrt Q}-{3P_*'H-P_*H'\over2Q}\right).
$$
All primes in this expression differentiate the original finite curve with respect to $\xi$. At $r=r(s_m)$ set
$$
 t={r^2-R^2\over R+\sqrt{r^2+b^2(r^2-R^2)}},\quad
 c=(R+t)/r,\quad u=bt/r,\quad \Delta=\operatorname{atan2}(bt,R+t).
$$
Here $c^2+u^2=1$. The physical azimuth is $\phi=\theta_0+\sqrt E\Delta$, and its derivative with respect to $\theta_0$ is
$$
 J=1+\sqrt E\,b_{\theta_0}
 {1-(R/r)/\sqrt{1+(1-(R/r)^2)b^2}\over1+b^2}.
$$
Use R224's signed orientation and center $O$. The ruling is $Y=O+(R/\mu)(\Gamma-O)+t\sqrt E(A+bT)$. Direct differentiation of the straight ruling gives
$$
 Y_r=\sqrt E(cA+uT),\qquad Y_\phi=r(-uA+cT).
$$
The normal coefficients of the second derivatives are
$$
 h_{rr}={CE(bc-u)^2\over rJ(c+bu)},\qquad
 h_{r\phi}=-{C\sqrt E(bc-u)\over J},\qquad
 h_{\phi\phi}={Cr(c+bu)\over J}.
$$
Indeed $n$ is constant along a ruling, so the second form has its ruling in its kernel. At fixed $r$, $n_\phi=(n_{\theta_0})/J$; dotting with the two displayed first derivatives yields the last two coefficients, and the rank-one identity gives the first. The connection of $E\,dr^2+r^2d\phi^2$ supplies the tangential parts $0,Y_\phi/r,-rY_r/E$, respectively.

In the material chart $\phi(s,\psi)=\psi-e(s)\sin(2\psi)/2$. The original signed profile supplies $r,r_s,r_{ss}$ and the original quintic warp supplies $e,e_s,e_{ss}$. Thus $Y_s=r_sY_r+\phi_sY_\phi$, and
$$
 Y_{ss}=r_s^2Y_{rr}+2r_s\phi_sY_{r\phi}+\phi_s^2Y_{\phi\phi}+r_{ss}Y_r+\phi_{ss}Y_\phi .
$$
This calculates the derivatives at fixed $\psi$, including the motion of the angular chart.

## Uniform Fourier enclosure and lower bounds

Use the complex Laurent algebra with coefficient weight $(1+|j|/16)^2$, and use $|\Re z|+|\Im z|$ as the complex norm. The weight is submultiplicative. The verifier retains centers with $|j|\le1024$ on the $2^{-150}$ integer lattice. Exact convolution accumulates discarded modes and rounding into the ball radius. A reciprocal candidate $Z$ is validated by $\eta=\|1-fZ\|<1$, giving inverse error at most $\|Z\|\eta/(1-\eta)$. Reciprocal square roots use $\|1-fZ^2\|<1$, the signed positive branch at zero, and the binomial tail. Every quotient and square root in the preceding formulas is evaluated in these balls. The additive angle $\Delta$ can be formed as the zero-at-zero primitive of $\Delta_b b_\xi$, using precisely the quotient in the formula for $J$. This keeps its integration constant fixed by the reflection symmetry.

Write $\psi=\xi+v$. Its periodic correction solves
$$
 v=q+\sqrt E\Delta+(e/2)\sin(2(\xi+v)).
$$
For a computed center $\bar v$ the residual norm is at most $9.96105\,10^{-17}$. On its verified ball the fixed-point Lipschitz constant is at most $.562795$, and the error radius is at most $3.98442\,10^{-16}$. The check bounds the derivative variation using the exponential series in the weighted algebra and verifies residual plus Lipschitz constant times radius is at most the radius. It establishes the signed real inverse. With $V=d\xi/d\psi=(1-e\cos2\psi)\mu/(hJ)$ one obtains $\|V\|\le1.520212$.

The finite coefficients are defined by the stored binary numbers. They are computed from the constant coefficient of each weighted jet times the corresponding cosine or sine of $k\psi$, with Jacobian $d\psi/d\xi=1/V$. Irrespective of this choice of centers, each resulting finite polynomial is substituted back into its original analytic jet. Powers of $\exp(i\psi)$ are enclosed by products in the same algebra. If the residual has center $(f_k)$ and radius $\eta$, then $\|\partial_\xi^j f\|_\infty\le\sum |k|^j|f_k|+16^j\eta$ for $0\le j\le2$. Use $\partial_\psi=V\partial_\xi$ and $\partial_\psi^2=V^2\partial_\xi^2+VV_\xi\partial_\xi$. Summing the three coordinate bounds gives the table.

For the lower bounds take the actual vertical cosine coefficient of $P_b$ at mode $182,178,180$, respectively. Every old-space polynomial has complex coefficient zero there. For any scalar residual its complex Fourier coefficient has magnitude at most its uniform norm. Hence half the absolute finite cosine coefficient minus the $d=0$ error above gives a lower bound valid for *every* choice of earlier coefficients. The verifier rounds each such lower bound down.

## Exact left completion

Let a $C^2$ left field have radial jets $P_b$ at $s_m$, allowing the same constant vertical placement on both sides. Let $H_b$ be the degree-five cardinal polynomial with $H_b^{(i)}(0)=\delta_{bi}$ and $H_b^{(i)}(1)=0$ for $0\le i\le2$. On $s_m-w\le s\le s_m$ add
$$
 Z=\sum_{b=0}^2(-w)^b H_b((s_m-s)/w)(Y_b-P_b).
$$
The correction has zero two-jet at the left end. At the right end all three radial jets are prescribed as functions of the same $\psi$, so their required angular and mixed derivatives coincide there as well. Continuing by the exact ruling gives an exact $C^2$ joint. If the stored shoulder endpoint differs from $P_b$, its own signed finite coefficient differences enter the same formula and must be paid.

For $w=1/50$ the sixfold-subdivided rational Bernstein hulls give $\|Z_s\|_\infty\le3.73208\,10^{-13}$ and $\|Z_\psi\|_\infty\le9.06859\,10^{-13}$. An orthonormal frame for the material target uses $(\partial_s-\phi_s\partial_\psi/\phi_\psi)/h_p$ and $\partial_\psi/(r\phi_\psi)$, with $h_p=d\ell/ds$. Using the original lower bounds for $h_p,r$, $\phi_\psi\ge1-\max e$, and $|\phi_s/\phi_\psi|\le\max|e_s|/(2\sqrt{1-(\max e)^2})$ gives $\|dZ\|_g\le5.11928\,10^{-12}$. For any actual inner base with independently established relative Gram defect $\epsilon\le10^{-6}$, the correction therefore adds at most $1.02386\,10^{-11}$ by $2\sqrt{1+\epsilon}\|dZ\|_g+\|dZ\|_g^2$. This is an increment estimate. The complete inner shoulder, its original metric error, geometry and joint refinement still require their own bounds.


The local radius gives a sharper bound at the same width. Write $L=1.9162102857354486$ for the original binary domain end, $\alpha$ for the true meridian angle and $h_-,h_+$ for the original coordinate-derivative bounds $[.9999999999999999,1.0000000000000002]$. The piecewise turns have $|\partial_\ell\alpha|\le1.95$, remain above $-\pi/2$, and end below $-\pi/4$. On this strip, $\alpha\le-\pi/4+1.95h_+(L-s_m+w)<0$. Thus $r_s=h_p\sin\alpha<0$ and $r(s)\ge r(s_m)$. From $s_m$ to $L$ the slope is the constant $-1/\sqrt E$ in meridional arclength. Consequently
$
 r(s_m)\ge R+h_-(L-s_m)/\sqrt E>.6156127 .
$
The last inequality follows by squaring the two positive sides, using the original binary $R,W$. Put $z_0=4(s_m-w)/L-3$, $z_1=4s_m/L-3$ and $e_0=.45299999999999996$. Both lie between zero and $1/2$. Direct rational evaluation gives $e_{\max}=e_0[1-z_0^3(10-15z_0+6z_0^2)]<.386368$ and $\big[60e_0 z_1^2(1-z_1)^2/L\big]^2<.750318^2(1-e_{\max}^2)$. With the same $Z_s,Z_\psi$ already bounded, a rounded-up check is
$
 \left({3.73208\,10^{-13}+.750318(9.06859\,10^{-13})\over h_-}\right)^2+
 \left({9.06859\,10^{-13}\over .6156127(1-.386368)}\right)^2
 <(2.62168\,10^{-12})^2 .
$
The metric increment on this actual material strip is therefore **less than $5.24337\,10^{-12}$** for every matching left field with independently established $\epsilon\le10^{-6}$. A common vertical translation gives the same estimate.

## Reproduction

Use the public run 46957370332, artifact 15650911201, ZIP SHA-256 d527a9a080a6009bdd43f5233f07b507a6b4348ff57be6391843a1d7eafe4016. In scripts/resume_980f70e5 run the following with the Python path set by its workflow.

~~~bash
python wiener_inner_cone_port.py --raw parameters/keep-shared-cap/raw-100.json --fixed parameters/keep-shoulder/fixed-target.json --physical parameters/keep-shoulder/physical.json --derive 387 --limit 1024 --out cert-387.json
python lift_inner_cone_port.py --certificate cert-387.json --port cert-387.npz --physical parameters/keep-shoulder/physical.json --width 1/50 --base-metric 1/1000000 --out conditional-lift.json
~~~

The three input SHAs are 9ce5681d70b3c0758a3eaaebdb6ca008077865b5e8237abbb27d4fdf7ec6e2f7, 8653df55c241b30f7bab14d0441816e6e0b60a20d4eb296ec9ea8e80c5a1b77b and 83686ff61f197e6f0eb7e41e383d18197f0573e98b4227aed56036d105951870. The Wiener verifier is ab1513418645e214b33262e653462509ccdbba224ccad1ad6aaba4c3ed1b347e and its algebra is 61da7136245354aba45a9b1674350998128bd58651e2b38956d2e220b06354ae. The resulting finite port is 71a76ffe58b0bd5bad7c15e8f31b0d7af63fde11770ebf9d88cb9a6d55685943 and the nine-bound certificate is 576990d5e130d2c82c342d867db4d1c4e51e2cc57364ae9f600f4911bc2b0126. The Hermite verifier is 877bd482481016a71ed9018a235e40c256531eecc4cf46f980f8c8447ba035c7.
