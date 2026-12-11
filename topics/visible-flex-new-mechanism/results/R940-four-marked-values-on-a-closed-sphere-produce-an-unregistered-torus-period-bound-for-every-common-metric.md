# Four fixed sphere labels give an intrinsic period test on a branched torus

Let \(S_0,S_1\) be smooth oriented material spheres with four distinct ordered
labels at each end. Suppose the labels can be identified by a diffeomorphism
under which the two induced metrics obey the spectral bounds
\((1-\epsilon)g\le G_j\le(1+\epsilon)g\) for one positive tensor \(g\).
Write \(c=(1+\epsilon)/(1-\epsilon)\).

For each sphere take the connected two-sheeted cover branched at exactly the
four labels. Away from them it corresponds to the homomorphism to
\(\mathbb Z/2\) sending every small meridian to one. The labeled
identification lifts, since it permutes these meridians. The completed cover
is a torus: its Euler characteristic is \(2\cdot2-4=0\).
Changing orientation is allowed in the necessary test below.

Choose an integral basis for real cohomology of the covering torus, and let
\(H_j\) represent the minimum Dirichlet energy of a closed one-form with
specified periods in that basis. In an isothermal coordinate at a branch
point the map is \(w\mapsto w^2\). The pulled-back metric is conformal to a
regular disk metric off the center, so its two-dimensional energy extends
in the regular \(w\) coordinate. Equivalently smooth closed forms can be
tested away from small branch neighborhoods: there write a form as \(dU\),
subtract the central constant and multiply by a radial cutoff. Its energy
cost tends to zero with the neighborhood area. The same conclusion holds
for \(C^2\) embeddings whenever the induced \(C^1\) metric is written in
local isothermal coordinates.

In dimension two the conformal-dilatation bound, after composing the two
comparisons with \(g\), is \(c\). In an orthogonal singular frame the
coefficients of the transformed Dirichlet integrand are the singular-value
ratio and its reciprocal. The same bound holds on the cover because it is
local off four points. Taking infima over true forms with each prescribed
period gives, for some \(M\in\mathrm{GL}_2(\mathbb Z)\),
\[
     c^{-1}H_0\ \le\ M^\top H_1M\ \le\ c H_0.
\]
This bound allows arbitrary free-surface registration compatible with the
selected four labels. One may apply it to every quadruple from a larger
protected set.

For a period basis with oriented intersection \(1\) or \(-1\), \(\det H_j=1\).
Indeed the energy pairing of harmonic representatives is the skew period
intersection pairing followed by the Hodge star, whose square is \(-I\) on
the two-dimensional harmonic subspace. In particular the generalized
eigenvalues of the two exact forms are reciprocal. If
\(\Lambda=\min_M\lambda_{\max}(M^\top H_1M,H_0)\), then
\(\epsilon\ge(\Lambda-1)/(\Lambda+1)\). Once an initial upper bound \(L\)
on this minimum is given, each integer column \(v_i\) of a competitor
satisfies \(v_i^\top H_1v_i\le L(H_0)_{ii}\). Checking the finitely many
pairs with determinant \(\pm1\) performs the full lattice minimization.

The exact determinant also supplies a two-sided route from admissible trial
fields. If directed integration of such a pair on the true covering torus
gives an upper energy matrix \(U\) in the Loewner order, then
\[
  J U^{-1} J^\top \le H\le U,\qquad
  J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
\]
This uses \(JH^{-1}J^\top=H\). The true period normalization of both trial
fields and their integrated energies are required for that enclosure.

A computational realization cuts the physical triangulated sphere along two
disjoint edge paths that join the branch pairs, glues opposite sheets across
the cuts and retains the four branch vertices once. A primal spanning tree
and a disjoint dual spanning tree leave two edges. Assign the two coordinate
periods on these edges, set the primal-tree cochain to zero, and eliminate
the dual tree from its leaves to close the cochains on every face. Their
periods on the two primal fundamental cycles are the standard unit vectors.
Minimizing the energy over vertex potentials needs one sparse stiffness
factorization and two right-hand sides. At the minimizing forms, the
derivative with respect to vertex positions is the derivative of the face
energy at the current potentials. The two copies of each ordinary physical
vertex contribute to the same spatial shape derivative.

The computation first uses outer-core polyhedra and true hard-mark
positions of the nonconvex rolling endpoints. These discrete period
matrices are numerical measurements. A bound for the smooth spheres must
add the continuous energy enclosures described above.


