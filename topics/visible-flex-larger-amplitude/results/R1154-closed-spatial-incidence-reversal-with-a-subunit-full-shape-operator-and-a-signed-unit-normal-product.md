# R1154. Both returning periods, a signed unit normal tube and a subunit full shape operator through the spatial incidence reversal of the real R1151 ring

The surface and the two boundary phases here are fixed before the new controls are chosen. The metric is the actual first form of the initial five-chart R1151 sphere. The material is the outgoing channel at $l_*=3.11/2$, with its marked original ellipse, its ordered longitude, and the two opposite transverse incidences of R1153. The initial diameter satisfies $D_0<9.84$. The radius $1$ below exceeds the new $0.1D_0$ threshold on the region covered by the construction.

There is a finite integer $N$ and a smooth entire phase path of closed embedded spatial curves with all of the following properties.

* On the ring the field has the true initial three Gram entries, their first derivatives, a complete Cartesian two-jet and the true Gaussian curvature. At the time ends it agrees through this jet with the actual initial collar and with its marked horizontal reflection followed by the R1153 axial translation. Both translational and rotational periods vanish.
* The operator norm of the full shape operator on the ring is less than $.91$ at every longitude and phase, including every characteristic birth. There is a two-sided material band with one fixed positive width, full shape norm less than $.95$ and an injective signed normal product for all distances $|z|\le1$. The normal lines of separated parts of the band are included.
* With a constant independent of all sufficiently large $N$, the true relative Gram error on $|l-l_*|\le d\le c/(1+N)$ is at most $C(1+N)d^2$. One may fix a finite $N$ and a positive $d$ for a prescribed positive tolerance. This does not show zero error on a band of any fixed width, or a width spanning either entire channel. The proof gives existence of the finite closing frequency, not a specified integer for numerical execution.

The relaxed controls in the proof are only a tool for choosing a closed frame. Every curvature and normal-tube bound asserted for the resulting field uses its own finite oscillation, its actual two-jet and a single fixed reference metric.

## 1. Numerical inequalities on the physical incoming ellipse

Use the actual original angular arclength $s\in\mathbb R/P\mathbb Z$, extended transversely by the fixed material longitude. Set $C_0=F_0(l_*,s)$, $T_0=C_0'$, $X_0=(F_0)_l$, $p=X_0\cdot T_0$, $m=-\sqrt{|X_0|^2-p^2}$, $W_0=(X_0-pT_0)/m$ and $n_0=T_0\times W_0$. Let $k=T_0'\cdot W_0>0$, $u_0=T_0'\cdot n_0<0$ and let $K<0$ be the actual intrinsic Gaussian curvature on this ring. All are smooth here, at a positive distance from the initial front. These choices include the horizontal stretch $L_h=\operatorname{diag}(1.003,.997)$.

Write $h_0(\phi)=|L_h e_\phi|$, $r_*=r_0(l_*)$, $\kappa_0=\det L_h/(r_*h_0^3)$, and set $v=-u_0/k$. Projection into the original normal plane gives
$$
 ds=r_*h_0\,d\phi,\qquad
 v=\tan(.272)\, h_0/\det L_h,\qquad
 k=\kappa_0/\sqrt{1+v^2},\qquad d_0=-\arctan v.
 \tag{1}
$$
On the original segment from $0$ to $l_*$ the meridian angle is between $-.2720001$ and $-.272$. Thus $1.04+l_*\cos(.2720001)\le r_*\le1.04+l_*\cos(.272)$ and $2.536<r_*<2.541$. In particular
$$
 .389<\kappa_0<.400,\quad .374<k<.386,\quad
 .277<v<.282,\quad .10<|u_0|<.11,\quad 4\pi/P<.792 .
 \tag{2}
