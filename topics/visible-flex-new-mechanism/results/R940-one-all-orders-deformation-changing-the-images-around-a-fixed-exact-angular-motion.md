# A single all-orders deformation changing the images around a fixed exact angular motion

**Proved.** There are a fixed $e\ne0$, one background material sphere and a family of metrics $g_\delta$ and closed $C^2$ embeddings $F_t^\delta$ for $0\le t\le1$ and all sufficiently small real $\delta$ with the following properties:
$$
 \begin{aligned}
    D_0^\delta &<4.4,\qquad
        \operatorname{reach}(F_t^\delta)\ge .53,\\
    \delta_{\rm mat}(F_s^\delta,F_t^\delta)&>.52|e|\,|t-s|,\\
    \delta_{\rm E}(F_s^\delta,F_t^\delta)&\ge c |\delta|\,|t-s|
                               \quad (s\ne t),\\
    \sup_t\|(g_\delta)^{-1/2}
       ((F_t^\delta)^*g_{\rm Eucl}-g_\delta)(g_\delta)^{-1/2}\|_\infty
                 &\le C_N|\delta|^N\qquad(N=1,2,\ldots).
 \end{aligned}                                                          \tag{1}
$$
Here $c>0$ is fixed. The time dependence is continuous in spatial $C^2$. At $\delta=0$ the maps are an exact motion by material angular shifts of one nonrotational embedding. For $\delta\ne0$ the images are pairwise noncongruent. The metric differs from $g_0$ only in two reflected positive-curvature bands. There is one sequence of Taylor coefficients to **all** orders in $\delta$, and one smooth realization in that parameter satisfying every estimate in (1). The constants $C_N$ can grow without a stated bound. In particular the background, the leading image change and the phase interval do not depend on $N$.

This is a formal deformation to infinite order, with a realization having flat metric error at zero. For fixed nonzero $\delta$ the estimates do not imply convergence under refinement. The marked amplitude remains small. These limitations are essential.

## Fixed background and coordinates

Choose the [smooth profile activating every harmonic](./R940-all-strip-orders-and-all-even-stress-harmonics-at-one-fixed-nonzero-amplitude.md) and one sufficiently small fixed nonzero $e$ with a scalar root as there. Denote its exact immersion by $X$ and its metric by $g$. In what follows neither the material profile nor its two scalar parameters are changed. The new metric perturbations will act directly on the meridian-meridian entry on a compact subband of $I$ in that result and on its reflection.

Use $\phi$ modulo $\pi$ for the phase of the coefficients, with the material circle shift $T_\phi(\theta)=\theta+\phi$ of the actual $2\pi$ circle. We work in a frame in which $G_\phi^0=X$. The material metric in this frame will be
$$
                 \widehat g_\phi^\delta=g+
                     \sum_{j\ge1}\delta^j T_{-\phi}^*P_j,               \tag{2}
$$
with $P_j$ smooth static tensors of period $\pi$. This is a formal series until the last section. Use the **fixed** computational strip coordinates of the [exact Airy solution](./R940-an-exact-nonrotational-embedding-of-a-thick-rotational-sphere-and-a-continuous-material-motion.md). They are identical with the original material strip coordinates on the chosen support and at the polar boundary. Elsewhere (2) is just the fixed background metric expressed in that one chart, independent of phase. In particular we do not impose that the same computational characteristic chart normalize a new nonzero $\delta$ solution. Only the linearization at the fixed background is used.

Here are the shooting equations used for a formal solution. On the northern strip let $\mathcal L,\mathcal M$ be the angular and mixed covariant entries of the second form, with sign for the normal differential as in the Airy construction. Eliminate the last entry at every order by
$$
          \mathcal H=\frac{K_{\widehat g}\det\widehat g+\mathcal M^2}
                                  {\mathcal L}.
$$
The leading denominator is strictly positive. Impose both Codazzi equations, mixed entry zero at the waist and matching at the terminal circle with the full polar disk. The elliptic cap keeps the fixed metric there. At its boundary take the strip values in the coordinates of (6) of the [actual strip inverse](./R940-an-approximate-differential-inverse-for-the-actual-Airy-sphere-with-a-scalar-residual.md) to form the incoming disk Fourier coefficients. Apply the full nonlinear disk response at those data. Match the outgoing nonzero modes and the real mean. The remaining mean of the mixed entry is addressed below.

