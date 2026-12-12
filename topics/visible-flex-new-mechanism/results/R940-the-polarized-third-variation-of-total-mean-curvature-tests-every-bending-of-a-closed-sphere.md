# The polarized third variation of total mean curvature tests every bending of a closed sphere

**Proved for smooth closed immersed spheres.** Write \(G_X=dX^\top dX\), \(L_X U=DG_X[U]\), \(B(U,V)=dU^\top dV+dV^\top dU\), and use the outward-positive convention \(b=dN\cdot dX\). Use the integral of the **sum** of the two signed principal curvatures for \(M\). Define the symmetric contravariant tensor density \(S_X=(\operatorname{tr}_G b\,G^{-1}-G^{-1}bG^{-1})dA\) and \(T_XZ=DS_X[Z]\). The pairing is tensor contraction integrated over the whole oriented material surface. The following statement separates one realizable time moment from all the tests for a second-order displacement.

## A symmetric cubic on the infinitesimal bending kernel

For three infinitesimal bendings \(U,V,W\), so \(L_XU=L_XV=L_XW=0\), one has the completely symmetric identity
\[
 D^3M(X)[U,V,W]=\langle T_XU,B(V,W)\rangle .
\]
Here the three directional derivatives are affine derivatives of the immersion functional, with the three chosen variation fields held fixed during differentiation. Indeed \(2DM(X)[U]=\langle S_X,L_XU\rangle\) by the [closed first-variation identity](R940-midpoint-stresses-constrain-every-doubling-and-force-large-inverses-on-smooth-isometric-motions.md). Differentiating twice and using \(L_XU=0\) yields
\[
 2D^3M[U,V,W]=\langle T_XV,B(U,W)\rangle+
                \langle T_XW,B(U,V)\rangle.
\]
Exchanging \(U,V\) and using symmetry of \(D^3M\) proves symmetry in the first two arguments of \((U,V,W)\mapsto\langle T_XU,B(V,W)\rangle\). Symmetry in the last two is immediate. This proves the formula including its normalization.

An infinitesimal bending \(U\) that extends to second order at *fixed* metric has an acceleration \(A\) with \(L_X A=-B(U,U)\). Every other infinitesimal bending \(Z\) yields a true stress: differentiating the first-variation identity once and interchanging \(A,Z\) gives \(\langle T_X Z,L_XA\rangle=\langle T_X A,L_XZ\rangle=0\). Hence the actual requirement is
\[
                 D^3M(X)[Z,U,U]=0\qquad\text{for every }Z\in\ker L_X .
\]
Equivalently, the differential at \(U\) of the cubic \(P(W)=D^3M(X)[W,W,W]\), restricted to the bending kernel, vanishes. Its value \(P(U)=0\) alone need not ensure vanishing of this entire differential. For two tangent directions in a regular two-parameter fixed-metric family, the same argument on the mixed acceleration gives \(D^3M[Z,U,V]=0\) for every bending \(Z\). This is a necessary compatibility condition; it alone asserts no existence of an acceleration or finite bend.

## Which smooth stresses occur on a sphere

For completeness, take any smooth symmetric contravariant density \(\tau=\widehat\tau\,dA\) annihilating all \(L_X A\). Testing tangential and normal \(A\) gives precisely \(\operatorname{div}\widehat\tau=0\) and \(b:\widehat\tau=0\). Let \(Q=(\operatorname{tr}_g\widehat\tau^\flat)g-\widehat\tau^\flat\), where both indices of \(\widehat\tau\) have been lowered. In dimension two the first equation is Codazzi for \(Q\), and the second becomes \(\operatorname{cof}_g(b):Q=0\) in an orthonormal frame. Rotate tangent vectors by \(+\pi/2\) using \(J\), with \(dX(Jv)=N\times dX(v)\). The ambient-vector-valued one-form
\[
                  \alpha(v)=dX\bigl(J Q(v,\cdot)^\sharp\bigr)
\]
is closed. In an oriented orthonormal frame the tangent component of \(d\alpha\) is the rotated Codazzi defect, and its normal component on the frame pair is \(\operatorname{cof}_g(b):Q\). Because \(H^1(S^2)=0\), take a single ambient rotation field \(d\Omega=\alpha\). The form \(\Omega\times dX\) is closed since \(\operatorname{tr}(JQ^\sharp)=0\). Integrating again gives \(dZ=\Omega\times dX\), so \(L_XZ=0\). The induced normal variation is \(\Omega\times N\) and
\[
 (D b_X[Z])_{ij}=(\partial_i\Omega\times N)\cdot X_j=Q_{ij}.
\]
At a bending the metric and area variations vanish, so differentiating \(S_X\) gives \(T_XZ=\tau\). The two integration constants represent exactly ambient rotations and translations. This derivation uses neither a sign condition on \(K\) nor division by a principal curvature. The same argument on a multiply connected material region must additionally pay the periods of each of the two one-forms. The assertion here identifies the **smooth** adjoint nullspace. It makes no claim that a distributional adjoint stress for a mixed-type problem is smooth, or that the linearized metric operator has closed range in a chosen norm.

## What a waist-supported scalar time moment buys

For a smooth exact path, \(S_t\) itself generally fails the single-position adjoint equation, since its contraction with \(b_t\) is \(2K_t\,dA_t\). The time derivative \(\partial_t S_t=T_{X_t}\dot X_t\) is a true stress. On a time interval, a construction prescribing \(\langle S_t,H\rangle=f(t)\) with one time-independent tensor \(H\) also prescribes the velocity-stress moment \(f'(t)\), by first taking a primitive of the desired right side. On a time circle an additional period condition appears. A tensor supported on an annulus uses only the geometry of that annulus in this pairing, so this scalar conclusion persists for any actual isometric extension agreeing there.

At a family of positions, if a new parameter allows the common metric to change to second order by \(k\), with first displacement \(U_t\), every smooth infinitesimal bending \(Z_t\) of every position requires
\[
        \langle T_{X_t}Z_t,k\rangle
        =\langle T_{X_t}Z_t,B(U_t,U_t)\rangle .
\]
When the common first metric variation is zero, the right side is the polarized cubic above. If the common first variation is nonzero, the displayed compatibility remains valid but \(U_t\) need not belong to the one-position bending kernel. To invert arbitrary data by the annular radial-radial control alone one must in particular rule out a nonzero additional stress whose radial-radial density vanishes throughout its support, or establish that the actual right sides annihilate such stresses. The same issue applies to linear combinations across material times. An unrestricted global right inverse also needs the requisite spatial estimates, time regularity and control of the nonlinear remainders on one closed movie. A single projected moment neither supplies a filling of the two caps nor proves these independent conditions.

Alexandrov proves first-order stationarity of the total mean curvature of a closed surface and gives the boundary integral when there is an edge. His separate second-order result assumes the first flex is tangent to a compatible family of nonrigid surfaces. Markov relates solutions of the formally varied Gauss–Codazzi–Ricci system to infinitesimal bendings of corresponding order. These hypotheses and conclusions distinguish the primary results from a global continuous inverse for arbitrary prescribed bending data. [Alexandrov, total mean curvature](https://arxiv.org/abs/0812.0053). [Alexandrov, first-order flexes tangent to the nonrigid locus](https://arxiv.org/abs/2109.03503). [Markov, higher-order bendings](https://doi.org/10.1070/SM1988v061n01ABEH003192).
