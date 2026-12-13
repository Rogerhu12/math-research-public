# Shooting with a positive waist, a full negative belt and a polar disk

**Numerical evidence.** The [standalone Node script](../scripts/r940_shoot_a_positive_waist_and_two_changes_of_type_on_a_closed_C2_sphere.js) gives a two-sided boundary calculation on the upper half of a closed sphere. It uses the sign pattern from the [positive-waist reference](../results/R940-a-positive-waist-between-two-analytic-saddle-belts-with-a-large-favorable-second-order-coefficient.md) with different dimensions. A pair away from the waist gives about $.05458D$ marked displacement under angular translation, compared with $.03154D$ at the two waist axes. The fourth speed harmonic at the waist is positive. At fixed material metric and shooting parameters the sampled Gram error of a closed $C^2$ interpolant decreased from $1.82\cdot10^{-6}$ to $2.19\cdot10^{-7}$ to $4.04\cdot10^{-8}$.

The angular motion has fixed unmarked image. The amplitude is still small, and neither the exact solution at this input nor uniform estimates on metric error and thickness have been established. In particular the resonance and arithmetic tests on the other reference do not transfer to this new numerical profile.

## Reproduction

Run the script without options for the three diagnostics. Use `--fit` to repeat the coefficient fit or `--rows` to export the middle grid locally. As a module it supplies the same `model(mesh)` interface as the [closed interpolant](R940-a-closed-C2-interpolant-with-analytic-coordinate-derivatives-for-the-fifteen-percent-waist.md). Calling `model().at(s,theta,phase)` returns six triples
$$
                 X,\ X_s,\ X_\theta,\ X_{ss},\ X_{s\theta},\ X_{\theta\theta}
$$
in material coordinates, with the angle translated by the given phase. The angular motion for these tests uses $0\le\text{phase}\le\pi/2$. The angular shift is intrinsic to the comparison metric. On the interpolant its error can be tested by covering all material angles once.

## Fixed metric

On the upper half use $f''=Bf$, $f(0)=1$, $p=f'$, $p(0)=0$. The meridian arclength and the radius in $g=ds^2+R^2d\theta^2$ satisfy $ds/dx=A/f^2$, $R=1/f$, $A=\sqrt{1+p^2}$. Set
$$
   a=1.4,\qquad b=.7,\qquad m=32,\qquad L=1.32,\qquad
   h(k)=\frac L2\big[(1+k^2/b^2)^{1/m}-1\big],\qquad H=9h(a).
$$
Use the left constant $B=a^2$ up to $H-h(a)$, then
$$
           B=b^2\left[\left(2(x-H)/L-1\right)^m-1\right]
$$
until $H+L+h(q)$, then the right constant $B=q^2$ to the pole. The fitted $q=.9387254421710626$ and all shooting inputs are kept fixed for the interpolation tests. This profile is continuous at both transitions, with a derivative jump at each. The two simple zeros are at $H$ and $H+L$. At the first zero, $H$ is about $.30639232$ in the $x$ coordinate. On the last segment use the exact exponential solution for $f$ and the usual compactified polar coordinate.

Each finite $x$ interval on the grid is integrated by half-panel Runge–Kutta for $f,p$, using Simpson integration for arclength. On the left use a panel count divisible by nine, so the transition to the polynomial falls on a node. As in the previous interpolant, a separate fixed metric interpolation uses $R,R_s,R_{ss}$ at reference stations and fifth-degree Hermite polynomials in arc. The reference counts are 2304 on $[0,H]$, 4096 on the negative belt, 512 on the last positive ramp and 2048 on the ellipsoidal end. These give a half-length of about $2.37213272278$. Rescale the numerical arc to this interval at each resolution.

## Two elliptic boundary computations

Use the scalar fields $u,v$ in the [second-order calculation](../results/R940-the-quadratic-fourth-harmonic-of-the-planar-waist-and-the-complete-second-order-embedding-jet.md), equation (2). On either positive interval use fixed material angle. For angular frequency $j$ use cosine for $u$, sine for $v$. The two shape fields are integrated together, including the mean of $u$, by the linear propagation with nonlinear sources of the [mixed boundary calculation](R940-matching-the-positive-ramp-and-the-pole-as-one-boundary-problem-at-the-fifteen-percent-waist.md).

There are two differences at the positive waist.

1. The free input is the list of sign-reversed cosine coefficients $c_i=-u_{2i}(H)$ for $1\le i\le n$. In particular $c_1=-.24$ refers to the first curvature zero and is not the normal-angle speed coefficient on the waist. Work from $x=H$ to $0$ in the reversed coordinate $H-x$, negating both $v$ and $p$ for the calculation. The equations are invariant under these changes.
2. At the mirror waist use $v_j(0)=0$ and the zero mean $u_0(0)=0$. The first condition initializes the backward linear relation with $Z=Y=0$ at the waist, replacing the polar return. The second imposes the perimeter there. Recover all other values in this left region from the given $u_j(H)$ and these conditions. Restore the signs before moving to the negative belt.

For the left waist curve at fixed material angle,
$$
       \eta(\theta)=\theta+\sum_{i=1}^n\frac{u_{2i}(0)}{2i}\sin(2i\theta),
       \qquad X_\theta=(-\sin\eta,\cos\eta,0).
$$
Use the coordinate mirrors to select the integration constant. Integrate by four-point Gauss on four subpanels per angular interval. The frame is given by the tangent, upward meridian and exterior planar normal at angle $\eta$. Propagate it and the position to $x=H$ with fourth-order Lobatto panels. In this calculation the three shape entries are evaluated from $u,v$ separately at the left, middle and right points of every arc panel.

