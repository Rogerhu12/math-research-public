# R925. A transfer up to the true rigid characteristic at the retreated-cap corner

On a fixed positive angular interval next to each outer rigid guard, there is a full-width four-shoulder transfer for **all** R920 phases with the correct moving mouth, the actual cap, the original fixed-abscissa speed, and the correct two jets at both radial boundaries. It agrees with the original field on and above the first true end characteristic. Thus it fixes every end-determined R918 point in this corner. In the intervening free layer its two remaining Gram differences are \(O(\xi^{59/4})\) and \(O(\xi^{16})\), where \(\xi\) is the mouth arclength inward from the rigid guard. The constants are uniform in phase. The whole corner and its adjacent rigid chamber have the required signed-ball radius among their points. One can graft the transfer into the R921 full surface, preserving its other exact pieces, speed and held-image witness. The estimates in the free layer do not prove an exact isometry there.

## The geometric endpoint to be joined

Use the actual R915 fixed metric and R920 middle and independent cap. Work first at the positive upper arm on the right, in the original physical coordinates \((X,Y,z)\); the corner of the middle has \(Y=B\) and \(X=X_3\). The signs of the other three shoulders and of the left chamber are restored by the specified rigid reflections and translations. Write \(x(\xi)\) for the original mouth abscissa a positive arclength \(\xi\) inside this guard. Thus \(x(0)=X_3\), \(x'=-\cos\theta\). The original material radius coordinate is \(u\), with \(p_r'=\cos\alpha,\ d'=\sin\alpha\). In a true shoulder the original horizontal coordinate is \(X=x(\xi)+d(u)\sin\theta(\xi)\), the axial coordinate \(Y=B+p_r(u)\), and the initial vertical coordinate is the middle height minus \(d(u)\cos\theta(\xi)\). The sign of the vertical coordinate is chosen on the upper arm. At fixed \(X\), the original slope in the horizontal two-plane \((X,z)\), with respect to \(y=Y-B\), is
\[
             S_0(y)=\big(0,-\tan\alpha(u)\sec\theta(\xi_{\rm foot})\big).
                                                                    \tag{1}
\]
This follows by differentiating the actual equation for the foot \(X\); the derivative of the vertical coordinate in the \(X\)-direction at fixed \(u\) is \(\tan\theta(\xi_{\rm foot})\). The actual original fixed-\(X\) material speed is generally different from 1. We use its own arclength throughout.

Let \(C=(1-\cos^2\beta/\cos^2(.16))/\sin^2(1.16)>1,\ \beta=1.22\) as in R915. There is a constant \(b>0\) with
\[
 \psi=b\xi^4(1+O(\xi)),\quad
 \beta-\theta=(C\cot\beta/2)b^2\xi^8(1+O(\xi)),\quad
 k=4C\cot\beta\,b^2\xi^7(1+O(\xi)).
                                                                    \tag{2}
\]
In fact the stopped R915 clock is a quartic with positive leading term at the guard. The ideal inward abscissa \(\psi+\sin\beta-\sin\theta(\psi)\) has derivative 1 at zero; the change from physical abscissa to arclength has derivative of magnitude \(\cos\beta>0\). The displayed expansions follow by ordinary analytic inversion on the one-sided first clock piece. The positive leading coefficient of the radial angle at zero will be denoted by \(a\): \(\alpha(u)=a u^3(1+O(u)),\ a=10(.008)/L^3\). In particular
\[
 \zeta(u)=\int_0^u\sqrt{\alpha'/\cos\alpha}\,dw
          =(\sqrt{3a}/2)u^2(1+O(u)),\quad
 d(u)=(a/4)u^4(1+O(u)),\quad p_r(u)=u+O(u^7).
                                                                    \tag{3}
\]
Here and below the one-sided expansions have the corresponding differentiated bounds on each compact scaled coordinate interval. More details on those derivatives are given below.

Take the *actual* positive lower characteristic of the reference field issued from this corner. In the variables of R918 it is the solution
\[
       \zeta_c'(\xi)=\sqrt{k(\xi)}\,\sqrt{1+k(\xi)d(u(\zeta_c))},
                   \qquad \zeta_c(0)=0 .                             \tag{4}
\]
By (3), \(d(u(\zeta))=(\zeta^2/3)(1+O(\sqrt\zeta))\), with bounded first derivative locally in \(\zeta\); (4) therefore has a unique solution. The positive side of the end Cauchy domain can only have \(\zeta\ge\zeta_c(\xi)\) on this corner. This is the true inward side from the mouth in the reference characteristic construction, in addition to the independent side from the cap. Set \(I(\xi)=\int_0^\xi\sqrt{k}\,ds\). Equations (2)–(4) give
\[
 I=(4/9)b\sqrt{C\cot\beta}\,\xi^{9/2}(1+O(\xi)),\qquad
 \zeta_c/I\longrightarrow1,\qquad d(u_c)/I^2\longrightarrow1/3 .
\]
The characteristic in the physical fixed-\(X\) chart has abscissa
\(X_b(\xi)=x(\xi)+d(u_c)\sin\theta(\xi)\). Its derivative tends to \(-\cos\beta\); hence it meets every \(X<X_3\) sufficiently close to the guard exactly once there. In the same fixed-\(X\) curve the foot moves inward as \(u\) increases (\(\theta>0\)); equivalently \(X_u=\sin\alpha\sin\theta>0\) at fixed foot and \(X_\xi=-H\cos\theta<0\). Thus the sign of \(\zeta(u)-\zeta_c(\xi_{\rm foot})\) switches just once there. More directly the characteristic is the graph \(u_b(X)\); below it the sign starts negative and crosses transversely because \(X_b'(\xi)\ne0,\ \partial_u\zeta(u)>0\) and \(X_\xi<0\) on the characteristic. For all larger \(u\) our assignment is the unmodified original field, even beyond the range where the small-corner expansion of the characteristic is needed.

In estimates from now on \(\xi\) denotes the *mouth* arclength at \(X\), determined by \(x(\xi)=X\). Its difference from the foot on (4) is \(O(\xi^9)\), so the preceding leading constants are unchanged. Set \(h=p_r(u_b(X))\asymp\xi^{9/4}\). On \(0\le y\le h\) write \(v=y/h\) and \(W_0(v)=h^{-3}S_0(hv)\). With \(c=a\sec\beta>0\) one has \(W_0\longrightarrow(0,-c v^3)\) in \(C^1[0,1]\). All limits involving \(\tau\) will be uniform for \(0\le\tau\le1\).

On this outer support the physical R920 cap at fixed \(X\) is unchanged. But the true mouth at that same \(X\) has horizontal and vertical shifts \(M(\tau,X)\) and \(-A(\tau,X)\). Right normalization gives
\[
 M=\int_X^{X_3}(1-\cos(\tau\psi))\,dq,\quad
 A=\int_X^{X_3}\left(\sqrt{\tan^2\theta+\sin^2(\tau\psi)}
                                  -\tan\theta\right)dq .
\]
Since \(\tan\theta\) is bounded below here, Taylor expansion of these genuine integrands in (2) gives
\[
 M=\tau^2 b^2\cos\beta\,\xi^9(1+O(\xi))/18,\quad
 A=M\cot\beta+O(\tau^2\xi^{17}).
                                                                    \tag{5}
\]
For the improved remainder, the pointwise ratio of the two integrands is \(\cot((\theta+\theta_\tau)/2)\), with its limit at zero, and both angles differ from \(\beta\) by \(O(\xi^8)\).

At \(y=h\) we intend to meet the original Cartesian point with its original two-jet. Thus the required two-component mean of the scaled slope on \([0,1]\) is the actual mean \(\overline W_0=\int_0^1W_0\), plus \((-M,A)/h^4\). Put \(e=(\cos\beta,\sin\beta)\) and \(n=(-\sin\beta,\cos\beta)\) in the physical \((X,z)\)-plane. The added \(e\)-mean is \(O(\xi^8)\) by (5). For the \(n\)-mean \(\mu_n\), (2)–(5) give
\[
  \frac{M}{d(u_b)\sin\beta}\longrightarrow
  r=\frac{243\,\tau^2}{288C},\qquad
  \mu_n\longrightarrow (r-1)c\cos\beta/4.                           \tag{6}
\]
Indeed \(I^2=(16/81)b^2 C\cot\beta\,\xi^9(1+O(\xi))\) and \(d(u_b)/h^4\to a/4\). In particular \(0\le r<.844\). The limiting squared \(n\)-mean is at most \(c^2\cos^2\beta/16\), whereas the original integrated squared \(n\)-slope is \(c^2\cos^2\beta/7\). This is a strict reserve in the very component normal to the rigid guard.

## Paying both true transverse displacements and the exact original length

Fix a smooth function \(\chi\) on \([0,1]\), equal to one on \([.001,.999]\), strictly positive throughout \((0,1)\), and zero with its first two derivatives at both endpoints. For any scalar mean \(\mu\) set
\[
   L_\mu(v)=(1-\chi(v))\,W_{0,n}(v)+\chi(v) k_\mu,\qquad
   k_\mu=\frac{\mu-\int(1-\chi)W_{0,n}}{\int\chi},
   \qquad D(v)=W_{0,n}(v)-L_{\overline W_{0,n}}(v).
\]
Here \(D\) has zero integral. The two scaled Cartesian slopes actually used are
\[
 W_e=W_{0,e}+\frac{\chi}{\int\chi}\,
                       \frac{(-M,A)\cdot e}{h^4},\qquad
 W_n=L_{\mu_n}+\rho D .                                             \tag{7}
\]
They have the required physical means for every real \(\rho\) and the actual original value and first derivative at both ends. Only the \(n\)-component is available to adjust length.

The required length in the true \(y\)-graph coordinate fixes \(\rho\) by
\[
 \int_0^1 J_h(W_e e+W_n n)\,dv=\int_0^1J_h(W_0)\,dv,\qquad
 J_h(w)=\frac{2|w|^2}{1+\sqrt{1+h^6|w|^2}}.                        \tag{8}
\]
Indeed original and new physical lengths are \(h\int\sqrt{1+h^6|W|^2}\,dv\), so (8) is the actual exact equation. At \(h=0\) use \(J_0(w)=|w|^2\). In that limit the two \(e\)-speeds coincide, and (6) bounds the \(n\)-mean by \(c_*=c\cos\beta\) divided by 4. For a concrete slack, throughout a sufficiently small corner \(|W_{0,n}|\le1.02c_*,\ |\mu_n|\le .26c_*,\ |k_{\mu_n}|<.264c_*\). Since \(\int(1-\chi)\le.002\), convexity of the square gives \(\int L_{\mu_n}^2<.073c_*^2\). The original \(n\)-budget tends to \(c_*^2/7>.142c_*^2\). Uniform convergence in (7),(8) therefore puts their left side strictly below the right side at \(\rho=0\), with uniform positive reserve after normalization.

The function of \(\rho\) on the left of (8) is strictly convex. The integrand at finite \(h>0\) is a positive multiple of the strictly convex norm \(\sqrt{1+h^6|w|^2}\) minus a constant; at zero it is a square. The profile \(D\) is nonzero on a genuine interval, uniformly for sufficiently small \(\xi\), since the limiting \(W_{0,n}=-c_*v^3\) is nonconstant on the interval where \(\chi=1\). At the limit the coefficient of \(\rho^2\) is strictly positive. Consequently one fixed positive \(K_*\) puts every limiting value at \(\rho=K_*\) above the right side, uniformly over the compact phase interval. Continuity gives the same comparison at finite small \(\xi\). There is precisely one positive root, its derivative is bounded below by the gap at 0 divided by \(K_*\) by convexity, and its dependence on the true finite data is regular. At zero phase (7) with \(\rho=1\) is the original slope in both components exactly, so it is the selected root.

Starting at the *moving* mouth, integrate the actual horizontal pair \(h^3(W_e e+W_n n)\) in \(y\), while the axial coordinate is \(B+y\). Its endpoint at \(y=h\) is the original physical point because the two means were paid. Reparameterize in the original \(u\) by equating original and new accumulated physical arclength. The positive graph densities ensure a unique increasing reparameterization. By (8) it takes \(u_b\) to \(y=h\) exactly. Since (7) has the original slope and slope derivative at both ends, this reparameterization has exactly the original first two jets of \(y=p_r(u)\) there, including at the variable upper endpoint. The transverse velocities and accelerations of the actual Cartesian field are the originals at both ends. At the mouth the value is the true middle, the transverse derivative is \(e_y\), and its second transverse derivative is zero. At \(u_b(X)\) the position and the two transverse derivatives coincide with the original field. Differentiating these identities along the actual endpoint graph supplies both remaining first and second derivatives, including the mixed one. For \(u_b\le u\le L\) set the field equal to the original. The cap and all its true jets are therefore those of R920. The actual fixed-\(X\) speed is exactly the original one everywhere.

## Actual Cartesian derivatives in the shrinking layer

Write \(\partial_*=\xi\partial_\xi\) at fixed \(v\). All the normalized data in (6)–(8) have bounded \(\partial_*^j\partial_v^i\) for \(j+i\le2\), uniformly over the phase interval. The small errors used with a differentiated order below have the same order after \(\partial_*\). Here is one way to check this at the noninteger powers. On its first positive branch in (2), \(\sqrt{k}=\xi^{7/2}k_1(\xi)\) with \(k_1\) smooth and positive. By (3), \(u(\zeta)\) is a smooth function of \(\sqrt\zeta\), beginning with a positive multiple of \(\sqrt\zeta\), and \(d(u(\zeta))=\zeta^2 d_1(\sqrt\zeta)\) with \(d_1\) smooth. In (4) one first obtains \(\zeta_c\asymp \xi^{9/2}\) by integration and then \(\partial_*^j\zeta_c=O(\xi^{9/2})\) for \(j=1,2,3\) by differentiation for \(\xi>0\). Applying that argument to \(\zeta_c-I\), whose derivative has the extra factor \(O(k\zeta_c^2)\), gives the differentiated leading comparisons. The change from the characteristic foot to the mouth abscissa has a derivative bounded above and below in magnitude and differs from the identity in arclength by \(O(\xi^9)\) with differentiated orders. Thus \(\partial_*^j h=O(h)\) for \(0\le j\le3\), and \(h/\xi^{9/4}\) tends to a positive constant. At \(p_r(u)=hv\) the inverse has derivative bounded away from degeneracy. The fixed-\(X\) foot is obtained by inversion with \(X_\xi=-H\cos\theta\) bounded away from zero. Its arclength differs from the mouth by \(O(h^4)=O(\xi^9)\) with the same scaled bounds. In (1) use the smooth factor \(\tan\alpha(u)/u^3\) including at zero; in (5) use the analytic integrands with their uniform factors \(\tau^2\). This proves the stated derivative bounds for the slopes, the normalized means and their finer \(O(\xi^8)\) tangential difference. The positive derivative of the true scalar length equation (8) now gives the same two differentiated bounds for \(\rho\). These operations extend continuously in phase at zero, where the solution is identically original.

In scaled units the true arclength reparameterization changes the original \(v_0=p_r(u)/h\) to \(v_0+O(h^6)\). Indeed the two cumulative length functions divided by \(h\) have the form \(v+h^6 E(v,\xi,\tau)\) with uniformly bounded first two differentiated \(E\) and positive derivatives bounded away from zero. The mean value theorem and the differentiated inverse identities give the same \(O(h^6)\) bounds for the difference after \(\partial_*,\partial_{v_0}\) up to total order two. For \(\partial_{v_0}^2\) these use bounded slope derivatives. All integrals have the identical total endpoint as required above.

Let \(\delta F\) be the difference from the original Cartesian position in the same material labels on the free layer. Use superscripts \(n,e,Y\) for the normal horizontal component, tangential horizontal component and signed axial coordinate. Direct integration of (7), including the true mouth displacement (5) and the just-established material reparameterization, gives
\[
 \delta F^n=O(h^4),\qquad
 \delta F^e=O(h^4\xi^8+h^{10}),\qquad
 \delta F^Y=O(h^7).                                                  \tag{9}
\]
These estimates include the first two scaled space derivatives. In the tangential component the only new slope at fixed \(y\) is the small mean in (7); evaluating the original horizontal primitive at the shifted \(v\) costs \(O(h^{10})\). The original tangential component of the mouth displacement is \(O(\xi^{17})=O(h^4\xi^8)\). At fixed original \(u\), a physical \(X\)-derivative loses at most one factor \(\xi\) in the displayed bounds: \(|d\xi/dX|\) stays bounded and \(\partial_*v_0=O(1)\). A physical \(u\)-derivative loses at most one factor \(h\), since \(p_r'\) and \(p_r''\) are bounded. These facts also apply twice. For example the largest second transverse difference is \(O(h^2)\), the largest second angular difference is \(O(\xi^7)\), and mixed differences are \(O(h^3/\xi)\). They all tend to zero uniformly. The field extends \(C^2\) across the corner to the true rigid guard, with the original two-jet there. Its spatial two-jet varies continuously through the whole compact time interval. The two mouth sides and the small middle cylinder have the required common jets in these same labels.

There are two further cancellations in the actual fixed-\(X\) Gram matrix:
\[
 \left|\delta g_{Xu}\right|\le C_1\,\xi^{59/4},\qquad
 \left|\delta g_{XX}\right|\le C_2\,\xi^{16},\qquad
                   \delta g_{uu}=0.                                \tag{10}
\]
To verify them, \(F_{0,X}=(1,0,\tan\theta_{\rm foot})\) has bounded \(e\)-component, zero axial component, and \(n\)-component \(O(\xi^8)\); \(F_{0,u}\) has bounded axial and \(O(h^3)\) horizontal components. Expand the mixed difference as \(F_{0,X}\cdot\delta F_u+F_{0,u}\cdot\delta F_X+\delta F_u\cdot\delta F_X\). The first term is \(O(h^3\xi^8+h^9)\). The second is \(O(h^7/\xi+h^7/\xi)\), as is the third or smaller, by (9). With \(h\asymp\xi^{9/4}\) all are \(O(\xi^{59/4})\). For the angular entry \(2F_{0,X}\cdot\delta F_X\) has order \(O(\xi^{16})\), as does \(|\delta F_X|^2\). The transverse identity follows from the exact arclength change. Above the characteristic all three differences vanish identically. In this corner the original fixed-\(X\) metric has uniformly bounded inverse (at the corner its diagonal entries are \(\sec^2\beta,1\)). Thus any specified positive relative metric tolerance, in particular \(10^{-6}\), holds on one fixed positive-width corner at every time by choosing the corner sufficiently narrow. The constants established here are uniform existence bounds; a particular numerical angular width for that tolerance is not specified. Refining the evaluation of one such fixed field does not make a nonzero error at its fixed interior points vanish.

The comparison also explains a defect of applying the unmodified R921 transfer on its own in the end domain. R918's mark \(\psi=1.05,\ u=L-.47\) lies in its strict old end Cauchy wedge independently of the cap choice. Its physical \(X\) lies strictly between \(X_2,X_3\): its foot is in this interval, and its \(X\) is smaller than R918's \(E_L\), itself strictly inside the interval. Thus at terminal time that fixed-\(X\) cap mark is now unchanged while its middle longitudinal shift is \(M(X)>0\). R921's original weight is positive throughout the open radial interval. Its horizontal fiber velocity has the constant strict negative sign required to traverse the displacement \(-M(X)\), up to the endpoint. Its interior point therefore has world abscissa strictly greater than \(X\) and cannot equal the R918 fixed value. This observation concerns the unmodified transfer. The present corner reaches all \(u\) for sufficiently small positive \(\xi\); the particular \(\psi=1.05\) mark is covered independently by R923's deep locked strip. It is not asserted to lie in the small angular interval of the present construction.

## Joining the rest of the filled sphere and paying the corner normal radius

Here are details ensuring the new field can be used on the same closed material surface. On a sufficiently small overlapping angular slab \(\delta<\xi<2\delta\), take the R921 actual unit tangent of each fixed-\(X\) curve and the new unit tangent, in the same original arclength, and interpolate with a smooth angular cutoff before normalizing pointwise. Both are uniformly close to the original tangent as \(\delta\downarrow0\). For the R921 tangent this also follows quantitatively: at any \(X\) the zero-perturbation endpoints have moment solution \((a,\rho)=(0,1)\), independently of the original foot. Its integrated Hessian at the guard is positive definite since directions vary over the radial quarter. It remains uniformly invertible nearby. The actual endpoint perturbations are \(O(\xi^9)\) from (5); differentiating the common smooth moment equation gives parameter changes \(O(\xi^9)\) with \(j\le2\) angular derivatives \(O(\xi^{9-j})\). This estimate is relative to the true original as a function of \(X\), so no assumption that original fixed-\(X\) derivatives are constant is involved.

Restore the three physical endpoint components after the interpolation. If \(T_*\) is the normalized interpolant, select one smooth nonnegative fixed cutoff \(b_0(u)\) compactly supported on an interior subinterval containing two different original tangent directions. Use the tangents
\[
   \frac{T_*+b_0(I-T_*T_*^{\mathsf T})v}
        {|T_*+b_0(I-T_*T_*^{\mathsf T})v|},\qquad v\in\mathbb R^3 .
\]
At \(v=0\) the derivative of the integrated displacement in the three parameters is \(\int b_0(I-T_*T_*^{\mathsf T})\,d\ell_0\), uniformly positive definite near the end: a null vector would have to be parallel to every tangent on the selected interval, contrary to the strict radial turn. The target-minus-displacement tends uniformly to zero with \(\delta\), while the second derivatives in \(v\) are uniformly bounded. The inverse function theorem with these common bounds therefore gives a unique small correction, continuous in phase and with the two required angular derivatives. Where the interpolant is already either endpoint family this correction vanishes identically. The correction is supported away from the two radial ends; the original tangent jets there were the prescribed ones for both fields and persist under interpolation. Integrating the corrected unit tangent restores exactly both physical endpoints, original speed and both two-jets. All four reflected charts and the full central waist can thus be used on one closed sphere. This graft needs no vanishing-weight subcollar in the old R921 construction. It does not claim that the transition at \(\delta<\xi<2\delta\) lies in the new exactly locked domain. The corresponding smaller corner and its actual rigid end do lie there as stated above.

For the held-image test the modifications are confined to these physically interior abscissa slabs next to \(\pm X_3\); their horizontal changes relative to their corresponding end pose tend uniformly to zero. The actual rigid longitudinal extremum lies at least \(X_e-X_3=.012\) farther out on each side. At the reflected left use its genuine common translation \(2D_m\). Taking the slabs small preserves the global extremum used in R920/R921. The caps, true unmarked angle witness and entire fixed open grip are unchanged. No monotonicity of the horizontal coordinate is necessary on the small interpolated slabs for this argument.

Finally fix \(r=.03D_0<.9834<1\). The radius assertion is for comparisons among all corner points and their adjacent entire rigid chamber in its own pose, including the radial extension, the cross-middle seams and the two sides of the join. It can be proved without assuming that the unknown rest of the deformed sphere embeds. Extend just these prescribed pieces to an auxiliary full surface by multiplying their difference from the original by a fixed smooth rescaled angular cutoff equal to one on the desired smaller corner and zero before \(2\delta\). Use the construction (7),(8) in both signed shoulder charts out to \(2\delta\) before making this auxiliary cutoff, and the actual middle deformation in the adjacent middle. Outside these pieces take the original surface. The cap there is identically original, the original chamber is already in its true pose, and the common two-jets at the middle make this a \(C^2\) extension. The cutoff is chosen as a function of the common original physical \(X\), including on the middle, so it has the same derivative at the seams. The other curves where it is set to zero have a true open unmodified overlap. Bounds (9), its first two derivatives, and (5) show convergence to the original in global \(C^2\), uniformly in phase, as \(\delta\downarrow0\). The factors \(O(\delta^{-1}),O(\delta^{-2})\) from the auxiliary cutoff are absorbed by the stated orders. For left corners take the translated or reflected original first. No claim about comparisons between separately translated auxiliary chamber poses is needed here.

For completeness any such \(C^2\)-small auxiliary perturbation of this compact embedded radius-one original has reach at least \(r\). For distinct points in a fixed compact subset away from the material diagonal, their Euclidean separation is bounded below on the original; its radius-one two signed inequalities \(|(q-p)\cdot n_p|\le |q-p|^2/2\) have a uniform strict margin when the right side is divided by \(r<1\). Compactness and \(C^1\) convergence preserve them. Near the material diagonal use local graph charts at the actual point with orthonormal first derivative, or Taylor expansion in a finite collection of regular charts. Uniform \(C^2\) convergence supplies a common modulus up to a term tending to zero. The second fundamental forms of the auxiliary immersions have norm at most \(1+o(1)\), whereas the chord squared has its uniformly nondegenerate leading quadratic metric. Taylor's formula thus gives \(2|(q-p)\cdot n_p|/|q-p|^2\le1+o(1)+o_{\rm diagonal}(1)<1/r\) throughout a sufficiently small common neighborhood. The auxiliary maps are embeddings by local nondegeneracy and compact off-diagonal separation. Their two signed estimates give the usual radius conclusion: any nearest point to a point at distance \(|h|<r\) has normal displacement \(hn\); every different point is strictly farther by the signed inequality and \(1-|h|/r>0\). The same argument gives the full signed offset comparisons of the corresponding auxiliary images. Restricting these inequalities to the exact actual corner and its actual chamber proves the assertion for every pair in the specified set. Cross-pairs with the uncontrolled distant shoulder surface have not been included.

The middle-to-rim physical data, \(C^2\) continuity and the curvature scale all enter this transfer. The R920 boundary problem outside this corner and the other specified exact subdomains still involves two full angular metric conditions and its own cross-pair normal bounds. An exact continuation through the free layer of (7) would also have to eliminate the two genuine residuals (10).

R928 subsequently excludes an exact whole-sphere completion with these R920 boundary poses by the signed degree of the Gauss map. The local transfers, tolerance estimates and rigid characteristic comparisons above retain their stated domains.
