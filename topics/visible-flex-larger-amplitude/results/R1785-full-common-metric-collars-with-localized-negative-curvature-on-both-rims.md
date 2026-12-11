# R1785. Full common-metric collars with localized negative curvature on both rims of the four-turn belt

**Exact on two complete annuli.** The entire flat belt of [R1777](R1777-four-alternating-cylindrical-turns-give-an-exact-closed-flat-belt-with-a-large-change-of-radius.md) extends on both sides to annuli of positive fixed material width with one time-independent first form. Each annulus has four genuine negative-curvature open sets and open flat gaps. The construction retains the two rigid curved polar disks of [R1781](R1781-smooth-geometric-caps-and-two-rigid-curved-polar-disks-on-the-four-turn-belt.md). It can be inserted into that actual closed family while preserving its strict diameter, reach and displacement inequalities.

The widths in this result are existential and may be small. The remaining two annuli between these collars and the polar disks still have no common-metric construction. This result supplies a complete periodic collar and its geometry, without solving those remaining annuli.

## Eight uniform cylindrical entrance arcs

Use all the material coordinates and parameters of R1777. At the middle of a turn write $x=X-d/2$, shifting by multiples of $d$ for the other three turns. On either rim $Y=\pm w$, for $|x|\le .02$,
$$
 |u|=|cx-sY|\le .02+w/\sqrt2<.757 .
$$
The angle parameter satisfies $B\ge\pi/4$, and the profile cutoff has width $\epsilon=.0002$. Thus this whole arc lies strictly in $\phi'=1$ at every time. It also does so in a uniform neighborhood on the enlarged belt. The second fundamental form on this neighborhood has constant coefficients in the flat coordinates,
$$
 h_{XX}=c^2,\qquad h_{XY}=-cs,\qquad h_{YY}=s^2.
$$
Use outward material distance $y$ from the selected rim and keep the original inward normal. Then the initial entries in the orthonormal frame $(E,T)=(F_y,F_x)$ are
$$
 n_0=c^2\ge\tfrac12,\qquad m_0=\pm cs,\qquad l_0=s^2,
 \qquad u_0=m_0/n_0\in[-1,1],\qquad w_0=1/n_0\in[1,2].
 \tag{1}
$$
The signs account for the two sides and the alternating turns. These are slanted cylindrical entrance arcs. The whole rim is a closed material geodesic with additional flat portions.

## A fixed metric whose curvature support recedes

Set $a=.01$. Choose a smooth even function $\psi$ equal to one on $[-1/4,1/4]$, positive on $(-1,1)$, zero outside that interval, and nonincreasing on $[0,\infty)$. For $0\le y<a/16$ define
$$
 \lambda(y)=a-8y,\qquad
 f(x,y)=y^2\psi(x/\lambda(y)),\qquad q=f^2 .
 \tag{2}
$$
Let $r$ solve the ordinary equation at each fixed $x$,
$$
 r_{yy}=qr,\qquad r(x,0)=1,\qquad r_y(x,0)=0 .
 \tag{3}
$$
The metric
$$
 g=dy^2+r(x,y)^2dx^2
 \tag{4}
$$
has curvature $K=-q$. It is independent of the movie parameter. Outside $|x|<a$ it is precisely flat. In any fixed number of spatial derivatives,
$$
 q=O(y^4),\qquad r-1=O(y^6),\qquad p:=r_y=O(y^5).
 \tag{5}
$$
These statements include derivatives in $x$. The constants depend on the fixed smooth function, which is selected once.

The receding support is useful for the degenerate Cauchy problem. Whenever $|u/r|\le2$,
$$
 \left(\partial_y-\frac ur\partial_x\right)q\le \frac4y q
 \qquad (y>0).
 \tag{6}
$$
Indeed, in addition to $4q/y$, the derivative has the sign of
$$
 \psi(\xi)\psi'(\xi)(8\xi-u/r),\qquad \xi=x/\lambda(y).
$$
It vanishes for $|\xi|\le1/4$. On the rest of the support the two nonzero factors have opposite signs. At the support edge every derivative is zero. This is a one-sided estimate, without dividing by $\psi$ at its zeros.

## A classical degenerate Gauss--Codazzi development

For (4), take
$$
 l=h(E,E),\qquad m=h(E,T),\qquad n=h(T,T),\qquad
 E=\partial_y,\quad T=r^{-1}\partial_x .
