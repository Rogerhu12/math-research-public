# R805. Two nonplanar material heads on one rotation axis, full Euclidean holonomy, and the signed half-torus equations

**Proved.** We retain the complete material torus, target metric, phase interval, and grip of R803. A simultaneous reversal of both material coordinates, represented by a single physical half-turn, permits genuinely nonplanar full end sections. We give these sections explicitly for every phase, compute their forced longitudinal two-jets, and bound both physical principal curvatures on both entire sections. A signed system for the entire intervening half-torus has no division at curvature zeros. Its positional boundary data close both Euclidean periods. We also give an actual closed seed with all six jets and a quantitative whole-image geometry transfer. Solving the signed system between these two prescribed sections at the displaced left head is open. No assertion below treats the trial interior as isometric.

## 1. Signed equations for an entire half

Write $a=.09$, $0\le s\le L=P/2$, $v\bmod 2\pi$, and $A=1+a\kappa_0(s)\cos v$, with the actual wide dent, arclength period $P$, and frozen curvature $\kappa_0$ of [R803](R803-wide-dent-thick-torus-and-nonplanar-meridian-equation.md). For a smooth exact field set $W=F_s/A$, $T=F_v/a$, $N=W\times T$. Then $(W,T,N)$ is a positive orthonormal frame. With $c=A_v/a$, $d=Ab/a$, its equations are
$$
\begin{array}{lll}
W_v=bN,& T_v=hN,&N_v=-bW-hT,\\
W_s=-cT+eN,&T_s=cW+dN,&N_s=-eW-dT.
\end{array}                                                    \tag{1}
$$
Indeed, differentiation of the two lengths and orthogonality gives the in-plane components, and $aT_s=(AW)_v$ gives $c,d$. The three coefficients $h,b,e$ are signed. Commuting the two frame derivatives gives
$$
ahe=Ab^2-A_{vv},\qquad
a h_s=A b_v+2A_v b,\qquad
a b_s=a e_v-A_v h.                                             \tag{2}
$$
For example $W_{sv}\cdot T=-c_v-eh$ and $W_{vs}\cdot T=-bd$. The normal equations of $T_{sv}=T_{vs}$ and $W_{sv}=W_{vs}$ give the two differential rows. For sufficiently regular coefficients these identities are also sufficient on a simply connected lift: solve the orthogonal linear frame systems (1) from one initial frame. The defect of the second evolution under integration of the first obeys a homogeneous linear ODE by the three commutation identities, with zero initial value. Thus both hold. The position form $AW\,ds+aT\,dv$ is closed by the definitions of $c,d$. Its integral supplies $F$ up to a single translation. The projected second fundamental form in orthonormal material directions is
$$
 S=\begin{pmatrix} e/A & b/a\\ b/a&h/a\end{pmatrix}.                    \tag{3}
$$
No division by $h$ enters (1)–(3). For a regular meridian on the branch from R803, $W=-T\times T_v/|T_v|$, so $h=-|T_v|$. If $h=0$ occurs, (2) still charges $Ab^2=A_{vv}$, including its sign. Our converse uses, for example, $C^1$ coefficients, so that classical commutation and this regularity of the reconstructed immersion are available. A general $C^2$ isometry gives the differentiated Codazzi relations in the distributional sense; we do not assert the higher regularity of an unknown solution.

## 2. A spatial rotation removes the longitudinal positional period

Let $Q(x,y,z)=(x,-y,-z)$ about the actual common world $X$ axis. The transverse argument reverses along with the longitudinal argument:
$$
               F(2s_j-s,-v)=QF(s,v),\qquad s_j=0,L.                   \tag{4}
$$
This is a proper ambient rotation. It does not impose $T(v+\pi)=-T(v)$, nor does it require any end meridian to lie in a plane. Suppose a half-domain solution is transversely periodic including position, and its two actual end curves obey $\Gamma_j(-v)=Q\Gamma_j(v)$. On both ends assume the regular branch above, $|T_v|>0$, and the fixed target has $A_s=0$ there, as in R803. Then (4) extends the solution to a full periodic $C^2$ field.

