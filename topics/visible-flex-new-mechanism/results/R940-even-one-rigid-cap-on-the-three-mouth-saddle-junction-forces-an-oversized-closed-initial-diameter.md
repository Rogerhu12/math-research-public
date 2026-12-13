# Even one rigid cap on the three-mouth saddle junction forces an oversized closed initial diameter

Consider two marked closed embedded surfaces with two-sided reach at least \(r>0\). On a connected common piece \(U\), the second endpoint embedding is an improper Euclidean motion of the first. At an inward planar mouth a separately rigid cap moves by a proper Euclidean motion. Its boundary is a planar Jordan curve with a flat material collar. Undo the carrier's endpoint motion throughout the second world. The piece \(U\) now sits pointwise at its original location, while this cap \(C\) is replaced by \(HC\), its reflection across the mouth plane. All other parts may deform, including the other caps. The two endpoints alone suffice.

For the [actual thick three-mouth junction](R940-a-thick-three-mouth-saddle-junction-has-eight-pi-of-negative-curvature-and-a-planar-section-tests-all-three-rigid-caps.md), retaining even one such rigid cap forces \(D_0/r>10.0406\). Two inward rigid caps force \(D_0/r>11.7726\). These bounds hold after arbitrary changes to the remaining pieces provided the hard feet, the connected carrier joining them, the mouth data used below, and the focal bound \(r\le .70\) survive. They apply at the initial endpoint, independently of its marked-to-unmarked displacement, of any metric on the intervening surfaces, and of the topology used to close the rest. In particular, opening another hole or freeing a different cap cannot by itself recover a closed solution on these retained feet.

## A ray that must meet the actual cap

Write the chosen mouth plane as \(P=\{g=0\}\), where \(g(x)=e\cdot x-b\), \(|e|=1\). The mod-two index of \(C+HC\) is one on the connected carrier interior at an inward mouth. The normal ray from a planar collar point computes the planar degree of the projected cap. Both endpoint embeddings then propagate this index over all of the interior of \(U\). The argument applies to this one cap regardless of the rest of the closed surface. It extends to each foot of a different mouth because such a foot is disjoint from the two compact cap images. [Planar-mouth index](R940-the-parity-of-planar-mouths-rules-out-any-two-rigid-caps-around-an-improperly-moving-exact-neck.md)

Fix such a foot \(p\), its unit normal \(n\), and either sign. The same open ball \(B(p\pm rn,r)\) misses both complete endpoint surfaces. It consequently misses both \(C\) and \(HC\). Its points also have index one, by continuity at \(p\) and connectedness of the open ball. For every point \(y\) in either ball, the ray \(y-te\), \(t\ge0\), meets \(C\cup HC\), since sufficiently far along it the index is zero.

This gives an explicit length and support alternative. Suppose \(g(p)=-T<0\). If the ray meets \(HC\) at \(z\), then the true initial cap has a foot \(Hz\) with \(g(Hz)\ge-g(y)\). Thus \(D_0\ge T-g(y)\). If this inequality fails, the ray must meet \(C\) itself. In particular, for every unit \(v\) with \(v\cdot e\ge0\), it supplies an actual initial cap foot whose \(v\)-height is at most \(v\cdot y\). Boundary support values of the open balls follow by taking limits. The argument only uses open balls, so endpoint equality in the lower bound for reach causes no issue.

## Two real lips give both numerical exclusions

