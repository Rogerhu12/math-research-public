# R1650. Two opposite isometric folds from one complete flat circular collar

**Proved.** There is a fixed rotational metric on a compact annulus containing a Euclidean outer subannulus and, immediately inside its unit circle, a region of strictly negative curvature. It has a $C^2$ isometric embedding that is exactly the given planar registration on the outer subannulus and bends in **opposite** directions on two open inner sectors. The sectors are joined across true two-dimensional regions of the very same intrinsic metric. The joining region admits an arbitrary sufficiently small smooth control function. Its variation keeps the exterior and both rotational sectors pointwise fixed. A second fixed-input strong spatial-$C^2$ movie moves the sectors relative to the material. Both have a uniform signed normal tube. Two distinct folds at the same inner radius cannot both be explained by a rigid placement of a single surface of revolution. A rigid asymmetric outer closure gives one compact disk with exactly one remaining boundary, reach at least $.52>.125D_0$ and positive unlabelled image change. The second disk and the large material threshold remain open. The annular width proved here is small.

This concerns the inward, decreasing-radius side of a planar circle. In particular it does not change the outward obstruction at a flat disk. The hypotheses of the [higher regularity theorem R1629](R1629-two-curvature-constraints-at-an-open-glancing-sector-of-the-matched-sphere.md) do not hold. The glancing curves here are exact characteristics of the real curvature equations.

## The metric and the characteristic width

Use material angle $u$ modulo $2\pi$ and inward proper distance $v$. Set
$$
 I=dv^2+r(v)^2du^2,\qquad r=1-v+v_+^4/12,\qquad p=r_v .
$$
On a short positive interval write $K=-k^2$, $k=v/\sqrt r$, $\nu=\sqrt{1-p^2}$, and
$$
 X=\int_0^v k/\nu\,dv,\qquad
 A=X\nu_X/\nu=-X p r k/\nu,\qquad
 G=X\left(k_X/(2k)+p\nu/(rk)\right).
$$
In particular $\nu\sim\sqrt{2/3}\,v^{3/2}$, $X\sim\sqrt{6v}$, $A\to3$ and $G\to1$. On a fixed short interval take
$$
 5/2\le A\le7/2,\qquad 3/4\le G\le5/4 .
 \tag{1}
$$
In the orthonormal frame $E=F_v,T=F_u/r$ denote the second form by $(l,m,n)$. On the expanding wedge $0<u<X$ construct dimensionless functions $0\le x,w\le1$ and set
$$
 n=\frac{\nu}{r}\mathcal N,\quad m=k\mathcal M,\quad
 l=\frac{rk^2}{\nu}\mathcal L,\qquad
 (\mathcal N,\mathcal M,\mathcal L)=
 \frac{(2w,xw-1,-2x)}{1+xw} .
 \tag{2}
$$
This gives $ln-m^2=-k^2$. The desired boundary states are $(x,w)=(0,0)$ at $u=0$, and $(1,1)$ at $u=X$. The former gives $n=l=0,m=-k$, permitting a reflection with opposite bending sign. The latter gives a rotational fold. The uniform bounds in (2) force all three components to vanish as $v\downarrow0$, including through the wedge.

## Constructing both boundary states simultaneously

Write $a,b\ge0$ and introduce $C,B>0$ by the differential relations
$$
 X_a=C,\quad X_b=wB,\qquad u_a=-xC,\quad u_b=B .
 \tag{3}
$$
Use the following equations in the parameter rectangle:
$$
 \begin{split}
 C_b&=CB\,A(x-w)/X,\qquad B_a=-CB\,G(1-xw)/X,\\
 x_b&=\frac B X [G(1-xw)-A x(x-w)],\\
 w_a&=\frac C X [A(x-w)+G w(1-xw)] .
 \end{split}\tag{4}
$$
Here $A,G$ are evaluated at $X$. Then $(wB)_a=C_b$ and $(xC)_b=-B_a$, so (3) is compatible. For $\epsilon>0$ initially take
$$
 X(a,0)=\epsilon+a,\quad X(0,b)=\epsilon+b,\qquad
 C(a,0)=B(0,b)=1,\quad x(a,0)=0,\quad w(0,b)=1 .