All calculations may be made in truncated real series rings of any length. In the disk the input sequence at order zero lies in a strict contraction ball. Taylor expansion of its analytic response at that sequence is legitimate at every fixed finite order. For nonsymmetric data use the two real components of the signed Fourier formulation of the [odd linear inverse](./R940-one-odd-stress-test-for-the-closed-Airy-sphere-including-the-full-polar-disk.md). To recall the nonlinear details, in the disk notation $Q=U+iV$ the pole term is $c+a e^{-2i\theta}$ with complex $a$ and $2c+d_0c^2=d_0|a|^2$. Its quotient is still constant at zero. The positive and negative frequency equations use the corresponding coefficients of the real quotient, with the two conjugate entries kept in the real system. Absolute convolution and the pole subtraction give the same small-ball convergence. In particular the mixed mean equation is $y(V_0)_y+2V_0=0$, with the only regular solution zero. The weighted mode estimate in the smooth-profile proof applies with any finite number of inputs differentiated, since the additional polynomial in the degree of the series is summable. Thus the known higher Taylor terms in the terminal conditions are legitimate smooth angular data with the regular polar tensor. There is no repeated solution of an inhomogeneous strain equation through a singular polar coordinate chart.

## The scalar left at each order

We use the [even inverse](./R940-a-certified-cubic-coefficient-removes-the-even-obstruction-on-the-exact-Airy-sphere.md) and the [odd inverse and mixed mean](./R940-one-odd-stress-test-for-the-closed-Airy-sphere-including-the-full-polar-disk.md). By even we mean invariance of the whole *tensor* under angular reflection, so the mixed entry has sine parity. By odd we mean anti-invariance. We detail exactly what is needed.

* In the even sector the free physical waist second-mode coefficient changes the auxiliary scalar by a nonzero slope. This persists for the small smooth change in the positive band by the last part of the even proof. Choose the neighborhood of the smooth-profile result within that range. Eliminate the auxiliary scalar, leaving no even obstruction.
* In the odd sector fix a zero second-mode normalization for the new unknown pair. There remains one auxiliary scalar $\lambda$ in the Codazzi equations. Its vanishing is sufficient for the geometric equations with the incoming mixed mean temporarily omitted from the terminal match. Here the omitted row means the mean mixed component of the strip at the interface with the disk, independent of the nonzero incoming data. The geometric linearization uses the fixed computational assignment, so there is no material-coordinate transport constraint. By the order-independent contraction estimate of the smooth-profile proof both sectors act on smooth data at all orders on this same sphere. The signs of the nonzero-mode Fourier bases do not affect that estimate. Mean and second-mode solves only use fixed low modes for the contraction and fixed-order scalar slopes for removing or normalizing the resonances.

For an added perturbation of the metric alone at the current order, write $\lambda(H)$ for this last linear scalar on odd tensors supported in the chosen positive bands with waist reflection. Its kernel is exactly that of the stress pairing
$$
               \ell(H)=\int \operatorname{cof}_g
                       (\mathcal L_{\partial_\theta} I\!I):H\,dA_g .     \tag{3}
$$
In fact vanishing of $\lambda$ permits solving the full differential, including mean recovery by the position period. Integrating gives a variation of the closed immersion; the divergence and contraction identities of the [all-harmonic proof](./R940-every-even-harmonic-of-the-rotational-bending-stress-on-one-closed-Airy-sphere.md) then give $\ell(H)=0$. For the global identity one may work on the two halves and integrate by parts with the common traces. The angular derivative of the second form has matching traces at the type and polar joins, and the missing polar circle has length tending to zero with bounded stress in regular frames. Conversely $\ell$ is a nonzero linear functional on this class by the all-harmonic result, and $\lambda$ is scalar. Inclusion of kernels therefore proves that
$$
                         \lambda(H)=c_* \ell(H)
$$
with one fixed nonzero constant. This use of a homogeneous linear metric variation does not require a formula for the obstruction contributed by known lower orders.

## One triangular recursion for the full phase circle

