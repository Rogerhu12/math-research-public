# R1288. An exact circular-tube flex must break the half-period symmetry of transverse curvature

**Proved.** Start with the actual ten-wave tube of radius $2/5$ used in Run165. In a differentiable isometric motion its total mean curvature gives an identity for the complete transverse curvature and torsion fields. The right side involves only the first angular harmonic of $(p-1)^2/p$, where $p$ is the curvature of a material meridian multiplied by $2/5$. If $p(s,v+\pi)=p(s,v)$ at every phase, the complete motion consists of marked Euclidean congruences. The hypothesis allows nonplanar meridians. The proof also applies to several time regularities below differentiability. It does not require a reach bound.

This is an exact-motion result. It supplies neither a positive one-part-per-million error floor for a general sequence nor an obstruction for unrestricted nonsymmetric spatial sections. The last section gives the necessary quadratic identity for the first variation and an explicit pair of adjacent angular frequencies which can pay that particular identity.

## Fixed field and notation

Let $\widehat C(q)=(\cos q,\sin q,\epsilon\sin(10q))$, $\epsilon=1/200$, and parameterize its closed center by its actual arclength $s$, of period $\ell$. Let $U_1,U_2$ be the periodic Bishop normal frame with $U_1(0)$ inward and $U_1\times U_2=C'(s)$. For reference, put $u=10\epsilon\cos(10q)$, $W=(1+u^2)^{1/2}$, $E=-e_r$, $D=C'(s)\times E$, and
$$
 P(q)=\frac1{10}\arcsin\frac{10\epsilon\sin(10q)}
                                     {\sqrt{1+(10\epsilon)^2}} .
$$
The frame is $U_1=E\cos P-D\sin P$, $U_2=E\sin P+D\cos P$. The spin of $(E,D)$ per unit $q$ is $u/W=P'(q)$, which verifies the connection and the full period. Write $\gamma_i=C''(s)\cdot U_i$, $e(v)=(\cos v,\sin v)$ and $\rho=2/5$. Then
$$
 X=C+\rho(U_1\cos v+U_2\sin v),\qquad
 g=h^2\,ds^2+\rho^2\,dv^2,\qquad h=1-\rho\gamma(s)\cdot e(v).
                                                               \tag{1}
$$
In particular $h_{vv}=1-h$. Since $|\widehat C_q|\ge1$ and $|\widehat C_{qq}|\le\sqrt{1+(100\epsilon)^2}$, $|1-h|<.448$, $h>.552$. Two actual curvature vectors span $\mathbb R^2$. At $q=0$ the second frame component vanishes and the first equals $1/(1+.05^2)$. At $q=\pi/20$ the material speed is one, $\widehat C_{qq}=E-.5e_z$, $D=e_z$, and $0<P=\arctan(.05)/10<.005$. The second component is $\sin P-.5\cos P<-.49$. All these statements refer to the initial metric, including in comparisons at later phases.

The general argument only uses a closed circular tube (1) with $h>0$, a periodic parallel frame and two independent center curvature vectors. Let $F(t)$ be closed $C^2$ immersions with $F(0)=X$ and exactly the fixed metric (1). All material circles and their derivatives are taken in these common coordinates; the domain is the entire two-torus. Use the continuously oriented normal $n=F_s\times F_v/(h\rho)$ and second form $\mathrm{II}_{ij}=F_{ij}\cdot n$. Write $H=\tfrac12\operatorname{tr}_g\mathrm{II}$. The sign convention gives positive curvature $1/\rho$ in the transverse direction at the initial tube.

## Total mean curvature along the material path

Here is the variation and its regularity. On any path of oriented immersions differentiable in the $C^2$ norm, let $V$ denote its velocity and set $A=\tfrac12 g^{-1}\dot g$. Pointwise there is a unique ambient vector $Y$ with
$$
 dV=dF\circ A+Y\times dF .
$$
After the symmetric tangent part is subtracted, the two tangential components left form a skew matrix, and the remaining two normal components determine the two tangential coordinates of $Y$. Hence $Y$ is $C^1$ and $\dot n=Y\times n$. When differentiating $\mathrm{II}_{ij}$, the two pure $Y$ rotations cancel. Tracing and differentiating the inverse metric gives
$$
 2\dot H=-\operatorname{tr}(A\,g^{-1}\mathrm{II})
                -d\langle Y,dF\rangle(e_1,e_2).
