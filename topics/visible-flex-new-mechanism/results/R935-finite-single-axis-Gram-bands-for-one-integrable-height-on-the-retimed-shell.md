# Finite single-axis Gram bands for one integrable height on the retimed shell

Choose a unit ambient direction $u$ in the phase-zero frame. The actual Cartesian field is $Y=X+f u$ with one real scalar $f(y,p)$ on the whole material annulus. Use a cubic radial spline with its first and last three clamped columns removed, and a real periodic angular Fourier basis. Its position, radial and angular first derivatives, and all three second derivatives extend by zero at each prescribed end. At phase $\beta$ apply the original angular shift and the same ambient rotation to the field; on the reflected half apply the same reflection. The held disks and both existing hard collars keep their material and spatial maps. Several such finite steps can be composed by adding each field to the actual previous position.

## 1. Two feasible sheets at every target point

Let $g=LL^T$ be the same fixed target and let $T$ have the two physical material tangent vectors as rows. Put $A=L^{-1}T$, $P=A(I-uu^T)$, $B=PP^T$. The normalized Gram of the changed physical position is $B+ww^T$, with $w=Au+L^{-1}(f_y,f_p)^T$. For a scalar spline $w$ is affine in the coefficients at every actual material point. For a general fixed spatial axis the choice of an optimal $w$ at an isolated point is the previously established rank-one projection test. The issue here is to meet all the pointwise tests with the gradient of one scalar satisfying both end conditions.

Write $b_1\le b_2$ for the eigenvalues of $B$ and express $w=(w_1,w_2)$ in this orthonormal eigenbasis. Let $\ell=1-\eta$ and $h=1+\eta$. If $b_2>h$ the upper bound fails for all heights. Otherwise the upper bound is the intersection, over all unit $v$, of
$$|v\cdot w|\le\sqrt{h-v^TBv}.$$
For $b_2<h$ this is the ellipse $w_1^2/(h-b_1)+w_2^2/(h-b_2)\le1$. If a denominator vanishes its component must vanish; the directional formula includes this case. An eigenvector for the actual largest eigenvalue gives a separating linear constraint whenever the measured upper bound fails.

The lower bound is automatic if $b_1\ge\ell$. If $b_2<\ell$ it is impossible, since a direction perpendicular to $w$ still has Rayleigh quotient no greater than $b_2$. Suppose $b_1<\ell<b_2$. Positivity of the lower $2$-by-$2$ matrix is equivalent to
$$
w_1^2\ge(\ell-b_1)\left(1+\frac{w_2^2}{b_2-\ell}\right).
$$
This follows by taking the Schur complement in its strictly positive second entry $b_2-\ell+w_2^2$. The two signs of $w_1$ are disjoint. For either fixed sign $\epsilon$, the exact feasible sheet is the convex constraint
$$
\epsilon w_1\sqrt{b_2-\ell}\ \ge\ \sqrt{\ell-b_1}\,\sqrt{b_2-\ell+w_2^2}.
$$
When $b_2=\ell>b_1$, the determinant first gives $w_2=0$ and then $\epsilon w_1\ge\sqrt{\ell-b_1}$. These formulas also cover ordinary intermediate searches with $\eta\ge1$, where the lower Gram bound is automatic. Eigenbasis signs are immaterial provided the chosen sheet is transformed with them.

After choosing signs on a finite collection of true material points, their intersection with the coefficient box is a convex problem for one spatial surface. The same coefficients appear in $f_y$ and $f_p$. Thus a putative pair of slopes with nonzero curl or an incompatible end integral cannot enter the model as a candidate surface. Exact spectral evaluation on every model point is required before declaring the sampled Gram band achieved. A cutting-plane iteration with positive residual slack, or a stopped iteration, still produces a physical trial that can be evaluated with its actual residual. Choosing one collection of signs can miss a feasible collection.

## 2. Physical use of the finite model

For a common spatial axis, any material unit vector $v_i$ at test point $i$ gives $a_i=A_i^T v_i$. The upper spectral limit requires $|a_i|^2-(u\cdot a_i)^2\le1+\eta$. Hence any nonnegative weights summing to one give the axis-independent necessary bound
$$
 \eta\ \ge\ \sum_i w_i(|a_i|^2-1)-\lambda_{\max}\left(\sum_i w_i a_i a_i^T\right).
$$
The last term bounds the Rayleigh quotient of the same axis throughout the shell. The largest original squared singular value at each sample also bounds the largest eigenvalue of its projected Gram from above. The program retains the weighted material samples, seeks trial axes both from this three-dimensional eigensystem and by tangent-plane minimax updates, and measures the fixed-axis pointwise floor after each full finite change of axis. All reported evaluations of these bounds use the actual sampled floating-point fields.

At each point the least-squares initialization uses the smaller projected eigendirection with length $\sqrt{\max(0,1-b_1)}$ and the branch closer to the present height derivative. It projects these proposed slopes onto the gradients of the actual clamped scalar basis, with a positive regularization and a finite amplitude bound. Shape steps can then use the upper eigenvector cuts and supporting tangent lines of the convex lower sheet. Freezing the signs at the observed material points fixes the trial model. The code also computes the actual spectra of that trial without linearizing its Gram.