Take $P_1$ from the [uniform separation test](./R940-an-invisible-stress-moment-with-a-uniform-first-order-unmarked-displacement-test.md). Its two bumps kill the degree-two stress moment while leaving a nonzero tensor. At order one the odd scalar vanishes at **every** phase by (3). The even equations are solvable independently. Thus the first equation for the metric variation is actually attained, with the phase sign as in (2).

Inductively require covariance under simultaneous $\theta\mapsto-\theta,\ \phi\mapsto-\phi$. The computational version uses $z\mapsto-z$ since the fixed assignment respects reflection. Keep only even angular frequencies, i.e. impose period $\pi$ in the tensor entries. At order $j$ the phase spectrum of the tensor coefficients will consist of the even integers of absolute value at most $2j$. For clarity, there is no bound of this kind on the **spatial** angular spectrum.

Suppose the orders through $j-1$ have been solved, with the full match including the mean there. Set the new metric coefficient provisionally to zero and compute the coefficient at order $j$ of the strip equations and boundary defects from the known terms. All operations here have the same base point at every phase. At a fixed order the nonlinear expressions on lower coefficients are finite sums of multilinear expressions with the input orders adding to $j$. This includes the inverse metric, curvature, eliminated entry, the disk response and the coordinate conversions. Thus these known data have phase frequencies at most $2j$ and retain the simultaneous reflection. The operator acting on the new unknown second form is exactly the fixed geometric differential at the true background. An added $P_j$ enters this equation only through the same first derivative in the metric. In particular no metric perturbation of order $j$ multiplies any positive-order term of the shot at that order.

Apply the two linear solvers with the provisional known data. The odd scalar remaining is a real sine polynomial
$$
                      \lambda_j^0(\phi)=
                      \sum_{m=2,4,\ldots,2j} b_{jm}\sin(m\phi).
$$
Indeed the two parity problems split at the background, the even sector has no scalar left, and simultaneous reflection makes the odd forcing odd in phase. In particular no static obstruction at frequency zero has to be canceled by a derivative of a periodic quantity.

For each tested even $m>0$ choose once and for all a bump $b_m(v)$ in the fixed subband with nonzero moment against $L_m/R$, taking the notation of the all-harmonic proof. Reflect it to the other side. For
$$
       H_m=b_m(v)\cos(m\theta)\,dv^2
$$
the direct scalar response to $T_{-\phi}^*H_m$ is $d_m\sin(m\phi)$ with $d_m\ne0$. This follows by expanding the translated cosine, using (3) for the sine component and the nonzero moment. Set
$$
                      P_j=-\sum_{m=2,4,\ldots,2j}
                                     (b_{jm}/d_m)\,H_m\qquad(j\ge2).
$$
Superpose the corresponding linear responses, including the even solves. This kills the scalar identically as a function of phase and preserves the indicated degree bound. Each step uses finitely many **fixed nonzero** divisors. No uniform lower bound on that infinite sequence is used.

We recall why this procedure solves genuine position jets. With zero auxiliary scalar the Gauss and both Codazzi equations hold through order $j$. On the terminal circle the strip and polar data already agree through lower orders. At order $j$ the only possible second-form discrepancy with a tangential slot is a constant mixed entry. After alignment through lower orders, the first discrepancy of the angular frames has infinitesimal angular velocity $w$ satisfying $w_\theta=c X_\theta$ for a constant $c$ proportional to that entry, since the coordinate frame factors are constant along that latitude. Its integral is zero. Hence rotational holonomy through order $j$ agrees with that of the regular disk. Transport through the strip gives identity frame holonomy also on the waist to this order. The waist is a unit-speed intrinsic geodesic with mixed entry zero. Its conormal is constant, its tangent has full turn $2\pi$ through the current order, and the $\pi$-periodicity of normal curvature gives opposite tangents on opposite half-periods. This proves the position period at the waist. Consequently the strip position also closes at the terminal circle, by the compatible frame equations. There the difference of position derivatives is $w\times X_\theta$. Its integral forces
$$
                            c\oint X\times dX=0 .
$$
The vector area is nonzero by closeness to the rotational circle. Thus $c=0$. This is the order-by-order period argument of the odd inverse proof. It also shows why omitting the mixed mean during the linear solve adds no free shape parameter.

