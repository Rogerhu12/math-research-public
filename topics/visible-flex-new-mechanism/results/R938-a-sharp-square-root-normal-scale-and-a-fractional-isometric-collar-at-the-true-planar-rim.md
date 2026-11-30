# A sharp square-root normal-derivative scale and an exact right collar on the half-radius wall

The [actual R938 law](R938-the-half-radius-disk-a-wider-wall-and-both-interior-ball-budgets.md) has $b=R_b-1/32\in(1.338,1.340)$ at $s_B=\mathrm{END}-1/32$. Put $x=s_B-s$ toward the interior, $A=1-w\in(1.35,1.40)$ for the signed middle slope $w<0$, and $S(x)=x^3(10-15x+6x^2)$. On the true final ramp,
$$
 u=d'(s_B-x)=1-AS(x),\qquad d(s_B-x)=b-x+A\int_0^x S(t)\,dt .
$$
The whole circumference $x=0$ adjoins the fixed planar open annulus. We first consider every exact $C^2$ isometric immersion on a full collar. Choose its normal $N$ to equal $n_0=e_z$ on that plane.

## The Gauss map on the collapsed annulus

Here $K=-d''/d<0$ for $0<x<1$. The classical Gauss identity still holds for this $C^2$ immersion: take the $C^1$ orthonormal frame $X_s,X_\phi/d$. Its connection form is $d'\,d\phi$ (up to simultaneous orientation convention). Differentiate distributionally; the mixed derivatives of the frame cancel, the remaining products of its first derivatives are continuous, and the normal determinant gives the usual $K=-d''/d$. In particular the $C^1$ Gauss map is a local diffeomorphism of fixed orientation sign on the open collar. Vertical-normal preimages there are discrete. Choose $0<a<1/32$ such that the outer circle of the material strip $0\le x\le a$ avoids $n_0$; only countably many radii can have an interior preimage of $n_0$. Shrink $a$ first if necessary so the full normal image lies within a single hemisphere.

Collapse the entire $x=0$ circle to one point. The result is a closed topological disk, with boundary at $x=a$, and $N$ descends continuously to it because it has the same limit all around the flat end. A sufficiently small spherical cap centered at $n_0$ misses the compact boundary image. The Brouwer degree in an oriented chart is constant throughout this cap. At every point of the cap different from $n_0$, all preimages are in the open smooth annulus. They are finite by compactness and the local inverse theorem and contribute the same sign. Thus their number is one fixed integer $m$. Arbitrarily near $x=0$ there are images different from $n_0$, because the punctured strip maps openly, and they eventually enter the cap by continuity. Therefore $m\ge1$.

Write $\delta(h)=\max_{0\le x\le h,\phi}|N(x,\phi)-n_0|$. For sufficiently small $h$ the normals lie in that cap. Integrating the absolute Jacobian, by change of variables on local inverse charts and multiplicity at most $m$, bounds its integral by $m$ times the area of the spherical cap of chord radius $\delta(h)$. The single center value contributes zero area. That cap has area $\pi\delta(h)^2$. The intrinsic integral is explicit:
$$
 2\pi A S(h)=2\pi\int_{s_B-h}^{s_B}d''(s)\,ds
   =\int_{0<x<h}|K|\,dA\ \le m\pi\delta(h)^2 .
$$
The integer depends on the immersion. In particular $\delta(h)$ cannot be $o(h^{3/2})$. A $C^{2,\alpha}$ immersion across the planar open end has $\partial_sN=0$ on $x=0$ and $|\partial_sN|\le Cx^\alpha$, hence $\delta(h)\le C h^{1+\alpha}$. This excludes every $\alpha>1/2$ for an exact isometry with this hard opening. It does not exclude $C^2$ isometries or give a numerical lower bound for a finite almost-isometry error.

## The exact hard extension and all six material derivatives

For either constant sign $\epsilon=\pm1$ take $0\le x\le h=1/32$ and
$$
 v(x)=\sqrt{AS(x)(2-AS(x))},\qquad J(x)=\int_0^x v(t)\,dt,\qquad
 X=d(s)e(\phi)+(Z_t+\epsilon J(x))e_z .
$$
It continues by the prescribed planar hard annulus at $x\le0$. Write $e_\perp=e_\phi$. The actual derivatives in increasing material $s$ are
$$
 X_s=ue-\epsilon v e_z,\quad X_\phi=d e_\perp,\quad
 X_{ss}=d''e+\epsilon (ud''/v)e_z,\quad X_{s\phi}=u e_\perp,\quad
 X_{\phi\phi}=-d e .
$$
At $x=0$, set $ud''/v=0$ by continuity. On this interval $u>.9995$, $5x^{3/2}<v<5.3x^{3/2}$ for $x>0$ and $0\le d''\le42x^2$. These follow from $9.5<10-15x+6x^2\le10$ and $1.35<A<1.40$. The surface is $C^{2,1/2}$ across the actual opening with matching position and both derivative orders. Its induced metric is exactly $ds^2+d^2d\phi^2$. Its normal is $\epsilon v e+u e_z$ and $|N-n_0|^2=2(1-u)=2AS(x)$. On this full annulus $m=1$ and equality holds in the Gauss-area bound. The absolute principal curvatures are $d''/v\le8.4\sqrt{x}<1.49$ and $v/d<.024$.