In the narrow neighborhood of a curvature or contact maximum a change that improves the metric can still worsen the shell. The working model may include the measured spatial derivatives of curvature, signed normal clearance, macroscopic displacement and reference diameter. Each proposed finite surface is rebuilt on two whole-body grids; a third grid and its original labeled partners are retained independently. The all-time moving–stationary ball comparison evaluates both normal orders at the actual reference radius. Same-component curvature and contact, all required seams, the fixed marked grips, and whole-image distances are evaluated separately. Gram feasibility on a finite collection, a favorable fit of its height slopes and even an all-time result at finite spatial samples leave the continuous fixed-metric and reach requirements open.

## A common unchanged height for two-dimensional spatial corrections

Now allow both components in one fixed spatial plane to change. The unchanged scalar for its unit normal $u$ is $h=u\cdot X$. In a positively oriented orthonormal frame of $g$, let $T$ have the two rows of $dX$ and let $H_{ij}=(\nabla_g^2 X)_{ij}$ be Cartesian vectors. Define the three-dimensional symmetric matrix
$$
C=K_g(T^T T-I_3)
  +\tfrac12(H_{11}H_{22}^T+H_{22}H_{11}^T)-H_{12}H_{12}^T .
$$
This matrix uses the fixed connection, even when the current embedding has an appreciable Gram error. If $X$ is exactly isometric with unit normal $n$, then $T^TT=I_3-nn^T$ and $H_{ij}=\mathrm{II}_{ij}n$. Gauss's equation gives $C=0$. For a fixed unit $u$, its quadratic form is
$$
u^TCu=\det\nolimits_g(\nabla_g^2h)-K_g(1-|dh|_g^2).
$$
This expression stays literally unchanged if any $C^2$ displacement field taking values in $u^\perp$ is added to $X$. Thus one physical plane capable of correcting the entire surface to exact isometry must have a single $u$ satisfying the scalar equation at every material point.

For a finite collection of samples $C_i$, write $v(C_i)$ for their six independent entries with off-diagonal entries multiplied by $\sqrt2$, so that the Euclidean scalar product of these vectors equals the matrix Frobenius product. For every nonnegative set of weights of sum one, put $L=\sum_i w_i v(C_i)v(C_i)^T$. For any unit $u$ the vector $v(uu^T)$ has norm one. It follows that $\max_i|u^TC_i u|\ge\sqrt{\lambda_{\min}(L)}$. Independently, if some signed linear combination $\sum_i a_i C_i$ is strictly positive or strictly negative definite, no fixed spatial plane can correct all of these samples exactly. This is a test on the original physical surface, fixed tensor and coframe at the same labels. A floating-point eigenvalue is an observation until its source matrices and strict sign are enclosed.

There is also a qualitative consequence for approximating that fixed physical family. Choose finitely many interior points of smooth material and spatial charts, all with $\|T_i\|_{\rm op}<1$. Suppose their actual matrices exclude every unit $u$ as above. No sequence of spatial corrections, each taking values in a single plane (allowed to depend on the member of the sequence), can converge in uniform relative Gram error to zero. There is no numerical value for the positive lower bound in this argument.

To prove this, pass to a subsequence of the plane normals $u_j$ converging to $u$, with convergent orthogonal complements. At least one selected point satisfies $u^TCu\ne0$. On a small relatively compact disk around it, $k=g-dh^2$ is uniformly positive for $h=u\cdot X$. Let $h_j=u_j\cdot X$ and write $f_j$ for the two planar components of the proposed immersion in its own orthogonal complement. Then $h_j$ converges in two-jets to $h$. The assumed approximation says $(Df_j)^TDf_j\to k$ uniformly on the disk. The sign of the planar Jacobian is constant on this disk for sufficiently large $j$; reflect a planar coordinate if needed. Subtracting a translation, extract a uniformly convergent subsequence $f_j\to f$ with gradients weakly star convergent in $L^\infty$.

In oriented coordinates, let $B_j=Df_j\,k^{-1/2}$. Its distance from $SO(2)$ tends uniformly to zero by polar decomposition. Consequently the weak limit $B=Df\,k^{-1/2}$ lies in the linear subspace $B_{11}=B_{22}$, $B_{12}=-B_{21}$. The positive Jacobians of $f_j$ converge uniformly to $\sqrt{\det k}$. They also converge to the Jacobian of $f$ in distributions: write the Jacobian as $\partial_1(f_j^1\partial_2 f_j^2)-\partial_2(f_j^1\partial_1 f_j^2)$ and use uniform convergence of the undifferentiated factor. Hence $\det B=1$ almost everywhere. The two linear identities now imply $B\in SO(2)$ almost everywhere. It follows that $(Df)^T Df=k$.

Each row of $\operatorname{cof}(Df)=\sqrt{\det k}\,Df\,k^{-1}$ is divergence free by equality of mixed distributional derivatives. Thus both components of $f$ are weakly $k$-harmonic and smooth on the chosen smooth disk by interior elliptic regularity. The genuine local immersion $(f,h)$ induces $g$. Its scalar Darboux equation contradicts the chosen $u^TCu\ne0$. This argument requires neither a proposed global bending limit nor derivatives of the approximating Gram tensors. It applies to corrections from one plane per candidate and supplies no obstruction to three independent spatial components.