$$
Indeed in an oriented orthonormal pair, the remaining trace of $(\partial_iY)\times dF(e_i)$ equals the negative of that exterior derivative. Also $\partial_t dA_g=(\operatorname{tr} A)dA_g$. Integrating over the closed surface proves
$$
 \frac{d}{dt}\int H\,dA_g
    =\frac14\int\langle 2H g-\mathrm{II},\dot g\rangle_g\,dA_g .       \tag{2}
$$
Thus $\mathcal M=\int H\,dA_g$ is constant on every $C^1$ path in $C^2$ with common $g$. In particular the conclusion does not assume that mean curvature is preserved pointwise.

A version with a weaker time assumption will also be useful. For two sufficiently $C^1$-close immersions $F,F+Z$ with the same metric, interpolate in world coordinates by $F_\theta=F+\theta Z$. Its metric is
$$
 g_\theta=g-\theta(1-\theta)dZ\cdot dZ .
$$
All interpolants are immersions for this estimate. In a fixed finite material atlas, their curvature density defining the integrand in (2), including both inverse metric factors and the area element, is a smooth function of their first and second derivatives on the uniformly nondegenerate jet range. It differs from the density at $\theta=0$ by at most $C\|Z\|_{C^2}$. As $\dot g_\theta=(2\theta-1)dZ\cdot dZ$ and $\int_0^1(2\theta-1)d\theta=0$, subtract the density at zero in the integral of (2) to obtain
$$
 |\mathcal M(F+Z)-\mathcal M(F)|
                 \le C\|Z\|_{C^1}^2\|Z\|_{C^2}.                       \tag{3}
$$
The constant is uniform along the compact image of a continuous path in $C^2$ and sufficiently short chords in that image. Summing (3) over equal time partitions proves constancy, for example, if the path is $C^\alpha$ in $C^2$ for $\alpha>1/3$. It also proves constancy for a path which is $1/2$-Hölder in $C^1$ and merely continuous in $C^2$, since the sum of the squared $C^1$ increments is bounded and the maximum $C^2$ increment tends to zero. We do not claim (3) gives constancy for arbitrary continuous paths in $C^2$.

## An identity on the whole torus

Consider a phase sufficiently close to one with the reference transverse form, so $\mathrm{II}_{vv}>0$ on the whole torus. The following calculation applies at any phase with this same sign and the same total mean curvature. The transverse curves are closed geodesics with $|F_v|=\rho$. Their unit-speed parameter is $\rho v$. Equivalently $\nabla_{\partial_v}\partial_v=0$, directly from (1). Set $T=F_v/\rho$, $N=n$, $B=T\times N=F_s/h$. Then $T_v=pN$, where $p=|T_v|=\mathrm{II}_{vv}/\rho>0$. Write $N_v=-pT+bB$, $B_v=-bN$. Here $p/\rho$ is space curvature and $b/\rho$ is Frenet torsion where interpreted classically. These formulas only need $C^2$ of $F$ because the frame comes directly from its first derivatives. The sign chosen for torsion is immaterial in the energy below.

From $F_s=hB$ one obtains $\mathrm{II}_{sv}=-h b$. The curvature of the metric (1) is $K=-h_{vv}/(\rho^2 h)$. The Gauss equation gives
$$
 \mathrm{II}_{ss}=\frac{h^2 b^2-h h_{vv}}{\rho p},\qquad
 2H\,dA_g=\left(hp+\frac{h b^2-h_{vv}}p\right)ds\,dv .               \tag{4}
$$
For a $C^2$ immersion the Gauss equation is valid with this smooth fixed metric. One verification uses the continuous moving-frame connection: its distributional curvature equation follows by differentiating the $C^1$ orthogonal frame, and the intrinsic component has the smooth intrinsic connection of (1). The other side is a continuous quadratic polynomial in $\mathrm{II}$, giving pointwise equality.

On the initial surface $p=1$ and $b=0$. Subtract both instances of (4), use constancy of $\mathcal M$ and $h_{vv}=1-h$. With all integrals below in $ds\,dv$ over the full material torus, this gives
$$
 \boxed{\displaystyle
   \int(p-1)+\int\frac{h b^2}{p}
       =\int (1-h)\frac{(p-1)^2}{p}.}                                  \tag{5}
$$
For example the local difference before integration is
$(p-1)+h b^2/p-(1-h)(p-1)^2/p$, so no angular derivative was discarded at either seam.

