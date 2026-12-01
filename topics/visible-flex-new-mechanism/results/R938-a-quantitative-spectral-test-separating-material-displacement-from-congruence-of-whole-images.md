# A quantitative spectral test separating material displacement from congruence of whole images

Let $Y_0,Y_1$ embed a connected closed smooth material surface $M$ into $\mathbb R^3$, with both reaches at least $\tau>0$. Let $g$ be one fixed intrinsic reference metric. Suppose $\ell_i^2g\le Y_i^*g_{\mathbb R^3}\le u_i^2g$ with $\ell_i>0$. A collection of eigenspaces of the scalar Laplacian of $g$ gives a quantitative test for the following implication: if the two whole images are within $\epsilon$ after an arbitrary Euclidean motion, then their **labelled** discrepancy modulo Euclidean motions has an upper bound. An independently obtained larger labelled lower bound therefore certifies image separation. The test accommodates multiple eigenvalues and both ambient handednesses. A spectral gap alone supplies no positive separation without the final spatial comparison.

## A whole-image near correspondence on material points

Fix $0<\epsilon<\tau$. Write $\eta=\epsilon/\tau$ and
$$ s=2\sqrt{2\eta}+2\eta+\sqrt2\,\eta^{3/2}.$$
Assume $s<1$. If an ambient isometry puts the two compact images within Hausdorff distance $\epsilon$, first apply it and write the resulting images as $\Sigma_0,\Sigma_1$. Let $\pi_i$ denote the nearest projection in the open $\tau$-tube of $\Sigma_i$. Then $\pi_0:\Sigma_1\to\Sigma_0$ is a diffeomorphism with singular values between $\sqrt{1-s^2}/(1+\eta)$ and $1/(1-\eta)$.

Indeed for $p\in\Sigma_1$ and $q=\pi_0(p)$ fix a unit tangent $v$ at $p$. Travel intrinsic arclength $a=\sqrt{2\epsilon\tau}$ on $\Sigma_1$ from $p$ in that direction, along a unit-speed geodesic. Its ambient endpoint differs from $p+av$ by at most $a^2/(2\tau)$ because its normal acceleration is bounded by $1/\tau$. Choose a point of $\Sigma_0$ within $\epsilon$ of that endpoint. Its distance from $q$ is at most $a+2\epsilon$. Both tangent-ball inequalities at $q$ imply
$$ a|n_0(q)\cdot v|\le (a+2\epsilon)^2/(2\tau)+2\epsilon+a^2/(2\tau).$$
Dividing gives $s$. In normal coordinates the differential of nearest projection is the tangent projection followed by $(I-dS_0)^{-1}$, with $|d|\le\epsilon$ and $\|S_0\|\le1/\tau$. This gives the singular bounds and a local diffeomorphism. Compactness gives a covering onto the connected target. The maps $\pi_0,\pi_1$ are homotopy inverses: the straight segment from $x\in\Sigma_i$ to $\pi_i\pi_{1-i}(x)$ stays within $\epsilon$ of $\Sigma_i$ since its endpoints are on $\Sigma_i$ and their distance is at most $2\epsilon$. Project that segment to obtain the homotopy. Thus the covering has one sheet.

Pulling this correspondence back to $M$ gives an $L$-bi-Lipschitz diffeomorphism $\psi$, where it suffices to take
$$ L=\max\left\{1,\frac{u_1}{\ell_0(1-\eta)},
            \frac{u_0(1+\eta)}{\ell_1\sqrt{1-s^2}}\right\}. $$
At every material point $x$ the aligned $Y_1(x)$ lies within $\epsilon$ of $Y_0(\psi x)$.

## What a near isometry can do to a whole eigenspace

For an eigenvalue $\lambda>0$ of $-\Delta_g$ take its entire eigenspace, with a real orthonormal basis arranged as the coordinate vector $U=(u_1,\ldots,u_m)$. Here norms and orthogonality use the unnormalized area measure of $g$. Define
$$
 C=(L^2-1)L\sqrt{\lambda+\lambda^2}\ 
       \sup_{\mu\in\operatorname{spec}(-\Delta_g),\,\mu\ne\lambda}
             \frac{\sqrt{1+\mu}}{|\mu-\lambda|},
 \quad
 b=\max\{L-1,\,1-\sqrt{(L^{-2}-mC^2)_+}\}.
