# The registered latitudes of a true spatial Hu bridge leave their planes

This physical successor to the [spatial circular bridge](R940-a-spatially-bending-round-bridge-carries-two-macroscopic-rigid-arms-and-its-full-circle-registration-has-a-quantitative-obstruction.md) changes both the middle world and its material map. Every complete capped arm follows its original rigid motion. The new initial diameter is below 2.687369, the two signs of marked motion exceed \(.30732437D_0\), unmarked motion exceeds \(.15041819D_0\), and all times have two-sided reach greater than .26993053. A single static tensor satisfies the complete global spectral window \(E\le .412\). An independent finite comparison for its selected coefficients gives .400531, down from .401782 on the circular parent when each is compared with its own endpoint-midpoint tensor.

## The selected world and material map

In world coordinates apply
\[
 \Psi_t(x,y,z)=\left(x,y-.000025\,t\,x[1-(x/.275)^2]_+^4,z\right).
\]
The rigid arms, including their junction circles, are outside this support: even their enlarged rolling regions satisfy \(|x|>.29869\). The initial map is the identity. A profile layer of old central circles genuinely changes shape. On a nonhorizontal tilted original ring whose plane has nonzero \(y\)-normal component, the pair \((x,z)\) ranges on an ellipse of positive enclosed area. Substitution in a proposed plane equation for its new image, first using the two \(z\)-values at fixed \(x\), would make the shear function affine on a subinterval of the ring. This fails inside the polynomial part of the support.

Use coordinates \((s,v)\) on the material bridge, \(v=.276\theta\). For \(l=.355\), \(u=s/l\), put
\[
 p=(1-u^2)S((l-|s|)/.005),
 \quad S(w)=10w^3-15w^4+6w^5
\]
on \([0,1]\), extended by the constant endpoint values outside. The two material displacements are time \(t\) times separate linear combinations of ten functions \(p,u p,p\cos\theta,p\sin\theta,up\cos\theta,up\sin\theta,p\cos2\theta,p\sin2\theta,up\cos2\theta,up\sin2\theta\). They vanish to second order at the joints. The saved rational coefficients have denominator \(10^8\). Both components of the material displacement have derivative row sum below .104 in these arclength coordinates. For example, on the taper \(z=1-u^2\le2(l-|s|)/l\), hence \(|p_u|\le2+2\max_{0\le w\le1}|wS'(w)|<6\); multiplying by \(u\) adds at most one. The identity plus this compactly supported periodic displacement is a degree-one positive diffeomorphism on the annulus and equals the identity on both arms.

On the registered latitude \(s=.05\) at time one, take the four actual material angles \(0,2\pi/3,4\pi/3,16\pi/9\). The determinant of the three differences from the first of their new world positions lies in \([.0001676742,.0001708665]\). This proves that the earlier circular material-section restriction has been left. The reconstruction encloses the three components of the true centerline integral on 200 intervals at each point and then applies the saved material and physical maps.

## Normal tube and global spectral comparison

Write \(m=.000025\), \(w=.275\), \(k=48m/w\), and \(g_1=(\sqrt{4+m^2}+m)/2\). The absolute first derivative of the physical displacement is bounded by \(m\) since \(\max_{|u|\le1}|(1-u^2)^3(1-9u^2)|=1\). Its second derivative is bounded by \(k\) from \(u(1-u^2)^2(-24+72u^2)\). The singular values of the full shear and its inverse are at most \(g_1\), and the same bound on the inverse applies to full finite chords. Pull the new unit normal back by the transpose derivative at the first foot. It is a multiple of the original unit normal with norm at most \(g_1\). The original two-sided quadratic normal-chord bound plus Taylor's remainder then gives new reach at least
\[
 \frac{.270259}{g_1^2(g_1+.270259\,k)}>.26993053>D_0/10 .
\]

On the entire material sphere define \(g=(G_0+G_1)/2\) using both *new* registered endpoint metrics. It equals the fixed arm metric on both rigid pieces. The saved checker treats \(s,\theta,t\) as three independent interval variables throughout the rest. Before the ambient shear, the middle coframe in signed arclength coordinates has component rows \((J,0),(h,1)\), with \(J,h\) computed from the actual new latitude, spatial tangent, and clock. Compose both rows with the two material derivatives. Bound both Loewner windows by the diagonal and determinant tests on \(G_t\) and the midpoint of the endpoint metrics. The code tightens the upper window by dividing by 1.000051 and tightens the lower by multiplying by this same number. This accounts for the shear on the current metric and the endpoint-midpoint tensor simultaneously since \(g_1^4<1.000051\). With eight angular blocks, the complete \(E=.412\) check visited 3,265,728 boxes and closed on 1,632,960 positive leaves, with zero unresolved boxes. The trigonometric evaluations use range reduction and the Taylor remainder on \([-\pi/4,\pi/4]\), enlarged by \(10^{-12}\) before applying the unit Lipschitz bound. The cap and wing metrics are identical at every time.

The world fit, complete material enclosure and four-point determinant are in [the released bridge source](../scripts/r940_release_the_circular_material_latitudes_and_the_physical_shape_of_the_true_spatial_Hu_bridge.js). [The selected data and eight cover records](../computations/20261212-skew-material-sections-on-the-physically-sheared-Hu-bridge.json) keep the independently inspected finite peaks separate from the all-time continuum result. The remaining discrepancy calls for different motions of the hard arms or for changes within them.
