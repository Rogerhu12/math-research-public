# A full isometric annulus through both inflections of a travelling U

**Proved.** A smooth family of smooth embedded spheres satisfies
$$
  D_0<9.978,\qquad {\rm reach}>1,\qquad
      \delta_{\rm mat}>3.046,\qquad \delta_{\rm E}>1.825 .
$$
Both displacements hold at the last pose. A complete annulus of transverse width $3.20$ has a common metric. Its middle curve is a moving plane geodesic around both tips. The two zeros of its signed curvature are fixed material stations. Off this geodesic and the two straight generators at the zeros, the annulus has strictly positive Gauss curvature on the outside and strictly negative Gauss curvature on the inside of the U. Both sides bend toward the solid in the transverse direction. There is no flat open part of the annulus.

The upper and lower complementary disks can have one fixed area form. Solid volume and integrated mean curvature can be held fixed at the same time. Keeping the entire annulus with this initial carrier causes a distance conflict. At width $.90$ we instead prove a uniform positive margin in a two-wall distance test. A common metric on the remaining disks at reduced width is still missing.

## 1. Reference geometry

Use the [variable-width core](R940-a-travelling-U-with-a-wider-turn-preserves-area-curvature-and-the-metric-near-every-nonflat-point.md), with new constants
$$
  a=2.04,\quad b=1.005,\quad h=4.70,\quad e=.04,\quad W_0=1.665,
  \qquad W(y)=W_0+\tfrac{.075}2\min(y,0)^2 .
$$
At pose $\tau\in[0,1]$ take legs at $x=\pm a$ from height zero to $L_\pm=h\pm(h-e)\tau$, joined below by the radius $a$ semicircle about the origin. The core has the full interval $|z|\le W(y)$ at every point of this planar spine. Use the distance level $b$ from the core. Sections 1 and 2 of the cited proof apply with $.075$ as the Lipschitz bound for $W'$. In particular
$$
 \left(a^{-2}+.075^2\right)^{-1/2}>2.016>2b,\qquad b(1/a+.075)<1.
$$
The level is a $C^{1,1}$ sphere of reach at least $b$. It has an exact vertical product for $|z|<W_0$. Its planar outline at $z=0$ consists of two terminal semicircles of radius $b$, the inner and outer turns of radii $a-b,a+b$, and straight lines.

Set $w=.075a^2/2$. An initial pair of core points with at least one station on a leg has vertical separation at most $2W_0+w$. For two points of the turn the planar chord is at most $2a$. Therefore
$$
\begin{split}
 D_0 &\le 2b+\max\left\{
 \sqrt{(a+\sqrt{a^2+h^2})^2+(2W_0+w)^2},
 \sqrt{4a^2+4(W_0+w)^2}\right\}<9.97683,\\
 D_1 &\ge 2b+a+\sqrt{a^2+(2h-e)^2}>13.62972 .
\end{split}
$$
The two end tips $(\pm a,L_\pm+b,0)$ have half distance change $\sqrt{a^2+(h-e)^2}-a>3.04696$. We will use arbitrarily close smooth levels and arbitrarily close tip positions. The diameter difference supplies the unmarked bound.

## 2. Two prescribed inflections on one closed material circle

Parametrize the planar outline counterclockwise by arclength $s$ starting at the left tip. Its period $P$ is fixed since $L_-+L_+$ is fixed. The right tip also has a fixed station since either route to it includes each leg once. The signed curvature $\kappa^0_\tau$ is a periodic step function with values
$$
               1/b,\quad 1/(a+b),\quad -1/(a-b),\quad 0 .
$$
On each inside wall mark the station at distance $.01$ from the adjoining terminal semicircle. These two stations are fixed and remain at distance at least $.03$ from the moving inner turn. Take a fixed analytic $P$-periodic $\psi$ with simple zeros at exactly these marks, negative on the interval between the marks containing the inner turn and positive on the complementary interval. A signed product of the two sines of $\pi(s-s_j)/P$ suffices.