$$
For the upper bound for $k$, one may use $\kappa_0<\det L_h/(2.536\cdot.997^3)<.399$ and $v>.277$. Differentiating the explicit $h_0$ gives $|(h_0)_\phi|\le .012/(2\cdot.997)$ and $|v_s|<.00070$. The original angular slope derivative is $3.75\cdot10^{-7}/3.11$. The original pre-affine Gaussian curvature is $\sin(-.272)(3.75\cdot10^{-7}/3.11)/r_*$. Division by $(\det L)^2|L^{-T}n_{\rm old}|^4$ for $L=\operatorname{diag}(1.003,.997,1)$ yields
$$
                       0<w(s):=\sqrt{-K(s)}<.0002 .             \tag{3}
$$
All the undisturbed functions in (1) are $P/2$-periodic.

## 2. An exactly closed comparison for every phase, with explicit control bounds

For a comparison phase $t\in[0,\pi]$ put
$$
 f(s,t)=\cos t+\sqrt2\sin t\cos(4\pi s/P),\qquad
 U=-kv A(t) f,\qquad d=\arctan(U/k),\qquad V=-d_s .
 \tag{4}
$$
Choose the single positive number $A(t)$ by
$$
       \int_0^P\sqrt{k^2+U^2}\,ds=2\pi
              =\int_0^P k\sqrt{1+v^2}\,ds .                    \tag{5}
$$
The left side strictly increases from $\int k<2\pi$ to infinity. Its derivative in $A$ at the solution is positive, including at both end phases. Smoothness and compactness give a smooth bounded choice. At $t=0,\pi$, $A=1$.

Here an explicit bound matters. We have $P^{-1}\int f^2=1$ and $|f|\le\sqrt3$. Comparing the two excesses over $\int k$ using $\sqrt{1+x^2}-1=x^2/(1+\sqrt{1+x^2})$, the ratio at $A=1.08$ is at least
$$
 (1.08)^2\frac{.374}{.386}\left(\frac{.277}{.282}\right)^2
 \frac{2}{1+\sqrt{1+3(1.08)^2(.282)^2}}>1 .
$$
Consequently $A<1.08$. In particular
$$
 |U|<.212,\qquad
 |V|\le 1.08\big(.00070\sqrt3+.282\sqrt2\cdot.792\big)<.346 .
 \tag{6}
$$

There is an actual closed planar curve $\bar C$ for these two controls. Its marked tangent $\bar T$ has positive curvature $\bar\kappa=\sqrt{k^2+U^2}<.45$, and this curvature is $P/2$-periodic with half-period integral $\pi$. Integration of the tangent therefore closes position, including the transverse planar period, not just its angle. It is a simple strictly convex curve of turning number one. Write $\bar N$ for its inward Frenet normal and $\bar B=e_z$. The fields
$$
 \bar W=\cos d\,\bar N-\sin d\,\bar B,\qquad
 \bar n=\sin d\,\bar N+\cos d\,\bar B
$$
are periodic. Direct differentiation gives the actual frame system
$$
 T_s=kW+u n,\qquad W_s=-kT+v_g n,\qquad
 n_s=-uT-v_gW,\qquad C_s=T                                     \tag{7}
$$
for $(u,v_g)=(U,V)$. The initial marked position and tangent of the ellipse can be used throughout, with a smooth axial translation to the desired marked final height. The marked initial frame for (7) at each phase uses the displayed $\bar W(0),\bar n(0)$. The comparison gives the endpoint frames needed for the true shooting problem.

The planar comparison alone need not admit a bounded Gauss completion at $U=0$. It will only be used as the **mean** of the controls in (7). In particular no surface is constructed by using an unbounded division at an intermediate planar curve.

## 3. Smooth real control cells with a uniform full curvature bound

Take a smooth $1$-periodic function $b$ with $b(z+1/2)=-b(z)$, $|b|\le1$, and plateaus $b=1$ and $b=-1$ of measure at least $.48$ each. For example smooth the unit-period balanced square wave by a nonnegative even unit-mass bump supported in $(-.005,.005)$. Choose a smooth $\Phi$ on $[-.71,.71]$ by multiplying $\sqrt{|x|(.95-|x|)}$ by a cutoff in $[0,1]$ which is zero for $|x|\le.01$ and one for $|x|\ge.02$. It is smooth at zero.

