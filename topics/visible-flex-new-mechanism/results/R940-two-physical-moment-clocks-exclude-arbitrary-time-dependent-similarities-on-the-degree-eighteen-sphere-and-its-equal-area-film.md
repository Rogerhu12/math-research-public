# Two physical moment clocks exclude arbitrary time-dependent similarities

On the fixed original material sphere, allow any positive scale at each time of the [T18 position polynomial](R940-one-polynomial-thick-sphere-motion-with-the-whole-material-and-time-error-below-610-ppm.md), any rigid placements and any one bounded measurable positive metric. The whole-family relative error is **greater than 4.5175 ppm**. The scale choices need no time regularity. There is also a registration of the actual fixed-width, exactly equal-area T18 movie that retains its certified whole tube, upper metric bound and terminal witnesses and for which **every further positive time rescaling and every static metric require more than 4.50 ppm**.

## A scale-invariant Schläfli estimate

Let \(A\) be the area, \(M=\int H\,dA\) the integral of half the trace of the outward shape operator, and \(F=M/\sqrt A\). In the metric \(G\) let
\[
       T=(2H)I-S-(M/A)I .
\]
The first variations of \(M\) and \(A\) give \(F'=(4\sqrt A)^{-1}\int T:G'\,dA\), using the local \(G\)-orthonormal frame for the last contraction. The integrated trace of \(T\) is zero. Each principal curvature lies in \([-1/r,1/r]\) for a surface of reach at least \(r\). On the probability space of principal directions with half the normalized area on each principal value, the mean is \(\mu=M/A\). For \(x\in[-c,c]\), convexity bounds \(|x-\mu|\) by its chord through \(\pm c\). Averaging gives \(\mathbb E|x-\mu|\le c-\mu^2/c\). Since the two eigenvalues of \(T\) are the two principal curvatures in opposite order, less \(\mu\), it follows that
\[
 |F'|\le \frac{\sqrt A}{2r}\bigl(1-r^2 F^2/A\bigr)
            \inf_{a\in\mathbb R}\|G'-aG\|_{L^\infty,G}.
\]
This bound uses the actual shape operator and holds without a sign restriction on the Gaussian curvature.

## The fixed metric and all positive scales