For each fixed $s$, $\int_0^{2\pi}p\,dv\ge2\pi$ by the total curvature inequality for closed curves. Briefly the tangent curve $T(v)$ on the unit sphere has length $\int p$. It has mean zero because the spatial curve closes at constant speed. For almost every unit vector $a$, $a\cdot T(v)$ takes both signs and its zeros count at least twice. The set where it vanishes identically has spherical area zero. The integral over $a\in S^2$ of the number of zeros equals $4\int|T_v|\,dv$: parameterize each circle of $a\perp T(v)$ by its angle, apply the area formula with multiplicity, and integrate its Jacobian $|a\cdot T_v|$ on that circle. A local perpendicular basis suffices, with disjoint material patches up to their boundary. This proves the inequality directly here.

In particular the two terms on the left of (5) are nonnegative. If $f(p)=(p-1)^2/p$ and $p^\pi(s,v)=p(s,v+\pi)$, this field obeys the quantitative restriction
$$
 0\le\int(p-1)+\int h b^2/p
       =\tfrac12\int (1-h)\bigl[f(p)-f(p^\pi)\bigr]
       \le .224\int |f(p)-f(p^\pi)| .                                  \tag{6}
$$
Thus the relevant curvature imbalance is its weighted first harmonic. General large planar or spatial anisotropy at even angular orders need not supply it.

## Consequence for a half-periodic scalar curvature

Assume $p(s,v+\pi)=p(s,v)$ at the phase under consideration, with $\mathrm{II}_{vv}>0$. Equation (6) gives $b=0$ everywhere. The frame formula $B_v=0$ yields a single $C^1$ field $B=B(s)$ for the whole transverse circle. In particular $F_s=hB(s)$. Its second $v$ derivative is the continuous $h_{vv}B$. Integrating $F_s$ in $s$ and then differentiating twice in $v$ gives $\partial_s F_{vv}=h_{vv}B$. Since $F_{vv}=\rho p N$ is perpendicular to $B$, $p$ is independent of $s$.

Moreover $B_s\cdot T=-h_v/\rho$ and $B_s\cdot N=-h_{vv}/(\rho p)$, obtained by differentiating the two orthogonality relations in $s$. Differentiating the second equality in $v$ gives
$$
                    (h_{vv}/p)_v=-p h_v .                              \tag{7}
$$
This initially only differentiates the combination on the left. For the two independent stations from (1), write $c(s,v)=1-h=\rho\gamma(s)\cdot e(v)$. Then the two functions $c(s_i,v)/p(v)$ are $C^1$ by (7). The station matrix is invertible, so both $\cos(v)/p$ and $\sin(v)/p$ are $C^1$. This gives $1/p\in C^1$ on the full circle. Equation (7) now says
$$
      (1/p-p)c_v - (p_v/p^2)c=0
