# All integral waist harmonics and the automatic first-mode return without a half turn

**Proved, conditional on the rotational reference as in the earlier theorem.** Use the hypotheses on the rotational reference and the arithmetic conditions of [the positive waist](./R940-genuine-thick-spheres-with-positive-physical-waist-and-a-separated-negative-belt.md). Use a meridian mirror and a planar geodesic waist. Drop the half turn hypothesis. In place of the single resonance, let $\mathcal R$ be the finite nonempty set of **all integers** $j\ge2$ with decaying solution
$$
 Y_j''=j^2 kY_j,\qquad Y_j(0)=1,\qquad Y_j'(0)=0 .
$$
Assume $2\in\mathcal R$. For any fixed real nonzero amplitudes $a_j$ on this set, the entire conclusion on the static sphere of [the simultaneous prescription theorem](./R940-prescribing-all-resonant-waist-harmonics-at-once-on-genuine-closed-spheres.md) holds with this enlarged set. In particular if it contains 2 and 3 their two first variations can be chosen independently, and the material half turn is not an ambient symmetry. The statement does not assert a particular reference has these two resonances. It gives no large amplitude estimate.

We give the disk, linear and nonlinear arguments for the extra first harmonic. The nonlinear argument is an exact vector equation for the periodic frame. It does not assume that a position already exists on the strip.

## Polar response

Use the small round disk instance of the [elliptical disk proof](./R940-a-small-elliptical-polar-disk-gives-the-required-return-for-any-fixed-positive-pole-tensor.md), with free polar value, including the change of the constant part under metric variation described in the positive-waist proof. Allow all integer modes there. The equation for $v_k$ in (2) of that proof is unchanged. The free boundary entries are **all** $d_k$ for $k\le-2$. Both $v_{-1}$ and $v_1$ are returned, together with $v_0$ and the positive modes above one. In the mirror sector the coefficients of $v$ are real, so the first harmonic has one more real terminal equation than the higher harmonics.

Here are the changes in the regularity proof. Use $\rho^{1/2}$ in place of $\rho$ in the denominator for $w=v-v^*$. Use the same integration from zero for $k\ge-2$, and the integration from one for every $k\le-3$. A source bounded by $C_k\rho^{1/2}$ now has integration bound $C_k/|k+5/2|$ in that weighted norm, and $\rho^{-k-2}$ satisfies the required decay for each free homogeneous term. This absorbs the same factor $2k+2$ uniformly, including $k=-3$. The geometric terms with their order two vanishing still satisfy the bounds. The product estimate after subtracting the Cartesian center, the update for $u$ and the analytic contraction therefore hold. All the angular derivative estimates hold with these weights, by the same rotation argument. The center gives a continuous Cartesian second form with remainder $O(\rho^{1/2})$. Development gives a regular $C^2$ position at the center. Indeed the flat frame connection on the punctured disk is bounded in Cartesian coordinates, so its holonomy around shrinking circles tends to the identity and is trivial by flatness and orthogonality. Frames extend continuously by bounded derivatives, and then with one derivative by the continuous equations. The closed position differential has zero period by the same shrinking-circle estimate and extends with one derivative.

The boundary derivative still has the signed-frequency multiplier plus compact form. In the proof of that assertion the difference-majorant estimates use just the bounded integration factors above, and now allow odd offsets. For a fixed finite chain around large frequency $m$, writing $\rho=e^{-y/m}$ changes the weight to $e^{-y/(2m)}$. The integration kernels have the same finite-chain limits as before, with exponential domination, since each frequency in the chain has magnitude $m+O(1)$. Truncation of the contraction and its coefficient offsets gives the same norm limit argument. The finitely many low modes have no effect on the multiplier. One can take as input a dummy first-mode entry, project it out before applying the disk and include its agreement with the actual disk output as the extra scalar row. Equivalently keep the usual splitting of strip traces into incoming and outgoing components and impose both terminal entries at one.

## The linear problem

On an unchanged positive interval between the last turn collar and the terminal polar disk introduce the usual forcings for the resonances, and in addition
$$
                 \lambda_1 S_1(x)\sin\theta,\qquad S_1\ge0,\quad S_1\not\equiv0
$$
in the physical equation for $v_x$, with $S_1$ smooth and compactly supported there. Use the same normalization for $v$ as in (2) of the positive-waist theorem. Give no first-harmonic waist amplitude condition.

For clarity, the [two-turn Fredholm proof](./R940-a-full-negative-belt-between-two-independent-positive-ends.md) carries over on the full angular period. The trigonometric denominator tests there approximate $4m\gamma/\pi$ by integers, and the integral quadratic polynomial applied to these fractions gives the very same excluded lattice with denominator $16$ for integer $m$. The two near-resonance families at a nonzero fixed offset $d$ require $d\gamma$ to be a multiple of $\pi/2$, still impossible. The zero-offset separation of the two families does not use parity. The transport divisor $2i\sin(2m\gamma)$ in [the material correction](./R940-a-single-shift-and-a-single-optical-row-between-two-simple-turns.md) has the same bound from below by $c/|m|$ using denominators $2|m|$. The convolution estimates and trigonometric smoothing work on the full integer lattice, and the extra disk row and forcing column preserve index zero. In the signed version use two extra rows with the two real first harmonic forcings. Taking the reflection-invariant sector leaves one pair.

In physical variables at the rotational reference the homogeneous bordered equation has
$$
             P_1'=Q_1,\qquad Q_1'=kP_1+\dot\lambda_1 S_1,\qquad Q_1(0)=0