$$
Equivalently integrate (4) from the corresponding axes with
$X=\epsilon+a+\int_0^b wB\,db$, $u=\int_0^b B\,db$. This gives (3) and $u(0,b)=b$.

For every fixed positive $\epsilon$ these are ordinary smooth Volterra equations in two variables on a small rectangle. Existence follows by sup-norm contraction, integrating each right side along the specified coordinate line and taking both spans sufficiently short. Smoothness follows by differentiating the integral equations since the missing derivatives in each direction solve linear equations along the other direction once the derivatives supplied by (4) are used. For example differentiating the $x_b,C_b$ equations in $a$ uses the already given $B_a,w_a,X_a$ and is linear in $x_a,C_a$. Positivity of $B,C$ follows from their scalar linear equations. The square $0\le x,w\le1$ is invariant. The $x_b$ bracket has values $G$ at zero and $(G-A)(1-w)$ at one. The $w_a$ bracket has values $Ax$ at zero and $(A-G)(x-1)$ at one. This coupled comparison follows, for instance, by first evaluating the other field at its projection onto $[0,1]$ in the two equations, then applying scalar interval invariance. Thus $B\le1$, and (3) gives
$$
 \epsilon+\max(a,b)\le X\le\epsilon+a+b .
 \tag{5}
$$
For fixed $\epsilon$ the coefficients of the two linear equations for $B,C$ stay bounded on a fixed sufficiently small square, by $B\le1$ and then $C\le\exp(7b/(2\epsilon))$. Standard continuation by small rectangles gives the full square. Choose its side $h>0$ such that (1) holds up to $3h$ and $0<\epsilon<h$. No positive lower bound on $B,C$ independent of $\epsilon$ at a cut is used.

The Jacobian $u_a X_b-u_b X_a=-CB(1+xw)$ is strictly negative. For every $\epsilon<X<h$ the level is a single arc from $(0,X-\epsilon)$ to $(X-\epsilon,0)$ since $X_a>0$ and $X(0,b)=\epsilon+b$. Along it $du/db=B(1+xw)>0$. This identifies the interior triangular region $0<u<X-\epsilon$ without any overlap.

## The exact curvature equations

For each regularized solution the two forms needed for Codazzi have pullbacks
$$
 rn\,du+m\,dv=\nu(-C\,da+wB\,db),\qquad
 m\,du+(l/r)\,dv=-k(xC\,da+B\,db).
$$
Their exterior derivatives in $da\wedge db$ have coefficients
$$
 2\nu A xCB/X,\qquad
 CB(1-xw)(2kG/X-k_X)
$$
by (3)–(4). Since $du\wedge dv=-(\nu/k)CB(1+xw)\,da\wedge db$, these are $-pl$, $2pm/r$ in the physical area coordinates $du\wedge dv$. They give exactly
$$
 (rn)_v=m_u+pl,\qquad m_v=l_u/r-2pm/r.
 \tag{6}
$$
In particular the small shift $\epsilon$ of the initial corner has not changed the prescribed metric inside the regularized wedge.

## Uniform interior compactness

Fix a compact subset of $0<u<X<h$. Since $b\ge u$ and $X-u=\epsilon+\int_0^a(1+x)C\,da\le\epsilon+2a$ by (5), its preimages have $a,b$ bounded below for all small $\epsilon$. On such a region $B,C$ and their inverses are bounded independently of $\epsilon$. For $C$ use integration in $b$ at fixed positive $a$ with $X\ge a$. For $B$ use $X_a=C$ to obtain
$$
 B\ge ((\epsilon+b)/X)^{5/4}.
$$
For bounded first derivatives in physical coordinates, write the right sides for $x_b,w_a$ as $Bf,Cg$ and those for $C_b,B_a$ as $CBj,CBd$ respectively, where $f,g,j,d$ are smooth functions of $x,w,X$ for $X>0$. Along $a$ fixed,
$$
 (x_a/C)_b=B\left[(f_x-j)x_a/C+df+f_wg+f_X\right].
