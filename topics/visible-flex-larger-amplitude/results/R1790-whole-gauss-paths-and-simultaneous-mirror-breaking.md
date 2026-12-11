# R1790. Whole-sphere Gauss paths with the endpoint curvature bound require simultaneous loss of both vertical mirrors

For **each** of the four pairs in [R1751](R1751-two-sided-reach-on-four-pairs-of-closed-isometric-jacobi-spheres.md) we connect the actual outward shape operators by continuous self-adjoint fields for the one fixed full first form $g$. They satisfy the exact Gauss equation everywhere, preserve the pointwise larger of the two endpoint operator norms as an upper bound, and have independent integer choices of turning at the two poles. They can be chosen smooth off the two poles. These are tensor paths. The Codazzi equations, spatial realization and intermediate normal tubes are additional requirements.

Conversely **every** exact strongly spatially $C^2$-continuous isometric motion between the ends, even with arbitrary rigid placements, must break both material vertical mirrors at once on an open interval. At one common time on any chosen sufficiently small polar circle, each reflected trace-free direction has a full antipodal discrepancy somewhere on the circle. This conclusion allows arbitrary time regularity and any choice of moving spatial mirror planes.

## A path criterion for the pointwise Gauss equation

On an oriented Riemannian surface write a self-adjoint field $S=hI+Z$ with $h=\operatorname{tr}(S)/2$. In a positive orthonormal frame the trace-free part has complex representative $z=(S_{11}-S_{22})/2+iS_{12}$. Then
$$
              h^2-|z|^2=K,\qquad \|S\|=|h|+|z|.
$$
For any two fields with this same determinant, a continuous path of such fields exists if and only if

* on $K>0$ the signs of $h$ agree,
* on $K<0$ the unit ratio $(z_1/|z_1|)/(z_0/|z_0|)$ has a continuous real argument.

The ratio is globally defined because both coefficients acquire the same phase under an oriented change of frame. Necessity follows from the sign and the homotopy lifting property for the exponential covering, starting at angle zero. To prove sufficiency first contract each field toward minimum norm. On $K\ge0$ scale $Z$ by $1-u$ and choose the original sign of $h$ times $\sqrt{K+(1-u)^2|z|^2}$. At zero input set the output zero. On $K<0$ scale $h$ by $1-u$ and keep the direction of $z$ with magnitude $\sqrt{(1-u)^2h^2-K}$. The formulas agree at $K=0$ by continuity. At $u=1$ connect by rotating only on $K<0$ through the chosen lifted angle, where the magnitude is $\sqrt{-K}$. The latter vanishes at the boundary, so no boundedness or extension of the lift at that boundary is needed. Follow the other contraction in reverse. Each contraction decreases the pointwise operator norm and the connecting rotation has minimum possible norm. On a compact surface this is a path in the uniform topology.

## Directed separation for the four full inputs

Use the physical functions in [R1739](R1739-preserving-two-low-modes-while-changing-the-closed-reference.md), with $L=.78,\ e_8=.000035$, the two values of $s$, two values of $e_2$ and setting 43. Put $P_\pm=X\pm Y$, $S_0,S_1$ their outward shape operators. Write $\widehat B$ for the potential in that result. The [new calculation](../scripts/r1790-split-the-gauss-fields.py) gives the following inequalities. In the notation of the directed [R1751 module](../scripts/r1751/endpoint_normal_tubes.py), $\mathcal B=n\,\mathrm{II}/r^2$ where $n=|P_q\times P_y|/r^2$. Columns give strict lower bounds on $-\mathcal B_{qq}$ for $0\le y\le c$, lower bounds on $\det\mathcal B$ at $y=c$, and upper bounds on $\widehat B$ on $[c,8]$. The first two hold for both signs on the entire circle.

|case|$s$|$e_2$|$512c$|angular|determinant|potential|slabs|depth|
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|0|.12|.323|902|.000488|.732|−1.99|155|2|
|1|.12|.330|903|.000128|.734|−1.99|230|4|
|2|.32|.323|901|.000276|.459|−1.50|143|2|
|3|.32|.330|902|.000410|.460|−1.50|180|3|

