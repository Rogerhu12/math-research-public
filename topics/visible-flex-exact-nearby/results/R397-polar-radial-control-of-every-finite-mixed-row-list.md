# R397. Polar radial controls realize every finite list of physical mixed rows at a strict positive cap

**Proved at an actual cropped cap.** Let \(g=dr^2+a(r)^2d\theta^2\) be a smooth rotational disk, including its regular pole, with \(K>0\) through its rim \(r=R\). Use the two material reflections, the positive normal, the physical orthonormal entries \(A,B,C\), and the [R393](R393-one-circle-positive-cap-chart-and-physical-mixed-row-closure.md) projected boundary chart \(P_{\ge4}T_\gamma\). Here \(T_\gamma=A\sin^2\gamma-2B\sin\gamma\cos\gamma+C\cos^2\gamma\). The degree-one lift \(\gamma\) has the reflection symmetries and axis values \(0,\pi/2\) on the first quadrant, and the projected chart has the linear inverse proved in [R371](R371-global-full-curvature-charts-on-positive-rotational-disks.md) and R393. Fix a genuine smooth cap in this chart. Suppose its pole is nonumbilic and its **own rim** satisfies
\[
             V=\int_0^{\pi/2}\sqrt{a'(R)^2+a(R)^2B(R,\theta)^2}\,d\theta
                <\arccos(1/3).
\]
For any finite set of distinct positive integers \(j_1,\ldots,j_N\), variations of \(a(r)\) compactly supported in any prescribed punctured polar neighborhood \(0<r<r_0<R\) have a surjective derivative onto the corresponding \(\sin(2j_i\theta)\) coefficients of the actual output \(B(R,\cdot)\). The projected directional input is held fixed throughout. Finitely many such smooth radial profiles give a genuine open image for these \(N\) outputs near the initial values. The proof also shows how to move a true polar umbilic with one arbitrarily small genuine directional input.

### The internal metric functional

Fix a continuous real linear functional of the output mixed row, for example a finite linear combination of the listed sine coefficients. We first allow arbitrary compactly supported **reflection-invariant** smooth symmetric metric variations \(k\) in the interior, keeping the same projected input on the rim. For the *linear* response this requires no nonlinear global theorem for nonrotational metrics. Differentiate Codazzi and the Gauss determinant in a smoothly varied metric frame which agrees with the old frame near the rim. Positive trace eliminates one entry of the second form. The two remaining entries satisfy the original linearized bulk operator with a known source linear in \(k\) and its derivatives; the boundary functional and its homogeneous projected input are unchanged. The R371/R393 linear operator includes arbitrary symmetric bulk sources, is Fredholm of index zero, and has trivial kernel. Thus the variation of \(B\) is well-defined and continuous in fixed sufficiently high smooth norms. For a genuine rotational perturbation it is the derivative of the actual local cap solution, by the same implicit function theorem.

Pair the chosen boundary functional with this map. On interior tests its pullback is a symmetric tensor distribution \(\sigma\) paired with \(k\) using the original area form. Averaging arbitrary tests over the two reflections gives the invariant extension. If \(W=Y+wN\) is any compactly supported ambient displacement along the cap, its actual path \(F+tW\) induces \(k=2\operatorname{sym}\nabla Y-2w\,II\), in one choice of normal sign. The first and second forms of the path agree with the old ones near the rim. Its second-form variation solves the just described linear equations, so it gives zero output there. Reflection averaging is harmless since the cap has the two symmetries (their ambient isometries follow by development). Integrating against arbitrary \(Y,w\) yields in the interior
\[
                      \operatorname{div}_g\sigma=0,\qquad \sigma:II=0.
\]

Use the metric to lower indices and set \(S=II,\ T=\operatorname{cof}_g\sigma\). In an orthonormal frame at a point this cofactor has entries \((\sigma_{22},-\sigma_{12},\sigma_{11})\). In a covariantly constant frame at that point the Codazzi differences for \(T\) are the two divergence entries for \(\sigma\), up to sign. Equivalently rotation by a right angle in both slots commutes with the Levi-Civita derivative. Also \((\operatorname{cof}_g S):T=S:\sigma\). Thus \(T\) satisfies exactly the homogeneous *fixed-metric linearized* Codazzi and Gauss equations of R371, including for distributions. Its reduced two-component system is elliptic wherever \(II>0\); interior linear elliptic regularity with the actual smooth coefficients makes \(T,\sigma\) smooth there. The regular Hopf coefficient of \(T\) consequently obeys the R371 similarity factorization locally. For a nonzero solution this coefficient has isolated zeros and cannot be infinitely flat: near a zero it is a continuous nonvanishing factor times \(H\circ\chi\), where \(H\) is holomorphic of a finite order \(m\) and the inverse quasiconformal coordinate is Hölder of some exponent \(\alpha>0\). After centering the two points, its absolute value is at least \(c|z|^{m/\alpha}\) sufficiently near that zero. The eliminated trace is a bounded linear expression in the trace-free entries. In particular a nonzero smooth stress must have a nonzero homogeneous Taylor term at the pole. This argument does not require analytic coefficients away from or at the pole.

### The circular observation at a nonumbilic pole

A profile variation \(a\mapsto a+t d\) has orthonormal component \(k_{\theta\theta}=2d/a\) and no other components. Since the area element is \(a\,dr\,d\theta\), annihilation of every such \(d\in C^\infty_c((0,r_0))\) gives
\[
                   \int_0^{2\pi}\sigma(e_\theta,e_\theta)(r,\theta)\,d\theta=0
                   \qquad(0<r<r_0).
\]
In geodesic normal coordinates at the pole the material axes are principal directions by reflection. Write the positive principal entries \(k_1,k_2\), with \(k_1\ne k_2\). Suppose the first nonzero homogeneous Taylor term of \(\sigma\) has degree \(l\), and denote it by \(S_l\). Its Euclidean divergence vanishes and \(k_1(S_l)_{11}+k_2(S_l)_{22}=0\). For \(l=0\) the first condition is automatic. The Euclidean divergence equations say that rotation of \(S_l\) in both slots is a Hessian. Two polynomial integrations yield a homogeneous Airy potential \(G\) of degree \(m=l+2\) with
\[
 (S_l)_{11}=G_{yy},\quad (S_l)_{12}=-G_{xy},\quad (S_l)_{22}=G_{xx},\quad
                        k_2G_{xx}+k_1G_{yy}=0.
\]
It is even in each coordinate: average under both reflections, which preserve the Hessian representation and the stress. With \(\beta^2=k_2/k_1\), real homogeneous solutions of the displayed equation are the real and imaginary parts of \((x+i\beta y)^m\). The two reflections force \(m=2j\), \(j\ge1\), and select the real part with a nonzero multiplicative constant.

At leading order the orthonormal polar directions are Euclidean, so \((S_l)(e_\theta,e_\theta)=\partial_r^2G\). The angular average of \(G\) is the same nonzero constant times
\[
       {2j\choose j}\left({1-\beta^2\over4}\right)^j r^{2j}.
\]
This follows by inserting \(\cos\theta+i\beta\sin\theta=((1+\beta)e^{i\theta}+(1-\beta)e^{-i\theta})/2\). Its second radial derivative is nonzero, contradicting the latitude observation in degree \(l\). Thus the stress vanishes near the pole and on the whole connected strict cap by the same R371 similarity principle. We have proved that, for the **same projected directional chart**, annihilating all radial perturbations near the pole implies annihilating all compactly supported interior metric perturbations.

### Finite sine functionals and the true boundary period

On the rim, for fixed metric eliminate \(\dot A=(2B\dot B-A\dot C)/C\). The full directional variation is then \(D_C\dot C+D_B\dot B\), with
\[
 D_C=\cos^2\gamma-(K+B^2)\sin^2\gamma/C^2,\qquad
 D_B=2\sin\gamma(B\sin\gamma/C-\cos\gamma).
\]
For any odd, \(\pi\)-periodic smooth \(t\) set \(\dot B=D_Ct,\ \dot C=-D_Bt\). These have the correct parities and keep the **whole** directional curvature fixed to first order. The linearized quarter-period constraint on this rim data has the form
\[
 {\cal P}(t)=\int_0^{\pi/2}(w_BD_C-w_CD_B)t\,d\theta=0.
\]
The weights are continuous. Pin the starting frame and starting mirror plane, and differentiate the endpoint angle using the actual frame ODE. Formula (and normal convention) of [R389](R389-physical-mixed-row-comparison-and-quarter-period-on-a-positive-overlap.md) gives \(w_C\) of one strict sign throughout under the stated bound on \(V\): it is a nonzero fixed multiple of the dot product of the radial frame vector with the projected endpoint direction divided by the squared projection length. The radius/slope do not vary at the rim. The other weight comes from a frame rotation about another unit axis. Equivalently one can use orthogonality of the two quarter endpoint tangents; at the actual perpendicular angle its first variation is a nonzero multiple of the angle variation.

Now \(D_C(0)=1\) and \(D_C(\pi/2)=-K/C(\pi/2)^2<0\), so \(D_C\) vanishes at some interior \(\theta_0\). At any such zero \(D_B\ne0\), since \(D_B=0\) there would give \(C\cos\gamma=B\sin\gamma\), contradicting \(K>0\) and \(D_C=0\). Hence \({\cal P}\) is a nonzero functional. The proof below also works with only a regularly defined quarter-angle constraint and \(w_C\ne0\) at one such zero.

Every \(t\in\ker{\cal P}\) is realizable in the closure of the boundary responses to unrestricted *interior* metric perturbations in this directional chart. Here are the details, including the period and the smooth Cauchy-jet issue. Choose a second odd test \(t_1\) with \({\cal P}(t_1)\ne0\). Vary \((B,C)\) along the two indicated rim tangent directions, and solve the single finite-dimensional quarter-angle equation for the second coefficient by the implicit function theorem. This gives genuine smooth periodic rim data to first order in the first direction, with zero first derivative of the second coefficient. Complete \(A\) by the exact Gauss equation. Integration along the quarter produces a true boundary frame and position; at either symmetry axis \(B=0\) and the tangent is normal to the endpoint reflection plane. The two endpoint planes are perpendicular by construction, and their affine locations impose no further condition since they meet. Reflection extends the boundary frame and positions over the full circuit. A rigid motion can keep the two planes fixed in the ambient coordinates. Only the first variation of \(T_\gamma\) must vanish for this linear argument.

Prescribe the original metric jet on the rim to any desired finite order. Codazzi solves recursively for the radial jets of \(C,B\) from their angular derivatives:
\[
 C_r=B_\theta/a+(a'/a)(A-C),\qquad
 B_r=A_\theta/a-2(a'/a)B,\qquad A=(K+B^2)/C .
\]
These are formal jets of smooth periodic functions depending smoothly on the rim parameter. Use the radial Gauss--Weingarten equations on the periodic starting boundary frames and positions. Their formal compatibility with the angular equations follows at each order by differentiating the angular equation in \(r\) and using Gauss and Codazzi at the preceding orders. This supplies periodic position jets which induce the prescribed metric jet. Differentiate the position jets in the parameter and extend this finite Taylor polynomial as a smooth ambient displacement along the actual collar using a cutoff. It induces a first-metric variation \(k\) vanishing to any preassigned finite order at the rim, with the desired first variations of \(B,C,A\) there. This step only constructs Taylor jets and a smooth displacement. It does not solve an elliptic Cauchy problem. Uniqueness of the inhomogeneous linear cap chart identifies the mixed output for \(k\) with the desired \(\dot B\), since the prescribed directional derivative vanishes. Cut \(k\) off on an \(\epsilon\)-collar near the rim to get compact interior metric tests. If it vanishes to order \(M\), the error tends to zero in each fixed \(C^{d,\alpha}\) with \(d+\alpha<M\), by rescaling the cutoff derivatives and Taylor's formula. Taking \(M\) above the finite regularities needed for the linear chart proves the claimed approximation.

Suppose a finite sine polynomial \(\psi\) annihilates all the output variations for radial perturbations supported near the pole. The stress argument and the preceding approximation imply \(\int_0^{\pi/2}\psi D_C t=0\) for every \(t\in\ker{\cal P}\). The whole-circle pairing differs only by a constant factor by symmetry. By elementary linear algebra, and then testing arbitrary smooth bumps compactly supported in the open quadrant,
\[
             \psi D_C=\lambda(w_BD_C-w_CD_B)
\]
there for a single real \(\lambda\). Evaluation at \(\theta_0\) gives \(\lambda=0\). Near the first axis \(D_C\) is positive. The trigonometric polynomial \(\psi\) vanishes on an open interval and hence everywhere. This rules out every nonzero linear functional on the finite output list. Its radial image is therefore the entire finite-dimensional space. Choose actual compactly supported profiles giving a nonsingular square row matrix. For sufficiently small coefficients the metric is still positive, is unchanged near both rim and pole, and the R371/R393 local chart and the finite-dimensional inverse theorem give the asserted open image.

### Actual nonumbilic starting caps on the R395 metric

For an existing cap in the global R393 chart consider the genuine path with projected directional input \(f+t\cos(4\theta)\). The whole directional difference between two different parameters is
\[
                    (t-s)\cos(4\theta)+\alpha+\beta\cos(2\theta).
\]
It is a nonzero quadratic polynomial in \(\cos(2\theta)\), so it has at most eight alternating sign intervals around the circle. The R371 comparison, with \(\gamma\) as in R393, factors this difference as a positive multiplier times \(\operatorname{Re}(z^4 L H)\) after an orientation-preserving boundary reparametrization; the holomorphic \(L\) has no zeros. The uniformizing map in this factorization can be normalized to send the pole to \(0\) by a disk automorphism. Equality of the two pole tensors would give \(H(0)=0\). The real part would have all frequencies of order below five zero, requiring at least ten alternating signs by the sign-polynomial argument of R371. The same argument for a linearized variation with projected input \(\cos(4\theta)\) gives a nonzero pole tensor derivative. Thus the one real pole anisotropy (the two reflection-axis principal entries have fixed positive product) changes with nonzero derivative, and at most one cap on that path is umbilic. An arbitrarily small such input can avoid an umbilic.

In particular the rotational reference at any sufficiently late strict [R395](R395-spherical-pole-positive-cap-with-complete-finite-budget.md) crop has \(B=0,\ |a'(R)|<.60\) and \(V=(\pi/2)|a'(R)|<\arccos(1/3)\). Arbitrarily nearby genuine directional caps on that same metric therefore satisfy both hypotheses. At an arbitrary finite target input the quarter bound is a condition on the positive cap itself. The R394 estimate on the negative donor alone does not verify it. Allowing auxiliary directional offsets \(t_j\to0\) adds a term tending to zero in every angular order in the R393/R396 limiting argument, if an actual sequence meeting all its other requirements is produced.

Neither a uniform polar anisotropy nor a lower bound for the local nonlinear image radius has been shown. The polar Taylor coefficient can be exponentially small in \(j\). Finite sets of independently controllable modes at separate cuts do not imply a common compact sequence with the full mixed output of the finite negative body. The macroscopic nonlinear join remains open.
