# The true short-axis meridian needs a finite turn of the opposite sign after the reset

Use the fixed material and the actual noncircular outlet in [the complete reset estimate](R938-a-fixed-true-negative-oval-outlet-and-the-complete-reset-angular-window.md). Suppose this particular outlet extends to a \(C^2\) embedded upper cap with the two registered angular reflections realized by the vertical Euclidean mirror planes of the waist. Suppose the cap belongs to a surface of reach at least the initial \(D/10\). Then on its **short-axis** meridian, after the actual reset outlet and up to the common pole,
\[
 \int (-n)_+\,ds>.17,\qquad
 \int(1-\cos\theta+\sin\theta)_+\,ds>.43.                              \tag{1}
\]
Here \(s\) is physical meridian arclength, \(T=(\sin\theta,\cos\theta)\) in the outward horizontal and upward vertical directions, and \(n=\mathrm{II}(T,T)=-\theta'\) with the inward waist normal. In particular a continuation with positive-semidefinite second form throughout the remaining cone and positive branch cannot realize this cap. Positivity of the determinant alone at a flat cone does not imply that semidefinite continuation. The necessary inequalities (1) also apply if the shape passes through a plane point or varies sign on that cone.

## The two axes and their common endpoint

The terminal ellipse parallel has long and short semiaxes \(.24+c_e\) and \(.24+.035c_e\), with \(1.189<c_e<1.195\). On the actual inlet the proof of the reset estimate gives \(|T-e_z|<.0013\) up to \(s=t_*=.080001\). Its horizontal displacement is less than .00011 and the difference between the outlet heights at any two labels is less than .00021 (the sharper bound from \(1-T_z=|T-e_z|^2/2\) is available). Thus the two actual positive-axis distances from the common vertical line satisfy \(A>1.428,\ B<.283\), and the continuously chosen initial angular value on the short axis has \(|\theta(0)|<.0014\).

Both meridians have the same remaining intrinsic length \(S\), since the metric is \(dt^2+p^2du^2\). With \(.668<p_e<.670,\ .391<c_b<.392\), the true cone start/end relation in the original construction gives \(.232<p_a<.240\). Its length is \((p_e-p_a)/.92\). The exact complete length is
\[
 S=.96+(p_e-p_a)/.92+.004+.6\,[\arccos(.92)-.004/1.2].
\]
In particular \(1.64<S<1.70\), using \(.39<\arccos(.92)<.41\) (the alternating Taylor bounds for cosine at the two rational arguments suffice). The reference's own diameter satisfies \(D>2.2\). Halfway along its positive turn \(S_{105}(1/2)<.227,\ \int_0^{1/2}S_{105}<.024\), hence \(p>1-.96(.92)(.024)>.978\); the height exceeds \(.084+.48\sqrt{1-(.92\cdot.227)^2}>.55\). The opposite reflected waist-to-pole material point gives \(D>2\sqrt{.978^2+.55^2}>2.2\).

The pole is fixed by both reflections and lies on the common vertical line. Its tangent plane is horizontal: the two commuting reflections on its tangent plane have the two different perpendicular fixed meridian lines from the intrinsic regular polar chart. The invariant coordinate planes containing the vertical axis would make one of these two material reflections act trivially on that entire tangent plane. No earlier point of either positive-axis meridian is on the vertical line, since a material half-turn there would produce a distinct point of the embedded surface at the same Euclidean position. It follows that the unit tangent of the short meridian at the pole is horizontally inward, \(\theta(S)=-\pi/2\bmod 2\pi\). On the mirror meridian the mixed shape entry is zero. The meridian is an intrinsic geodesic; its Euclidean acceleration is \(nN\), giving \(\theta'=-n\), including points where \(n=0\). These statements use the specified spatial reflection symmetry of the cap. Symmetry of its waist data alone supplies no such conclusion.

Let \(H\) be the height of the pole minus the height of the short-axis outlet. The spatial endpoint bound for the **other** meridian gives
\[
 H\le .00021+\sqrt{S^2-A^2}
 <.00021+\sqrt{1.70^2-1.428^2}<.924 .
\]
The short-axis displacement is exactly \((-B,H)\). Therefore
\[
 \int_0^S (1-\cos\theta+\sin\theta)\,ds=S-H-B
 >1.64-.924-.283>.43 .
\]
This establishes the second assertion in (1) without a curvature sign assumption. The integrand is nonpositive on \([-\pi/2,0]\), and its angular Lipschitz constant is \(\sqrt2\). At least one angle on the meridian is at distance greater than \(.43/(1.70\sqrt2)>.178\) from that closed arc modulo \(2\pi\).

If \(\int(-n)_+\le.17\), the total angular increase is at most .17 and \(\theta(s)\le.1714\). The reach implies \(|\theta'|\le10/D<10/2.2\); hence the entire angular variation is below \(1.70(10/2.2)<7.73\). The possible endpoint representative \(-5\pi/2\) (or any smaller one) is excluded, and no representative above \(-\pi/2\) can be reached with the permitted angular increase. Thus \(\theta(S)=-\pi/2\) and \(\theta(s)\ge-\pi/2-.17\). The entire curve would lie within .1714 of the closed arc, a contradiction. This proves (1).

The quantitative bound prescribes a geometric requirement for changing the far material: a signed-curvature redesign can spend the required turning on a real negative-\(n\) region, and it must also meet the common true pole height and position. Any proposed changed reference must recompute \(S,D\) and the two outlet distances in the calculation above. A positive Gaussian region can carry negative \(n\) only on its negative-definite branch. A flat region can carry negative \(n\) at a negative-semidefinite point. A genuinely nonsymmetric full cap has to be treated with its own physical endpoint geometry. None of these conditions discards the proved embedded fixed negative outlet or the reset-test inequalities.