# An axial strip and two rigid caps on one $C^2$ travelling twist with fixed volume, area form and total mean curvature

**Proved.** A connected closed $C^2$ embedded sphere has a motion continuous in spatial $C^2$ satisfying
$$
  D_0<9.946,\qquad {\rm reach}\ge1,\qquad
                 \delta_{\rm mat}>.303D_0,\qquad \delta_{\rm E}>.0058 .
$$
Both changes hold at the last pose. The enclosed volume, material area form everywhere and integrated mean curvature are exactly constant throughout. In particular the entire parallel volume polynomial at the moving boundary is fixed. One connected positive-width disk, including two rigid end caps with all twelve marks and a complete axial strip between them, has the **full** induced metric fixed. Strictly negative curvature can occupy any prescribed fraction less than one of the axial strip area. The two end caps rotate through opposite angles. The strip can include any sufficiently large fixed number of independently adjustable internal cross plates. Every pose has open regions of negative curvature.

The complementary disk has fixed area form. The two further pointwise conditions for its full metric are open. The geometry is a new [travelling wave on a box of fixed dimensions](R940-a-travelling-twist-on-a-fixed-box-preserves-every-parallel-volume-and-keeps-the-twelve-end-marks.md), without a convex intermediate pose or separate translations of the marks on one end. The construction uses the [joined strip](R940-the-two-twisting-caps-are-joined-by-a-whole-strip-of-fixed-metric-with-independently-turning-stations-and-parallel-saddle-bands.md) with an increased local angular rate range, and the [area registration](R940-a-single-material-area-form-and-total-curvature-through-a-twisting-sphere-with-a-whole-exact-strip.md) with a third geometric correction.

## 1. Increasing the turning rate of a single cell

In the [four-pulse proof](R940-four-saddle-pulses-turn-a-flat-seat-around-a-longitudinal-axis-without-changing-its-axial-position.md) replace the parameter range by $|\omega|\le .32$. Use the same pulse weights, the gap fraction $0<\mu<.01$ as small as desired and $p>.97$. The two moment identities, the six endpoint rows and their independent variations are unchanged. The argument for the exact central geodesic only requires a compact parameter range and the invertibility of the two diagonal blocks, independent of $\omega$. The same transverse system has regular solutions on a common sufficiently small width after this change.

For curvature use the identity for the two eigenvalues of a matrix with determinant $K<0$. If its trace has absolute value $h$, the larger absolute eigenvalue is $(h+\sqrt{h^2-4K})/2$. At transverse coordinate zero on a pulse let $d=s(1-s)$ and $D=d/(d+\xi)$ as there, with $0<\xi<.001$. Write $q=1/6$ or $1/2$ for the magnitude of the pulse weight. The longitudinal rate has magnitude $qD^2+O(\epsilon)$, the mixed rate has magnitude at most $.32D^3/.97+O(\epsilon)$, and $K=-64d^6$. The corrections are supported strictly inside one pulse, so division by the longitudinal rate there gives uniform small errors. Discarding the negative term or the nonnegative term in the Gauss quotient according to sign gives
$$
 |k+n|\le
   \max\left(q+\frac{(.32/.97)^2}{q},\
             \frac{64(1/4)^4(1/4+\xi)^2}{q}\right)+o(1)<.823 .
$$
Also $|K|\le1/64$, so the largest absolute principal curvature at the middle is less than $.843$ for sufficiently small $\epsilon$. By uniform continuity of the transverse solutions use a common scaled width with a bound of $.86$. The fixed-frame scaled graph Hessian bound of the four-pulse proof is then $.87$, still uniform. The same graph and affine-edge conclusions hold on the smaller window. We use spatial regularity through order three, obtained as in the area registration proof by the differentiated transport estimates, since the shape entries and their first derivatives vanish at pulse ends.

## 2. Following the actual wave

Use the travelling choice $H=2.9$, $\theta(y)=-T\sin(\pi y/(2H)+t)$ from the linked wave proof. Choose $\epsilon=2H/(N+2)$ and place the flat end seats at $y=\pm(H-\epsilon)$. With $j=0,\ldots,N$ let
$$
       \phi_j=\theta(-H+2Hj/N)+\epsilon b_j,\qquad
                      b_0=b_N=0,\quad |b_j|\le .0003 .
$$
The internal $b_j$ may be any continuous functions of time in that range. The actual turn rates $\omega_j=(\phi_{j+1}-\phi_j)/\epsilon$ have magnitudes at most $.318(1+2/N)+.0006<.32$ for all sufficiently large $N$. The assigned angles are within $O(\epsilon)$ of $\theta$ at the corresponding physical axial stations. By (1) of the four-pulse proof the first and last ends have exactly the wave's end frames, including translations, with one exact metric and a common positive width over the strip.

For clarity we detail the changed estimates for the rest of the joined-strip argument. In its coordinates (1) take starting angle $\theta(-H)$ and let $\Phi$ be the primitive of the cell rates $\omega_j g(S-j)$ with initial value zero and constant outer continuations. Then $|\Phi'|\le .32/.97$, and on each cell the angular graph in its fixed frame is still the scaled height plus $X(\Phi(S)-\Phi(j))+o(1)$ through the second derivative estimates. The auxiliary integral extension (4) there has leading fixed-frame Hessian norm at most $.5+.32/.97<.83$. The inner logarithmic cutoff between the true strip of Hessian bound $.87$ and this extension can be taken with bound $.92$ by choosing its logarithmic length large. It retains a positive transverse material width on the entire length. Its end sectors are flat.