Use one smooth time schedule. First keep $(U,V)=(u_0,-(d_0)_s)$ and increase $a$ from $0$ to $.48$. Then run (4) over its entire range with $a=.48$. Finally hold $(U,V)=(-u_0,(d_0)_s)$ and decrease $a$ to zero. The clocks can be constant to all orders at the two joins. Rescale this single schedule to the prescribed compact phase interval. The times for reaching target marked heights can likewise be prescribed smoothly; axial translation does not enter (7).

In the formulas below one may vary the smooth macroscopic controls by sufficiently small functions, writing them as $(U_1,V_1)$. For the unchanged controls they are $(U,V)$. With the mean in $z$ taken over exactly one period, set
$$
 x=U_1+a b(z),\qquad M=\int_0^1\Phi(U_1+a b(\zeta))\,d\zeta,\qquad
 c=(V_1-w)/M,\qquad v_g=w+c\Phi(x),\qquad u=x.                 \tag{8}
$$
The actual fields average to precisely $U_1,V_1$, both in position-frame equations and after differentiating with respect to any of their control parameters. When $a=0$ and $|U_1|>.02$, (8) simply gives $(u,v_g)=(U_1,V_1)$.

For the central portion assume the macroscopic changes in either entry are at most $.001$. The two plateaus have $.267\le |x|\le .693$ and throughout $|x|\le .693$. At either end of this range the positive square root exceeds $.421$ (at $.693$ it exceeds $.422$). Concavity gives the same lower bound in between. Hence $M>.96\cdot .421>.40$ and $|c|<.87$. On the two amplitude ramps allow the same changes. There $|U_1|>.099$, $|U_1|<.111$, and $|V_1|\le.001+.00070$. On one plateau necessarily $|x|\ge |U_1|>.099$, with $|x|\le.591$ there and everywhere. Thus $M>.48\sqrt{.099(.95-.099)}>.13$ and $|c|<.015$. These statements give a genuine open parameter domain along the entire path.

On the real frame $(T,W)$ in (7) take the second form
$$
 b_{TT}=x,\qquad b_{TW}=v_g,\qquad
 b_{WW}=\begin{cases}
 (v_g^2-w^2)/x,&x\ne0,\\
 0,&x=0.
 \end{cases}                                                    \tag{9}
$$
Since $v_g=w$ on the full neighborhood $|x|\le.01$, the last entry is smooth, even at simultaneous characteristic births. The determinant is $-w^2=K$. For $|x|>.01$ the trace obeys
$$
 |\operatorname{tr} b|\le |x|+c^2(.95-|x|)
                         +2w|c|\sqrt{.95/.01} .
 \tag{10}
$$
For $|x|\le.01$ the trace is $x$. On the central portion the right side is at most
$$
 .693+(.87)^2(.95-.693)+2(.0002)(.87)\sqrt{95}<.892 .
$$
On a ramp the corresponding bound using $.591,.015$ is less than $.592$. The two true eigenvalues solve $\lambda^2-(\operatorname{tr} b)\lambda-w^2=0$. In particular their maximum absolute value is at most $|\operatorname{tr}b|+w<.91$. This is an estimate on the complete shape operator in an orthonormal physical frame. Large angular derivatives of $x$ or $v_g$ do not enter (9). A division by curvature with the planar prescription $v_g=V$ at all microscopic zeros would not give this result.

## 4. A finite frequency and six exact Euclidean returns, throughout the homotopy

Fix $z=Ns/P$ in (8), with $N$ a positive integer, and actually integrate (7). Until the macroscopic corrections are applied, the two end monodromies of the resulting frame and position can differ from identity. We give the uniform perturbation and shooting argument to remove all six components.

For the averaged field the differential of the lifted return under $\delta V_1,\delta U_1$ is, up to one fixed invertible adjoint identification at the marked frame, the integral of the spatial infinitesimal rotation about each of the two moving material axes. These axes pass through $\bar C(s)$; the six-dimensional vectors are
$$
 (\bar T,\bar C\times\bar T),\qquad
 (-\bar W,-\bar C\times\bar W) .                               \tag{11}
