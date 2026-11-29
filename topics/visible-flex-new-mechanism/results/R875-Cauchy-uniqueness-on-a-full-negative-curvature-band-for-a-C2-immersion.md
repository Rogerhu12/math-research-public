# R875. Cauchy uniqueness on a full negative-curvature band for a \(C^2\) immersion

Consider the rotational material metric
$$
g=dt^2+R(t)^2\,d\phi^2,\qquad \phi\in\mathbb R/(2\pi\mathbb Z),\qquad U=R',\qquad K=-U'/R .
$$
Assume \(R>0\), \(R\) is \(C^2\), and \(K\) is locally absolutely continuous on every compact strictly negative subband. In a closed neighborhood of a simple zero assume \(K\) is \(C^1\). Put \(v=\sqrt{1-U^2}\). On an interval with \(v>0\) the rotational model is \(F_0=(R\cos\phi,R\sin\phi,Z)\), \(Z'=\pm v\), with one fixed sign. Choose its normal so that \(b^0_{\phi\phi}=Rv>0\). An arbitrary single Euclidean motion of this model is allowed in the following hypotheses. All limiting circles have their original material \(\phi\).

**Claim.** Let \(F\) be a \(C^2\) isometric immersion of the full material cylinder. On one complete circle prescribe \(F=F_0\) and \(F_t=(F_0)_t\) at corresponding values of \(\phi\). If \(K<0\), the model is forced throughout the connected negative-curvature band on either side as long as \(v>0\). The same conclusion holds into the negative side when the initial circle has \(K=0\), \(K\) has a simple zero there, and \(v>0\) there. On compact subbands all bounds below are uniform around the entire circle. The statement concerns a particular Cauchy datum. Prescribing only an unlabelled rim or its positions supplies fewer data.

## 1. Two weak conservation laws and the moving circumference

Write \(b_{ij}=F_{ij}\cdot N\) using the unit normal that agrees with the normal of the model on the initial circle. Equality of positions and transverse tangents there gives equality of the tangential second and mixed derivatives by differentiation in \(\phi\). In particular \(\rho=b_{\phi\phi}/R=v\) and \(p=-b_{t\phi}/R=0\) there. Compactness gives \(\rho>0\) in a full one-sided neighborhood.

The Gauss equation holds pointwise and Codazzi holds distributionally for this regularity. Indeed, use the continuously differentiable orthonormal frame \((F_t,F_\phi/R,N)\), changing the sign of the chosen normal if required in its orientation convention. For this frame \(O\), the distributional identity \(d(O^T dO)=dO^T\wedge dO\) follows by \(C^1\) mollification locally. Orthogonality then gives Maurer–Cartan. Its tangent component is Gauss with continuous entries, and the two normal components are weak Codazzi. This argument uses only the regularity of this immersion. Set
$$
Q=(p^2+K)/\rho,\qquad b_{tt}=RQ.
$$
The two nonzero types of Christoffel symbols are \(\Gamma^t_{\phi\phi}=-RU\) and \(\Gamma^\phi_{t\phi}=U/R\). Substitution gives
$$
\rho_t+p_\phi=RUQ,\qquad p_t+Q_\phi=-2Up/R. \tag{1}
$$

On the angular cover define \(z(t,\phi)=\int_0^\phi\rho(t,s)\,ds\) and \(B(t)=z(t,2\pi)>0\). The first law gives
$$
z_t=-p(t,\phi)+p(t,0)+\int_0^\phi RUQ(t,s)\,ds.
$$
For a weak derivation, integrate (1) against smooth approximations of the characteristic function of the interval between \(0\) and \(\phi\), first with a smooth compactly supported test in \(t\). Continuity supplies both endpoint traces. The displayed formula is continuous in both variables, so the angular integral is \(C^1\). Its inverse \(\phi(t,z)\) is \(C^1\). Use the same letters for composition with this inverse, and set
$$
a=1/\rho,\quad b=p/\rho,\quad G=p(t,0)+\int_0^z RU(b^2+Ka^2)\,d\zeta.
$$
Then \(z_t=G-p\), \(\phi_z=a\), and \(\phi_t=b-aG\). The equations in mass coordinates are
$$
a_t+(Ga-b)_z=0,\qquad b_t+(Gb+Ka)_z=-2Ub/R. \tag{2}
$$
The first is equality of weak mixed derivatives of the inverse. For the second, test the second law of (1) against a function of \((t,z(t,\phi))\). The new density is \(p\,d\phi=b\,dz\) and the new flux is \(b(G-p)+Q=Gb+Ka\). \(C^1\) test functions follow by approximation. This changes neither the signs nor the material labels at the given circumference.

The new fields \(a,b,G_z\) have period \(B(t)\), while \(G(t,z+B)=G(t,z)+B'(t)\). All equations can be used on the universal cover. On compact time strips, \(G_z=RU(b^2+Ka^2)\) is continuous and bounded, \(G(t,0)\) bounded, and the angular speeds below grow at most linearly in \(z\). Their flows therefore cover the entire real line in either direction. All norms of periodic differences are suprema over one actual moving period.

## 2. Uniqueness with continuous second fundamental form

On \(K<0\) put \(c=\sqrt{-K}\). For the model \(a_0=1/v,\ b_0=0\), one has \(G_{0z}=RU K a_0^2\) and \(a_0'=-a_0G_{0z}\). Define
$$
E_\pm=b\pm c(a-a_0),\qquad D_\pm=\partial_t+(G\mp c)\partial_z.
$$
Direct linear combinations of (2) give, as distributions,
$$
D_\pm E_\pm=-2Ub/R-G_z E_\pm
                 \mp c a_0(G_z-G_{0z})\ \pm c'(a-a_0), \tag{3}
$$
where \(G_z-G_{0z}=RU[b^2-c^2(a-a_0)(a+a_0)]\). The comparison uses the reference values \(a_0,b_0\) at all \(z\), without identifying its circumference with the unknown one.

Each continuous scalar \(E\) with \(E_t+A E_z=S\) in (3) obeys its integral equation on the flow of \(A\). Indeed \(A_z\) is continuous; write \(E_t+(AE)_z=S+A_zE\). The characteristic flow from a fixed time is \(C^1\) with spatial Jacobian \(J=\exp\int A_z\). Transform the weak conservation law using the inverse flow in the test function. It yields \(\partial_t[J E(t,\Phi)]=J(S+A_zE)(t,\Phi)\) in distributions, first against arbitrary compactly supported functions of the starting point. The resulting time integrand is continuous in the starting point and bounded by an integrable function of time. Together with \(J_t=J A_z(t,\Phi)\) this gives the integral equation for every starting point, also for absolutely continuous \(c\). This derivation never differentiates \(b_{ij}\) along a characteristic.

Set \(Y=\max(\|E_+\|_\infty,\|E_-\|_\infty)\). On closed subintervals with \(c>0\), the sources in (3) have norm at most \((C+|c'|/c)Y\), with integrable coefficient, since \(|b|\le Y,\ |a-a_0|\le Y/c\). Thus \(Y=0\) when the data at one end have \(Y=0\), in either time direction. This proves the assertion locally where \(\rho>0\).

## 3. From a simple parabolic initial circle into its negative side

Orient the transverse coordinate from the prescribed circle into \(K<0\), with the circle at \(t=0\). Reversing \(t\) gives the same metric form with the corresponding signed \(U\), and the normal is again chosen by \(b_{\phi\phi}>0\). A simple zero gives \(c(0)=0\), \(c'>0\) on a sufficiently short open half-interval, and \(c'\) integrable. The initial second-form data give \(a-a_0\to0,\ b\to0\) uniformly. On this closed one-sided neighborhood, \(G_z,a,a_0,b,U/R\) are bounded, and every term on the right of (3) except its last is bounded by \(CY\), with \(C\) independent of a lower cutoff in time. In particular the term \(c\,|G_z-G_{0z}|\) has this bound using \(c|a-a_0|\le Y\).

Integrate on the characteristic from a positive cutoff; then take the cutoff to zero. With \(A(t)=\sup_{0\le r\le t}\|a(r)-a_0(r)\|_\infty\) this gives
$$
Y(t)\le C\int_0^tY(r)\,dr+A(t)c(t),
\qquad Y(t)\le e^{Ct} A(t)c(t)=o(c(t)).
$$
On \([s,t]\) for \(s>0\), the sharper bound \(\|c'(a-a_0)\|_\infty\le(c'/c)Y\) gives
$$
Y(t)\le Y(s)e^{C(t-s)}\,c(t)/c(s).
$$
Letting \(s\downarrow0\) proves \(Y(t)=0\). Away from the parabolic circle §2 continues the equality. No negative-side information is propagated here into a positive-curvature component.

## 4. Consequences for a physical extension

Where equality holds, the two actual second forms and the fixed metric coincide. The moving frame equations at fixed material angle are linear ordinary differential equations with the same continuous coefficients and the same initial frame. Integrating first these equations and then \(F_t\) identifies the actual position with \(F_0\) at every material point. On such a band \(\rho=v>0\). Equality therefore propagates by compactness and continuation to every interior point of the connected negative component with \(v>0\). Both labelled boundaries, when already attained by a \(C^2\) extension, inherit the model's true limiting position and tangents.

In particular the two principal curvatures on this forced part are \(v/R\) and \(-U'/v\). If it reaches a finite radius endpoint with \(v\downarrow0\) and \(\limsup |U'|/v=\infty\), the prescribed external motion cannot extend as a \(C^2\) immersion across that endpoint. A finite principal-curvature budget can instead reject it at the first *verified* excess within the forced region. An intervening region with \(K>0\), an unprescribed Cauchy circle, or a gap in the connected material interval has to be settled independently before applying this conclusion there. The finite R874 computation retains its actual sign intervals, full boundary records, and downstream geometric obligations.

## 5. Application to the completed R874 fixed material calculation

This application uses the original radius function and radial labels from the R858 fixed binary material in R874. Write \(t\) for R874's original radial material label in this paragraph and \(\ell\) for arclength in the preceding proof. The positive factor is \(m=d\ell/dt\), \(U=dR/d\ell\), and the reported \(A=U_t/m\) is \(dU/d\ell\). Its three sign columns have order \(A,U-1,U+1\). The official completed run 46256528788, job 141326287051, head ebe966e7406c0501d3f95331f19e9d57d0a27792, gave 302 central cells and zero unresolved entries in any of the three columns. Its full original archive is 15308366874, 4,946,065 bytes, SHA-256 6d0b7518c48ed9c9159e5812e5a952aaa1da0e720b6237a6cf75bbde0b906255. The genuine terminal's first-uncovered row and list of all transverse zeros suffice for this application.

The only two cells containing zeros of \(A\) have upper endpoints
$$
1861438483585537165257081/4835703278458516698824704 < 39/100,\qquad
193014328695218824118787/9671406556917033397649408 < 21/100.
$$
Starting at the exterior knot \(T_0\) and moving inwards, 62 consecutive intervals satisfy \(-1<U<1\). The next cell brackets a unique zero of \(U+1\) with positive derivative. Its left endpoint is \(4351440825352283470535889/9671406556917033397649408>44/100\); the entire cell has \(A>0\) and \(U-1<0\). At \(T_0\) the true one-sided \(A\) is positive as well. All intermediate cells contain no zero of \(A\), hence \(A>0\) from the bracketed root through the knot. In particular there is no intervening elliptic component in that central interval. Inside the last bracket, strict monotonicity extends \(-1<U<1\) from the exterior edge down to the actual unique root.

For any proposed \(C^2\) immersion with the *same registered position and transverse tangent* as the developed rotational exterior along \(T_0\), §§1–2 now force its position throughout this negative central subband. If \(\ell_*\) denotes the true inner root, continuity of \(A\) and \(A_*=A(\ell_*)>0\) give
$$
U=-1+A_*(\ell-\ell_*)+o(\ell-\ell_*),\qquad
\left|\kappa_{\rm mer}\right|\sim
\sqrt{\frac{A_*}{2(\ell-\ell_*)}}\quad(\ell\downarrow\ell_*).
$$
Every finite curvature budget is exceeded before the root. On the forced open subband the bending integral \(\int |{\rm II}|_g^2\,d{\rm area}_g\) also diverges logarithmically since \(R(\ell_*)>0\). Thus a change of shape confined to the interior of this fixed Cauchy circle cannot produce a full \(C^2\) shell. An exterior whose position or transverse tangent actually changes at the material seam requires its own boundary and full-shell analysis.