First the [R1739 position routines](../scripts/r1739/deformed_two_eight_geometry.py) suggest a cut on 4097 radial nodes restricted to $y<3$ and 320 angles. Only the directed test is used in the proof. It integrates from zero with the order-ten Taylor enclosure of R1751, initial slabs of at most $1/64$, with adaptive halving and outward angular intervals on 96, 384, 1024 or 2048 cells per quadrant. It uses the enclosed endpoint values at the cut and checks the potential separately on intervals of length $1/512$. Symmetry supplies the remaining quadrants and the southern half.

On $y\ge8$, $T=\tanh(\sqrt{s}y)>.99$ and $1-T^2<.02$. The two elementary bounds $|\phi'|\le6y e^{-y^2/7}$ and $|\phi''|\le40(1+y^2)e^{-y^2/7}$ from the Gaussian widths give $|\Delta|<1$ already there by the formula of R1739. Hence $\widehat B=(1/2+d/4)(1-T^2)-T^2/s+\Delta/60<0$ throughout the remaining tail.

Thus both angular curvatures are strictly negative on $|y|\le c$, and the two cuts have $K>0$. For $|y|\ge c$ away from the poles the **sum** of the two outward second forms is negative definite. To see this, the rotational $X$ has mixed entry zero, negative angular entry and meridian coefficient of the sign of $\widehat B$ since $r''z'-z''r'=rz'\widehat B$ with $z'>0$. Write $dY=W\times dX$ using the common infinitesimal bending. Differentiating gives $W_i\times X_j=W_j\times X_i$ and hence $W_i$ is tangent to $X$. The two unnormalized normals divided by the area density of $X$ are
$$
 N\pm W\times N+W(W\cdot N)
$$
with $N$ the unit normal of $X$. They have equal lengths. Dot them into $X_{ij}\pm(W_i\times X_j+W\times X_{ij})$ and sum. The result is $2(1+|W|^2)N\cdot X_{ij}$, proving the definiteness assertion.

## A whole path smooth at each regular latitude

On $K>0$ both endpoint forms are negative definite. In the central band this follows from the angular sign. On the caps a positive definite endpoint would force the negative of the other endpoint to be strictly larger in the positive definite order, impossible at equal determinant. At $K=0$ away from the poles each form is nonzero negative semidefinite. Indeed the central angular sign suffices, and on the caps one can test the sum on the kernel of the other form.

On the central $K\le0$ region choose the first orthonormal vector along the angular tangent. Each $z_i$ avoids the nonnegative real ray since otherwise the first vector realizes the largest eigenvalue, which is nonnegative. Subtract the two arguments in $(0,2\pi)$. On each cap at $K\le0$ off the pole, the ratio of the two directions avoids $+1$. Otherwise the two forms have a common maximizing direction with nonnegative value for both, contradicting the strict sign of their sum. Take the argument of the ratio in $(0,2\pi)$ there, with an arbitrary extra $2\pi n$ independently on each cap. Because the cuts have $K>0$, these prescriptions are compatible. This proves the path criterion on the actual spheres.

Here is a more regular interpolation. On $K\le0$ away from the poles take the lifted angle $\beta$ just constructed and set
$$
 h_t=(1-t)h_0+t h_1,\qquad
 z_t=\sqrt{h_t^2-K}\,(z_0/|z_0|)\exp(it\beta).
$$
It has the endpoint bound by monotonicity in $|h|$. The same prescription extends smoothly to an open neighborhood of the nonpolar zero set. Indeed $z_i\ne0$ there, both endpoint traces are negative and the angular cuts remain disjoint, so $h_t^2-K>0$ for every $t$ in a neighborhood of each point. On $K>0$ interpolate the trace-free tensors linearly and take $h=-\sqrt{K+|z|^2}$. In the overlap inside $K>0$ blend the two trace-free tensors with a smooth spatial cutoff and recalculate this negative root. This preserves both ends and the norm bound by convexity of the disk in $z$ and monotonicity of $\sqrt{K+|z|^2}+|z|$. One may use a smooth partition on the twice punctured surface subordinate to these two open regions. The endpoint shape operators vanish at the poles, so the bound gives joint continuity there by extending by zero. This last construction does not force an open elliptic patch to become umbilic at a middle time.

## The polar obstruction to preserving either vertical mirror

In the horizontal coordinates $\xi=(r\cos q,r\sin q)$ of the reference meridian near the north pole, let $l=|\log r|$. In a common orthonormal frame tending to the coordinate vectors,
$$
 S_0=\frac{d_*}{l}\begin{pmatrix}1&0\\0&-1\end{pmatrix}+o(l^{-1}),
 \qquad S_1=-\frac{d_*}{l}\begin{pmatrix}1&0\\0&-1\end{pmatrix}+o(l^{-1}),
 \qquad d_*\ne0 .                                                    \tag{3}