There are analytic unit speed closed curves $\gamma_\tau$, smooth in pose, arbitrarily close in $C^1$ to the outlines, with
$$
          \kappa_\tau=\psi A^0_\tau,\qquad A^0_\tau>0,\qquad
                           |\kappa_\tau|<.996 .                       \tag{1}
$$
Their curvatures can converge in $L^1(ds)$ uniformly in pose to the step functions. To see this, convolve the curvatures on the circle with a nonnegative smooth mollifier of radius tending to zero below $.005$. The positive and negative supports stay on the correct sides of the marks. Divide by $\psi$, extending by zero in neighborhoods of the marks, add a positive constant tending to zero and approximate in $s$ by trigonometric polynomials to less than half this constant in supremum norm, uniformly in pose. Smooth pose dependence follows for instance by using finite Fourier means. Multiplying by $\psi$ gives the sign, strict upper bound with room since $1/b<.99503$, and the required $L^1$ convergence.

For exact closure multiply these tentative curvatures by
$$
                      1+\sum_{\nu=1}^3 c_\nu p_\nu(s)
$$
with fixed trigonometric polynomials. Use the three equations $\int\kappa=2\pi$, $\int T=0$, where $T$ has the given initial tangent and angle increment $\int_0^s\kappa$. The derivative in a multiplier direction $p$ pairs with $(d,v)\in\mathbb R\times\mathbb R^2$ as
$$
  \int_0^P p(s)\kappa(s)
        \left[d+v\cdot\int_s^P {\cal J} T(x)\,dx\right]ds ,
$$
where $\mathcal J$ is positive rotation by $\pi/2$ in the plane. For the limiting outline restrict $p$ to a fixed open subarc of the first terminal arc. The displayed functional on that subarc is independent of pose because $\int T=0$ and the preceding tangent profile is fixed. If it vanishes for every such $p$, differentiation gives $v\cdot\mathcal J T=0$ there, so $v=0$ and $d=0$. Choose three smooth test functions supported there giving rank three and approximate them by trigonometric polynomials retaining uniform invertibility. The derivatives for the tentative curvatures converge uniformly to these derivatives and the second parameter derivatives are bounded by the uniform $L^1$ bounds. The implicit function theorem gives smooth coefficients tending uniformly to zero. The multiplier stays positive independently of how small $A^0_\tau$ becomes. Integration from the original left tip proves (1), and embeddedness follows by uniform $C^1$ proximity.

## 3. An analytic continuation through both zero stations

Use $s$ and a signed transverse variable $u$. Fix $\lambda>0$ small, put $t=\lambda u$, and prescribe the same metric for every pose,
$$
      J=1-t^6\psi^5,\qquad g=J^2 ds^2+du^2,\qquad
      K=-J_{uu}/J=30\lambda^2 t^4\psi^5/J .
$$
Here $J$ is positive for the small $t$ used below. In the orthonormal frame $(T,E)=(X_s/J,X_u)$ use second form entries
$$
       k=\psi A,\qquad m=\lambda\psi^3 B,\qquad
       n=\lambda^2\psi^4 D,\qquad
       D=\frac{30t^4/J+\psi B^2}{A}.
$$
The Gauss equation holds identically. The two Codazzi equations
$$
       (Jk)_u=m_s+J_u n,\qquad (J^2m)_u=J n_s