$$
The initial value is zero, and the coefficients are bounded for $a$ bounded below, with $\int B\,db\le h$. Along $b$ fixed,
$$
 (w_b/B)_a=C\left[(g_w-d)w_b/B+jg+g_xf+g_Xw\right]
$$
has zero initial value and bounded integrated coefficients since $\int C\,da\le h$ and $X\ge b$. Inverting (3) now bounds the physical derivatives of $x,w$ on the compact subset. Thus a diagonal subsequence as $\epsilon\downarrow0$ converges uniformly on compact subsets to continuous functions in the whole open wedge. Equations (2),(6) pass to the limit, the latter in distributions.

## Traces without a smoothness assumption at the point of the wedge

For the inner trace $u\downarrow0$ at $X$ bounded below, the bound for $B$ gives $u\ge (4/9)b^{9/4}/X^{5/4}$ by integration at fixed $a$, so $b\to0$. From (4) we have $x\le C_0 b/(\epsilon+a)$, and since $x\le1$ this gives $x\le C_1 b/X$ everywhere by (5). Along an $a$ segment use $X$ as variable. Then
$$
 \frac{dw}{dX}\le\frac{(7/2)x-(5/4)w}{X}
$$
because $A-G\ge5/4$. Integration from $X=\epsilon+b$ gives $w\le ((\epsilon+b)/X)^{5/4}+C_2 b/X$. This proves both zero traces.

For the outer trace $u\uparrow X$ in the limit, first note $X-u\ge\epsilon+(a/2)\exp(-7b/a)$ by integrating $(1+x)C$ over the last half of $[0,a]$ using (4) and $X\ge a/2$ there. Consequently $a\to0$ whenever $X-u\to0$. Also $1-w\le C_3 a/(\epsilon+b)$ by integrating $|w_a|\le C_3 C/X$ and using (5). Along $b$ at fixed $a$ use $u$ as the variable. With $y=1-x$,
$$
 \frac{dy}{du}\le -\frac{(3/4)y}{\epsilon+2a+u}
                  +\frac{C_4 a}{(\epsilon+u)^2}.
$$
Here $X\ge\epsilon+b\ge\epsilon+u$, $X-u\le\epsilon+2a$, and $x(x-w)\le1-w$. Integrating from $u=a$ when $u\ge a$, with integrating factor $(\epsilon+2a+u)^{3/4}$, gives $y\le C_5((\epsilon+a)/(\epsilon+2a+u))^{3/4}$. For $u<a$ enlarge the constant using $y\le1$. This proves the two unit traces at the outer characteristic. These estimates are uniform away from $X=0$, and at $X=0$ the unscaled second form tends uniformly to zero by (2).

## A free function while both rotational sectors stay fixed

There is a second freedom, supported within one two-sided wedge. Even the unparametrized outer fold sectors can be kept **pointwise registered**. The result uses the limiting fan above as data for a nonsingular continuation.

We first retain its parameter coordinates for $a,b>0$. In addition to the bounds already proved, $B,C$ are equicontinuous on compact subsets there. In fact
$$
 \log C=\int_0^b Bj\,db,\qquad \log B=\int_0^a Cd\,da
$$
with the notation of the compactness argument. For fixed $a$ bounded below, differentiate the first integral in $a$. The bounds for $x_a/C$, the equations for $w_a,B_a,X_a$ and the bound for $C$ give a uniform bound, including at $b=0$. For fixed $b$ bounded below, differentiating the second integral in $b$ uses $w_b/B,x_b,C_b,X_b$ and gives an integrand bounded by a constant times $C$, with $\int C\,da\le h$. The remaining derivatives are given by (4). Hence we can take a further subsequence converging in all six fields $X,u,x,w,C,B$ on compact subsets of $a,b>0$. Equations (3),(4) continue to hold by integration on compact segments. The positive lower bounds on $C,B$ persist there. For $X<h$ these charts represent the same physical fan, by compact convergence and the inverse bounds. In detail, $X(0,b)=b$ by (5) in the limit, $u(0,b)=b$ by $0\le X-u\le 2a$, and $X(a,0)=a,u(a,0)=0$ by the integrals. Strict increase of $X$ along $a$ and of $u$ along a level of $X$ gives the same single covering. We also have $w\ge (b/X)^{7/2}$ by integrating $dw/dX\ge-7w/(2X)$ along $b$ fixed.

