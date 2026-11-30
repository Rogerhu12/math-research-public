# R1153. A real R1151 negative-curvature material circle reverses incidence through space with exact period, full metric jets and compatible characteristic births

Fix the R1151 five-chart shell, its actual affine map $L_h=\operatorname{diag}(1.003,.997)$ in the horizontal coordinates, and $g=(F_0)^*e$. In the outgoing channel take the original material circle $l=l_*:=3.11/2$. Three assertions concern this same input.

1. A planar image of this fixed circle throughout an exact $C^2$ isometric motion cannot reverse its signed transverse incidence. The plane may itself move and the image need not remain circular or elliptic. Within the smaller fixed-axis family a quantitative obstruction holds even at one part per million with the required reach.
2. There is an entire continuous motion of **closed spatial Cauchy curves**, with the three metric entries, their first material derivatives, the full second Cartesian jet and Gauss relation at every point of the circle. It goes from the actual original incidence to its horizontal mirror, with a genuine out-of-plane passage at the birth of characteristic points. All six Euclidean frame-and-position return conditions are solved on one common finite parameter domain throughout the motion.
3. These data extend on one positive two-sided collar as ordinary embedded Cartesian fields to any prescribed positive metric tolerance. The two end-phase collars can be exact. This is not a full-width nonlinear isometric continuation. No uniform normalized reach for this new collar or the whole closed sphere is claimed. Sharp fronts can cost large transverse principal curvature away from the characteristic zeros.

## 1. The actual material and its signed incidence

Use $s$, the initial arclength on the chosen affine ellipse, with period $P_0$ and the original increasing longitude orientation. Extend this coordinate to neighboring $l$ by the same original longitude labels. Along the circle $g_{ss}=1$. Denote the original world curve by $C_0(s)$ and define $T_0=C_0'$. Its plane is horizontal and its curvature $\kappa_0$ is strictly positive. If $N_0$ is its inward Frenet normal, $T_0\times N_0=e_z$. Write the original transverse tangent in the form
$$
 X_0=\partial_lF_0=pT_0+mW_0,\qquad
 p=g_{ls},\qquad m=-\sqrt{g_{ll}-p^2}<0 .
$$
The sign makes $W_0$ point into the horizontal projection of the ellipse, with a positive vertical component. In fact $\alpha_0(l_*)=-.272$, the weak background in the angle is zero there, and $X_0=(\cos(.272)L_he_r,-\sin(.272))$. With $n_0=T_0\times W_0$ define the signed geodesic and normal curvatures $k=T_0'\cdot W_0$ and $u_0=T_0'\cdot n_0$. Both $k$ and $-u_0$ have strictly positive lower bounds on the full circle. These are actual material functions. For example $k=\kappa_0(W_0\cdot N_0)>0$, and $u_0=-\kappa_0(W_0\cdot e_z)<0$. The Gaussian curvature $K(s)$ of $g$ is strictly negative there. Before the affine map it is $\sin(-.272)\,[(3.75)\delta/S]/r_0<0$, and the affine denominator $(\det L)^2|L^{-T}n|^4$ is strictly positive. At this station all the data are smooth, since the initial moving front is a positive distance away in the material coordinate.

Suppose one actual $C^2$ isometric path sends this one circle to a simple regular plane curve at every time. Its plane has a continuous oriented unit normal $B$, selected by the nonzero vector area $\frac12\oint C\times dC$ of a simple oriented plane curve. It is independent of $s$. If $w=F_l\cdot B$ passes from everywhere negative to a zero, at the first such time $w=w_s=0$ somewhere by compactness and continuity. Both surface tangents are then in the plane, so the surface unit normal is $\pm B$. Thus $II_{ss}=0$ and $II_{ls}=\pm w_s=0$. This contradicts $K\det g<0$. No time derivative is used. The two horizontal ellipses with the same material order and opposite transverse slopes have opposite signs of $w$. Exact reversal requires a genuinely nonplanar intermediate angular curve.

