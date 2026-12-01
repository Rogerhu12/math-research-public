# Moving an entire marked inner hull and its terminal area with one Cartesian metric matrix

Let \(Y\) be the terminal embedding candidate, \(X\) the fixed initial surface, and \(P=A^TA>0\). The physical change sends the entire terminal body to \(AY+b\), with \(A=P^{1/2}\) one convenient proper choice. All parts of the calculation below use that same matrix. Interior-time frames can still be changed independently. The normal-ball and curvature inner supports for a positive-definite metric matrix already apply to this step. The additional rows below address the whole unpaired image directly.

## A convex lower bound for the transformed depth

Start with the positive closed triangle chain about a marked material source from [the moving-facets result](R938-a-finite-chain-of-moving-terminal-facets-measures-the-depth-of-a-true-surface-point.md). For one oriented triangle with marked representative \(p\) on its plane, unnormalized normal \(N\), and source representative \(s\), put \(a=N\cdot(p-s)>0\). In the transformed space its plane has normal \(A^{-T}N\). Its distance to \(As\) is exactly \(a/\sqrt{N^TP^{-1}N}\). The affine change is invertible and preserves the closed covering property. Thus, for a requested radius \(r\ge0\) the condition on every face of this fixed chain is the affine positive-semidefinite constraint
\[
 \begin{pmatrix}P&rN\\rN^T&a^2\end{pmatrix}\succeq0.
\]
This is exact for the centered ball and the intersection of these half-spaces. When the triangulated boundary is nonconvex it still supplies the centered ball in the convex hull.

Let the source and its partner vertices have certified Euclidean errors \(e_s,e_v\) with \(e_v\) the largest. Impose \(P\preceq M^2 I\) for a fixed \(M\). Use \(r+M(e_s+e_v)\) in the displayed block. The exact perturbed partners then contain the radius-\(r\) ball about the actual transformed source in their convex hull. Every input row can use rational data without computing a square root of a face norm. Multiply \(N\) by a common rational scale in both \(N\) and \(a\) as desired. In particular lattice normals must use physical coordinate units in \(a\). If the full initial depth is at most \(443/5000\), any \(r>443/5000\) supplies the unpaired separation \((r-443/5000)/2\), invariant under every rigid alignment and both parities.

For an actual material pair let \(d\) be its terminal chord vector and \(\ell_0\) its initial length. A requested registered endpoint amplitude \(m\) follows, on the contraction side \(\ell_0\ge2m\), from \(d^TPd\le(\ell_0-2m)^2\). The expansion side uses \(d^TPd\ge(\ell_0+2m)^2\). These alternatives are separately affine constraints on \(P\). In the contraction inequality a lower bound for \(\ell_0\) and an upper bound for the transformed length are required. The expansion uses the opposite directed bounds. If the full unchanged marked chord is desired, \(d^TPd=d^Td\) suffices. A proper rigid rotation sends \(Ad\) to \(d\), and a translation then fixes both actual endpoints. The geometric tests here are unchanged by that rigid placement. Small rounding errors in any applied Cartesian coefficients must be deducted or the actual points can be enclosed again.

## The area constraint on that same finite matrix

Write the two real surface tangents as rows of \(T\). Their Gram matrix is \(G(P)=TPT^T\). The area multiplier in a material coordinate chart is \(j(P)=\sqrt{\det G(P)}\). For \(g_{ij}=G_{ij}(P)\) and \(y\ge0\), the hypograph is the second-order cone
\[
 \|(2y,2g_{12},g_{11}-g_{22})\|_2\le g_{11}+g_{22}.
\]
Consequently the constraint \(\sum_i w_i j_i(P)\ge A_{\rm lo}\) for any positive cubature has an exact convex representation with one \(y_i\) per site and \(\sum_i w_i y_i\ge A_{\rm lo}\). The continuum integral \(A(P)\) is likewise concave by pointwise concavity and positive integration. For any positive \(P_0\), the upper constraint has an affine sufficient condition
\[
 A(P_0)+\tfrac12\int j(P_0)\operatorname{tr}\big[G(P_0)^{-1} T(P-P_0)T^T\big]\le A_{\rm hi}.
\]
Both formulas also hold for each finite positive cubature, with its own weights and reference area. The tangent plane is exact to first order at \(P_0\). At an area-deficient endpoint one can impose only the lower constraint, or use a strict positive upper tolerance and subsequently solve the actual scalar area equation about the retained chord. Setting both bounds equal to the same target while using this upper tangent forces equality in the concavity inequality at every positive-weight site. There \(G(P)\) must be proportional to \(G(P_0)\), as follows from equality in the arithmetic–geometric mean inequality for the two eigenvalues of \(G(P_0)^{-1/2}G(P)G(P_0)^{-1/2}\). Imposing that equality would narrow the physical search. Two numerical cubatures require independent integration error bounds to furnish a continuum area interval.

The full metric upper and lower comparisons of \(TPT^T\) against the fixed target are affine matrix inequalities. For old unit normal \(n\), set \(U(P,n)=(n^TP^{-1}n)^{-1/2}\). Its concavity follows from \(U(P,n)^2=\min_{n\cdot v=1}v^TPv\) and positive monotonicity and concavity of the square root. Its affine upper tangent at \(P_0\) is therefore sufficient in the ordered ball and principal curvature inequalities
\[
 2\tau|n\cdot d| U(P,n)\le d^TPd,\qquad
 \pm\tau\,\mathrm{II}\,U(P,n)\preceq G(P).
\]
For the second condition one can use the affine upper tangent in both inequalities: for every direction \(v\) the negative sign of the scalar \(\pm\mathrm{II}(v,v)\) is already harmless when \(G(P)\) is positive and the upper tangent is positive. Reverse the ordered pair and use its own normal. Each formula uses the old actual Euclidean body at which \(T,n,d,\mathrm{II}\) are taken. Any new independently varied Cartesian base requires fresh operands.

These convex constraints need no positive unpaired gap at the starting shape. A finite solution creates one when its actual material boxes and the rounding transfer verify the chain. The actual time extension, both full spatial grids, the initial diameter and material witness, and the curvature and contact conditions at intermediate times retain their separate verification requirements.
