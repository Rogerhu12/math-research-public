# Full tensors outside one time-independent material exception

Let \(Y_t\) be a spatially smooth compact surface movie with a common material area form, continuously in spatial \(C^2\). Let \(g=Y_0^*e\), and let a compact material disk already have that metric throughout. For any \(\eta,\epsilon,d>0\) there are smooth area-preserving registrations \(\phi_t\), continuous in spatial \(C^2\), starting at the identity, fixing the hard disk and moving all material points less than \(d\). There is **one fixed material set** \(G\) of area at least \((1-\eta)\operatorname{area}(M)\), containing the hard disk, on which
\[
 (1-\epsilon)g\ \le (Y_t\circ\phi_t)^*e\ \le (1+\epsilon)g
\]
for every time. This applies to the [complete spindle movie](../results/R940-every-latitude-of-the-full-inclined-spindle-patch-survives-on-one-calibrated-nonconvex-movie.md), keeping its physical surfaces, tube, hard marks, intrinsic marked distance and both simultaneous displacements witnessed by the marks and the images. For summable \(\eta_j\) and \(\epsilon_j\downarrow0\) one obtains convergence at almost every material point uniformly in time for this one physical movie and its true initial tensor. Only the registrations vary in this statement. It does not imply a uniform spectral bound or small integrated energy on the exceptional sets.

Indeed use finitely many disjoint small rectangles in area coordinates on the free region, exhausting it except for arbitrarily small measure. Shrink each slightly to protect the cutoff boundary. At its center write \(G_t=R_t^T R_t\) using upper triangular Cholesky factors. Since all areas agree, \(B_t=R_t^{-1}R_0=\left(\begin{smallmatrix}a&b\\0&1/a\end{smallmatrix}\right)\). The upper and lower unit shears \(U,L\) give
\[
 B_t=U(k)L(l)U(-k/a)L(-al)U(b/a),\quad
 k=\sqrt{|a-1|},\quad l=\operatorname{sgn}(a-1)k .
\]
Every shear is the identity at the initial time; all coefficients are bounded and continuous.

For \(U(\beta)\) use the local map \((x,y)\mapsto(x+\beta h_n(y),y)\) on the inner rectangle. Take \(h_n(y)=h(ny)/n\) for a smooth mean-zero periodic function with \(h'=1\) off intervals of arbitrarily small total period fraction; the complementary intervals restore mean derivative zero. Localize the shear by a Hamiltonian equal on the inner rectangle to a primitive of \(\beta h_n\), multiplied further out by a smooth cutoff. Its flow preserves area, and its displacement is \(O(1/n)\) on the whole rectangle. Use the transposed construction for \(L\). In the actual composition the rightmost shear acts first. Choose frequencies from the **last action backwards**, assigning each earlier action so little displacement that their sum stays within a preselected buffer around the later bad strips. Remove these slightly enlarged strips in the original coordinates, and the outer cutoff region, once for all times. Their area is arbitrarily small: first choose each bad period fraction, then each buffer as a small fraction of that period, and take enough periods for the end losses. On the surviving material set all five derivatives are the displayed constant shears at their actual evaluation points. Their product is \(B_t\). Uniform continuity of the input tensors and shrinking the original rectangles give the stated relative error. Extend each Hamiltonian map by the identity outside its rectangle. No matching across time-dependent cell edges is needed.

**A necessary test for an actual repair of the exceptional network.** For every refinement, suppose a second physical movie \(Z_t\) agrees on an \(h\)-dense set of the fixed good feet with \(Y_t\circ\phi_t\), to a world tolerance \(\delta\), and has the full metric inequality with error \(e<1\) and reach \(r\). The upper metric bound forces
\[
 \|Z_t-Y_t\|_\infty
 \le \delta+\sup_{t,p}|Y_t(\phi_t p)-Y_t(p)|
       +(\sqrt{1+e}+\sup_t\|dY_t\|_g)h=:\Delta .
\]
For any material pair at \(g\)-distance \(s\le\pi r/\sqrt{1+e}\), an actual repair therefore requires
\[
 2r\sin\!\left(\frac{\sqrt{1-e}\,s}{2r}\right)-2\Delta
 \ \le |Y_t(p)-Y_t(q)|\ \le \sqrt{1+e}\,s+2\Delta .
\]
The lower estimate follows along a shortest geodesic of \(Z_t\) using its curvature bound \(1/r\), and the upper estimate follows from the initial shortest path. One may arrange \(h\downarrow0\) by sampling the rectangles and their complement finely (or use the inradius bound of a set of vanishing area on the fixed smooth surface). Consequently, if \(e,h,d,\delta\to0\) at fixed \(r\), differentiating the limiting chord inequalities along \(g\)-geodesics forces \(Y_t^*e=g\) already. A known strict measured chord mismatch gives a quantitative lower bound on \(\Delta\) for that candidate. A physical repair must move enough of the previously good feet to change those chords.