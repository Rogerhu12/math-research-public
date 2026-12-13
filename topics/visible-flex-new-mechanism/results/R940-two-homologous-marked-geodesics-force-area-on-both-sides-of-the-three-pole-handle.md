# Two homologous marked geodesics force area on both sides of the three-pole handle

Take the \(121/192\) waist and the length-\(8.55\) meridian at \(88/192\). Suppose both are retained as simple closed material geodesics in an embedded closed torus of reach at least \(r\), with the orientations and the transverse material longitude of the handle. For \(r=.866\), at the terminal pose **each** of the two annuli that they bound has physical area greater than \(14.14170\). The sum is greater than \(28.28340\). At \(r=.83\) the per-annulus lower bound is \(13.8818\). These strict values allow positive smoothing and crossing windows small enough to transfer from the planar reference boundaries to the actual waist. They are necessary conditions on a closed filling.

## A collar with no cut before a prescribed physical height

Let a simple planar closed geodesic have a constant outward conormal \(E\) pointing to one side of the curve in the surface. Write \(u\) for intrinsic arclength on its outgoing normal geodesics and \(s\) for initial arclength around the curve. The spatial geodesic has curvature at most \(1/r\). Its \(E\)-height derivative is at least \(\cos(u/r)\). The scalar Jacobi field giving the transverse length starts with \(J(0)=1,\ J'(0)=0\). The upper Gaussian curvature bound \(1/r^2\) yields \(J(s,u)\ge\cos(u/r)\) for \(u<\pi r/2\). This follows by comparing the Wronskian with \(\cos(u/r)\) up to a possible first zero.

For any \(0<h<1\), choose \(r\arcsin h<L<\pi r/2\). Every outgoing geodesic reaches height \(hr\) by length \(L\). At each common height between 0 and \(hr\), the trace obtained by varying \(s\) is an immersed closed curve. The height is regular at every point of the trace because of the positive directional derivative. Embeddedness of the surface makes the image a connected component of the regular level locally along this compact trace. It is a simple closed plane curve. The parametrization has covering degree of absolute value one, since the turning number of its nonzero plane tangent remains the turning number of the initial Jordan curve throughout the continuous regular family. Thus the map is injective at every height. Distinct heights separate the traces. In particular the full Fermi strip \(0\le u\le hr\) on the chosen side is embedded. The same argument applies with conormal \(-E\).

If two such boundary curves have spatial separation greater than \(2hr\), their length-\(hr\) collars are disjoint by the triangle inequality. Each lies on its assigned side since it starts there, stays embedded and misses the other boundary. These statements also hold up to an arbitrarily small loss for initial data approaching the planar ones in position and first jet, with geodesic initial curves. Use a small negative starting length and a final length strictly above \(r\arcsin h\) to cover the same positive-height traces for every initial point. The projection at height zero is then a small regular deformation of the original planar curve. The first-jet control of that trace follows from the Fermi variation \(J\) times parallel transport and the height derivative bounded away from zero.

For spatially \(C^2\) embeddings the same strict bounds follow by spatial smoothing in the \(C^2\) norm, with the boundary fixed in material coordinates. The approximating boundaries have geodesic curvature uniformly tending to zero, so the Jacobi initial derivative tends uniformly to zero. Their spatial curvatures, the two initial conormals and the same height and turning estimates retain the required strict margins. Smoothing the closed embedding preserves any smaller two-sided curvature bound in radius units. The only global input used by the collar proof is embeddedness.

## Vector area and the contribution of each boundary

Orient two disjoint homologous simple geodesics \(\Gamma_i\) coherently. For a closed torus, intersection number one with the same transverse longitude makes them essential and primitive. Disjointness then gives parallel curves in the material torus and splits it into two annuli. Define the directed vector area
\[
 S=\tfrac12\oint_{\Gamma_1} X\times dX-\tfrac12\oint_{\Gamma_0}X\times dX,\qquad m=S/|S|.
\]
For a planar curve the vector integral is its signed disk area times the normal to its plane. Stokes gives the two signed fluxes \(+|S|,-|S|\). Consequently the excess of each area over \(|S|\) is the integral of the nonnegative density \(1\mp m\cdot N\) on its own annulus.

On a boundary collar put \(t=u/r\), with \(N_0(s)\) the surface normal at \(u=0\). The angle swept by the normal is at most \(t\). Thus \(|N(s,u)-\cos t\,N_0(s)|\le\sin t\). For a planar geodesic \(N_0\) is the quarter-turn of its plane unit tangent, with a fixed choice of sign, so \(\int_{\Gamma_i}N_0\,ds=0\). Use \(J\ge\cos t\) in the nonnegative excess density, then integrate the normal estimate along the whole circle. On each annulus this gives
\[
 A_{\rm annulus}\ \ge\ |S|+r(P_0+P_1)
       \left(\sin h-\tfrac12\sin^2 h\right).
\]
For a perturbed boundary, the error from the boundary normal mean is at most \(r(h/2+\sin(2h)/4)|\sum_i\int_{\Gamma_i}N_0\,ds|\). The vector area, separation, lengths and normal means converge with the first jets. This prices the actual controlled waist with any smaller strict margin.

## Evaluation on the physical handle

The old longitudinal tangent \(T=X_w\) meets the \(121/192\) waist with its positive axial orientation. At \(88/192\) the tilted normal-plane axis \(E\) is within three degrees of \((T-.87N_w)/|T-.87N_w|\). Since \(.87|N_w|\le(.87/.92)|T|\), its angle to \(T\) before this tilt is at most \(\arcsin(.87/.92)\). The signs therefore agree throughout. With these orientations the two vector areas of the reference disks are \(\pi E_0\) and \(A_1E\).

| Pose | \(A_1\) | \(E_0\cdot E\) | \(|S|\) lower bound | Boundary separation lower bound |
|---|---:|---:|---:|---:|
| Initial | \(5.45950926\) to \(5.45950931\) | \(-.611572\) to \(-.611541\) | \(7.78804408\) | \(1.83508936\) |
| Terminal | \(5.66111595\) to \(5.66111602\) | \(-.572860\) to \(-.572398\) | \(7.89163760\) | \(1.75292389\) |

The [signed frame and true polygon checker](../scripts/r940_price_every_convex_crosscut_pose_against_the_three_complete_polar_materials.js) accepts the argument \(\texttt{flux}\). It uses the outward interval evaluation of the endpoint relative frames, 6,000 quadrature steps, the integer shoelace formula on each actual convex core and its known perimeter. The planar Steiner area gives \(A_1\). It encloses all support feet in 512 normal-angle cells, subdivides each resulting planar rectangle to widths at most .006, and takes the exact distance to the reference unit circle in its physical frame. Both separations exceed \(2(.99)(.866)\). At \(h=.99\) the coefficient \(2(P_0+P_1)(\sin h-\tfrac12\sin^2 h)\) is between \(14.4343583384\) and \(14.4343583385\).

The reference total-area lower bounds at \(r=.866\) are \(28.0762424874\) initially and \(28.2834295405\) terminally. At \(r=.83\) they are \(27.5566055872\) and \(27.7637926403\). For a common material tensor \(g\) with \((1-e)g\le G_t\le(1+e)g\), the terminal per-annulus bound transfers to that same material annulus with area factor \(1/(1+e)\) for \(g\) and \((1-e)/(1+e)\) for \(G_0\). At one ppm and \(r=.866\), sufficiently small positive construction windows give \(A_g>14.14169\) and \(A_0>14.14168\) on **each** annulus. The [previous disk-separation calculation](R940-the-second-convex-meridian-clears-all-three-poles-and-its-compression-disk-stays-on-one-side-of-the-first.md) gives the corresponding whole-clock first-jet transfer and the actual disk disjointness.
