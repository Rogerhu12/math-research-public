# Complete numerical Cartesian starts on the fixed nonreal sphere

The [directional extension](R940-directional-mcshane-envelopes-on-the-fixed-nonreal-sphere-extend-the-entire-moving-hard-disk-and-preserve-the-complete-initial-embedding.md) was evaluated on the real initial surface at all nine registered phases. Every returned realization has 49,911 vertices and 99,818 triangles, with one complete hard polar disk and one free disk sewn along 825 material stations. There are 24,335 free vertices and 47,843 free triangles. The indexed mesh is closed, oriented and has Euler characteristic two.

The first evaluation used 256 global boundary stations and 3,159,505 initial rolling-chord graph edges. The second retained those intrinsic distance brackets, used an exactly orthogonal rational rotation as its scalar guide at each reported time, and added 178,680 valid short links between physical free stations and nearby true boundary positions. A continuous choice between registered rigid guides exists by interpolating their rotations and translations. The scalar interval construction and the initial metric are unchanged. A third field, reported separately, attached the local moving native frame and the complete radial second derivative in a collar.

| Terminal numerical quantity | Fixed guide, global labels | Rigid guide, local true labels | Rigid guide with two-jet collar |
| --- | ---: | ---: | ---: |
| Initial triangle area | 142.91309 | 142.91309 | 142.91310 |
| Moving triangle area | 98.85284 | 116.45913 | 123.25851 |
| Peak relative triangle Gram error | 30,107.17 | 25.79191 | 272.63868 |
| Area-weighted RMS relative triangle Gram error | 10.05741 | 0.72365 | 2.44436 |
| 99th percentile relative Gram error on free triangles | 2.10862 | 1.21927 | 15.52052 |

The terminal displacement used to override the irregular rim samples fell from 0.09886785 to 0.00130337. There were no discarded reference triangles or zero-area faces under the numerical threshold. At the final phase the coordinate radius of the rigorous bracket for the rigid-guide map reached 1.73335, with median 0.79912. The exact projected map has the previously proved one-sided Lipschitz bound below 1.531. These finite representatives are too uncertain in position to turn the triangle gradients into derivative certificates for that map. Even the better true-label calculation has substantial metric distortion. The two-jet collar increases the residual in its transition.

## Fixed physical rim collar

The genuine rim has length \(2\pi P\) and constant material speed \(P=3.999\). The directed bank and angular endpoint allowances give chord greater than 0.96687530 in the tested nonlocal angular range. Remaining angular pairs have arclength at most \(3.999\cdot42\cdot 2\pi/1024\). On the native rim the curvature vector has orthogonal components given by normal curvature and intrinsic geodesic curvature, so its norm is less than \(\sqrt{1.00010042^2+(4.125/3.999)^2}<1.438\). In particular the turning angle on each remaining arc is less than \(\pi/2\). For such an arc with curvature bound \(B\) and length \(l\), the projection of its chord onto the entire initial normal plane has norm at most \((1-\cos Bl)/B\), and the squared chord is at least \(2(1-\cos Bl)/B^2\). These follow by integrating tangent-angle bounds or the short-arc comparison. The two-point characterization of reach now gives rim reach at least 0.48. Nearest angular projection is consequently regular over the chosen radius 0.33.

At the angular foot \(\eta\), use the native rigid frame map \(O_t(\eta)\) and the initial radial unit tangent \(T_0\). For \(\ell=T_0(\eta)\cdot(x-C_0(\eta))\), the collar expression is
\[
 C_t(\eta)+O_t(\eta)(x-C_0(\eta))
   +\tfrac12\ell^2\big(X_{ss,t}(\eta)-O_t(\eta)X_{ss,0}(\eta)\big).
\]
The nearest-angle derivative in the radial material direction vanishes on the rim. The derivative of \(C_t-O_t C_0\) cancels the corresponding angular-foot term in the second radial derivative, since \(C'_t=O_t C'_0\). Together with the exact angular trace and first radial trace, this gives both first and all three second derivatives along the seam. The polynomial blend is identically the collar formula within radius 0.13 and the projected field beyond radius 0.33. Its intermediate derivative cost is included in the table.

## Receipts

The first run **47783459855**, job **146507760649**, is pinned by source blob `1e3e2f8ead3cf9e3500989893f6df9eadb86facc` and config `7c44f22db7ec8c6696c1480190eacb08629b31b7`; the trigger is `4686496ac5d16313ad6b161f67694eea8ba95520`. It took 22.743451101 s. Artifact **16043151885**, 63,879,941 bytes, SHA-256 `bddbef743eabb385e837947b58ec26ed56163c78709ce15341910711ef6caaf8`, contains the entire nine-time XYZ mesh and complete metric-distance brackets.

The second run **47784372523**, job **146510800321**, is pinned by source blob `9b9f3e9673f930654546c6283652582bd445355f` and config `5b1fd8c5dc04fb7a36b39bc15a5796d4ea90fc72`; the trigger is `d3b1baceee8a43bb313f544cda064dd5f0cd4497`. It took 9.00772035 s. Artifact **16044192554**, 32,213,453 bytes, SHA-256 `20e82f0e9e402a840717c2c19d4991cdba7f961bbe3fb1ff2ad04983ea7c7703`, contains both complete nine-time XYZ fields, rational guides, coordinate intervals, triangle stretches and true collar data.
