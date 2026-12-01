# R1280. An exactly constrained whole-torus family with spatial transverse sections, two fixed material values, and a finite decrease of the longitudinal error

**Proved for the actual closed torus in R1277.** One finite change of its phase-dependent position keeps the initial immersion, both specified world labels and both transverse metric coefficients. Its worst relative error is less than $.904$; on the original movie a specified station has error greater than $.927$. The entire new circular-section comparison has normal radius $.30$. About this new movie the map from Cartesian positions to the two full transverse Gram functions **and the two three-component marked positions** has a smooth tame family of right inverses for its linearizations on a neighborhood. A rescaled nonlinear lifting gives genuine nonplanar sections at every positive time with the same two exact metric rows and the same marked positions. They retain all-phase normal radius $>.29$ and whole relative error $<.905$. The metric in every comparison is the one actual initial metric of R1277. The longitudinal row of an isometry and convergence to it remain open.

## 1. The common coordinates and a finite change keeping the two marks

Use the center $C(q)=(\cos q,\sin q,\epsilon\sin 2q)$, $\epsilon=.01$, its increasing arclength $s$ of period $L$ starting at $q=0$, and its Frenet frame $(T,N,B)$. Put $\rho=.30$. The normalized derivative formulas give
$$
 |C_q|^2=1+4\epsilon^2\cos^22q,\quad
 |C_q\times C_{qq}|^2=1+16\epsilon^2\sin^22q+4\epsilon^2\cos^22q,\quad
 \tau=-6\epsilon\cos2q/|C_q\times C_{qq}|^2.
$$
Here $.9993<\kappa<1.001$, using $|C_{qq}|\le\sqrt{1+16\epsilon^2}$ for the upper bound and $|C_q\times C_{qq}|\ge1$ for the lower. Set $\Sigma(s)=\int_0^s\tau\,ds$. Its integrand in $q$ changes sign under reflection about $\pi/4$ in each successive quarter with alternating sign, has modulus $<.061$, and its primitive is zero at every multiple of $\pi/2$. Thus $|\Sigma|<.048$, $\Sigma$ has period $L/2$, and $|\kappa\cos\Sigma-1|<.002$. Write
$$
 D_s(z)=N(s)\Re(e^{-i\Sigma(s)}z)+B(s)\Im(e^{-i\Sigma(s)}z)
$$
for the parallel normal frame evaluated on a fixed complex vector $z$. The Frenet equations give $\partial_s D_s(z)=-\kappa\Re(e^{-i\Sigma}z)T$. We use the *one fixed material change* $\phi=v+\Sigma(s)$ at every time. The original two marks become $(s,\phi)=(0,\pi),(L/2,\pi)$.

For $0\le t\le1$ define $\alpha=\pi t/2$, $e=\sin(\alpha/2)$, $\lambda=1-.61e$, $c=29/25$, and
$$
 \beta=2\arcsin(ce),\quad d=2(c^2-1)e^2,\quad
 a=\rho(e^{i\beta}-e^{i\alpha}),\quad
 C_t^{\,*}=\lambda C+D_s(a),\qquad
 X=C_t^{\,*}+\rho D_s(e^{i(\phi+\beta)}).
\tag{1}
$$
Every map here is single-valued and smooth on both true periods. At $\phi=\pi$ the offset sums to $-\rho D_s(e^{i\alpha})$, exactly as in R1277, even before restricting to the two marks. At $t=0$ the whole surface is the original $F_0$. Set
$$
 \ell=\lambda-\kappa\Re(e^{-i\Sigma}a),\quad m=\lambda+\rho d,\quad
 w=\phi+\beta-\Sigma,\quad H=\ell-\rho\kappa\cos w,\quad
 H_0=1-\rho\kappa\cos(\phi-\Sigma).
$$
Then $(C_t^{\,*})_s=\ell T$, $X_s=HT$, and $X_\phi=\rho E_2$ with $E_2=-N\sin w+B\cos w$. The outward normal is $n=N\cos w+B\sin w$. Thus the metric is exactly $H^2 ds^2+\rho^2d\phi^2$. The common target has $H_0$ in place of $H$. Equality of the two transverse rows also holds in the original $(q,v)$ chart: a difference proportional to $ds^2$ pulls back to a difference proportional to $dq^2$.

## 2. Strict bounds over the entire movie

