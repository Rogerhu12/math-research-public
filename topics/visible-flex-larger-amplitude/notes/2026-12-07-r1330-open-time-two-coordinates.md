# The open-time R1330 shoulder in physical and material angle coordinates

The R1330 central waist and both protected caps are fixed spatial inputs. On the intervening shoulder let $v$ be the material latitude, $p$ the material angular label and $q=p+h$ the angle supplied to the physical world. The interval is $-H\le h\le H$, $H=\pi/4$. All spatial derivatives below are in $(v,q)$ after the genuine inverse chart has been applied. At a fixed time they are also the derivatives in $(v,p)$ of the pulled-back surface, evaluated at $q=p+h$. No Jacobian of the physical-to-material map can be discarded before taking this step.

## The exact material metric of the first time band

In the first open-time model the physical world has the form
$$
 X_h(v,q)=X+A+(\cos 2h-1)B+\sin 2h\,C
         =Y+Ue^{2ih}+\overline U e^{-2ih},
 \qquad Y=X+A-B,\quad U=(B-iC)/2 .
$$
All fields on the right depend on $(v,q)$. For either spatial index $i$, subscripts denote partial derivatives. Using the complex **bilinear** extension of the Euclidean dot product, the five coefficient tensors $H^k$ of the physical Gram matrix are
$$
 H^0_{ij}=Y_i\cdot Y_j+U_i\cdot\overline U_j+\overline U_i\cdot U_j,\qquad
 H^1_{ij}=Y_i\cdot U_j+U_i\cdot Y_j,\qquad H^2_{ij}=U_i\cdot U_j,
 \qquad H^{-k}=\overline{H^k}.
$$
For a row $ij$ let $a_{m,k}(v)$ be the Fourier coefficient at $m$ in $q$ of $H^k_{ij}(v,q)$. The coefficient at $m$ in the **material** angle $p$ of the actual Gram is
$$
             \sum_{k=-2}^2 a_{m,k}(v)e^{i(m+2k)h}.
$$
Therefore exact independence of $h$ on any open subinterval is equivalent to $a_{m,k}=0$ whenever $m+2k\ne0$. Indeed, a finite collection of distinct exponentials, including the constant when needed, is linearly independent on any open interval. This argument is applied after the angular Fourier integral for each $m$ and requires no assumed band limit on the spatial world or the proposed common metric. Once the equations hold, the entire material metric is $g_m=a_{m,-m/2}$ for $m=0,\pm2,\pm4$, with all other coefficients zero. The same coefficient equations give exact metric equality at every time in this finite trigonometric ansatz. The geometric conditions in the open-time problem are still tested on the specified interval.

Use a joint reflection $X_{-h}(v,-q)=JX_h(v,q)$ for an ambient orthogonal reflection $J$ (a constant translation has no effect on derivatives). With $\sigma_v=1$ and $\sigma_q=-1$, one gets $a_{m,k}=\sigma_i\sigma_j\overline{a_{m,k}}$. Reality also gives $a_{-m,-k}=\overline{a_{m,k}}$. Hence the two diagonal rows allow the constant, $\cos(2p)$ and $\cos(4p)$; the mixed row allows $\sin(2p)$ and $\sin(4p)$. By contrast, if a reflection in the *same physical angle* were imposed separately at every $h$, the common shoulder metric would admit material reflections $p\mapsto-p-2h$ for a continuum of $h$. Their products are rotations by every sufficiently small angle. That stronger hypothesis forces an angularly independent metric. The physical half-turn $q\mapsto q+\pi$ alone commutes with angular translation.

## Least squares on the actual interval

Use uniform angular integration in $p$ and normalized uniform time integration on $[-H,H]$. Define $\operatorname{sinc} x=\sin(x)/x$ with value one at zero. For one latitude, one material frequency and one tensor component, put
$$
 T_{k\ell}=\operatorname{sinc}(2(k-\ell)H),\qquad
 b_k=\operatorname{sinc}((m+2k)H).
