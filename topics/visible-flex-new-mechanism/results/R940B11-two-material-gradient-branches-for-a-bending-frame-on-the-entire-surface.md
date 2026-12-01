# A bending frame controlled by a scalar on the entire material surface

Let $X:M\to\mathbb R^3$ be an immersion and let $g$ be the positive definite material metric to be realized. The entire construction below can depend on physical time. First fix one time. Take a material function $u:M\to[0,1]$, a space curve $q$, an orthogonal frame $Q(s)\in SO(3)$, and a second curve with $C'(s)=Q(s)q'(s)$. The position is

$$
Y=C(u)+Q(u)(X-q(u)).
$$

Here $u$ can vary in *both* material coordinates. In particular it need not be the projection of the current space position onto a fixed line. The source $X$ includes all its previously accepted true spatial fields. Take these data $C^2$ wherever their displayed derivatives are used. Continuity in physical time into $C^2(M)$ gives that same continuity of $Y$. The construction fixes the physical initial surface if $Q_0=I$ and $C_0=q_0$. Large excursions need independent embedding and thickness checks.

## The same position determines both derivative orders

Set $\Omega=Q^TQ'$, $r=X-q(u)$, and $v=\Omega r$. In a material chart subscripts denote partial derivatives. Product differentiation first cancels $C'-Qq'$ and gives

$$
Q^TY_i=X_i+v u_i .
$$

Differentiating a second time gives

$$
Q^TY_{ij}=X_{ij}
  +\Omega X_j\,u_i+\Omega X_i\,u_j+v u_{ij}
  +\bigl(\Omega'r+\Omega^2r-\Omega q'\bigr)u_i u_j .
$$

The two terms containing mixed first derivatives have the same sign. This calculation allows the material coordinate, including its Hessian, to vary while retaining the original physical position and all its derivatives as data.

For a circular instance take orthonormal $e,n$, $q=O+d(s-1/2)e$, and

$$
Q(s)=R_n\bigl(\alpha (2s-1)\bigr)R_e\bigl(\psi\sin(\pi s)\bigr).
$$

Here $R_n$ and $R_e$ are space rotations about the stated unit axes. If two true labels have $u=0,1$ on neighborhoods and their source terminal positions are $q(0),q(1)$, their new separation vector is exactly $d\,\operatorname{sinc}(\alpha)e$. Indeed $R_e e=e$ and integration of $C'=dR_n(\alpha(2s-1))e$ cancels the transverse sine derivative over the symmetric interval. Each such open end region undergoes a rigid transformation, since $u$ is constant there. The separation statement is at the time of the two endpoint equalities. For a time family take $\alpha,\psi$ times a smooth clock vanishing at the initial time. A subsequent physical correction preserves the terminal separation if its two endpoint values coincide. In particular the values can both be zero while its first and second derivatives are still free.

## Exact pointwise reduction to two candidate material gradients

Write $h=dX^TdX$, $L=|v|^2$, and $b=dX^Tv$. Treat $du,b$ as covector columns. At a given material point and a prescribed value of $u$ the new metric is

$$
h_Y=h+b\,du^T+du\,b^T+L\,du\,du^T.
$$

For $L=0$ it equals $h$ for every gradient. For $L>0$ let $G$ be a square root with $g=GG^T$, let $b_0=G^{-1}b$, and put

$$
S=G^{-1}(g-h)G^{-T}+\frac{b_0b_0^T}{L},\qquad
z=\sqrt L\,G^{-1}(du+b/L).
$$

Then $G^{-1}(h_Y-g)G^{-T}=zz^T-S$. If $\lambda_1\leq\lambda_2$ are the eigenvalues of $S$, the smallest possible relative operator error over all choices of this *point gradient* is $|\lambda_1|$. To see the lower bound, when $\lambda_1\leq0$ evaluate the quadratic form in a unit $\lambda_1$ eigendirection. When $\lambda_1>0$ evaluate on a unit vector orthogonal to $z$. For the upper bound take $z=\pm\sqrt{\max(\lambda_2,0)}\,e_2$ for a unit top eigendirection $e_2$. The residual eigenvalues are $-\lambda_1$ and $-\min(\lambda_2,0)$. Both canonical covectors are thus