In fact $T(-v)=-QT(v)$, $T_v(-v)=QT_v(v)$ and $W(-v)=-QW(v)$ on each end. Hence $N(-v)=QN(v)$, and the signed $h,b$ are even. Gauss in (2) makes $e$ even there. The actual $F,F_v,F_{vv}$ have the required signed parities by differentiating $\Gamma_j$. Further $F_s=AW$, $F_{sv}=A_vW+AbN$ and $F_{ss}=A_sW+A(-cT+eN)$ give the other three parities. The two extensions compose to translation by $2L$ in the material coordinate and to $Q^2=I$ in **physical position**. There is no residual screw translation. Both axes must be the same affine line. Rotational parts agreeing about two displaced parallel axes would leave a nonzero translation.

For a solver of (2) on a periodic $v$ cylinder, start (1) on the complete right section with its actual periodic frame and position. The $s$ ODE has periodic coefficients in $v$, so both frame and position remain periodic by ODE uniqueness, including their derivatives under the regularity used above. Flatness supplies the $v$ equations. At $s=L$ one must actually match the intended position and frame, or at minimum prove the positional symmetry about the same $X$ axis and the correct finite stroke. A boundary equality of scalar curvatures does not remove an arbitrary rigid displacement. This new closure is distinct from R803's reflection across a common end plane and from the original run61 planar-end mirror subspace.

## 3. Exactly closed, unit-speed, noncentral and nonplanar data at both heads

At each head, use the R803 guide center $C_j(t)$, outward normal $n_j=\pm e_X$, longitudinal direction $d_j=\pm e_Y$ and $z=e_Z$. Right signs are positive, left negative. Put $k_0=1$, $k_L=-3.8$; these are the actual centerline curvatures at these two heads, independent of phase. At the left, the unit-speed centerline tangent is $-e_Y$ and the horizontal second derivative is $1-4.8=-3.8$. Both first arclength curvature derivatives vanish by symmetry. Let
$$
 G(x)=[4q(1-q)]^8,\quad q=4(x-1/4),\quad 1/4\le x\le1/2,
 \qquad G=0\text{ elsewhere}.
$$
Set $u=|\sin v|$. Use $p(v)=G(u)$ for $\cos v\ge0$ and $p(v)=G(1-u)$ otherwise. With $E_0=.0003$, $E_L=-.8E_0$, define $\epsilon_j=E_j\sin^2 t$, $0\le t\le\pi/2$, $\psi=\epsilon_j p(v)$ and
$$
 T_j=-\sin v\, n_j+\cos v(\cos\psi\,z+\sin\psi\,d_j),
 \qquad
 \Gamma_j(v)=C_j(t)+a n_j+a\int_0^v T_j(w)\,dw.                    \tag{5}
$$
The bumps vanish on neighborhoods of the quadrant junctions, and have zero derivatives through order seven at their own support endpoints. The vectors have unit length exactly. On $[0,\pi]$ the $d_j,z$ components integrate to zero: on the first quadrant change variables $x=\sin v$ from 0 to 1; on the second it returns from 1 to 0 and the integrand uses $G(1-x)$, with exactly the same integral. The horizontal contribution over this half is $-2 n_j$. Thus $\Gamma_j(0)=C_j+a n_j$ and $\Gamma_j(\pi)=C_j-a n_j$ both lie on the same physical axis. The tangent satisfies $T_j(-v)=-QT_j(v)$, giving $\Gamma_j(-v)=Q\Gamma_j(v)$ and full transverse closure. The positions and all jets near $v=0,\pi$ are those of the actual circular section. For example $|v-\pi|\le.10$ has $u<.10$ and $1-u>.90$, outside the support. The signed longitudinal center displacement of R803 therefore remains available with the real extremal material label.

For every $t>0$, $v_*=\arcsin(3/8)$ has $p(v_*)=1$ and $p(v_*+\pi)=0$. The opposite tangents are not negatives. There are unchanged open arcs with two independent tangent directions in the $n_j,z$ plane, as well as a point having a nonzero $d_j$ tangent component. Consequently the whole end curve is not planar. Its planar projection onto $n_j,z$ is embedded: on each open half-period the $n_j$ coordinate is strictly monotone; the $z$ coordinate is positive for $0<v<\pi$ and negative for $-\pi<v<0$, since its derivative is $a\cos v\cos\psi$ and the half-integral is zero. The inverse image of either extreme $n_j$ coordinate is one material label. This also proves embedding in space.