$$
The equations are
$$
 ln-m^2=-q,\qquad
 m_y=r^{-1}l_x-2pm/r,\qquad
 n_y=r^{-1}m_x+p(l-n)/r .
 \tag{7}
$$
As long as $n>0$, introduce
$$
 u=m/n,\qquad w=1/n .
$$
Eliminating $l$ gives the following nonsingular equations, including on $q=0$,
$$
 \begin{split}
 u_y&=\frac1r\{uu_x-qww_x-q_xw^2\}
       -\frac pr\,u(1+u^2-qw^2),\\
 w_y&=\frac1r\{uw_x-wu_x\}
       +\frac pr\,w(1-u^2+qw^2).
 \end{split}                                                     \tag{8}
$$
Their initial values are the constants in (1). We prove a uniform positive existence width over this compact set of data. The local construction uses an auxiliary periodic $x$ interval of length $.08$, with (2) supported in its center.

Here are estimates which also address the zero-curvature edge. For $\delta>0$ replace $q$ in (8) by $q_\delta=q+\delta^2$, leaving $r,p$ from (3). This is a strictly symmetrizable Cauchy system with symmetrizer $\operatorname{diag}(1,q_\delta)$. These approximations are used only to solve (8). They are not asserted to be compatible surface data before the limit.

Write $U=u-u_0$ and $W=w-w_0$. For a sufficiently large fixed integer $M$, for example $M=12$, use the energy
$$
 {\cal E}_M=
 \|U\|_{H^M}^2+\|W\|_{H^{M-1}}^2+
 \sum_{j=0}^{M}\int q_\delta|\partial_x^j W|^2\,dx.
 \tag{9}
$$
On a fixed small neighborhood of the constant data, differentiation, integration by parts and the one-dimensional product estimates give
$$
 {\cal E}_M'\le
       (4/y+C_M){\cal E}_M+C_M y^4\sqrt{{\cal E}_M}.
 \tag{10}
$$
All constants are uniform for $0<\delta\le1$ after restricting, if necessary, to a smaller fixed range of $\delta$. They are uniform also for the initial data in (1).

For completeness, the terms relevant to the degeneracy can be checked directly. The principal matrix is
$$
 \frac1r\begin{pmatrix}u&-q_\delta w\\-w&u\end{pmatrix}.
$$
After using the symmetrizer, its diagonal transport term involving the weight is exactly
$(\partial_y-(u/r)\partial_x)q_\delta$, bounded by $4q_\delta/y$ using (6). Its off-diagonal first derivatives are controlled by
$$
 |q_{\delta,x}|=2|ff_x|\le2|f_x|\sqrt{q_\delta}.
$$
Thus a top derivative of $W$ in these terms has the weight already present in (9). Derivatives of $q_\delta$ of order at least two multiply derivatives of $W$ of order at most $M-1$. They use its unweighted norm in (9). The same allocation handles the $q_xw^2$ source and derivatives of $1/r$. Coefficient derivatives of $u,w$ are handled by the product rule and their lower-order supremum norms. The unweighted equation for $W$ at order $M-1$ requires derivatives of $U$ only through order $M$. Finally the residual of the constant pair $(u_0,w_0)$ is $O(y^4)$ by (5), uniformly in $\delta$. This proves (10) and explains why no inverse of $f$ occurs.

For each fixed $\delta$, the smooth Cauchy solution has $U=O(y^5)$ and $W=O(y^6)$ near zero, by successive differentiation of (8) and (5). In particular $\sqrt{{\cal E}_M}/y^2$ tends to zero there. Divide the square-root version of (10) by $y^2$ and integrate from zero. A bootstrap gives
$$
 \sqrt{{\cal E}_M(y)}\le C_M y^5
 \tag{11}
$$
on a common positive interval. Taking that interval small retains $w>1/2$ and $|u/r|<2$. The same estimate bounds the classical continuation norms, so the regularized solutions exist on the whole common interval. For each fixed $\delta$ the weighted highest norm bounds the remaining unweighted derivative as well.

Compactness in one lower Sobolev order gives a solution of (8) as $\delta$ tends to zero. The equations give uniform lower-order $y$ derivative bounds, so passage to the products is strong. Using (11) once more in the second equation improves $W=O(y^6)$ in two lower spatial orders. The result has more than the spatial regularity required below. Uniqueness follows from the same difference estimate. Its homogeneous version has factor $4/y+C$, while two solutions with these data have difference energy $O(y^{10})$. Integrating from a positive $\varepsilon$ and letting $\varepsilon$ decrease to zero forces the difference to vanish. The same estimates in lower orders, or compactness and this uniqueness, give continuous dependence on the compact set of initial data. Consequently the development is a strong spatial-$C^2$ family over all movie times.