The two pieces now have the same full two-jet in the spatial variables through the specified series order after a rigid alignment. Reflecting across the waist gives the whole closed material sphere. In these operations one can integrate the frame equations directly over the truncated series ring: the discrepancies of the other coordinate equations satisfy homogeneous linear equations by compatibility, with zero initial values. The disk contraction supplies continuous tensors in regular charts at the pole at each order. Integration there gives spatial $C^2$ coefficients. Only first chart derivatives of the metric and the shape entries are needed for the resulting two derivatives of position. All required high derivatives for the next **shooting** step concern the strip and the angular disk response, supplied by the fixed smooth background and the order-independent inverse. No loss is charged to a finite upper limit on strip regularity.

Place the waist in a fixed horizontal plane, use the same initial unit tangent at $\theta=0$ and translate the center of the opposite pair of waist points to the origin. Fix the north conormal sign. These choices are compatible with the initial background and make the half turn and horizontal reflection the fixed ambient ones. Reflection at the starting meridian carries the shot of phase $\phi$ to the shot of phase $-\phi$ by the tensor covariance and this placement. In particular all the position coefficients have the symmetries required in the uniform separation test. They are smooth functions of phase in spatial $C^2$, by the order-by-order integrations. In the coordinate frame of (2) the construction has produced a single formal map
$$
                     X+\sum_{j\ge1}\delta^j U_j(\phi)
$$
satisfying the metric equation through every order with (2), with all coefficients independent of the final truncation. No step altered the background or the first-order choice.

## A single family with all the bounds

We give the summation explicitly to distinguish the assertion from a separate construction for each error exponent. Fix a smooth cutoff $\chi$ equal to one on $[-1/2,1/2]$, supported on $[-1,1]$. In both series replace the factor $\delta^j$ by
$$
                         \delta^j\chi(\delta/\epsilon_j)
$$
using the same $\epsilon_j>0$ for a given order. Use the unshifted metric coefficients $P_j$ in the material frame. Choose $\epsilon_j$ decreasing to zero, at most $2^{-j}$, so that the $j$th summands for both the position and the material metric, with up to $\lfloor j/2\rfloor$ derivatives in $\delta$ and up to $j$ in phase, have norm at most $2^{-j}$. Use spatial $C^2$ for position and $C^j$ for the metric changes in the supported charts. This is possible since the relevant differentiated factors are bounded by constants times $\epsilon_j^{j-\lfloor j/2\rfloor}$. For the shifted version of the metric include the same finite phase norms. The resulting $G_\phi^\delta$ and $g_\delta$ are smooth in the parameter with exactly the required Taylor coefficients, by uniform convergence of each fixed derivative tail. At each nonzero $\delta$ only finitely many terms are present. The metric stays positive for sufficiently small $|\delta|$.

The full error $(G_\phi^\delta)^*g_{\rm Eucl}-T_{-\phi}^*g_\delta$ has every Taylor coefficient zero in the spatial $C^1$ norm, uniformly over the phase circle. This follows by the product rule and the formal identities. Taylor's formula on one smaller fixed parameter interval proves the last estimate of (1) for **every** $N$ after composition with the angular shifts, using uniform nondegeneracy. Set
$$
                       F_t^\delta=G_{\pi t/2}^\delta\circ T_{\pi t/2}.
$$
The shifts are smooth in the fixed polar coordinates and act continuously on spatial $C^2$ maps. The remaining assertions of (1) follow from the [uniform separation proof](./R940-an-invisible-stress-moment-with-a-uniform-first-order-unmarked-displacement-test.md) because (2) of that proof has now been achieved and all its ambient and material symmetries hold for the sums. The leading unmarked lower bound is linear in the same parameter whose metric error vanishes to infinite order. In particular for every fixed $N>1$ the ratio of the maximum relative error to $\delta_{\rm E}(F_0^\delta,F_1^\delta)^N$ tends to zero as $\delta\to0$, by using order $N+1$.

For any selected finite Taylor order one can alternatively use the ordinary polynomials in $\delta$ through that order. The error estimate is then of the next order, while the first variation and all displacement conclusions are unchanged at sufficiently small parameter. Neither the cutoff sum nor these polynomial realizations show that a fixed nonzero member can be refined to a true isometry. The limiting exact angular motion at zero has constant image. An actual nonzero-parameter solution or a different construction, and the required macroscopic marked amplitude, remain to be found.