Write $U=\cos\psi\,z+\sin\psi\,d_j$ and $V=\partial_\psi U$. Then
$$
 |T_{j,v}|^2=1+\cos^2 v\,\psi_v^2\ge1.
$$
Hence $W=-T_j\times T_{j,v}/|T_{j,v}|$, $N=W\times T_j$, $h=T_{j,v}\cdot N$ and $b=W_v\cdot N$ are globally defined on both complete end curves. Define $e=(Ab^2-A_{vv})/(ah)$ **only on these proven nonzero ends**. The longitudinal Cauchy data for (5) are the actual $F_s=AW$, $F_{ss}=A(-cT_j+eN)$ and $F_{sv}=A_vW+AbN$. They depend on the full spatial sections and pay all three Gram components and their first longitudinal derivatives on the two end curves. In particular choosing only a displaced circle plus an independently fitted normal would not impose these data.

## 4. True curvature charge of the two boundary jets

Writing $x=8(u-3/8)$ on the support gives $G=(1-x^2)^8$. Consequently $|G'|\le128(14/15)^7/\sqrt{15}<20.6$, and $|G''|\le1024$: in the expression $-1024(1-x^2)^6(1-15x^2)$ the additional interior extremum of the absolute value after $x^2=1/15$ occurs at $x^2=1/5$ and has factor $2(4/5)^6<1$. Therefore $|\psi_v|\le20.6 |\epsilon_j|$ and $|\psi_{vv}|\le1044.6|\epsilon_j|$. In the orthonormal basis $T_j,S=-\cos v\,n_j-\sin v\,U,V$ the angular derivative is $S+\cos v\,\psi_v V$. The standard signed frame derivative $|b|=|\det(T_j,T_{j,v},T_{j,vv})|/|T_{j,v}|^2$ now gives
$$
 |b|\le 2|\psi_v|+|\psi_{vv}|+|\psi_v|^3<.326,qquad
 |h|<1.000020 .
$$
Here the determinant numerator up to orientation is $-2\sin v\,\psi_v+\cos v\,\psi_{vv}-\sin v\cos^2 v\,\psi_v^3$. Since $A\ge1-.09(3.8)=.658$, (2) gives $|e|/A\le b^2/(a|h|)+3.8/(.658|h|)<6.97$. From (3), the maximum absolute row sum is below $14.74$. In particular both full end principal curvatures in all phases satisfy the focal necessary condition $14.74<1/(.03\times2.20592)$. This is not a bound on principal curvatures throughout the intervening material.

The first implementation's exploration default $.025$ (Git blob `aba2b0ad261aa68d4fb7f49fa7fcaf8518632d5d`) is explicitly ruled out on this same end problem. At $v_*$ one has $\psi_v=0$, $|\psi_{vv}|=1024|\epsilon_j|\cos^2 v_*$. Thus $|b|=1024|\epsilon_j|\cos^3 v_*$. At the fully displaced right end of the $.025$ choice the off-diagonal principal-form entry $|b|/a>220$. The spectral norm is at least the absolute value of this entry. A $C^2$ surface of reach $.03D_0$ with $D_0\ge2.18$ cannot contain that forced jet. The source linked below chooses $.0003$ and retains the actual macroscopic longitudinal stroke.

## 5. Closed physical field and full-phase transfer bound

Let $X_t$ be the complete R803 seed, and for each signed $u=s-s_j$ let $\chi$ be an even $C^3$ cutoff equal to one for $|u|\le.07$ and zero for $|u|\ge .14$. Use $1-(35x^4-84x^5+70x^6-20x^7)$ in the transition, $x=|u|/.07-1$. Write $d_i$ for the difference of the prescribed $i$-th longitudinal jet at the end and the actual guide jet, $i=0,1,2$. On the full material torus set
$$
 Y_t=X_t+\sum_{j=0,L}\chi(u)\bigl(d_0(v)+u d_1(v)+u^2d_2(v)/2\bigr).
