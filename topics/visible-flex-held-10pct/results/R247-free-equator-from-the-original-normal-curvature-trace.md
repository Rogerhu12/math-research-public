# R247. A free equator determined by the original normal curvature trace

Let $g=d\ell^2+r(\ell)^2du^2$, with $r(0)=1$ and $r'(0)=0$. Use the second-form components $L,M,N$ and the outward normal convention of R241. The two conditions
$$
 M(0,u)=0,\qquad \frac1{2\pi}\int_0^{2\pi}N(0,u)\,du=-1
$$
define a planar equatorial initial curve whenever $N(0,u)<0$ and the trace is even and $\pi$-periodic. The result applies to the entire angular circle. It determines the equatorial shape up to a rigid placement while leaving the intrinsic metric fixed.

## The curve and its full original connection

Write $n(u)=N(0,u)$ and $\phi(u)=-\int_0^u n(v)\,dv$. The angle increases strictly. Half-periodicity and the physical mean give $\phi(u+\pi)=\phi(u)+\pi$; evenness gives $\phi(-u)=-\phi(u)$ and hence $\phi(\pi/2)=\pi/2$. Set
$$
 x_0=\int_0^{\pi/2}\sin\phi(u)\,du,\qquad
 y_0=\int_0^{\pi/2}\cos\phi(u)\,du,\qquad
 \gamma(u)=(x_0,0,0)+\int_0^u(-\sin\phi,\cos\phi,0)\,dv .
$$
In the last integral the integrand is evaluated at $v$. The tangent reverses after one half-period, so the curve closes. Its four axial points are $(x_0,0),(0,y_0),(-x_0,0),(0,-y_0)$ in the equatorial plane. Its speed is one. To see strict convexity and embeddedness directly, fix a unit direction with argument $\psi$. Then $\partial_u(\gamma\cdot(\cos\psi,\sin\psi,0))=\sin(\psi-\phi(u))$. This projection has a unique maximum on the circle at the label with normal angle $\psi$. Each curve point is thus the unique point of contact with its own supporting line. The radius of curvature is $\rho=-1/n$, evaluated at the actual material label, and the perimeter is $2\pi$.

For the upward initial meridian $A_0=e_z$, tangent $T_0=\gamma_u$ and normal $\nu_0=T_0\times A_0=(\cos\phi,\sin\phi,0)$, one has $T_{0,u}=n\nu_0$ and $\nu_{0,u}=-nT_0$. Thus $R_0^\top R_{0,u}=\Theta(0,u)$ for $R_0=[A_0,T_0,\nu_0]$, with the unprojected physical trace $n$ at every label. This sets both initial triples of the signed Gram equations in R241 to zero. The full interior Codazzi residual and the true opposite seam still enter the development and its verification.

For the moving family using a physical quarter-turn at the equator, the two opposite material points at $u=0,\pi$ have distances $2x_0$ and $2y_0$ at the two endpoint times. Any rigid alignment with maximum pointwise discrepancy $d$ changes their chord length by at most $2d$. Consequently $\delta_{\rm mat}\ge |x_0-y_0|$ whenever these curves are included in the corresponding complete family. These integrals supply a new witness to be computed for the actual equator, together with the diameter bound for the new surface.

## Exact material mean in the frozen chart

At $\ell=0$ the computational azimuth $\xi$ has physical derivative
$$
 J(\xi)=\frac{du}{d\xi}=1+\sum_{j\ge1} q_j\cos(2j\xi),\qquad
 q_j=(1-(2j)^2)c^{\rm ref}_{2j}.
$$
The reference support $c^{\rm ref}$ in this formula specifies the chart. For $n(\xi)=n_0+\sum_{j=1}^K n_j\cos(2j\xi)$ the true mean is $n_0+\tfrac12\sum_{j=1}^K q_j n_j$, with absent reference modes zero. In particular one can define $n_0=-1-\frac12\sum q_j n_j$ exactly as a dyadic rational from the stored words. The physical normal angle in this chart is the primitive of $-nJ$: if $nJ=-1+\sum_{j\ge1}b_j\cos(2j\xi)$ then $\phi(\xi)=\xi-\sum b_j\sin(2j\xi)/(2j)$. Thus the quarter-chord integrals can be evaluated against $J\,d\xi$ without numerically inverting the angle map. The positivity conditions are $J>0$ and $\max n<0$ over the whole circle.

A finite mixed system may impose the $K$ left sine coefficients of $M$ as zero and the single physical mean row above, together with the $K$ nonconstant right cosine coefficients of $N$. This gives $2K+1$ boundary conditions for the original $2K+1$ radial unknowns. The $K$ right $M$ coefficients, the right $N$ mean, higher angular tails and the Cartesian seam remain to be evaluated. Counting the rows does not establish nonsingularity or existence of that mixed solution.

