# Physical reconstruction from polar data and the two mirror closures

**Numerical evidence.** For the [polar transport equations](../results/R940-polar-orthogonal-frame-transport-with-exact-waist-jet-repair-and-a-global-metric-bound.md), even plausible bounds on the proposed shape operator need not give an accurate physical metric. The actual field was reconstructed by solving the frame and position equations around the whole circle. In particular the solver extends the proposed *coefficients* by parity, and integrates the positions independently. Reflecting fitted positions in a plane they fail to reach would conceal the problem.

## First solve

The [original computation](https://github.com/Rogerhu12/math-research-public/blob/cdca4bb81c80a9a238ffa6e5def39ff6826b8dd8/topics/visible-flex-new-mechanism/scripts/r940_two_shape_fields_a_common_metric_and_full_reconstruction_from_the_pole_to_the_actual_oval.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/cdca4bb81c80a9a238ffa6e5def39ff6826b8dd8/topics/visible-flex-new-mechanism/computations/20261211-two-shape-fields-and-orthogonal-transport-through-both-full-disks.json) in run 48757656824 used $J$ and the cubic time controls of $\log c,b$ with $a=(K+b^2)/c$, $K=-J''/J$. The prescribed pole was umbilic. The objective used both Codazzi residuals and two smooth principal curvature penalties on these *proposed fields*. Of 1550 unknowns the common profile coefficients are shared by all clocks. The directional cost derivative agreed to $1.42\,10^{-10}$ relative at the best of three centered steps. After 45 and 39 accepted moves the second stage stagnated at cost 9331.946694. The nine-clock independent maximum proposed focal ratio in the second stage was .964773 but at $t=0$ the independent pointwise Codazzi norm still reached 2.630413.

We integrated by RK4 from one common pole frame, rigidly aligned the frame at the first waist mark, applied the actual quintic collar correction for the whole position and two transverse derivatives, and differentiated the full positions spectrally in angle. The second stage on 480 meridian steps and 672 angular sites gave the following. The last column measures the signed vertical component of the increasing meridian velocity.

| clock | max relative Gram defect | max waist position correction | max radius | min vertical speed |
|---|---:|---:|---:|---:|
| 0 | 5.344672 | 1.207870 | 2.073717 | −.384964 |
| .5 | 5.395099 | 1.223871 | 2.078703 | −.387568 |
| 1 | 5.605421 | 1.274360 | 2.098825 | −.398546 |

The pole itself at the final clock is off the intended axis by .527514, with height 1.851022. The candidate fails by large margins. Archive 16507743720 SHA-256 0edc137a31e4aa476fd983823edf8a67071c91e27a9a40b931bc69eb0bd1e50e, members `frame-0.npz` and `frame-1.npz` SHA-256 965b30b3f383d8061d9b0e33f9bc17a66ccd995cf7a633a787265d5755e8207d and c3cdac89fbcccc822943ab44b144da05faec48eea4a5d4b972a7cead6a1da0d2.

## Additional equations and a different physical waist

Replace the physical sections by the [five intrinsic frequencies](../results/R940-a-five-mode-intrinsic-curvature-oval-for-the-two-mirror-reconstruction-has-both-large-material-signs.md). On each mirror $b=0$. Write $\theta_i(s)=\int_0^s a_i(r)\,dr$ and start at the waist with vertical meridian speed one and outward normal on the corresponding coordinate axis. The meridian equations give speed $(-\sin\theta_i,\cos\theta_i)$ in that vertical half-plane. For a nonwinding cap meeting the common pole with inward horizontal speed it is necessary that
$$
 \theta_i(L)=\pi/2,\qquad \int_0^L\sin\theta_i\,ds=p_i,\qquad
 \int_0^L(\cos\theta_1-\cos\theta_2)\,ds=0,
$$
where $(p_1,p_2)=(p,q)$ are the true axial radii of the new waist. Use a midpoint quadrature with $n=288$ cells, including the first half of the current cell in the cumulative angle. The transposed quadrature for a functional $\sum h W_i\delta\theta_i$ assigns to $\delta a_j$ the weight $h^2(\sum_{i>j}W_i+W_j/2)$. This adds five independent residual rows per training clock without using the repaired position to infer any meridian closure.