Since $\cos\beta-\cos\alpha=-d$ and $|\sin\beta-\sin\alpha|\le|\beta-\alpha|\le2(c-1)e/\sqrt{1-c^2/2}<.56e$, we have
$$
 |\ell-m|\le \rho[.002 d+1.001(.048)(.56)e]<.009e.
\tag{2}
$$
In particular $m>.672$ and $\ell>.665$ (minimize the decreasing quadratics up to $e=1/\sqrt2$). For every number $b$, the norm of the oscillatory angular part of $H-bH_0$ is at most
$\rho\kappa\sqrt{(1-b)^2+4bc^2e^2}$ for $b>0$. Therefore
$$
 H-.31H_0\ \ge .69-.619e+.20736e^2
       -.3003\sqrt{.69^2+4(.31)c^2e^2}>0.
$$
The right side is decreasing and positive at $1/\sqrt2$ (greater than $.010$ using $.707<1/\sqrt2<.708$). In the other direction,
$$
 1.32H_0-H\ \ge .32+.601e-.20736e^2
      -.3003\sqrt{.32^2+4(1.32)c^2e^2}>0.
$$
This right side is concave and positive at both endpoints (greater than $.06$). We obtained
$$
 .31<H/H_0<1.32,\qquad
 \sup_{t,s,\phi}\|g_0^{-1/2}(X^*g_{\rm Eucl}-g_0)g_0^{-1/2}\|_{\rm op}
 <1-.31^2=.9039.
\tag{3}
$$
At $q=0$, $v=-\pi/2$, $t=1$ the *original* R1277 ratio is $\lambda-\rho/(1+4\epsilon^2)<.269$, giving original whole error $>1-.269^2>.927$. Equation (3) is a decrease of the actual whole supremum. Unlike the original short movie, (1) is allowed to overshoot the target at other material positions.

Here is a global check on the changed physical center, including distant feet. At each fixed phase $m$ is constant, and any oriented center chord along a material arc of $q$-length at most $\pi$ differs from $m$ times the corresponding chord of $C$ by less than $.009(1/\sqrt2)\pi\sqrt{1+4\epsilon^2}<.021$. The error in its dot product with $C_q$ is also less than $.021$, using $1+4\epsilon^2$ instead of its square root in the last bound. With $\Delta$ in $(0,\pi]$ for the shorter positively oriented arc, the original chord dot product is $\sin\Delta[1+4\epsilon^2\cos2q\cos(2q+\Delta)]$. For $.04\le\Delta\le\pi-.04$ its $m$ multiple exceeds $.021$. For $0<\Delta<.04$ the exact derivative of the changed center is $\ell C_q$ and $C_q(q)\cdot C_q(q+u)\ge\cos(.04)-4\epsilon^2>0$ along the arc. Thus a double normal can only have $\Delta>\pi-.04$, for which its length exceeds $2m\cos(.02)-.021>1.32$, by the plane projection of the original chord. These same estimates exclude self-intersections (in the last interval the chord itself has positive length). The tangent to the changed center is $T$ and its curvature is $\kappa/\ell$. The usual first-contact normal-bundle criterion proved in R1273 §2 now gives center reach greater than $.65$. The radius-$\rho$ tube (1) consequently has all signed normal distances $|z|<.30$ embedded: the offset is obtained from the same center normal bundle by substituting $\rho+z$ for $\rho$, between zero and $.60$. The center itself has a circle of nearest surface feet, so the surface reach is exactly $.30$.

The unchanged initial diameter is $2.6\le D_0<2.601$. The marked half chord still changes from $1.30$ to less than $.570$, hence the material distance modulo all Euclidean motions is greater than $.730$. At $t=1$, $|a|=\rho|e^{i\beta}-e^{i\alpha}|\le .30(.56)/\sqrt2<.119$, so the actual terminal diameter is at most $2(\lambda\sqrt{1+\epsilon^2}+.119+.30)<1.978$. The Hausdorff quotient by all Euclidean motions exceeds $.311$ at this endpoint. All reach, diameter, and displacement statements here concern the same actual field (1).

## 3. A right inverse for the two full rows near the actual field

Write $\Phi(X)=(|X_\phi|^2,X_s\cdot X_\phi)$. This section treats arbitrary smooth nearby Cartesian maps, without requiring them to satisfy any metric row. Fix a phase or retain phase as an additional smooth parameter. Use the adapted frame
$$
 l=|X_\phi|,\quad E_2=X_\phi/l,\quad b=X_s\cdot E_2,\quad
 a_1=|X_s-bE_2|,\quad E_1=(X_s-bE_2)/a_1.
