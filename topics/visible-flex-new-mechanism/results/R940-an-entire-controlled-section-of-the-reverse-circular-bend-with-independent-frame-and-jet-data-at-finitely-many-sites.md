# An entire controlled section of the reverse circular bend, with independent frame and jet data at finitely many sites

**Proved.** Take a reverse circular bend with spine radius $1/\kappa=2.1$, tube radius one and spine length $S=4.515$. On the portion
$$
             0\le s\le S,\qquad 0\le v\le V=1.15
$$
one can keep the metric, a neighborhood of the entire left section, and a neighborhood of the entire bottom fixed, yet prescribe **any sufficiently small smooth change of the whole curvature function of the right section**, vanishing near the bottom. Its torsion is then uniquely determined close to the reference by a causal evolution in $v$. Alternatively one can freely prescribe the whole torsion and determine the curvature. We give the exact test for prescribing the two together, including the spatial pose. The top is free.

There is more freedom at individual stations. Given any finitely many distinct nonzero algebraic numbers $v_i\le V$, one can prescribe at all $(S,v_i)$ independently and simultaneously, in a neighborhood of the reference,

* the full oriented spatial pose, consisting of position and orthonormal material frame,
* the two independent entries of the second fundamental form and all their section derivatives through any fixed finite order.

The other derivatives obey the immersion equations. One uses a single filling on the full rectangle for all these prescriptions. The neighborhood depends on the sites and the jet order. It also works for continuous paths of the prescribed values. There is no assertion of uniform radii as sites become dense.

## The whole section as a nonlinear initial and boundary value problem

For the general calculation let $0<\kappa<1$, $0<V<\pi/2$, and put
$$
 J=1-\kappa\cos v,\quad q=\kappa J\cos v,\quad b=J'/J,\quad g=JJ',
 \qquad I(V)=\int_0^V q^{-1/2}\,dv,\qquad S>I(V).
$$
The displayed numerical bend meets this strict condition. Indeed $\cos(1.15)>.4$ by its alternating Taylor expansion, so $q>\kappa(1-\kappa)\cdot .4>.099$ and $I(1.15)<3.66$.

For example, about the vertical axis let $E=(\cos\kappa s,\sin\kappa s,0)$, $Z=(0,0,1)$, and take
$$
 X=(1/\kappa-\cos v)E+Z\sin v,\quad
 G=J^2 ds^2+dv^2,\quad
 N=\cos v\,E-\sin v\, Z .
$$
The positive orthonormal frame is $T=X_s/J$, $U=X_v$, $N=T\times U$. Then $B_{ss}=-q$, $B_{sv}=0$, $B_{vv}=1$. A rigid change of this reference poses the sector in the required spatial frame. The bottom is the circle of radius $1/\kappa-1$, of arc length $(1-\kappa)S=2.365$ for the above data, with $U=Z$.

For the same metric put $c=B_{vv}$, $m=B_{sv}$ and $d=B_{ss}$. The Gauss and Codazzi equations are exactly
$$
        d=(m^2-q)/c,\qquad c_s=m_v+b m,\qquad m_s=d_v-bd-gc.                 \tag{1}
$$
Here $\Gamma^v_{ss}=-g,\ \Gamma^s_{sv}=b$ and $q'=bq-g$. Keep $c$ near one and $m$ near zero. Define
$$
          z_\pm=(m\pm\sqrt q)/c,\qquad z_\pm^0=\pm\sqrt q.