There is finite propagation in the only region needed for gluing. Outside the cone $|x|\le a+2y$, the coefficients are $q=0,r=1,p=0$. The first equation is the scalar equation $u_y=uu_x$, and the second is transport along its characteristics. For the chosen small interval $|u|<2$. Backward characteristics from this exterior remain outside the forcing support and meet constant initial data. Thus $u=u_0,w=w_0$ there. The analogous assertion holds for the regularized equations with their uniformly bounded speeds. In particular the limit data agree with the original cylinder on open neighborhoods of both lateral gluing regions.

Recover
$$
 n=1/w,\qquad m=u/w,\qquad l=(u^2-qw^2)/w.
 \tag{12}
$$
Equations (7) hold exactly. To obtain the actual immersion integrate in $y$,
$$
 F_y=E,\quad E_y=lN,\quad T_y=mN,\quad N_y=-lE-mT
 \tag{13}
$$
from the given cylindrical entrance. The remaining equations are
$$
 F_x=rT,\quad E_x=pT+rmN,\quad
 T_x=-pE+rnN,\quad N_x=-rmE-rnT.
 \tag{14}
$$
Their compatibility with (13) is precisely (3) and (7). Their residuals start at zero and satisfy a homogeneous ordinary system in $y$, so they stay zero. This proves the exact first form (4) in the original material registration.

## Both complete annuli and the actual closed surface

Choose a common width $\eta>0$ so small that this development exists through $2\eta$, that $2\eta<a/16$, and that its influence cone stays inside $|x|<.02$. Apply it at each of the four entrance arcs on each side. The eight developments have disjoint material supports. On the complement use the original enlarged flat belt. They agree on open lateral overlaps by the preceding finite-propagation argument. Hence they give two actual full periodic annuli, each with the fixed metric (4), where $r-1$ is the sum of the four disjoint local contributions. Positions and frames close because every local insertion agrees with the existing cylinder at both ends. No new period or seam equation has been left implicit.

At $y=0$ their first and second jets agree with the old belt. Moreover (8), (12) and (13), with (5), give
$$
 u-u_0=O(y^5),\quad w-w_0=O(y^6),\quad
 l-l_0=O(y^4),\quad m-m_0=O(y^5),\quad n-n_0=O(y^6).
$$
Consequently in each local material chart
$$
 F-F_{\rm cyl}=O(y^6),\qquad
 \partial_y(F-F_{\rm cyl})=O(y^5),\qquad
 \|D^2(F-F_{\rm cyl})\|=O(y^4),                       \tag{15}
$$
uniformly over time, including the required $x$ derivatives. These orders justify the geometric attachment.

In R1781 choose the protected flat belt slightly wider so it includes $|Y|\le w+3\eta$, which is possible inside $w_*$. On $0\le y\le\eta$ insert the exact developments. On $\eta<y<2\eta$ multiply their difference from the cylinder by a smooth cutoff which becomes zero before $2\eta$. The first two cutoff derivatives have size $O(\eta^{-1})$ and $O(\eta^{-2})$. Equation (15) makes the complete modification $O(\eta^4)$ in the spatial $C^2$ norm. It is zero on the retained original belt and on both polar disks.

The normal products of the R1781 spheres are regular embeddings on a compact signed interval strictly longer than the target radius $.998$. Compact $C^1$ stability of these products under a spatial-$C^2$ perturbation preserves that property for sufficiently small fixed $\eta$. Diameter and the image-width estimate also have strict room. Thus the modified closed family still satisfies
$$
 D_0<9.97,\qquad \inf_t\operatorname{reach}(F_t)>.998,\qquad
 \delta_{\rm mat}>2.04,\qquad \delta_{\rm E}>.24.
$$
The material witness is unchanged exactly. The polar disks keep their actual curved first forms and their registered rigid motions.

The curvature on each new common-metric annulus is negative precisely where $y>0$ and the corresponding function in (2) is positive. Large open parts of every latitude remain flat. The first form on the cutoff region after $y=\eta$ is uncontrolled, as are the further two annuli to the polar disks. This construction makes the first nonflat additions to both true periodic rims while keeping the large motion and full normal tube. It leaves their global common-metric completion open.