Here is a separate positive-tolerance calculation in a smaller class. Allow the full meridian and its material clock to vary, but suppose the actual shell is of the form $(r(l,t)L_he_\phi,z(l,t))$ on both channels and the dwell, with the real lower cap fixed, the same ordered angle and the same material arclength coordinate as the original. Suppose its relative metric error is at most $\epsilon=10^{-6}$ and its reach at least $.1D$. Testing the angular material vector yields $|r-r_0|<2.5\,10^{-6}$ since $r_0<4.901$. There is a longitude with $|L_he_r|=1$, so testing the meridional tangent there yields
$$
                 1-\epsilon\le r_l^2+z_l^2\le1+\epsilon .
 \tag{1}
$$
Pulling the affine map back as in R1151 §3 shows the rotational preimage has reach at least $(.997/1.003^2)\,.1D>.75$. For the last inequality already $2B_0( .997)>7.99$: $B_0\ge1.04+3.11\cos(.2720001)>4.03$. Therefore the tangent angle of its true arclength meridian varies at speed at most $1/.75$. With material $l$ its angle variation on a material interval of length $h$ is at most $\sqrt{1+\epsilon}h/.75$. This uses the meridian as a principal curve of the actual surface of revolution; (1) alone would not bound its second material derivatives.

On the outgoing channel, every address $.01\le l\le2.54$ starts with negative $z_l$. On its two-sided material interval of half-length $.005$ the original slope has magnitude at least $.27199$ and the radius is increasing, since $2.545<c(0)-R_ca-\eta$. At a first loss of the sign, the actual meridian tangent at this address would be horizontal. If it points outward, then on that interval the integral of $r_l$ exceeds the original radius increment by at least
$$
 .01\,[\sqrt{1-\epsilon}\cos(.005\sqrt{1+\epsilon}/.75)-\cos(.27199)]
                         >.00035 .
$$
If the horizontal tangent points inward, the increment has the opposite sign and the discrepancy is still larger. Both contradict the $5\,10^{-6}$ bound on the difference of the two radial endpoint increments. The same sign-lock holds on the reversed material subinterval of the inward channel (reverse the radial orientation in the argument). On its complement there are two intervals of combined length $.58$. On any such interval of length $d$ the original radial displacement has magnitude at least $d\cos\omega$ and the actual absolute endpoint displacement is at least $d\cos\omega-5\,10^{-6}$. Cauchy--Schwarz for the vertical derivative, (1), and the integral of the signed radial derivative give
$$
 \int |z_l|\le d\sin\omega+
                    \sqrt{10^{-6}d^2+10^{-5}d}
$$
for these two intervals, whose lengths are $.01$ and $.57$. Hence the entire net upward rise of either channel is less than $.16$.

On the whole outward dwell the original tangent is $(\cos\psi,\sin\psi)$ with $\sin\psi\ge\sin\omega$. Dot the actual tangent into this reference direction, use (1), divide by $\sin\psi$, and integrate. If the original dwell rise is $J$, the new rise is at most
$$
 J+(\sqrt{1+\epsilon}-1)L_d/\sin\omega
 + (2.5\,10^{-6})(2\cot\omega+\operatorname{Var}(\cot\psi))
 <J+.00005 .
$$
Indeed $\psi$ is monotone, its cotangent variation is $2\cot\omega$, and the real length $L_d=.002+1.70+1.015(\pi-2\omega)<4.35$. This argument includes the narrow vertical dwell. The upper-rim height of a field in this class is less than $J+.321$, whereas the specified final upper rim of R1151 is at height $J+2d_{\pi/2}>J+1.37$. This excludes a full ppm correction in that coaxial class with those actual cap poses. It does not constrain a general spatial ring.

## 2. Design on the real sphere of frames

All remaining parts use the exact $k(s)>0$, $u_0(s)<0$ and $K(s)<0$ above. Write $N,B,T$ for a positively oriented Frenet triad with $T_s=\kappa N$, $N_s=-\kappa T+\tau B$, $B_s=-\tau N$. Given a signed periodic scalar $u$ put
$$
 \kappa=(k^2+u^2)^{1/2},\qquad d=\arctan(u/k),\qquad
 W=\cos d\,N-\sin d\,B,\qquad n=\sin d\,N+\cos d\,B .