$$
du_\pm=-b/L\ \pm\ G e_2\sqrt{\max(\lambda_2,0)/L}.
$$

If $h=g$, exact equality occurs precisely when $du=0$ or $du=-2b/L$. For the latter branch the differential is $Q(I-2vv^T/L)dX$. On a connected open set where $L>0$ and $b\ne0$, a continuous exact differential selects one of these two distinct branches throughout. In an open constant end region it selects zero. A transition to the other branch can occur at the boundary of that regular set. An arbitrary choice of signs and point gradients need not be closed, let alone satisfy the two end values. For another $u$ or another physical time the matrix $S$ must be recomputed.

## A global field, the two end values and physical repair

On the material sphere take a smooth $a$ that is identically zero and one near the two chosen labels, respectively. For any real global smooth $f$ use

$$
u=\frac{a e^f}{1-a+a e^f},\qquad
\delta u=u(1-u)\delta f,\qquad
d\delta u=u(1-u)d\delta f+(1-2u)\,du\,\delta f .
$$

The denominator is positive on the entire sphere. Both open end conditions are exact. Smooth spherical harmonics or supported smooth fields for $f$ give a globally integrable differential, resolve both poles, and allow the two pointwise candidates above to guide a fit in all material directions. The actual error must be read back from $Y$ with the same $f$ at every time for which a common $u$ is asserted. If separate smooth time dependences are allowed, they form part of the actual position law.

A whole-space time-dependent correction $Z$ can also repair $Y$. To preserve two terminal positions of a proposed large motion without locking their first derivatives, choose disjoint smooth cutoffs $\chi_i$ identically one near the true anchor $p_i$, and a smooth endpoint clock $c(0)=0$, $c(1)=1$. Replace $Z$ by $Z-c(t)\sum_i\chi_i(p)Z(1,p_i)$. This enforces two *values*, leaves the derivatives of the correction at the anchor neighborhoods unaltered, and preserves the initial surface whenever $Z(0,\cdot)=0$. Without these optional constraints both endpoints are evaluated on the new shape. A two-point change of chord length gives half its absolute value as a lower bound for material displacement after both components of $O(3)$ and translations. Comparison with $0.3D$ requires an upper bound for the true initial diameter. The two-branch algebra provides no separate reach, unlabelled-shape, or full-time metric assertion.

## Prescribing the whole pointwise tolerance at several true times

Fix a point, the value of $u$ and $L>0$ as above. Write $z_1,z_2$ in an orthonormal eigenbasis of $S$ with eigenvalues in increasing order. For $\eta\ge0$, a covector $du$ has operator error at most $\eta$ precisely when
$$
S-\eta I\preceq zz^T\preceq S+\eta I .
$$
The upper condition is empty if $\lambda_1+\eta<0$. Otherwise $z$ must lie in the range of $S+\eta I$ and satisfy $z^T(S+\eta I)^\dagger z\le1$, where the dagger denotes the pseudoinverse. This is a closed convex ellipse including its degenerate cases. The claim follows by taking a square root on the positive eigenspace and testing the null eigenspace separately.

For the lower condition, $\lambda_2\le\eta$ imposes no further restriction. If $\lambda_1>\eta$ the condition is impossible, since a rank-one matrix cannot dominate a positive definite matrix. In the remaining case $\lambda_1<\eta<\lambda_2$ it is exactly the union of two convex sets
$$
\pm z_2\ \ge\ \sqrt{\lambda_2-\eta}\,
               \left\|(1,z_1/\sqrt{\eta-\lambda_1})\right\|_2 .
