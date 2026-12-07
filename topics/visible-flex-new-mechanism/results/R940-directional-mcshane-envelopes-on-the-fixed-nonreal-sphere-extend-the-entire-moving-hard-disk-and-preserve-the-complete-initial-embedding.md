# A whole Cartesian extension from the certified moving hard disk and the actual initial metric

Let \(S_0\) be the fixed smooth nonreal initial sphere, \(D\) its protected material disk, \(\Gamma=\partial D\), \(F_0\) its actual initial embedding and \(d_0\) its intrinsic distance. Let \(H_t:D\to\mathbb R^3\) be the analytic disk motion. The [certified whole hard-disk length test](R940-the-entire-smooth-nonreal-initial-sphere-passes-the-necessary-intrinsic-length-test-for-every-hard-disk-material-pair-through-the-whole-motion.md) implies
\[
 |H_t(p)-H_t(q)|\le d_0(p,q)\qquad(p,q\in\Gamma)
\]
at every physical time. This permits a single continuous family of ambient-coordinate maps on the entire material sphere. It starts from \(F_0\), keeps the exact prescribed disk at each time and bounds the amplification of material distances independently of time.

## Scalar formulas for the true metric

For a constant vector \(a\neq0\) and a free-cap point \(x\), set
\[
 L_a(x,t)=\max_{p\in\Gamma}\{a\cdot H_t(p)-|a|d_0(x,p)\},\qquad
 U_a(x,t)=\min_{p\in\Gamma}\{a\cdot H_t(p)+|a|d_0(x,p)\}.
\]
The hard-disk chord inequality and the initial triangle inequality give \(L_a\le U_a\). Let \(f_a(x,t)\) be the median of \(L_a(x,t), a\cdot F_0(x), U_a(x,t)\). Each of these three functions is \(|a|\)-Lipschitz in \(x\), as is their median. The choices fix \(f_a(x,0)=a\cdot F_0(x)\). At \(x=p\in\Gamma\), both envelope bounds equal \(a\cdot H_t(p)\). Compactness of the boundary and continuity of the hard motion imply uniform continuity in time on the whole free cap. This construction uses the complete initial metric for all times.

For the round probability measure on the unit sphere of directions, the formula
\[
 Y_t(x)=3\int_{S^2}v\,f_v(x,t)\,d\sigma(v)
\]
has Lipschitz constant at most \(3/2\) on the free cap: test against any unit vector \(e\) and use \(\int |e\cdot v|\,d\sigma(v)=1/2\). The identity \(3\int vv^\top d\sigma(v)=I\) recovers the initial and boundary coordinates. On the hard disk define \(Y_t=H_t\). The boundary values coincide. Applying the bounds to the portions of rectifiable paths that lie in the two pieces gives the whole-sphere \(3/2\) bound. Equivalently the boundary-preserving glued map is Lipschitz for the length metric. The moving disk still gives the previously certified marked-displacement lower bound.

## Thirteen fixed directions in the executable model

Choose one sign from each antipodal pair \(a\in\{-1,0,1\}^3\setminus\{0\}\) and write \(m=|a|^2\). For \(m=1,2,3\) use the respective coefficients \(c_m=16,5,3\). The finite formula is
\[
 Y^{13}_t(x)=\frac1{48}\sum_a c_{|a|^2}a\,f_a(x,t).
\]
For each coordinate the diagonal sum of \(c_m aa^\top\) equals \(16+4\cdot5+4\cdot3=48\); the off-diagonal terms cancel by sign symmetry. This formula exactly preserves the initial and boundary positions. Its whole-surface Lipschitz constant is less than \(1.531\).

To see the last number, use unit representatives of the directions. Their three orbits have total weights \(A=1/3\), \(E=5/12\), \(B=1/4\), respectively. By cubic symmetry write a unit test direction as \((x,y,z)\) with \(x\ge y\ge z\ge0\). Its absolute scalar-product sum, with the factor of three in the reconstruction, is
\[
 A(x+y+z)+\frac{E}{\sqrt2}(2x+y)
       +B\max\!\left(\sqrt3\,x,\frac{\sqrt3}{2}(x+y+z)\right).
\]
The two linear forms on the right have coefficient-vector norms less than \(1.530720\) and \(1.520851\), respectively. These rational upper roundings follow, for instance, by substituting \(1.4142135<\sqrt2<1.4142136\) and \(1.7320508<\sqrt3<1.7320509\) and squaring each positive component. The finite reconstruction therefore has a certified distance bound without angular quadrature error on its boundary trace.

## Numerical use

The accompanying program uses a whole-surface rolling-chord graph to give upper bounds for \(d_0\) from the 256 boundary samples to enclosed free-cap positions. Euclidean distances and the hard-pair lower bounds transported with the initial triangle inequality give lower bounds at the same locations. The true scalar envelopes at each vertex are enclosed by interval arithmetic in the world lattice. The angular fill distance costs at most \(2|a|P\pi/256\), since both the prescribed boundary scalar and the initial distance function move by at most one boundary arclength. World coordinates are obtained by the exact integer frame summation above. Each registered time joins the free mesh to the prescribed polar hard-disk mesh along the same material boundary. The accompanying hard donor has exact analytic two-jets, whereas the clamped free map is Lipschitz; its scalar maxima can switch and the free-side normal or second derivative can jump. The bounds on stretching are one-sided. Injectivity, preservation of the full metric, curvature control and a positive normal tube on the moving free cap require further work.

The executable model uses source blob `1e3e2f8ead3cf9e3500989893f6df9eadb86facc` and config blob `7c44f22db7ec8c6696c1480190eacb08629b31b7`. Its material discretization and interval outputs are reported separately.
