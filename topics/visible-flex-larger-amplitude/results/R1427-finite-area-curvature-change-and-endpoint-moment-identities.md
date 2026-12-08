# R1427. Finite-area curvature change and moment identities forced by the exact flexible cap

Consider two endpoint embeddings F0,F1 of one oriented closed sphere with the same first form g, joined by a continuous path of C² isometric embeddings in the strong C² topology. S_i=dN_i in the tangent charts denotes the outward (convex-positive) Weingarten map, both expressed on the same material tangent plane. Write Δ=S1−S0, σ_i=(F_i−o_i)·N_i; the two fixed centers o_i may differ. Assume σ_i>0 on the whole sphere. We first derive a two-state identity independent of the intermediate surfaces. The path is used only to compare the signs of S_i on K>0.

For clarity all calculations are classical for smooth data. They hold as distributions for C² embeddings with a common g of class C¹: in a coordinate patch II_ij=−F_ij·N is continuous. Alternating its weak first derivatives cancels the third derivatives of F. This follows by smoothing F locally in C²; the induced connections and II converge uniformly and the classical Codazzi identities pass to distributions, including their continuous lower order products. The same mollification proves the Gauss equation distributionally in the metric, since the derivative part of curvature is linear in the first derivatives of the connection, with metric C¹ coefficients; the connection of the common g is C⁰ and the quadratic terms converge uniformly. Consequently the two continuous functions det S_i agree, representing the same intrinsic K. The above reasoning also applies on chart interiors of a global C² piecewise smooth surface with continuous second jets across its seams. Differentiating C⁰ tensors without this distributional interpretation would not suffice.

Codazzi gives div_g cof Δ=0 in the weak sense, since cof Δ=(tr Δ)I−Δ in dimension two. This identity pairs with the C¹ covector dw_i, w_i=|F_i−o_i|²/2, by smooth approximation in C¹ and partition of unity. Hence ∫cof Δ:Hess w_i dA_g=0 on the closed surface. Because Hess w_i=g−σ_i II_i and det(S0+Δ)=det S0, we have cof Δ:S0=−det Δ, cof Δ:S1=det Δ. Subtracting the two equations for the same trace term yields the exact finite identity

$
\int_M(\sigma_0+\sigma_1)\det\Delta\,dA_g=0.
$
The identity uses no time derivatives and agrees with the general mixed-determinant rigidity budget used elsewhere in the project.

The two individual equations, before subtraction, retain additional necessary information:
$$
 \int_M\operatorname{tr}\Delta\,dA_g
 =-\int_M\sigma_0\det\Delta\,dA_g
 =\int_M\sigma_1\det\Delta\,dA_g .
$$
This algebra is valid for arbitrary centers; positive support is needed for the signed area estimate below. Varying either center independently therefore gives the two vector identities
$$
 \int_M N_0\det\Delta\,dA_g=0,\qquad
 \int_M N_1\det\Delta\,dA_g=0 .
$$
Each vector is expressed in its endpoint's ambient Euclidean frame. Paying the scalar charge for one chosen pair of centers alone does not pay these vector equations or the individual trace equations. All are conditions on the entire same two embeddings.

At a material point where K>0, every shape along the path is definite. The continuous choice of outward normal makes its definite sign constant in time, including for a positive-curvature component that does not touch either cap. Two same-sign definite symmetric matrices of equal determinant have difference with nonpositive determinant (conjugate by the positive square root of one of them, taking a common sign first). At K≤0, if both norms are ≤C, order the eigenvalues as λ≤0≤μ and λ′≤0≤μ′, allowing zeros. For any relative eigenframe,
det Δ ≤ (λ−λ′)(μ−μ′) ≤ C².
Indeed tr(S0 S1) is maximized when the ordered eigenvectors align, by the two-dimensional cos²/sin² formula, and det Δ=2K−tr S0 tr S1+tr(S0 S1). At a common flat patch Δ=0. If K=0 and both endpoint shapes are positive semidefinite (or both negative semidefinite), det Δ≤0 also, since the two rank-one forms differ. Thus the available positive compensation comes from the set V={K≤0,det Δ>0}, not automatically from the entire nonpositive part. If σ may be negative outside the northern disk, or definite signs may be reversed between endpoints in the absence of a path, this restriction is not justified.

For the actual R1421 cap take the same registration throughout the material disk y≤13/30, K0=1, E0=diag(17/10,10/17), E1=E0⁻¹ and o0=o1=(0,0,−.37) in the respective original Euclidean cap frames. On this true disk Γ=4(1−y²)²(dx²+dy²), so the normalized Cartesian material basis is orthonormal and both shape matrices are those of R1421. With t=tan(q/2) in the positive quadrant, the four-quadrant integral for the negative charge is
 ∫₀^{13/30}∫₀¹ 32 y(1−y²)² (−det Δ)(σ0+σ1)/(1+t²) dt dy.
The stand-alone source flexible_cap_endpoint_charge.js uses dyadic integer interval arithmetic (64 fractional bits) and calls no optimizer or earlier artifact. Run node flexible_cap_endpoint_charge.js. The default 160 radial by 192 angular closed boxes give lower/upper numerators
87198109182277978236 and 99764403360961607112 over 2⁶⁴, hence the northern charge is strictly >4.7. All constants, normals, positions, and shape entries are computed from the fixed polynomial/radical cap on the entire disk. The construction permits arbitrary ambient poses at the endpoints by moving the respective centers with their cap frames.

It follows for any proposed common-g continuation satisfying the *whole-surface* bounds |F_i−o_i|≤.875, C≤1/.176 at the endpoints and σ_i>0, that
 area_g V > 4.7 (.176)²/1.75 > .08319.
For other size or curvature budgets use 4.7/[(sup σ0+sup σ1) C²] instead. Positive support, the specified metric, endpoint size and cap registration must be verified for each receiver. No equality of two endpoint Euclidean diameters, convexity of the closed surface, or time smoothness beyond continuity into C² is used. The independently constructed thick free-metric family can maintain the indicated Euclidean radii by its enclosing ball and a sufficiently small spatial perturbation, and positive support since the fixed cone contains this center in its interior. That physical family still has no established global common g. A negative ring of vanishing area is insufficient if the rest of a proposed common surface only has same-sign semidefinite forms on flat parts and K>0 elsewhere. A nonmirrored finite-area signed band, or a differently normalized budget giving sufficient actual mixed-determinant integral, is an explicit remaining design requirement.


## Root's complete independent execution

Root read the complete proof and `computations/reverse_6b811939/circle_front/flexible_cap_endpoint_charge.js`, and independently executed the original full64-bit160×192 closed-box budget without trimming a radial or angular region. The exact returned lower and upper integer numerators were87198109182277978236 and99764403360961607112 over2^64, with `passed:true`; these agree with the displayed strict lower charge>4.7. The standalone source is the entire reproduction input. Its complete numerical output is a compact certificate receipt, not a fitted parent array.

The whole endpoint support/radius/curvature hypotheses must be proved on any future proposed common-g receiver. [R1426](R1426-thick-closed-receivers-with-a-common-flexible-cap-and-signed-collar.md) proves a physical thick family with the required cap, but its free outer metric varies. Neither result supplies the missing common-metric connecting annulus.