$$
Select the normal $n$ continuously with the sign at (1). Define $\omega_i=(E_1)_i\cdot E_2$ and $k_{ij}=(E_j)_i\cdot n$, for $i=s,\phi$, $j=1,2$. At (1), $l=\rho,a_1=H,b=0,k_{\phi2}=-1$. These three denominators stay separated from zero on a neighborhood. For prescribed *arbitrary whole* variation $(f_0,g_0')$ of the two rows set $f=f_0/(2l)$ and $g=g_0'-bf$. For $W=xE_1+yE_2+zn$ the first equation and the remaining mixed equation become
$$
 z=\frac{y_\phi+\omega_\phi x-f}{k_{\phi2}},\qquad
 x_\phi+c_1x=-(l/a_1)y_s+B y_\phi+\omega_\phi y+g/a_1-Bf,
\tag{4}
$$
$$
 B=\frac{a_1 k_{\phi1}+l k_{s2}}{a_1 k_{\phi2}},
 \qquad c_1=l\omega_s/a_1-B\omega_\phi .
$$
Indeed $W_i\cdot E_1=x_i-y\omega_i-zk_{i1}$ and $W_i\cdot E_2=y_i+x\omega_i-zk_{i2}$. These formulas prove (4) in the whole nearby domain, including nonorthogonal material charts.

Define $I(s,\phi)=\exp\int_0^\phi c_1(s,u)\,du$ on a cut interval; it need not be periodic. Solve the second equation (4) with the gauge $x(s,0)=0$. Equality $x(s,2\pi)=0$ holds precisely when the integral of its right side times $I$ vanishes. Once the values agree, all angular jets agree by (4), and the source and coefficients are periodic. Use just two free angular profiles in $y$,
$$
 j(\phi)=\sin(\phi+\beta),\qquad y=p(s)+d_1(s)j(\phi).
$$
Coefficients below are phase dependent, with integrations in $\phi$ over $[0,2\pi]$:
$$
 A=\int I l/a_1,\quad A_1=\int (I l/a_1)j,\quad
 C_0=-\int I\omega_\phi,\quad C_1=-\int I(Bj_\phi+\omega_\phi j),
 \quad G=\int I(g/a_1-Bf).
$$
The angular endpoint condition is the exact longitudinal ODE
$A p'+A_1d_1'+C_0p+C_1d_1=G$. Write $\mu=A_1/A$, $u=p+\mu d_1$,
$n_0=-C_0/A$, and $h=\mu'+C_0\mu/A-C_1/A$. Then
$$
 u'-n_0u=h d_1+G/A.
\tag{5}
$$
At the reference (1), $E_1=T$, $\omega_s=-\kappa\sin w$, $\omega_\phi=B=0$ and $c_1=-H_\phi/H$. Thus $I=H(s,0)/H(s,\phi)$ and $\mu$ is the average of $j$ with positive weight $H^{-2}$. In particular
$$
 \mu_*=\frac{\rho\kappa}{\ell}\sin\Sigma,\qquad
 h_*=\mu_*',\qquad h_*(0)=\frac{\rho\kappa(0)}{\ell(0)}\,\tau(0)\ne0 .
\tag{6}
$$
For the integral identity, shift to the angular variable $w$; the sine-odd part integrates to zero. The integral of
$\partial_w[\sin w/(\ell-\rho\kappa\cos w)]$ gives $\ell\int\cos w/H^2=\rho\kappa\int1/H^2$. The quantities in (6) are those of the changed center (including $\ell$), with $\tau(0)=-6\epsilon/(1+4\epsilon^2)$ taken in the original arclength. Compactness in time and (6) give a uniform positive lower bound on $\int_0^L h_*^2ds$.

Set $D(s)=\exp[-\int_0^s n_0]$, $d_1(s)=d_* h_*(s)$, where
$$
 d_*=-\frac{\int_0^L D G/A\,ds}{\int_0^L D h h_*\,ds}.
\tag{7}
$$
The denominator remains uniformly positive near (1). Solve (5) with $u(0)=0$ by its integrating factor; (7) gives $u(L)=0$. Periodicity of its jets follows from the ODE. Recover $p=u-\mu d_1$, $y$, the explicit angular primitive $x$, and $z$ in (4). This defines a genuine linear right inverse $R_X$ for $D\Phi_X$ on arbitrary two-row data. No spatially unclosed frame is developed and no finite projection replaces a source. Every auxiliary cut primitive is used only through endpoint-compatible final functions.

On compact periodic smooth fields, all the displayed operations are smooth tame. More explicitly, first and second derivatives of the reference position generate the connection coefficients; at most one additional $s$ derivative is used in $h$. The right sides use only multiplication, smoothly bounded-away-from-zero divisions, differentiations of fixed finite order, integration over fixed intervals, endpoint evaluation, and exponentials on bounded zeroth-order sets. Their compositions obey the usual differentiated product estimates with a fixed finite derivative loss, including derivatives with respect to the position and the passive phase. In particular no inverse of an operator of unbounded differentiability cost has been assumed. The open domain can be specified by $C^3$ closeness, with additional low norms bounded if needed for a chosen tame grading.

## 4. Six exact scalar outputs at the two marks

Let $P_0=(0,\pi)$ and $P_1=(L/2,\pi)$ in the present chart. Set $\mathcal P(X)=(\Phi(X),X(P_0),X(P_1))$ with phase-dependent evaluation understood. Starting with $R_X$ for the two rows, write the remaining desired position errors as $v_0,v_1$. Put $d_X=X(P_0)-X(P_1)$. At (1) its radial component at the first station is $2(\lambda+\rho\cos\alpha)>1.13$. The parallel normal translation of each section
$$
 U(s,\phi)=D_s(-1)
$$
satisfies $U_\phi=0$ and $U_s=\kappa\cos\Sigma\,T$, hence $D\Phi_{X_*}U=0$ for the reference $X_*$ in (1). Its two marked values differ by $2e_x$. For a general nearby $X$ use $U_X=U-R_XD\Phi_X U$. It belongs to the true kernel and
$d_X\cdot[U_X(P_0)-U_X(P_1)]$ stays uniformly positive. Subtract a multiple of its two mark values from the required pair so that the remaining $v_0-v_1$ is perpendicular to $d_X$; add that multiple of $U_X$ to the physical variation. For the remaining pair the rigid variation $\Omega\times X+v$ is sufficient: take $\Omega=d_X\times(v_0-v_1)/|d_X|^2$, $v=v_0-\Omega\times X(P_0)$. This proves the smooth tame right inverse $\mathcal R_X$ for $D\mathcal P_X$. It imposes six actual mark coordinates, for each phase independently.

To make smoothness in the full given phase interval literal one may use compact-manifold-with-boundary smooth gradings. Equivalently extend $\alpha$ to a smooth periodic function on a larger time circle which agrees with $\pi t/2$ on $[0,1]$ and takes values in a small enlargement of $[0,\pi/2]$. Such an extension follows by extending it linearly a short distance, smoothly flattening its slopes there, and smoothly returning between the extreme values on the rest of the circle. All immersion and inverse denominators retain their strict margins by continuity. Smooth function spaces on the resulting compact tori (and phase-only circles for the marks) are tame. No time periodicity is imposed on the original movie endpoints. Formula (7) and the two mark corrections work pointwise in phase and differentiate tamely in that variable, so they constitute one right inverse on this product space.

## 5. Nonlinear spatial sections on the same exact two rows

The following construction uses the freedom *left after* imposing the two complete rows and the two marks. At (1) choose $J(s)=\sin(2\pi s/L)$ and $x=J(s)\cos(3\phi)$. Solve explicitly for $y$ by
$$
 y_s=\kappa\sin w\,x-(H/\rho)x_\phi,\qquad
 y(s,\phi)=-\tfrac12\int_s^{s+L/2}
       [\kappa\sin w\,x-(H/\rho)x_\phi](u,\phi)\,du.
\tag{8}
$$
The integrand is antiperiodic under $s\mapsto s+L/2$, so (8) gives the stated derivative and an antiperiodic, hence periodic, primitive. By (4),
$W=xT+yE_2-y_\phi n$ preserves both rows to first order. Make its mark variations exactly zero by adding the reference $U$ and the rigid field from §4. Denote the resulting field by $W_0$; this operation adds to its $T$ component at any fixed $s$ only angular modes of degrees zero and one. In particular at $s=L/4$ the coefficient of $\cos3\phi$ in $W_0\cdot T$ is one, for every phase.

For clarity, a first-order kernel alone does not justify the assertions below. Write $X_*$ for (1) on the extended phase space of §4. Seek an actual map
$$
 X_{\eta}=X_*+\eta eW_0+\eta^2e^2Z_\eta
\tag{9}
$$
with $\mathcal P(X_\eta)=\mathcal P(X_*)$. Here $\eta$ is a scalar and the unknown $Z$ is an unrestricted Cartesian field on both space circles and the extended time circle. Define a rescaled operator $\Psi(\eta,Z)$ by removing $\eta^2e^2$ from the difference in these four outputs. It extends smoothly, even where $\eta e=0$: its two metric outputs are exactly
$$
 D\Phi_{X_*}Z+
 \bigl(|(W_0+\eta eZ)_\phi|^2,\
             (W_0+\eta eZ)_s\cdot(W_0+\eta eZ)_\phi\bigr)
$$
and its mark outputs are $Z(P_i)$. The derivative in $Z$ on its entire nearby open domain is $D\mathcal P_{X_*+\eta eW_0+\eta^2e^2Z}$, including at zeros of $e$. This calculation uses that $e$ has no $s$ or $\phi$ derivative. At $\eta=0$ choose
$$
 Z_*=-\mathcal R_{X_*}\bigl(|(W_0)_\phi|^2,
                   (W_0)_s\cdot(W_0)_\phi,0,0\bigr).
$$
Then $\Psi(0,Z_*)=0$. For the map $(\eta,Z)\mapsto(\eta,\Psi(\eta,Z))$ a smooth tame right inverse of its derivative first copies the scalar input $\dot\eta$, then applies $\mathcal R_{X_*+\eta eW_0+\eta^2e^2Z}$ to the remaining source minus $\partial_\eta\Psi\,\dot\eta$. The linear family thus exists on an open neighborhood in the full nonlinear domain. Hamilton's surjective Nash–Moser theorem III.1.1.3 gives a smooth local right section. For $|\eta|$ sufficiently small take the section at $(\eta,0)$, obtaining bounded smooth $Z_\eta$ and (9) on all original phases. This argument needs neither a smooth section prescribed in advance on a constraint manifold nor estimates obtained solely at a single linearization. At $t=0$ formula (9) leaves the whole initial immersion exactly unchanged.

For sufficiently small fixed nonzero $\eta$, the material curve $s=L/4$ is genuinely nonplanar for every $0<t\le1$. If this curve were planar, the three points with $\phi=0,2\pi/3,4\pi/3$ would determine its plane; the reference triangle has a fixed nonzero area. The unit plane normal chosen near $T$ is $T+O(\eta e)$ uniformly, including as $t\downarrow0$. At first order its change dotted with the reference circle contains only modes zero and one. More directly, take the $\cos3\phi$ coefficient of (9) dotted with that constant plane normal. The reference term vanishes identically at this harmonic, the coefficient from $\eta e W_0$ is $\eta e[1+O(\eta e)]$, and the remaining coefficient is $O((\eta e)^2)$ with a uniform constant. This contradicts zero. The physical reference itself makes a finite change of clock, leaving a fixed strict gap in (3); taking the small spatial perturbation preserves whole error $<.905$. This uses the same $g_0$ and both exact transverse coefficients, leaving only the $ss$ coefficient. The actual half-chord witness is identical to that in §2. Endpoint diameter separation remains $>.30$ in the Hausdorff quotient by a uniform $C^0$ choice.

Finally the signed normal map of (1) on the compact tube $|z|\le.29$ is an embedding at every phase, with nonzero differential. Including the phase as an unchanged additional coordinate gives an embedding over the entire compact interval. $C^2$ convergence in (9) implies $C^1$ convergence of these signed normal maps. The embedding condition persists: finitely many inverse-function neighborhoods handle nearby domain points and the complement of these neighborhoods among domain pairs has a positive distance between image points by compactness. Apply the argument with any one fixed radius strictly between $.29$ and $.30$ to obtain stated reach $>.29$. This pays the full signed normal product on the new spatial field. Formula (3) and the strict longitudinal error bound for (9) are finite decreases relative to R1277; no zero of the remaining longitudinal functional, uniform all-step inverse for that third row, or ppm convergence follows from this proof.

**Primary analytic input.** R. S. Hamilton, *The inverse function theorem of Nash and Moser*, Bulletin of the American Mathematical Society (N.S.) 7 (1982), 65–222, Theorem III.1.1.3, p. 172. The local surjection theorem is applied to the augmented, rescaled map in §5; its neighborhood hypothesis is verified in §§3–4. [AMS, original article](https://www.ams.org/journals/bull/1982-07-01/S0273-0979-1982-15004-2/S0273-0979-1982-15004-2.pdf#page=108)
