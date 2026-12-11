# Move the physical pole quadratic and the common waist spectrum

The [script](../scripts/r940_release_both_pole_curvatures_and_all_gap_preserving_waist_modes_of_the_closed_horizontal_sphere.py) and [parameters](../computations/20261211-support-with-an-elliptic-pole-and-tied-moving-waist-spectrum.json) for run 48710705063 start from the [closed horizontal fit](./R940-a-closed-moving-horizontal-support-fit-with-a-common-polar-profile-and-inverse-labels.md) with input hash 39fa3db64e6923a699c7c89189abdddec3c77e899de8decce456f501a196bc0f. Vary the height, both polar support semiaxes, material meridional length, waist Gaussian curvature and eleven real waist coefficients in one coupled solve, as well as all free disk and chart fields. With polar parameters $P,Q$, the leading support is
$$
 \ell\sqrt{P^2\cos^2a+Q^2\sin^2a}\,(1-u).
$$
Its leading horizontal point has radius $\ell\sqrt{P^4\cos^2a+Q^4\sin^2a}/\sqrt{P^2\cos^2a+Q^2\sin^2a}$ times $1-u$ and polar angle $\arg(P^2\cos a+iQ^2\sin a)$. Insert those functions into the linear radial and zeroth angular material jets. This keeps the physical pole regular with two independently variable principal curvatures. Use one common $P,Q,H,L,K$ at all times.

Let $\rho=C+\sum_{j=1}^{11}r_j\cos(2ja)$. The first variable changes $C$ and the rest change $r_2,\ldots,r_{11}$. Determine the change of $r_1$ by $3\sum_{j\ {\rm odd},j>1}\Delta r_j/(1-4j^2)$, preserving the two-axis support difference .895 exactly. The original frequency-four/eight/twelve time perturbation is retained. These coefficients physically change the initial oval and its entire lift. Endpoint free fields are interpolated linearly.

| stage | max sampled relative error | max scaled focal | max scaled height-normal derivative | sampled initial radius |
|---|---:|---:|---:|---:|
|0|.032759|.943986|.997544|1.478338|
|1|.027772|.973147|.961226|1.479000|
|2|.028159|.965197|.964981|1.481527|

All sampled over five clocks and rounded up. Stage 2 reduced the focal peak with a worsening strain and radius. At stage 1 the controls are $H=1.471314134247488$, $P=1.3113480410080194$, $Q=1.2964710923489253$, $L=2.279787399727889$ and $K=-.4379176444802595$. The mean radius of curvature is $.9733309939338114$, with sampled range $[.31445510208,5.75043112144]$. These are changed physical candidates. The previous exact tube proof is not automatically a proof for them.

The initial Jacobian diagnostic for the full solve is $1.80\cdot10^{-6},6.50\cdot10^{-7},2.10\cdot10^{-5}$ in relative norm across the three stages. The small dense block for the global parameters uses centered differences of complete residuals. Near the pole cancellation in that calculation warrants replacing it with analytic differentiation before drawing conclusions about the stalled descent.

SHA-256 of `elliptic-j.npz` in order:

- 9cffa09b0e655353d069e76ab2a8038dd60a4bfc789448ef6d888eafe3e858d3
- 0a658292217c18a0843949a83e72b7215477c1ea3ffd05b716c56663bc7831b3
- e09e1919cd6d22327069e272f8b80bbbcf7116e6a465a57b225f5aa7b929541e