$$
There is one $O\in O(m)$ such that
$$ \|U\circ\psi-OU\|_{L^2(M;\mathbb R^m)}
                  \le E=\sqrt{m(C^2+b^2)}. \tag{1}$$

To prove this, put $\tilde g=\psi^*g$ and $v=u_j\circ\psi$. The singular values of $d\psi$ range from $1/L$ to $L$, so its area density relative to $g$ lies in $[L^{-2},L^2]$. In dimension two the energy tensor for $\tilde g$, including its area density, has eigenvalues $\sigma_1/\sigma_2,\sigma_2/\sigma_1$, also in $[L^{-2},L^2]$. The exact weak eigenfunction identity for $\tilde g$ consequently gives for every test $f$
$$
 |\mathcal E_g(v,f)-\lambda(v,f)_g|
 \le (L^2-1)L\big(\sqrt{\lambda}\sqrt{\mathcal E_g(f,f)}+
                           \lambda\|f\|_2\big).
$$
Here $\|v\|_2\le L$ and $\mathcal E_g(v,v)\le L^2\lambda$. Take the dual norm for $\|f\|_2^2+\mathcal E_g(f,f)$ and expand in the full spectrum of $g$. This bounds the component of $v$ perpendicular to the chosen eigenspace in $L^2$ by $C$. If $P$ is orthogonal projection onto it, the Gram matrix of the $m$ projected functions has spectrum in $[(L^{-2}-mC^2)_+,L^2]$. Indeed the Gram matrix before projection lies between $L^{-2}I$ and $L^2 I$, and the discarded Gram matrix is positive with trace at most $mC^2$. Taking a polar factor of the projected coefficient matrix, completed to an orthogonal matrix even at deficient rank, proves (1) by orthogonality. For a simple eigenvalue this leaves just a sign. At a multiple eigenvalue all orthogonal transformations in that block must be allowed.

Put $m(r)=\inf_{x\in M}\operatorname{area}_g B_g(x,r)>0$, and take $K=\sup_M\|dU\|_{\rm op}$. The left side of (1) is an $(L+1)K$-Lipschitz vector field in the sense of differences of its values in the fixed Euclidean output space. Integration over a ball centered at a point of maximum therefore yields the pointwise error bound
$$ e_\lambda=\inf_{r>0}\left[(L+1)Kr+\frac{E}{\sqrt{m(r)}}\right]. \tag{2}$$
The argument requires no derivative of the metric defect. The eigenvalues, eigenspaces, gradient norms and areas used for a numerical certificate need valid bounds for the specified fixed material.

## A comparison which retains all possible material symmetries

Choose any finite collection of whole eigenvalue blocks. For a tuple $\mathbf O=(O_\lambda)$ form the material relation
$$
 \mathcal R_{\mathbf O}=\{(x,y):\ |U_\lambda(y)-O_\lambda U_\lambda(x)|\le e_\lambda
              \ \text{for every chosen block}\}.
$$
Tuples whose relation projects non-surjectively to either copy of $M$ can be discarded. For the remaining tuples set
$$
 B=\sup_{\mathbf O}\ \inf_{G\in E(3)}\
       \sup_{(x,y)\in\mathcal R_{\mathbf O}}|Y_0(y)-G Y_0(x)|.
$$
The actual near correspondence belongs to one retained relation at every $x$. Composing the alignment of the two whole images with an ambient isometry from the inner infimum gives $\delta_{\rm mat}\le\epsilon+B$. The contrapositive is a quantitative lower test for $\delta_E$ at these particular two times. If $\delta_{\rm mat}$ is defined as a supremum over all times, use the actual material lower witness at the two tested times. Compact images attain their best Hausdorff alignment after translational minimization since escaping translations cannot minimize. Thus a strict excess over $\epsilon+B$ rules out $\delta_E\le\epsilon$ for these images.

In a finite enclosure, replace each relation by an outer cover of material box pairs and bound the displayed spatial differences from above throughout those pairs for one chosen ambient isometry per retained orthogonal cell. Choosing a single orthogonal cell or a single sign without ruling out the alternatives does not prove image separation. At exact coincidence and exact common metric, the construction gives the usual block action of an intrinsic isometry. The quantitative estimate also applies when the finite reference has nonzero but controlled first-form error. It does not assume that an intrinsic symmetry of $g$ is induced by an ambient symmetry of $Y_0$.
