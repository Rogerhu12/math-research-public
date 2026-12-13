# Two physical annuli must match their boundary harmonic clocks and area transport at one ppm

Take the freely changing physical annulus between the two hard disks of the [actual long Airy return](R940-a-true-initial-closed-metric-passes-all-hard-pair-distance-tests-with-over-eighty-percent-of-the-Airy-sphere.md). At any successful pose its conformal-cylinder length must differ from the actual initial one by less than **0.000004241**. In separately uniformized physical coordinates, the mean angular displacements at the two hard rims must agree to the same tolerance modulo a full turn. The combined root-mean-square size of the two nonconstant boundary displacements must be **less than 0.00000368 radians**. All three requirements share one quadratic budget. They allow both the shape and area density of the moving annulus to change. The estimates below also give a test for its interior area density using the same measured rim clocks.

## The two measured rim maps

Use oriented conformal coordinates on the two **physical** annuli, with the same designated lower end, giving the flat coordinate cylinders
\(C_i=[0,I_i]\times(\mathbb R/2\pi\mathbb Z)\) with metrics \(m_i(ds^2+d\theta^2)\). These coordinates can be obtained with the capacitary potential and its conjugate, scaling the conjugate period to \(2\pi\). Rotation of each angle origin remains free. Use the angles induced by the actual specified hard material correspondence on each boundary. Lift the two circle maps from \(C_0\) to \(C_1\) as
\[
   \theta\longmapsto\theta+a(\theta),\qquad
   \theta\longmapsto\theta+b(\theta)+2\pi k.
\]
One overall integral shift of the lift has been fixed. The integer \(k\) records the possible twist of the extension. Write \(a_n,b_n\) for Fourier coefficients, normalized by \(1/(2\pi)\), and set \(\Delta_k=b_0-a_0+2\pi k\). For \(u_n=|n|I_0\) define
\[
 {\cal E}_n=|n|\left[\coth u_n(|a_n|^2+|b_n|^2)
       -2\,\mathrm{csch}\,u_n\,\mathop{\rm Re}(\overline{a_n}b_n)\right].
\]
Every term is nonnegative. Any finite set of measured modes gives a necessary test. If both material metrics lie in \([(1-e)g,(1+e)g]\), some allowable \(k\) must satisfy
\[
 \boxed{\frac{(I_1-I_0)^2+\Delta_k^2}{I_0 I_1}
      +\frac1{I_1}\sum_{n\ne0}{\cal E}_n
      \ \le\ \frac{4e^2}{1-e^2}.}                                      \tag{1}
\]
Changing either cylinder's angular origin preserves this test. The inverse boundary correspondence gives a second test, using its own Fourier coefficients and the inverse of the same chosen extension class.