$$
follow from the following system, regular even at both zeros of $\psi$,
$$
\begin{split}
 A_t&=(3\psi\psi' B+\psi^2 B_s)/J
                      +(J_t/J)(\lambda^2\psi^3D-A),\\
 B_t&=(4\psi'D+\psi D_s)/J-2(J_t/J)B,\\
 A(s,0)&=A^0_\tau(s),\qquad B(s,0)=0 .
\end{split}                                                           \tag{2}
$$
Fix one approximation from Section 2. The Cauchy–Kowalevski theorem applies to (2) including at $\lambda=0$. The analytic data range over a compact subset of a fixed finite-dimensional family with $A^0$ bounded away from zero. Including the coefficients and $\lambda$ as analytic parameters gives one common $|t|<t_0$ by compactness and local uniqueness, periodicity in $s$, and smooth pose dependence. By uniqueness $A,D$ are even in $t$ and $B$ is odd. Successive coefficients of (2) give $B=O(t^5)$, $A=A^0_\tau+O(t^6)$, and
$$
                  D=t^4(30/A^0_\tau+O(t^6)).
$$
Indeed the source of $B_t$ starts at order four from the fixed forcing and is otherwise at least quadratic in $B$ and its spatial derivatives apart from the term $-2(J_t/J)B$. Thus $A>0$, and $D>0$ for $t\ne0$ sufficiently small uniformly. Any prescribed finite $u$ interval is available by reducing $\lambda$.

Start $X$ at $\gamma_\tau$ in $z=0$, with $E=e_z$, $T=\gamma_\tau'$ and inward normal $N=\mathcal J T$. Integrate
$$
       X_u=E,\quad T_u=mN,\quad E_u=nN,\quad N_u=-mT-nE.
$$
These equations close periodically since their initial values and coefficients are periodic. The longitudinal equations
$$
 X_s=JT,\quad T_s=-J_u E+JkN,\quad
 E_s=J_u T+JmN,\quad N_s=-JkT-JmE
$$
hold initially and propagate by the Gauss and Codazzi equations, equivalently by the homogeneous linear system for their errors obtained by differentiating in $u$. In particular there is no period defect. The parity gives reflection in the plane $z=0$.

For fixed approximation and bounded $u$, this immersion tends smoothly to the vertical product of $\gamma_\tau$ as $\lambda\to0$. On either side of $u=0$ the normal acceleration $nN$ has positive inward component against $N(s,0)$ wherever $\psi\ne0$. This holds even arbitrarily close to an inflection, since the scalar $n$ factors as $\lambda^2\psi^4 D$ and the normal stays uniformly close to its initial value. Both generators at $\psi=0$ have zero shape operator and are straight. Elsewhere the sign of $K$ at $u\ne0$ is the prescribed sign of $\psi$. In particular on the actual inner turn the longitudinal direction has negative normal curvature while the transverse direction has positive normal curvature. The annulus deforms since the signed curvature profiles on the middle curve differ in $L^1$ between the two end poses, as follows by approximation of the different step functions.

## 4. Closing the physical disks with reach and the three integrals

Smooth the distance level from Section 1 by radial convolution of signed distance as in the cited proof. In addition to the product and smooth dependence properties there, one has a uniform principal rate bound $1/b+o(1)$. Indeed in a layer of depth $\eta$ on either side the signed distance Hessian has operator norm at most $1/(b-\eta)$ almost everywhere by the normal tube estimate. Convolution on a shrinking ball gives the same estimate with $\eta=o(1)$ near the smoothed level, and its gradient there has length $1+o(1)$. All errors here are uniform in $\tau$.

Inside $|z|\le1.65$ the smoothed carrier is still a vertical product. Use the planar outline of this product parametrized by arclength rescaled to period $P$ starting at the left tip, and write $Y(s,u)$ for the product map with $z=u$. The smooth length tends to $P$ and is pose independent by the rigid turn, rigid ends and straight lines. These parametrizations tend in $C^1$ to the original ones by normal graph convergence, and their planar second derivatives converge in $L^1(ds)$ to those of the original outlines. For the latter statement one has smooth convergence off arbitrarily small neighborhoods of the finitely many moving junctions and a uniform bound everywhere.

Use (2) on $|u|\le1.64$. Join the two parametrizations by
$$
                    Y+\chi(u)(X-Y),
$$
where the fixed smooth even cutoff is in $[0,1]$, equals one through $|u|\le1.61$ and vanishes from $|u|=1.63$ onward. First take close approximations in Sections 2 and 4, then take $\lambda>0$ sufficiently small in Section 3. The difference $X-Y$ can be arbitrarily small in $C^1$, with second derivatives arbitrarily small in $L^1(ds\,du)$ by (1) and smooth convergence in Section 3. On the whole joining region the two original maps have, in any Euclidean unit parameter direction, second derivative of length at most $.996+o(1)$. This follows from the planar arclength parametrizations and their product limits. The joined map has the same bound since the terms involving cutoff derivatives tend uniformly to zero. Its metric tends uniformly to the identity. In particular the joined map has absolute principal rates less than $.998$.

These perturbations give embedded spheres of reach greater than one. For detail, uniform $C^1$ proximity gives local graphs over the original tangent planes with uniformly small slope on small fixed disks. The graphs have no additional sheets by compactness and convergence to the embedded levels. This can also be checked in the product charts by projection to the tangent plane on a larger disk, which is injective and covers a smaller disk by the uniform bound on its derivative difference from the identity. For sufficiently short chords these graph bounds and the principal rate bound give
$$
                   2|N_p\cdot(q-p)|\le .999 |q-p|^2
$$
by integration along a straight line in the tangent plane, taking slopes so small that $.998(1+\mathrm{slope}^2)^{3/2}<.999$. For longer chords the same strict unit margin, possibly reduced, follows by compactness from reach $\ge b$ in Section 1. The two inequalities imply the tube assertion directly by comparison of distances to a point on a normal.

The radially smoothed carrier before the join has constant solid volume, area and integral of the sum of principal curvatures, by the straight-product decomposition of the cited proof. These integrals change by uniformly vanishing amounts in the join. This follows from uniform $C^1$ convergence and $L^1$ convergence of second derivatives on the changed part. For volume one can use the surface integral of position dotted with outward normal divided by three.

Restore these three values with three pairs of small normal displacements as in the [three-integral adjustment](R940-an-axial-strip-and-two-rigid-caps-on-one-C2-travelling-twist-with-fixed-volume-area-form-and-total-mean-curvature.md). On the left leg take small patches at height $y=L_--.02$ on the flat outer wall near $z=1.645$ and on the top of the radius $b$ transverse rounding. On the left terminal sphere about $(-a,L_-,W_0)$ take a patch with strictly positive $y$ and $z$ components of its outward normal. All three are outside the join and converge smoothly on smaller patches, uniformly in the translated terminal frame. Use their reflected partners at negative $z$. The limiting outward rates in the convention of positive sphere curvatures are $(0,0),(0,1/b),(1/b,1/b)$. For smooth speeds of total mass one on each pair the derivative columns for the three integrals tend to
$$
                  (1,0,0),\qquad (1,1/b,0),\qquad (1,2/b,2/b^2),
$$
by the first variation of volume on parallel levels. This invertible limit and smooth convergence of the patch increment maps give a fixed neighborhood of correctable discrepancies by the implicit function theorem. The amplitudes tend uniformly to zero, preserve reflection and the strict tube margin, and depend smoothly on pose.

The complement of $|u|\le1.60$ consists of two disks since this is the intervening product annulus on the original sphere with the same two boundary circles in parameter space. Use the prescribed $(s,u)$ on a slightly enlarged annulus and extend the registration to the two disks by the local vector field construction in Section 4 of the variable-width proof. Their areas are separately constant by reflection and the fixed metric on the annulus. The relative area registration there, with compactly supported primitives of the difference of area forms, now gives a fixed area form on the whole sphere. This does not impose a pointwise Gauss curvature constraint on the two disks. All estimates of Section 1 hold with arbitrarily small errors, with the two labelled tips at the initial arclength stations and $u=0$.

## 5. What width can be retained when changing a leg into the turn?

We give a specific distance test for the underlying reference levels. It allows one to release some of the outer part of the isometric annulus when trying to solve the full metric problem.

Use any pose as source and any other as target. On a single straight product leg in the source, take one point on the inner wall and one on the outer wall at heights $y_i,y_o$ and transverse coordinates $|z_i|,|z_o|\le Z$. Use the arclength registration of the middle annulus. Write $d$ for the decrease in length of that leg, $|d|\le h-e$. By reflection it suffices to take the left leg. Put $t_j=d-y_j$, $r_i=a-b$, $r_o=a+b$. The target planar positions are
$$
 X_r(t)=
 \begin{cases}
        (-r,-t) & t\le0,\\
        (-r\cos(t/r),-r\sin(t/r))&0\le t\le\pi r,\\
        (r,t-\pi r)&t\ge\pi r .
 \end{cases}
$$
Indeed the registration measures the distance down each wall from the same terminal arc. For $t>0$ the point has entered the turn and any excess over its arc length is still less than the length of the receiving leg.

If both $t_j\ge0$ the planar distance is at most
$$
           M=r_o+\sqrt{r_i^2+(h-e-\pi r_i)^2}<4.793
$$
since the outer point cannot have left its arc. If either $t_j\le0$, the vertical planar difference is at most $|t_i-t_o|$ by unit speed from the start of the arc, and the horizontal difference is at most $2a<M$. Thus the target chord is at most $\sqrt{(y_i-y_o)^2+M^2+4Z^2}$ in all cases.

Every source path between those points confined to the straight product leg has length at least
$$
             \sqrt{(y_i-y_o)^2+L^2},\qquad
             L=\pi b+2(W_0-Z).
$$
Indeed in the transverse section it must cover at least the shorter distance around the parallel of the segment, namely $\pi b+2W_0-|z_i+z_o|$. Apply the triangle inequality to the pair of speeds along the leg and around the section. At $Z=.45$ the difference between the lower and upper bounds exceeds $.346$ even at $|y_i-y_o|=9.36$, where the difference is smallest. The strict test persists for the modified surfaces on corresponding leg domains. To make the comparison precise, identify each original level with its perturbation by a uniformly near-isometric $C^1$ identification on the product region in the arclength charts, and by the small normal graph elsewhere. Such identifications can be joined outside the tested strip, for instance by cutting off the difference of the two near-identity parameter maps on $1<|u|<1.5$ in the original product coordinates. In the normal graph description one can use projection along a smooth transverse field on local graphs, glued by a partition of unity, to avoid differentiating the original normal at the junctions. Uniform $C^1$ convergence on the finite charts gives the length comparison. Use the image of the source leg domain under this identification, and the tested marks at the same stations of the exact annulus in both poses.

For $Z=.18$ and equal $y$ and $z$ within each pair there is even room for the elementary loss $(\pi-2)b$ in horizontal projection of the transverse route. Indeed
$$
               L-M-(\pi-2)b>.187 .
$$
Here the shortest transverse route has vertical end tangents. If those are preserved by the target registration at the two marks and the image of the unit speed route has curvature bounded by $1/b$, its projection on a horizontal unit vector loses at least $(\pi-2)b$ in length. On each end interval of length $\pi b/2$ the projected speed is at most $\sin(s/b)$ with $s$ measured from that end. This last comparison is for the reference geometry. These bounds concern specified paths and endpoints only. Shorter paths through the rest of a disk, or strain forced by the full metric, require further tests.

In contrast, retaining the full width $3.20$ on this carrier is already incompatible with a good global metric. Take $y_i=y_o=0$ on the left leg initially and $z_i=z_o=1.60$. Its transverse route has length $\pi b+.13<3.288$. In the last pose the target distance is
$$
 \sqrt{(r_i+r_o\cos(d/r_o))^2+(d-\pi r_i+r_o\sin(d/r_o))^2}>4.599,
                    \qquad d=4.66 .
$$
These inequalities are strict, using the inner turn already passed and the outer turn still in progress. The same route and marks on the modified surfaces retain the inequalities for sufficiently close approximations. If a common comparison metric had relative error at most $\epsilon$ on both surfaces, the ratio of the last chord to the initial path length would be at most $\sqrt{(1+\epsilon)/(1-\epsilon)}$, forcing $\epsilon>.32$. This also applies to any new final filling preserving the two marks and the initial path. It explains why the assignment to be retained for the extension problem should stop earlier on this particular geometry.
