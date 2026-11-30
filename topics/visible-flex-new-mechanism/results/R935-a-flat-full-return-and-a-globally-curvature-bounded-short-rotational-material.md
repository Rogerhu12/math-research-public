# A pointwise short R937 material with a flat full return and a global Gaussian curvature bound

Use the actual R937 cylinder and asymmetrically folded rim with the fixed shape parameters $(1/80,1/400,1/640)$. Keep the two stationary marked disks and the phase registration on both rims. In the active core use its original angular label $p$ in radians and the normalized radial coordinate $0\le y\le1$. With $A=1/1024$, $L=1-A-A/39$ and $W=.78$, the original height parameter is $t=.04+W(A+Ly)$. Write $j$ for the value at $t=.8$. The returning side has $u=1-y$, $0\le u\le T=1-j$. The initial spatial surface $X$ is the actual zero-control R937 surface. The upper and lower sides are related by reflection and the phase translates $p$ before a rigid rotation.

We give a single material
$$ M=V(y)^2dy^2+D(y)^2dp^2,\qquad ds=V\,dy, $$
with positive $V,D$. Its active part satisfies $X^*e\preceq M$ in all directions, all angles and all phases. Its Gaussian curvature satisfies $|K|\le64$ throughout the active core. Both unchanged hard collars are intrinsically flat. The entire return from $t=.8$ to the hard rim has an explicit isometric realization as a portion of the actual bent plane. The functions and their finite list of rational coefficients are fixed once by the rules below. An implementation emits that list only after completing the prescribed interval bounds. The initial spatial surface stays available for testing at exactly its original physical position. The material inequalities alone give neither an isometric bridge nor a reach bound for a new spatial shape.

## The whole return

Let $\rho(u)$ and $Z(u)$ denote the actual unbent horizontal radius and modified height before applying the fixed planar bend to the R937 upper return. In the other half reflect the result. At $u=T$ one has $\rho=37/40$, $\rho_u=\rho_{uu}=0$. At $u=0$ there is a positive outward radial derivative. The return bend is constant in height here. Write $p_0=\rho_u$, $z=Z_u$ and $b=1/400$. At each angle the true diagonal and mixed coefficients obey
$$
 G=\rho^2,\qquad |F|\le \rho b|z|,\qquad E\le p_0^2+z^2+2b|p_0z|.
$$
Indeed the bend preserves horizontal lengths and adds the mixed Cartesian form $2\sin(\alpha)\,dx\,dz$, with $|\sin(\alpha)|\le b$.

Set $S_5(v)=10v^3-15v^4+6v^5$ on $[0,1]$. Define
$$
 P_{h,n}(u)=\left(\frac{16u^2h^2}{(u+h)^4}\right)^n,\quad
 B(u)=\sum_i c_iP_{h_i,n_i}(u),\quad
 R(u)=\rho(u)+kS_5(u/T)+\int_0^u B(x)\,dx .
$$
All $c_i,k$ are nonnegative and $k>0$. Each $P$ increases to one at $h$ and decreases afterwards. Its integral is rational at rational arguments: putting $z_1=u/(u+h)$ gives $h16^n\int_0^{z_1} v^{2n}(1-v)^{2n-2}\,dv$. The material on this whole wing is $dR^2+R^2dp^2$. Give it the actual bent-plane position $(C(R\cos p),R\sin p,47/40+B_{\rm fold}(R\cos p))$ and apply the original phase and reflection. The derivative $(C',B_{\rm fold}')$ has length one. This realizes all three material coefficients, and the $O(u^3)$ change in radius preserves the actual position and the two material derivatives at the hard rim, including mixed and angular derivatives. At the other end this formula supplies a full candidate Cauchy circle. Matching that circle to the central bridge is a separate boundary-value problem.

Here is a constructive global check for the material inequality. Interval arithmetic supplies $\rho\in[r_*,2]$, $r_*=.7$, on the complete return and positive $p_0$ at the hard rim. Since $S_5(v)\ge v^3$ and $S_5'\ge0$, it suffices on any interval $[a,b']$ with $a>0$ to impose
$$
 p_0+B\ \ge\
 \sqrt{\sup(p_0^2+z^2+2b|p_0z|)+
 \frac{(\sup\rho)^2 b^2\sup z^2}{2r_*k(a/T)^3}} .
