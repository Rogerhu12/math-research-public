# Two resonant angular modes give an exact axial first stroke, with a directed obstruction at a true flat point

**Status: proved for the specified fixed input and first velocity.** A closed embedded torus admits the full zero-strain relative axial first stroke below. The indicated first field has no genuine second-order extension on this input, irrespective of angular spectrum. This leaves other initial metrics, other first fields, and strong spatial $C^2$ paths with no prescribed time jet open.

## Reverse design on an actual annular graph

Use the plane annulus $1\le r\le R$, $q\in\mathbb R/(2\pi\mathbb Z)$ and the physical embedding
$$
F=(r\cos q,r\sin q,f(r,q)).
$$
For a radial first height $a(r)$ the Darboux linearization from [R1550](R1550-exact-height-and-rigid-pose-for-the-pre-bent-annulus.md) is $L_f a=\operatorname{cof}(D^2f):D^2a=0$ in plane Cartesian coordinates. For $f=F_n(r)\cos(nq)$ this reads
$$
a'F_n''+a''(F_n'-n^2F_n/r)=0 .
\tag{1}
$$
The physical orthonormal polar Hessian of this term has entries
$$
F_n''\cos(nq),\quad -n(F_n'-F_n/r)\sin(nq)/r,\quad
(F_n'-n^2 F_n/r)\cos(nq)/r .
$$
Thus different angular modes satisfying the same (1) may be added. The scalar radial angular-mode equation already occurs in the neighboring compact two-frequency construction used by R1511. Here the physical base is the nonradial graph (4), and the radial quantity $a$ is its first vertical motion. The trigonometric two-mode word, physical receivers and directed flat-point test below belong to this input. [Earlier compact construction](../../visible-flex-new-mechanism/results/R940-a-compact-thick-two-frequency-annulus-admits-an-all-angular-inverse-and-a-closed-isometric-bending.md)

Put $x=\log r$, $y=\omega x$, $R=\exp(\pi/\omega)$ and $b=r^\alpha\sin^{2\tau}y$ with $\tau=2$. Take $a'=b/\int_1^R b\,dr$ on the active annulus, $a(1)=0$, and extend by zero and one on the left and right open collars, respectively. This normalized height is $C^4$ across both edges. Set $F_n=r g_n$ and $\lambda=n^2-1$. Equation (1) becomes
$$
(g_n)_{xx}+(\alpha+1+2\tau\omega\cot y)(g_n)_x
-\lambda(\alpha+2\tau\omega\cot y)g_n=0.
\tag{2}
$$

Here is an elementary finite solution formula. Define $\beta=\alpha+1$, $B=\tau(\beta+2\lambda)/(2\omega)$ and choose an integer $k\ge1$. The substitution $\psi=e^{\beta x/2}(\sin y)^\tau g_n$ gives
$$
H_\tau\psi=\left(\tau^2-\frac{\lambda\alpha+\beta^2/4}{\omega^2}\right)\psi,\qquad
H_j=-\partial_y^2+j(j-1)\csc^2 y+2B\cot y .
$$
For $A_j=\partial_y-j\cot y-B/j$ and the formal adjoint $A_j^*=-\partial_y-j\cot y-B/j$, direct multiplication gives $H_j=A_j^*A_j+j^2-B^2/j^2$ and $H_{j+1}=A_jA_j^*+j^2-B^2/j^2$. The function $e^{B y/(\tau+k)}(\sin y)^{\tau+k}$ is killed by $A_{\tau+k}$. Apply $A_{\tau+k-1}^*,\ldots,A_\tau^*$ in that order. The resulting eigenvalue is $(\tau+k)^2-B^2/(\tau+k)^2$. Equality with the required one is equivalent to
$$
\omega^2(\tau+k)^2+\lambda\alpha+\frac{(\alpha+1)^2}{4}
=\frac{\tau^2\lambda(\lambda+1)}{k(2\tau+k)} .
\tag{3}
$$
Concretely start $P_{\tau+k}=1$, set $h=B/(\tau+k)$ and iterate downwards by
$$
P_j=-\sin y\, P_{j+1}'-(2j+1)\cos y\,P_{j+1}-(h+B/j)\sin y\,P_{j+1}.
$$
Each is a trigonometric polynomial. In particular $P_\tau(0)\ne0$ by induction. The actual normalized function $g_n=e^{(h-\beta/(2\omega))y}P_\tau(y)/P_\tau(0)$ extends analytically beyond both collar edges.

Take the different modes $(n,k)=(3,1),(6,4)$. For the same two coefficients
$$
\omega^2=(27+18\sqrt{30})/10,\qquad \alpha=37/10-\omega^2
$$
equation (3) holds in both cases: the two right sides are $288/5$ and $315/2$, and subtracting the equations gives $\alpha=37/10-\omega^2$. Take
$$
f=\sigma\{F_3(r)\cos(3q)+(7/20)F_6(r)\cos(6q)\}
\tag{4}
$$
with any fixed $\sigma>0$. Keep the analytic graph on slightly extended collars. Equation (1) gives $L_fa=0$ throughout the entire annulus, also on the collars where $a$ is constant.

## Periods, rigid receivers and the closed input

Write $z=x_1+ix_2$ for plane coordinates, $J$ for counterclockwise $90^\circ$ planar rotation, and $V=(V_{\rm hor},a)$ for the first field. Its rotational vector is $(a_{x_2},-a_{x_1},\zeta)$. The closed one-form prescribing $d\zeta$ has components $D^2a\,J\nabla f$. In the present polar coordinates
$$
\zeta_q=a'f_r,\qquad \zeta_r=-a'' f_q/r .
$$
Consequently $\zeta=a'\sum_n \sigma_n F_n'(r)\sin(nq)/n$ is single-valued and vanishes on both rigid collars; differentiation in $r$ uses (1). Here $\sigma_3=\sigma,\ \sigma_6=7\sigma/20$. The required horizontal derivative is
$$
DV_{\rm hor}=\zeta J-\nabla a\otimes\nabla f .
\tag{5}
$$
The form in each row is closed by the preceding equations. Both vanish on the left collar, so both periods on this annulus vanish. Integrate with zero constants on the left. This gives at least a $C^2$ global field, and direct substitution (or the rotational-vector formula) gives zero in all three linearized Gram entries. On the right its horizontal part is a constant; equivariance under rotation by $2\pi/3$ forces that constant to vanish. The right receiver therefore moves by the pure vertical unit translation, while the left receiver is stationary.

Close by two copies of the band differing by a fixed positive vertical translation. Its horizontal projection is one-to-one, so the vertical product between the copies is embedded. Cap its two cylindrical side walls by the traces swept along that vertical translation, and round their corners inside slightly wider open rigid collars exactly as in R1550. Assign zero and vertical unit velocity on the corresponding side walls. The resulting fixed input is a closed embedded torus with the stated genuine global first field. For sufficiently small $\delta>0$, $F\pm\delta V$ on this closed surface are two embedded exact realizations of the common metric $g_F+\delta^2dV\cdot dV$, with relative receiver translation $2\delta e_z$. This gives separate endpoints. On any continuation *starting from $F$* with the left receiver fixed and a right axial translation $c$ (possibly with an axial rotation), the two angular barycenters of the original graph rim positions are both zero by (4). Afterward they differ by $c e_z$. A full-$E(3)$ material error bound at both rims is therefore at least $|c|/2$ by averaging and the triangle inequality. No such finite axial stroke from $F$ is established.

## A strict, all-angular second-order obstruction for the prescribed word

Any second height $w$ for the first field just constructed would satisfy
$$
L_f w=-2\{(1+|\nabla f|^2)\det D^2a+(\det D^2 f)|\nabla a|^2\}.
\tag{6}
$$
At $q=0$ the mixed entry of $D^2 f$ is zero. Let $T_n=F_n'-n^2 F_n/r$ and $T=T_3+(7/20)T_6$. The directed evaluation of the explicit finite formula above gives
$$
T(81/50)<-560,\qquad T(41/25)>752,\qquad
\alpha+4\omega\cot(\omega\log(81/50))<-10 .
$$
The whole radial interval is inside $1<r<R$ with $0<\omega\log r<\pi$. The cotangent is decreasing there. There is a radius with $T=0$, $a'>0$ and $a''<0$. At this radius on $q=0$ the angular Hessian entry is zero. Equation (1) forces the radial Hessian entry to vanish as well. Thus $D^2 f=0$ at this material point for every $\sigma>0$ in (4), whereas $\det D^2a=a'a''/r<0$. In (6) the left side vanishes for every $C^2$ field and the right side is nonzero. This proves the asserted obstruction, with no truncation of a putative second velocity. An overlapping initial pre-bend or a changed first field requires its own compatibility calculation.

The [original whole-period search and its directed check](../notes/2026-12-10-r1554-two-mode-annular-budgets.md) give the literal sources, intervals, grid budgets, runs and hashes. The companion [rigid-section theorem](R1554-closed-rigid-material-sections-force-one-ambient-rigid-motion.md) rules out trying to supply the missing nonlinear motion through a sweep in which each closed material section is itself rigid at all times.
