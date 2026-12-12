# A closed planar transverse section forces a fixed profile and rules out the nonuniform Hu opening

Let a \(C^1\) immersion of \(I\times(\mathbb R/\ell\mathbb Z)\) into Euclidean three-space induce
\[
 dy^2+J(y)^2 ds^2,\qquad J>0.
\]
Suppose that for each \(s\) the entire closed curve \(X(s,\cdot)\) lies in a plane. Then the image is part of a generalized cylinder translated at constant speed, or part of a surface of revolution swept at constant angular speed. In the material coordinates every longitudinal marked orbit is a straight line or a circle. The containing planes may initially be chosen independently, and the closed transverse curve may have straight subarcs.

### Eliminating tangential motion of the closed section

A closed regular plane curve has three noncollinear points. Fix three material positions giving such points at one \(s\); they still determine the plane nearby and give a \(C^1\) normal \(T(s)\). Choose a \(C^1\) orthonormal frame \(E_1,E_2\) in these planes with \(E_i'=-k_i T\). Obtain it by rotating any frame to remove its in-plane angular velocity. By shifting an initial \(C^1\) choice of origins within the planes, choose \(C(s)\) so that \(C'=bT\). In fact, if \(D\) is the first choice, write \(C=D+\sum z_iE_i\) and integrate \(z_i'=-D'\cdot E_i\). Then
\[
 X=C+Ew,\qquad X_s=(b-k\cdot w)T+Ew_s,\qquad X_y=Ew_y.
\]
The intrinsic \(yy\) and \(sy\) entries say \(|w_y|=1\), \(w_s=B w_y^\perp\) for a continuous signed scalar \(B\).

At a point with \(B\ne0\), \(w\) is locally a \(C^1\) plane diffeomorphism. The inverse transverse coordinate \(Y\) has \(\nabla Y=w_y\), since its directional derivatives on \(w_y,w_s\) are \(1,0\). On a sufficiently small convex open disk \(Y\) is 1-Lipschitz. A short fixed-\(s\) portion of \(y\mapsto w(s,y)\) lying there has length equal to the change of \(Y\). Its chord has at least this length and therefore the curve is a straight unit-speed segment. On a smaller material rectangle write \(w(s,y)=p(s)+y e(s)\), with \(p,e\) of class \(C^1\) by taking differences at two fixed transverse positions. Thus \(B(s,y)=(p'+y e')\cdot e^\perp\) is affine in \(y\) there.

For each fixed \(s\), on every connected component of \(\{y:B(s,y)\ne0\}\) the function is locally affine and hence affine throughout. An open arc of the material circle has two zero endpoint values, even if its ends represent the same point. This excludes a nonempty such component. If the component were the full circle, the transverse unit tangent would be locally constant and hence globally constant, contradicting closure. Consequently \(w_s=0\) everywhere. This part of the argument only uses the two entries \(G_{yy}=1,G_{sy}=0\).

### The longitudinal metric and the real opening

In this frame \(w=w(y)\) and \(b(s)-k(s)\cdot w(y)=\pm J(y)\). The sign is locally constant since \(J>0\). Evaluation at three noncollinear transverse positions shows that \(b,k_1,k_2\) are constant throughout each frame interval. The frames can be continued consistently along \(I\). For \(k=0\) the planes translate parallel to one another, and immersion requires \(b\ne0\). For \(|k|>0\), the point
\[
 O=C+\frac{b}{|k|^2}(k_1E_1+k_2E_2)
\]
is fixed, and so is the direction \(-k_2E_1+k_1E_2\). The orthogonal pair \(T,(k_1E_1+k_2E_2)/|k|\) rotates uniformly at speed \(|k|\), which gives the asserted pure rotation about the corresponding axis. This argument also shows for a general diagonal \(dy^2+G_{ss}(s,y)\,ds^2\) that the signed longitudinal speed at all \(s\) must belong to the same transverse linear span of \(1,w_1(y),w_2(y)\) whenever the full \(y\)-circles are planar.

On the actual [Hu opening](./R940-the-half-opened-Hu-cylinder-forces-a-curvature-excess-on-a-causal-sector-for-every-C2-exact-isometric-ramp.md), the frozen metric on the elbow has this warped form in initial transverse arclength. If the literal near face is \(\Gamma_t(s)+y e_z\), its longitudinal material orbit has unit speed and curvature \(k(1-t)/(1-t+t e^{6s})\), which is nonconstant at each strict intermediate time. Thus a global exact realization of this elbow at such a phase must have a nonplanar complete transverse section. This remains true with completely free planes for the sections and with arbitrary \(C^1\) motion of their plane curves. It is compatible with the [positive-width finite-error moving strip](./R940-an-explicit-terminal-Hu-face-and-two-positive-width-shoulders-meet-one-ppm-and-every-local-and-ordinary-foot.md). A quantitative lower bound for the full closed-section model at one specified nonzero tolerance needs an additional estimate.