## Accounting for an inexact stored mean

For an actual finite field define $d=-1-\langle N(0,\cdot)\rangle_u$ exactly. One possible smooth extension of the correction is $N_d=N+d$ throughout the shoulder, keeping $M$ unchanged. It makes the true mean exact. Where $|N|\ge\nu>|d|$, Gauss elimination gives the exact changes
$$
 \Delta L=L_d-L=-\frac{d L}{N+d},\qquad
 \Delta f=-\partial_u\Delta L,\qquad
 \Delta k=-rr'\Delta L-(r'/r)d .
$$
In particular $|\Delta L|\le |d|\,|L|/(\nu-|d|)$ and
$|\partial_u\Delta L|\le |d|(|L_u|/(\nu-|d|)+|L||N_u|/(\nu-|d|)^2)$. The right $N$ mean changes by $d$ and its nonconstant coefficients do not change; $M$ is unchanged as a field. Any resulting change of the developed Cartesian edge and of the corrected equator must be evaluated on these actual fields. If the stored left $M$ row is not exactly zero, it remains an initial angular error unless the left field definition enforces it exactly and the resulting interior change is included. This proposition proves an equatorial construction and its exact boundary conditions. It supplies neither an endpoint residual bound for an uncomputed shoulder nor a closed-surface refinement result.

## An actual equator with a strictly certified material witness

On the signed common raw curve `31083c31ce5d0f63bd4a3fa375b7216db0debd19623b8eee5124c83ddc8e6db5`, the $K=16$ free-equator mixed problem converged from the original fixed-equator solution on 207 radial nodes. Its reported retained original residual was $2.23\times10^{-16}$ or smaller. Every left $M$ coefficient is exactly zero in the stored words. The 16 nonconstant $N$ coefficients and stored constant are in `parameters/keep-shared-shoulder/free-equator-3108-k16.json`. The normalized constant is the exact rational defined above. Its difference from the supplied constant is between $1.3747\times 10^{-16}$ and $1.3748\times 10^{-16}$.

For these actual words integer Fourier arithmetic gives
$$
  J>0.52031520056,\qquad -n>0.36389138217,\qquad
  \sup_{\xi}|\phi(\xi)-\xi|\le\sum_{j\ge1}|b_j|/(2j)<0.000055668068.
$$
The frozen reference curve has normal angle $\xi$ at the same physical label and signed quarter-chord difference $G_{\rm ref}=2\sum_{m\equiv2\bmod4}c^{\rm ref}_m$. The integrand $\sin\phi-\cos\phi$ is $\sqrt2$-Lipschitz and $\int_0^{\pi/2}J\,d\xi=\pi/2$. Consequently the **new** curve has
$$
 |(x_0-y_0)-G_{\rm ref}|\le \frac{\pi}{\sqrt2}\sup|\phi-\xi|<\frac94\sup|\phi-\xi|,
 \qquad 0.29958566641 < x_0-y_0 < 0.29983617273 .
$$
The bit-exact check `certify_free_equator.cjs` uses only integer products, finite convolution and outward integer ceilings. From the `scripts/resume_980f70e5` directory it takes the reference `parameters/keep-shared-shoulder/equator-support.json` and the new `free-equator-3108-k16.json` as its two input paths. The estimate certifies the exact normalized equator and gives a diameter-dependent material displacement witness for a family containing it. A complete coupled shoulder, cap, embedding, diameter and refinement return is a separate requirement.

With the same 3108 rim a separate $K=24$ free-equator return converged on 307 radial nodes to retained residual $2.16\,10^{-16}$. All left $M$ words are zero. For `free-equator-3108-k24.json` the integer check gives $-n>0.3638565233$, $-3.50\,10^{-17}<d<0$, $\sup|\phi-\xi|<0.000063763371$, and $0.29956745198<x_0-y_0<0.29985438716$. Each interval describes its own equator. On 1024 sampled azimuths the new free $K=24$ radial development gave relative Gram maximum about $7.11\,10^{-9}$; its outer $M,N$ discrepancies were $4.19\,10^{-5},7.82\,10^{-6}$. These three shoulder values are sampled.

To reproduce the mixed problem use `shared_raw_shoulder.cjs --equator free --warm-field fixed-3108.json` with `--order 24 --radial 300` (or 16 and 200), `--joint parameters/keep-shared-shoulder/joint-87e-order24-relinearization.json` and the four signed original inputs. The old field enters only as the Newton initial state. The free Cartesian development uses the new physical curve and its own frame from `free_equator_geometry.cjs`.