For the outer join use the mollified signed distance to the actual wave boundary at scale $o(\epsilon^2)$. Its reach prior to smoothing is at least $1.01$. The upper axial line has exactly the tangent directions $e_y,Q_{\theta(y)}e_x$ because $x=0$ on the top depth $-b$ has zero axial pairing with the infinitesimal rotation. Each cell frame differs from those tangent directions by $O(\epsilon)$, using the uniform bound on $\theta'$. These facts give the same scaled height and derivative estimates $O(\rho^2)$ and $O(\rho)$ as in Section 3 of the joined-strip proof. Its outer logarithmic cutoff gives a uniform curvature bound below $.998$ for large $N$. The rigid passage out of each entrance is preserved because the sector $|X|<Y/10$ has outward axial normal ratio exceeding $.318$ times the physical transverse distance in the outer annulus, using $Y-1>.8Y$ there. The cap and mark routes satisfy the strict cone tests of the wave proof. Thus the entire strip and both rigid caps with **all** twelve marks can be retained as one connected disk with collars. The uniform $C^1$ graph convergence and strict curvature bound give the global normal-ball margin beyond radius one as in the joined-strip proof.

## 3. Restoring three geometric quantities

Let $(V_*,A_*,M_*)$ be the three constants of the travelling reference, with $M_*$ the integral of the sum of the outward principal curvatures. The corresponding three quantities on the smoothed joined spheres converge uniformly to them. In fact the normal tube yields the polynomial
$$
            V(d)=V(0)+A(0)d+\tfrac12 M(0)d^2+\tfrac{4\pi}3d^3
$$
on a common small offset range. The same polynomial holds for the reference by its parallel volume computation. As in the area registration proof, evaluate at three distinct small distances including zero. Uniform local graph convergence makes the enclosed volumes converge, by convergence of signed distances and vanishing volume of shrinking neighborhoods of the offset levels. Interpolating determines the three coefficients. This avoids any claim of second derivative convergence in the axial strip.

On a single end reserve three small open patches, separate from the strip, all the marks and the retained rigid routes. Their limiting types are

* a plane in the interior of the end rectangle,
* a cylinder on the lower edge at transverse coordinate zero with positive axial and downward components of the normal equal,
* a sphere on the lower corner with horizontal normal direction $(1,-1)/\sqrt2$ and axial to horizontal ratio two.

The last two are admissible uniformly since the absolute axial rotation pairing on the chosen cylinder is zero and on the sphere is bounded by $.318(a+B)/\sqrt2<1$. Choose the retained disk using thin neighborhoods of paths on the caps avoiding the three patches. This is possible by taking the passages to the end plane through the upper central arc and through the corner routes with increasing axial slope at the marks, then connecting on the plane along a tree avoiding the selected plane patch. In choosing that tree the reserved patches and the inner strip are disjoint with open margins. The actual local distance functions on the three reserved neighborhoods in their end frame are those of the same rounded rectangle by the strict normal cone inequalities. The smoothing therefore gives three motion-independent patches in that frame, tending in every smooth norm on smaller neighborhoods to the corresponding limits.

Take on each a smooth compactly supported nonnegative normal speed, normalized to integral one in the limit, using normal graph transport on these neighborhoods. For the three amplitudes of normal displacement the derivative of $(V,A,M)$ at zero on the limiting configuration has columns
$$
                 (1,0,0),\qquad (1,1/b,0),\qquad (1,2/b,2/b^2).
$$
Indeed the first variation of volume at offset $d$ for normal speed $v$ is the integral of $(1+d\kappa_1)(1+d\kappa_2)v$ over the original boundary, so comparison of coefficients gives the three entries. The derivative is invertible. The increment maps are determined only by the reserved patches and converge smoothly near zero by local smooth convergence. Use the fixed inverse limiting matrix as preconditioner. On a small fixed amplitude ball the preconditioned derivative differs from the identity by less than $1/2$ for all sufficiently large $N$. The corresponding contraction gives a uniform neighborhood of attainable triples and continuous local inverses. Correct the three discrepancies with amplitudes uniformly tending to zero. The resulting small $C^2$ changes on the three smooth neighborhoods preserve the curvature and tube margins and the exact disk. They are continuous in spatial $C^3$ for fixed $N$.

Taking sufficiently large fixed $N$ now gives position and mark errors less than $.0002$ at both ends relative to the reference wave. The diameter is less than $9.946$ initially. The marked displacement is greater than $3.020-.0004>.303D_0$, and the unmarked one exceeds $.0063-.0004>.0058$ at the same time. The open saddle pulses persist at every time.

## 4. One fixed area form and the full disk metric

Apply the last section of the [area registration proof](R940-a-single-material-area-form-and-total-curvature-through-a-twisting-sphere-with-a-whole-exact-strip.md) with just one closed retained disk. The regularity needed there holds by Section 1 here and the same flat collar continuations. The time-continuous registrations on a smooth sphere give positive $C^2$ area forms of identical total mass, identical on a slightly enlarged disk. Their differences have compact support in the connected open complementary disk and admit continuous choices of compactly supported primitives there by the coordinate-square construction of that proof. The area-correcting flow fixes the whole retained disk and gives a common area form globally, with continuous dependence in spatial $C^2$. It leaves all physical images and the three corrected invariants unchanged.

The resulting choice holds at one fixed set of geometric parameters and a fixed strip metric. No decrease of the metric discrepancy on the complementary disk by changing $N$ is claimed.
