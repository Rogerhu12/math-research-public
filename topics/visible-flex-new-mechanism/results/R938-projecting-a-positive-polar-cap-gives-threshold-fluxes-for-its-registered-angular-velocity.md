# Superlevel fluxes of the angular velocity on a positive polar disk

Let $X$ be an exact isometric polar disk for a smooth rotational metric. Orient the shape operator by $dN=dX\circ S$, require $S\succeq0$, and suppose $K>0$ in the free interior. A registered flat collar is permitted. On the hard circle let $P=|X_u|$, $e=X_u/P$, and $T=X_s$ point into the unknown disk, with $N=e\times T$. Its outward conormal is $-T$. The rotation generator $\partial_u$ is smooth and vanishes at the regular pole.

Suppose a convex closure of the disk contains a ball about $O$ and $V=(X-O)\cdot a>0$ on the entire polar disk for a fixed unit vector $a$. Write $Y=X-O$, $h=Y\cdot N$, $f=|Y|^2/2$. For any constant world vector $c$ set
$$
 w=\frac{Y\cdot X_u-c\cdot Y}{V},\qquad
 A=\frac{V^2}{h^2}\operatorname{cof} S .
$$
The cofactor here is the metric endomorphism $(\operatorname{tr}S)I-S$. On the whole material disk
$$
                 \operatorname{div}_g(A\nabla_g w)=0 .                 \tag{1}
$$
Consequently, for every threshold $\tau$ of the same registered boundary function, with $d\ell=Pdu$ and $\nu=-T$,
$$
  \int_{\partial D\cap\{w>\tau\}} A\nabla w\cdot\nu\,d\ell\ \ge 0,
  \qquad \oint_{\partial D} A\nabla w\cdot\nu\,d\ell=0 .              \tag{2}
$$

**The equation and the sign.** In a metric frame put $A_f=I-\nabla^2 f=h S$. The [squared-distance identity](R938-one-registered-squared-distance-and-its-scalar-curvature-defect-develop-a-whole-polar-surface.md) gives $\det A_f=K(2f-|df|_g^2)$. Differentiating its material rotations shows that $v=f_u$ is in the kernel of
$$
 {\cal L}v=h\operatorname{cof}S:\nabla^2v-2K\nabla f\cdot\nabla v+2Kv .
$$
Translations of $O$ give $v=Y\cdot b$ in the same kernel for every constant $b$. Codazzi gives $\operatorname{div}_g\operatorname{cof}S=0$, while $\nabla h=S\nabla f$. Hence $\mathcal L v=h^3\operatorname{div}_g(h^{-2}\operatorname{cof}S\,\nabla v)+2Kv$.
Subtract the equations for $V$ and $v$ after cross multiplication to obtain (1). For any smooth bounded nondecreasing $\Phi$, integration by parts gives
$$
 \oint_{\partial D}\Phi(w) A\nabla w\cdot\nu\,d\ell
       =\int_D\Phi'(w)\,\langle A\nabla w,\nabla w\rangle\,dA_g\ge0 .
$$
Increasing ramps converging pointwise to the open superlevel indicator give (2), including levels of positive boundary measure. A regular pole contributes no boundary.

The equation has a weak justification for a $C^2$ isometric immersion. For a finite rotation $\gamma$ its scalar difference quotient $v_\gamma$ satisfies the linear equation at the mean scalar $\bar f_\gamma=(f^\gamma+f)/2$ since the two-dimensional determinant and $|df|^2$ are quadratic. The covariant divergence of $\operatorname{cof}(I-\nabla^2\bar f_\gamma)=(1-\Delta\bar f_\gamma)I+\nabla^2\bar f_\gamma$ is $K\nabla\bar f_\gamma$ in distributions, by commuting the Hessian divergence and the gradient of the Laplacian. The equation can thus be read as a divergence plus first-order terms. Its coefficients converge uniformly, as do $v_\gamma,\nabla v_\gamma$ since $f\in C^2$. This gives $\mathcal L f_u=0$ weakly. Product rules with the $C^1$ quantities $h,V$ give (1); on a smooth registered hard collar the flux is classical, and a continuous limiting flux gives the same statement at its edge.