$$
Indeed the first diagonal entry of $zz^T-S+\eta I$ is $z_1^2+\eta-\lambda_1>0$, and its determinant is $(\eta-\lambda_1)z_2^2-(\lambda_2-\eta)(z_1^2+\eta-\lambda_1)$. At the remaining equality $\lambda_1=\eta<\lambda_2$, its determinant is $-(\lambda_2-\eta)z_1^2$, so it requires $z_1=0$, $|z_2|\ge\sqrt{\lambda_2-\eta}$. These alternatives cover also repeated eigenvalues and $\eta=0$.

For a material coordinate shared across several phases, the same covector must satisfy **all** these unions after each phase's own affine change from $du$ to $z$. With one sign fixed per restrictive phase, the feasible local set is convex. Signs may differ across phases and covectors may not be assigned independently across materials. In the zero-velocity cases $L=0$ one simply tests the original relative metric. Changing the *value* of the material coordinate changes $v,b,S$ and the affine map to $z$. Consequently a fit using the current-value cones requires evaluation of the resulting global field on the newly formed physical surface.

## A whole-latitude condition and what a single frame can realize

Suppose that $\gamma_s=\{u=s\}$ has a closed regular component. Give it a choice of unit $g$-tangent $T$, and put $V=\nabla_gu/|\nabla_gu|$. Write $[\omega]_\times=\Omega$ and $\mathcal A_s=\tfrac12\oint_{\gamma_s}X\times dX$, using the corresponding orientation. The mixed metric identity on this component is
$$
(h_Y-g)(T,V)=(h-g)(T,V)+|\nabla_gu|\,(\omega\times(X-q))\cdot dX(T).
$$
Since $q,\omega$ are constant along this one level and $\oint dX=0$, integration shows that any claimed relative error $\eta$ requires
$$
\left|\,2\omega\cdot\mathcal A_s+
  \oint_{\gamma_s}\frac{(h-g)(T,V)}{|\nabla_gu|}\,d\ell_g\right|
   \le \eta\oint_{\gamma_s}\frac{d\ell_g}{|\nabla_gu|}.
$$
This measures the existing source bias as well as the turn-axis contribution. A polygonal vector area is a numerical direction for the turn axis. Without an integration error bound it does not certify the displayed inequality.

There is a stronger conclusion if the source and transformed metric coincide *exactly* on a regular band of complete closed levels. Suppose on this band that $\omega\ne0$, that each connected level under consideration misses the line $q+\mathbb R\omega$, and that $X$ is an immersion. Work on a connected cylinder of these levels. The nonzero $du$ forces $du=-2b/L$. Along each level this gives $(\omega\times(X-q))\cdot dX(T)=0$. In cylindrical coordinates about the instantaneous axis, the expression is $|\omega|\rho^2\,d\phi(T)$, where $\rho$ is distance to that line. Thus the connected level lies in one meridional plane. Write $k=\omega/|\omega|$ and take a unit vector $a(s)\perp k(s)$ pointing from the axis toward one point of the level, so that
$$
X=q+\rho a+\zeta k,\qquad m=k\times a .
$$
Smooth section choices are possible locally because the levels are regular and do not touch the axis. In a product coordinate with $u=s$ the remaining differential identity is
$$
q'\cdot m+\rho\bigl(a'\cdot m+|\omega|/2\bigr)+\zeta k'\cdot m=0 .
$$
It follows by evaluating $du=-2b/L$ on $\partial_s$, using $v=|\omega|\rho m$. A closed regular immersed curve cannot lie in an affine line, since a real coordinate on that line attains an extremum. Hence the three coefficients of this affine function of $(\rho,\zeta)$ vanish. In particular $m'=|\omega|a/2$, as follows by differentiating $m\cdot a=m\cdot k=0$.

