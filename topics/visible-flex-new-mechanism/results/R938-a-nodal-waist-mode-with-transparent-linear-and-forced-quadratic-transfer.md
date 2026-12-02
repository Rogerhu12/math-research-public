# A nodal exact waist mode and the forced transfer through a negative layer

There are smooth closed embedded rotational inputs with a regular first waist bending of frequency two on which its annular coefficient has exactly one simple zero. The construction starts with a closed input with a nowhere-zero first coefficient and inserts one explicit layer. In unit-sphere variables the insertion preserves the zero or nonzero status of **every even homogeneous waist-to-pole Robin trace**. Its forced second-order transfer has a strictly positive outgoing sine coefficient for every nonzero incident first harmonic and positive geometric inlet slope. Thus higher-order shooting on this new input has a measured change even before a global cubic or fifth condition is solved.

We use [the functional inverse construction](R938-a-functional-inverse-construction-of-closed-inputs-with-an-exact-waist-mode.md). Write \(q\) for its dimensionless potential and \(Y''=qY,\ Y(0)=1,\ Y'(0)=0\). Beyond a compact interval \(q=1\). A positive \(Y\) with tail \(Y^2-Y'^2=\chi^2>0\) constructs a closed embedded surface with waist radius one, genuine spherical pole of radius \(1/\chi\), and meridian \(p=1/Y,\ z'=\chi/Y^2\). Each surface below is rescaled by its own \(\chi\) when computing shape coefficients, so its pole has radius one. In those units the canonical coordinate is \(s\), the potential is \(q\), and
\[
 \sigma^{-2}=1+Y'^2/\chi^2,\qquad C\sigma^{-2}=YY'/\chi^2 .
\]
For the cosine coefficient \(A_j\) of \(A=p\sigma(l-l_0)\) and sine coefficient \(B_j\) of \(B=p^2m\), the homogeneous transfer is \(A_j'=jB_j,\ B_j'=j q A_j\). The regular spherical trace is \(j(A_j+B_j)=0\) at any fixed material seam in the constant tail. All matching statements use these scaled coordinates on both references. Their unscaled metrics and their \(\chi\)'s can differ.

## The transparent homogeneous insertion

Choose a cut in the interior of a constant-potential interval \(q=-\omega^2\), where \(\omega>0\). Insert more of this same potential over \(0\le t\le\ell=\pi/(2\omega)\) and translate the rest of the original profile. There is no loss of its smoothness. The homogeneous transfer of \((A_j,B_j)\) over the added interval is
\[
 T_j(t)=\begin{pmatrix}
 \cos(j\omega t)&\sin(j\omega t)/\omega\\
 -\omega\sin(j\omega t)&\cos(j\omega t)
 \end{pmatrix}.
\]
At its outlet \(T_{2n}(\ell)=(-1)^n I\). Hence every even homogeneous Robin trace of the modified surface is exactly \((-1)^n\) times the original one when both are computed from the same scaled waist vector and the translated seam. In particular an old regular first field with positive \(A_2\) acquires exactly one simple zero on the insertion and reverses sign throughout the subsequent annulus and pole. All this is conditional only on the physical surface closing, verified below in an explicit smooth class.

For the geometric field itself the inlet \(y=Y,\ z=Y'\) becomes \(z/\omega,-\omega y\) at the outlet. Positivity on the added interval is equivalent to \(y,z>0\), including both endpoints. Positivity on the remainder and the tail invariant require separate checks.

## A smooth pair of closed references realizing the insertion

Use \(k=2,\ \omega=1/10\) and an original bounded inverse profile \(w\) with \(q=w^2-w'/2\). Start with its required open waist collar \(w=0\). Move smoothly to \(w=-1\) and hold it there. In the notation of the inverse construction \(b=Y'/Y+w/2\) remains in \([0,3/2)\). During this hold \(r=Y'/Y=b+1/2\) obeys \(r'=1-r^2\); thus \(b\) tends to \(1/2\). Choose a finite endpoint with \(.499<b<.501\).

Within the next interval of length \(10^{-3}\), change smoothly from \(-1\) to the branch of \(w'=2(w^2+\omega^2)\) having \(w=1/5\) at the right endpoint. One explicit interpolation is a smooth step, flat near both ends, between \(-1\) and this tangent solution extended back over the interval. The interpolation stays in \([-1,1]\). On this length \(|b'|=|w^2-(b-w/2)^2|\le4\), so the cut at its right endpoint has \(.395<z/y<.405\). The tangent branch is followed on a neighborhood on both sides of the cut.

Just after the cut take \(w'=2(w^2+\omega^2)\eta(s)\), where a smooth cutoff is identically one initially and vanishes before another \(10^{-3}\) has elapsed, with \(0\le\eta\le1\). Here \(1/5\le w<.201\), by comparison with the same tangent equation, and \(-.01\le q\le.201^2\). Hold the attained constant \(c\) for two more units of \(s\). Finally move smoothly and monotonically from \(c\) to 1 over a sufficiently long finite interval with \(0\le w'\le w^2\), and keep \(w=1\) on the tail. For example, rescale any fixed smooth monotone step with flat ends so that its maximum derivative is at most \(.04\). The original inverse theorem applies to all these choices, so the old reference is closed and its first field \(A_2=\exp(-2\int w)\) is positive.

For the modified input put exactly the above quarter-wave insertion at the cut. On it \(Y(t)=y\cos(\omega t)+(z/\omega)\sin(\omega t)>0\), and at its outlet
\[
 -.026<r=Y'/Y=-.01/(z/y)<0 .
\]
Across the short cutoff portion after the insertion, \(r'=q-r^2\) keeps \(-.027<r<.001\). Indeed while \(r\in[-.03,.01]\), \(-.0109\le r'\le.201^2\), so the asserted bounds follow by the first-exit argument over length \(10^{-3}\). On the two-unit constant portion \(r'=c^2-r^2\). While the solution is negative it rises at least at rate \(.04-.027^2>.039\), so it crosses zero in less than one unit and thereafter stays positive and below \(c\). On the final monotone transition \(0<q\le1\), whence \(0<r<1\) persists until the unit tail. The Riccati solution throughout this continuation is bounded, so \(Y>0\); on the tail \(Y^2-Y'^2=Y^2(1-r^2)>0\). Both exponential coefficients of the tail are positive. The explicit physical reconstruction proves smooth poles and embeddedness of the reflected closed surface with the original cylindrical belt. The first field's true regular polar solution is its signed multiple of \(\tan^2(\theta/2)\). It integrates to a nonrigid spatial infinitesimal bending on both caps by the same Gauss–Codazzi and Euclidean monodromy argument used for the original reference.

## The actual forced second-order transfer

Use ordinary time-power coefficients, without factorials. For a first field \(A=A_2\cos(2u),\ B=B_2\sin(2u)\), expand
\[
 W=\frac{B^2+qA^2}{\sigma^2+A}.
\]
Inside the inserted layer \(E=\omega^2 A_2^2+B_2^2>0\) is constant, so the cosine-four coefficient of the quadratic source is \(W_{24}=-E/(2\sigma^2)\). The forced order-two frequency-four pair \(U=(A_{24},B_{24})\) satisfies
\[
 U'=G U-W_{24}(C,4)^\mathsf T,\qquad
 G=\begin{pmatrix}0&4\\-4\omega^2&0\end{pmatrix}.
\]
As \(e^{G\ell}=I\), the outlet minus inlet is independent of \(U(0)\). With \(\theta=\omega t,\ V=Y'\), variation of constants gives
\[
 \Delta U=\frac{E}{2\omega\chi^2}\int_0^{\pi/2}
 \begin{pmatrix}\cos4\theta&-\sin4\theta/\omega\\
                 \omega\sin4\theta&\cos4\theta\end{pmatrix}
 \binom{YV}{4(\chi^2+V^2)}\,d\theta .
\]
Put \(d_c=yz,\ d_s=(z^2-\omega^2y^2)/(2\omega)\). Then \(YV=d_c\cos2\theta+d_s\sin2\theta\) and \(V^2=(z^2+\omega^2y^2)/2+\omega d_s\cos2\theta-\omega d_c\sin2\theta\). On the integration interval the products of like sine or like cosine at frequencies 2 and 4 integrate to zero, whereas \(\int\cos4\theta\sin2\theta=-1/3\) and \(\int\sin4\theta\cos2\theta=2/3\). Consequently
\[
 \boxed{\displaystyle
 \Delta A_{24}
 =\frac{3E(\omega^2y^2-z^2)}{4\omega^2\chi^2},\qquad
 \Delta B_{24}=\frac{Eyz}{\chi^2}>0 .}
\]
The mean coefficient also has an explicit change. Writing \(a=A_2(0),\ b=B_2(0)\) just in this formula, \(B_2^2-\omega^2 A_2^2=(b^2-\omega^2a^2)\cos4\theta-2\omega ab\sin4\theta\). Integrating \(A_{20}'=-C(B_2^2-\omega^2 A_2^2)/(2\sigma^2)\) gives
\[
 \Delta A_{20}
 =\frac{d_s(b^2-\omega^2a^2)+4\omega ab\,d_c}{6\omega\chi^2}.
\]
These are physical forced shape coefficients of the inserted reference in the stated scaling. The old and new references have different geometric transfers and may have different \(\chi\). Changes from their unchanged-potential portions must also be included in any comparison of full cubic traces.

## Intrinsic size and curvature cost of the inserted portion

Set \(R_y=\sqrt{y^2+z^2/\omega^2}\), \(\lambda=z/(\omega y)>0\), and \(\mu=\chi/(\omega R_y)\). The added layer has a latitude where \(Y=R_y,\ Y'=0\). On the unscaled surface its radius is \(1/R_y\) and its principal curvatures are \(R_y,-R_y/\mu^2\). Writing \(Y=R_y\cos(\omega t-\arctan\lambda)\) in the height integral gives the exact cost
\[
 \Delta z=\frac{\mu}{R_y}(\lambda+\lambda^{-1}).
\]
The outlet and inlet radii are respectively \(\sqrt{1+\lambda^{-2}}/R_y\) and \(\sqrt{1+\lambda^2}/R_y\). In particular any such layer on a doubled reference obeys \(D\max|\kappa|\ge
2(\lambda+\lambda^{-1})\max(\mu,\mu^{-1})\). These constraints apply before testing the rest of the initial cap. The construction above proves actual embedded references and positive normal tubes as in the inverse result. It gives no universal \(0.1D\) tube or macroscopic-amplitude conclusion. The nonlinear transfer changes the input for the cubic and finite boundary equations; a simultaneous global solution of those equations is still required.
