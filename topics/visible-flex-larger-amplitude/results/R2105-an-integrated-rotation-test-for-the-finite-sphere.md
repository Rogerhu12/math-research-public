# R2105. A closed rotation integral on the actual finite motion

On the same R2118 atlas as R2101 take one phase $F=F_t$. Work in positive orthonormal frames for its induced metric $a$ and integrate in $dA_a$. Derivatives of vector-valued fields have two rows, so $E=dF$ has $EE^T=I$. Choose **any** global $C^1$ field $\omega$ with values in $\mathbb R^3$. Define
$$
 G=(D_2\omega,-D_1\omega),\qquad T=\operatorname{sym}(GE^T),\qquad R=G-TE .
$$
For every target $g$ and every $C^1$ displacement $V$ giving $(dF+dV)(dF+dV)^T=g$, write
$$
 b=\int T:(g-a),\qquad n=\int\|T\|_{\rm op},\qquad r=\int |R|_{\rm F}.
$$
Then, with $d=\sup |dV|_{\rm F}$,
$$
 b=\int T:(dVdV^T)-2\int R:dV,\qquad
 d\ \ge\ \frac{|b|}{r+\sqrt{r^2+n|b|}}
$$
when $b\ne0$. Indeed $\int G:dV$ integrates a sum of exact two-forms to zero. Expand the metric and use $TE=G-R$. There is no symmetry restriction on $V$. If one only requires spectral relative error $\epsilon$ against $g$, the same lower bound holds with $|b|$ replaced by
$$
 \left(|b|-\epsilon\int\|g^{1/2}Tg^{1/2}\|_*\right)_+
$$
when positive, by trace-norm duality.

For this application set $Y=\partial_t F_t$, taking the left derivative at interior time breaks. Choose
$$
 M=\sum_i E_i\times D_iY,\qquad N=E_1\times E_2,\qquad
 \omega=(I-NN^T/2)M .
$$
The matrix before inversion in the normal equations for the two equations $\omega\times E_i=D_iY$ is $I+NN^T$. If the phase is infinitesimally isometric, both equations hold exactly. Cross differentiation gives $D_1\omega\times E_2=D_2\omega\times E_1$, so both derivatives are tangent and the trace of their tangent coefficient matrix vanishes. Thus $R=0$. For general films the measured $R$ retains the term that would be lost by assuming exact infinitesimal isometry.

A single frame parallel at the test point gives the analytic derivative of $M$. For the coordinate Hessians of $F,Y$ evaluated on the two tangent vectors, denoted by $H_{ij},K_{ij}$, the frame derivatives of $E_i,D_iY$ are
$$
 (H_{ji}\cdot N)N,\qquad K_{ji}-\sum_l (H_{ji}\cdot E_l)D_l Y.
$$
This computation uses two spatial derivatives of the finite map and two of its phase velocity. Both extend over the physical seam. On the first quadrant of the upper hemisphere use the negative radial direction on the band and the positive one on the cap. The reflection parities of $\omega$ include an extra determinant sign, which cancels that of the quarter-turn in $G$. The scalar integrands for the prescribed film therefore extend by eight copies.

## Geometric interpretation

The same test differentiates a curvature density without differentiating the stress residual spatially. In positively oriented material coordinates let $B$ be the second fundamental form with $B_{ij}=N\cdot F_{ij}$ and $P=\operatorname{adj}(B)/\sqrt{\det a}$. In coordinates orthonormal at the chosen phase and point, held fixed for the time derivative, put $L=\dot a/2$. Then
$
 \dot P=T-\operatorname{sym}(P L).
$
Indeed $D_iY=\omega\times E_i+\sum_j L_{ij}E_j$ by the same normal equations. This implies $\dot N=\omega\times N$ and
$
 \dot B_{ij}=(D_i\omega\times E_j)\cdot N+\sum_k B_{ik}L_{jk}.
$
The adjugate of the symmetric part of the first matrix is exactly $T$. For the second use $\operatorname{adj} L=(\operatorname{tr} L)I-L$. Adjugation is linear on two-by-two matrices. The trace term cancels differentiation of the area denominator. In particular the exact isometry case gives $\dot P=T$.

## Choosing a common tensor

Compute $b_t$ first for the initial metric $g_0$. Write $C=W_t W_0^{-1}$ where $W$ makes the coordinate tangents orthonormal. For a shift $h$ expressed in the initial orthonormal frame, the new pairing is
$$
 b_t+\int S_t:h\,dA_0,\qquad S_t=\frac{dA_t}{dA_0}C^T T_t C.
$$
For any finite choice of tests form $A_{ij}=\int S_i:S_j\,dA_0$. Project by $h=-\sum_i(A^\dagger b)_i S_i$ with a chosen singular value cutoff. This is one common tensor. Its usefulness can be tested at phases omitted from the fit. Small pairings alone do not construct any positions.

## Numerical application

Run 48834342066, job 150156883658. Restore [rotation_stress.py](../notes/r2105-152.json) and [angular_panels.py](../notes/r2101-151.json) together with the R1839 loader. Use the unchanged R2118 input and versions in R2101. Run rotation_stress.py. Artifact 16551070493 contains stress_centres.json with SHA-256 `089994d1b7dd705323dde7f86885fb51f4e92c00ec964f4963a0118225541000`.

Use $t=j/16$ for $0\le j\le16$, with one Gauss point per original radial cell and 21 quadrant midpoint angles, then two Gauss points and 33 angles. Selected values on the latter grid follow. The last column is the numerical evaluation of the lower-bound expression for the **exact** initial target, without the one ppm allowance.

| $t$ | $10^6 b$ | $n$ | $r$ | required derivative scale |
|---:|---:|---:|---:|---:|
| .125 | −.97994 | 30.209 | .001034 | .0001491 |
| .25 | .84588 | 27.826 | .000794 | .0001481 |
| .4375 | −.55101 | 26.549 | .000588 | .0001236 |
| .5 | .06580 | 26.439 | .000769 | .0000287 |
| 1 | −.50613 | 32.848 | .006942 | .0000338 |

The exact cancellation $\int G:dF=0$ has terminal quadrature residual $-8.66\cdot10^{-5}$ on the first grid and $1.28\cdot10^{-8}$ on the second. The terminal $b$ changes from $-5.06393\cdot10^{-7}$ to $-5.06133\cdot10^{-7}$. The table suggests that very small Cartesian derivative adjustments will be inadequate at some intermediate phases. None of the quadrature values is a rigorous enclosure.

Fit the nine even indices with relative cutoffs $10^{-5},10^{-8},10^{-11}$. All three give the same displayed results. On the second grid the predicted common adjustment has area-weighted RMS .96334 ppm and sampled peak Frobenius norm 4.43853 ppm. At the omitted $t=1/16$ the adjusted pairing is $2.674\cdot10^{-6}$, up from $3.428\cdot10^{-7}$. Thus this particular common adjustment is not retained. All the derivative tests above use the original metric.