Put $d_0=h/4$. On $a=d_0$ the limiting fields extend continuously to $b=0$. For $x,w$ use the zero traces and for $C$ its integral. To see $B\to0$, use $x\le C_1 b/X$ in the logarithmic integral for $B$. Once $X\ge (2C_1+2)b+\epsilon$, the factor $1-xw$ is at least $1/2$, so taking the limit gives $B\le ((2C_1+2)b/X)^{3/8}$ near this endpoint. All these bounds are uniform for $a$ bounded below.

Choose any smooth real $\phi$ supported in $(h/4,3h/8)$ with $|\phi|\le 1/100$. Rebuild the part $d_0\le a\le h$, $0\le b\le h$ by (3),(4) retaining the incoming $w,B$ from $a=d_0$ and prescribing
$$
 C(a,0)=1,\qquad x(a,0)=\phi(a),\qquad
 X(a,0)=a,\qquad u(a,0)=-\int_{d_0}^a\phi(s)\,ds .
$$
Use the two integrals along $b$ to obtain $X,u$. The values $X,u$ along $a=d_0$ agree with the original ones by (3), and $x,C$ on this line agree by uniqueness of the $b$ equations. The compatibility identities still give both $a$ derivatives in (3). At $\phi=0$ the limiting solution itself obeys all four Volterra equations on this rectangle by its continuous traces and hence is recovered.

Here continuous incoming data suffice. The box $-.01\le x\le1$, $-.03\le w\le1$ is invariant. At $x=-.01$ the first bracket in (4) for the shape fields is strictly positive by (1). At $w=-.03$ the second bracket is increasing in $x$ and at $x=-.01$ is at least $.02(5/2)-.03(5/4)>0$. The upper faces use $A>G$ as before. Thus $0\le B\le1$, with strict positivity for $b>0$, and
$$
 a-.03h\le X\le a+h,\qquad 1+xw\ge.97 .
$$
In particular $C$ is bounded above and below by positive constants on the rectangle. These bounds justify continuation and continuous dependence in the uniform norm by finitely many small Volterra rectangles. For $b>0$ the inverse is regular, and the pullback proof of (6) uses just the directional derivatives in (3),(4), which are continuous. More explicitly, the $db$ coefficients of both one-forms have continuous $a$ derivatives and their $da$ coefficients continuous $b$ derivatives. Integration by parts against a pulled-back test function proves the exterior derivative identities directly.

For the full chart we still have $X_a>0$, $X(0,b)=b$, $X(h,b)\ge .97h$. Thus for $0<X\le h/2$ the level of $X$ runs from $b=0$ to $b=X$ and $du/db=B(1+xw)>0$ on its interior. Its physical interval is now
$$
 \gamma(X)\le u\le X,\qquad
 \gamma(X)=-\int_{d_0}^X\phi(s)\,ds .
$$
On the lower side $x=\phi(X)$ and $w=W(X)$, with both zero for $X\le d_0$ and
$$
 XW'=A(\phi-W)+G W(1-\phi W),\qquad W(d_0)=0 .
$$
The prescription $-\phi$ gives $-W$ by uniqueness. Use that prescription on a second copy and reflect $u\mapsto-u$, negating $l,n$ and preserving $m$. The second copy covers $-X\le u\le\gamma(X)$. Its three physical traces in (2) agree exactly along $\gamma$, including when $\phi$ changes sign. The two external traces at $\pm X$ are unchanged. This gives a continuous second form solving (6) through the moved characteristic. Uniform convergence of the continuations for uniformly converging controls implies uniform convergence in physical coordinates on $X\le h/2$ for the unscaled second form. Indeed on the closed half-wedges away from $X=0$ the maps in (3) are continuous bijections up to their moving boundary. Compactness and uniqueness of the inverse give convergence there, with coinciding traces if the side changes. At the tip use (2). Thus $\lambda\phi$, $0\le\lambda\le1$, gives a strong spatial-$C^2$ movie after frame integration, by continuous dependence along coordinate paths and the frame equations.