$$
Then $n=T\times W$ and direct differentiation gives
$$
 T_s=kW+un,\qquad W_s=-kT+\omega_g n,\qquad
                    \omega_g=\tau-d_s .                       \tag{2}
$$
Near a zero of $u$ we will prescribe $\tau=d_s+\sqrt{-K}$. This enforces the genuine mixed second form on an entire neighborhood, even when a zero is double or is just being born. Merely making an algebraic trace vanish at finitely many points would not do this.

Choose a fixed smooth odd nondecreasing $f$ with $f=-1$ on $(-\infty,-1]$, $f=1$ on $[1,\infty)$ and $f'>0$ on $(-1,1)$; the normalized integral of $\exp(-1/(1-v^2))$ there gives such a function. Take $\lambda(t)=-2+8t/\pi$ and $h(s)=\cos(2\pi s/P_0)$. For two small positive constants $\varepsilon,\eta_0$, to be fixed once, set
$$
 u_b=u_0 f((h-\lambda)/\varepsilon),\quad k_b=(k^2+u_b^2)^{1/2},
 \quad d_b=\arctan(u_b/k),\qquad
 \tau_b=\chi_{\eta_0}(u_b)\,[\partial_s d_b+\sqrt{-K}].
 \tag{3}
$$
Here $\chi_{\eta_0}$ is smooth, one on $|u|\le\eta_0/2$ and zero for $|u|\ge\eta_0$. Choose $\eta_0<\min|u_0|/4$. At the two time ends (3) is exactly the original unsigned curvature $\kappa_0$ and zero torsion. Its signed normal curvature changes from $u_0$ to $-u_0$. Off the moving set $I_t=\{|h-\lambda|<\varepsilon\}$ the curvature too is exactly $\kappa_0$.

The estimates needed for simultaneous closure are in physical angular arclength. Uniformly in $\lambda\in[-2,2]$, $|I_t|\le C\sqrt{\varepsilon}$: split the cosine period at its extrema, and bound the measure of a value interval by integrating $(1-v^2)^{-1/2}$ on it. Since $u_0,k$ and their first derivatives are bounded and $k,\ |u_0|$ bounded below, on $|u_b|\le\eta_0$ the part of $(d_b)_s$ due to $u_0',k'$ has integral at most $C\eta_0$. For the remaining part use the two monotone arcs of $h$, changing variables to $(h-\lambda)/\varepsilon$; where $|u_b|\le\eta_0$, $|f|\le\eta_0/\min|u_0|$. The integral of $f'$ on this interval of values is at most $2\eta_0/\min|u_0|$ per arc. Consequently
$$
 \|k_b-\kappa_0\|_{L^1(ds)}\le C\sqrt{\varepsilon},\qquad
 \|\tau_b\|_{L^1(ds)}\le C(\eta_0+\sqrt{\varepsilon}) .       \tag{4}
$$
The constants depend on the one actual ellipse and its true metric jets. No small uniform bound for $\partial_s d_b$ throughout a front is used.

## 3. Six independent physical controls and an exact closed rigid frame

Use the marked initial base point and Frenet frame of the ellipse as the initial conditions for its Frenet and position equations $C_s=T$. Their endpoint relative to the required periodic position and frame is a member of $SE(3)$. Use ordinary smooth group coordinates around the identity. At the actual closed ellipse, a localized curvature variation gives infinitesimal rotation about its binormal line through the varying point $C_0(s)$; a torsion variation rotates about its tangent line there. This follows directly by variation of constants in the frame equation: an inserted infinitesimal rotation fixes its insertion point and acts on the entire transported downstream frame and position. In spatial screw coordinates the two columns are, up to one common invertible endpoint-coordinate change,
$$
        (B_0,\ C_0\times B_0),\qquad (T_0,\ C_0\times T_0).    \tag{5}
