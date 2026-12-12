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


## The full uniform-norm dual at the stated spatial regularity

Let \(X\) be a \(C^2\) immersion of the closed oriented sphere. The three-variation identity above remains valid for \(C^2\) variation fields in \(\ker L_X\): the functional \(M\) is smooth on the open set of immersed \(C^2\) maps since it integrates a smooth expression in their two-jets. The unrestricted first-variation identity passes from smooth maps and variations by \(C^2\) approximation before its derivatives are taken.

A finite symmetric contravariant tensor **Radon measure** \(\tau\) annihilates \(L_X(C^2)\) if and only if its divergence vanishes in distributions and \(b:\tau=0\) as a measure. Indeed \(C^2\) world variations are dense among \(C^1\) world variations in the \(C^1\) norm, which suffices against a measure. Tangential and normal tests, using \(C^1\) coefficients of \(dX\) and \(N\), give the two assertions. The converse follows by the same decomposition. All smooth volume factors used to convert coordinate measures to densities can here be replaced by the positive \(C^1\) area factor of \(g\).

There is a geometric representation of *every* such measure. Define the measure \(Q\) by the same metric adjugate as above and form the measure-valued ambient one-form \(\alpha=dX\,JQ^\sharp\). Its distributional derivative vanishes. One way to verify this without multiplying general distributions is to test against a \(C^1\) function and apply the product rule once to the \(C^1\) frame coefficients. The tangential terms are the weak Codazzi equations for \(Q\), equivalent to the weak divergence equations for \(\tau\); the remaining normal term is the measure \(\operatorname{cof}_g(b):Q=b:\tau\) with the matching area convention. The distributional Poincaré lemma and \(H^1(S^2)=0\) give \(d\Omega=\alpha\). A distribution whose first derivatives are finite measures is locally a function of bounded variation up to an additive constant. Thus \(\Omega\in BV\), in particular \(\Omega\in L^2\) on the compact two-dimensional sphere. The vector one-form \(\Omega\times dX\) has \(BV\) coefficients; its distributional exterior derivative vanishes because \(\operatorname{tr}(JQ^\sharp)=0\) as a measure. Consequently there is a global \(Z\in W^{1,2}\) with \(dZ=\Omega\times dX\), and in every smooth chart its second derivatives are finite measures. The derivative of the normal defined by \(\delta N=\Omega\times N\) gives \(\delta b=Q\) as a measure: differentiating the product once produces the \(d\Omega\) term and cancels the remaining \(L^2\) terms exactly as in the smooth computation. In this weak sense \(T_XZ=\tau\), modulo an ambient infinitesimal rigid motion in the recovered \(Z\). Continuous density \(\tau\) gives continuous \(d\Omega\), hence \(\Omega\in C^1\) and \(Z\in C^2\). A general measure need not yield a classical \(C^2\) bending. Treating all adjoint pressures as smooth would miss this part of the uniform-norm dual.

## One time-independent metric and all time-distributed pressures

Fix a background material metric \(g_*\). Use the pointwise \(g_*\)-operator norm on the continuous symmetric tensors on \(I\times S^2\), with dual total variation given by the nuclear norm on matrix-valued measures. Suppose \(X_t\) varies continuously in spatial \(C^2\). The distance of any prescribed continuous tensor \(R(t,p)\) from the linear images
\[
 {\cal A}(V,H)(t,p)=L_{X_t} V_t(p)-H(p),\qquad
 V\in C(I;C^2),\quad H\in C^1(S^2;\operatorname{Sym}^2),
\]
is exactly
\[
 \sup_{\|\mu\|_*\le1}\ \langle\mu,R\rangle
\]
over measures of the following two kinds of compatibility *simultaneously*. Disintegrate \(\mu=d\nu(t)\,\tau_t(dp)\) with \(\nu\) the time marginal of its total variation. At \(\nu\)-almost every \(t\), \(\tau_t\) must be one of the single-position weak pressures just described. In addition its material marginal must vanish: \(\int_I\tau_t\,d\nu(t)=0\) as a tensor measure on \(S^2\). To see the first condition test against a scalar temporal function times each element of a countable dense set of spatial \(C^2\) variations. These tests separate time for \(\nu\)-almost every pose and density supplies all the others. The second condition follows by testing the static tensor against all smooth material tensors. The two conditions are sufficient by linearity and disintegration. The distance formula is now the Hahn–Banach quotient norm. It needs no closed range assumption. If the admissible position fields are clamped, symmetry-restricted or required to have a prescribed jet, their actual annihilator may be larger.

In particular, consider an actual closed extension for which **every** single-position measure pressure is a multiple of a continuous nonvanishing normalized family \(P_t\). If the pairings \(t\mapsto\langle P_t,H\rangle\) obtained from static tensors are dense in \(C(I)\), the material marginal condition kills every joint pressure measure: write it as \(P_t\,d\eta(t)\), and test against all continuous functions of time by density. The simultaneous linear image is then dense for the whole uniform norm. When the restricted \(P_t\) on the control band is its true velocity stress, prescribing \(\langle S_t,H\rangle\) for primitives of smooth time tests yields this temporal density. One must establish the one-dimensional **measure-pressure** hypothesis or handle its other directions on the actual closed extensions. Density gives neither an attained solve nor a bound on the correcting \(C^2\) displacement.

## A sufficient nonlinear criterion using bounded weak pressures

The size of the true position correction can be built into the same duality. For budgets \(a,b\ge0\), the uniform distance from \(R\) to \({\cal A}(V,H)\) with \(\|V\|_{C(I;C^2)}\le a,\ \|H\|_{C^1}\le b\) equals
\[
 \sup_{\|\mu\|_*\le1}
 \left\{\langle\mu,R\rangle-a\|L^*\mu\|_{(C(I;C^2))^*}
                     -b\|\pi_{S^2*}\mu\|_{(C^1)^*}\right\}.
\]
Here \(L^*\mu\) acts by \(\langle\mu,L_{X_t}V_t\rangle\). Use the support function of the convex image of the two balls and separate its closure from open norm balls about \(R\). This proof remains valid if one chooses a stronger static tensor norm or keeps the comparison fixed by putting \(b=0\). At finite budgets the supremum ranges over **all** measures, including approximate pressures which are not exact annihilators.

For example suppose at every actual successive state with residual \(R=g-G_X\) of size \(e\) the last supremum is at most \(\theta e\), with fixed \(0<\theta<1\), \(a=C e^\beta,\ \beta>1/2\), and \(b=C'e^\gamma,\ \gamma>0\). Choose actual fields in the budgets with an additional distance slack at most \((1-\theta)e/4\). Updating \(X\) by \(V\) and the static \(g\) by \(H\) leaves the exact additional tensor \(dV^\top dV\), of norm at most \(C_*a^2\). For sufficiently small initial \(e\) it is bounded by \((1-\theta)e/4\), yielding a geometric contraction with ratio \((1+\theta)/2\). Both series of updates are summable in their stated norms. Their limits give a continuous family of \(C^2\) immersions with one actual fixed \(C^1\) metric, provided the total correction stays within the initial immersion and positivity margins. Likewise strict embedding, reach and marked-motion margins must contain the total physical expenditure. The tails can then be estimated against the single limiting tensor at any prescribed accuracy. If a prescribed stronger regularity of the limiting metric is required, choose its update norm and summable bounds accordingly. The band moment right inverse by itself does not prove the displayed uniform inequality for all measures on the two caps and all times.