At $x=H$ the initial angular grid of the hyperbolic calculation is uniform in material angle. Its [transport variables](../results/R940-a-nonlinear-solution-from-the-flat-cone-through-the-parabolic-ramp-and-the-entire-ellipsoidal-pole.md) are initialized by
$$
       W=1/(1+A^2u),\qquad V=A^2vW,\qquad H_{\rm tr}=1/W .
$$
Here $H_{\rm tr}W$ is the derivative of material angle with respect to the initial angular grid coordinate. All three variables, the angular label, the position and the frame are propagated through the negative belt by the transport equations. At $H+L$ the new grid is frozen. Integrate Fourier coefficients in the material angle using the transported Jacobian. Use the last positive ramp and the full polar cap together as in the earlier mixed boundary calculation. The iteration relaxation is $.67$ on both positive ends.

Fit $c_2,\ldots,c_n,q$ to match the nonconstant sine modes of $v$ at the second zero, with the mean checked separately. The script uses damped Newton iterations with difference quotient step $10^{-6}$, increasing the number $n$ of nonconstant modes from 8 to 14 to 20. It includes the resulting 20 inputs for fixed evaluations. Input coefficients beyond that list are set to zero.

## Coordinate and frame tests

Use the previous closed interpolant including its polar position and derivative correction within one unit of arc of the pole. This correction is entirely within the frozen-angle region. The angular derivative check with integer Bernstein coefficients has minimum about $.7544$ on every mesh. The $C^2$ proof given there applies unchanged, with the extra fixed-angle part on the left. The Gram metric comparison uses the actual interpolated derivatives, testing four positions per arc panel and $N+1$ equally spaced material angles on a quadrant, excluding the final polar limit.

| $n$ | $N$ | Panels on left, negative, right, polar | Sampled Gram error | Absolute curvature peak | Radius ratio from peak |
|---:|---:|---:|---:|---:|---:|
| 20 | 44 | 45, 174, 10, 56 | $1.82\,10^{-6}$ | 2.314941 | .1176670 |
| 20 | 54 | 90, 334, 16, 76 | $2.19\,10^{-7}$ | 2.314941 | .1176651 |
| 24 | 68 | 144, 510, 28, 128 | $4.04\,10^{-8}$ | 2.314941 | .1176636 |

The raw frame tests before the polar correction give the following values. The trace error measures the discrepancies of $u,v/q$ on the sampled polar joins. The endpoint defect uses all twelve position and frame components. The mean mismatch uses the second curvature zero.

| $N$ | Trace error | Endpoint defect | Mean mismatch | Sampled diameter |
|---:|---:|---:|---:|---:|
| 44 | $8.53\,10^{-8}$ | $3.23\,10^{-7}$ | $2.64\,10^{-9}$ | 3.67130713 |
| 54 | $1.43\,10^{-8}$ | $1.51\,10^{-8}$ | $1.14\,10^{-10}$ | 3.67130745 |
| 68 | $8.65\,10^{-9}$ | $6.20\,10^{-9}$ | $1.63\,10^{-10}$ | 3.67130746 |

On the last grid the maximum nonconstant fitted residual increases from $6.90\,10^{-14}$ on the middle grid to $2.38\,10^{-9}$. The latter retains more harmonics. These finite truncations may already be limiting further improvement.

The computed first two speed harmonics with respect to the outward normal angle at the waist are $-.17373608$ and $.00214412$. Use $4/\pi$ times the integral of $\cos(2i\eta(\theta))$ in $\theta$ on the quadrant, with 4096 midpoint panels. The ratio of the second coefficient to the square of the first is about $.0710$. The two axial waist radii on the middle mesh are $1.05775465$ and $.94195969$.

On the middle interpolant the marks at $s\approx .72113620$ and angles $0,\pi/2$ have respective horizontal radii and heights
$$
                  (.84950728,.68617510),\qquad (.65252224,.64939474).
$$
The spacing of the two radius-height pairs is $.20038937$, greater than the waist difference $.11579496$. This parallel on the negative belt gives about $.05458$ of the sampled diameter by the [registration test](../results/R940-the-whole-shift-amplitude-between-two-diameters-on-each-material-parallel.md). The upper and lower diameter tests agree on the sampled parallels at each of the three resolutions. Subsampling cannot establish an upper bound on the continuum.

## An alternative to spherical radial projection for the reach check

For this waist the minimum sampled support $X\cdot N$ is about $.21667$, below the needed $.36714$. The horizontal analogue
$$
                         \frac{X_h\cdot N_h}{|N_h|^2}
$$
has minimum about $.63559$ on all three grids. Here $h$ takes the two horizontal components. A verified lower bound $>r$ off the poles, together with $|N_h|>0$ there, immersion and the curvature bound $\|dN\|<1/r$ in the induced metric, would suffice. This test assumes the two poles lie on the vertical axis, with outward normals vertically up and down, as in the interpolant.

Indeed for each signed layer $X+\xi N$, $|\xi|\le r$, the analogous horizontal numerator is positive and the normal remains $N$. Off the poles the pair of height and horizontal angle is a local diffeomorphism by that strict positivity. Height has no nonpolar critical point, so the extrema are exactly the poles and are distinct. Their order is fixed by continuity. The map off the poles is a proper covering of the open interval of heights times the angle circle. Its degree in absolute value is one, since any small loop around the upper pole has horizontal winding number one in absolute value by the local immersion with vertical normal at the pole. Thus every layer is embedded. At fixed angle and height the derivative of horizontal radius with respect to $\xi$ is $1/(N\cdot e_r)>0$, where $e_r$ is the horizontal unit direction at that angle. The height interval expands at both ends with increasing $\xi$. The layers are disjoint, which would prove the reach bound. The missing estimates include points arbitrarily near the poles where both horizontal vectors vanish.