$$
Planar binormal lines over any three noncollinear ellipse points span one three-dimensional block (vertical rotation and horizontal translations). The tangent lines span the complementary block. To verify the latter, a relation on all $s$ would say $v\cdot T_0+c(C_0\times T_0)\cdot B_0=0$. If $c=0$ the tangents span the horizontal plane. If $c\ne0$ this says all tangent lines pass through the same finite point, which is impossible: two parallel supporting tangents of a strictly convex ellipse are distinct. Thus select three independent line moments from that block. Narrow nonnegative smooth arclength windows of unit integral about each of the six selected addresses retain a nonsingular $6\times6$ derivative. These six complete fixed windows may overlap one another.

Multiply each such window by a smooth mask zero on $|h-\lambda|\le\varepsilon$, one on $|h-\lambda|\ge2\varepsilon$. Denote the resulting three curvature and three torsion columns by $A_i(s,t),B_i(s,t)$. For a six-vector $v=(x,y)$ integrate the actual curvature/torsion
$$
           \kappa=k_b+\sum x_i A_i,\qquad
                    \tau=\tau_b+\sum y_i B_i .                 \tag{6}
$$
The supports of all controls have a fixed positive lower margin in $\kappa_0-k$ wherever they are nonzero, since there $u_b=\pm u_0$. Restrict the coefficient ball once so that $\kappa>k$ on them. Use $u=u_b$ on the unmodified transition and $u=\mathrm{sign}(u_b)\sqrt{\kappa^2-k^2}$ on the controls. These definitions glue smoothly, and near every $u=0$ they agree identically with (3), along with the torsion in (3).

For clarity the solvability radius is common over the entire time interval. The actual endpoint frame and position from (3) differ from the reference by at most $C(\sqrt{\varepsilon}+\eta_0)$ by the integral form of the Frenet equations and Gronwall. The masked columns lose at most $C\sqrt{\varepsilon}$ in $L^1$ from each fixed window, since their suprema have been fixed before this choice. The endpoint derivative with respect to $v$ at zero differs from the single invertible matrix (5) by at most $C(\eta_0+\sqrt{\varepsilon})$, using variation of constants again. The first two derivatives in the six parameters are uniformly bounded on a fixed ball: differentiate the integral frame and position equations twice; the controls have uniformly bounded $L^1$, and the unperturbed coefficients have the bound (4). No derivatives of a moving mask in $s$ or $t$ enter these bounds. Shrink the coefficient ball to a fixed radius on which the derivative after composition with the inverse of (5) differs from the identity by less than $1/2$. Choose $\eta_0$ and $\varepsilon$ small enough that this holds for all $t$ and the size of the similarly normalized defect is less than one quarter of this radius. The Newton map with that *one fixed linear preconditioner* is a contraction of the closed coefficient ball into itself; it has a unique solution there for each $t$. At both endpoints $v=0$ is the solution. Smooth dependence on $t$ follows by the ordinary finite-dimensional implicit function theorem for these fixed positive parameters. This solves real Frenet-frame **and** position periodicity, at every phase, without a different initial metric or merely closing up to rigid motion.

Because the frame and tangent remain uniformly close to the original in $C^0$, while integrating $C_s=T$ keeps positions close, these are embedded closed curves. For example the horizontal projections are $C^1$ close to the original regular embedded ellipse; a fixed tubular parameter chart and degree one give simple projections once (4) and the correction bound are small enough. One can translate the entire new curve axially by the single continuous quantity $Y_t(l_*)-Y_0(l_*)$. This pays the prescribed axial position of its marked point without changing its closure or derivatives along the loop. At the final phase its horizontal ellipse is the isometric one at the *original* radius; the extra $.0133$ radial excess of the raw R1151 comparison has been removed on this ring.

At the first time $h-\lambda$ vanishes at its minimum, $u=u_s=0$ there, $d_s=0$, and (3),(6) force $\tau=\sqrt{-K}>0$ there. The closed curve is then genuinely nonplanar. This is a direct realization of the escape required in §1, rather than a planar switch of slope at an entire characteristic ring.

