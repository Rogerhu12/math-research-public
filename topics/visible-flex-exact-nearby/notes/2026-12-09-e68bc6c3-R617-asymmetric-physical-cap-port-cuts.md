# The finite matching matrix with independently retained southern and northern cap ports

At the explicit R607 field, the complete phase-bordered, type-fixed comparison on the forced shooting domain admits a finite reduction with **186984 real scalar unknowns**. Its eliminated exterior has a verified inverse of norm below **18.608963** in the R617 compensated, halfweighted coordinates. The finite unknowns are 88677 southern slow coefficients, 49152 southern fast coefficients, 49152 northern slow coefficients and the three original scalar controls. The reduction includes the actual mean, both turns and polar disks, all negative-band propagation and the three scalar tests. The theorem specifies the entries of the finite matrix and the reconstruction from its solution. Its finite inverse and the nonlinear correction are open.

The proof uses the [full R617 return](../results/R617-the-infinite-frobenius-return-at-the-explicit-rotation-lock.md), the [two canonical physical trace changes](../results/R619-a-phase-bordered-material-inverse-coupled-to-the-canonical-optical-exterior.md), the [three ordinary bands](2026-12-08-e68bc6c3-R617-jost-and-three-ordinary-bands.md) and the [wide physical rectangles](2026-12-09-e68bc6c3-R617-wide-physical-jost-rectangles.md). The latter gave 83642 remaining magnitudes for one exterior. Keeping both complementary traces independently on each such magnitude gives \(3(83642)+3=250929\) scalar coordinates. The improved count comes from reconstructing most fast and northern slow components directly from the two genuine graphs.

## Inward canonical pairs and the finite rows

