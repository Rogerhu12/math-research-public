# R1240. Infinite rank of the physical two-rim derivative on a nonflat macroscopic band

**已证明（限定范围）。** 一个真实非平宏腰的固定材料角两口二次型返回具有无限秩，并有任意有限测量的局部非线性右逆；完整函数空间onto、帽迹可达和两帽共同metric均未由此证明。

Starting from R1228 we construct a nonflat rotational band metric and a genuinely nonaxisymmetric periodic realization with the full macroscopic material clock. At this state the terminal angular and mixed second-form functions have an infinite-rank derivative with respect to one radial input function, even when both end metrics are fixed on open collars. There are nonlinear submersions to appropriately chosen finite sets of terminal measurements of every finite size. This result differentiates the actual two-dimensional Gauss–Codazzi propagation, as opposed to identifying a comparison scattering matrix with its return.

## A controlled middle circle and a different intrinsic metric

Start on the R1228 ellipse band, with intrinsic angular radius $f$, true width $L=1.85$, and the small R1228 amplitude interval used for its comparison movie. Write $s=w-L/2$ and use the notation of R1239 for the original angular label $v$, $q=q_0(v)+wp(v)/f$, $n=X\times Y$, and $c(v)=D\,II_{qq}/f^2>0$, where $D=\partial_v(q_0+wp/f)$. Each $c$ is analytic and quarter-periodic, $p(v+\pi/2)=-p(v)$, and the physical frame satisfies
$$
 X_v=-fc p\,n,\qquad Y_v=fc\,n,\qquad n_v=fc(pX-Y).
$$
The ruling $X+pY$ has strictly positive axial component, bounded away from zero by the R1228 certificate at terminal amplitude and by continuity on the small amplitude interval. All the original functions have a uniform holomorphic strip about the real angle and $D,c$ are nonzero on a reduced strip. Choose $d_*>0$ less than one quarter of that strip width.

For a large positive integer $N$ set $\gamma=\exp(-4N d_*)$ and replace the density by
$$
 c_*(v)=\lambda\, c(v)\big(1-\gamma\cos(4Nv)\big).                 \tag{1}
$$
Keep the original clocks, hence $p$ and the middle value $D_m=q'_0+Lp'/(2f)$, unchanged. On the real circle the multiplier before normalization converges to one with every fixed number of derivatives. The new density is positive there. Its zero $v_*=i\operatorname{arcosh}(1/\gamma)/(4N)$ is simple and tends to $id_*$. For large $N$ the original $c(v_*)$ and $D_m(v_*)$ are nonzero.

To choose the real multiplier $\lambda$, integrate the frame equations with $c_*$ over a quarter. In a fixed spatial frame the quarter isometry's linear part is the ending frame times $\operatorname{diag}(-1,1,1)$ times the transposed initial frame. Call it $H$. At the original field it is the horizontal quarter rotation combined with axial reversal, with trace $-1$. The partial derivative of this trace under multiplication of the density is nonzero. Indeed the body angular velocity in the $v$ equation is $fc(1,p,0)$, with spatial vector $fc(X+pY)$. The differentiated terminal rotation under the overall multiplier has spatial angular increment equal to the integral of that vector over the quarter, by variation of the rotations. Since $-H$ is a proper quarter rotation at the reference, the derivative of its trace is a nonzero signed factor times the axial component of this integral. The integrand's axial component is strictly signed on the quarter. The scalar implicit theorem, applied to the density in the uniform norm, therefore solves $\operatorname{tr}H=-1$ for $\lambda$ close to one, continuously and uniformly over the chosen amplitude interval. This factor preserves the simple zero.

A real orthogonal $H$ of determinant $-1$ and trace $-1$ has eigenvalues $-1,i,-i$. The clock relations and quarter symmetry of (1) give the corresponding relation on the whole frame by uniqueness. The ruled position is $\Gamma_0(v)+w(X+pY)$ with $\Gamma'_0=fq'_0Y$. Matching lower and upper ends after a quarter has constant translation error because their angular derivatives agree under $H$; the $w$ derivatives transform with the required sign because $X+pY$ goes to the negative of its $H$-image. The affine quarter map has a unique center and its fourth power is the identity, translations included. The middle position and frame close with the actual labels. The change is small in $C^2$ on the enlarged physical band: the frame ODE and the world two-jets use the changed density and fixed clocks.

