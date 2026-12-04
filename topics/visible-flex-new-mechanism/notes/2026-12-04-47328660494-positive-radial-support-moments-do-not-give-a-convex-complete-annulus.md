# Positive radial support moments do not give a convex direct annulus

[Run 47328660494, job 145026318711](https://github.com/Rogerhu12/math-research-public/actions/runs/47328660494/job/145026318711) constructed four complete direct Cartesian position functions from one scalar homogeneous support each. All four failed the angular convexity, metric and normal-ball tests. Unlike the previous Hermite position functions, their sampled origin radii stayed near 1.21. This isolates a new failure of the proposed two-moment scalar interpolation: a positive meridional second derivative does not guarantee positivity of the full support Hessian.

## One function and its actual spatial derivatives

Write $\phi$ for physical Gauss longitude and $y=N_z/|N_h|$. With radius $\rho=.26$, the two hard contracted curves are $C_i=X_i-\rho N_i$. Put
$$
 b_i=e_r\cdot C_i+y_i C_{i,z},\quad Z_i=C_{i,z},\quad
 d=y_1-y_0,\quad x=(y-y_0)/d.
$$
The six boundary scalar functions were represented by 8,192-angle Fourier coefficients after inversion of the original Gauss longitudes. The lower source was the entire archived native ruled rim; the upper source was the genuine new analytic $S=.568036293251147,\alpha=.7289686567971111,h=.99,H=1.20$ core, evaluated at 8,192 new angular labels. No old shoulder evolution, clock fit or failed Cartesian Hermite world was repeated.

The normalized radial moment was
$$
 m=\frac{b_1-b_0-dZ_0}{d(Z_1-Z_0)}.
$$
Its sampled range was $[.03682047650690486,.9818696735076463]$. The gaps $d$ and $Z_1-Z_0$ were respectively in $[1.11698327,1.52157239]$ and $[.52610522,.60993837]$. Thus the two endpoint radial moments could be paid with positive densities, but the moment approaches an endpoint at some longitudes.

For degrees $k=56,112$, the trial density was a mixture of a constant and the two nonnegative endpoint Bernstein densities $(k+1)(1-x)^k,(k+1)x^k$. Its mass and first moment fixed $F,F_y$ at both rims. The four constant weights were $0,.00092069530,.00476275545,.01428826634$. The resulting same scalar $F$ gave
$$
 X=(F-yF_y)e_r+F_\phi\big|_y e_\phi+F_y e_z+
 \rho\,\frac{e_r+y e_z}{\sqrt{1+y^2}}.
$$
Every first and second spatial derivative came from this formula and the same scalar Taylor jets through total order three. There was no radial position interpolant and no separate correction of the three coordinates.

The material longitude used the two actual hard Gauss longitude maps with a cubic radial blend; physical length was 1.05. This fixes the angular registrations to the accuracy of their stored Fourier series. It does not restore the original radial tangents, second derivatives or open collars. That limitation was explicit in the run.

## Complete-field results

The two independent layouts had $51\times139$ and $79\times211$ sites. The linear convexity matrix is
$$
 \begin{pmatrix}F_{yy}&F_{y\phi}\\
 F_{y\phi}&F+F_{\phi\phi}-yF_y\end{pmatrix},
$$
where all $\phi$ derivatives in this matrix are at fixed $y$. Although $F_{yy}>0$, the other direction and mixed derivative give large negative eigenvalues.

| Degree / constant weight | Relative Gram error A / B | Least support-matrix eigenvalue A / B | Sampled maximum absolute curvature A / B |
|---|---|---|---|
| 56 / 0 | 1951.98 / 2398.72 | −93.6193 / −94.1758 | near-singular metric / 18587.43 |
| 56 / .0009206953 | 1951.71 / 2396.63 | −93.5733 / −94.1296 | 19660.40 / 12937.78 |
| 112 / .0047627554 | 2772.54 / 5206.37 | −95.6899 / −96.3602 | 11871.72 / 14423.13 |
| 112 / .0142882663 | 2747.08 / 5157.96 | −95.1755 / −95.8388 | 7918.10 / 23095.72 |

The first coarse layout had minimum normalized Gram eigenvalue $2.85\,10^{-11}$, below the curvature-report threshold. Other finite layouts also approached degeneracy. At some labels the actual oriented normal was the opposite of the prescribed Gauss normal. This is a geometric fold of these support parameterizations, not a certified immersion.

The largest reported origin radius was 1.213108. The two normal-ball defects at radius .25 were respectively
$$
 (.05824821,.06049885),\quad(.05823240,.06047205),\quad
 (.06034448,.06086164),\quad(.06029960,.06059744).
$$
The same 4,004-point clouds included each new whole annulus, true core samples, the original hard lower circle, poles and reflection; they did not include the retained shoulder interior.

On 97 independent original boundary labels the lower position error was $5.238\,10^{-6}$, normal error $2.383\,10^{-6}$ and angular tangent error $.00069745$. The upper position error was $1.763\,10^{-12}$, normal error about $10^{-15}$ and angular tangent error $5.62\,10^{-9}$. Lower radial tangent errors ranged from 64.79 to 127.04 and upper errors from 47.40 to 93.84. These are spatial seeds with measured boundary discrepancies, not exact hard joins.

A subsequent scalar-support construction has to enforce the full two-by-two positivity constraint. Alternatively an analytic log-sum-exp support of centers already has positive radius tensor; its complete position and derivatives must be evaluated directly rather than passed through the failed Cartesian Hermite-and-correction representation. Neither proposal supplies the missing common metric by itself.

## Registered objects and execution

The source is scripts/r938_build_the_new_supported_core_annulus_directly_from_one_homogeneous_scalar_support.py, Git blob **5bf720efe0dcece3c09087f08319158a1f546cdc**, SHA-256 **b4d0d8c2d092a23a2cfb49b041042cf04c44ded3e987bb1da8334fa6e9fb8890**. The config blob is fdde703460b1a539a20df8d94173c101d5da1715, SHA-256 a433bae0e4e61bc7ec97aafd72437b59f6c0f90f88e55706df9ac1a74d7d9773. The workflow blob is eb717f8cb60d492bb29dcaa05b194af1d718d525; main trigger 905f9bb675d0576495d2643044602cf63a3e3d91.

The input archives are 15833067791 for the complete native positional rim and the newly supported true core, and 15834020473 for the native ruling used in the independent hard-jet comparison. Their original full hashes remain in the config and the preceding notes.

Output artifact **15838865841** is **2,031,617 bytes**, SHA-256 **51f4b68a8bc5e8dbbee9971a4b5bd5a4ca121f739013b605d8dac1dbb5e6d2bb**. The four complete scalar definitions are:

| File | Bytes | SHA-256 |
|---|---:|---|
| direct-homogeneous-support-world-0.npz | 507269 | bbc852c850fb7293009a8c81d3b24d42cdea01a7f320c009b949dabedb736a58 |
| direct-homogeneous-support-world-1.npz | 507274 | 8e123e51b5ee317eddb71f3c33e3758e9e54c9101e5804f047a954dc051f94b8 |
| direct-homogeneous-support-world-2.npz | 507274 | 212378c8590d4fe3028700c8891814b25f5ec67d64ebc03c476c0d4486c05ec2 |
| direct-homogeneous-support-world-3.npz | 507274 | 3f978d34ee0ffeccc25487c45e7c18634d36ed350f28a5a2d6e3e08e49f8c405 |

The summary has 10,195 bytes, SHA-256 b3d3aab7ce6b4d7db2de5b2de4f8c415f506016c1cc1d876b8f9b25d5542c61e. Scientific time was 5,377,493,163 ns; outer time including imports was 5,920,275,030 ns.
