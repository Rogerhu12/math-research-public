# R414. An interior Codazzi energy estimate for the complete weak circular response

On the frozen positive disk of R395 let $Q_1,Q_2$ prescribe two genuine solutions in the R399 mixed boundary chart. Write $g=C[Q_1]-C[Q_2]$ for their circular-curvature difference at the same material angle, $\Delta=\operatorname{osc}(Q_1-Q_2)$, and $\langle\cdot\rangle$ for normalized angular average. For $\Delta>0$,
$$
 |\langle g\rangle|<328\Delta,\qquad \|Jg\|_\infty<121\Delta,\qquad
 |\langle g\cos2\theta\rangle|<232\Delta,\qquad
 |\langle g\cos4\theta\rangle|<236\Delta .                         \tag{1}
$$
At $\Delta=0$ all four left sides vanish. Here $J$ is R399's inverse of $-\partial_\theta^2$ on nonconstant $\pi$-periodic modes. The bounds apply both to sufficiently small common positive crops and to their true limiting weak rim. The general estimate (6) works for every smooth angular test and for continuous tests with a finite second derivative measure.

## Exact flux and energy

Use inward arclength $y$ from the limiting root, metric $dy^2+a^2d\theta^2$ and $b=a_y/a$. Start on a common smooth crop $y=\epsilon>0$ with smooth data. Set $w=q_1-q_2$ using the actual R399 primitives and add a constant so that the extreme boundary values of $w$ are opposites. The primitive maximum principle gives $|w|\le\Delta/2$ on the entire disk. In the inward orthonormal frame let $A,B,C$ be the entries of $S=(II_1+II_2)/2$.

The two-dimensional determinant difference gives $\operatorname{cof}(S):(II_1-II_2)=0$. Also $\det S\ge K$. Indeed $II_1^{-1/2}II_2II_1^{-1/2}$ has eigenvalues $t,1/t$ since the two determinants coincide, and $\det S=K(2+t+1/t)/4$. Now $\delta A=w_y/a$ and $\delta B=w_\theta/a^2$. Put $d=C/A$, $e=B/A$, and write
$$
 Y=w_y,\qquad T=w_\theta/a,\qquad F=dY-2eT=-a\,\delta C,\qquad
 P=dY^2-2eYT+T^2 .
$$
The matrix of $P$ is positive, of determinant $d-e^2=\det S/A^2$. Its inverse gives
$$
 |F|\le C(\det S)^{-1/2}\sqrt P,\qquad
 |Y|\le A(\det S)^{-1/2}\sqrt P.                                  \tag{2}
$$
The inverse-matrix numerators at the covectors $(d,-2e)$ and $(1,0)$ are $d^2$ and $1$, respectively. Subtracting the two genuine Codazzi identities $(aC)_y=q_{\theta\theta}/a^2+bq_y$ gives
$$
 \partial_y F+\partial_\theta(w_\theta/a^2)+bY=0.                   \tag{3}
$$

All energies use $dy$ times normalized angular measure. Take an interior annulus $I=[l,u]$ with $K\ge k>0$ and $A,C\le H$. Write $B_I=\sup_I|b|$. Let $\eta=\sin(\pi(y-l)/(u-l))$ on $I$, continued by zero. Testing (3) by $\eta^2w$, with periodic angular integration and zero radial boundary values of the test, gives
$$
 \int\eta^2 P=-2\int\eta\eta' w F+\int b\eta^2 wY .