**A planar formula.** In an oriented orthonormal world frame $(b_1,b_2,a)$ project centrally onto $a\cdot y=1$. Set $\xi=(Y\cdot b_1,Y\cdot b_2)/V$ and $q=1/V$. Positive support puts at most one upper point on each ray. The position in this domain is $Y=(\xi_1b_1+\xi_2b_2+a)/q$. The Minkowski functional of the convex body centered at $O$, restricted to this plane, is $q$ and is convex. Direct differentiation gives
$$
 q_i=N\cdot b_i/h,\qquad II_{ij}=(h/q)q_{ij},\qquad
 \sqrt{\det I_\xi}=(h q^3)^{-1},\qquad
 \sqrt{\det I_\xi}\,A^{ij}=(\operatorname{cof}D^2q)_{ij}.
$$
Therefore $\xi_1,\xi_2,w$ all satisfy the same divergence equation. With the boundary traversed counterclockwise in the projective plane its flux measure equals
$$
                      w_1\,dq_2-w_2\,dq_1 .                           \tag{3}
$$
Subtracting a projected affine function from $f_u/V$ is allowed. On the material side put $\ell=\langle S e,e\rangle$, $m=\langle S e,T\rangle$. The same density with respect to $du$ is
$$
                   \frac{V^2}{h^2}(m\,w_u-P\ell\,w_s).                \tag{4}
$$
Here $w_u,w_s$ require only $X,X_u,X_s,X_{uu},X_{us}$ and $N$ on the registered circle. In an exact rotational frame $X_{us}=P_s e-PmN$. Equations (3) and (4) have the same sign since $(\partial_u,\partial_s)$ is the positive orientation and increasing $u$ goes counterclockwise around the projected disk. The boundary matrix $\int w_i A\nabla w_j\cdot\nu\,d\ell$ on the three functions is also symmetric positive semidefinite.

**Both positive denominators from the hard rim.** Use the [convex closure of the relieved rim](R938-the-relieved-rim-admits-a-convex-closure-and-forces-support-inequalities-on-a-positive-polar-tail.md). Require a strictly convex horizontal footprint containing the projection of a ball $\overline B(O,r_0)$ in its interior, and require every outward rim tangent plane to contain that ball on its inner side. Put the whole ball below the lowest rim height and require $\min_\text{rim}(X-O)\cdot a>r_0$, with $a_z>0$. Replace the lower graph in the closure argument by the lower graph of $\operatorname{conv}(\text{rim}\cup\overline B)$. Every projected boundary point has its unique original lift. The same supporting planes give the crossing-line slope inequality. Gluing to the candidate gives a locally convex closed sphere and hence a convex boundary. Its body contains the ball: at each projected point of the ball a lower-graph point and a point of $\operatorname{conv}(\text{rim})$ above the ball bound the full vertical interval. Thus $h\ge r_0$ everywhere. The artificial lower graph contains $O-r_0a$, a lowest point of this hull in direction $a$ because the whole rim lies strictly higher in that direction, and $a_z>0$. The support plane there, with outward normal $-a$, supports the convex completion: in a neighborhood of the contact the lower graph agrees with the strictly exposed ball patch since the rim is compact and has a strict directional gap. A strictly convex point on the upper disk cannot also have normal $-a$; the two contacts would give a boundary segment through that strictly convex point. No point of a prescribed flat entrance can be an interior height minimum if the known normals there avoid both directions $\pm a$. At a strictly convex interior minimum one must have $N=-a$. Hence $\min_D V$ is its positive rim minimum. For the exact original $.24$ cut, the certified bounds give $\min N\cdot X>.196-.24(.5832)>.055$, horizontal footprint inradius $>.293$, and $X_z>.83(.24)$. Thus $O=0,r_0=.04,a=e_z$ suffice there. A finite extension, including the stored $.008$ ruler, must check the hypotheses with its own data.

