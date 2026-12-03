# Freeing the spherical scale, polar angle and regular first-mode amplitude in the two polar residuals

**可信度：已证明的变分公式。** 尚未由此得到有限共同零点、完整闭等距族或宏观终腰可达性。

Fix a regular positive [inverse material](R938-a-functional-inverse-construction-of-closed-inputs-with-an-exact-waist-mode.md), for example [the measured finite 2336 point](R938-one-actual-finite-step-on-the-five-window-full-transfer-leaf.md). Its compact canonical core is $[0,S]$, $w=0$ on the inlet collar, $w=1$ on the spherical tail, and $q=w^2-w'/2$. Let $Y,U$ solve $Y''=qY,\ U''=qU$ starting at $(Y,Y',U,U')=(1,0,0,1)$. Write $V=Y'$. Assume $Y>0$, $d=Y_e^2-V_e^2>0$ and $H_4 H_6\ne0$; a subscript $e$ denotes $S$. The physical scale $\chi=\sqrt d$ and polar parameter $x=(Y_e-V_e)/(Y_e+V_e)$ depend on the material.

## Regular first mode with a free polar amplitude

For a smooth $g$ supported inside the core away from the inlet collar, set $w_\theta=w+\theta g$. The same collar and spherical tail persist, and
$
 q_\theta=q+\theta Q+\theta^2g^2,\qquad Q=2wg-g'/2,\qquad
 a_\theta=a\exp\!\left(-2\theta\int_0^s g\right),\quad b_\theta=a_\theta'/2 .
$
This positive first field solves $a_\theta''=4q_\theta a_\theta$. On the tail $b_\theta=-a_\theta$, the exact regular spherical first Robin condition. Its amplitude may change. There is no transfer or moment constraint on $g$. In the log-control $f=-2\int_0^\cdot g$ the two initial traces and the far derivative vanish; the far value is free. Openness of $Y>0$ and $d>0$, together with the physical inverse reconstruction, gives a closed rotational reference for all sufficiently small $\theta$.

## Two endpoint weights for the entire core

For any potential variation $Q$, put $A(t)=\int_0^tY^2Q$, $B(t)=\int_0^tYUQ$ and $C(t)=\int_0^tU^2Q$. Variation of constants and $YU'-VU=1$ give
$
 \dot Y=U A-Y B,\quad \dot V=U'A-VB,\quad
 \dot U=U B-Y C,\quad \dot U'=U'B-VC .
