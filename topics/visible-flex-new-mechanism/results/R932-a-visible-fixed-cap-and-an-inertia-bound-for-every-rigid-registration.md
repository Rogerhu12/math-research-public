# R932. A full eccentric shell with two stronger nonambient ends and quantitative separation after every rigid registration

## 1. Complete inputs and the time family

Use R925 §6 with the same \(.04\)-long upper shoulder entrance, its reflected lower shoulder, its complete returning turns and its two intrinsically flat bent disk annuli. The two free wings meet the same central waist. Use the exact R926 finite relief and original four small marked patches on the stationary disks. All dimensions in this note are exact rationals. Allow independently
\[
 .005\le\eta\le.020,\qquad .001\le b_+\le.004,\qquad b_+/2\le b_-\le3b_+/4.
\]
The waist support perturbation is \(\eta h\) with \(h=(\cos2\theta)/2+(\cos3\theta+\sin3\theta)/4\). On the upper returning wing the bending angle is \(-b_+ S\) at positive \(x\), \(+b_-S\) at negative \(x\), using the same complete two-cutoff profile as R925. Use its actual cosine and sine primitives from zero, including their full spatial derivatives. The lower wing is its spatial reflection. The lower cutoff on the upper half is the height interval \([.45,.85]\). Reconstruct the physical waist arclength from \(D_0=.825,\ p=h+h''\), so that \(d\phi/d\theta=1+\eta p/D_0>.895\). All copies and phases use this same marked circle. The actual symbol \(b_-\) denotes a positive amplitude, and its bending angle and physical meridian derivatives keep the negative-\(x\) branch signs.

On the entire translating side use \(g=f((u-.05)/.95)\), \(z=.26+.80u\), \(H=.72+.10g+(1-g)(.55\cos\theta+\eta h)\) and R925's full outward parallel of radius \(r=.105\). Before the translating side the same waist extrudes vertically to \(|z|=.30\). At its two material interfaces the true six traces are obtained by differentiating this parallel and the angular registration of R925 §3. On the original incoming cylinders they reduce to \(G+zk,k,D_0j,0,0,-D_0^2n/(D_0+\eta p)\). The outgoing disk has \(X_i=p_bx_i+e_y y_i,\ X_{ij}=p_bx_{ij}+e_y y_{ij}+\alpha' N x_i x_j\) with the actual two independent signed branches. The two interfaces retain all six two-jets including the mixed derivative. R925 §6 applies for these larger parameters. The waist has two nonzero coprime angular harmonics of curvature radius and the unequal absolute normal curvatures at \(x=\pm.42\) on the disk preclude even its half-turn from being a Euclidean motion restricted to that disk.

The ends act by their intrinsic material circle motions. Use the explicit angle shift \(\phi\mapsto\phi+\beta\) for a first entire spatial family, or any true orientation-preserving flow agreeing on both complete hard wings, followed by the spatial rotation \(Q_{-\beta}\). Install the two static R926 caps with their original orientation in the flat open neighborhoods thus held pointwise. This produces actual closed \(C^2\) surfaces for the entire phase interval \([0,\pi]\). As sets, the underlying bodies before the static graph additions are \(Q_{-\beta}\Omega\), where \(\Omega\) is the zero-phase unmarked body. This statement uses that the material map is onto and preserves the entire planar grip. The fixed relief adds actual volume to each of these rotated bodies. Equality of one intrinsic metric over the entire family remains to be solved on the middle annuli.

## 2. Direct entire-shell diameter, rolling radius and held motion

