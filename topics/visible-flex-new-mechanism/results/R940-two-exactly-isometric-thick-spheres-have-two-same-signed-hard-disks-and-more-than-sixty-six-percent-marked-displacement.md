# Two exactly isometric closed spheres have two same-signed rigid disks and marked displacement greater than \(0.665D_0\)

There are two actual \(C^2\) closed embedded spheres on the **same marked metric** with initial diameter \(D_0<9.879690\). Both have two-sided reach at least \(1.001>D_0/10\). Their best-rigid marked displacement exceeds \(0.665D_0\), and their unmarked Hausdorff discrepancy modulo rigid motion exceeds \(0.2687D_0\). A whole disk on the closed inner floor translates by \(13.14\); a second disk remains fixed. Both contain genuine positively curved patches with the same outward convex sign at both endpoints. The two images, their parametrizations, and OBJ generation are given by the [reproducible script](../scripts/r940_construct_the_two_exact_deep_blind_cap_spheres_with_two_same_signed_hard_disks.js).

The positive-curvature sign still changes on one transition annulus, occupying less than \(4.4\%\) of the actual material area. In consequence these particular endpoints cannot be joined by a \(C^2\)-continuous *exactly* isometric physical family on these marks. The sign-changing area and the macro motion of the two signed hard disks occur at different material locations.

## Smooth endpoints and their common metric

Use a vertical symmetry axis, radius \(r\ge0\) and height \(z\). Set
\[
 b=1.003,\quad p=.10,\quad w=.03,\quad h=6.57,\quad H=8.62,\quad
 B=p+3b+w=3.139,\quad a=B-b.
\]
Start with the compact convex solid cylinder of radius \(a\) and heights \([-H+b,-b]\); round its two meridian corners *inside* the cylinder on a scale below .0003, keeping flat top and bottom plates and a cylindrical side. Dilate this convex body by a ball of radius \(b\). This gives the outer shell. Its horizontal supporting plates are at \(-H\) and 0, and its largest world radius is \(B\).

The rounding used in the script is explicit. To turn through an angle \(t\) at nominal radius \(c\), take the clipped-linear turning-angle function \(\min(t,\max(0,s/c))\), and convolve it with the uniform probability measure on \([-\epsilon,\epsilon]\). Start the resulting bend at parameter \(-\epsilon\), finish at \(ct+\epsilon\), and integrate the unit tangent. Its curvature is continuous, between 0 and \(1/c\), and joins constant tangents with zero curvature. The core corners use \(c=.0001,\ t=\pi/2,\ \epsilon=10^{-9}\). The true corner displacements are the integrals of these tangents. The script prices the diameter and macro bounds directly from the constants; its numerical meridian integration is for generating meshes. The outer parallel surface is \(C^2\) also across the corner ends: its tangent angle is the old angle in the reparametrized arclength obtained by adding \(b\) times the angle swept. Its curvature is the old continuous curvature divided by \(1+b\kappa\). The two azimuthal curvatures follow from rotation. This argument applies even at the edge of the exactly flat plates.

Replace a central part of the top plate by a deep axisymmetric blind cap. Starting from a flat floor of radius \(p\) at \(z=\sigma h\) for \(\sigma=\pm1\), use a turn of radius \(b\) through \(t=\pi/2-10^{-5}\), with \(\epsilon=10^{-6}\). In increasing radius its tilt magnitude goes from zero to \(t\). Follow a straight almost-vertical segment, then reverse the turn profile to return to zero tilt. The common length of the straight segment is \((h-2m_z)/\sin t\), where \(m_z\) is the vertical displacement of one positive bend. Thus the two ends arrive **exactly** at \(z=0\); only the assignment of the sign of the vertical derivative differs. Both arrive at the same radius \(A\), and continue horizontally to the outer shell. In fact
\[
                 p+2b-.001<A<p+2b+.001<a-.0003 .
\]
For example each bend's horizontal and vertical integral differs from its sharp \(b t\)-arc integral by less than \(4\epsilon\), by the \(1/b\)-Lipschitz bound on its preconvolution angle and the two endpoint extensions. The straight segment adds at most \(h\cot t<.000066\) in radius. The nominal horizontal displacement per bend is \(b\sin t\). The gap between \(A\) and the true outer shoulder is a flat annulus of positive width.

On the upper floor insert the same upward graph
\[
           P=.05,\qquad f(r)=10^{-9}\big(1-r^2/P^2\big)_+^3,
           \qquad z=\sigma h+f(r).
\]
On the lower fixed plate put \(z=-H-f(r)\). The upward normal on the blind floor and downward normal on the lower plate are the actual outer normals: each surface bounds the region below its upper graph and above its bottom. Both perturbations therefore give strictly outward-convex patches near their centers, retaining their exact signed second forms at the two poses. Both are \(C^2\) radial graphs and meet the planar regions with zero second jet. In the shared material coordinates the side of the blind cap has metric \(ds^2+r(s)^2d\phi^2\) at both ends, since the sign change of the height derivative leaves arclength and \(r(s)\) fixed. The two disks are related by a translation and by the identity respectively. The outer shell is fixed. Together these give the exact common metric, including collars and poles.