## 4. Complete Cartesian six jet on the circle and a positive two-sided material band

Along the closed ring use $F=C$, $F_s=T$, $F_l=X=pT+mW$, $F_{ss}=\kappa N$, $F_{ls}=X_s$. In the orthonormal frame $(T,W)$ put
$$
 b(T,T)=u,\quad b(T,W)=\omega_g,\qquad
 b(W,W)=
 \begin{cases}(K+\omega_g^2)/u,&u\ne0,\\ 0,&u=0.\end{cases}
$$
The numerator vanishes identically in the full neighborhood $|u_b|<\eta_0/2$ by (2),(3); hence this is a smooth tensor including every zero. It has determinant $K$ pointwise. Set
$$
 F_{ll}=\Gamma^s_{ll}T+\Gamma^l_{ll}X+
                 (p^2u+2pm\omega_g+m^2 b(W,W))\,n,             \tag{7}
$$
with the actual Christoffel symbols of $g$ in $(s,l)$. All of this is periodic, since the frame and center are periodic and all coefficients match at the deck. The three Gram values along $l=l_*$ are now exactly $1,p,p^2+m^2$. Their three $s$ derivatives agree with the target. Their three $l$ derivatives agree too: the $T$ component of $X_s$ is $p_s-mk$, equal to $\frac12\partial_l g_{ss}$ on the original sheet; its $W$ component is $pk+m_s$, again the original tangential value. The remaining tangential data in (7) are exactly the original Levi-Civita derivatives. The induced normal parts are precisely the three entries of $b$ just displayed. Thus there is no omitted Gauss condition at a characteristic birth, and both $(F_{ls})$ representations agree.

At the initial phase these are all six actual Cartesian jets of $F_0$. At the terminal phase $\kappa,\tau$ and the marked Frenet frame return to their initial ellipse values, $u=-u_0$ and $d=-d_0$. Thus $W$ has its vertical component reversed, the marked $X$ is its horizontal-plane mirror, and the whole second tensor is the negative of the initial tensor in its oriented material frame. With the prescribed axial translation, (7) is exactly the six-jet of the horizontal reflection of the original collar followed by a translation chosen to give the stated final marked height.

A genuine two-sided position realization of the jets also gives an explicit limit of their scope. Take a smooth time interpolation $G_t$ of the initial collar and that reflected-and-translated one, equal to the two true collars at the time ends. On $h=l-l_*$ add to $G_t$ the differences of the prescribed $C,X,F_{ll}$ from the corresponding jets of $G_t$ at $h=0$, with coefficients $1,h,h^2/2$. All angular, mixed and second derivatives on the central loop are those above; the endpoint fields are exactly the two real collars. Smoothness of the true input near this one loop and compactness in $(s,t)$ give bounded second derivatives of the new Gram in $h$ once $\eta_0,\varepsilon$ are frozen. Since the Gram and its first derivative agree along $h=0$, the full relative error on $|h|\le d$ is bounded by $C_{\varepsilon,\eta_0}d^2$ for sufficiently small $d$. The band is an immersion for a common $d>0$ by the positive transverse length $|m|$. It is embedded for sufficiently small common $d$: a sequence of collisions at widths tending to zero and phases tending to a limit must approach the same material point of a simple limiting ring, where the ordinary local embedding chart and continuity rule it out. Thus even at the characteristic births one positive width can be fixed in advance of spatial sampling for any specified positive tolerance.

This local collar does not give further decrease to zero by refining its spatial grid, and the width and curvatures are not controlled on the whole original channel. In particular outside the saturated very small $|u|$ interval, $\omega_g=\tau-d_s$ can be large; the displayed formula for $b(W,W)$ shows the actual remaining curvature cost. Keeping the whole normalized reach and solving the full radial Codazzi/position return up to the physical cap and dwell are additional conditions. The stronger R1151 whole-geometry bounds apply to its original comparison, not automatically to this new collar. The construction here supplies genuine marked spatial incident data for one fixed metric, including a full phase reversal and both degeneracy and period conditions.
