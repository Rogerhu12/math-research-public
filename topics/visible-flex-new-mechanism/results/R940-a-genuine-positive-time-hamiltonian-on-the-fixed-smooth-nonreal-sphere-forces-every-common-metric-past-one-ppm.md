# Two actual Hamiltonian times force every common metric past one ppm on this smooth initial sphere

At times zero and **0.000026887063**, the two actual induced forms on the same material tangent space force relative error at least **0.000089851623** for any common reference metric. Of 123 tested open spherical patches, 116 give independent positive-time witnesses above one ppm. This rules out the specific globally area-preserving material flow as a solution of the fixed-metric problem.

The initial metric and the scalar stream function are fixed throughout this argument. The [open spherical patches](R940-open-free-sphere-patches-of-the-actual-smoothed-nonreal-initial-surface-certify-a-large-hamiltonian-metric-derivative.md) give a true point with an enclosed initial spectral rate. The proof here tracks one expanding material tangent for a positive time inside a verified patch. Its squared length ratio gives a lower bound for every common SPD reference tensor, including choices that differ from the initial first fundamental form.

Let \(d_i,d_f,d_h\) be the three registered lower distances, in world units, to competing native centers, competing free sites, and the hard surface. At the raw witness \(z=a+.905n\), use the working radius
\[
 b=\min\{.001,\tfrac{181}{1140}(\min(d_i,d_f)-1.9),(d_h-.445)/2\}.
\]
The single-site formula holds throughout \(B(z,b)\), the spherical raw signed distance throughout \(B(z,b/4)\), and its prescribed convolution throughout \(B(z,b/8)\). The latter ball is disjoint from both cutoffs. Its smoothed shape operator obeys \(\|S\|<1.2\) and \(\|\nabla S\|<12\). In fact each point of every contributing convolution stencil stays more than .903 from the fixed sphere center. The signed-distance Hessian and third derivative have bounds \(1/.903\) and \(3/.903^2\), preserved by averaging. Its averaged gradient has norm above .99. Differentiating the tangent projection of the Hessian divided by this norm costs at most the third derivative over .99 plus five times the squared Hessian over \(.99^2\), less than 12. This step uses the actual fixed smoothing.

In this ball the Hamiltonian equals the ambient polynomial and radial function sum \(U\). Let \(M_1,M_2,M_3\) bound its first three world derivatives. The verified values come from each coefficient on the enlarged interval of distances to its own center. For \(V=J\nabla_\Sigma U\) the speed and the covariant first derivative have bounds \(M_1\) and \(A=M_2+1.2M_1\). Write \(B=\nabla V+(\nabla V)^*\). In a parallel tangent frame,
\[
 \|\nabla B\|\le 2(M_3+3.6M_2+14M_1).
\]
Indeed the intrinsic Hessian contains the ambient Hessian applied to two tangent directions and the normal gradient times the second fundamental form. Parallel tangent frames have ambient normal derivatives bounded by 1.2 per unit length. The additional derivative of the normal gradient costs at most \(M_2+1.2M_1\), and differentiating the shape operator costs at most 12.

Take a true initial unit eigenvector for the expanding eigenvalue of \(B\), whose directed lower bound is \(s>0\). The two eigenvalues are opposite because the Hamiltonian flow preserves surface area. Along the actual characteristic let \(w\) be the image tangent. Its normalized direction changes at speed at most \(A\) in a parallel frame. Provided \(4\cdot10^{-23}+M_1t<b/8\), all these estimates remain valid for the whole interval by continuation. They yield
\[
 \log |w(t)|^2\ge s t-
 \tfrac12\{2M_1(M_3+3.6M_2+14M_1)+4A^2\}\,t^2=:q.
\]
Here the change of the Rayleigh quotient from rotation of the unit tangent costs at most \(2\|B\|A t\). The initial vector has length one. Any reference metric with relative error at most \(e\) at both true times therefore requires \((1+e)/(1-e)\ge \exp(q)\ge 1+q\), or \(e\ge q/(2+q)\) for \(q>0\). The test is material and applies to the chosen stream function on this surface. Physical deformations with other velocity fields have their own rate equations.

## Verified material witness

Free center 1977 gives an open raw radius .001 and a working ball of radius 1/8000. The registered true initial rate lower bound is 6.7063333. The local bounds \(M_1,M_2,M_3\) are respectively 2.324538, 10.805713 and 123.136206. The resulting quadratic transport cost is \(10274574840968629/6250000000000\). The rational time \(26887063/10^{12}\) fits inside the proved ball. All 123 witnesses retain their individual rational radius, time, derivative bounds and shared-metric lower bound.

The bounds on \(D^3U\) apply to each active summand \(c(1-|x-b|^2/R^2)_+^5\) using
\[
 |c|\left[240 q_{\max}^3L_{\max}/R^4 +480q_{\max}^2L_{\max}^3/R^6\right].
\]
The source combines these bounds with interval gradient and Hessian evaluations at the exact center to enclose the derivatives across the working ball. Run `47790922147`, job `146532648655`, source `2c22c1979ea29ec244620c7ca6be05265ebcbd83`, configuration `d8dbf36bab1ed370319db99da858732b2ba395cb`. Artifact `16046806478` has 12,871 bytes and SHA-256 `43def2b504b8f191addbeea9a4d433523c3590e28f197dc268f900c93947ae61`. Scientific wall time was 0.132334487 seconds.