The control is recoverable from the registered second form. In the two-sided wedge set $\xi=-\mathcal L/(1-\mathcal M)$, equal to $x$ on the first copy and to $-x$ on the reflected copy. The curve $\gamma$ solves $\gamma'=-\xi(\gamma,X)$ starting at $u=0,X=d_0$. Locally along that curve $\xi$ is Lipschitz in $u$, uniformly for $X$ near any fixed $X\in[d_0,h/2]$. In fact on a patch with $a\ge d_0/2$ the bound for $x_a/C$ from the compactness argument persists, with initial value $\phi'$ on the new rectangle. It follows there by differentiation in $a$ of the two $b$ equations, which only uses continuous $a$ derivatives of $B,w,X$. Together with the equation for $x_b/B$ this bounds the derivative at fixed $X$,
$$
 \frac{x_b/B-wx_a/C}{1+xw}.
$$
On the original chart one can also pass this bound from the regularizations. At fixed $X$ the old and new rectangles meet at most once since $X(d_0,b)$ is strictly increasing in $b$. The bounds extend across the meeting and the central curve by continuity. Local uniqueness and continuation now recover all of $\gamma$ and hence $\phi$ if $X(v_1)=h/2$. We choose this width, taking $h$ sufficiently small in the initial construction. The other wedge at $\pi$ can be left unchanged.

## A periodic physical annulus

Take $X(v_1)=h/2<\pi/3$. For the zero control, across $u=0$ extend $l,n$ oddly and $m$ evenly. The inner trace just established makes this continuous through that line. Outside the two-sided wedge take $(\mathcal N,\mathcal M,\mathcal L)=(1,0,-1)$ to the right and $(-1,0,1)$ to the left. These are precisely the two rotational solutions of (6) with $n=\pm\nu/r$. At $u=\pi$ use a copy with all second-form signs reversed, including $m$, so the two pieces and their rotational portions define a single periodic tensor. In the first wedge we may also make the two-sided replacement just proved. Set the tensor to zero for $v\le0$. It is continuous and solves Gauss and the two weak Codazzi equations everywhere. The traces cancel across each cut by integration with transverse cutoffs, and at $v=0$ use the uniform zero limit. For any $0<v\le v_1$ the two open rotational pieces are nonempty.

The continuous flat frame connection integrates to a $C^1$ frame and a $C^2$ immersion by the rectangle transport argument of [R1645](R1645-a-true-isometric-saddle-collar-across-a-moving-zero-of-the-bent-plate.md). On $v=0$ prescribe the standard planar unit circle with $E$ inward radial, $T$ angular and the vertical unit normal. These are exactly its frame data at $p=-1$, $II=0$. The development on the universal cover is periodic since its full frame and position return on this one circle. Thus the prescribed planar extension to $v<0$ and both rotational folds are registered in the same Euclidean space. On the two open rotational sectors the actual positions are
$$
 r(v)(\cos u,\sin u,0)\ \mp\ e_z\int_0^v\nu(s)\,ds .
$$
With the upward normal these have $n=\pm\nu/r$ as prescribed. For zero control the central rays of both wedges are straight because $l=0$ there, with nonzero mixed curvature at $v>0$.

For zero control, after decreasing $h$ and the fixed outer width if necessary the resulting compact annulus is embedded, with positive signed normal radius. Indeed on the central circle the position-and-normal map at offset zero is injective with full derivative. Failure on all sufficiently narrow product neighbourhoods would give two sequences limiting to the same point of that circle, contradicting the local inverse theorem. Physical rotation $R_{-t}$ about the vertical axis after material shift $u\mapsto u+t$ preserves the metric and keeps the entire planar exterior pointwise fixed. It preserves the tube and gives a continuous path in the strong spatial-$C^2$ norm. A mark at $u=\pi/2$ on any inner circle changes height by twice the indicated positive integral under the half turn. Any rigid congruence respecting the fixed planar exterior is either the identity or reflection in its plane. At a sufficiently small nonzero shift the marked rotational sectors include unchanged nonplanar points, ruling out reflection, and some changed points because the periodic height at fixed positive $v$ is nonconstant. Hence the marked motion is genuine. The annulus images as unlabelled sets remain congruent, and the next construction changes this by attaching a rigid asymmetric exterior.