Let $H=I-2mm^T$. Then $H(X-q)=X-q$, and direct differentiation gives $(QH)'=0$ because $[\omega]_\times H=|\omega|(ma^T+am^T)=-H'$. Also $(C-QHq)'=Q(I-H)q'=0$. Consequently $Y=OX+d_0$ throughout this cylinder for one constant $O\in O(3)$ and one constant $d_0$. The normal sign in an auxiliary meridian chart has no effect on $H$. Critical levels, intersections with the instantaneous axis, unequal source and target metrics, and subsequent Cartesian corrections lie outside this cylinder statement.

## Noncommuting spatial axes with an exact primitive

Fix $q(s)=O+d(s-1/2)e$, and take a product in a specified order
$$
Q(s)=\prod_{j=1}^m R_{a_j}(\theta_j(s-1/2))
$$
with fixed unit axes $a_j$. The $\theta_j$ may be smooth functions of physical time. Set $P_j=a_ja_j^T$, $K_j v=a_j\times v$. The three complex coefficients of one rotation with frequencies $0,+\theta_j,-\theta_j$ are respectively $P_j,(I-P_j-iK_j)/2,(I-P_j+iK_j)/2$. Thus
$$
Q(s)=\sum_\nu H_\nu e^{i\nu(s-1/2)}
$$
with at most $3^m$ terms, where each frequency is a signed sum of the $\theta_j$ and each coefficient is the ordered product of the corresponding three-way choices. Repeated and zero frequencies can be retained with their multiplicities, and conjugate contributions sum to a real result. For $x=s-1/2$ the exact centerline and complete terminal separation are
$$
C(s)=O+dx\sum_\nu H_\nu e\,e^{i\nu x/2}\operatorname{sinc}(\nu x/2),\qquad
C(1)-C(0)=d\sum_\nu H_\nu e\,\operatorname{sinc}(\nu/2).
$$
Both expressions follow by integrating each exponential. The smooth extension $\operatorname{sinc}(0)=1$ handles all vanishing frequencies. The material derivatives $Q',Q''$ use the same terms multiplied by $i\nu,(i\nu)^2$. Substitution into the derivative formulas above gives position, tangents and Hessians of a single field. When all rates vanish the position is identically $X$. For two anchored labels at the terminal time the norm of the displayed terminal vector is exactly their resulting chord. Multiplying all rates by one scalar can attain a proposed chord whenever a true sign-changing interval for that scalar exists. General noncommuting axes need not give a monotone chord law. The free Cartesian correction and all-phase checks still apply.

## A continuous single-frame branch and two independent material coordinates

There is a rigidity implication for the exact single-coordinate statement above when its hypotheses cover the physical surface. Fix one oriented connected $C^2$ immersion $X$, and suppose $Y_0=X$ and $t\mapsto Y_t$ is continuous into $C^2$. At every $t$ assume $Y_t^*e=X^*e$ and the following union is dense in $M$: open sets where $Y_t$ is a fixed rigid image of $X$, and regular closed-level cylinders satisfying the exact single-frame conclusion above. The sets and cylinders may depend on $t$. Then $Y_t$ is an ambient rigid image of $X$ for every $t$.

Indeed on the dense set, the signed second fundamental form $b_t$, for the orientation induced by the fixed material orientation, is $b_0$ for a proper rigid image and $-b_0$ for a reversing one. The set of these two tensors at a point is closed and depends continuously on the point, so $b_t(p)\in\{b_0(p),-b_0(p)\}$ everywhere. If $b_0(p)\ne0$, continuity in $t$ and the initial value select $b_0(p)$ throughout. At a flat point both alternatives agree. The frames of $X$ and $Y_t$ now have the same Gauss–Weingarten equations from the common first and second forms. After matching their oriented frames and position at one point by a proper rigid motion, uniqueness of the linear ODE along coordinate curves extends that agreement on the connected surface. This implication requires the stated density at each time and a fixed source $X$. An already varying physical donor or a further Cartesian field requires its own equations. No density assertion about a numerical trajectory is implicit here.