The horizontal base sections are convex. Their radii of curvature exceed \(.72-4.33\eta>.633\). Their meridian support has upper curvature bound \(m=(128/31)(.65+\eta)/(.8\cdot.95)^2\), with the original complete turned pieces unchanged before the fold. R912's supporting-ball-height proof gives the outward parallel both signs of radius at least \(r_b=\min(.105,1/m-.105)\). With the complete R922 ambient bend bounds, including both signed branches and marks, the resulting two-order radius is at least
\[
 (1-.0246)^2/((1+.0246)/r_b+.237)>.094 .
\]
For the additional R926 relief, its Cartesian Hessian norm is \(<6.66\). The two ordered tangent graph balls follow from the whole planar Taylor bound. The support is contained in \(.035\le\rho\le.265\). Points on the same upper turned side outside that flat graph have either height separation \(>1.175-.785-1.4 b_+\) or horizontal separation \(>.17+.65/2-\eta-1.4b_+-.265>.188\), by the support test of R926 §3. The opposite half and the straight cylinder obey its same height separation. Outside these two added graph supports the old signed balls apply unchanged. Thus the complete union retains radius \(>.094\) at every phase. The Cauchy seam between the returning folded disk and each stationary graph lies in an open planar collar.

Here is a sharper diameter bound than twice the largest norm relative to the origin. For nonnegative base height make a list of horizontal disks with center abscissa interval \([l_i,h_i]\), radius bound \(a_i\), and height bound \(z_i\). The straight waist uses \((.55,.55,.72+\eta,.30)\). The returning cap and turn use \((0,0,.82,1.07)\). For \(0\le j<24\) put \(F_j=f(j/24)\) and take
\[
 (l_j,h_j,a_j,z_j)=
 \big(.55(1-F_{j+1}),.55(1-F_j),.72+\eta+(.10-\eta)F_{j+1}, .30+.76(j+1)/24\big).
\]
These are outer disks by the support inequality \(|h|<1\) and the monotonicity of \(f\); their lower reflected halves use the same records. For **every** pair, square its distance bound as
\[
 \big(\max(h_i-l_j,h_j-l_i)+a_i+a_j\big)^2+(z_i+z_j)^2.
\]
The finite assertion to verify is that all 676 rational quantities are below \(2.697^2\). For independent reproduction one can use the exact polynomials in R912's DRIFT, or integrate \(f''=(128/31)(S(64x),1,S(64(.5-x)),-S(64(x-.5)),-1,-S(64(1-x)))\) on the six source cells with zero position/speed initially and continuity of both primitives. The accompanying exact-arithmetic program returns every comparison with its indices and checks this assertion. The natural public run and its original receipt are pending when this manuscript is supplied; the numerical corollaries below invoke this explicit finite check. The bounds grow with \(\eta\), so evaluation at \(1/50\) suffices for the full design range. The diameter of the parallel grows by at most .210. The subsequent ambient displacement has norm \(<1.4b_+\), as the actual bent horizontal argument has angular support of length at most 1.09. Any extra graph point has norm \(<1.216\), and the rest of the complete body has norm \(<1.39348+\eta+.105+1.4b_+<1.525\); this latter, coarser origin bound is the R923/R925 support calculation. Distances involving graph points are therefore covered too. We obtain
\[
 D<2.697+.210+2(1.4)b_+<2.919,\qquad
 \delta_{\rm hold}>1.01-.105-\eta/4-1.4b_+ \ \ge .8944 .
\]
The lower bound is the fixed-phase witness from \(x=1.375+3\eta/4\) against the entire opposite body. The height of a relief point exceeds its required separating height. The waist supplies the motion; the grip diameter is .610. Consequently \(\delta_{\rm hold}>.30D\), the grip diameter exceeds \(.20D\), and both signs of rolling radius exceed \(.03D\). For later spatial corrections of size \(d\) that vanish on the waist and the static regions, the diameter upper bound grows by \(2d\) and the held lower bound decreases by at most \(d\). In particular these **two** tests allow \(d=.010\) throughout this parameter range. Changes outside this sufficient budget can still be tested on their full actual geometry. Corrected-body reach requires its own check.

## 3. First moment of the enclosed solid and the finite cap

