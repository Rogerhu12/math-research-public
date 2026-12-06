# A finite-width outer annulus on the shifted Enneper wing

Attach the following real annulus to the [diameter-certified material wing](R940-a-wide-nonround-material-Enneper-wing-retains-the-compulsory-initial-ball-diameter-and-forces-a-larger-unmarked-terminal-sphere.md), whose radius function is \(p_0(u)\). It has the same radial metric at every phase, both principal curvatures have absolute value at most \(1/.4999\), the signed cross-lid tests persist, and the initial set still fits in the required diameter. Nine complete six-jet fields give the true remaining tensor discrepancy. The attachment has a common tangent plane at the hard boundary; its transverse second fundamental form generally jumps. The enclosed free bridge, the global self-reach of the new annulus, and a common full metric remain open.

Set \(\sigma=2^{-20},\,K(v)=315(1-v^2)^4_+/256\) on \(|v|\le1\), zero elsewhere, and put
\[
 p(u)=26\sigma+\int_{-1}^{1}K(v)p_0(u+\sigma v)\,dv.
\]
The original angular Lipschitz constant is at most \(1.875(1.4-.865766)/.040<26\). It follows that \(p_0<p\le p_0+52\sigma\). In particular the entire prescribed upper disk remains present, \(p<1.401<\sqrt2\), and this smoothing only affects its auxiliary outer cut. In the code the compact polynomial kernel is integrated against each of the corresponding polynomial sides by eight-node Gauss quadrature (polynomial degree at most 13). For the fourth derivative the four jumps in \(p_0'''\) supply their point masses. All old hard-geometry results used below concern the original wing or the original round disk; changes of the actual cut are bounded explicitly.

Let \(\gamma_t=F_t(p e^{iu})\), \(n_t\) its upper unit normal, \(R=.4999\), \(C_t=\gamma_t-Rn_t\), \(T=C'_t/|C'_t|\), and \(E=T\times n_t\). These are functions of the full periodic *material* angle \(u\). Put
\[
 Q_\theta=n_t\cos\theta+E\sin\theta,\qquad
 Y_t(v,u)=C_t+R Q_{v\psi(u)},\qquad 0\le v\le1 .
\]
Both \(Q_\theta\) and \(E\) are transverse to \(C'_t\). The source has the exact common coefficient \((G_t)_{vv}=R^2\psi(u)^2\). This differs from a fixed relative material phase on a rigid copy, since the full cut, its center curve, and the fan move through the prescribed nonround Enneper family.

## All-phase curvature on the actual annulus

Write \(g=1+p^2,\ L^2=p'^2+p^2,\ h=g-2R/g\). The conformal lengths of \(dF_t\) and \(dn_t\) are \(g\) and \(2/g\). For a fixed parameter direction \(V\) in the complex plane their Cartesian Hessians along \(V\) have norms at most \(2\sqrt{g}\,|V|^2\) and \(4g^{-3/2}|V|^2\). The latter follows from the conformal connection of the spherical normal map: the tangential acceleration has norm \(4p|V|^2/g^2\), and its normal acceleration has norm \(4|V|^2/g^2\). Thus
\[
 \frac{|C''_t|}{|C'_t|^2}\le
 M=\frac{g+2R/g}{h^2}
    \frac{\sqrt{1+(p''-p)^2+4p'^2}}{L^2}
   +\frac{2\sqrt g+4R/g^{3/2}}{h^2}.
\]
In particular \(|C'_t|\ge hL>0\). Use \(\psi=(.004+.42 S((p-q)/.2))/(1+M)\), with the clamped quintic \(S\) of the wing definition. This is a common positive function, with its first two actual angular derivatives.

Set \(k(\theta)=Q_\theta\cdot C''_t/|C'_t|^2\). On the parallel Enneper surface \(F_t-R n_t\) the true principal curvatures in the convention \(II=n\cdot D^2F\) are \(\kappa/(1+R\kappa)\). Since \(\kappa_{\max}=2/g^2\), \(k(0)\le(2/g^2)/(1+2R/g^2)<.494\). Hence \(k(\theta)\le.494+.424=.918\) at every actual point: \(\theta\le\psi<\pi/2\), and the remaining sine term is bounded by \(M\psi\). The true longitudinal area factor \(1-Rk(\theta)\) is positive. This gives a regular annulus, with unit normal \(Q_\theta\). Its actual principal curvatures are
\[
 -1/R,\qquad \frac{k(\theta)}{1-Rk(\theta)} .
\]
Indeed \(Y_\theta\) is the normal-circle tangent, while the \(C'\)-component of \(Y_u\) is \((1-Rk)C'\). The frame spin contributes only to the normal-circle tangent. The second curvature has magnitude below \(1/R\): for \(k\le0\) this follows directly; for \(k>0\) use \(k<.918<1/(2R)\). These are all-domain inequalities, independent of the angular sampling or the scale of the corner derivatives.

At the initial phase each fan point lies in \(B(C_t,R)\). Compared with the previously enclosed actual interior ball of radius \(r=.4997\), the center moves by at most \((g+2r/g)52\sigma+(R-r)<.00038\) on the indicated compact range. Enlarging the ball costs another .0002. The added diameter is therefore below .00116, and the complete hard pieces with this annulus have initial diameter below \(4.99402\). Upper/nose-to-lid ball tests also persist. In the affected angular sector the former center height exceeded \(3r+.0144787\) from the directed separate signed test, and changes of height here are less than .00038. Since \(Y_t\pm rQ=C_t+(R\pm r)Q\), the lower heights needed for both opposite signs and all point-to-ball tests follow even from \(|Q_z|\le1\). Outside the original angular support the smoothed cut has \(p\le q+52\sigma<.8662\); there its fan angle is less than .0041, so the original full six-signed gap \(>.04013\) for the round disk survives. This size estimate concerns the specified pieces. A closed completion has its own initial diameter.

## Actual Cartesian fields

Run 47639310130, job 146049767071, source `aa8782e96a26aaf29c143667a857ce22c2766a15`, evaluated the complete first annulus at nine phases with the moving common material boundary, both true angular derivatives, the complete Gram matrices, and directed KD-tree point-to-ball tests including the actual upper disk. The realized fan angles ranged from \(4.4940\,10^{-6}\) to .21430871, the smallest sampled area factor \(1-Rk\) exceeded .75379, the sampled common radial coefficient changed relatively by at most \(1.45\,10^{-15}\), and every sampled point-to-ball gap was at least \(-3.34\,10^{-16}\). The largest relative error of the *complete* metric was .967704 and the terminal error was .908304. Tiny negative floating-point self contacts cannot certify the continuous nonlocal tube. Artifact 15983725508, 6028488 bytes, SHA256 `2042e93e12bebc79cb7dd8d9ce137ce4581a0d126900087be06ddec9b1500893`, contains all nine six-jet arrays, the true principal curvatures, normals, longitudinal Jacobians and material widths.

## The actual hard first and second traces on the enlarged wing

Let \(\gamma(u)\) be the smoothed material boundary, \(T=\gamma'/|\gamma'|\), \(N\) the original unit normal and \(\eta=T\times N\) the outward conormal. Along its outward Fermi ray of unit speed the Enneper normal acceleration is \(h=II(\eta,\eta)=-II(T,T)\). A spatial continuation follows the unit tangent
\[
  V=(\eta\cos\beta+T\sin\beta)\cos\theta+N\sin\theta,\qquad
  Y(s,u)=\gamma(u)+\int_0^sV(\ell,u)\,d\ell .
\]
The initial conditions \(\theta(0)=\beta(0)=\beta_s(0)=0\), \(\theta_s(0)=h\) give \(Y_s(0)=\eta\), \(Y_{ss}(0)=hN\). Differentiating along the unchanged original boundary gives exactly the tangential and mixed derivatives. Thus in the true Fermi chart the two images have identical second traces. Pulling back by \(s=v d(u)\) gives six material derivatives on one chart. In particular \(Y_{vu}=d'Y_s+dY_{su}+v d d'Y_{ss}\). Here \(d=R\psi\) is the positive physical width previously defined on the whole circle.

Run 47640065889, job 146052182953, used \(v\) to schedule the change of normal curvature and steering across each meridian. The full hard-interface checks agreed to \(6.3\,10^{-12}\). Close to \(u=-.9840007\) the changing physical width entered angular accelerations. The resulting sampled curvature rose to about 771531, and the observed two-sided rolling-ball deficit reached .164. Source `a2257ad149a2d6bf84340a707b13492e038eebe4`, artifact 15983183022, 8492058 bytes, SHA256 `a8251152c2daef534cf6ea6ad61ae138b5f6bbb5932d6fa8da1275ddeaa0598e`.

The next three actual fields choose the angular derivative at fixed physical \(s\); \(d(u)\) only decides where that meridian stops. The normal turn toward \(-1.70\), when used, changes over the common physical length .11. The initial \(h\), \(m=II(T,\eta)\) and \(\nabla_\eta II(\eta,\eta)\) are computed from the Enneper conformal metric and Hopf differential. The latter two set the optional initial second derivatives of the two turning angles, including the tangential correction \(\beta_{ss}(0)=-hm\). The final candidate keeps those osculating data and omits the additional imposed turn toward \(-1.70\).

| True field over nine phases | Largest full relative Gram error | Largest absolute principal curvature | Smallest area in the physical tangent basis | Smallest ordered ball gap |
|---|---:|---:|---:|---:|
| Fixed-distance turn | .003761197 | 9.764679 | .99850284 | \(-3.34\,10^{-16}\) |
| Fixed-distance turn with osculating terms | .003759244 | 10.617222 | .99850287 | \(-2.78\,10^{-16}\) |
| Osculating terms alone | .000295106 | .653365 | .99850287 | \(-2.78\,10^{-16}\) |

Run 47640714526, job 146054232604, source `bce45ee5bdade9da20de1d8e2be5f413bf93b6b6`, artifact 15984056333, 21185157 bytes, SHA256 `08bbffe1d4a12fde60feb0f48a06adf868b77dc10372c714325a785cd1c1e6cf`. All 27 fields contain position, their six physical and material traces, normals, curvatures, Gram matrices and spectra. These measurements approximate the integral maps on eight complete radial levels with additional angular nodes on both sides of the corner transitions. The last terminal tensor agrees with the initial tensor to \(10^{-15}\) at points checked. Interior phases still reach 295 ppm, and the numbers bound neither the continuous full tube nor a closed annular completion.