$$
For the coefficient vector $a$ above the minimizing freely chosen $g_m$ and the mean squared residual after eliminating it are
$$
 g_m^{\rm LS}=\sum_k b_k a_{m,k},\qquad
           a^*(T-bb^T)a .
$$
These identities follow by integrating the material coefficient and expanding the square. $T-bb^T$ is positive semidefinite. Its nullspace is the single resonant coordinate when $-m/2$ occurs in the allowed time band, and zero otherwise. A full-period projection keeping only the resonant coordinate has this same exact zero set. Its numerical norm can differ substantially from the open-interval norm. A radial row weight can be included directly. Weights coupling spatial Fourier modes, time-dependent weights, a reduced metric spline space and nonuniform quadrature need their respective weighted least-squares operators. Neither least-squares value alone bounds the pointwise relative operator error.

For higher time order $X_h=\sum_{|k|\le K}U_k(v,q)e^{2ikh}$ the Gram coefficients have $|k|\le 2K$ and use the corresponding bilinear convolution. Its exact material metric can support $|m|\le4K$ with $m$ even. At fixed physical $(v,q)$ the substitution $x=\tan h\in[-1,1]$ gives $\cos(2h)=(1-x^2)/(1+x^2)$ and $\sin(2h)=2x/(1+x^2)$. In the pure finite trigonometric model, a finite angular target and the true three Gram components become polynomials in $x$ after multiplication by a known positive power of $1+x^2$. This gives one route to the separate all-time supremum check.

## Enlarging the open-time world

A physical time spline by itself does not supply an unrestricted angular metric. If the world at fixed $(v,q)$ is polynomial in $h$ on a common nonempty time subinterval, its Gram is also polynomial there. At exact equality the $m$-th physical angular Fourier coefficient equals $g_m(v)e^{-imh}$. A nonconstant exponential cannot equal a polynomial on an interval. Thus all $m\ne0$ vanish. The statement applies to this pure physical-coordinate trial space.

One expanded spatial ansatz keeps both original arguments:
$$
 X_h(v,q)=X_{\rm base}(v,q)+
  \sum_k e^{2ikh}V_k(v,q)+
  \sum_j w_j(h)U_j(v,q-h).
$$
The latter fields use the actual material angle $p=q-h$. A material harmonic $m$ contributes a factor $e^{imq}e^{-imh}$ before multiplication by its time amplitude. Arbitrary material spatial frequencies no longer lie in one common finite physical time band. A nonperiodic time envelope can independently control the two open ends. Keep the spatial corrections and their two-jets zero on the required shoulder-to-waist and shoulder-to-cap joins. To retain the joint reflection, pair each time parity with the corresponding angular and ambient parity of the field. The full induced metric includes every cross product between the two kinds of spatial field. This changes the approximation space; it supplies no automatic common metric or geometric bound.

An alternative during free design is to eliminate the entire target through $G_h(v,p)=G_0(v,p)$ on the true material chart, taking $h=0$ as the midpoint. This has the same exact solutions as the existence of a common material tensor. If this choice is used for final refinement, save one fixed midpoint word and use its full material Gram for every later iteration. The initial diameter in the problem is still that of the first displayed phase.

The periodic material-frequency rule and the finite-clock shoulder construction are recorded in [the finite-clock note](2026-12-07-finite-clock-and-protected-double-spindle.md). The present calculation specializes it to the proposed open R1330 movie, computes the interval least-squares operator, and identifies the distinction between the two spatial arguments. The [R1330 result](../results/R1330-an-opposite-transverse-roll-with-a-certified-thick-one-ppm-collar.md) gives the original geometric input. Its old full-body certificates apply to that specified word. Any modified shoulder requires its own all-time checks.

The complete physical Jacobian, target projection, fixed-join continuation and exact protected-part budget are documented in [the full metric projection note](2026-12-07-r1330-full-metric-projection.md).