$$
at both stations. At every $v$, the two rows $(c_v,c)$ are independent, since $(e_v',e_v)$ is an orthonormal pair and the two $\gamma$ vectors are independent. It follows that $p=1$ everywhere. Formula (4) and the transverse and mixed components now give precisely the full initial second form as well as the same first form. The Gauss--Weingarten frame with matched initial position and orientation is unique along each material path; integrating position gives $F=\mathcal R X$ on the entire torus for a single Euclidean motion.

Finally let every phase of a family have the half-periodicity of $|T_v|$, without assuming it never vanishes. The set of phases whose *signed* quantity $\mathrm{II}_{vv}/\rho$ equals one everywhere is closed by $C^2$ continuity and contains time zero. Near any such phase the signed quantity stays positive on the whole compact torus. Apply the preceding proof at every neighboring phase to restore $p=1$ and $b=0$. The set is also open and hence equals the whole time interval. The same proof applies if only $f(p)=f(p^\pi)$ is known at every positive-sign phase. In particular the material displacement and image change are both zero modulo rigid motions on any motion in this class.

A spatial closed curve can satisfy the curvature symmetry. The R1261/R1269 section has $T=(-\sin v,\cos v\cos(\eta\sin v),\cos v\sin(\eta\sin v))$, so $|T_v|^2=1+\eta^2\cos^4v$. For small nonzero $\eta$ its tangents at $0,\pi/2,\pi/4$ span three dimensions. The two transverse values of $T$ at antipodal arguments cancel in the horizontal plane, and the vertical component integrates to zero (it is a multiple of the derivative of $\cos(\eta\sin v)$). Thus this is an actual nonplanar closed section with the stipulated scalar symmetry. R1269 permits other unrestricted spatial sections and demands the global metric return separately. R1268 instead assumes planar fibers and two exact transverse coefficients, obtaining a numerical longitudinal-error estimate for different initial tubes. Neither assumption of planarity nor that single-phase approximate estimate enters (5).

## First nontrivial order of a smooth physical motion

For this paragraph assume two time derivatives and three continuous spatial derivatives, including the mixed derivatives used below. At the initial phase decompose $\dot T=A N_0+D B_0$ on each circle; $A,D$ are real angular functions of $s,v$. Its position period gives $\int D\,dv=0$ and $\int A(\cos v,\sin v)\,dv=0$. With $N_{0v}=-T_0$, $B_{0v}=0$ one computes
$$
       \dot p=A_v,\qquad \dot N=-A T_0+D_v B_0,\qquad
                           \dot b=D_{vv}+D .
$$
The scalar $D$ here is a variation component, unrelated to a diameter. Write $\ddot T=-(A^2+D^2)T_0+E_1 N_0+E_2 B_0$. Twice differentiating $p=|T_v|$ gives $\ddot p=(E_1)_v+D_v^2-D^2$. The periodic derivative integrates to zero. The coefficient of the second power of time in (5) is consequently
$$
 \frac12\int (D_v^2-D^2)+\int h(D_{vv}+D)^2
                        =\int(1-h) A_v^2.                              \tag{8}
$$
The first integral is nonnegative since $D$ has zero mean on every circle. In particular a curvature variation $A_v$ whose square has no first harmonic anywhere forces $D_{vv}+D=0$ everywhere. At that order each out-of-plane tilt is then a first harmonic. This conclusion does not assert that the additional longitudinal equations have arbitrary solutions for $A,D$.

There is a useful scope check. On a variation already satisfying the entire periodic linearized Gauss--Codazzi system, (8) also follows from that system itself. Indeed put $P_1=A_v$, $C_1=D_{vv}+D$, $u=1-h$, and $L_f=-f\partial_v-2f_v$. The nonlinear compatibility of the Frenet frame is
$
 \rho p_s=-h b_v-2h_v b,\qquad
 \rho b_s=\big[(h_{vv}-h b^2)/p\big]_v+p h_v .
$
For example $T_s=(h_v B-hbN)/\rho$ and $N_s=(hb T+(h_{vv}-hb^2)B/p)/\rho$ give both equations by differentiating the frame in $s,v$ in the two orders. At the circle they linearize to $\rho(P_1)_s=L_hC_1$, $\rho(C_1)_s=L_u P_1$. Both functions have zero Fourier modes at $0,\pm1$ by the material period and the formulas for the variation. On positive modes $n\ge2$ differentiate the periodic expression
$
 \operatorname{Im}\sum_{n\ge2}w_n\overline{(P_1)_n}(C_1)_n,\qquad
              w_n=\frac1n\left(1+\frac1{2(n^2-1)}\right).
$
With Fourier convention $e^{inv}$, $iL_f$ has diagonal $nf_0$ and sends mode $n$ into $n+1,n-1$ with respective coefficients $(n+2)f_1,(n-2)f_{-1}$ for $f=h,u$. In the real quadratic forms in the derivative, neighboring coefficients add with weights $(n+2)w_{n+1}+(n-1)w_n=2$. The diagonal weight is $nw_n=1+1/[2(n^2-1)]$. Thus integrating in $s$ gives $\int hC_1^2+\frac12\int C_1(-\partial_v^2-1)^{-1}C_1=\int uP_1^2$, exactly (8). The inverse here is restricted to the high modes; its middle quadratic form is $\int(D_v^2-D^2)$. Truncation and passage to the limit are justified by the stated smoothness, or by the bounded neighboring-mode coefficients after weighting. Accordingly (8) is not a further obstruction on an already verified full linearized kernel. Identity (5) directly constrains the actual finite fields.

For an explicit check of the useful angular coupling in (8), take a smooth $\zeta(s)$ supported away from the two marked stations in an interval with $\gamma_1>0$. Such intervals exist by the first station and continuity. Take $A=\zeta(\sin2v+\sin3v)$ and $D=\zeta\sqrt{4\rho\gamma_1/7}\sin2v$ on that interval, and zero elsewhere. The variation has zero whole-curve tangent mean and vanishes at the marked stations. At each $s$ the right integral over $v$ is $6\pi\rho\gamma_1\zeta^2$ and the left one is $(21\pi/2)(4\rho\gamma_1/7)\zeta^2$, exactly the same. This identifies adjacent angular modes which can pay the quadratic mean-curvature cost. It only solves the displayed integral condition. A true branch still needs the full common metric, spatial and temporal regularity, world periods, macroscopic movement and the required reach.

The complete R1268 text used for comparison has Git abf2711025301d10ee50c14d2e9d4c8cbdc9e574. The complete R1269 text has Git 12362db59b73b43b97eed25682b3e1618a9cdc57. This proof changes no scientific source or frozen input.