$$
for the cosine and sine coefficients. Both entries vanish on the far tail. Indeed regularity gives $P_1=O(f^{-2})$ from $P=(\sqrt G f\,B_{\theta\theta}-1)/G$ linearized at fixed metric. Neither exponential at exponent $\pm q_e$ is allowed there. Pair the equation with the growing solution $f''=kf$, $f'(0)=0$. The two endpoint Wronskians vanish, so
$$
                     \dot\lambda_1\int f S_1=0 .
$$
Thus the forcing vanishes and $P_1=Q_1=0$ by final data. These are second forms, so translations and rotations are not homogeneous unknowns. At $j\ge2$ the decaying linear solution on the tail is regular in the new disk norm, since its Cartesian order is $j-2$, with the leading order at two a constant tensor. This recovers exactly the old kernel calculation for all other coefficients, with every resonance paired against its own forcing and normalized waist row.

The mean and the optical row are unchanged. Hence the analytic smoothed solve of the simultaneous prescription theorem applies. The finite extra rows are smooth terminal traces or disk returns with the estimates just proved. The extra column is a smooth fixed harmonic on a fixed interior support. The two-angle reconstruction and all derivative counts are unchanged. In particular the reference first variation has no first-frequency forcing. With the same controls $h_m$ satisfying $j\int Y_j^2h_m=\delta_{jm}$, the derivatives of $\lambda_j/e$ with respect to the controls at the origin for $j\in\mathcal R$ are $-a_j\delta_{jm}$ by the same Wronskians. Their independent choice follows from linear independence of the distinct squared decaying exponentials on a positive tail interval. At this point set precisely the forcings for $\mathcal R$ to zero by the implicit function theorem.

## Exact removal of the one remaining scalar

Write the resulting metric in the actual physical coordinates as
$$
             L^2 dx^2+R^2 d\theta^2,\qquad
             L=\sqrt G/f^2,\qquad R=1/f,\qquad G=1+f'^2 .
$$
These are the retuned functions. Write $B$ for the actual symmetric form and take the convention $dN$ for positive outward curvature. On a cylinder ending at a regular circle $x=b$ inside the solved polar region, use the skew matrices
$$
 A_x=\begin{pmatrix}
 0&0&B_{xx}/L\\0&0&B_{x\theta}/R\\-B_{xx}/L&-B_{x\theta}/R&0
 \end{pmatrix},
 \qquad
 A_\theta=\begin{pmatrix}
 0&-R'/L&B_{x\theta}/L\\ R'/L&0&B_{\theta\theta}/R\\
 -B_{x\theta}/L&-B_{\theta\theta}/R&0
 \end{pmatrix}.
$$
The three columns of a frame refer to unit meridian, unit parallel, and normal. Put $J=e_1e_3^\top-e_3e_1^\top$ in this column basis. The full curvature matrix is exactly
$$
 K=\partial_x A_\theta-\partial_\theta A_x+[A_x,A_\theta]
     =\lambda_1 f S_1\sin\theta\,J .
$$
In fact the $12$ entry is Gauss, the $23$ entry is the other Codazzi equation, and the $13$ entry is
$$
    (B_{x\theta}/L)_x-(B_{xx}/L)_\theta+(R'/R)B_{x\theta}/L
             = f v_x-(B_{xx}/L)_\theta .
$$
Here $v=fB_{x\theta}/\sqrt G$. The entire forced term lies where the material chart is fixed. No other residual survives.

Start with the periodic frame on the polar disk at $b$ and extend by $F_x=F A_x$ on each physical meridian. The result is a periodic orthogonal matrix. Its angular defect $Z=F_\theta-F A_\theta$ satisfies
$$
        Z(b)=0,\qquad Z_x=Z A_x-F K,\qquad
        Z(0)=\int_0^b F(x)K(x)F(x)^\top F(0)\,dx .
$$
Since $R'(0)=B_{x\theta}(0)=0$, one has $A_\theta(0)e_1=0$. Consequently the integral around the whole waist of $Z(0)e_1$ vanishes, being the integral of $\partial_\theta(F(0)e_1)$. Thus $\lambda_1$ times the following vector is exactly zero:
$$
 \int_0^{2\pi}\int_0^b f(x) S_1(x)\sin\theta\,
       F(x,\theta)J F(x,\theta)^\top F(0,\theta)e_1\,dx\,d\theta .
$$
At the reference choose the ordinary frame with upward waist conormal, outward radial waist normal and standard angular tangent. The unit parallel direction is constant along each meridian, so $F(x)J F(x)^\top$ is constant on that meridian and sends the waist conormal to the negative radial vector. The displayed integral is then $-\pi(0,1,0)^\top\int f S_1$, nonzero. Under small changes choose the developing frame at a single polar base point continuously. Continuous dependence for the frame ODE on the compact cylinder keeps the vector nonzero. This proves $\lambda_1=0$.

Now develop the exact forms on the simply connected disk with the pole included. Fix one physical polar position and the orthogonal frame there. These fix the global Euclidean freedoms, and all horizontal and vertical centers of the parallels are supplied by the development, with no prescribed horizontal axis. The waist conormal is constant, so reflection in its perpendicular waist plane gives the second pole as the reflection of the first. Every angular position period vanishes by closedness on the disk. The regularity, embedding and strict tube margins follow by the same reflection and openness arguments as in the positive-waist theorem. The prescribed second harmonic separates the pole eigenvalues. A nonzero prescribed odd harmonic at the waist prevents the material half turn from preserving the second form, hence prevents its realization by any Euclidean isometry of the embedded sphere.