In this section integrate over three-dimensional enclosed volumes. Denote the horizontal first moment of the fully bent **unmarked** solid by \(m=(m_x,m_y)\). Before bending, every horizontal section is ordered by reflection in the plane \(x=0\): reflecting a point from \(x<0\) to \(x>0\) keeps it inside. On the translating body the difference of its supports in a rightward direction \(\theta\) and the reflected direction is
\[
 (1-g)\cos\theta[\,1.10+\tfrac12\eta(4\cos^2\theta-3)\,]\ge0 .
\]
For normal directions in the left half-plane the scalar product of a reflected negative point can only decrease; for rightward ones use that displayed support comparison. The straight waist has the same property, and the centered turn/filled disk do as well. Taking the outer solid parallel preserves this ordering. Indeed, a horizontal section of its parallel is the union of lower-dimensional Euclidean disk dilations of the corresponding sections at vertical distance at most \(r\). Dilation of an ordered section by a disk preserves the property: for a negative point within radius \(s\) of its source, reflect its source if that source is negative; if the source is positive its distance to the reflected point can only decrease. Thus outside any selected central slab the integrated moment in \(x\) is nonnegative.

For \(|z|\le .18\) the entire horizontal section of the parallel equals the waist oval disk, since all base heights within .105 still lie in the same extruded cylinder. This disk contains and is contained in disks about \(x=.55\) with respective radii \(D_0-\eta,D_0+\eta\). The annular excess can contribute at worst \(- (D_0+\eta-.55)\) per unit area. The unbent total \(x\)-moment is therefore at least
\[
 .36\pi\,[\, .55(D_0-\eta)^2-(D_0+\eta-.55)4D_0\eta\,]>.381 .
\]

On the upper half the actual ambient bending map, acting throughout the solid, is \((x+w\Delta C,y,z+wB)\), \(w=S((z-.45)/.40)\); reflect it for the lower half. It is injective by its global displacement derivative bound. Write \(b=b_+\), \(e=b^2/2,\ X=1.4e,\ Z=1.4b,\ w_1=(15/8)/.40\). Then \(|\Delta C|\le X,\ |B|\le Z,\ |\Delta C'|\le e,\ |B'|\le b\). Its Jacobian is \((1+w\Delta C')(1+w'B)-w'w\Delta CB'\). Away from the two transition bands \(|J-1|\le e\); inside them it is \(\le j=e+(1+e)w_1Z+w_1Xb\). All sections of the parallel lie in the horizontal cylinder of radius \(R_h=.55/2+.82+\eta+.105\) about \(x=.55/2\); its volume bound is \(V=2(1.175)\pi R_h^2\). The transition-band volume bound is \(B_v=.80\pi R_h^2\). Integrating the Jacobian debit over these sets costs at most
\[
 (R_h+.55/2)[Ve+B_v(j-e)]+VX(1+j)<.16 .
\]
This gives \(m_x>.22\) for all the stated inputs, even with unequal folds. The bent solid volume plus all graph additions is below 16; \(|m_y|<32\) is more than sufficient.

Both R926 visible graphs add the same positive outward thickness
\[
 z_{\rm add}=a(1-|d|^2/r_c^2)_+^4(1+d_x/(4r_c)),\quad
 a=.008,\quad r_c=.115,\quad d=(x-.15,y).
\]
The reflected lower installation adds the same volume, in the same horizontal location. The two nonnegative volume additions are disjoint from the four microscopic mark disks. Their total volume is \(v=2\pi a r_c^2/5\), their \(y\)-moment vanishes by symmetry, and their \(x\)-moment is at least \(.15v\) since the tilt's contribution is nonnegative. Each microscopic marked graph has height at most \(10^{-15}\) and support radius .002 centered within .02 of the origin. For the full static added solid, with horizontal first moment \(p\), we can therefore use \(p_x\ge.15v-\mu,\ |p_y|\le\mu\), \(\mu=4\pi(.002)^2\,10^{-15}\).