$$
Indeed the angular-velocity vector in (7) is $v_g T-uW+k n$. Inserting a variation at one material station rotates every subsequent frame and point about that station, which also gives the translation in (11). Equivalently, differentiate the homogeneous Euclidean motion and conjugate the body angular-velocity variation by the real motion up to that station. The initial marked frame is held fixed during this differentiation; it is allowed its prescribed smooth dependence on the external phase.

For every phase these six-dimensional controls have full range. Work in coordinates where the curve plane is horizontal through height zero; translation merely conjugates (11). The tangent axes span horizontal rotations and vertical translation. If a nonzero relation on these three components killed all their moment lines, either the tangents would have one fixed direction or every tangent line would pass through one finite fixed point. Both are impossible for a smooth strictly convex closed curve, which has distinct parallel support lines. Modulo this three-space, the $\bar W$ axes are their vertical component $-\sin d$ times the three moment coordinates of the vertical line through $\bar C(s)$. There is an open arc with $U\ne0$ at every phase by (5). Three distinct points on that arc are noncollinear and hence give rank three in the quotient. Smooth localized angular test functions approximating these six station evaluations therefore give full rank. The argument applies to every phase, including the two ramps.

Choose a finite collection of such smooth periodic test functions in both components for a finite phase cover. Let $D_t$ be the matrix of the actual averaged return differential on this fixed list, in smooth coordinates for the group near identity. It has a smooth right inverse $R_t=D_t^{\mathsf T}(D_tD_t^{\mathsf T})^{-1}$ with bounded norm on the compact phase interval. Use macroscopic perturbations from this list with coefficients $R_t\eta$, $\eta\in\mathbb R^6$. Uniformly on one small ball in $\eta$, the pointwise perturbations stay below $.001$, and the averaged return, written in coordinates centered at zero, has derivative at $\eta=0$ equal to the identity. Shrink the ball so its derivative differs from identity by at most $1/4$ throughout. This uses full return functions for a single circle at each phase, not two scalar endpoint lengths.

For clarity the convergence used to pass to finite frequency is in the return map **and its control differential**. Any zero-mean smooth cell coefficient $a_0(s,t,\eta,z)$ in (7) has a bounded periodic primitive in $z$, also for its $s$ and $\eta$ derivatives. The identity along $z=Ns/P$ obtained by differentiating this primitive gives outgoing indefinite integrals of size $O(1/N)$ uniformly in the material upper endpoint. The same estimate holds after multiplication by any matrix function whose size and first material derivative are uniformly bounded. Solve the matrix frame and position system in homogeneous coordinates on $[0,P]$. Its coefficients and all their $\eta$ derivatives are bounded independently of $N$. The homogeneous motion, its marked initial data and the first variations therefore have bounded sizes and first material derivatives by the integral equations. Subtract the averaged variation-of-constants equations, use the primitive estimate and Gronwall's inequality; the motions differ by $O(1/N)$ in $C^0(s)$, also after one $\eta$ derivative. One can equally apply the same estimate to the upper triangular system for motion and first variation. Constants are uniform on the parameter ball and over all phases. No uniform high material derivative is assumed.

For every sufficiently large **finite** integer $N$ the actual return map then has derivative differing from identity by less than $1/2$ on that ball. Its value at $\eta=0$ is $O(1/N)$. The map subtracting this return residual from $\eta$ is a uniform contraction into the ball and has a unique zero $\eta_N(t)=O(1/N)$ of the return residual. Its smooth dependence on $t$ follows from the finite-dimensional implicit function theorem. At the two actual time ends $a=0$ and the unperturbed return already vanishes, hence $\eta_N=0$. All coefficients are periodic with their derivatives. The resulting position $C_N$ and frame have both exact periods. In particular no unremoved screw motion is present.