To prove (1), let \(F\) be the unknown actual material correspondence and \(K_*=(1+e)/(1-e)\). Its singular-value ratio in the flat charts is at most \(K_*\), by conformal invariance. Write unhalved flat Dirichlet energy as \(E\). The area formula gives \(E(F)\le2\pi I_1(K_*+K_*^{-1})\). Its minimum under the prescribed lifted boundary values is attained by \(H=(I_1s/I_0,\theta+w)\), with \(w\) the harmonic extension of \(a,b+2\pi k\). Its zeroth angular coefficient interpolates linearly. Each other coefficient solves \(w_n''=n^2w_n\) with the specified endpoints. Integration of \((w_n'\bar w_n)'\) gives exactly \({\cal E}_n\). The cross term with the identity angle has zero integral by periodicity. Thus
\[
 \frac{E(H)}{2\pi I_1}=2+\frac{(I_1-I_0)^2+\Delta_k^2}{I_0I_1}
                         +\frac{1}{I_1}\sum_{n\ne0}{\cal E}_n .
\]
For constant rim rotations \(H\) is an affine map of constant distortion, so the resulting bound is sharp for conformal distortion. This proof also applies to finite-energy traces with the corresponding weak interpretation. The separation-of-variables calculation is consistent with the annular Dirichlet-to-Neumann spectrum in [Fraser and Schoen](https://doi.org/10.1016/j.aim.2010.11.007).

## A computable interior test and a material registration

Let \(L_k\) denote the left side of (1) and \(B_k=4e^2/(1-e^2)-L_k\). With the same lift at both ends the energy identity, followed by the zero-boundary Poincaré inequality along each generator, gives
\[
 \int_{C_0}|D(F-H)|^2\le2\pi I_1B_k,\qquad
 \int_{C_0}|F-H|^2\le (I_0/\pi)^2\,2\pi I_1B_k.                       \tag{2}
\]
Use Euclidean differences in the lift for this formula. They bound target cylinder distance as well. Let \(\mu_i=m_i\,ds\,d\theta/A_i\) be the physical area probabilities, and \(M_0=\sup_{C_0}m_0/A_0\). For any real Lipschitz function \(\varphi\) on the flat target cylinder,
\[
 \left|\int\varphi\,d\mu_1-\int\varphi(H)\,d\mu_0\right|
 \le e\,\mathrm{osc}(\varphi)+
    \mathrm{Lip}(\varphi)\frac{I_0}{\pi}\sqrt{2\pi I_1M_0 B_k}.          \tag{3}
\]
Indeed the ratio \(F^*dA_1/dA_0\) lies between \(1/K_*\) and \(K_*\) by the full two physical length bounds. For a probability reweighted by \(w\in[l,u]\) and renormalized, its total variation distance from the original one is at most \((\sqrt u-\sqrt l)/(\sqrt u+\sqrt l)\). At mean \(m\), convex interpolation of \(|w-m|\) between the endpoints first gives \((m-l)(u-m)/(m(u-l))\); the maximum occurs at \(m=\sqrt{ul}\). This is exactly \(e\) here. The remaining term in (3) follows from (2) with Cauchy–Schwarz. Truncated nonnegative Fourier sums give a conservative larger \(B_k\).

For positive smooth boundary angular speeds, the angular derivative of \(\theta+w\) is harmonic with positive boundary values. The maximum principle makes it positive throughout. The displayed \(H\) is therefore an actual diffeomorphism carrying the specified two rim markings, continuously in a smooth family with chosen lifts. Its full physical matrix relative to the initial metric is explicitly \((m_1\circ H/m_0)(DH)^T DH\). One can use it for a sufficient common-metric estimate after checking its pointwise spectrum. Matching the prescribed transverse material jets on a hard-disk seam must also be checked for a global smooth registration.

For several poses choose for each hard rim compatible lifts of its map from one common marked boundary parameter into each true angular chart. Composing a target lift with the inverse source lift then fixes all pairwise boundary lifts. The integer in the comparison from \(i\) to \(j\) must be of the form \(k_j-k_i\). These simultaneous inequalities are stronger than independently minimizing over an unrelated integer on every edge. In a continuously parameterized movie the chosen boundary lifts can be followed continuously from the initial pose.

## Numerical scale for the actual two-disk return

For the long \(\beta=.37\) shell the [meridian integral](R940-opposite-quarter-turns-force-a-percent-scale-error-on-every-stationary-annulus-and-separate-the-actual-Airy-end-images.md) gives \(I_0<2.12\) with strict room. Also \(I_0>1.49\): in the original unrounded meridian the rim-to-rim length exceeds 5.57653 and the radius is at most \(2.72+1.01=3.73\). The relative rounding can be taken arbitrarily small. The actual initial hard preparations and their closed extension are arbitrarily close in the material \(C^1\) norm to this rotational reference, with the original two rim labels. The variational capacity of an annulus, equal to \(2\pi/I_0\), preserves both strict bounds under that perturbation.

Equation (1) first gives \(I_1/I_0\in[1/K_*,K_*]\). For \(e=10^{-6}\) it then gives \(|I_1-I_0|,|\Delta_k|<0.000004241\). Each \({\cal E}_n\) is at least \(|n|\tanh(|n|I_0/2)(|a_n|^2+|b_n|^2)\). Since \(\tanh(1.49/2)>.632\), Parseval bounds the combined \(L^2(d\theta/(2\pi))\) norm after independently subtracting the two means by \(\sqrt{4(2.120005)10^{-12}/(.632(1-10^{-12}))}<0.00000368\). Consequently, realizing the opposite physical quarter turns requires the moving annulus itself to change the two harmonic rim clocks by nearly the whole relative half turn. A prospective free return can be tested with its physical boundary data before choosing its interior material coordinates.