$$
The collars are disjoint. The parity proved in Section 2 holds for the correction terms and for the actual R803 guide, with the signed $u$ reversed at both heads. This gives both full periods, all six physical two-jets, literal right grip, and the real extremal endpoint labels. At phase zero $Y_0=X_0$. The far left head still gives held displacement $>.465$ compared with the whole initial image and the two opposing head labels still force $D_1-D_0>.439$, whence $\delta_E>.219$ if the field is embedded. Away from the collars the guide's full longitudinal metric defect remains. This interpolation defines a seed for the physical boundary problem and does not solve (2). The companion source [r805_halfturn_cauchy_torus.py](../scripts/resume_20261126/r805_halfturn_cauchy_torus.py) evaluates the changes by differentiating the physical position twice. Its finite Gauss quadrature approximates the explicit integral (5), split exactly at the support boundaries; the identities in Sections 2–4 concern (5) itself.

Here is an explicit, entire two-sided geometry allowance for a completed physical field $Z_t=X_t+f_t$, including the integrated solution of (1) if obtained. Assume
$$
 \|f_t\|_\infty\le10^{-5},\quad
 \|d f_t\|_{g(X_t)}\le .001,\quad
 \|\nabla^2 f_t\|_{g(X_t)}\le .1,                                   \tag{6}
$$
uniformly over both periods and all phases. The Hessian is covariant for the **actual phase guide metric**, using the flat codomain connection. Then each $Z_t$ is embedded with reach $>.071$. To verify this, let $d=|X_t(p)-X_t(q)|$, $r=.09$, $\delta=.001$, $m=10^{-5}$. If $d\le r/5$ the chord remains within $d/2$ of the guide, and nearest projection has derivative norm at most $(1-d/(2r))^{-1}\le10/9$. This differential bound follows by differentiating the signed normal chart, whose factors in principal directions are $1-u k_i$, with $|k_i|\le1/r$. Projecting the chord gives a path of length at most $Cd$, $C=10/9$. A shortest guide geodesic has length at most that amount. Hence the new chord $d'\ge(1-C\delta)d>0$. Along the old unit-speed geodesic the new position acceleration has norm at most $1/r+.1$, and its initial velocity is tangent to the new surface. Therefore
$$
 2\,|n'_p\cdot (Z_t(q)-Z_t(p))|/(d')^2
 \le(1/r+.1)C^2/(1-C\delta)^2 <1/.071 .
$$
For $d\ge r/5=:d_0$, $d'\ge d-2m>0$. The original unit tangent components of the new normal have norm at most $\delta$ since it annihilates $dZ_t$; with compatible signs $|n'_p-n_p|\le2\delta$. The two old normal balls of radius $r$ give $|n_p\cdot(X_t(q)-X_t(p))|\le d^2/(2r)$. The new quotient is bounded by
$$
 \frac{1/r+4\delta/d_0+4m/d_0^2}{(1-2m/d_0)^2}<1/.071 .
$$
The derivative bound ensures immersion, and the new chord estimates for both distances prove global injectivity. The two distinct-point tangent-ball inequalities imply reach at least the reciprocal of their uniform quotient bound: a nearest point has a normal displacement, and if another nearest point existed at distance smaller than that reciprocal, expanding the two squared distances would violate the inequality. This proves the claim, including nonlocal normal collisions.

By compactness and $C^2$ continuity in the common amplitude parameter down to zero, some fixed positive amplitude in formula (5), with the same finite interval $0\le t\le\pi/2$ and the same material, satisfies (6) for this seed. The $.0003$ proof above pays both complete end curvatures, not (6) throughout the closed seed. In fact the particular small-gradient budget (6) cannot be used to certify an exact macro endpoint on this guide. Choose final centerline angle $\theta=.40$, in the right constant $R=1/4$ plateau away from the narrow positive compensator and the left dent. Its final arclength $s$ is less than $.40$, so the initial station has $\kappa_0(s)=1$, while $\kappa_{\pi/2}(s)=4$. At $v=0$ the guide speed is $1.36$ and the prescribed speed is $1.09$. The reverse triangle inequality forces $|f_s|/1.36\ge.27/1.36>.198$. Thus (6) proves a two-period geometry allowance for the seed, while an exact or near-exact macro solution requires its own geometric test allowing this physical change of derivative. Neither test removes the full intervening fixed-metric problem or replaces actual fixed-problem refinement, all-phase geometry and meshes.