For a larger family let $\Phi(s,w,x)$ be a spatial rigid motion in $x$ depending smoothly on **two** scalars. At a fixed material and time point, with $s,w$ fixed, put $T=\partial_x\Phi\,dX$ in an orthonormal frame for the prescribed $g$. Its size is $3$ by $2$. The vectors $v_1=\partial_s\Phi$, $v_2=\partial_w\Phi$ are evaluated at $(s,w,X)$. With $V=[v_1,v_2]$ and $B$ the $2$ by $2$ matrix of the two material covectors in that same orthonormal frame, the actual tangent matrix is $T+VB$.

Suppose $\operatorname{rank}V=2$. Let $U$ have two orthonormal columns spanning $\operatorname{im}V$ and let $n$ be a unit normal to their plane. Put $k=n^T T$. For arbitrary point covectors $B$, all tangent matrices have the same row $k$ in the $n$ direction. Conversely every matrix $A$ with $n^TA=k$ is attained uniquely with $B=(V^TV)^{-1}V^T(A-T)$. Since $A^T A=k^Tk+(U^T A)^T(U^T A)$, the smallest pointwise relative operator error over all $B$ is exactly
$$
\inf_B\left\|(T+VB)^T(T+VB)-I\right\|_{\rm op}
   = \max(0,\|k\|^2-1).
$$
For the lower bound test the unit direction $k^T/\|k\|$ if $\|k\|>1$. For attainment take
$$
A=nk+U O[\,I-k^Tk\,]_+^{1/2},\qquad O\in O(2),
$$
where positive part and square root act on the eigenvalues. Its Gram matrix is $k^Tk+[I-k^Tk]_+$. When $\|k\|\le1$, these are all the exact solutions: the in-plane block has prescribed Gram matrix and its polar factor extends to an element of $O(2)$ even if the square root is singular. If $V$ has rank one the preceding one-direction rank calculation applies on its image, with a null direction in $B$. Rank zero leaves $T$ unchanged.

In the physical two-coordinate construction, take the first position $Y_1=C(s)+Q(s)(X-q(s))$ as above and set
$$
Y=o+R_a(w)(Y_1-o)+\ell w a .
$$
Here $a$ is a fixed unit vector for the spatial screw and $\ell$ is its pitch per radian. The two velocities in the point calculation are $R_a(w)Q'(s)(X-q(s))$ and $a\times (Y-o)+\ell a$. The second velocity generally has a different spatial direction from the first. A fixed smooth cutoff $\zeta$ equal to zero and one on the two anchor neighborhoods may both define $s=\zeta e^f/(1-\zeta+\zeta e^f)$ and localize the independent field
$$
w=4\zeta(1-\zeta)\big[c(t)f_1(p)+4c(t)(1-c(t))f_2(p)\big].
$$
The second screw is identically the identity on both neighborhoods. At $c(0)=0$ the initial surface is unchanged when the first frame is also the identity there at time zero. Away from the two neighborhoods, the material two-form $ds\wedge dw$ checks whether the two covectors are independent. The point solution gives directions for joint physical steps while $s,w$ must still be two genuine globally defined fields. Across times the differentials and their prescribed phase profiles must be shared exactly as specified in the position law. The global embedding, normal balls, two rigid-motion components and full-time common metric require separate measurement or proof on the reconstructed surface.

## Integrating the two covectors and eliminating an outer spatial screw