### An explicit width for the isometric annulus

The annular immersion itself is available through $v_1=.09$, with $h=2X(v_1)$. Indeed for $0<v\le.1$, writing $q=1-v^3/6$, we have
$$
 1\le H=X/\sqrt{6v}\le(.9\cdot .9998)^{-1/2},\qquad
 A=-3pH\sqrt{r/q},\qquad
 G=H\sqrt{rq}\left(1+\frac{3pv}{2r}\right).
$$
These bounds imply (1) strictly. Also $X(.09)<.78<\pi/3$. For the auxiliary parameter square only, extend $A,G$ smoothly beyond $X(.09)$ with values in (1), for instance by a smooth cutoff to $3,1$ before $X(.1)$. The estimates in parameter coordinates require only those bounds and smoothness away from zero. The physical forms and Codazzi identities are then used solely where $X\le X(.09)$, where the exact coefficients hold. For $v\le.09$ equation (2), including the perturbed box, gives $|l|<.76$, $|m|<.11$. Consequently $|E-E(0)|\le.069$, $|T-T(0)|\le.01$ by the frame equations along $v$. In planar coordinates $(1-v)(\cos u,\sin u)$ the derivative differs from the plane inclusion by less than $.08$ in operator norm, since $r/(1-v)<1.00001$. Any two points of a planar annulus can be joined there by a path of length at most $\pi/2$ times their chord by replacing the part of the straight segment inside the hole by a shorter circular arc. Integrating the derivative error along this path proves embedding even at this explicit width. The reach estimate below will use a sufficiently small fixed width.

## Closing the whole exterior with a uniform quantitative tube

For a complete rigid backing let $K_0$ be the radius-$1.4$ horizontal disk and let $B$ be the convex solid of revolution with meridian
$$
 d= .01\sqrt{\sin\beta},\qquad z=.005\int_\beta^{\pi/2}\sqrt{\sin t}\,dt,\qquad 0\le\beta\le\pi .
$$
Take the boundary of $(K_0+B)+\overline B_{.65}$ and translate the top face to height zero. As in [R1638](R1638-a-thick-bent-plate-with-two-developable-faces-and-six-material-marks.md) the full meridian curvature radius is $.65+.005/\sqrt{\sin\beta}$, giving a spatial $C^2$ join to both flat disks. The complete convex boundary has reach at least $.65$ by convex projection onto the core. Its diameter is at most $2(1.4+.013+.65)<4.13$. Remove the open unit disk from its top face. The remaining compact disk has reach at least $.54$, including contacts at the new boundary.

To see the latter assertion let $P$ lie on the new circle and let $n$ be any unit normal direction of nearest-point type there. It is a combination of the vertical unit normal and the inward radial unit vector with nonnegative inward coefficient. For any other point $Q$ whose horizontal radius is at least one, the inward radial component of $Q-P$ is at most half the squared horizontal chord. The vertical component in absolute value is at most $|Q-P|^2/(2\cdot.65)$ by the original convex tube. Hence
$$
 2 n\cdot(Q-P)\le\sqrt{1+1/.65^2}\,|Q-P|^2< |Q-P|^2/.54 .
$$
A point with smaller horizontal radius belongs to the bottom face, giving a chord of length at least $1.30$. At an interior foot the original convex tube bound suffices. These inequalities exclude any distinct equally near foot within distance $.54$.