$$
The compactly supported Lipschitz cutoff is admissible by approximation in $H^1_0(I)$. By (2) and Cauchy--Schwarz,
$$
 \|\eta\sqrt P\|_2\le\frac{\Delta H}{2\sqrt k}
                 (2\|\eta'\|_2+B_I\|\eta\|_2).
$$
If the left side is positive this follows by division by that norm. If it vanishes the inequality holds immediately. Set $h=\eta^2/\int_I\eta^2dy$. Apply Cauchy--Schwarz to $\eta\sqrt P$ and $\eta\phi$. Using $\|\eta'\|_2/\|\eta\|_2=\pi/(u-l)$ yields
$$
 \left|\int_Ih(y)\langle a\,\delta C(y)\phi\rangle\,dy\right|
 \le\Delta D\|\phi\|_{L^2_\theta},\qquad
 D=\frac{H^2}{2k}\left(\frac{2\pi}{u-l}+B_I\right).               \tag{4}
$$

## Transport to the rim

Put $W=a_y^2+a^2K$. Since $b'=-W/a^2$, subtracting the drift in (3) gives
$$
 \partial_y(a\,\delta C-bw)=(w_{\theta\theta}+Ww)/a^2 .           \tag{5}
$$
Integrate (5) from $\epsilon$ to $y\in I$, test against $\phi$, and average in $y$ with the unit mass $h$. Let $a_e=a(\epsilon)$, $b_e=b(\epsilon)$, $I_0=\int_\epsilon^u a^{-2}dy$ and $W_0=\sup_{[\epsilon,u]}|W|$. The resulting inequality is
$$
 |\langle g_\epsilon\phi\rangle|
 \le\frac{\Delta}{a_e}\left[
 D\|\phi\|_2+\frac12\left((B_I+|b_e|)\|\phi\|_1+
 I_0(\|\phi''\|_{\rm TV}+W_0\|\phi\|_1)\right)\right].          \tag{6}
$$
The variation is normalized by the period, so $\|\phi''\|_{\rm TV}=\|\phi''\|_1$ for smooth tests. In fact the total $h$-weight above any intermediate latitude is at most one. Move the two angular derivatives onto $\phi$, use $|w|\le\Delta/2$, and include both endpoint $bw$ terms. This proves (6). Angular mollification gives the formula for any continuous test with measure-valued second derivative, without increasing variation.

The constants are uniform as $\epsilon\downarrow0$ on a fixed metric satisfying the given bounds. R399 gives weak-* convergence to the unique root trace. Thus (6) passes directly to the limiting disk. For each shift of the continuous kernel of $J$ take the limit on that test, then take the supremum of the resulting uniform bound. Convolution of both boundary primitives with the same symmetric heat kernel does not increase $\Delta$. R399 compactness and uniqueness therefore also give (6) for its $C^{1,1}$ boundary data, including the genuine $Q_*$ of R407.

## Numerical constants on the actual metric

Use $I=[.18,.43]$, $H=7.34$, $k=1.96$. On the original R395 profile both cutoffs are constant there, its amplitude exceeds $2.997$, and its peak center and width belong to $[.284,.325]$ and $[.2225,.228]$ respectively. Therefore
$$
 K\ge .025+2.997\exp[-(.146/.2225)^2]>1.97346.
$$
The proved R395 shape bound is $7.33$. R408's spherical section with $a(1.05930)>.6$ gives $L>1.06$ for the total meridian. From concavity, $a(0)>1.14$, $a(L)=0$, we have $a\ge1.14(1-.43/1.06)>.66$ up to $.43$. The slope decreases from $a_y(0)<1$ to $-1$, so $B_I<1/.66$ and $|b_e|<1/1.14$ on small crops with $a_e>1.14$. R408 gives $W_0<11$, and $I_0<.43/.66^2$.

For the mean take $\phi=1$. For positive even $n$, the cosine has $\|\phi\|_2=1/\sqrt2$, $\|\phi\|_1=2/\pi$ and $\|\phi''\|_1=2n^2/\pi$. To obtain the complete $J$ estimate use all translates of the kernel $G(t)=(t-\pi/2)^2/2-\pi^2/24$ on the $\pi$-circle. Its squared $L^2$ norm is exactly $\pi^4/720$, its $L^1$ norm is below $.317$ and $G''=1-\pi\delta_0$ has normalized variation $2$. The [integer check](R414-interior-energy-scalars.mjs) applied to (6) gives upper bounds $327.078008$, $231.971943$, $235.279501$ and $120.876444$ for the mean, $\cos2$, $\cos4$ and the full $J$-row. This proves (1). The native Node check exited successfully. Its source SHA256 is **fb08aa7ebac2ece930c6adb695b0a5cabefa8a076e251bac3de7844e57c4e428**, and the complete stdout SHA256 is **fafeb034ff9612e256344f306a170bdd375858a3f217be5affe9933f91303e84**.

These constants also apply to each member of the [positive meridian homotopy](../notes/2026-12-05-a95a6ced-positive-moment-endpoint/proof.md) for which the genuine chart and the bound $H\le7.34$ on $I$ have been verified. Indeed the cutoffs are constant on the same $I$. All amplitude brackets stay above $2.997$ since their centers are selected by bisection within $[3,4]$ with rounding to $10^{-6}$ and padding $.002150$. The corresponding radial checks give $L>1.06$, $|a_y|\le1$ and $W_0<11$. For $Q_{384}$ versus $Q_*$, R407's certified boundary oscillation then costs less than $.000004231$ in the normalized second moment and $.000004304$ in the fourth. The original R395 conclusion uses its already proved disks. A sign or a zero of a varied positive moment requires its separate pressure comparison.
