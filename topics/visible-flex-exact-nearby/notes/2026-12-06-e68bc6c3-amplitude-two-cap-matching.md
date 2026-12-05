# Matching an actual visible cap to an actual Hu cap across a moving shoulder

**Exact equations, finite diagnostics and quantitative missing information.** Let $X_V$ be the polar disk with a visible quarter turn, completed through a flat collar as in the exact flat-shoulder construction. Let $X_H(q)$ be the gripped polar disk of R344 on its nonzero Hu branch. Both supply complete material Cauchy tensors at the chosen parallels. The bridge may move bodily with the disk during the phase motion. A single rotational-metric closed immersion containing the stationary polar patch is the object to construct.

## Full material equations

Write the common middle metric as $ds^2+a^2d\theta^2$, $a_s=\cos\beta$, and $K=\sin\beta\,\beta_s/a$. Keep $a>0$ throughout, with the given left radius and slope and with $a_s(L)=-\cos\beta_H$ at the other end. To join flat cone collars take $\beta_s=0$ at both ends. This allows a real meridional turn and sign changes of $K$. Orient the frames to compare positive angular curvature from both caps; on the right the outward polar meridian is the negative of the bridge's longitudinal direction. A reflection of the right ambient placement is allowed. In a common angular labeling the right target is $(C_H,-M_H)$. Relative angular phase can additionally be specified before comparing the two full functions.

On $C>0$ set $l=\log C$, $A=(M^2+K)e^{-l}$. The complete Gauss--Codazzi equations are
$$
 l_s=M_\theta e^{-l}/a+(a_s/a)((M^2+K)e^{-2l}-1),\qquad
 M_s=e^{-l}[2M M_\theta-(M^2+K)l_\theta]/a-2(a_s/a)M .
$$
Solve the mixed equations with $l(0)=\log C_V$ and $M(L)=-M_H$. Whenever an actual smooth solution of this mixed problem exists, the remaining two full material matching rows are
$$
 \mathcal F_1=M(0)-M_V,\qquad \mathcal F_2=l(L)-\log C_H .
$$
Include the constant in the second row. The prescribed endpoint radii, meridian slopes and $K$ must also agree. An exact zero makes both entire second forms match. After a single rigid placement of the right initial frame, the angular Gauss--Weingarten ODE makes both complete rims and their frames agree; the Christoffel symbols and second forms supply both spatial second jets. The existing left development removes all Euclidean holonomy ambiguity. A zero does not by itself prove whole-surface embedding, diameter, full-image support, or cross-cap normal balls.

The numerical mixed code accepts an actual periodic CSV of local $C_H,M_H$ and the relative angle convention above. In its absence it explicitly uses the following nonzero Hu predictor. For a physical flat cap collar of radius $\rho$, slope $W$ and $E_H=1+W^2$, put $P=z_r$, $T=z_\theta$. Its exact target is
$$
 n=\sqrt{1-P^2/E_H-T^2/\rho^2},\quad
 C_H=(T_\theta+\rho P/E_H)/(\rho^2 n),\quad
 -M_H=-(P_\theta-T/\rho)/(\rho\sqrt{E_H}\,n).
$$
On Hu's right quadratic cone kernel take the decaying mode $r^{-2}\cos2\theta$ and let $u$ be its signed first-order height at the initial cut $R$. In the limit of a thin transition the flat collar linearizes to $f''=0$, so at $\rho$ one has $f=u(3-2\rho/R)$, $f'=-2u/R$. Therefore
$$
 (\delta\log C_H)_2=(6E_Hu/W)(1/R-2/\rho),\qquad
 (-\delta M_H)_2=-6u/\rho^2 .
$$
A fixed small transition perturbs these first-order coefficients slightly, and the finite Hu branch has its own nonlinear higher modes. R344 does not give a numerical bound on these two errors for a specified value of $u$.