Attach the actual moving fan annulus at the top unit circle over $0\le v\le v_1$, retaining the intervening flat face. Place two small stationary nonnegative smooth graph bumps on that face at $(1.2,0)$ and $(0,1.25)$ with supports the closed disks of radii $.03$ and $.04$. For example use a small positive multiple of $\exp(-1/(1-\rho^2))$ in each normalized open disk of radius one and zero outside. There is a fixed positive choice of both bump amplitudes and $v_1$ giving diameter $D_0<4.15$ and all-time reach at least $.52$ on the compact disk with this new boundary.

Here are details for the uniform margin. In the planar coordinates $(1-v)(\cos u,\sin u)$ the actual collar converges in spatial $C^2$ to the unchanged plane as the width decreases, uniformly through the family. This follows uniformly from the bounds in (2) on both invariant boxes, integration of the frame equations from the unit circle, and the Gauss formula for the second derivatives. In particular this estimate does not require using the same fan subsequence as $h$ decreases. The changing parameter domains identify with the original punctured face by a radial displacement $-v_1$ at radius one decreasing smoothly to zero before radius $1.1$, using a fixed cutoff. Thus the entire disk is $C^2$ close on a fixed compact domain as the three positive parameters decrease. For distinct limiting feet the preceding strict chord inequalities pass to nearby disks by compactness of the unit normal cones. For coincident limiting feet take a local chart with a straight coordinate boundary, the domain a half-plane in that chart. A possible violation of $2n\cdot(Q-P)\le|Q-P|^2/.52$ has nonpositive first Taylor term in the current coordinates of the chord, and for interior feet the term is zero. Normalize the limiting parameter direction to unit spatial speed. If the limiting normal is a surface normal the second derivative paired with it has magnitude at most $1/.65$. If its boundary conormal component is positive, the limiting tangent must lie along the boundary since otherwise the first-order term would be strictly negative. Pairing the second derivative along that boundary with the limiting normal gives at most the circle curvature one. The uniform Taylor remainder is little-oh of the squared chord by $C^2$ convergence. This excludes either coincident limit. The disk remains embedded by compactness and the local immersion condition. This proves the asserted quantitative reach with one fixed choice for the entire movie.

The bottom planar disk is the unique maximal connected open planar piece of area greater than five. The curved meridian has strictly positive Gaussian curvature in its interior, the fan has strictly negative curvature there, neither bump contains a planar open piece, and the remaining flat top area is less than four. Thus a congruence must fix the bottom disk, its centre and the upward side. It acts orthogonally in the horizontal plane. The two different bump disks fix two independent horizontal vectors since the active portion projects to radii below $1.1$ for this small width. The only possible congruence is therefore the identity. For zero control at the half turn the unique boundary point on the vertical half-plane of angle $\pi/2$ changes height by $2\int_0^{v_1}\nu\,dv>0$. Its uniqueness follows because the projected boundary is $C^1$ close to the unit circle and has strictly increasing polar angle of degree one. The images are distinct even modulo all Euclidean motions, giving $\delta_{\rm E}>0$ by compactness of the orthogonal group and boundedness of translations in a minimizing sequence. The same conclusion implies positive material motion, without establishing the twenty-percent threshold.

Two distinct controls also give noncongruent images, while the entire exterior and the two rotational sectors are held fixed. Indeed an equality of images after the forced identity congruence induces a self-isometry of the marked metric equal to the identity on an open subset. It is the identity throughout the connected interior, by uniqueness of geodesics with fixed initial position and velocity in small normal neighbourhoods, and then on the boundary by continuity. The metric is at least $C^2$ in the planar and active charts. For the continuation argument one can start in the flat top ring and remain entirely within those charts. The registered second forms would therefore coincide, contrary to recovery of the control. The control variation alone gives positive unlabelled discrepancy and leaves an open part of the active negative-curvature region fixed.

## A constraint on continuing the zero-control pair of rays

If both straight central rays were continued as straight meridian geodesics to $v=1$, they would meet at the origin, violating injectivity since their labels would still differ. Nor can an unchanged inward radial metric with $K<0$ reach a regular pole starting from $p=-1$, since $p$ increases strictly and the radius stays positive at $v=1$. A complete closed construction must change the continuation and recover the common metric and the whole tube on that same sphere.