Their positions and frames are uniformly $O(1/N)$ close to the unperturbed planar comparison. The bounds (8)–(10) hold on the **corrected** fields. The projected curves are embedded for all sufficiently large finite $N$: their positions and first derivatives are uniformly close to a compact smooth family of embedded regular planar curves (alternatively use the normal product below). At the phase ends $C_N$ equals the original marked ellipse up to the stated axial translation, and the pronounced reversal is the actual reversal of the signed incoming transverse material tangent. R1153 §1 implies that the exact ring data cannot accomplish it through plane curves at all intermediate phases. The nonplanarity here follows even though the entire finite curve approaches its phase-dependent comparison in $C^1$ as $N$ grows. Its curvature need not approach the comparison curvature in $C^0$.

## 5. Exact ring jets and a real band with controlled width and curvature

Use the corrected frame, curve and second form in the R1153 jet formulas. Specifically on the ring take
$$
 F=C_N,\quad F_s=T,\quad X=F_l=pT+mW,\quad F_{ss}=T_s,\quad
 F_{ls}=X_s,\quad
 Y=F_{ll}=\Gamma^s_{ll}T+\Gamma^l_{ll}X+
                 (p^2 b_{TT}+2pm b_{TW}+m^2 b_{WW})n .         \tag{12}
$$
The Christoffel symbols belong to the original fixed metric in the actual marked $(s,l)$ coordinates. Equation (7) and $-\det b=w^2$ give exactly the three target Gram values, all six first derivatives of those entries, and the original Gaussian curvature on the ring by the calculation in R1153 §4. At time zero these six jets are exactly those of the actual field $F_0$. At the other end all oriented entries of $b$ change sign from their initial values, with the material tangents horizontally reflected. Thus (12) gives precisely the horizontally mirrored original collar jets, including both mixed and pure second derivatives. The original and mirrored collar are smooth on this station, with no cost from the old moving-front seam.

Let $h=l-l_*$. Take a smooth phase interpolation $G$ between these two exact collars with the prescribed end positions, constant at the time ends if desired, and use
$$
 F(h,s)=C_N+hX+\tfrac12 h^2Y+
     G(h,s)-G(0,s)-hG_h(0,s)-\tfrac12h^2G_{hh}(0,s).
 \tag{13}
$$
At either phase end this equals the entire corresponding true collar. The remainder of $G$ is uniformly $O(h^3)$ with the required differentiated bounds. For $N$ sufficiently large the coefficients of (8) differentiated $j=1,2$ times in $s$ cost at most $C_j(1+N)^j$. The material derivatives of $T,W,n$ of positive order $j$ cost $C_j(1+N)^{j-1}$, from (7). In particular $X_s=O(1)$, $X_{ss}=O(1+N)$ and $Y_s,Y_{ss}$ are respectively $O(1+N),O((1+N)^2)$. These are spatial estimates. There is no use of a time derivative of a hypothetical family of isometries.

In the strip $|h|\le d\le1/(1+N)$, the first physical derivatives of (13) differ from the central ones by $O(d+(1+N)d^2)$. Its second derivatives differ by $O((1+N)d+(1+N)^2d^2)$. The initial Gram on the center has a uniform positive smallest eigenvalue since $|m|$ has a positive lower bound. By the formulas for the physical normal and shape operator there is a fixed $c_1>0$, independent of all sufficiently large $N$, so that $d\le c_1/(1+N)$ gives an immersion with full shape norm $<.95$ throughout. In the same strip all second $h$ derivatives of the actual Gram are bounded by $C(1+N)$. For example $\partial_h^2F_s=Y_s+O(h)$, whereas $\partial_h^2F_h$ is bounded independently of $N$. Both $\partial_h F_s$ and $\partial_hF_h$ are bounded there. The fixed reference metric is smooth with bounded derivatives here. Taylor expansion of their difference with its first derivative exactly zero on $h=0$ gives the claimed normalized full-operator bound
$$
             \sup_{|h|\le d,\,s,\,t}
     \|g^{-1/2}(F^*e-g)g^{-1/2}\|\le C(1+N)d^2 .              \tag{14}
$$
In particular these are physical six jets of one Cartesian map, and the family is strongly $C^2$ for each finite $N$.