## Ten physical labels on the deformed rolling sphere

All 210 quadruples were compared on the first mesh. Six selected quadruples
were recomputed on three successively finer whole spheres. With indices
starting at zero in the stored ten-label list, the separated case at every
level was \((2,4,7,9)\). Its initial-to-terminal logarithmic minimum over
the full integer lattice group was .3811044, .3742898, .3638951 and
.3603928, using determinant-normalized finite-element period forms.
The half-phase comparison on the finest mesh was .2481033. The endpoint
determinants of the unnormalized trial matrices were 1.0321201 and
1.0470657. Faces were glued by their oriented base edges and sheet:
two covers of an edge between branch vertices can have identical endpoint
pairs and must remain distinct edges.

These data point to a four-label incompatibility not detected by optimizing
only the first six unmarked eigenvalues. If two true trial upper matrices
are \(U_j\), the preceding two-dimensional dual bound gives a lower bound
on \(\log c\) equal to the determinant-normalized lattice minimum minus
\(\tfrac12\log(\det U_0\det U_1)\). Here the arrays were computed on
outer-polytope triangular approximations. They are not certified upper
energies on the smooth physical surface.

[All quadruples and four successive mesh levels](https://github.com/Rogerhu12/math-research-public/actions/runs/48742940169/artifacts/16500052749).

## Admissible period fields and a physical response

For the four ordered material indices ((2,4,7,9)), the two endpoint meshes each have a saved pair of integral face primitives and two vertex potentials. Each potential is the dyadic number stored at that vertex. A reader can add each potential difference to the face primitive and integrate the resulting pair directly. The files also include the physical vertices, lifted triangular incidence and branch labels. On these meshes the logarithmic period gap after deducting both determinant allowances is 0.3215895112601849 in ordinary arithmetic. A corresponding strict bound on the original smooth bodies requires an enclosure of the two true energy integrals.

At the terminal physical surface the shape derivative of the normalized lattice gap in the selected compact radial direction was −0.00488243975644. A centered finite difference gave −0.00488243972474. Radial steps 0.015 and 0.03 reduced the tabulated gap from 0.360392800503 to 0.360319186461 and 0.360244855023. The direction vanishes on all ten marked rays, the two width rays and the common saddle site. These finite steps have their own surfaces and do not inherit a certified tube from the preceding bodies.

[Both endpoint period pairs and the finite physical response](https://github.com/Rogerhu12/math-research-public/actions/runs/48743556347/artifacts/16499487718). The downloadable ZIP has SHA-256 `9dd97b486ee796e34250b45a89562a3a23d4ee993b7d4627c52c4c195c38d38f`.

## A strict error floor on the two literal triangular spheres

For the initial and terminal polyhedral datasets used above, every registration preserving the selected four labels has relative error strictly greater than **379/2379** against any common positive metric. This holds for the continuum of the two piecewise Euclidean surfaces, including registrations that move every other vertex away from mesh vertices. It has not been transferred to the physical smooth surfaces from which the meshes were sampled.

Each sphere has 10,252 vertices. Rebuild the covering along two disjoint simple paths joining the four prescribed branch vertices. On each of the two 41,000-face covers, the deposited integer local primitives have identical edge differences under the actual opposite-side identifications. The integrated wedge of their differentials is respectively +1 and −1, so these are unimodular integral cohomology pairs. The saved dyadic vertex potentials change each form by an exact differential. For edge vectors of a triangle with Gram entries ((E,F,G)) and the differences ((v_1,v_2)), ((w_1,w_2)) of two local potentials, the triangle contribution is
\[
\frac{Gv_1w_1-F(v_1w_2+v_2w_1)+Ev_2w_2}{2\sqrt{EG-F^2}} .
\]
Rational recovery of the input coordinates and 192-bit directed evaluation gave upper trial matrices with entries ((.815396797300,.128145468759,1.285927653290)) and ((.612396171127,.282727179931,1.840312429479)), shown here rounded. The torus determinant identity holds also for its piecewise flat conical metric: near a vertex of angle (2\pi a>0), the power coordinate of exponent (1/a) removes the cone conformal factor from the Dirichlet integral. The same dual lower bound by (U/\det U) applies.

For (c=1379/1000), the column estimate and (\lambda_{\min}(U_1)\ge \det(U_1)/\operatorname{tr}(U_1)) discard any integer matrix with an entry of absolute value at least 21. Each of the remaining 8,168 unimodular matrices has a negative principal diagonal or a negative determinant in (c\det(U_1)U_0-M^\top U_1M). Thus (c) is excluded, giving the error threshold stated above.

[Directed integrals, exact intersection checks and exhaustive lattice comparison](https://github.com/Rogerhu12/math-research-public/actions/runs/48745115001/artifacts/16499309548). [Source](../scripts/r940_enclose_the_two_admissible_period_forms_on_the_literal_marked_polyhedral_spheres.py).


## The four-label obstruction on the actual smooth, equal-moment spheres

For the certified equal-area, equal-total-mean-curvature movie, retaining only labels 0, 3, 4 and 9 between the initial and middle smooth surfaces forces a full common-metric error **greater than .2182999117**. All other material points may be freely registered, and either orientation is allowed.

Here is the transfer used to evaluate the continuum energies. Suppose an oriented triangle has three true vertices \(V_i\) on a coherent outward-oriented sphere of reach \(r\), and maximum edge \(h<r\). An affine point \(x=\sum b_iV_i\) has a unique foot \(y\) and \(x=y+sN_y\). The two tangent balls at \(y\) give
\[
 2r|s|\le\sum b_i |V_i-y|^2=s^2+\sum_{i<j}b_ib_j|V_i-V_j|^2\le s^2+h^2/3 .
\]
Since \(|s|<r\), its upper bound is \(d_T=r-\sqrt{r^2-h^2/3}\). Some vertex lies within \(h/\sqrt3\) of \(x\). Opposite-side normal balls at any two surface points have disjoint interiors. Squaring their two center-separation inequalities and adding gives \(|N_y-N_v|\le |y-v|/r\). Thus the face-normal angle to \(N_y\) is at most the maximum of its three vertex angles plus \(2\arcsin((h/\sqrt3+d_T)/(2r))\). Write this bound as \(\theta\). When \(\theta<\pi/2\), normal projection has singular values between \(\cos\theta/(1+d_T/r)\) and \(1/(1-d_T/r)\). The ratio of these bounds controls each Dirichlet energy in dimension two.

The implementation separately encloses the difference of the two true triangle edge columns from their saved dyadic counterparts. Let its operator norm divided by the least dyadic column-matrix singular value be at most \(\zeta<1\). The affine triangle change costs an additional energy factor \((1+\zeta)/(1-\zeta)\) and the face-normal angle changes by at most \(\arcsin(\zeta/(1-\zeta))\). In the edge difference the same enclosed scale and signed offset multiply the raw physical edge and the raw normal difference, respectively. This preserves the correlation of the two endpoints.

Global degree is checked on the parameter-direction mesh using one generic ray with strictly decided face inequalities. Every actual physical face is radially homotopic to its parameter face: each of its three vertices has positive dot product exceeding \(d_T\) with each of the three parameter vertices. Normal projection has the same radial degree. It preserves orientation in the open faces. Along an edge adjacent sectors lie on opposite sides, and at any vertex the nondegenerate, positively oriented tangent wedges have positive integral winding number. The map is locally of positive degree and the total degree is one, so it is a homeomorphism with the designated vertices fixed. This comparison lifts to both double covers.

The 20,490 initial faces and 20,492 middle faces give complete energy factors below **1.039363384** and **1.036862983**. The checked degree was one for each. The covered meshes had 40,980 and 40,984 triangles; their integer primitives each had intersection one. For the two directed trial matrices \(P_i\) and transfer factors \(C_i\), the true smooth minimizers satisfy \(P_i/(C_i\det P_i)\preceq H_i\preceq C_iP_i\). Bounding the columns first by their quadratic norms and then examining every remaining unimodular pair excludes \(c=1.558526\). The stated error follows from \((c-1)/(c+1)\). The radius used for projection was .758, within the independent certified all-time .773 tube of this particular movie.

The two-label distance test for labels 1 and 2 is stronger for that different correspondence. The four-label result above rules out retaining a separate set of marked values even after freeing those two trajectories. In the successor shape construction the old ten trajectories are released, and the reciprocal-radius coefficients themselves are allowed to change the positive Gauss mass.

[Directed smooth transfer and lattice proof](https://github.com/Rogerhu12/math-research-public/actions/runs/48757628713/artifacts/16507537426). Archive SHA-256 d0dc0e8fe9c777e0de28e7a7426bd769cf67b57d11cd09e9d0e5af6aa300de34.