Write \(e_0=.000610\) for the already certified relative error against the original \(W_0\). Suppose that another fixed \(W\) admits arbitrary \(\alpha_\theta>0\) with \((1-e)\alpha_\theta W\le G_\theta\le(1+e)\alpha_\theta W\). The original \(\theta\) parametrizes the physical time through \(t=(1-\cos\theta)/2\); the hypothesis holds on its whole even periodic extension. Let \(L(B)\) be the \(dA_W\)-average of \(\operatorname{tr}_W B/2\). Put \(u=L(G), u_*=L(W_0)>0\). Then \(|u-u_*|\le e_0u_*\), and \(|u'|\le36e_0u_*\) since \(G\) has trigonometric degree 36. Any candidate \(W\) under this hypothesis is comparable to \(W_0\) by the estimate at a single time.

In the Banach quotient of the essentially bounded material tensors by the **one-dimensional** space \(\mathbb RW\), the class \([G]\) has norm at most \(e\,u_*(1+e_0)/(1-e)\). Apply the scalar trigonometric Bernstein inequality to every unit-norm continuous linear functional on this quotient, then use Hahn–Banach. There is a real \(a\) with
\[
 \|G'-aW\|_{L^\infty,W}\le B u_*,
 \qquad B=36e(1+e_0)/(1-e).
\]
The distance to the line attains its infimum. Applying \(L\) gives \(|a|\le(36e_0+B)u_*\). Further, \(\|G/u-W\|_{L^\infty,W}\le 2e/(1-e)\). Subtracting \(aG/u\) and changing the operator norm yields
\[
 \inf_d\|G'-dG\|_{L^\infty,G}
 \le \frac{1+e}{(1-e)(1-e_0)}
       \left(B+(36e_0+B)\frac{2e}{1-e}\right).
\]
In particular this estimate differentiates only the actual degree-36 Gram field. A measurable fixed tensor and arbitrary scale choices are sufficient for all of its steps.

## Evaluation on two complete physical surfaces

At \(\theta_j=\pi j/108\) the directed physical enclosures are

| \(j\) | \(A_j\) | \(M_j\) |
|---|---|---|
| 34 | \(23.54888267\pm4.56\,10^{-9}\) | \(18.10710\pm1.98\,10^{-6}\) |
| 38 | \(23.54892084\pm6.43\,10^{-9}\) | \(18.10640\pm4.65\,10^{-6}\) |

These come from [the 18 complete T18 quadratures](R940-the-area-and-total-mean-curvature-on-649-physical-times-of-the-joint-cubic-sphere.md#eighteen-complete-directed-integrals-on-t18-exclude-every-registration-at-145671-ppm), run 48990536191, job 150683793898, artifact 16627327698. The independent [whole original radius is at least .29902](R940-the-area-and-total-mean-curvature-on-649-physical-times-of-the-joint-cubic-sphere.md#the-stronger-original-tube-is-certified-and-transfers-to-the-exactly-equal-area-movie). The old spectral estimate and \(A_{34}\) give \(A_\theta<23.58\) for the entire movie.

At \(e=4.5175\,10^{-6}\) the quotient estimate is below .000163030741. First omit the subtractive term in the Schläfli bound. On the interval \([\theta_{34},\theta_{38}]\) its width \(4\pi/108\) and the certified \(F_{38}\) already give \(F>3.730\). Reinserting that bound gives
\[
 \begin{split}
 |F_{34}-F_{38}|&\le .000145901246096
                       &&\text{under the similarity hypothesis},\\
 F_{34}-F_{38}&>.000145905817014
                       &&\text{on the two actual spheres}.
 \end{split}
\]
[The directed integer calculation](../scripts/r940_price_arbitrary_time_similarities_on_the_degree_eighteen_moving_sphere_from_two_directed_mean_curvature_integrals.mjs) evaluates the interval square roots, both derivative bounds and the strict final comparison at scale \(10^{-28}\).

## The physically changed equal-area film

Use the [exactly equal-area thick movie](R940-the-area-and-total-mean-curvature-on-649-physical-times-of-the-joint-cubic-sphere.md#a-complete-exactly-equal-area-thick-sphere-movie-from-one-sided-time-interpolation). It prepares the old mirror cylinders, inserts a genuine fixed half-width \(10^{-6}\) on the \(y\) mirror, then applies its exact time-dependent homothety. The cylindrical preparation can be chosen with induced metrics within \(1\pm10^{-8}\) of the original on the same labels, or arbitrarily closer as needed for the previously stated strict margins.

Here is an explicit choice in the material regularization which preserves the lower bound. The positive and negative *old open half-spheres* embed at fixed material locations in the enlarged abstract sphere, without dependence on time. Keep their prepared maps unchanged. All additional smoothing at the seams can be carried out inside the newly inserted strip. Near either seam continue the old prepared material parametrization from its cylindrical collar onto the inside of the added cylinder; in its planar arclength and axial coordinates it has the correct old jets. Switch to the natural cylinder registration inside the strip using a cutoff in \(\log s\) between \(m^2\) and \(m\), with \(m\) smaller than the fixed strip and cylinder widths. The first-derivative difference in the longitudinal column tends to zero, and the two transverse limiting columns are positive multiples of the same axis by reflection. The derivative of the cutoff times the positional difference is uniformly \(o(1)\), since that difference is \(O(s)\) and \(s|\chi'(s)|=O(1/|\log m|)\). The intervening derivatives are convex combinations up to \(o(1)\). The first-order metric upper and lower bounds retain their same arbitrarily small strict slack. This construction can be made symmetric, time-continuous in the spatial \(C^2\) topology, and onto the identical physical cylinder. An initial smoothing of the input can likewise be made arbitrarily \(C^1\)-close on the original labels.

Restrict any proposed new static tensor to the images of the two fixed material half-spheres and pull it back separately. This gives one bounded measurable tensor on the old sphere; its values on the single old mirror have no effect on the essential norm or on the integrals. The physical homothety already present in the exactly equal-area film is absorbed into the arbitrary positive scales. If the new error were at most \(4.50\) ppm, the old tensor window on both halves, after a single harmless recentering of the static tensor, would have relative error at most \((e+10^{-8})/(1+10^{-8}e)<4.5175\) ppm. This contradicts the two-clock test. Thus the registered equal-area film retains a scale-free obstruction even though all its actual areas agree. Its upper error \(<1220.002\) ppm, whole tube \(>.2990148\), terminal marked amplitude \(>.3002148D_0\) and unmarked discrepancy \(>1.86\,10^{-7}\) remain those of the same changed images. An independent time-dependent material reparametrization changes the tensor path used in the Bernstein argument.