Use the real even threefold sector. An angular magnitude \(j\) labels one real parity coordinate, with \(j=0\) included. Products and causal propagations still use the complete Fourier space required by the original equations. Write \(D_j=\max(1,|j|)\). Use the two inward canonical Wronskian coordinates \(c_1,c_2\) of R619 at their respective true turns. In particular \(c_2\) contains the subtraction \(\psi'a_0\sigma Y\) from the inward physical conormal. Let
\[
 C_e=I+D^{-1/2}B_eD^{-1/2},\qquad
 B_e=D^{1/2}R_{*,e}^{-1/2}(R_e-R_{*,e})R_{*,e}^{-1/2}D^{1/2}.
\]
Then \(c_2=C_e c_1\) is exactly the homogeneous southern or northern cap equation with its own inward orientation. With prescribed forcing and controls add \(d_e\) to that equation. The cap includes the positive wing, outer physical cut and its full regular polar solution. Let \(T=(T_{ij})_{i,j=1,2}\) map the southern canonical pair to the northern canonical pair through the full negative interval. Its change of inward convention at the far endpoint is part of \(T\). With forcing, add the two-component retarded readout \(f\). All tests of \(C_N\) use its true adjoint.

Let \(P\) denote a three-band R617 exterior, \(Q=I-P\), \(n=\dim Q\). All \(|j|<L\) belong to \(Q\). Choose two independent integers \(a_S,a_N\le L\), put \(A_e=\mathbf1_{|j|\ge a_e}\), \(F_e=I-A_e\); thus \(A_eP=P\). The independent input is the full southern slow coefficient \(x=x_h+q\), \(x_h\in P,\ q\in Q\), with \(z\in F_S,\ b\in F_N\), and \(\lambda=(16\delta\eta,\delta\kappa,\delta\xi)\). In this unweighted display \(x_h\) is the canonical incident height; apply the R518 incident weight when using its \(\ell^2(P)\) coordinates. For a prescribed source, the three lifts \(d_S,d_N,f\) depend affinely on \(\lambda\). Carry the shifted conormal for volume forcing in the time derivative slot, the positive Dirichlet source solutions, the two physical cut loads and the original parameter variations exactly as in [R615](../results/R615-complete-trace-coordinates-and-the-inhomogeneous-material-comparison.md). There are also their direct contributions to either gauge and to the physical phase in cycles.

For every input compute
\[
 \begin{split}
 p_S&=A_S(C_Sx+d_S)+z,& (y,p)&=T(x,p_S)+f,\\
 \widetilde y&=A_N y+b,& r&=p-C_N\widetilde y-d_N,\\
 j_S&=z-F_S(C_Sx+d_S),&j_N&=b-F_N y.                     \tag{1}
 \end{split}
\]
The southern positive solution has incident height \(x\); the northern positive solution has incident height \(\widetilde y\). Write \(o\in\mathbb R^3\) for the two original gauges and the phase at these three pieces, evaluated with their own original traces, control terms and source terms. On a trial with nonzero jumps the linear observations can equivalently be extended by the three piecewise evaluations used in the R619 weak construction. The canonical Green correction at a height jump is the finite multiplier functional in R619 and is restored upon imposing \(j_N=0\); the actual continuous observation is identical on the matching domain. Original gauges at the material cuts and the material amplitude probe are retained. At zero rows \(j_S,j_N\), (1) supplies the full southern positive conormal and exactly the arrived northern height. Then \(r=0\) supplies the complete northern conormal. Conversely any original solution gives one such input by taking \(z=F_Sp_S,\ b=F_Ny\). Both statements hold on the one-sided shooting graph domain or its graph completion in R615. If one also keeps a conjugacy unknown, its fixed-target zero-mean equation has its own reconstruction and regularity requirement.

Here are explicit matrix actions for assembling the Schur complement. With homogeneous forcing and controls, define
\[
 H=T_{11}+T_{12}A_SC_S,\quad
 K=T_{21}+T_{22}A_SC_S,\quad
 B_x=K-C_N A_N H,\quad B_z=T_{22}-C_N A_N T_{12}.
\]
The four columns below take \(x_h,q,z,b\) in their indicated coordinate spaces; the last column is the full three-control lift, obtained by setting that vector to each of its unit vectors in (1).
\[
\begin{array}{c|rrrr|c}
 & x_h&q&z&b&\lambda\\ \hline
 P r&P B_xP&P B_xQ&P B_z F_S&-PC_NF_N&P r_\lambda\\
 Q r&Q B_xP&Q B_xQ&Q B_z F_S&-QC_NF_N&Q r_\lambda\\
 j_S&-F_SC_SP&-F_SC_SQ&I&0&-F_S d_{S,\lambda}\\
 j_N&-F_NHP&-F_NHQ&-F_NT_{12}F_S&I&-F_Ny_\lambda\\
 o&o_P&o_Q&o_z&o_b&o_\lambda .
\end{array}                                                   \tag{2}
\]
For example \(y_\lambda=T_{12} A_S d_{S,\lambda}+f_{1,\lambda}\), \(r_\lambda=T_{22}A_S d_{S,\lambda}+f_{2,\lambda}-C_N A_N y_\lambda-d_{N,\lambda}\). In the observation row use actual fields produced by each column and differentiate the explicit physical \(\lambda\)-dependence. In the affine right side compute the same table at zero unknowns with only the external source, subtract that output from the prescribed targets, and include all three observations.

Put the original R518 exterior incident and testing halfweights, constant normalization and the pointed R548 left fractional normalization on the first row/column as in the original three-band proof. The left operation on the first row also acts on its finite columns and its affine load. Other finite row scalings can be chosen invertibly. In these coordinates call the first block \(M\), and partition the resulting complete array as \(\bigl(\begin{smallmatrix}M&B\\ C&D_f\end{smallmatrix}\bigr)\). Its actual finite matrix, effective load and exterior reconstruction are
\[
 \mathcal S=D_f-CM^{-1}B,\qquad
 \mathcal S (q,z,b,\lambda)=g_f-CM^{-1}g_h,\qquad
 x_{h,\rm norm}=M^{-1}\bigl(g_h-B(q,z,b,\lambda)\bigr).       \tag{3}
\]
These are operations with the full retarded operator; there is no time discretization in (1)–(3). In the adjoint, reverse the propagation and transpose all observation and control lifts, including the gauge point load. A matvec implementation can compute the first term of (3) and \(Bv\) in one pass through (1), solve the compensated exterior equation, then apply \(C\) by a second pass. A verified inverse of this finite operator, together with the forcing estimates appropriate to the required norms, is the outstanding calculation. The previously certified meridional and two-wave inverses apply on their specified subspaces.

## The altered cap products in the exterior proof

For zero finite coordinates, (1) launches \(x_h,P\)-supported, with fast trace \(A_SC_S P x_h\). Its arrived height entering the northern graph is \(A_Ny\). Both \(A_e\) contain the entire exterior and are angular-diagonal. Therefore the bare full-wave return and the free terms with just one cap have the same exterior bounds as before. Indeed the free reference connection is angular-diagonal, hence commutes with \(A_e\), and \(A_eP=P\); the reference graph is the identity. The change in the error estimates consists precisely of terms with a cap and a non-diagonal wave insertion, and the term with two caps. The matrix products retain *all* \(|j|\ge a_e\) on the corresponding cap-wave interface, including intermediate orders in \(Q\). No angular projection is inserted at internal negative times or inside the construction of a positive graph.

Index exterior rectangles by \(i\) on northern tests, \(j\) on southern inputs. For any two bare-wave cutoff rectangles \(I,J\) put
\[
 R(I,J)={2\over3}(1.000003)
 [\min(u_I,u_J)+\min(v_I w_J,v_J w_I)],\qquad
 V(I,J)=6000+3R(I,J).                                         \tag{4}
\]
Here \((u,v,w)\) are the three all-return edge estimates from the original signed-action proof. On the original first band and both additional cutoffs we use the shell integrals and the minimum of the three certified leakage bounds in the wide-rectangle proof. All further exterior cutoffs use the original edges. Formula (4) applies at the independent cap cutoffs as a **bare wave** bound; no exterior arithmetic separation or cap bound is required there. The internal low-edge parameters are 5000 for 49152 and 8000 for 65536. At the first exterior band they are given in the table below.

Use the following upward prices from the actual [R616 full cap tables](../results/R616-complete-physical-caps-at-the-explicit-rotation-lock.md). In the last two columns the outer test/input is in the exceptional band beginning at \(2^{48}\); nesting permits the \(2^{42}\) mixed estimates.

| \(a\) | South all | North all | South exceptional | North exceptional |
|---:|---:|---:|---:|---:|
|49152|17.780|32.569|.111099|.653126|
|65536|12.929|23.234|.099147|.562095|

Thus \(e_N(i,a_N)\) bounds \(\|\Pi_i B_N A_N\|\), \(e_S(a_S,j)\) bounds \(\|A_S B_S\Pi_j\|\), and the same constants apply to the appropriate adjoints. Write \(V(a_N,j),V(i,a_S),V(a_N,a_S)\) for (4) on those rectangles. The following replaces the two product prices in the R584/R617 row:
\[
\begin{split}
 p_{ij}={}&.817\left[
 {e_N(i,a_N)V(a_N,j)\over a_N}
 +{e_S(a_S,j)V(i,a_S)\over a_S}\right]\\
 &+e_N(i,a_N)e_S(a_S,j)\left[
 {1\over\max(a_S,a_N)}+
 {V(a_N,a_S)\over a_Na_S}\right].                            \tag{5}
\end{split}
\]
For the two single-cap terms the adjacent pair of interior halfweight inverses gives \(D^{-1}A_e\), of norm at most \(1/a_e\); .817 is the same R584 single-end coefficient for either term. For the two-cap term with free propagation the reference multiplier commutes with both projections and the common indices start at \(\max(a_S,a_N)\). With non-diagonal propagation retain both \(D^{-1}A_e\) factors and (4) between them. Formula (5) pays both single-cap terms even on diagonal rectangles. It is valid separately on input/output rectangles and does not identify the two orientations of their later exceptional feedback.

The other actual coefficients in the R617 proof retain their original scope. In particular the leading single-cap coefficient prices use only the **exterior** start \(L\ge65536\); the new \(a_e=49152\) is never substituted into the bound 37 there. The full column sum over all exterior groups enters the R548 fractional row at denominator \(L-s\). The ordinary form uses both orientations of each residual block, the left and right exceptional feedback are priced separately, and the exceptional diagonal gap is .5714555 before these losses. The three ordinary closures end at \(2^{28},2^{34},\infty\), with the exceptional subset above \(2^{48}\) retained. The sparse finite indices are enumerated with the entire R612 phase interval by the original integer congruence sieve.

## Directed counts and inverse bounds

| \(a_S,a_N\) | \(L,k\) | thresholds | \(n=\dim Q\) | positive margin \(>\) | \(\|M^{-1}\|<\) | \(n+a_S+a_N+3\) |
|---:|---:|:---|---:|---:|---:|---:|
|49152,49152|71000,10000|900,145,85|88677|.05679554|18.608963|186984|
|49152,49152|75000,10500|1000,150,90|94363|.09267654|11.262649|192670|
|49152,65536|68000,9000|800,135,65|83642|.01935239|57.128041|198333|
|49152,65536|68000,9000|850,145,85|84958|.10979768|9.637499|199649|
|65536,65536|68000,9000|800,135,65|83642|.12685250|8.348340|214717|

For the first row the finite slow coordinates number \(71000+14824+1209+1644=88677\). The other two independent traces have consecutive indices \(0,\ldots,49151\), separately at the physical ends. Their cardinalities contain the mean. If physical trial directions are inserted using R615, each is placed by its actual trace transformation and the complement is taken by that finite change of basis. There is no automatic further subtraction for the material modes or the two R633 trial waves.

The [directed verifier](2026-12-09-e68bc6c3-R617-asymmetric-physical-cap-port-cuts.mjs) verifies the four prerequisite Git blob identities, preserves the original signed shell, fractional, spacing and oriented Schur computations, and changes the cap-product lines to (5). It prints the five complete integer counts, real margins and norm enclosures.