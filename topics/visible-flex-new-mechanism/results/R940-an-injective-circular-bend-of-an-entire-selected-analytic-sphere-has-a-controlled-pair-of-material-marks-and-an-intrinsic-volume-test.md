# A full spatial bend with a material chord specified and no pointwise end poses

Let \(S\) be the [selected analytic sphere](R940-a-selected-analytic-34355-center-entropy-sphere-has-a-certified-normal-graph-reach-above-0_43571-and-diameter-below-4_346153.md) and let \(\Omega\) be its bounded interior. The convex hull of \(\Omega\) has diameter below \(4.346153\). Use cylindrical bending coordinates in an orthonormal frame \((e,n,b)\). The first axis points from the first material guide to the second. Translate the origin to their midpoint, so that the guide points have coordinates \((\pm L/2,0,0)\).

For \(k>0\) set
\[
 B_{k,n}(s,v,w)=\big(\psi_k(v)\sin(ks),\ \psi_k(v)\cos(ks)-1/k,\ w\big).
\]
Use \(B_{0,n}=\mathrm{Id}\). Consider either choice
\[
 \psi_k(v)=\frac{1+\tanh(\gamma k v)/\gamma}{k}\quad(\gamma\ge1),
 \qquad
 \psi_k(v)=\frac{\sqrt{1+(2/\gamma)\arctan(\gamma k v)}}{k}
       \quad(\gamma>\pi).
\]
Both formulas have a removable singularity in \(B\) at zero, including every spatial derivative of the resulting map on compact sets. Both have \(\psi_k>0\), \(\psi_k'>0\). The three differential singular values are \(k\psi_k,\psi_k',1\). If \(kD_0<2\pi\), the available axial interval has angular length strictly less than a full turn. Equal points in the image must then have equal axial coordinates, equal radii and equal binormal coordinates. This proves injectivity on the full initial body and its boundary. Every trajectory \(k(t)\) in this range which begins at zero gives a continuous family of analytic embedded surfaces.

The guides end at distance \(2\sin(kL/2)/k\) when \(kL<2\pi\). This fixes only one relative quantity. All endpoint positions and normals are outputs. For actual material points at distances at most \(a\) from their guide coordinates, the first formula has ambient derivative norm at most two. Their initial chord is at least \(L-2a\) and their terminal chord is at most \(2\sin(kL/2)/k+4a\). Half the difference is a lower bound on the material error for every orthogonal rigid alignment, including reflections and translations.

The signed volume Jacobian is \(k\psi_k\psi_k'\). For the first formula, the two opposite choices \(n,-n\) have pointwise sum of Jacobians \(2\,\mathrm{sech}^2(\gamma kv)\). Its integral over the initial three-dimensional body is strictly less than \(2|\Omega|\) when \(k>0\). At least one of these two physical bends has a terminal body of different volume. For the second formula the Jacobian is \(1/(1+\gamma^2k^2v^2)\), so every bend direction itself strictly reduces bounded volume. Two congruent closed spheres bound congruent bounded interiors. The minimum Hausdorff distance over Euclidean rigid alignments is attained (translations can be restricted to a compact set). Each identified volume difference therefore yields positive unmarked distance.

The first two-sided choice estimates an existential bend direction. A selected numerical candidate needs a volume or other unmarked test on that same candidate. Spatial embedding, a marked chord and the volume check do not establish the requested common metric or rolling radius through the motion. The selected initial sphere has its separate rigorous thickness theorem. The [actual whole-surface evaluator](../scripts/r940_bend_the_entire_certified_analytic_34355_site_initial_sphere_through_a_shortening_of_two_free_material_marks.py) uses the first profile and evaluates its complete first and second fundamental forms.
