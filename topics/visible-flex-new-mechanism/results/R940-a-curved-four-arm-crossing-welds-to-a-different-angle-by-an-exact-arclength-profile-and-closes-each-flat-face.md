# A smooth four-arm crossing can transmit the same moving strip between different corner angles

**Proved, local construction and exact face compatibility.** A candidate
closed mesh has to pay its independent periods, embeddedness and reach.
The result is stronger than fitting the dihedral angles of a polygonal
mechanism: it gives the actual changing transverse curve and the
phase-dependent longitudinal setbacks on both ends of a rounded edge.

The underlying translation flex is the one in Hussein Nassar,
[Isometric deformations of surfaces of translation](https://arxiv.org/abs/2310.08505)
(2023 preprint; 2024 publication, Theorem 4).
For the discrete opposite-angle condition see M. Kilian, G. Nawrath,
M. Raffaelli, A. Rasoulzadeh and K. Sharifmoghaddam,
[Interactive design of discrete Voss nets and simulation of their rigid foldings](https://doi.org/10.1016/j.cagd.2024.102346)
(2024). Here all four angles at one crossing are equal; this is a
special case, not a smoothing theorem for general V-hedra.
The earlier [coordinate-edge obstruction and oblique strip](R940-a-curved-generating-edge-locks-the-axis-of-a-finite-translation-grid-and-a-profile-affine-strip-transports-the-whole-changing-edge.md)
remain in force. An oblique arm here uses the axial projection of the
whole profile, not a new global Bianchi coordinate line.

## Crossing with prescribed true profiles

Take $P,Q$ continuous and nonzero on a compact phase interval, with
$k=PQ$ constant and $|k|<1$. Put $r=\sqrt{1-k^2}$ and
$$
 a=\frac{P\sqrt{1+Q^2}}{\sqrt{1+P^2}},\qquad
 b=\frac{Q\sqrt{1+P^2}}{\sqrt{1+Q^2}}.
$$
Thus $ab=k$, $1-a^2=r^2/(1+P^2)$ and
$1-b^2=r^2/(1+Q^2)$. Let $H,V,Z$ be orthonormal. Two independent
smooth odd functions $h_A,h_B$, bounded in absolute value by one, are
one on open terminal intervals reaching $W_A,W_B>0$, and constant
thereafter. They can be chosen nondecreasing. For either one put
$$
 x(w)=\int_0^w\frac{\sqrt{r^2+k^2h(s)^2}}r\,ds,\qquad
 p(x(w))=\frac{h(w)}{\sqrt{r^2+k^2h(w)^2}}.
$$
Use the letters $y,q$ for the second construction. These are fixed
material changes of variable, independent of phase. Integrate from zero:
$$
 A'=\sqrt{1-a^2p^2}\,H+apZ,\qquad
 B'=\sqrt{1-b^2q^2}\,V+bqZ,\qquad X=O+A(x)+B(y).
$$
The induced metric is exactly $dx^2+2kpq\,dx\,dy+dy^2$,
with determinant at least $r^2$. Both horizontal coordinates are
strictly increasing in their own parameters. This is one regular,
embedded smooth crossing with four planar open corner sectors.
The phase family is continuous in spatial $C^2$ on each compact piece.

On the positive $x$ arm let
$u=\sqrt{1-a^2}H+aZ$ and $n=-aH+\sqrt{1-a^2}Z$.
The orthogonal projection of $B$ transverse to $u$, parametrized by
its arclength $w$, has derivative
$$
 \sqrt{1-m_B^2 h_B(w)^2}\,V+m_B h_B(w)n,\qquad
 m_B=\frac{Q}{\sqrt{1+Q^2}}.
$$
Indeed $dw/dy=\sqrt{1-k^2q^2}$ and
$b\sqrt{1-a^2}/r=m_B$. The removed axial component is exactly
$k\int_0^w h_B/r$. It is fixed throughout the motion. The negative
arm has the same statement with its own outward vector
$u=-\sqrt{1-a^2}H+aZ$ and $n=aH+\sqrt{1-a^2}Z$.
Interchanging the two generators gives $m_A=P/\sqrt{1+P^2}$ on the
other two arms.

Consequently two crossings with different $k$ can be joined along
their $x$ arms if the same signed $Q$ and the same true $h_B$ are used,
with the transverse frames identified after the physical placement.
Equivalently one can reverse both the appropriate normal and the
corresponding profile sign. The identification requires the same
actual projected curve, not just one equal angle. In coordinates
$(s,w)$ consisting of axial distance and transverse arclength the
strip is $su+C(w)$ up to translation and has metric $ds^2+dw^2$.
The necessary shear is the fixed axial component above. It is absorbed
on the constant-generator collar by taking the material cuts oblique.
One may extend the plateaus any fixed distance needed for the cuts.
The formulas agree on open collars, so neither a crease nor a loss
of second derivatives is involved.

## The moving virtual vertex and a fixed physical face

Write
$$
 L_A=\int_0^{W_A}\sqrt{1+P^2(1-h_A^2)}\,dw,\qquad
 H_A=\int_0^{W_A}h_A\,dw
$$
and define $L_B,H_B$ with $Q,h_B$. The $L$'s depend on phase;
the $H$'s do not. In a positive-positive corner set
$v=\sqrt{1-b^2}V+bZ$. Direct integration gives
$$
 A(x(W_A))=(L_A/r)u+J_A Z,\quad J_A=a(H_A-L_A)/r,
 \qquad B(y(W_B))=(L_B/r)v+J_B Z,\quad J_B=b(H_B-L_B)/r.
$$
Oddness gives the identical coefficients for either outgoing sign,
with $u,v$ replaced by the corresponding outward rays. All four
extended planes therefore meet at the **same** virtual vertex
$O_* = O+(J_A+J_B)Z$. The four corner endpoints are
$$
 C_{uv}=O_*+(L_A/r)u+(L_B/r)v,\qquad u\cdot v=k .
$$
The center of the $x$ arm at $w_B=0$ projects along $u$ from $O_*$
by the amount
$$
 d_u=\frac{L_A+k(L_B-H_B)}r.
$$
This follows by taking the dot product of $(L_A/r)u-J_B Z$
with $u$. The corner itself projects by
$(L_A+kL_B)/r$. Their difference $kH_B/r$ is constant.
These equations are valid also for an obtuse corner ($k<0$).

Let $i,j$ denote the two ends of an actual straight strip with a
fixed center-to-center axial span $S$. Use outward rays, so the two
longitudinal directions oppose. The required virtual edge length is
$$
 \ell_*(t)=S+d_{u,i}(t)+d_{u,j}(t),
$$
whereas the planar edge between the two actual corner endpoints has
length
$$
 \ell_{\rm face}=S-k_iH_B/r_i-k_jH_B/r_j .
$$
The latter is independent of phase. There is no permission to hold
$\ell_*$ fixed instead. To verify the spatial joining, the transverse
offset of each center relative to its virtual edge is
$-J_B\sqrt{1-a^2}\,n=m_B(L_B-H_B)n$. This also is independent of the
other crossing parameter, so identifying the transverse frames truly
identifies the center lines, including the constant part of the bend.

In each incident face, the true line parallel to $u$ lies at signed
inward distance $L_B$ from the virtual line, since the perpendicular
component of $(L_B/r)v$ has length $L_B$. Likewise the true line
parallel to $v$ lies a distance $L_A$ inward. The two endpoints of
each virtual edge calculate the same offset because they use the
same transverse data. Thus start with any strictly convex planar face
whose edge lengths $\ell_{\rm face}>0$ and corner angles
$\arccos k_i$ actually close. Translate each side line outward by
its own $L$ and intersect consecutive lines. Where the resulting
polygon keeps its indicated sides, its virtual edge lengths are
exactly the $\ell_*$ above. This follows by intersecting the two
offset lines at each vertex, or by adding the two projected
setbacks $(L_A+kL_B)/r$. It proves **every contractible single-face
translation closure** in a consistent spatial frame for all phases,
without a phase-dependent change to any physical face.

The construction requires consistent incident frames, enough room
for the open collars, and positive spans. If a material complex has
a noncontractible cycle, neither vanishing of its spatial period nor
one-sheetedness follows from face closure. No global conclusion or
completion of the visible-flex problem is claimed here.