Take one smooth material chart $(x^1,x^2)$, put $z=(s,w)$, and keep the data in the open region $\operatorname{rank}V=2$, $\|k\|<1$. Fix one of the two components of $O(2)$ and a smoothly varying oriented orthonormal plane basis. Write $O=R_\alpha O_*$ there. Undo the material normalization in the pointwise formula above and denote its two ordinary covectors by $b_{a1}\,dx^1+b_{a2}\,dx^2$, $a=1,2$. Their coefficients depend on $(x,z,\alpha)$. The equations for actual potentials are
$$
\partial_i z_a=b_{ai}(x,z,\alpha).
$$
Set $D_i^0=\partial_{x^i}+\sum_j b_{ji}\partial_{z_j}$. Equality of the mixed derivatives of the two potentials gives
$$
(\partial_\alpha b_{a2})\,\alpha_1-(\partial_\alpha b_{a1})\,\alpha_2
       =D_2^0 b_{a1}-D_1^0 b_{a2},\qquad a=1,2.
$$
The coefficient matrix of this system is invertible throughout the chosen region. Indeed $\partial_\alpha B$ in normalized coordinates is the product of the invertible map $V^\dagger U$, the invertible derivative of $R_\alpha O_*$ and the positive definite $[I-k^Tk]^{1/2}$. Reverting to native material coordinates and interchanging the two columns with a sign preserves invertibility. Call the solution $(a_1,a_2)$ and set $D_i=D_i^0+a_i\partial_\alpha$. The horizontal fields $D_i$ now have no $z$ component in their bracket. For data smooth enough to take this bracket, their only possible vertical discrepancy is $(D_1a_2-D_2a_1)\partial_\alpha$. Every exact local graph must annihilate this scalar on its lift. Vanishing on an open regular neighborhood suffices there for local graphs by Frobenius, because the projections of $D_1,D_2$ are the coordinate frame. Equivalently one may integrate in the two orders and compare their actual returns. A zero at a single point supplies no neighborhood theorem. Rank changes, periods and the two anchor regions require separate continuation; a numerical field can be projected onto globally defined spherical trial functions without asserting those conditions.

For the outer screw there is a more direct scalar reduction in the physical search. Write $Y_1=C(s)+Q(s)(X-q(s))$, $v=a\times(Y_1-o)+\ell a$ and $e=v/|v|$. Work where $|v|>0$, including the whole surface when $\ell\ne0$. Undoing the outer rotation gives
$$
R_a(w)^T dY=dY_1+v\,dw .
$$
Consequently the part $P=(I-ee^T)dY_1$, in a $g$-orthonormal material frame, is independent of $w$ and $dw$. If $\mu_1\le\mu_2$ are the eigenvalues of $P^TP$, the smallest relative error over point covectors $dw$ is $|\mu_2-1|$. This follows from the one-covector result with $S=I-P^TP$. Equivalently add a rank-one row in a bottom eigendirection to make that eigenvalue one when it is smaller than one. The orthogonal direction retains eigenvalue $\mu_2$. If $\mu_1>1$ the zero extra row attains the same upper bound. For $\mu_2<1$ any new row has an orthogonal unit vector on which the Gram is at most $\mu_2$, giving the lower bound. For $\mu_2\ge1$ the unalterable horizontal top eigenvalue gives it. The two canonical source values of $|v|\,dw+e^TdY_1$ are $\pm\sqrt{\max(0,1-\mu_1)}$ times a bottom unit covector. They can initialize a global potential, with its actual prescribed endpoint and time dependence.

For example let $u$ be a top unit material eigendirection at a simple $\mu_2$, $t=dY_1(u)$ and $t_h=(I-ee^T)t$. Differentiation gives
$$
\delta\mu_2=2t_h\cdot\delta(dY_1)(u)-2(e\cdot t)t_h\cdot\delta e,\qquad
\delta e=\frac{(I-ee^T)(a\times\delta Y_1)}{|v|}.
$$
Thus one can change the first scalar on the actual spatial donor to lower its horizontal residual at several phases before recovering the second scalar on the same closed material. At a repeated top eigenvalue different Rayleigh rows model directional changes; only direct evaluations establish a finite candidate's measured values. A Cartesian correction applied after the screw generally changes this elimination. If a previous correction is retained, it must be included in the inner donor or explicitly transported through the old screw to recover exactly the same starting position and material derivatives.
