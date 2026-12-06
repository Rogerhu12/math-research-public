# A finite position test that couples the unknown normals through opposite rolling balls

Let a closed, connected, embedded \(C^2\) surface in \(\mathbb R^3\) have reach at least \(r>0\). Give it the outward orientation. Write \(p_i,n_i\) for any finite collection of its points and unit normals. The open balls of radius \(r\) centered at \(p_i+r n_i\) and \(p_j-r n_j\) lie on opposite sides of the surface, so their centers are at least \(2r\) apart. The same holds after interchanging \(i,j\). At the endpoint radius this follows by taking smaller radii and passing to the limit. Set \(d=p_j-p_i\). The two squared inequalities reduce to

\[
r^2|n_i-n_j|^2+2r\,|(n_i+n_j)\cdot d|\ \le\ |d|^2.
\tag{1}
\]

The coefficient of the quadratic term follows from \(|n_i+n_j|^2=4-|n_i-n_j|^2\). In particular \(|n_i-n_j|\le |d|/r\) across the entire surface. The tangent-ball inequality \(|n_i\cdot d|\le |d|^2/(2r)\) holds at both ends. An equivalent lower bound on inverse reach from two distinct points with known normals is

\[
\frac{|(n_i+n_j)\cdot d|+
\sqrt{((n_i+n_j)\cdot d)^2+|d|^2|n_i-n_j|^2}}{|d|^2}
\ \le\ \frac1r .
\tag{2}
\]

Suppose only \(|p_i-P_i|\le\delta_i\) is known. Let \(D=\delta_i+\delta_j\), \(v=P_j-P_i\), and \(L\ge |v|+D\). Then (1) gives

\[
r^2|n_i-n_j|^2+2r\,|(n_i+n_j)\cdot v|
\le L^2+4rD .
\tag{3}
\]

These are convex constraints on all the unknown normals. It suffices to prove that their feasible set forces one normal strictly inside the unit sphere. The coordinate errors may be measured after applying one common rigid motion to all points. An independently verified bound on each chord error may replace \(D\) in (3).

For a finite rational certificate, let \(w\) be any rational vector. Replace \(|n_i-n_j|^2\) by \(2w\cdot(n_i-n_j)-|w|^2\) and take both signs of the absolute value in (3). These are valid linear inequalities. Add the single-point tangent-ball constraints at both ends. Write the resulting system as \(A n\le b\).

To bound \(\xi\cdot n_0\) for a proposed rational direction \(\xi\), set \(c=(\xi,0,\ldots,0)\) in blocks of three. Every rational \(y\ge0\) gives

\[
\xi\cdot n_0\le y^T b+\sum_i |(c-A^T y)_i|.
\tag{4}
\]

This follows from \(|n_i|=1\). Directed upper square roots give a rational upper bound. The same bound holds for \(-\xi\cdot n_0\) because the exact necessary conditions (1) and the single-point bands are invariant under simultaneous reversal of all normals. This argument works even if the finite tangent planes used to obtain \(y\) were chosen asymmetrically.

Start with the bounded central normal polyhedron formed by its incident chords and the coordinate bounds \(|(n_0)_k|\le1\). Append the bands from (4). Enumerate its vertices by exact three-by-three determinants. If all vertices have squared norm strictly below one, no surface satisfying the assumptions has the stated coordinate incidences. The computation may choose \(\xi,w,y\) in floating point. A successful exclusion uses only rational tangent planes, nonnegative rational multipliers, the directed bound (4), and the exact polyhedron vertices.

Transferring the position test to an analytic movie requires verified coordinates inside the stated error balls. Tightening intervals, adding actual points, and choosing a different center can give stronger certificates when the current inequalities are undecided.

## Four retained spindle point sets

The test used the four previously measured point sets and \(r=1779/5000\). For middle-frame source 4148, one additional certified support plane excludes all unit normals with independent position errors up to \(26703/4194304000\). This is \(129/128\) times its previous allowance. The largest squared norm in the new central polyhedron is approximately 0.99983867464. The archive stores the exact rational value, plane coefficients and nonnegative multiplier. At \(17/16\) times the original allowance, five additional planes left squared norm 1.00120125828, so that larger allowance remains open. For middle sources 4640 and 4779 and terminal source 5119 the new test did not improve the previous allowances at the first attempted factor. Those three point sets retain their former certificates.

[Run 47646611370](https://github.com/Rogerhu12/math-research-public/actions/runs/47646611370), job 146072913573, used the retained positions and evaluated no additional surface points. Source 045dc27b577094143065028f4718e730cc95f47c, configuration 0a2b50a687d8dad75f8130410c93c5936b152db3. Artifact 15986860004 has 14,175 bytes and SHA-256 4078007c2f40548bb59f3b81d6f52b7e5f784d2990e9667a923e62c0c549de1a. The analytic coordinate errors are still needed to transfer any retained-position exclusion to its corresponding exact surface.