Define the rigid invariant \({\cal I}(E)=\min_c\int_E|x-c|^2\,dx=\int_E |x|^2-|\int_E x|^2/|E|\). Since the unmarked body rotates by \(\pi\), its raw radial second moment does not change, nor does its vertical first moment. The static added volume has identical raw moments at both endpoints. Thus, exactly,
\[
 {\cal I}(E_\pi)-{\cal I}(E_0)
       =4(m_xp_x+m_yp_y)/|E_0|>10^{-6}.
\]
In particular the difference persists if the four microscopic marks are removed. This test holds for any regular material reparametrization of the stipulated endpoint images. On a subsequent corrected shell one can instead enclose its true volume and first moments directly, for example by integrating its oriented six-jet position and area form; the undeformed moment lower bound is not automatically inherited.

## 4. A quantitative bound after every proper or improper rigid registration

Let \(S=\partial E_0\) and \(S'\) be any Euclidean rigid image of \(\partial E_\pi\), and write \(d=d_H(S,S')\). It is enough to treat \(d<10^{-4}\). Both embedded spheres have reach \(>r_0=.09\), and each has an interior tangent ball of radius \(r_0\). For \(d<e<10^{-4}\), \(S'\) lies in the open \(e\)-neighborhood of \(S\). The deep exterior of \(S\), at distance at least \(e\), is connected and unbounded; the deep interior is connected too. For either assertion take the path-connected complement component and retract its depth-\(<e\) collar onto the distance-\(e\) parallel along the unique normal projection. The outside deep component is outside \(S'\). A center of an interior \(r_0\)-ball of \(S'\) is at distance at least \(r_0-d>e\) from \(S\), and is inside \(S'\); it therefore belongs to the deep interior of \(S\). Connectivity identifies the side of \(S'\) on this entire deep component. Let \(e\downarrow d\). The symmetric difference of the closed enclosed solids is contained in the closed \(d\)-tube of \(S\), up to zero volume on the boundaries. Repeating with the roles exchanged also gives \(d_H(E_0,E')\le2d\), by first reaching the nearest boundary and then the other boundary from each missing point. Their union has diameter \(<2.919+2\cdot10^{-4}<3\).

The normal tube of half-width \(r_0/2\) about \(S\) is embedded and its normal-coordinate Jacobian is \((1-s\kappa_1)(1-s\kappa_2)\ge1/4\). Its enclosing ball of radius \(1.525+r_0/2\) gives \(|S|\le(4/r_0)(4\pi/3)(1.525+r_0/2)^3<730\). In the thinner tube the Jacobian is at most \((1+10^{-4}/r_0)^2\). Thus \(|E_0\triangle E'|\le 2d(1+10^{-4}/r_0)^2|S|<1470d\). The centroid of either set is in the convex hull of their union. Using the other's centroid in the defining minimization in both directions bounds the difference of the two minimized integrals by \(3^2|E_0\triangle E'|\). Combining with §3 gives the all-registration bound
\[
 \inf_{A\in E(3)}d_H(S,A\partial E_\pi)>5\cdot10^{-11}.
\]
For clarity, the uniform estimates in §§2–3 give a single larger lower bound \(10^{-6}/(9\cdot1470)\) before taking the infimum. For the natural inverse half-turn which aligns the entire unmarked body, the height increment at the bump center is .008 over a flat neighborhood of the opposite abscissa \(-.15\). The original and turned supports of the visible bumps have positive horizontal gap \(.30-2(.115)=.070\), and all unmarked nonplanar points are farther away by the preceding separation estimates. Thus this particular registration leaves a discrepancy of at least .008. The held-frame lower bound \(>.8944\) is obtained on the actual eccentric waist. None of these three different comparisons certifies strain on the moving bridge. A single frozen metric there still requires full-domain verification for the same identified material flow.