Equations (1)–(4) select superlevel sets of the angular motion. The registered Killing rotation flux has a different integrand and sums the entire circle. A negative superlevel flux excludes an exact positive polar continuation of that hard rim under the given hypotheses. A passing family of tests leaves the scalar equation and the complete spatial construction open. A sign on an approximate rim requires a separate transfer to the exact shoulder. An additional negative-curvature band changes the elliptic sign and remains available for the next whole-disk solve.

## Recovering the actual angular motion on a given spatial disk

The same planar problem can be used to construct a motion, with one elliptic scalar solve on a fixed convex spatial candidate. Choose world coordinates with origin $O$ and third axis $a$, and let $q,\xi$ denote its registered projective chart. Seek a spatial vector field $B=(B_h,B_z)$, where the first component is planar. Define
$$
 w=(\xi,1)\cdot B,\qquad d=q B_h .
$$
For every differentiable pair $w,d$ these equations invert pointwise by $B_h=d/q$ and $B_z=w-\xi\cdot d/q$. For a symmetric covariant tensor on the material chart use the genuine first form $I$ for its operator norm. Direct differentiation of $X-O=(\xi,1)/q$ yields
$$
 \operatorname{sym}(X_i\cdot B_j)=q^{-2}{\cal C}_{ij},\qquad
 {\cal C}=\operatorname{sym}\partial d-\operatorname{sym}(dq\otimes dw).
 \tag{5}
$$
In particular $B$ is an infinitesimal isometric deformation of this actual spatial surface exactly when $\mathcal C=0$. Its normal component has not been set to zero.

Here is one complete integration. For any fixed $q$ seek $w$ with boundary data $(\xi,1)\cdot X_u$ and $\operatorname{div}(\operatorname{cof}D^2q\,\nabla w)=0$ throughout. This is a linear scalar Dirichlet problem. On uniformly strictly convex charts it is elliptic; degeneracy at a flat rim or an extra saddle requires its own existence and regularity analysis. Write $G_{ij}=(q_iw_j+q_jw_i)/2$. Commuting derivatives shows
$$
 \partial_{22}G_{11}+\partial_{11}G_{22}-2\partial_{12}G_{12}
       =-(\operatorname{cof}D^2q):D^2w .
$$
Thus for a sufficiently smooth solution on the simply connected whole projected disk, there is a scalar $\omega$ with derivatives
$$
 \partial_1\omega=\partial_1G_{12}-\partial_2G_{11},\qquad
 \partial_2\omega=\partial_1G_{22}-\partial_2G_{12}.
$$
Integrate the closed one-forms
$$
 dd_1=G_{11}\,d\xi_1+(G_{12}-\omega)\,d\xi_2,\qquad
 dd_2=(G_{12}+\omega)\,d\xi_1+G_{22}\,d\xi_2 .
$$
The two constants of the last integration and the constant of $\omega$ give all solutions $d=d_0+c+\omega_0(-\xi_2,\xi_1)$. They correspond to infinitesimal ambient rotations about $O$. This produces $B$ with $\mathcal C=0$ and the specified scalar trace. To obtain the actual angular velocity on a hard collar one must also impose $d=q(X_u)_h$ there, including agreement on an open band or a controlled transition. A genuine intrinsic rotation on the given disk satisfies all these equations; arbitrary scalar Dirichlet data alone need not satisfy the remaining boundary vector data.

The residual that matters for the motion now has only one normal component. Set $b=B\cdot N$, let $v$ be the tangent material velocity defined by $dX(v)=B-bN$, and use the outward form $II$. The exact identity even for a trial with $\mathcal C\ne0$ is
$$
 \tfrac12{\cal L}_v I=q^{-2}{\cal C}-b\,II .                         \tag{6}
