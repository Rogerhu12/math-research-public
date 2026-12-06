# Over one radian of opposite turn is forced on every central return of the single-boundary disk pair

Consider the actual length-3.10 bridge and two obliquely reflected disks in [the assembly and its diameter certificate](R940-two-obliquely-reflected-bending-disks-share-one-complete-curved-boundary-bridge-and-all-their-inward-unit-balls-fit-in-diameter-8-795594.md). Let a closed embedded completion preserve the marked metrics of this family. In its initial state intersect it with the physical planes \(Y=b_1(y)\), \(|y|\le .02\). On **every regular such level** the complementary arc on the unknown part has more than \(1.01399\) radians of negative turning, measured with the normal that points to the left along the retained arc. Regular levels have full measure by Sard's theorem for a \(C^2\) surface and a scalar coordinate. A cap of one curvature sign is thus incompatible with the boundary data, even if its metric is free to choose.

### The actual endpoint and tangent data

The horizontal world component \(Y=b_\lambda(y)\) is strictly increasing on all the retained sheets and unchanged by their common mirror. The plane cuts the initial retained disk in a single simple arc. Its two endpoints have the same original
\(x=-a(y)=-3.3(1-y^{128})^{1/128}\), and lie in the negative constant-\(p\) plateau. In the initial plane use axes \(T,n\) of the oblique construction. Orient the given arc in the direction of increasing original \(x\) on its first half, towards the bridge and back on the reflected sheet. Put \(P=\tanh(.99\cdot3.2)\), \(\theta=\arcsin P\), \(\omega=\pi-2\theta\). Its two native pieces each contribute the net tangent turn \(2\theta\), its bridge contributes zero. This signed statement includes both short nonmonotone transition cells. The complementary arc runs from the reflected endpoint to the original endpoint. Its two oriented tangents make the same absolute angle \(\omega\) with its actual endpoint chord.

At parameter \(\lambda\) write \(h=\lambda P,\ c=\sqrt{1-h^2}\) and \(\eta=c A_x(3.27)+h A_z(3.27)+1.55\), with \(A\) the actual positive native primitive at that parameter. The endpoint chord lies along \(T\) and has length
\[
 d_\lambda=2\left[\eta+c A_x(a)-h\{A_z(a)+f(y)/\lambda\}\right].
\]
It remains positive at both tested phases. The outer-boundary rounding is supported by the opposite, positive-\(x\) join and leaves these endpoints exact. Arb at 160 bits gives \(d_1\in[3.548\pm .000461]\), \(d_{.02}\in[16.235\pm .000545]\), and \(\omega\in[.16825145813799\pm4.32\,10^{-15}]\). The interval for \(a\) uses \(3.2999\le a\le3.3\) simultaneously across the entire material range.

### The signed-turn argument, including holes in a plane section

The closed regular level is a compact one-manifold. Its Jordan component containing the retained arc has a complementary arc on the missing surface. Under the terminal embedding the same material path still joins the specified endpoints, so its initial arclength \(L\) satisfies \(L\ge d_{.02}\). No preservation of physical plane sections under the motion is assumed. For an initial/terminal metric length distortion bounded by \(k\), the same statement is \(L\ge d_{.02}/k\).

Let \(e\) be the oriented unit initial chord and let \(v(l)\) be the unit tangent along that complement. Since \(\int v\cdot e\,dl=d_1\), some \(v\) subtends angle at least \(\arccos(d_1/d_{.02})\) with \(e\). The two legs on the tangent circle joining that \(v\) to the prescribed endpoint tangents therefore have total length at least
\[
 V=2\arccos(d_1/d_{.02})-2\omega.
\]
The signed turn \(S\) of the complement is either \(2\pi-4\theta=2\omega\) or \(-2\pi-4\theta\). The latter case accommodates a negatively oriented component of a plane section with holes. Thus its total negative turning satisfies
\[
 \int_{\rm complement}(\kappa_{\rm plane})_-\,dl
 \ \ge\ (V-S)/2
 \ \ge\ \arccos(d_1/d_{.02})-2\omega
 \ >\ 1.01399.
\]
With a length distortion \(k\) replace the ratio inside the last arccosine by \(kd_1/d_{.02}\), whenever this ratio is at most one. The inequality follows from a material length and survives arbitrary relabeling of the missing cap consistent with the prescribed attached disk.

### Consequence for the actual surface curvature

At a regular level the projected surface normal is nonzero and lies in the line of the planar normal. With the canonical continuous surface normal it projects to the left normal on the retained arc, as seen directly at \(x=0\) where the meridian tangent is in the positive native horizontal direction. The same choice persists around the component. Along the missing arc the signed normal curvature is the signed planar curvature multiplied by this strictly positive projection length. A negative oriented normal curvature must therefore occur on the missing cap at each such regular level. At a different seam point, namely the original \((x,y)=(0,1)\), the surface tangent in the \(x\) direction has strictly positive normal curvature because \(p'(0)=.99\) and the native cross-normal has positive vertical component. Curvature continuity extends this strict sign across that seam. In particular any connected completing cap must contain some point with nonpositive Gaussian curvature. On each positively oriented Jordan section both signs occur on its particular returning arc. The estimate here is for the plane turning measure and does not assert an equal lower bound for its normal-curvature integral.

The paired holes issue is separate from the genus of the proposed completion. No reflection symmetry, transverse chart, particular metric on the new material, or parametrization of its return arcs is imposed. This constraint gives a target for a sign-changing cap. The existence, cross-collisions, full metric and initial diameter of such a cap still require a construction.

### Computation

* Source `r940_enclose_the_forced_negative_turn_on_every_regular_central_return_of_the_two_obliquely_reflected_isometric_disks.py`, blob `12308dbe44637eb86ebf1408c4fcb567ae14c0a8`.
* Registration `registered-signed-turn-and-endpoint-ratios-of-the-oblique-single-boundary-disk-20261206.json`, blob `b4cfa1e5f0b588b7cbb5f8258773f4350e4e4671`.
* Run 47710807653, job 146275774831, trigger `b2de3231f38084651bae4e4ce30464e3fbb1de23`. Its certified lower endpoint was \(1.0139955479760979590\ldots\). The scientific step took 0.0006066 seconds, 0.527879897 seconds including imports. It reused the directed primitive and did not resample the old two-jet layouts.
* Artifact 16013142018, 781 bytes, SHA-256 `476d1ef0a1e4aec9a15d128d96727da8a0aa44f33beb88402215f942c7602557`. Its legacy artifact name contains “diameters”; the recorded fields are the two chord intervals, turn and time of this new certificate.