For numerical integration the nonsingular primitive is $J(x)=2\int_0^{\sqrt{x}} y^4 \sqrt{A(10-15y^2+6y^4)(2-AS(y^2))}\,dy$. A finite approximation may be differentiated as its own position primitive and compared with $v,ud''/v$. A program returning independently prescribed unit first derivatives and a quadrature position needs their consistency error accounted for.

## The stationary seams and the hard disk

Both signs give a graph over $d(h)\le\rho\le b$, next to the unchanged plane $\rho\ge b$. The radial graph height has $|f_\rho|=v/u$ and $|f_{\rho\rho}|=d''/(vu^3)<1.51$. Its other planar Hessian eigenvalue has magnitude less than $.024$. Extend the graph constantly outward and extend inward below $d(h)$ by taking $f_\rho(\rho)=f_\rho(d(h))\rho/d(h)$. This gives a global $C^{1,1}$ graph with gradient Lipschitz constant at most $1.51$. Taylor's formula along each planar segment now bounds $2|N(P)\cdot(Q-P)|\le1.51|Q-P|^2$ between arbitrary graph points. It supplies both signed open balls of radius $.4$ and the complementary-center test, since the balls lie in opposite open sides of this graph. This covers the collar against itself and the entire planar upper join.

For the curved stationary side, use its two actual normal centers at radius $\tau=.4$. Their horizontal radii are at least $R_i$ by the [stationary meridian](R938-a-stationary-wall-and-the-entire-Enneper-disk-at-radius-two-fifths.md). The new patch's two centers have horizontal radii at most $d+\tau v\le b$: the integral of $u$ on $[0,x]$ is at least $.9995x$, whereas $.4v<.375x$. Their heights differ from the heights $Z_t\pm\tau$ of the corresponding planar centers by at most
$$
 (2/5)5.3h^{5/2}+.4(14)h^3<.00055 .
$$
Consider two complementary centers, one on the new patch, one on the curved side. First minimize over their azimuthal difference. Both of these pieces are rotational, so the shortest distance is attained on a common meridian. The original planar center at horizontal radius $R_i$ on this meridian passes the known complementary bound $.8$ against this side center. Replacing $R_i$ by the new radius gains at least $(R_i-b)^2>.032^2$ in squared horizontal distance, using the side center radius at least $R_i$. If the new vertical separation is already at least $.8$ we are done; otherwise the possible decrease in its square from the old value is less than $2(.801)(.00055)<.032^2$. This proves the complementary inequalities in either order. The lower bottom centers, including all engravings, are separated vertically by more than $.8$ in complementary pairs: the bottom is below $Z_t-.8-1/32$, the height change at a mark is below $.000025$, and the absolute vertical normal displacement is at most $.4$. These comparisons also give both ordered point-to-ball inequalities by the triangle inequality.

For the Enneper disk use the prescribed input's center formula with $y=|p|^2\le.256$ and $z=\Re p^2$. Its inward center has height $z-.4(1-y)/(1+y)$ and horizontal squared radius
$$
 a_0(y)+\ell(y) z-\tfrac43 z^2,\quad
 a_0=y(1+y/3)^2+.64y/(1+y)^2,\qquad
 \ell=1.6(1-y/3)/(1+y)\in(1.16,1.6].
$$
The outward center of the new collar has radius greater than $1.295$ since $d(h)>1.3387-1/32$ and $\tau v<.012$. Its height is at most $Z_t+.40055<-.8994$. For $y\le.16$, $a_0<.255$ and the height gap exceeds $.4994+z$. In the ranges $z\le0$, $0\le z\le.08$, and $z\ge.08$, lower bounds on the horizontal and vertical gaps are, respectively, $(.789,.339)$, $(.675,.499)$, and $(.579,.579)$. Each squared sum exceeds $.64$. For $y\ge.16$ one has $a_0<.407$ and height gap $>.609+z$. If $z\le-.15$ the horizontal gap alone exceeds $.81$. For the remaining intervals $[-.15,-.06],[-.06,0],[0,.08],[.08,.16],[.16,.256]$ use respectively $(.713,.459),(.656,.549),(.563,.609),(.480,.689),(.420,.769)$. These follow by the displayed quadratic bound or, on the last interval, the known absolute disk-center radius $<.875$. Each squared sum again exceeds $.64$. The other complementary ordering has vertical gap greater than one, since the disk exterior center is above $-.256$ and the new inner center below $-1.69$. This proves the complete hard-to-extension and extension-to-hard sphere comparisons at absolute radius $.4$, uniformly over relative rotation.

The full two-piece connector, its other strain entries, all remaining pairs and the macroscopic motion still depend on its actual spatial field. A finite trial with phase-zero diameter above $4$ requires a radius greater than $.4$ and cannot claim that larger radius from these particular bounds.