$$
These are nonsingular variables, $c=2\sqrt q/(z_+-z_-)$ and $m=c(z_++z_-)/2$. The characteristic equations are
$$
  \partial_v z_\pm-\frac{1}{z_\mp}\partial_s z_\pm
       =\frac{1}{z_\mp}\left(
            \frac{q'}{c^2}+\frac{bd+gc+z_\pm b m}{c}
                        \ \pm\frac{z_\mp q'}{2c\sqrt q}\right).              \tag{2}
$$
Indeed $d_v=2m m_v/c-d c_v/c-q'/c$, and differentiating $z_\pm$ in $s$ leaves principal part $z_\mp \partial_v z_\pm$. The speed in $s$ of the plus variable is positive, and that of the minus variable negative. Both are bounded away from zero on the entire strip.

Use the bottom values $z_\pm^0(0)$ and the left incoming $z_+(0,v)=z_+^0(v)$. At $s=S$ one may simply prescribe $z_-$, or use either relation
$$
 z_-= z_+-\frac{2\sqrt q}{c_{\rm given}},\qquad
 z_-=\frac{m_{\rm given}-\sqrt q}{m_{\rm given}+\sqrt q}\, z_+ .              \tag{3}
$$
More generally the same argument works for any given smooth scalar condition there solvable smoothly for $z_-$ near the reference. The data equal the reference for $v$ in a small initial interval. Since the integrated speed bound from $0$ to $V$ is strictly below $S$ for small changes, the right perturbation does not reach a neighborhood of the left side. Solve in increasing $v$. Thus the two right traces form a nonlinear graph over either one of $c,m$ given by (2) and (3).

Here are details of local solvability used for this graph. Fix any wanted finite regularity order and work with sufficiently small data in a sufficiently high finite smooth norm. Subtract the reference in (2) and denote the two unknowns by $w$. They solve diagonal transport with speeds $\lambda_i(v,w)$ separated from zero, smooth sources $f_i(v,w)$ vanishing at zero, and incoming boundary values given by (3) or by the homogeneous condition at the left. One may extend the domain towards decreasing $s$ and use zero bottom data there, ignoring the remote left side by finite propagation. At each iteration solve the two scalar transports with speeds and sources evaluated on the preceding iterate. Solve the plus equation first, using its new trace for the incoming minus value.

For completeness, on a sufficiently short time interval in $v$ this gives a sup norm contraction on uniformly bounded first derivatives. Subtract two successive iterates and integrate along the newer characteristics. Both the source difference and the speed difference multiplied by the older spatial derivative cost at most a fixed constant times the sup difference of the preceding inputs. The plus difference is therefore bounded by that constant times interval length times input difference. The minus difference has in addition a bounded multiple of this new plus difference. The derivative bounds used here follow by applying $\partial_v^j$ to the transports, including the boundary relation. Eliminate $\partial_s w_i$ in commutators using the transport divided by $\lambda_i$. At each order the highest derivatives of old and new iterates enter linearly with bounded coefficients when lower derivatives are bounded. At first order take a fixed small bound on the first derivatives in this argument. A term with the new derivative integrated along the characteristic gives an exponential factor bounded on a short interval. The highest old derivative is multiplied by the interval length, including in the new plus trace entering the minus boundary condition. The remaining terms are bounded in terms of lower orders, data and the initial jets. Equivalently one can iterate on the whole fixed interval with the norm weighted by $\exp(-D v)$ so the cost of a characteristic integral is at most $1/D$. At each fixed derivative order take $D$ large enough for these integral terms, begin with zero iterates and then take the data small enough to keep the unweighted bounds small on $[0,V]$. There are no compatibility losses at the initial corner since the data vanish there. The transport equation and its differentiated versions recover the mixed derivatives by division by the speeds. Uniform bounds two orders higher and convergence in the sup norm give convergence in the required norm by interpolation. Uniqueness follows from the difference estimate. For a finite smooth parameter family the same differentiated estimates on the linearized transport equations and the difference quotients, using one more derivative, give $C^1$ dependence in the required finite norm. Arbitrary higher smoothness for smooth data follows in succession from the linear highest-order estimates on intervals of fixed total length once first derivatives remain small. These arguments also give bounded linear solution estimates through each fixed order for inhomogeneous linearization with compatible boundary data.

Integrate the Gauss-Weingarten equations with the bottom frame and point fixed. Their compatibility is precisely (1) together with the metric structure equations. For example, integrate the frame along one coordinate and then along the other. The discrepancy in the first equation solves a homogeneous linear ODE by flatness of the frame connection and is initially zero. The resulting position differential is closed and the rectangle is simply connected. This recovers the stationary collars. The section $s=S$ is a unit speed geodesic, and its equations there are
$$
            X_v=U,\quad U_v=cN,\quad N_v=-c U-(m/J)T,\quad T_v=(m/J)N .        \tag{4}
$$
Thus $c$ is its curvature and $m/J$ its signed torsion. For prescribed full right data check (3) with the first prescription, compare the other right entry obtained from (2), and use (4) with the fixed bottom position and frame. These conditions are necessary and sufficient in this neighborhood. The small deformations preserve embedding of the displayed reference sector by compactness and local invertibility in tangent projections.

Small bottom changes are also possible. Specify a compatible bottom frame and curve of speed $J(0)$, with $T_s=(d/J)N$ there since $J'(0)=0$, and $U_s=m N$. The data for (2) are then $m$ and $c=(m^2-q)/d$. Require agreement with the left data at least to the desired corner order, for example by keeping a left collar fixed and supplying compatible left incoming data. The same small-data construction applies. A bottom change with $m=d=0$ is impossible for this negative metric by (1), and a prescribed principal curvature bound also requires $|m^2-q|\le |d|\,\|S_{\rm shape}\|$ there. These facts matter if the bottom wall itself is to reverse the sign of its bending.

## Probing a station by an exponential solution

For the independent finite data assertion we take $\kappa$ algebraic, as in the numerical example, and use the homogeneous bottom and left. We first work at one station $w\in(0,V]$. The linearization with $x=\delta c,\ y=\delta m$ is
$$
            x_s=y_v+b y,\qquad y_s=q x_v-2g x,\qquad \delta d=q x .          \tag{5}
$$
The right data are $x(S,v)$ and the incoming plus datum on the left is homogeneous. Choose the right data supported near $w$ and allow variation on both sides of it, or up to the terminal point for $w=V$. Only $v\le w$ affects the station.

For a large positive real parameter $p$ consider the formal series
$$
   T(v,p)=\sum_{j\ge0} t_j(v)p^{-j},\qquad
   \partial_v T=p(1-T^2/q)-(b+2g/q)T,\qquad t_0=\sqrt q .
                                                                                \tag{6}
$$
This equation is obtained by substituting $y=T x$, $x_s=p x$ into (5). In particular
$$
 t_{n+1}=-\frac{q}{2t_0}\big(t_n'+(b+2g/q)t_n\big)
               -\frac1{2t_0}\sum_{j=1}^n t_j t_{n+1-j}.
$$
No convergence of the formal series is required. For any positive integer $N$ truncate after $t_N$ and write $T_N$ for this truncation. Use on $v\le w$ the approximate solution
$$
 x_p=\chi_1(s)\chi_2(v)\exp\left[p(s-S)+\int_w^v\frac{p T_N(z,p)+2g(z)}{q(z)}\,dz\right],
                 \qquad y_p=T_N x_p .                                        \tag{7}
$$
Here $\chi_1,\chi_2$ equal one near $S,w$ respectively, vanish near zero and are supported as close as desired to $S,w$. On the transition regions the exponential is exponentially small, since $T_N$ tends uniformly to the positive $t_0$ on the fixed interval. Elsewhere the residual in (5) is $O(p^{-N})$, or $O(p^{j-N})$ through derivative order $j$. Use the exact linear solution with right data $x_p(S,v)$, extending the right data smoothly past $w$ when needed with a cutoff inside the chosen station interval. Each such function is an admissible direction for the derivative at zero, irrespective of its size after the station. The linear estimates following (3) show that on $v\le w$ the two entries of the true solution differ from (7) by $O(p^{j-N})$ in $C^j$. Taking $N$ arbitrarily large proves all the following comparisons as formal asymptotic equalities.

## Why the transfer at the station is never rational

If $w,\kappa$ are nonzero algebraic numbers in the indicated range, $T(w,p)$ is not a rational Laurent expansion in $p$. To see this, consider the infinite Hankel matrix $(t_{i+j})_{i,j\ge0}$. Finite rank is equivalent to rationality of the generating series. Indeed a recurrence after finitely many terms gives finite rank, while finite rank gives a linear dependence among a finite initial set of columns and hence a recurrence.

All minors of this matrix are algebraic functions of $\exp(iv)$ over the algebraic numbers, by the explicit recurrence, with the square root chosen positive on the real interval. A minor vanishing at $w$ must vanish identically. Otherwise its nonzero algebraic function satisfies a polynomial relation with coefficients polynomial in $\exp(iv)$ over the algebraic numbers and nonzero constant coefficient as a polynomial in the function. Evaluating at $w$ would force $\exp(iw)$ to be algebraic. This contradicts the Hermite-Lindemann theorem, for example Sever Angel Popescu, [A simple and self-contained proof for the Lindemann-Weierstrass theorem](https://arxiv.org/pdf/2306.14352), 2023, Corollary 3.2. Consequently any finite rank bound at the one station would hold up to every $v<\pi/2$.

Let $z=\pi/2-v$. The recurrence gives
$$
 t_j(v)=\kappa^{(1+j)/2} z^{(1-j)/2}\big(C_j+O(z)\big),\qquad C_0=1.
$$
The functions after the indicated power is removed are analytic at $z=0$, by induction using $q=\kappa z(1+O(z))$ and $b+2g/q=2/z+O(1)$. These leading coefficients are the series $L(\xi)=\sum C_j\xi^{-j}$ obtained from (6) by setting $T=\sqrt{\kappa z}\,L$, $\xi=p\sqrt{z/\kappa}$ and keeping the leading powers. They obey
$$
             L'=2L^2-2+\frac{3L}{\xi},\qquad
             L=1-\frac{3}{4\xi}+O(\xi^{-2}).
$$
For example the recurrence is $C_{n+1}=-(n+3)C_n/4-\frac12\sum_{j=1}^n C_jC_{n+1-j}$. The same finite rank bound would hold for $(C_{i+j})$ by diagonal scaling of rows and columns and taking a limit of each minor. But if $L$ were rational the differential equation would hold identically. Its finite poles would all be simple by dominant powers. At a nonzero pole the residue would be $-1/2$ and at zero it would be $-2$ if a pole occurs there. The sum of the finite residues would have to equal the coefficient $-3/4$ of $\xi^{-1}$ at infinity, an impossibility. This proves nonrationality.

## Pose, jets and an actual local inverse

At fixed $v=w$ the reference path is a horizontal circle. Along it the change of the angular velocity of the material frame in the old frame, written in world coordinates, is
$$
                    \Omega=y T-(q/J)x\,U .
$$
Indeed the normal parts of the changes of $T_s$ and $U_s$ in the moving frame are $(q/J)x$ and $y$. Equivalently, for the infinitesimal rotation vector $A(s)$ relating the two frames in space, differentiation gives $A_s=\Omega$ since the old frame rotation terms cancel. If the position variation is $A\times X+C$, the equation $X_s=JT$ gives $C_s=-\Omega\times X$. Both $A$ and $C$ start at zero. Thus a linear functional of the endpoint pose gives
$$
 \int_0^S \big(R(s)x(s,w)+W(s)y(s,w)\big)\,ds,\qquad
 R=-(q/J)U\cdot(\alpha+\beta\times X),\quad W=T\cdot(\alpha+\beta\times X)       \tag{8}
$$
for arbitrary constant vectors $\alpha,\beta$. The change from rotation and endpoint position to rotation and $C$ at the endpoint is an invertible linear map. Both functions in (8) belong to the span of $1,\cos\kappa s,\sin\kappa s$. If both vanish identically then $\alpha=\beta=0$. In fact subtract the center of the circle from the position, absorbing its cross product in the constant term $\alpha$. The vanishing of $W$ first kills the horizontal constant components and the vertical rotation. Then $R$ kills the vertical constant and both horizontal rotations since $U\cdot Z=\cos w\ne0$.

Suppose a linear functional annihilates the derivative of the joint pose and any list of full $s$-jets of $x,y$ through order $m$ at $(S,w)$. Its jet part on (7) has form $A_0(p)+B_0(p)T(w,p)$ with polynomials $A_0,B_0$ of degree at most $m$. The pose part on the same test is
$$
      \mathcal L R(p)+T(w,p)\mathcal L W(p),\qquad
         \mathcal L R(p)=\int_0^\infty e^{-p t}R(S-t)\,dt ,
$$
using the trigonometric extension of $R,W$. Replacing the cutoffs and finite interval by this integral costs only exponentially small errors. Both transforms are proper rational functions with common denominator $p(p^2+\kappa^2)$. Therefore as a formal series
$$
       A_0+\mathcal L R + T(w,p)\big(B_0+\mathcal L W\big)=0 .
$$
Nonrationality forces both rational coefficients to vanish. Separating polynomial and proper parts gives $A_0=B_0=0$ and then both trigonometric functions vanish by the three distinct poles of their transforms. Equation (8) forces the pose functional to vanish as well. The linear map is thus onto. At the station (1) expresses $(c_s,m_s)$ in terms of $(c_v,m_v)$ with principal matrix
$$
                   \begin{pmatrix}0&1\\ -d/c&2m/c\end{pmatrix},
$$
whose determinant is nonzero. This converts $s$-jets to section jets by an invertible triangular change, including the two zeroth entries. The full compatible position and frame jets then follow by the frame equations.

For multiple stations, choose the controls for each one in a small interval in $v$ separated from other stations. Their effect on earlier stations is zero by the forward evolution in $v$. At each station take as many directions as the dimension of its prescribed data, with invertible diagonal derivative as just proved. The finite derivative matrix is block triangular and invertible. The ordinary inverse function theorem on their span gives the simultaneous actual prescription and continuous choice. A fixed sufficiently small bottom perturbation as above preserves this finite-dimensional rank by continuity, giving the same local prescription near its own outputs.

The construction prescribes a full single function and determines the other, or gives local freedom at finitely many stations. In particular it does not allow prescribing both full functions of the outlet independently. The upper boundary pose and jets in the interior of its arc are additional outputs. The argument leaves their matching to the rest of a closed surface, large changes of the bottom wall, and quantitative thickness in any new surrounding geometry open.