An explicit cap-input tolerance can be charged without solving the connector again. At $W=\tan(.5)$, $\rho=.752344$, $R=.65\rho$, $u=.01$, the harmonic height predictor gives $|P|<.588$, $|T|<.00154$, $|P_\theta|<.082$, $n>.856$, $T_\theta+\rho P/E_H>.295$. If the actual jet $(P,T,T_\theta,P_\theta)$ lies within $\eta\le.005$ of that predictor in each component, the entire straight segment of jets has $n>.85$ and denominator $>.287$. Differentiation of the two displayed expressions and the triangle inequality then give $|\Delta\log C_H|\le 6.2\eta$ and $|\Delta M_H|\le3.5\eta$. For example $|\Delta\log n|/\eta\le[(.593/E_H)+(.00654/\rho^2)]/.85^2<.66$; the log denominator costs $(1+\rho/E_H)/.287<5.51$. For $M$, changing its numerator costs $(1+1/\rho)/(\rho\sqrt{E_H}\,.85)<3.21$; varying $n$ costs below $.1$. These are conditional physical input fees; the hypothesis on the actual Hu jet is open. The exact nonlinear curvature conversion can also be applied directly to a supplied height trace.

## Finite computations

For a better-conditioned starting cap, truncate the same actual R425 polar disk at $.36$ and use the same thin metric transition and ruled propagation up to $.83$. The same 224-bit calculations at the alternative cut give limiting gap $>.2528668$, axis values $C(0)\in(.16996423034,.16996423035)$ and $C(\pi/2)\in(1.61263959104,1.61263959106)$. The limiting ruling-cosine bound is $.9462$, $J/J_0\ge1$, and $k_*/N_z<3.447$ on this flat part. Thus a true sufficiently thin transition preserves gap $>.252$ and the radius $.16$ disk-to-disk normal balls by the previous shoulder proof. The data fed to the numerical scripts are the limiting explicit traces, and their convergence to the true cap traces at fixed finite angular order is proved, without a numerical small-transition rate.

For the smoothstep middle turn from $\beta_V$ to $\pi-.5$ over meridian length $.8$ with the above Hu predictor, the [mixed-boundary script](2026-12-06-e68bc6c3-amplitude-two-cap-matching.py) uses a homotopy in boundary amplitude and adaptive radial collocation. In the table $m$ counts angular frequencies $2,4,\ldots,2m$. The last two columns are sampled supremum discrepancies in the complete required endpoint functions.

|$m$|$\mathcal F_{1,2}$|$\mathcal F_{2,0}$|$\mathcal F_{2,2}$|left supremum|right supremum|
|---:|---:|---:|---:|---:|---:|
|2|1.11032|.26162|−.20951|1.15900|.46579|
|4|1.11213|.26642|−.20621|1.28403|.46657|
|6|1.11217|.26658|−.20613|1.31029|.46669|

The six-mode projected collocation residual was below $10^{-5}$ and its sampled absolute principal curvature $3.721$. The complete matching discrepancy is much larger. A first down-turn to $\beta=.4$ at clock $.6$, $L=1.4,\beta_H=.65$, lost its two-mode boundary homotopy by factor $.75$ under a 2800-node cap. This computation gives no nonexistence inference.

A separate direct midpoint control optimization allowed $\beta_s$ to vary independently at nodes with zero values on the terminal cones. A two-angular-mode, twenty-meridian-cell fit to the nonlinear curvature of a Hu height predictor had five endpoint differences $(-2.8,-9.5,-19.3,35.5,72.5)\,10^{-6}$ at $L=2.484882$, $\beta_H=.609740$, $\rho=1.187011$, $u=-.0179955$, $R/\rho=.360065$. It is unsuitable as a thickness certificate. Although the coarse samples satisfied the imposed spectral bound $6.1$, subdividing each meridian cell thirteen ways and the angle quadrant four hundred ways found absolute curvature $29.7$. The interpolated $C$ reached approximately $3.65\,10^{-6}$; dividing by it in the formula for $A$ amplified errors. The corresponding one-mode fit likewise produced an off-grid value above $40$. Neither fit establishes closeness of the full nonlinear residual or of the physical Hu input. The next continuation must preserve the characteristic chart or cross its degeneration by a justified change of variables, and it must retain the complete angular and continuous-radial shape bounds.