$$
It follows because the first-form variation of $bN$ is $2b\,II$. This removes every derivative of $b$ from the intrinsic distortion estimate. If $b=0$, $\mathcal C=0$ and the physical hard velocity matches on its literal open collar, the reconstructed $v$ is an actual extension of the angular Killing field. More generally, overwrite or blend on known collars first and include the entire resulting transition in (6). If $0\le\chi\le1$ blends two world velocities $B_0,B_1$, the extra symmetric derivative in (5), after dividing by $q^2$, is $\operatorname{sym}\bigl(d\chi\otimes(dX\cdot(B_1-B_0))\bigr)$. It can be bounded from their full vector mismatch and the actual width of the transition.

Glue the tangent field across the retained physical shoulders and their reflection, with the true rotation generator on the marked waist. Assume a strong $C^2$ material flow, for example by taking the charts, spatial candidate and material field sufficiently smooth. For a strict positive error tolerance a $C^1$ field can also be approximated in $C^1$ by a smooth field while preserving a smaller genuine hard collar; continuity of the Lie derivative controls the extra error. On the retained collars the distortion is zero. If on the free disks and transitions one has
$$
 \left\|I^{-1/2}(q^{-2}{\cal C}-b\,II)I^{-1/2}\right\|_{\rm op}\le\eta ,
$$
then the complete material flow $\Phi_t$ satisfies, at every material point,
$$
       e^{-2t\eta} I\ \preceq\ \Phi_t^*I\ \preceq\ e^{2t\eta}I,
                      \qquad 0\le t\le\pi/2.                         \tag{7}
$$
Differentiate $I(d\Phi_t v_0,d\Phi_t v_0)$ and integrate the two scalar inequalities. This estimate compares the entire movie with the single initial metric $I$. When $\eta=0$, the flow preserves that metric exactly; its $2\pi$ time map is identity since it is an isometry fixing the open hard waist. For a small positive $\eta$ the prescribed finite quarter sweep does not require a periodic extension. The unmarked space image at every time is the same thick closed surface. Inserting the real moving waist mark as in the [complete thick family](R938-a-short-exact-wide-shoulder-and-a-positive-polar-cap-form-a-closed-thick-sphere-with-the-full-material-sweep.md) keeps a fixed material metric on the moving patch, the macroscopic material witness, and a genuine change of image. A single finite trial reaches the one-part-per-million metric tolerance if $\eta\le\log(1+10^{-6})/\pi$ and the other checked geometry is present. A family of changing spatial candidates with new initial metrics does not by itself provide a fixed-target refinement. An exact field, or actual uniform residuals tending to zero on a common reference, is still required for that stronger conclusion.

## A physical shape change for the entire measured flow

Suppose the two-component material flow $\Phi_t$ has already been computed on a smooth physical carrier $X$. It need only exist on $0\le t\le\pi/2$ and agree with the registered unit angular flow on the retained open waist. Write $I,II,III$ for its three forms with $dN=dX\,S$. A new scalar normal displacement $f$ makes one globally defined spatial carrier $X_f=X+fN$. Require $f=0$ on the retained open physical pieces, including the marking corridor. The metric at its initial time is exactly
$$
I_f= I+2f\,II+f^2 III+df\otimes df.                                      \tag{8}
$$
Consequently the linear change of the discrepancy $\Phi_t^*I_f-I_f$ at $f=0$ is $2[\Phi_t^*(fII)-fII]$. Both physical points in the comparison can move. There is no derivative of $f$ in this linear term. The exact quadratic remainder is the difference of the pullback and the initial value of $f^2 III+df\otimes df$. Thus normal position controls can directly reduce the measured metric discrepancy of the whole time interval even when further changes of the material field on the same image cease to improve it.

A convex sufficient step retains the quadratic terms. At each material point put $D_f=dX+d(fN)$ and $G_f=D_f^TD_f$. Given a base displacement $\bar f$, form its affine tangent lower bound
$$
A_{\bar f}(f)=G_{\bar f}
        +D_{\bar f}^{T}(D_f-D_{\bar f})+(D_f-D_{\bar f})^TD_{\bar f}.