## Both signs of the whole normal tube

The outer convex core dilated by \(b\) has embedded normal layers at all signed distances \(|\lambda|\le1.001<b\). These layers are the concentric outer parallel bodies of radii \(b+\lambda>0\). Convex nearest projection is single-valued and the normal derivative of its unit-speed rays is one. On the flat supports their radial footprints are fixed. On the vertical and rounded portions the layer radius is at least \(a-.0003>A\); this follows directly from the core radius there and the outward radial component of its normal.

Temporarily extend the entire blind graph by the top plane for \(r\ge A\). Its meridian, with tangent angle \(\alpha\) relative to increasing radius, has \(\cos\alpha>0\). Its parallel meridian has radial derivative \((1-\lambda\alpha')\cos\alpha>0\), where prime denotes meridional arclength. The blind bends have \(|\alpha'|\le1/b\), and the floor graph has \(|\alpha'|<.001\) from the explicit bump. At a fixed new radial coordinate the height derivative with respect to \(\lambda\) is \(1/\cos\alpha>0\). Hence all layers are single-valued over the radius and strictly ordered in height. The offset meridians start at the axis: \(f'(0)=0\); strict radial monotonicity then keeps every nonpolar foot away from the offset axis. For the actual cropped blind graph all offsets have radius at most \(A\), because the cap meets the horizontal annulus exactly there. Thus extending it to a plane did not lose any collision in its true crop.

At radii below \(A\), the remaining outer shell contributes only its bottom plate (and the lower little graph); the surviving top annulus begins at \(A\) and meets the blind graph along the same flat tangent and second jet. At these radii, all lower signed layers lie at height at most \(-H+1.001\) and all blind layers at height at least \(-h-1.001\). The gap \(H-h=2.05\) separates them strictly. The lower graph itself, extended to its horizontal plate, has the same ordered-graph argument after reflection in height, and its changed pieces remain at radii below \(P\) on every layer. This checks all within-piece and cross-piece signed normal images. Every nearest point of a closed smooth surface supplies a normal segment; global normal injectivity here gives the claimed reach.

## Diameter, displacement, and the remaining sign

In the inward state the whole blind cap before the tiny floor bump lies in the \(b\)-dilation of the *unrounded* convex cylinder. At \(r\le A<a\) that body contains the slab \(-H\le z\le0\). The entire inward endpoint is contained in a \(10^{-9}\)-neighborhood of this convex body. Its diameter thus satisfies
\[
 D_0\le 2b+\sqrt{(2a)^2+(H-2b)^2}+2\cdot10^{-9}
         <9.879689101 .
\]
The two material centers have a common vertical chord whose length increases by exactly \(2h\). Any simultaneous rigid placement of those two labels has maximum error at least \(h\), giving \(h/D_0>.66500068\). The terminal diameter is at least \(H+h\) from the same axial endpoints. Hausdorff distance modulo rigid motions is at least half the diameter difference; this gives the claimed \(>.2687488D_0\). In these inequalities the initial pose is the inward state. The terminal diameter may be larger, in accordance with the initial-diameter normalization.

Off the inner bends all strictly elliptic points have the same signed second form at the two poses, including the two hard patches. On the bend from the inner flat floor toward the long wall, \(K=-r''(s)/r(s)>0\) wherever its positive turning rate and tilt are nonzero. Reflecting the vertical derivative with the same outward orientation reverses both signed principal curvatures. On the other bend \(K\le0\), and on the long straight generator \(K=0\). The signed-changing positive curvature has integral exactly \(2\pi(1-\cos t)\), by integrating \(-2\pi r''(s)\,ds\). Its area is less than \(2\pi\{b(p\pi/2+b)+.0002\}\), by the same tangent-integral bounds used for \(A\). The unchanged outer straight cylinder alone has area at least \(2\pi B(H-2b-.0006)\). The inner straight section has area at least \(2\pi(p+b-.0001)(h-2b-.0001)\). Including the signed-changing bend in the denominator, its share is therefore less than .044. For a \(C^2\)-continuous exactly isometric path the intrinsic \(K\) at any one such material point is fixed and strictly positive. Its two signed principal curvatures must keep their common sign once the normal is chosen continuously from the outside. Thus the obstruction is present even though both hard disks have unchanged positive sign.

Running the generator without arguments writes the reproducible numerical bounds. Passing one output directory writes both endpoint OBJ files. These are two static realizations, with the one explicit positive annulus locating the obstacle to connecting these particular marks.