## 6. All pairs of normals on this actual spatial band

First consider the planar comparison at any phase. Its positive curvature is everywhere less than $.45$, so its inward offset $\bar C+2\bar N$ has positive speed $1-2\bar\kappa$ in the same tangent direction and winds once as a convex curve. The convex body it bounds, added to the radius-two disk, has the original support function: the offset subtracts exactly $2$ from the support in each outward direction and the disk restores it. Hence the radius-two disk at every inward offset is contained in the original body. For every chord $d_C$ from $\bar C(s)$ to $\bar C(s')$ this gives
$$
       0\le\bar N(s)\cdot d_C\le |d_C|^2/4,\qquad
                 |\bar n(s)\cdot d_C|\le |d_C|^2/4 .           \tag{15}
$$
It follows in particular that the two closed unit normal segments based at different comparison points never meet, including between different signed levels. Indeed, if the segments shared a point, dot its two expressions with the joining chord and apply (15) at both ends; this would give $|d_C|^2\le |d_C|^2/2$. By compactness of the comparison family the segments are uniformly separated whenever the circular material distance of their bases is at least a fixed $\delta>0$.

Take $c_1$ from §5. On the actual strip the first two derivatives of $F$ are uniformly bounded, its differential is uniformly nondegenerate and the shape norm is $<.95$. Its normal $n_F$ is uniformly Lipschitz there in the material coordinates. Therefore the whole normal map $F+z n_F$ with $|z|\le1$ is uniformly close, in position, to the comparison normal map at the central loop: the difference is $O(1/N+d)$ by §4 and the strip estimates. This proves no collisions for bases of circular separation at least $\delta$, for all sufficiently large finite $N$.

For nearby material bases an estimate independent of differentiating curvature is important. Use the lift of a short interval of the periodic $s$ coordinate so straight interpolation stays in the strip. At one base point let $B_*$ be its real differential from the two material coordinates to its tangent plane and let $n_*$ be its normal. For two parameter triples with increments $(\xi,\zeta)$, test the derivative of the normal map along the straight joining path against the constant vector $B_*\xi+\zeta n_*$. At any point on this path the derivative is
$$
               (I-zS_F)\,dF\,\xi+\zeta n_F .
$$
The tangent-space operator is symmetric with smallest eigenvalue $>.05$, for every interpolated $|z|\le1$. Its norm is $<1.95$. The vector $B_*\xi+\zeta n_*$ differs from $dF\,\xi+\zeta n_F$ by at most $C(\delta+2d)(|\xi|+|\zeta|)$ thanks to the uniform first-derivative and normal bounds. Uniform nondegeneracy then bounds the tested derivative below by a fixed positive multiple of $|\xi|^2+|\zeta|^2$ when $\delta>0$ is first chosen sufficiently small and $2d$ is sufficiently small. Integration gives strict separation for every distinct nearby pair, including normal levels of opposite signs or a large difference in $z$. This supplies the local part without using any bound on third spatial derivatives of $F$. It also proves nonsingularity of the differential of the normal map, directly from $|zS_F|<1$.

After fixing this $\delta$, increase the single finite $N$ if required for the separated pairs and take $d\le c/(1+N)$ for a fixed $0<c\le c_1$. The full signed normal product on the entire real band is injective, uniformly over the compact phase path. This statement includes the normals based at its two material boundary circles. It concerns surface normals on a band which extends smoothly on either side. It does not assert a nearest-point radius for additional edge normal cones of a stand-alone surface with boundary, or exclude contact from some still unconstructed surface elsewhere on the closed sphere.

For the original $D_0<9.84$, $1>0.1 D_0$. This solves the previously unpaid actual second-form and signed-normal costs on a positive material neighborhood of this negative-curvature station. Extending these data to the physical grip, both caps, the complete dwell and the other channel with all three Gram entries on that same closed body remains open. In particular, (14) is not a fixed-width zero-error refinement and the R1151 enclosing diameter, grip and full-image displacement belong to its original complete comparison unless proved again after a global extension.