$$
Then $G_f-A_{\bar f}(f)=(D_f-D_{\bar f})^T(D_f-D_{\bar f})\succeq0$. For any $0<\epsilon<1$, impose **both** inequalities at the same time and material point,
$$
\begin{split}
(D_f\circ\Phi_t\,d\Phi_t)^T(D_f\circ\Phi_t\,d\Phi_t)
     &\preceq (1+\epsilon)A_{\bar f}(f),\\
(1-\epsilon) D_f^TD_f
     &\preceq \Phi_t^* A_{\bar f}(f).
\end{split}                                                               \tag{9}
$$
Each is convex in the coefficients of $f$ for the fixed flow and tolerance. For example $D^TD\preceq H$ is the positive-semidefinite block constraint with diagonal $H,I_3$ and off-diagonal $D^T,D$. They prove $(1-\epsilon)I_f\preceq\Phi_t^*I_f\preceq(1+\epsilon)I_f$. Both conditions are tight at the base to first order, with losses exactly given by the discarded positive squares. The full-time statement requires all times and points, or verified bounds between samples. Finite working sets supply actual spatial search steps. If a previously selected reference $g$ must stay fixed, use $\Phi_t^*G_f\preceq(1+\epsilon)g$ and $\Phi_t^*A_{\bar f}(f)\succeq(1-\epsilon)g$ instead. This latter version permits genuine refinement of one target. Replacing the reference by each new $I_f$ belongs to the earlier shape search.

Here are the corresponding geometric quantities on a smooth base, for the same $f$. Assume $L=1+fS$ is positive, write $W=L^{-1}\nabla_I f$ and $c=(1+|W|_I^2)^{1/2}$. Unit lengths and derivatives on the right use $I$. In a material tangent pair $v,w$ the actual normal, support about any fixed $O$, and second form are
$$
\begin{split}
N_f &= (N-dX(W))/c,\\
N_f\cdot(X_f-O)&=[N\cdot(X-O)+f-dX(W)\cdot(X-O)]/c,\\
c\,II_f(v,w)&= II(v,Lw)-\nabla^2 f(v,w)\\
   &\quad+\langle W,\,df(v)Sw+df(w)Sv+f(\nabla_vS)w\rangle_I .
\end{split}                                                               \tag{10}
$$
Indeed $dX_f(v)=dX(Lv)+df(v)N$, which proves the first two formulas. Differentiate it covariantly and take the negative scalar product with $N_f$ to obtain the last one. Codazzi makes its right side symmetric. These expressions, with $I_f$ in the shape-operator denominator, test the new spatial curvature without replacing it by a label-space proxy. On a fixed closed spherical carrier a shared $O$, $N_f\cdot(X_f-O)>r$ and $\|S_f\|<1/r$ give the two-sided tube of radius $r$: each offset projects diffeomorphically to the unit sphere and its radial distance is strictly increasing with the offset at fixed world direction. Alternatively the [ordered two-point constraints](R938-one-centered-primitive-of-the-latitude-tangent-builds-the-whole-two-ended-spindle-bridge.md) can be applied to the same affine family $X_f$ when a suitable spherical origin is unavailable. The unchanged hard waist supplies the large material displacement. A fixed marked patch and the strict geometric margins still have to be verified on the chosen complete carrier.

If the upper disk contains a true round-intrinsic core, all three of its local angular Killing fields can be used as trace parameters in the initial search. A field with transverse angular axis may cross its original rim and move its original material pole. An exactly Killing field on the completed, connected surface with the specified hard waist has time-$2\pi$ map equal to the identity. This does not prescribe the local angular speed on a core that contains neither a full orbit nor a fixed point. There is a different exact restriction if a genuine open arc of the core rim bounds the connected open region of locally constant Gaussian curvature. An intrinsic isometry preserves this region under the identity component, hence the generator must be tangent along that arc. In polar coordinates centered on the given core pole its transverse radial component is proportional to $c_x\sin u-c_y\cos u$. Vanishing on an open arc forces $c_x=c_y=0$. A finite strain tolerance by itself supplies no such curvature-level restriction.
