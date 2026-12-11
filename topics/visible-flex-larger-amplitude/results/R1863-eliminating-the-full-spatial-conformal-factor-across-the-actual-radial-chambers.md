# Eliminating the full spatial conformal factor across the actual radial chambers

**Status.** The common-elliptic reduction and its least-squares identity are proved. Four native continuations consumed the four original R1855 final controls. All four failed the complete low saddle closure. The subsequent cross-time hard-point obstruction of R1871 also rules out the target on that placement, independently of these finite computations.

## A shared elliptic scalar with no angular rank requirement

Retain the quarter of R1851 with flat coordinates $x=U,y=CV$, constant quarter capacity $C$, and $g=u(dx^2+dy^2)$, $u=e^{2\omega}$. At one time write $v=\nabla\phi$, $T=D^2\phi$, $s=\nabla\omega$ in these flat coordinates. The conformal connection gives
$$
 \nabla_g^2\phi=T-Q,\qquad
 Q=v\otimes s+s\otimes v-(v\cdot s)I .
$$
The symmetric trace-free tensor $Q$ has determinant $-|v|^2|s|^2$. Also $\operatorname{cof}(uI-T):Q=(2Tv-(\operatorname{tr}T)v)\cdot s$. Substitution in the radial Gauss equation yields
$$
 a_t\Delta\omega+b_t=0,\qquad
 \begin{cases}
 a_t=2\phi_t u-|v_t|^2=u p_t^2,\\
 b_t=-|v_t|^2|s|^2+
     (2T_t v_t-(\operatorname{tr}T_t)v_t)\cdot s
          +u^2-u\operatorname{tr}T_t+\det T_t .
 \end{cases}                                                   \tag{1}
$$
The unnormalized determinant defect of R1859 is $(a_t\Delta\omega+b_t)/u^2$. Choose a probability weight on the tested phases. Angled brackets below denote this average, discrete or continuous. For fixed values of $\omega,\nabla\omega$ and the physical radial functions, define
$$
 \Lambda=-\frac{\langle a_t b_t\rangle}{\langle a_t^2\rangle}.
$$
Then
$$
 \left\langle (a_t\Delta\omega+b_t)^2\right\rangle
 =\langle a_t^2\rangle(\Delta\omega-\Lambda)^2+
             \left\langle (b_t+a_t\Lambda)^2\right\rangle .    \tag{2}
$$
This is direct orthogonal projection at the same material point. A physical positive support $p_t\ge r$ gives $\langle a_t^2\rangle\ge u^2r^4$, including both mirror lines. No independent six-phase rows or nonzero azimuth derivatives are needed. The first residual requires one semilinear elliptic equation $\Delta\omega=\Lambda(\omega,\nabla\omega)$ throughout the whole common rectangle. The second is a true time incompatibility. For a full-support time weight and continuous time data, both zero imply all of (1). Both hard rim clock traces, the normal derivatives required by the genuine port curvatures and the physical positivity still have to hold. The identity alone gives no global existence of a solution of the semilinear Dirichlet problem.

For comparison the rows are also linear in the six lifted quantities $(u\Delta\omega,\Delta\omega+|s|^2,s_x,s_y,u^2,u)$, with time coefficients $(2\phi_t,-|v_t|^2,(2T_t v_t-\operatorname{tr}T_t v_t)_x,(2T_t v_t-\operatorname{tr}T_t v_t)_y,1,-\operatorname{tr}T_t)$ and right side $-\det T_t$. If six rows are independent this determines candidate values, which must still satisfy the algebraic squares and differential equations defining those quantities. The computation used (2) instead, so mirror-edge rank loss does not cause singular inversion.

## One physical area budget on the common metric

For a closed sphere inside the initial $R_0=4.981$ ball and of reach at least $r=.997$, integration of the normal Jacobian from $-s$ to $s$, $0<s<r$, gives shell volume $2sA+8\pi s^3/3$ by Gauss-Bonnet. It is at most the volume of the ball of radius $R_0+s$. Taking $s\uparrow r$ bounds total area by $2\pi(R_0+r)^3/(3r)-4\pi r^2/3$. The original belt area is $(4\cdot6.54)(2\cdot1.04)$ and the two disk areas sum to $4\pi[1-(1-R^2/36)^{3/2}]/(3/36)$, $R=1.2$. Subtract and divide by eight equal free quarters. The resulting upper bound is below $47.656$. Thus a common conformal factor may not inflate its quarter area indefinitely to reduce a normalized residual.

## Native continuation and full returns

Each original R1855 artifact was downloaded and verified by SHA-256. Its final physical radial coefficients were retained. The previously inflated common conformal profile was reset to the explicit edge-clock and Robin interpolant and its initial capacity clipped to $[.67,1.22]$. Every interior common Laplace value on the full rectangle was free. A discrete sine transform in the Dirichlet direction and a cosine transform in the even mirror direction inverted the discrete Poisson equation with the two actual Dirichlet traces. Damped Picard steps tried the true pointwise right side $\Lambda$, with separate area and positivity safeguards. The joint fit then varied the common source, capacity and physical heights. Boundary normal data, both parts of (2), positivity, area, curvature and developed return contributed independently. The full numerical parameters are in the [reproduction record](../notes/2026-12-11-r1863-all-node-elliptic-shoulder.json), with the original [literal source restorer](../scripts/r1839/restore_workflow_sources.py).

| Word | Accepted Picard steps, coarse then fine | Final quarter area | Final minimum $p^2$ | Largest final radial defect | All-ray admissible times |
| --- | --- | ---: | ---: | ---: | ---: |
| even | $0+0,\ 0+0$ | 170.30 | -76.30 | $1.602\cdot10^8$ | 0/13 |
| spread | $19+20,\ 0+0$ | 498.32 | -41.97 | $8.115\cdot10^7$ | 0/13 |
| reverse | $20+0,\ 0+0$ | 302.56 | -152.74 | $5.817\cdot10^8$ | 0/13 |
| tube | $20+20,\ 0+1$ | 198.16 | -16.47 | $5.646\cdot10^7$ | 1/13 |

The final table uses $49\times65$ space nodes and 13 times. On the sole fully admissible tube phase the actual developed Cartesian Gram errors were $.03054,11.25,691.6$ and the inner rim position error was $5.37$. The relative square identity (2) on the two independent levels was verified to $3.6\cdot10^{-15}$ or better. Agreement of the orthogonal identity did not cure the large temporal, boundary, area and support errors. All four retained their original iteration budgets under run 48735705097. The reduced elliptic equations remain applicable to different hard placements.