$$
Then the Schur complement of $M-X^*e$ is nonnegative. A new term at $h=(a+b')/2$ covers any remaining positive deficit, by dividing it by the smaller of the two endpoint values of $P_{h,3}$. Earlier covered cells keep their bounds. At the first cell $0\le u\le u_0=T/65536$ the actual cutoff gives $|z|\le C_z u^3$. Differentiating the actual height and the clipped septic gives the $C_z$ in the source. With $p_->0$ and $p_+$ enclosing $p_0$, it suffices there to impose
$$ 2p_- B\ge \left[C_z^2 u_0^3+2bp_+C_z+
       \frac{4b^2 C_z^2 T^3}{2r_* k}\right]u^3 .$$
This follows from $R^2-\rho^2\ge2r_*k(u/T)^3$. The first term $P_{u_0,1}\ge(u/u_0)^2$ achieves this condition with a finite coefficient. The source retains positive radial speed even when $p_0$ tends to zero at the other end. These comparisons establish $R_u>0$, $D_s=-1$ and $K=0$ on the return. The two derivatives of the augmented radius equal those of the physical rim at $u=0$.

## The radial and angular budgets on the bridge

The directed source evaluates the actual R937 tangent columns throughout each closed radial and angular cell. It includes the two angular harmonics in the inlet support, the true normal-angle inverse, the changing angular registration, the cutoff into the hard cylinder, the offset and the height-dependent bend. For early stationary angular registration it uses the exact cancellation $\theta_p(D_0+\delta_{\rm oval})=D_0$, $D_0=33/40$. Denote the resulting upper bounds on $E,|F|,G$ by $e,f,g$. Near $y=0$, let $h_0=A/(64L)$, $v_0=WL$. Differentiating the actual cutoff from the fixed cylinder yields
$$ E\le v_0^2+c_e y^3,\quad |F|\le c_f y^3,\quad G\le D_0^2+c_g y^4 .$$
The constants use the complete closed strip $0\le y\le h_0$ and the three suprema of the uncut spatial displacement and its two first derivatives. The certificate defines $k$ above so $d_{\min}=37/40+k$ exceeds the largest bridge $\sqrt g$ by at least $1/40$. Take $C_r>0$ above $\sqrt{e+f^2/(d_{\min}^2-g)}$ on every noninitial cell. Increase it if necessary so $3/(64d_{\min}C_r)\le j-.6$. The initial shrinking margin is handled independently below.

At $u=T$ increase the final nonnegative coefficient of $P_{T,3}$ if necessary so $v_j=R_u(T)\ge C_r+.1$. Write $r_j=R(T)$ and $v'_j=-R_{uu}(T)$. These are exact rationals, including the accumulated integral. All three data have the indicated orientation in $y$. Put $h=\max(T/4,3/(64r_j C_r))$, $y_*=j-h$, and use the increasing clipped septic $S(v)=35v^4-84v^5+70v^6-20v^7$. On $.6\le y\le j$ choose $V=C_r$ until the final width $w=\min(h/4,T/16,(v_j-C_r)/(1+|v'_j|))$ and on that width put
$$ V=C_r+(v_j-C_r)S((y-j+w)/w)
               [1+v'_j(y-j)/(2(v_j-C_r))]^2.$$
Thus $V(j)=v_j$, $V_y(j)=v'_j$ and $V\ge C_r$. Define
$$ U(y)=S((y-y_*)/h),\quad D(y)=r_j+\int_y^j V(z)U(z)\,dz .$$
These are exact piecewise polynomials on this interval. In particular $D_s=-U$ and $K=U_y/(DV)$. The bound $\|S'\|_\infty=35/16$ and the choice of $h$ give $|K|\le64$. The terminal values of $D,D_y,D_{yy},V,V_y$ agree with the complete flat return. The constant value $d_m=D(.6)$ is the central plateau. Narrow changes of $V$ in its local coordinate do not cause unaccounted intrinsic curvature because the radius uses the same $V$ under the integral.

At the left end use $D=D_0+\sum_i a_i S(y/h_i)$ with $a_i\ge0$ and $h_i\le .45$. The first coefficient makes $D^2-D_0^2\ge(c_g+c_f+1)y^4$ throughout $[0,h_0]$, by $S(v)\ge v^4$. On each remaining cell $[a,b']$ before $.45$, add a step ending at $a$ to make $D(a)\ge\sqrt{g}+S(a/.45)/80$. All steps introduced there are constant to the right of their own endpoint. The final step ending at $.45$ takes the sum to $d_m$. It is positive since the preceding running maximum is at most $\max\sqrt{g}+1/80$ apart from the explicit initial step and outward rounding, and is directly checked. The radius now stays constant until $y_*$. Set
$$ V_L^2=v_0^2+\sum_i d_i P_{h_i,1}(y),\qquad d_i\ge0 .$$
The positive coefficients are increased cell by cell to achieve
$$
 V_L^2\ \ge\ e+\frac{f^2}{D(a)^2-g},\qquad
 V_L^2\ \ge\ \frac{\sup(|D_{yy}|+|D_y|/y)}{64D_0}.
$$
The derivative bound is evaluated directly on each clipped septic. At $y=0$ the first comparison needs an additional $(c_eh_0+c_f^2/(c_f+1))y^2$, and the second comparison needs no more than $y^2\sum_i560a_i/h_i^4/(64D_0)$. Both are covered by the first positive $P_{h_0,1}$. The bound $|yP'|\le2P$ yields $|V_{L,y}/V_L|\le1/y$, so
$$ |K|=\frac{|D_{yy}-D_y V_y/V|}{D V^2}\le64 .$$
At $.45\le y\le.6$ interpolate $V_L$ to $C_r$ with the same septic. Both obey the requisite Schur lower bound, and $D$ is constant there. At the hard cylinder $V-v_0=O(y^2)$, $D-D_0=O(y^4)$ and $K=O(y^2)$. The radial, azimuthal and mixed material coefficients and their first derivatives match the known cylinder. The initial surface itself has the correct physical Cauchy data of this cylinder. These facts replace the simple positive-curvature boundary transition excluded for a planar patch in R911.

The frozen material has a genuine negative-curvature annulus. The first radius coefficient is strictly positive, so in the coordinate pointing from the hard cylinder into the core,
$ D=D_0+c_4y^4+O(y^5),\quad c_4=35\sum_i a_i/h_i^4>0,\qquad
 K=-12c_4y^2/(D_0v_0^2)+O(y^3)<0 $
for every angle and all sufficiently small positive $y$. The right ramp has $K>0$ in its open nonconstant interval. Both flat open collars have $K=0$ and the orientation on the two reflected physical halves preserves Gaussian curvature. The complete surface has the topology of a sphere. Each wing contributes $2\pi[D_s(0)-D_s(1)]=2\pi$ to the curvature integral; the true cylindrical band and intrinsic plane disks add zero, before the static local marks. Each mark is a graph replacing a flat disk, with a flat boundary collar and the same geodesic curvature integral, hence contributes zero net curvature as well. In particular an angularly nonconstant cylinder curvature profile coexists here with strictly negative *intrinsic* curvature on an adjacent distinct annulus.

## Hard boundary tests and the fixed-material solve

For any path between prescribed points the actual chord is bounded by the length in $X^*e$ and hence by its length in $M$. This includes all starting angles, windings and the two opposed swings used for the previous frozen material. An independent test checks the two prescribed tangent vectors as well as the chord. For a fixed Clairaut constant $|c|<\min D$, integrate $d\ell=(VD/\sqrt{D^2-c^2})\,dy$ and $dp=c\,d\ell/D^2$. The actual endpoint tangents reconstructed from the hard world are $\sqrt{1-c^2/D^2}\,X_y/V+(c/D)X_p/D$. For any direction $e$ and requested reach $\tau$, write $\theta_i=\arccos(e\cdot T_i)$. When $\tau(\theta_0+\theta_1)\le\ell$, a necessary condition on an exact embedding is
$$
 \ell\ \ge\ e\cdot(X_1-X_0)+\tau\sum_i(\theta_i-\sin\theta_i).
$$
Indeed during each disjoint endpoint interval of length $\tau\theta_i$ the unit tangent can turn by at most distance divided by $\tau$. The endpoint test uses two different radial quadratures, all prescribed angular samples and both signs of $c$. These finite integral readings are reported with their worst material labels and world data.

The public program constructs the coefficients once and hashes them. Three levels of angular arclength registration, periodic Cartesian splines and full-surface polar and Gram updates all read that same target. Changes tested on the two selection meshes must improve the actual metric and pass the sampled geometry and welded hard-rim checks. A third mesh reads each resulting stage independently. The program saves the two directional derivative comparisons, relative Gram spectra, worst material positions, curvature, signed contact, full mesh snapshots and individual rejections. Analytic shortness and the bound on intrinsic Gaussian curvature do not establish extrinsic reach or equality of the two first forms anywhere on an unsolved central wing. The relative target of $10^{-6}$ and its subsequent refinement continue to require a genuine full-shell solution.