$$
To check the differentiated orders, put $k=1/\sqrt{s}$. From R1751, $H\sim a_0 y$, $G\sim c e^{ky}$, and $\widehat f_2 e^{2ky}$ tends to a positive constant. Thus $r_y/r\to-k$, $l\sim ky$ and the coefficient of $r^2\cos(2q)$ in the second-mode height is
$$
 \frac{e_2 G^2\widehat f_2}{LH}
 \left(\frac{G'}G-\frac34\frac{H'}H-\frac{\widehat f_2'}{4\widehat f_2}\right).
$$
It is a nonzero constant times $1/l$ to leading order, the bracket tending to $3k/2$. Its first two scaled radial derivatives are $o(1/l)$ by the ODEs and the exponentially decaying potential remainders. The mean height differs from its pole limit by $O(r^2/l^2)$, the eighth mode is $O(r^8/l^7)$ and the horizontal departure from $\xi$ is $O(r^3/l^3)$ with two scaled derivatives, as in [R1735](R1735-two-low-jacobi-modes-and-a-positive-curvature-obstruction.md). Taking two Cartesian derivatives yields (3) uniformly in $q$. Equatorial reflection transfers the result to the south. In particular all sufficiently small punctured polar neighborhoods have $K<0$.

Fix one full circle there. For **any** continuous Gauss path write $u_t=z_t/|z_t|$ using its own trace-free part. Lift $u_t/u_0$ to $\exp(i\theta(t,q))$ with $\theta(0,q)=0$. This is possible on the whole time cylinder and is independent of the chosen frame. By (3), shrinking the fixed circle if necessary, the terminal ratio lies uniformly in the open left semicircle. Its lift stays in a single interval
$$
 (\pi/2+2\pi n,3\pi/2+2\pi n)
$$
on that circle. In fact its angular average is $\pi+2\pi n$: either endpoint mirror conjugates the ratio, and raw angular measure is invariant under each mirror. Hence at some common time the angular average of $\theta$ is $\pi/2$ or $-\pi/2$.

Consider separately the two material reflections $J:q\mapsto -q$ and $J:q\mapsto\pi-q$. At that very same time the continuous function
$\theta(t,Jq)+\theta(t,q)$ has mean $\pi$ or $-\pi$, so attains it. Since $J$ reverses orientation and preserves $S_0$, the normalized trace-free tensors of $J^*S_t$ and $S_t$ are antipodal at that label. In particular
$$
 \max_q\|J^*S_t-S_t\|\ \ge\ 2\min_q\sqrt{-K(q)}>0
$$
for each of the two mirrors, allowing different witnessing labels. The inequality follows from $|z_t|\ge\sqrt{-K}$ and the trace-free part being bounded by the operator norm. Both discrepancies persist on an open interval. An ambient realization of a material symmetry of a closed embedded surface preserves its outward second form even for an improper rigid motion. Thus allowing the choice of mirror to change with time cannot suffice. This obstruction is for exact Gauss paths and makes no numerical error-floor assertion.

## Reproduction

Run the linked script with HIGHER_POWER equal to the case number, the two linked Python modules in the working directory, Python 3.12, python-flint 0.8.0, NumPy 2.2.6 and SciPy 1.15.3, single-threaded BLAS. Each [original job](https://github.com/Rogerhu12/math-research-public/actions/runs/48707194342) accepted its first proposed cut. The untracked gauss-homotopy.json stores the sampled regions, attempts and directed bounds with endpoint state.

|case|job|bytes|SHA-256|
|---:|---:|---:|---|
|0|149721240306|591|927ccd306153673fe6ec8c2d51e9b45e6a1930381b6f44a85a7fbb86b466f6f6|
|1|149721240654|592|b59aa0c48496217a5612450638befcb822924c1d33cb2e82e637d316fe3e623e|
|2|149721240214|591|3da6524bc5f4f9766d2c6a3461f9621358d87a2c18f630c564a8d61aa0792461|
|3|149721240282|594|85c5a66a8d0e0b51de17be8227f62bbff47349d33bc2fcd9ed7c587542e7f064|
