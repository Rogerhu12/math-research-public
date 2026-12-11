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