$
It follows that $\dot x=\int_0^S P_xQ$ and $\dot d=\int_0^S P_dQ$ with
$
 P_x(s)=-\frac{2Y(s)^2}{(Y_e+V_e)^2},\qquad
 P_d(s)=2\{(Y_eU_e-V_eU'_e)Y(s)^2-dY(s)U(s)\}.                 \tag{1}
$
Indeed $\dot x=2(V_e\dot Y_e-Y_e\dot V_e)/(Y_e+V_e)^2$ and $\dot d=2(Y_e\dot Y_e-V_e\dot V_e)$. While $U^2$ is absent from (1), the second fundamental column is needed for actual vertical registration.

Use the [15-state annular equation and true disk terminal map](R938-the-local-cubic-and-fifth-adjoints-on-the-physical-transfer-leaf.md) $X'=F(X,q,d)$, $\Psi(X_e,x)=(C_{24},C_{36},C_{44},I_3,I_5)$. The $a,b$ components transport its actual first field and the last coordinate is the complete fifth annular Wronskian. Let $E$ inject the three free waist coefficients at their initial coordinates. At the baseline choose these so the three $C$ entries vanish. For the five rows solve
$
 -\lambda'=\lambda F_X,\qquad \lambda(S)=\Psi_X,\qquad
 J_d=\int_0^S\lambda F_d\,ds .
$
The partials treat $d,x$ as independent arguments. The true five-vector of potential weights is
$
 P=\lambda F_q+\Psi_x P_x+J_dP_d .                              \tag{2}
$
Indeed $\dot X'=F_X\dot X+F_qQ+F_d\dot d$. Integration against the adjoint and (1) give (2). For an endpoint map that also explicitly uses $d$, add $\Psi_d$ to $J_d$; the five displayed functions explicitly use only $X_e,x$. The normalized outputs are $I_3=-a_eR_{32}$ and $I_5=J_{5,e}+a_eP_{52}$, including variation of $a_e$. The fifth function is the resonant obstruction on $I_3=0$ and uses the specified free-waist convention elsewhere.

Let $M=\lambda(0)E$, with blocks $M_C,M_I$ in output order. $M_C$ is lower triangular with diagonal $H_4,H_6,H_4$. Solving the three end constraints for the waist changes yields
$
 D(I_3,I_5)[g]=\int_0^S (P_I-M_I M_C^{-1}P_C)(2wg-g'/2)\,ds . \tag{3}
$
The geometric scalars are independent of the waist correction. When all the unit-frequency transfer moments vanish, (1) pairs to zero and (3) agrees with the fixed-transfer derivative. For completely free variations on an open interval the two derivatives have rank two precisely when the two scalar distributions $(2w+\partial_s/2)(P_I-M_I M_C^{-1}P_C)$ there are independent, by testing against arbitrary compactly supported smooth $g$. This criterion supplies neither measured rank nor a finite common zero.

The normalization can move appreciably. For the actual matched lower and conventionally continued fifth polar fields $R_{32}=-I_3/a_e$ and $R_{52}=-I_5/a_e$, by their respective Wronskian identities. The physical derivative therefore includes
$
 Da_e[g]=-2a_e\int_0^Sg,\qquad DR_{j2}[g]=-DI_j[g]/a_e+(I_j/a_e^2)Da_e[g],\qquad j=3,5.
$
A finite reference-selection step can require a simultaneous fractional decrease of all four magnitudes and of the physical weak-window violation below. This prevents an apparent joint decrease obtained solely by shrinking the first-mode polar amplitude. The two fifth quantities have the same conditional meaning off the cubic zero locus. The fifteen-state initial vector is $(1,0,1,0,0,c_{24},0,0,0,c_{36},0,0,c_{44},0,0)$ in the state order of the cited source. It has no $d$ partial at fixed waist variables. Thus no additional initial $d$ term enters (2).

## Physical geometry and the terminal waist move with the same control

For cylindrical halfheight $h$ the actual meridian is $p=1/Y,\ z=h+\chi U/Y$, and its signed principal coefficients are
$
 l_0=\chi Y/(d+V^2)^{1/2},\qquad n_0=\chi qY^3/(d+V^2)^{3/2}.
$
The pole height is $h+\chi U_e/Y_e+(1-V_e/Y_e)/\chi$. The actual diameter is twice the maximum centered radius on the core, waist and pole: on the spherical tail the squared centered radius is affine in the cosine of latitude. The maximum absolute curvature includes both core coefficients, the belt and the sphere. The signed-normal argument gives the actual initial reach as the reciprocal of that maximum. Equivalently, on the rotational reference the circumferential horizontal curvature is $l_0>0$ and $l_0\ge r|l_0n_0|$ for $r$ the reciprocal maximum. Its two spherical poles are positive definite. The [whole-sphere horizontal-curvature criterion](R938-global-reach-of-a-mixed-sphere-from-the-horizontal-normal-curvature-of-its-true-immersion.md) therefore supplies the same global lower bound, and a normal curvature at its maximizer gives the reverse inequality. [Whole-surface argument](R938-compact-inverse-shoulder-changes-preserve-the-entire-exterior-diameter-and-reach.md)

If the original planar terminal waist is sought, start the following integrals at zero at the end of the unchanged flat inlet:
$
 T'=\sqrt{d+V^2}/Y^2,\qquad Z_1'=pT',\qquad
 \Xi'=T'Z_1/p^2,\qquad {\cal V}'=|V|/Y^2 .
$
Then $T$ is physical meridian arclength, $\Xi=\int_0^T p(v)\int_v^T p(z)^{-2}dz\,dv$ and $\mathcal V$ is the radius total variation. For the triangular window of half-width $.60$, the necessary mixed-sign inequality at endpoints with $q>0$ is
$
 \frac{d qY^3}{5(d+V^2)^2}
 \le .040625+5{\cal V}+\frac{20}{.60^2}\Xi .                    \tag{4}
$
It uses the positive principal branch at this endpoint of a continuous path from the rotational reference. The weaker physical bound $B=5$ is valid because the initial waist has diameter two. At $q\le0$ the displayed excess is automatically nonpositive. Every term of (4) must be recomputed on a new material. A candidate needs its own diameter, absolute curvature, spherical tail, subordinate harmonics and physical prefix window as well as both polar residuals. [Physical weak-window proof](R938-the-three-strict-inverse-inputs-exclude-the-original-planar-terminal-oval.md)

The earlier first-shoulder budget kept three transfer entries, the far first amplitude and the remaining core fixed. Equations (1)–(4) allow all interior pieces to vary. They establish the derivative with moving pole terms for selection of initial references. They do not establish a finite closed common-metric bending.
