# R1229. A true twofold full-cap chart with a curved pole, its forced means, and its seam return

**Proved, as a full disk input theorem.** A specified smooth rotational metric with a negative-curvature starting circle and a smooth positively curved pole admits an actual embedded isometric cap for every sufficiently small twofold-periodic Sobolev incoming datum. The allowed harmonics include \(m=2\). The two real \(m=2\) polar parameters are the actual limiting Cartesian second fundamental form, not discarded modes. Both angular means, the other boundary bank, spatial holonomy, and the pole are included.

This is **not** an assertion that an R1225/R1226/R1228 flat-band mouth already lies on this cap's return graph. The cap metric at its starting circle has \(K<0\); the flat band has \(K=0\). Section 8 states the true matching equations after an actual collar. The constants in this theorem are analytic small-neighborhood constants, not a numerical admission certificate for the macro band data. No full closed example or new reach number is claimed here.

## 1. One real smooth reference, including its pole

Fix \(1<\alpha<\sqrt2\). Fix a smooth nonincreasing cutoff \(\zeta\), equal to one on \([0,2]\), zero on \([3,\infty)\), and between zero and one. Put
\[
 q(x)=1-\alpha^2\operatorname{sech}^2x\,\zeta(x),\qquad
 w''=qw,\quad w(0)=1,\quad w'(0)=0.
 \tag{1}
\]
Thus \(q(0)<0\), \(q\) is nondecreasing, its unique zero is simple, and \(q=1\) on the tail. In particular \(q'\) is strictly positive at the zero of \(q\). Set
\[
 R=w^{-1},\quad a=(1+w'^2)^{-1/2},\quad
 ds/dx=R^2/a,\quad Z'=R^2,\quad
 F_{\rm ref}(x,\theta)=(R\cos\theta,R\sin\theta,Z).
 \tag{2}
\]
The angular period is the physical \(2\pi\). The fixed metric is
\[
 g=ds^2+R(s)^2d\theta^2.
 \tag{3}
\]

Here is a direct check that this is a genuine compact cap, rather than a formal end. The positive function \(w_*=\operatorname{sech}x\) solves
\(w_*''=(1-2\operatorname{sech}^2x)w_*\). As long as \(w>0\),
\[
 (w_*^2(w/w_*)')'
 =(q-1+2\operatorname{sech}^2x)\,w_*w>0.
\]
Starting from equal value and derivative at zero, this implies \(w>0\) for all \(x\). A fixed positive lower bound on the Wronskian after any positive cut then gives \(w\gtrsim e^x\). On \(x\ge3\),
\[
 w=Ae^x+Be^{-x},\qquad A>0.
 \tag{4}
\]
The distance to \(x=\infty\) is finite. Strict increase of \(Z\) gives an embedded reference cap.

Write \(r=R\) near its pole. On this tail
\[
 w'^2=w^2-4AB,\qquad
 Z_r=-\frac{r}{\sqrt{1-4ABr^2}}.
 \tag{5}
\]
Consequently the completed pole is a real analytic radial graph in Cartesian disk coordinates \((r\cos\theta,r\sin\theta)\). Its two principal curvatures, with the normal convention below, tend to \(1\). No logarithmic flat pole is used.

Choose the normal convention of R167 so that the reference orthonormal second-form components are
\[
 N_0=a/R,\qquad M_0=0,\qquad L_0=q(a/R)^3,
 \qquad K=q(a/R)^4.
 \tag{6}
\]
Here \(L\) is the meridional component, \(N\) the angular component, and \(M\) the mixed component. At \(x=0\), \(R=a=1\), \(R_s=0\), and \(K=1-\alpha^2<0\).

The cap may start at any fixed \(c\ge0\) for which \(q(c)<0\), and includes the entire interval \(c\le x\le\infty\). A positive cut \(c\) is useful for attachment: there \(w'<0\) and hence \(R_s=-aw'>0\). This allows the intrinsic slope of a collar that starts at a flat geodesic mouth to increase toward this receiving circle. It avoids asking an everywhere negative-curvature collar to return to a second geodesic circle.

## 2. Exact shape equations and the actual polar family

Let
\[
 H=a^2,\quad \mathcal A=H'/H,\quad C=-a^2ww',
 \quad n(q;b,z)=\frac{qb^2+z^2}{1+b}.
\]
The exact finite-amplitude variables of R167, specialized to \(h\equiv1\), are
\[
 \delta N=N_0b,\qquad
 \delta M=N_0^2z,\qquad
 \delta L=N_0^3(-qb+n).
 \tag{7}
\]
Gauss is then an identity. The two exact Codazzi equations are
\[
 b_x=z_\theta-\mathcal A b+Cn,\qquad
 z_x=-q b_\theta-\mathcal A z+n_\theta.
 \tag{8}
\]
These are equations for the full second form, not a Gauss-map movie. Their derivation is also obtained by substituting \(B=Hb,Q=Hz,W=Hn\) into the actual equations of R167. From (4),
\[
 \mathcal A=-2+O(e^{-2x}),\quad C=-1+O(e^{-2x}),
 \quad q=1
 \tag{9}
\]
on the tail, with the same bounds for each fixed number of radial derivatives.

For \(\eta=(u,v)\in\mathbb R^2\), put \(c_\eta=\sqrt{1+u^2+v^2}\) and
\[
 \Phi_\eta(\theta)=
 \begin{pmatrix}
 c_\eta-1+u\cos2\theta+v\sin2\theta\\
 -u\sin2\theta+v\cos2\theta
 \end{pmatrix}.
 \tag{10}
\]
This solves the **limiting nonlinear system** of (8) exactly:
\[
 n(1;\Phi_\eta)=2(c_\eta-1),\qquad
 0=z_\theta+2b-n,\quad 0=-b_\theta+2z+n_\theta.
 \tag{11}
\]
It is not assumed to solve the variable-coefficient system at finite \(x\).

The limiting full components from (7) are
\[
 N=c_\eta+u\cos2\theta+v\sin2\theta,\quad
 M=-u\sin2\theta+v\cos2\theta,\quad
 L=c_\eta-u\cos2\theta-v\sin2\theta.
 \tag{12}
\]
The reference meridian direction tends to minus the planar radial direction. Thus in the fixed Cartesian disk frame the limiting tensor is
\[
 S_\eta=
 \begin{pmatrix}c_\eta-u&-v\\-v&c_\eta+u\end{pmatrix},
 \qquad \det S_\eta=1,\quad S_\eta>0.
 \tag{13}
\]
This explicitly pays the polar Cartesian compatibility. A merely bounded angular tensor would not do so.

All functions below are real and \(\pi\)-periodic in \(\theta\). Thus the allowed frequencies are \(m\in2\mathbb Z\), including \(m=\pm2\). This is the meaning of twofold symmetry; it is unrelated to a regularity exponent.

## 3. The full half-cylinder inverse, including \(m=2\) and both means

Fix \(0<\sigma<2\), for example \(\sigma=1/2\), and a sufficiently large \(X\ge3\). Put \(t=x-X\). For an integer \(j\ge2\), define
\[
 \mathcal V_j=\{v:
 e^{\sigma t}v\in H^1_tH^j_\theta\cap L^2_tH^{j+1}_\theta\}.
\]
Use the domain \((\eta,v)\in\mathbb R^2\times\mathcal V_j\), with the actual field
\(V=(b,z)=\Phi_\eta+v\). The source space is
\(e^{-\sigma t}L^2_tH^j_\theta\) in each component. The boundary output is
\(b^\perp(X)\in H^{j+1/2}_\theta\), with zero mean. There is no boundary datum for either mean.

First replace the coefficients in (8) by their limits and linearize at zero. The residual is
\[
 \mathcal D(b,z)=
 (b_t-z_\theta-2b,\ z_t+b_\theta-2z).
 \tag{14}
\]
At a positive Fourier frequency \(m\), its homogeneous evolution matrix has eigenvalues \(2-m\) and \(2+m\). The following solves the actual half-line problem.

* For \(m\ge4\), the growing component is integrated backwards from infinity; the decreasing component is fixed by the prescribed \(b_m(0)\). After conjugating by \(e^{\sigma t}\), the decreasing rate is \(m-2-\sigma\ge2-\sigma>0\). The resulting estimates control one radial and one angular derivative, uniformly in \(m\).
* At \(m=2\), the eigenvalues are \(0\) and \(4\). The zero eigenspace is exactly the derivative at zero of (10). The decaying remainder of its component is
  \(-\int_t^\infty F_-(r)\,dr\); its weighted bound costs \(1/\sigma\). The growing component is
  \(-\int_t^\infty e^{4(t-r)}F_+(r)\,dr\). The boundary value of \(b_2\) then determines the two real components of \(\eta\). There is neither a lost \(m=2\) boundary condition nor a free extra center function.
* At \(m=0\), both eigenvalues are \(2\); both components are the unique backwards integrals with bounded, indeed decaying, remainder. No free mean is added.

The same formulae for negative frequencies are conjugated. Sobolev summation and the one-dimensional trace inequality give a bounded isomorphism from \((\eta,v)\) to the two sources and \(b^\perp(X)\). For large frequencies the derivative bound uses
\(m/(m-2-\sigma)\le C_\sigma\); the two low sectors were treated explicitly.

The actual linear coefficients differ from (14) by \(O(e^{-2(X+t)})\). On the finite-dimensional constant center vector this difference belongs to the weighted source space; its norm tends to zero as \(X\to\infty\). On \(v\), multiplication by this difference has small norm from \(\mathcal V_j\) into the source space. A Neumann series therefore gives the same **onto inverse for the actual baseline linear system**.

For the nonlinear map use \(V=\Phi_\eta+v\), not a weighted space for \(V\) itself. The stationary identity (11) cancels every nondecaying nonlinear term. The remaining terms involving \(\Phi_\eta\) alone contain a coefficient difference from (9); every other nonlinear term contains \(v\) or its first derivatives. The weighted trace estimate
\[
 \|e^{\sigma t}v\|_{L^\infty_tH^{j+1/2}_\theta}
 \le C\|v\|_{\mathcal V_j}
\]
and the Sobolev product estimate make the residual map analytic into the stated source space for \(1+b>1/2\). Its derivative is the actual inverse just proved. The analytic implicit-function theorem gives a genuine nonlinear disk chart for every sufficiently small \(b^\perp(X)\), with **all** twofold harmonics and with no upper cutoff.

The exact mean equations are
\[
 \bar z=0,\qquad
 \bar b(x)=-H(x)^{-1}\int_x^\infty H(t)C(t)\overline{n}(t)\,dt.
 \tag{15}
\]
For the first identity, \((H\bar z)'=0\), and boundedness at the pole forces the constant to vanish. For the second, \(H\bar b\to0\) at infinity. In particular \(\bar b(\infty)=c_\eta-1\), as (10) requires. Setting this mean to zero would destroy the \(m=2\) polar family.

The same construction and estimates are uniform under the orthogonal angular projections that retain the mean and all even harmonics through a cutoff \(M\ge2\). Indeed (10) lies in every such space and (11) is still exact after projection.

## 4. Full-cap incoming estimate

Write
\[
 y=Hb,\quad r=Hz,\quad \mathcal N=Hn,\qquad
 \nu=\sqrt{-q(c)}.
\]
Here \(r\) denotes this shape variable only, not the polar radius of (5). The equations become
\[
 y_x=r_\theta+C\mathcal N,\qquad
 r_x=-q y_\theta+\mathcal N_\theta.
 \tag{16}
\]
The prescribed datum is exactly
\[
 g=(r+\nu y)^\perp(c)\in H^s(\mathbb S^1),\qquad s\ge7.
 \tag{17}
\]
It is real, twofold-periodic, and has zero mean. The other bank is not prescribed.

Let \(I=\partial_\theta^{-1}P_{\ne0}\) and \(\phi=Iy\). For the projected equations insert the orthogonal projection \(\Pi\) on nonlinear terms. Then
\[
 r=\phi_x-CI\Pi\mathcal N,\quad
 \phi_{xx}+q\phi_{\theta\theta}
 =\partial_\theta\Pi\mathcal N+C'I\Pi\mathcal N
      +CI\Pi\mathcal N_x.
 \tag{18}
\]
At the starting circle,
\[
 (\partial_x+\nu\partial_\theta)\phi
 =g+CI\Pi\mathcal N.
 \tag{19}
\]
The last term vanishes at the original waist \(c=0\). At a positive receiving cut it is a genuine quadratic boundary term and is kept.

The uniform baseline estimate needed here is the R176 multiplier argument with \(k=0\). More precisely, for sufficiently small real \(C^1\) coefficients \(e,f\),
\[
 \|\phi\|_{H^1}+\|(\phi_x,\phi_\theta)(c)\|_2
 \le C\left(
 \|\phi_{xx}+q\phi_{\theta\theta}
       -\partial_\theta\Pi(e\phi_\theta+f\phi_x)\|_2
 +\|(\partial_x+\nu\partial_\theta)\phi(c)\|_2\right).
 \tag{20}
\]
This holds uniformly in the angular projection on the mean-zero space. To check it for the present reference, set
\(m_*=e^{-(x-c)}\), \(b_*=m_*/2+\delta q\), and test against
\(m_*\phi_x+2\nu\phi_\theta-b_*\phi\). The two bulk square coefficients are
\[
 X_*=m_*+\delta q,\qquad
 Y_*=m_*q'/2+\delta q^2.
\]
They have positive common lower bounds for small fixed \(\delta>0\): the possible zero of \(q\) is simple, \(q(c)<0\), and \(q=1\) on the tail. The subtracted boundary form controls both derivatives when
\(\phi_x=-\nu\phi_\theta\), modulo the displayed boundary datum. The coefficient perturbation costs its \(C^1\) norm times these controlled squares, by integration in \(x,\theta\); no second coefficient derivative is used.

Only compact local zeroth-order and compact trace terms remain. If their absorption failed for perturbations tending to zero, a normalized violating sequence would have a nonzero baseline weak limit. At every allowed nonzero frequency the baseline equation is the real ODE
\[
 Y_m''=m^2qY_m.
 \tag{21}
\]
Its \(H^1\) end has one real recessive solution, asymptotic to \(e^{-|m|x}\). A real solution cannot satisfy
\(Y_m'(c)+im\nu Y_m(c)=0\) unless its two Cauchy data vanish. Thus the weak limit is zero and the compact terms vanish, a contradiction. This proves (20); no inverse on the angular mean is being asserted.

Choose a smooth \(\chi\) equal to zero up to \(X\) and one from \(X+1\) onward. Define \(U_s\) as the sum of
\[
 \|(y,r)\|_{L^2_xH^s_\theta},\quad
 |\eta|,\quad
 \|\chi(b,z)-\Phi_\eta\|_{\mathcal V_s}
 \tag{22}
\]
on the indicated compact-to-infinite domain. The last norm starts at \(X\); its value near \(X\) may be \(-\Phi_\eta\), which is harmless on this fixed compact overlap.

For sufficiently small projected solutions,
\[
 U_s\le C_s\|g\|_{H^s}+C_sU_s^2.
 \tag{23}
\]
Here are the points needed to keep this a full-cap estimate.

On a compact block the equations control the radial derivative of \((b,z)\) in \(L^2H^{s-1}\) by \(CU_s\), under a low-norm bootstrap \(1+b>1/2\). Radial trace and angular interpolation give \(L^\infty H^{s-1}\) control and remove that bootstrap by continuity on a small ball. In the tail, (22) controls the actual bounded field \(\Phi_\eta+v\) and its allowed derivatives. Hence \(e=n_b,f=n_z\) have \(C^1\) norms \(O(U_s)\) globally.

The exact means in these variables are
\[
 r_0=0,\qquad y_0(x)=-\int_x^\infty C(t)\overline{\mathcal N}(t)\,dt.
 \tag{24}
\]
On compact blocks the integral costs \(CU_s^2\); in the tail \(H\asymp e^{-2x}\) and \(n=O(U_s^2)\). Thus \(\|y_0\|_{L^2}=O(U_s^2)\), although the normalized mean \(\bar b\) has the nonzero limit in (15).

Apply \(\partial_\theta^s\) to (18). With
\[
 \mathcal N_s=e\,y_s+f\,r_s+E_s,\qquad
 r_s=\phi_{s,x}-CI\Pi\mathcal N_s,
\]
the principal part is exactly the perturbation in (20). Products in
\(\partial_\theta E_s\) have at least two differentiated factors, each of order at most \(s\); the second largest order is at most \(\lfloor(s+1)/2\rfloor\). The compact \(L^\infty H^{s-1}\) bound and the stronger tail norm give the \(L^2\) bound \(CU_s^2\). In \(I(\mathcal N_s)_x\), substitute (16) before estimating the high terms and use
\[
 I(A\partial_\theta v)=P_{\ne0}(Av)-I(A_\theta v).
\]
This prevents a radial-to-angular derivative loss. The logarithmic derivatives of \(H\), and the needed fixed coefficient derivatives, are bounded. At \(c>0\), the extra boundary term in (19) after \(s\) angular derivatives is bounded by \(CU_s^2\): \(I\) saves one derivative and the compact trace supplies \(H^{s-1}\). It follows from (20), recovery of \(r_s\), and (24) that
\[
 \|(y,r)\|_{L^2H^s}\le C_s(\|g\|_{H^s}+U_s^2).
 \tag{25}
\]

It remains to control the center and far norm, rather than assume them. Set \(W=\chi V\). It has zero nonconstant \(b\)-trace at \(X\), tends to \(\Phi_\eta\), and satisfies the actual far system with sources
\[
 \chi'b+C\{\chi n(V)-n(\chi V)\},\qquad
 \chi'z+\partial_\theta\{\chi n(V)-n(\chi V)\}.
 \tag{26}
\]
They are supported in the overlap. Exactly,
\[
 \chi n(V)-n(\chi V)
 =\frac{\chi(1-\chi)(qb^2+z^2)}
        {(1+b)(1+\chi b)}.
\]
The factor \(\chi\) lets the highest angular derivative fall on \(\chi V\), already controlled by (22); the other factors use the small low norm. Apply the full far inverse of Section 3, with zero boundary datum, to \(W=\Phi_\eta+(\chi V-\Phi_\eta)\). Its analytic remainder is quadratic. Equations (26) give
\[
 |\eta|+\|\chi V-\Phi_\eta\|_{\mathcal V_s}
 \le C_s\|(y,r)\|_{L^2H^s}+C_sU_s^2.
 \tag{27}
\]
This proves (23) and explicitly handles the nondecaying \(m=2\) center.

## 5. Actual existence on the whole disk, without a cutoff

For each even-frequency cutoff, use the projected polar chart at \(X+2\). Its real parameters are exactly the nonconstant Dirichlet data \(b^\perp(X+2)\), two per positive allowed frequency. The two means and \(\eta\) are outputs. Integrate the finite-dimensional equations (16) backwards to \(c\) while \(1+b>0\), and take the component containing zero on which \(U_s<\rho\) and the low bootstrap holds.

Choose \(\rho\) so small that the trace estimate from (22) stays inside the uniform far chart and (23) absorbs its quadratic term. For a fixed cutoff, bounded \(U_s\) bounds the compact states at every latitude and keeps \(1+b>1/2\), so no finite ODE breakdown occurs. The parameter closure is compact. The low bootstrap and the far-chart boundary cannot be reached; the remaining boundary has \(U_s=\rho\).

The incoming map (17) has equal real input and output dimensions. Its derivative at zero is invertible frequency by frequency: the far chart parametrizes the real recessive solution of (21), which has nonzero Dirichlet value at the far positive cut, and its incoming factor is
\[
 \frac{Y_m'(c)}{im}+\nu Y_m(c)\ne0.
\]
Equation (23) says that the only zero preimage in this component is the origin and that the component boundary avoids an incoming ball of radius independent of the cutoff. Its Brouwer degree is therefore its nonzero local degree at zero. Every sufficiently small projected \(g\) has an actual solution satisfying
\(U_s\le2C_s\|g\|_{H^s}\).

Now let the cutoff increase. The compact equations and the uniform norms give convergence, after a subsequence, in \(C^0_xH^{s-2}_\theta\) on compact latitude blocks. The two center parameters have a convergent subsequence; the weighted remainders have weak limits in their actual half-line spaces. Products and angular projections pass to (16); the boundary trace is (17); (24) passes using the uniform \(e^{-2x}\) envelope. Thus the limit solves the complete nonlinear equations on \(c\le x<\infty\) and has the full tail (10), with its correct means. No artificial endpoint is imposed at a finite large \(x\).

For uniqueness, subtract two small solutions. The difference of \(\mathcal N\) is \(e\,\delta y+f\,\delta r\) with small \(C^1\) mean-value coefficients. The linear far inverse also holds at angular order zero; for the difference its variable coefficients are controlled by the already small high-regularity states. Apply it to the difference of (26), absorbing its small coefficient terms. This bounds the difference of the polar centers and of the weighted remainders by \(C\|(\delta y,\delta r)\|_{L^2}\).

The forced mean formula (24) now gives both
\[
 \|\delta y_0\|_{L^2}+|\delta y_0(c)|
 \le C\varepsilon\|(\delta y,\delta r)\|_{L^2}.
 \tag{24a}
\]
On compact blocks this follows by Cauchy--Schwarz in the mean integral. On the tail write
\(\delta(y,r)=H(\delta\Phi+\delta v)\); \(H\asymp e^{-2x}\), the constant center difference, and the weighted remainder make the integral bounded by the small coefficient norm times the far difference norm just controlled. There is no unbounded unweighted backwards-integration operator being used.

At \(c>0\) one must also keep the boundary term. In fact
\[
 (\partial_x+\nu\partial_\theta)\delta\phi
 =\delta g+CI\delta\mathcal N,\quad
 \delta r=\delta\phi_x-CI\delta\mathcal N,\quad
 \delta y=\delta\phi_\theta+\delta y_0.
\]
Using the last two identities in
\(\delta\mathcal N=e\,\delta y+f\,\delta r\), and absorbing
\(I(fC I\delta\mathcal N)\), gives at \(c\)
\[
 \|I\delta\mathcal N\|_2
 \le C\varepsilon\bigl(
 \|(\delta\phi_x,\delta\phi_\theta)\|_2+
 |\delta y_0(c)|\bigr).
 \tag{24b}
\]
The first term is absorbed by the left trace norm of (20); the second is paid by (24a). The same order-zero scalar estimate in the interior, with the forced mean supplied by (24a), therefore gives
\[
 \|(\delta y,\delta r)\|_{L^2}
 \le C\|\delta g\|_{L^2}
\]
after absorption. If the incoming data coincide, the full state, the means, and the polar center coincide. This also rules out subsequence ambiguity. Compact convergence and the low-order continuous far chart give continuity of the actual shape tensor in the completed disk topology for continuous incoming data in a fixed small \(H^s\) ball.

## 6. Spatial reconstruction, pole regularity, and embedding

Equation (7) gives a continuous tensor in the completed reference disk. Indeed (12)-(13) give its true Cartesian limit at the pole, while the remainder is \(O(e^{-\sigma x})=O(R^\sigma)\). Thus it has an actual limit in regular disk coordinates, not merely bounded polar components. It satisfies Gauss and Codazzi away from the pole.

The Euclidean moving-frame connection is flat on the punctured disk. Relative to the actual smooth reference immersion its coefficients are continuous one-forms on the completed disk: they are linear in the difference of the second forms and the fixed reference tangent map. They are bounded at the pole, with the constant Cartesian tensor limit already established. Parallel transport around shrinking circles therefore tends to identity. All punctured-disk circles have conjugate rotation holonomy, whose distance from identity is invariant under rotation conjugation; hence every rotation holonomy is exactly identity. Once the rotation holonomy vanishes, the translation period is conjugation-invariant in length and is bounded by the shrinking circumference. It is zero too.

Integrate frame and position on the punctured disk after one rigid normalization. Bounded connection coefficients make their limits independent of the approach to the pole. The first frame derivatives extend continuously from their differential equations in regular disk coordinates. Integrating the rotated reference tangent map gives a genuine \(C^2\) immersion across the pole. Its second form there is (13), in the transported normal/frame convention. This proves actual position closure and frame closure, as well as the metric.

For small \(U_s\), the shape difference is uniformly small and intrinsic paths to the normalization point have bounded length in the fixed compact cap. Integrating the relative connection gives \(C^1\) closeness to the reference; compact embedding openness gives an embedded cap. The tensor convergence also gives strong \(C^2\) continuity for a continuous small incoming path, after a fixed rigid normalization. This is a family for one fixed metric (3).

This argument proves a positive embedding neighborhood. It does not assign a quantitative global reach for a cap attached to a separate band; that requires the actual closed surface and all pairs.

## 7. The complete boundary output

For the fixed metric and cut, define the actual response
\[
 \mathcal O(g)=(r-\nu y)^\perp(c),\qquad
 \mathcal Y(g)=y_0(c),\qquad r_0(c)=0.
 \tag{28}
\]
These are outputs of the unique full-cap solution. The mean of the full incoming bank is \(\nu\mathcal Y(g)\), and that of the full outgoing bank is \(-\nu\mathcal Y(g)\). In particular the two bank means cannot both be independently assigned.

The linear response is explicit in terms of the real recessive solutions of (21):
\[
 \mathcal O'_0(g)_m
 =\frac{Y_m'(c)-im\nu Y_m(c)}
        {Y_m'(c)+im\nu Y_m(c)}\,g_m,\qquad m\in2\mathbb Z\setminus\{0\}.
 \tag{29}
\]
Its modulus is one, including \(m=2\). The mean output is \(O(\|g\|^2)\). Formula (29) is not the nonlinear response, nor an assertion that the two-bank return is onto.

If a target Cauchy trace at this very circle has the same metric and Gauss-compatible full second form, form its exact \(b,z\) through (7) and then \(y=Hb,r=Hz\). It lies on the small-cap graph precisely when
\[
 (r+\nu y)^\perp=g,\quad
 (r-\nu y)^\perp=\mathcal O(g),\quad
 r_0=0,\quad y_0=\mathcal Y(g),
 \tag{30}
\]
and its norm lies in the proved neighborhood. There is one functional output equation and the forced mean equations, not just a pair of adjustable scalars. Once these tensors and the intrinsic boundary data match, one actual world point and one frame align the whole boundary by its first-order frame/position equations. No independent unverified monodromy is being substituted for that spatial match.

## 8. What remains for the actual flat band

At an R1225/R1226/R1228 mouth, in its orthonormal material frame,
\[
 (L,M,N)=C_{\rm band}(p^2,-p,1),\qquad K=0
\]
after choosing the common normal with \(C_{\rm band}>0\). Its true world curve, frame, and two-jet are already part of those constructions. Neither a change of normal nor a small perturbation of incoming data makes its determinant equal the negative \(K\) of (6).

A real connecting collar with metric \(ds^2+f(s)^2d\theta^2\) must evolve those actual data by
\[
 f''=-Kf,\quad
 M_s=L_\theta/f-2(f'/f)M,\quad
 N_s=M_\theta/f+(f'/f)(L-N),\quad
 L=(K+M^2)/N,
 \tag{31}
\]
while retaining \(N\ne0\), the complete periodic world frame, and a regular spatial immersion. Its receiving \(f,f',K\) must equal those of the selected cap cut (with any one fixed common scale). Its resulting complete second form must satisfy (30). These are the actual collar and return conditions; local Cauchy existence alone does not solve them.

At \(c=0\) and unit scale the conversion for an upper R1225 mouth with material \(q_1=u\), if one only compares its \(N,M\) values, would be
\[
 b=fC_{\rm band}-1,\quad z=-p fC_{\rm band},\quad
 g=[-p fC_{\rm band}+\nu(fC_{\rm band}-1)]^\perp.
\]
The corresponding \(L\) still has the wrong determinant. Moreover, in the reflection class the first summand is odd and the second even, so their \(H^s\) norms do not cancel by changing a real \(\nu\) or a mean. Thus a visually near-circular upper mouth cannot be admitted by omitting its actual mixed curvature.

The proved new input is the complete \(m=2\) cap response (28), including the real pole and its two polar parameters. The outstanding work remains to solve (31)-(30) for the actual mouth, freeze a common metric over the required family, and verify the reach of the resulting closed geometry. This paper makes none of those unpaid assertions.

## Sources, verification scope, and execution identity

The exact finite variables and spatial reconstruction start from the fully read
[nearby R167](../../visible-flex-exact-nearby/results/R167-arithmetic-flat-pole-exact-nonlinear-disk-chart.md)
(Git blob `c921a0a198823cb95b54da487995a5153bf959c2`, 8612 B).
The full-cap multiplier, projection, and degree method is checked against the fully read
[nearby R176](../../visible-flex-exact-nearby/results/R176-full-nonlinear-hemisphere-for-finite-Sobolev-incoming-data.md)
(Git blob `5e57f5ae0dca23a8a724c678139bdfe2cc9bdba9`, 14984 B).
The distinction between angular \(d\) and polar regularity was checked in the fully read
[nearby R173](../../visible-flex-exact-nearby/results/R173-degree-four-polar-regularity-and-cubic-designs.md)
(Git blob `61b61034f3ff6a317351167c1f728fa5f2c16e3b`, 6938 B)
and R153. The new proof replaces their flat-pole end with (1)-(13), proves the center-inclusive far inverse, and keeps that center through the entire full-cap existence and response argument.

This is an analytic result. No scientific numerical run, local computation, small-budget preflight, shape preview, or numerical reach certificate was used. Drafted 2026-11-30 UTC by the current Astra session's child `/root/exact_cap_closure`; the root agent owns repository refs, review, and publication. The draft is supplied as one complete small UTF-8 Git blob, without a ref update.