Keep one such finite $N$. Choose an even smooth cutoff $\chi(s)$ equal to one near zero and zero in the end collars. Set
$$
 r(s)=f+\tfrac12 u_*s^2\chi(s),\qquad 0<|u_*|\text{ sufficiently small}.       \tag{2}
$$
At the middle $r=f$ and $r'=0$. Prescribe the closed middle position and its frame from (1). The initial mixed and angular second-form entries are unchanged, so $z=M/C=-p$, $J=D_m$ and $d=CJ=c_*$. The $ss$ entry is given by $(M^2-r''/r)/C$ and changes at this middle circle. No flat patch crossing it is prescribed. These data are consistent with both tangential frame derivatives on the circle. Reflection of the arms preserves the even metric and the genuine middle data, including the new $ss$ entry.

R1239's full nonlinear system in the transported angle is
$$
 q_s=-z/r,\quad J=q_v,\quad
 z_s=-\frac {u}{r^2d}(J/d)_v-\frac{r'}r z(1+z^2-uJ^2/(rd^2)),\quad
 d_s=\frac{r'}r d(z^2-1-uJ^2/(rd^2)),\qquad u=r''.                \tag{3}
$$
On a reduced real-centered complex strip $c_*$ is nonzero. The shrinking-strip estimate of R1239 covers both complete arms: it requires $J,c_*$ bounded away from zero, the periodic entering frame, and small $r-f,r',r''$. It does not require $r''(0)=0$. Choose $|u_*|$ after $N$. This existence strip stays **away from** $v_*$. Only meromorphic *initial time derivatives* will be evaluated near that zero.

The real angular inverse exists throughout. Frame and position development has identity monodromy as in R1239, and even reflection gives the two arms. Close comparison surfaces using the same small amplitude interval and quarter material clock as R1228–1239. First choose $N$ large enough for the strict $C^2$ margins of the old marked comparison spheres, then choose $u_*$ small after the analytic strip is fixed. The actual Cartesian collar extension and compact signed-normal-product argument of R1239 apply to the successive changes. In particular one can preserve $D_0<3.70$, reach $>.400$ at all phases, registered material displacement $>.810$, and $\delta_E>0$. There is a common band metric across this movie; the positions and frames at both ends are the actual outputs.

## What the derivative measures

Fix the terminal R1228 amplitude for measuring rank and propagate from $s=0$ to $s_e=L/2$. The scalar variation is an increment $g(s)$ to $u=r''$ supported in $(0,a)$ on which the baseline $u=u_*$ is constant. Reflect the control evenly onto the second arm. To preserve both end collars impose
$$
 \int_0^a g(s)\,ds=0,\qquad \int_0^a s\,g(s)\,ds=0 .                \tag{4}
$$
The metric change is applied identically at all phases of each resulting movie.

Augment (3) with the two states $r,r'$. It is affine in $u$; let $G$ be its coefficient of $u$. The response kernel at station $\tau$, pulled back by homogeneous linearized propagation to the common initial station, is
$$
 \mathcal V(\tau)=\mathcal U(0,\tau)G(x(\tau)).
$$
The ordinary derivative for a smooth control is the forward propagation of $\int\mathcal V(\tau)g(\tau)d\tau$. A column $G$ at a single time denotes this response kernel; no delta distribution is used as a physical metric. For the actual material terminal rows one either uses fixed angular coordinates throughout, or projects the transported variation to them. In particular
$$
 \delta z_{\rm fixed}=\delta z-z_v\,\delta q/J .                     \tag{5}
$$
Taking fixed angle commutes with homogeneous propagation once pure changes of the auxiliary transported label are identified; (1) of R1239 characterizes the physical evolution independently of that label.

Use the periodic analytic Fourier algebra of R1239 on strips interior to its existence strip. For the homogeneous differentiated (3) the coefficient matrix on differentiated unknowns has the same $O(\sqrt{|u_*|})$ norm after the fixed R1239 rescalings, with constants depending on $N,\chi$. A variation multiplying a derivative of the baseline is a zeroth-order term bounded on a smaller strip. The scalar tangent components for $r,r'$ likewise enter as zeroth-order sources. Integrating in either direction gives the same decreasing-strip estimate, with a Gronwall factor. Choose $|u_*|$ small enough that the total loss over several full crossings is smaller than any preassigned fraction of the positive strip gap. Passing to the physical angular coordinate at an endpoint uses $J>0$ and the holomorphic inverse on a smaller strip about the real angle. For repeated crossings one can use the common reference $v$ in the volume, convert at each end, and restrict the strip again. Thus the homogeneous physical evolution is injective on these data and has a reverse on its image; the variation-of-constants identity holds after restriction to a smaller strip. In particular the terminal $(r,r',C,M)$ determine their homogeneous initial variation uniquely. No backward estimate on one undiminished analytic strip is required.

Near $s=0$ the baseline control is constant and the entering data are analytic. Every one-sided time derivative of $\mathcal V$ at zero is obtained by finite differentiation of the direct and inverse evolutions. This follows also by the local analytic Cauchy theorem on smaller strips. Each derivative at the initial station is a differential expression in the angular data involving finitely many angle derivatives and divisions by $r,J,d$. Hence it continues meromorphically to a neighborhood of $v_*$, although the full time-dependent field was only evolved on the narrower real-centered strip. The same applies to (5).

## A finite-jet calculation at the complex zero

Set $c_1=c_*'(v_*)\ne0$ and $J_*=D_m(v_*)\ne0$. Use a small scaling variable $\delta>0$ and write
$$
 v=v_*+\delta y,\quad s=\delta^2 t,\quad q=q_m(v_*)+\delta Q_0,\quad
 z=Z/\delta,\quad d=\delta D_0,\quad r=f+\delta^4 S_0,\quad r'=\delta^2 T_0 .
$$
Differentiation of $r=f+\delta^4 S_0(t)$ in $s=\delta^2t$ gives the indicated last power. Hence $(S_0)_t=T_0$ and $(T_0)_t=u$. The subscript on $Q_0,D_0,S_0,T_0$ designates scaled variables, not their initial values. The independent control $u(\delta^2t)$ is unscaled. We have $J=(Q_0)_y$. Directly from (3),
$$
 \begin{aligned}
 (Q_0)_t&=-Z/r,& J_t&=-Z_y/r,\\
 Z_t&=-\frac{u}{r^2D_0}(J/D_0)_y
       -\delta^2\frac{T_0 Z}{r}
               \big[\delta^2+Z^2-uJ^2/(rD_0^2)\big],\\
 (D_0)_t&=\delta^2\frac{T_0 D_0}{r}
               \big[Z^2-\delta^2-uJ^2/(rD_0^2)\big].
 \end{aligned}                                                       \tag{6}
$$
On a fixed complex neighborhood of $y=1$ the scaled initial data, with all their fixed-order $y$ derivatives, tend to
$$
 (Q_0,J,Z,D_0,S_0,T_0)=(J_*y,J_*,0,c_1y,0,0).
$$
In particular the limiting denominators $f,c_1y,J_*$ do not vanish there. Equations (6), the equations for their differentials and the backwards variational equations have coefficients regular in $\delta$ near zero at the entering station. Consequently **every fixed order** initial $t$ derivative of the pulled-back response kernel converges to that for $\delta=0$. To justify this without a uniform complex propagation radius, calculate each derivative by the product, quotient and chain rules from the preceding finite jets, starting with the identity derivative of the flow at zero; the derivative of its inverse follows by differentiating their product. Every denominator in the resulting finite expression is a power of one of those three nonzero initial quantities. The two terms with an explicit $\delta^2$ in (6) therefore cannot contribute at leading order, even after the prescribed finite number of time differentiations. This is a scaled calculation of initial derivatives, not a solution for all time through a complex pole.

In the limiting equations $D_0=c_1y$ is constant in time. Variations of $u$ can affect $T_0,S_0$ but these variables have no feedback into $(J,Z)$ at $\delta=0$. With $u=u_*$ the limiting subsystem for $(J,Z)$ is linear with matrices of differential operators
$$
 A=\begin{pmatrix}0&P\\ u_*Q&0\end{pmatrix},\qquad
 B=\begin{pmatrix}0&0\\Q&0\end{pmatrix},\qquad
 P=-\partial_y/f,\qquad Qh=-\frac1{f^2c_1 y}\partial_y\frac{h}{c_1 y}.
$$
Here $B$ is the coefficient matrix of the scalar control. The limiting interaction vector is the Taylor germ of $e^{-tA} B e^{tA}(J_*,0)$; only finitely many terms of these expressions are needed for each derivative. For derivative number $2k$ its $Z$ component is
$$
 b_k u_*^k Q(PQ)^k J_* ,\qquad
 b_0=1,\qquad b_k=2^{2k-1}\quad(k\ge1).
$$
Indeed only even powers on the right of $B$ survive. Each surviving binomial term has the same sign at even order and the same operator product. For an exponent $l\ge0$,
$$
 Qy^{-l}=\frac{l+1}{f^2c_1^2}y^{-l-3},\qquad
 PQy^{-l}=\frac{(l+1)(l+3)}{f^3c_1^2}y^{-l-4}.
$$
This gives a nonzero multiple of $y^{-4k-3}$ for every $k$, since $u_*$ and $J_*$ are nonzero.

The physical-to-scaled weights for the kernel include the measure of the control interval. In fact $ds=\delta^2dt$ and $Z=\delta z$. Therefore its $Z$ component after scaling is $\delta^3$ times the $z$ component of the original kernel at $(\delta^2t,v_*+\delta y)$. Its $2k$th time derivative acquires the further factor $\delta^{4k}$. Apply (5) at the *initial* station after reverse propagation. In scaled variables its correction is $Z_y\,\delta Q_0/J$, where here $\delta Q_0$ denotes the variational component for the scaled angular coordinate. $Z_y$ at the initial station tends to zero and the corresponding scaled kernel jets in $Q_0$ have finite limits by (6). Consequently, writing $W_k(v)$ for the fixed-angle $z$ component of the initial representative of $\partial_\tau^{2k}\mathcal V(0)$, expressed as a function of the original $v$, we have
$$
 \lim_{\delta\to0}\delta^{4k+3}W_k(v_*+\delta y)
       = b_k u_*^k Q(PQ)^kJ_* \ne0 .                               \tag{7}
$$
Thus $W_k$ has a pole of order precisely $4k+3$ at the same $v_*$. This is a meromorphic order, not an estimate of the corresponding Fourier coefficient size on the real circle. Distinct orders imply linear independence over the reals on the actual circle, by analytic continuation. A common regular real reparametrization $v\mapsto q_m(v)$ of the initial circle leaves independence unchanged.

## Rank at the physical exit and nonlinear finite measurements

The span of the actual reachable terminal variations is infinite dimensional. Otherwise it would lie in a fixed finite-dimensional closed subspace, and reverse homogeneous evolution followed by (5) would place all initial representatives in a finite-dimensional subspace on a sufficiently small common strip, or in real $L^2$ there. Smooth approximate identities supported in $(0,a)$ recover each kernel value there by continuity. Right limits and successive finite differences recover its initial time derivatives. These must lie in the same finite-dimensional closed subspace, contrary to (7). This argument first allows arbitrary compact $g$; no actual nonsmooth control or complex input is required.

Condition (4) has codimension at most two on the real smooth controls. Restricting a linear map with infinite-dimensional image to such a subspace still gives infinite-dimensional image. At the exit the scalar variations of $r,r'$ now vanish. Since $C>0$, $(z,C)$ and $(M,C)$ are equivalent tangent variables there. Thus it is really the pair of full material-angle second-form functions that has infinite rank after this restriction, without counting any position, frame, metric parameter or auxiliary relabeling as another independent output. Reflection gives the companion functions at the opposite end on the *same* symmetric field. The two ends related by this reflection are not claimed independently controllable.

For each given $j$ choose $j$ smooth real controls in (4) whose terminal pairs are linearly independent and test against those pairs in the real angular $L^2$ inner product on the two rows. The resulting $j$ by $j$ Gram matrix is positive definite. On this $j$-parameter radial family the whole nonlinear solve is smooth in the parameters by the complex-parameter, shrinking-strip construction. The ordinary inverse function theorem gives actual independent adjustments to these $j$ measurements in an open neighborhood of their original values. The controls are integrated twice from the middle and reflected; by (4) both end collars retain exactly their old metrics. The open geometry margins persist after restriction to a sufficiently small parameter ball. For each chosen radial profile the corresponding band metric is fixed across the whole material movie. Neither the size of the adjustment ball nor the inverse norm is asserted uniform in $j$.

As a map from scalar $L^2(0,a)$ controls to real angular $L^2$ pairs the differentiated output kernel is continuous and bounded on the finite time interval and angle circle, by the above analytic propagation. Its integral operator is compact. Infinite rank does not supply a bounded right inverse on that entire space, a description of the precise reachable range, or a proof that a prescribed cap trace belongs to the range. R1239 exhibits exact rank one for compact radial changes at the original flat reference. Equation (7) shows that one actual nonzero meridional acceleration and an admissible nonaxisymmetric entering density give a different return on the complete macroscopic comparison band. Matching a common metric on the closed caps, controlling all phases of that weld, and retaining the geometric margins on such a solution remain open.
