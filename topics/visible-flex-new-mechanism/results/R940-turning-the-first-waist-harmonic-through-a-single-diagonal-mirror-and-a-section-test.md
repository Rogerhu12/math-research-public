# A single diagonal mirror permits a turning second harmonic at the middle disk

**Proved.** The half-motion construction can release both coordinate axes in the horizontal plane. It needs only one horizontal reflection and the horizontal half-turn throughout, and a diagonal reflection at the middle. We give the complete free real Fourier basis for the corresponding cap symmetry at the midpoint, the two polar and waist curvature rules, and a shape test that works even for a sign-changing waist. This gives a larger design space for the same closed-sphere objective.

## A finite list of sections for each image

Let a compact set $S$ have some plane of mirror symmetry. Up to rigid congruence the sections of $S$ by its mirror planes form a finite list. All its mirror planes contain the center of the unique smallest enclosing ball. For uniqueness one may use the parallelogram identity at the midpoint of two proposed centers. Move this center to zero. Let $K$ be the compact group of orthogonal symmetries.

If the mirror normals on the unit sphere formed infinitely many $K$-orbits, take representatives converging to $n$ in distinct orbits, where $n$ is again a mirror normal. Choose representatives $n_j$ in those same orbits closest to $n$. After omitting an equality and passing to a subsequence write $n_j=n+\eta_j v+o(\eta_j)$ with $\eta_j=|n_j-n|\to0$ and $v$ a unit tangent. The product of the corresponding reflection and the limiting reflection is
$$
 (I-2n_jn_j^T)(I-2nn^T)=I+2\eta_j(vn^T-nv^T)+o(\eta_j)\in K.
$$
Taking powers and limits shows that $\exp(t(vn^T-nv^T))\in K$ for each real $t$. Using $t=-\eta_j$ now moves $n_j$ to distance $o(\eta_j)$ of $n$, contradicting minimality. Thus there are finitely many orbits, proving the claim for sections as well.

Suppose the equatorial section of each embedded sphere is its waist and its horizontal plane is a mirror. A continuous nonconstant waist perimeter on an interval where the strict marked inequality holds guarantees both the marked inequality and positive unmarked distance from the initial surface at some common time. Indeed if all images were congruent to the initial one the perimeter would take only finitely many values. For an arclength waist use the magnitude of any Fourier coefficient of its signed curvature in the same way. Congruent curves can change arclength origin and orientation, and reflect in the plane. None of these operations changes those magnitudes. No classification by the sign of the waist Gaussian curvature is needed.

## Material and spatial reflections

On the first half use a centrally symmetric planar waist in the [Cartesian disk formula](./R940-a-single-fixed-full-tensor-on-an-entire-thick-motion-by-physical-chords.md), retaining the waist mirror to form the lower disk. Set
$$
 \alpha(\phi)=\phi+\sum_{j=1}^m\frac{w_j\sin(2j\phi)-z_j\cos(2j\phi)}{2j},\qquad
 O'=C(-\sin\alpha,\cos\alpha).
$$
Use the unique primitive with $O(\phi+\pi)=-O(\phi)$. In particular $O(0)=-\frac12\int_0^\pi O'$. As before, use positive turn $\alpha'$ and horizontal second meridian derivative $-L^2K_0(\phi) C(\cos\alpha,\sin\alpha)/\alpha'$ at the waist. Require the upper disk to transform under $\phi\mapsto\phi+\pi$ by the spatial half-turn. Extend the second half by
$$
 F_t(v,\phi)=S F_{1-t}(v,\pi/2-\phi),\qquad S(X,Y,Z)=(Y,X,Z).
$$
It suffices that the middle disk satisfy this identity itself. Its induced form then gives a single reflection-invariant comparison, so all first-half tensor and reach estimates carry over. This extension is continuous in the spatial $C^2$ topology. For the waist at the middle require $\alpha(\pi/2-\phi)=\pi/2-\alpha(\phi)$, achieved by retaining even $j$ for $w_j$ and odd $j$ for $z_j$. This implies $O(\pi/2-\phi)=S O(\phi)$ by differentiation and central symmetry. A common $K_0$ can use $\cos(4j\phi)$ and $\sin((4j+2)\phi)$ for nonnegative $j$.

For the prescribed polar Hessian use positive curvature matrix
$$
 e^u\exp\begin{pmatrix} b&c\\c&-b\end{pmatrix}
$$
in place of the diagonal matrix in the disk formula. Its determinant is $e^{2u}$ at every pose. At the middle impose $b=0$, leaving $c$ free, so the matrix commutes with the swap. The quadratic form on the unit radial vector uses only frequencies zero and two, as required for the ordinary polar two-jet.

For each free radial basis function take odd horizontal frequencies and even vertical frequencies. At the middle the complete horizontal pair for $n=2k+1$ is
$$
 X=A\cos n\phi+B\sin n\phi,\qquad
 Y=(-1)^k(B\cos n\phi+A\sin n\phi).
$$
At frequency $2k$ use $\cos(2k\phi)$ in the height if $k$ is even, and $\sin(2k\phi)$ if $k$ is odd. Substitution proves the identity term by term. Conversely uniqueness of Fourier coefficients forces exactly these relations. Thus the value $z_1\ne0$ at the center is permitted with $w_1=0$. A path in the two first coefficients can go around the origin while reversing $w_1$.

At the end the marked separation of the antipodal waist pair $0,\pi$ from its initial pair is bounded from below after any rigid alignment by
$$
 \left||O_0(0)|-|O_0(\pi/2)|\right|.
$$
This follows from the difference of half-chord lengths. The strict inequality persists on a late interval by continuity. For arclength waists, nonconstant $w_1^2+z_1^2$ there suffices for positive unmarked distance at a common time by the first part. For a physical last chord between two different waist tangent fields of common speed, one can instead use the strict perimeter drop in its interior.

These rules impose no spatial reflection in either original vertical coordinate plane. They give the matching and witness conditions, leaving the same fixed metric and whole tube estimates on the first half to be solved.