Use coordinates in the horizontal plane of the actual junction. Put
\[
 e_\pm=(-1/2,\ \pm\sqrt3/2),\qquad v=(0,1).
\]
The three flared rims lie at their common axial station \(u\ge2.26\). The horizontal transverse semispan of their true planar lips is \(j\ge1.714\). Indeed the old half-width is \(p(0)\ge1.004\), the rotational bend gives terminal radial and axial displacements each at least \(.70\) by integration of \(\theta'\le1/.70\), and the flat lip adds \(.01\) to the radial semispan. The actual circular-bending plateau attains principal curvature \(1/.70\), so \(r\le.70\) on every closed completion retaining that part.

Choose the rigid cap at \(P_+=\{e_+\cdot x=u\}\). On the other lip take the real foot
\[
 p=u e_-+j(\sqrt3/2,-1/2).
\]
Its normal is \(\pm e_-\), its depth relative to \(P_+\) is \(T=(3u+\sqrt3j)/2>4.87436\), and \(v\cdot p=-(\sqrt3u+j)/2\). Use the tangent ball with center \(p+r e_-\). Its lowest point is \(y_*=p+r e_--r v\), approached from its interior. It has \(g(y_*)=-T-(1+\sqrt3)r/2\); the outgoing ray in direction \(-e_+\) only decreases its \(v\)-height. Unless \(D_0\ge 2T\), the initial cap therefore reaches down to height at most
\[
           -(\sqrt3u+j)/2-(1+\sqrt3/2)r .
\]
The original \(+\) mouth itself has the hard foot \(p'=u e_++j(\sqrt3/2,1/2)\), at height \(+(\sqrt3u+j)/2\). Its own inward \(r\)-ball is contained in the bounded initial solid. For either choice of interior normal its height supremum is at least \(v\cdot p'+(1-\sqrt3/2)r\). The width of the solid is the width of its boundary. Thus one rigid cap forces
\[
  D_0\ \ge\ \min\{2T,\ \sqrt3u+j+2r\}.
\]
If both selected caps are rigid, the reflected calculation in the horizontal \(x\)-axis gives the opposite height extremum directly on the other true cap. Hence
\[
  D_0\ \ge\ \min\{2T,\ \sqrt3u+j+(2+\sqrt3)r\}.
\]
Any pair of the three mouths can be taken for these two axes. Now \(\sqrt3u+j>5.6284348\), \(2T>9.7487\), and \(r\le.70\), giving the two stated ratios. In the one-cap bound the excess above \(10r\) still exceeds \(0.02843\) in world units at \(r=.70\). This also explains why fitting the hull of just the originally prescribed inward balls inside the diameter budget did not settle the closed placement.

## What two inward planar mouths can do

A separate qualitative constraint holds for arbitrary angles, independently of reach. Denote the open bounded region of each planar rim by \(B_i\). At any point \(x\in P_i\) disjoint from \(C_i\cup H_iC_i\), the index of that cycle equals the planar winding of its boundary. One can first compute at a regular planar point and then use local constancy off the cycle. Every point of another hard mouth on \(P_i\) must therefore be in the **open** \(B_i\) if mouth \(i\) is inward.

For two inward mouths with distinct, nonparallel planes let \(\ell=P_i\cap P_j\). If the union of the two closed planar disks meets \(\ell\), take its last such point along \(\ell\). It belongs to the boundary of at least one of the disks. By the preceding implication it lies in the open other disk, which would then extend farther along the line. For identical planes take instead a linear height maximum of the two disks in the plane, with the same contradiction. It follows that each full bounded disk lies in one strict open half-space of the other's plane. The conclusion uses only the two individual cap indices. When several planes are present their half-spaces need not all have the same sign.

## A displacement test for different layouts

The same index also helps certify amplitude on designs that pass the initial diameter test. Suppose an inward cap at \(P_i\) has a true carrier foot \(p_i\) at depth \(T_i> D_0/2\). The ray starting at \(p_i\) in direction \(-e_i\) cannot meet only the mirrored cap, since that would give \(D_0\ge2T_i\). Thus the true initial cap has a marked foot \(q_i\) with \(g_i(q_i)\le-T_i\). After undoing the common carrier motion its terminal position \(q_i'=H_iq_i\) satisfies \(e_i\cdot q_i'\ge M_i=b_i+T_i\). This is a material foot of the actual cap whenever the endpoint pair exists.

Choose positive weights \(\alpha_i\) of sum one with \(\sum_i\alpha_i e_i=0\), and put \(c=\sum_{i<j}\alpha_i\alpha_j|e_i-e_j|\). For any rigid placement \(Qq_i+t\) of the initial feet,
\[
 \sum_i\alpha_i e_i\cdot(Qq_i+t)
 =\sum_{i<j}\alpha_i\alpha_j(e_i-e_j)\cdot Q(q_i-q_j)\le cD_0 .
\]
This proves \(\delta_{\rm mat}\ge\sum_i\alpha_i M_i-cD_0\). Using the same identity on the terminal feet gives \(D_1\ge(\sum_i\alpha_iM_i)/c\); finally \(\delta_E\ge(D_1-D_0)/2\) for unmarked Hausdorff distance modulo all Euclidean isometries. The balanced weights remove the arbitrary world origin from \(\sum_i\alpha_i M_i\). A proposed replacement can therefore use the hard locations to price both motion amplitudes and use the two-ball rays above to reject an oversized initial placement before solving for any cap interior.
