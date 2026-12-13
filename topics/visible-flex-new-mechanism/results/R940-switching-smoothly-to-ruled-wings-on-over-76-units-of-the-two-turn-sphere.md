# Switching smoothly to ruled wings on over 76 units of the two-turn sphere

**Proved.** The [concave taper construction](R940-a-concave-end-taper-and-65-units-of-one-hyperbolic-metric-on-the-two-turn-sphere.md) admits the following simultaneous prescriptions on one smooth closed motion.

* Keep its whole connected region of constant negative curvature, including the two crossing closed geodesics, with common area greater than $65.1$.
* Continue over **both complete moving bends**, on every arm and both sides, to within $.02$ in height of the lowest vertical wall end over all clocks at that material arclength. This gives a connected open set of common metric of area greater than **146.5**.
* On this same set the transition can be smooth all the way to **exactly zero curvature** on area greater than **76.1**. On these wings there are genuine straight generators, the second form is nonzero and the generators can have varying directions. The start of the transition can vary with material longitude and independently on the different arms and sides. The two clocks still vary independently.

The full embedded spheres have the same bounds
$$
 D_0<9.964,\qquad \inf\operatorname{reach}>1,\qquad
 \delta_{\rm mat}>3.022,\qquad \delta_{\rm E}>1.517
$$
and allow the same area form, volume and integrated mean curvature correction. The terminal caps remain rigid. The comparison on the [middle and outer arcs](R940-the-entire-raised-middle-to-outer-rim-test-across-the-tapered-shoulder.md) still applies to the original labels of heights $.70$ outside and $1$ inside. No distance sufficiency assertion is made for the additional high labels. A common metric is still needed on the four remaining disks.

An issue in this extension is that the two characteristic speeds coincide at the flat part, which can start at different heights at different longitudes. We give the uniform Cauchy estimate including this part.

## 1. A taper in two material variables

Consider a fixed compact arclength interval with an open extension, and fix $V>0$. Start with a plane unit-speed curve of signed curvature $p(x)$ in the convention $X_{xx}=pN$, and take the second initial tangent to be a constant perpendicular to that plane. Assume $p$ has one sign and is bounded away from zero. Allow compact smooth parameters with uniform bounds on all derivatives and the same lower bound on $|p|$. For $0\le v\le V$, let
$$
 d=\mu k(x,v),\qquad 0\le k\le1,\quad k_v+\lambda |k_x|\le0,
 \qquad J_{vv}=d^2J,\qquad J(x,0)=1,\qquad J_v(x,0)=0.               \tag{1}
$$
Here $\mu>0$ is constant and small, and $k$ is smooth and identically one near $v=0$, with any fixed $\lambda>0$ for which (1) holds. For example take $k=f(v-g_*(x))$ with $g_*>0$ smooth, $f$ nonincreasing and constant one on the negative axis, and $\lambda\|g_*'\|_\infty\le 1$. After an interval $f$ can be identically zero. Take $g=J^2dx^2+dv^2$, of curvature $-d^2$. For every sufficiently small $\mu$ there is a smooth immersion of this metric over the full strip with exactly the stated initial frame and position. Write $a,b_1,c$ for the entries of the second form in the orthonormal frame in the directions $x,v$. Then
$$
                (a,b_1,c)=(p,0,0)+O(\mu^2)                         \tag{2}
$$
in every fixed derivative norm. In this statement one can take a common sufficiently small $\mu$ for existence in all orders. Bounds on the data and the strict lower bound on $|p|$ are fixed before taking $\mu$ small.

In particular the position and frame converge smoothly to the vertical product. The same assertion applies independently to a downward strip with its coordinate directed downwards. The two immersions have a common smooth germ through the original curve since $k=1$ there and the ordinary signed Cauchy data in the upwards coordinate agree. When comparing overlapping strips at the same $x$, it suffices to have identical data and metric coefficients on an open interval of longitudes throughout the relevant height, retaining a smaller closed interval for the overlap.

## 2. The uniform estimate

Put $q=J_v/J$, and write subscripts for partial derivatives. The connection coefficients in the orthonormal frame are $\nabla_1e_1=-q e_2$, $\nabla_1e_2=q e_1$ and $\nabla_2e_i=0$. The Gauss and Codazzi equations are
$$
 ac=b_1^2-d^2,\qquad
 a_v=(b_1)_x/J+q(c-a),\qquad (b_1)_v=c_x/J-2q b_1 .
$$
For $\tau=1/a$ and $u=b_1/a$ the equations become
$$
 \begin{split}
 u_v&=J^{-1}(u u_x-d^2\tau\tau_x-2d d_x\tau^2)
               -q u(1+u^2-d^2\tau^2),\\
 \tau_v&=J^{-1}(u\tau_x-\tau u_x)
               +q\tau(1-u^2+d^2\tau^2).
 \end{split}                                                       \tag{3}
$$
The initial values are $(0,\tau_0)=(0,1/p)$. No quotient by $d$ is present. Define the unknowns for estimates by $u$ and $w=\tau-\tau_0$.

Extend $p,k$ smoothly to a circle in $x$, keeping the sign bound on $p$ and (1). For example precompose in $x$ with a smooth periodic map back into the extra interval equal to the identity where needed, reducing $\lambda$ by a fixed factor if needed. First take $k_\epsilon=(k+\epsilon)/(1+\epsilon)$ with $0<\epsilon<1$, writing $d,J,q$ for the resulting functions. For fixed $\mu,\epsilon>0$ the system away from $\tau=0$ is strictly hyperbolic. In fact $u\pm d\tau$ diagonalize the spatial principal part, with speeds $-(u\mp d\tau)/J$. Smooth local solutions and continuation while first derivatives remain bounded and $\tau$ stays in a compact range away from zero follow by ordinary characteristics. To recall this argument, freeze the speeds and sources in the diagonal equations at the preceding iterate and integrate from $v=0$. On a short interval the uniform first derivative bound closes by differentiating the transport equations, and differences contract in the uniform norm by the same integration. The next derivatives are bounded by linear estimates with the highest derivatives of the preceding iterate multiplied by the time length in the integral. This gives a classical solution, with higher regularity by differentiation, and for the actual solution at each higher order the highest derivatives satisfy a linear transport system with bounded coefficients on a first-derivative bounded interval. Uniformity in $\epsilon$ will come from (3).

Use $D=\partial_x$, integrate over the circle, and for $n\ge 4$ put
$$
 E_n=\|w\|_{H^{n-1}}^2+
       \sum_{j=0}^n\int \left((D^j u)^2+d^2(D^j w)^2\right)\,dx .
                                                                    \tag{4}
$$
For compact clock parameters one can equivalently include derivatives in these parameters up to the indicated total orders, integrating also in the parameters. Use a smooth extension to parameter circles on slightly larger charts and take $n$ initially larger than twice the total dimension plus six. There are no derivatives in the parameter directions in the principal operator, and this version yields smooth parameter dependence as well. We give the estimates in a notation covering both versions, with $D^j$ standing for any spatial and parameter derivative of order $j$ and summing over those derivatives.

On $E_n\le c_*$ at the initial chosen order, with $c_*>0$ sufficiently small to give $|u|/J\le\lambda$ and preserve a fixed margin for $\tau$,
$$
                       E_n'\le C_n(E_n+\mu^4) .                    \tag{5}
$$
Here and below constants are independent of $\epsilon\in(0,1)$ and of small $\mu$. Indeed $J-1,q$ and all their derivatives of fixed order are $O(\mu^2)$ by (1), while $d$ and its derivatives are $O(\mu)$. The residual at $(0,\tau_0)$ is $O(\mu^2)$ in every fixed derivative norm. For the weighted pair in (4), write $U=D^j u$, $W=D^j w$. The principal terms in half the energy derivative are
$$
 \int \frac{u}{J}\left(U U_x+d^2W W_x\right)
             -\frac{d^2\tau}{J}(U W_x+W U_x)\,dx .
$$
After integration by parts each differentiated $d^2$ in the mixed term has a factor $d$. For the diagonal term containing $d^2 W W_x$ one must be more careful. Its weight derivative together with the time derivative of the weight contributes
$$
       \int d\big(d_v-(u/J)d_x\big)W^2\,dx .                       \tag{6}

This is nonpositive by (1), also for $k_\epsilon$. All remaining terms in the displayed principal integral are bounded by $C E_n$.

For clarity, in the first equation an occurrence of an undifferentiated weight times a top derivative of $w$ is controlled whenever that weight contains a factor $d$. In commuting the spatial part with $D^n$ the terms with one derivative on $d^2\tau/J$ and the others on $w_x$ have that property. With all derivatives on the coefficient, a top derivative of $w$ still has factor $d^2$. In the lower order terms $d d_x\tau^2$ and $q u d^2\tau^2$ the same factor $d$ suffices. All other products use at most $n-1$ derivatives of $w$ and at most $n$ of $u$. In the second equation a top derivative of $w$ in a commutator or lower order term is paired with $d^2W$, leaving the required weight. For the unweighted part through order $n-1$ one integrates the diagonal transport by parts and uses $u$ through order $n$ directly. These bounds use the elementary product estimate obtained by placing the highest derivative factor in $L^2$ and the others in the uniform norm by Sobolev embedding. After removal of the residual each such product contains a derivative or value of $u$ or $w$. This proves (5).

Gronwall's inequality through fixed $V$ gives $E_n=O(\mu^4)$, closing the smallness assumption and the smooth continuation at fixed $\epsilon$. At each higher order the same estimate follows inductively with an order-dependent constant. Indeed the terms with the new highest order derivatives are linear in them with coefficients bounded at the preceding order, and all other products have the same bounds using the preceding estimates. The sign in (6) was secured at the initial order. Thus $\mu$ need not be reduced successively. Time derivatives now follow by (3). Compactness in all fixed derivative norms yields a smooth limit solving (3) with the true $k$. The difference estimate at fixed $d$ gives uniqueness in this small neighborhood: apply (4)–(6) to the difference with the principal coefficients of one solution and the remaining coefficient differences multiplying derivatives of the other smooth solution. The source containing the top unweighted $w$ difference in the first equation still carries a factor $d$. There is no residual in this comparison. On overlaps one can also use the prelimit diagonal equations on a shrinking interval. The characteristic speeds there are $O(\mu)$ by (5), so the prelimit solutions agree on any prescribed strictly smaller interval through height $V$ for sufficiently small $\mu$. This passes to the limit.

This proves (2) by substitution in the Gauss equation. Integrate the frame equations with the stated initial data, using their compatibility by Gauss and Codazzi, and integrate the position from its two frame derivatives. On every open flat region $a\ne0$, $c=a u^2$. The kernel of the second form is spanned by $e_2-u e_1$. Its integral curves are straight after unit-speed parametrization. Indeed if $Z$ is a unit kernel field and $Y$ its unit orthogonal complement, Codazzi applied to $(Z,Y,Z)$ gives $II(Y,\nabla_Z Z)=0$. This makes $\nabla_Z Z=0$ and the normal acceleration also vanishes.

The direction can be read off to first nontrivial order. Put $M(x,v)=\int_0^v k(x,s)^2 ds$. From (3) and (5),
$$
      u=-\mu^2\tau_0\,\partial_x(M\tau_0)+O(\mu^4).                 \tag{7}
$$
This holds also on the zero-curvature side. The generator has $dx/dv=-u/J$. For example on a constant-$p$ interval varying the start $g_*$ of the transition, with a common profile $f$, changes the leading generator slope by $\mu^2 g_*'/p^2$ beyond the transition. More generally $p$ in (7) can be the curvature in each different pose. The metric in (1) is common to all of them.

## 3. Placement on the sphere

We use the [two crossing geodesics](R940-one-hyperbolic-metric-through-both-complete-crossing-geodesics-and-all-four-moving-walls.md), Sections 1–4, in the dimensions of the concave taper. Recall $b=1.004$ for the offset radius of the sphere, distinct from the mixed second form entry $b_1$. In each half of the planar axis the first straight has length $.97$, the two turns have lengths $3.25$ and angles $t,1.95-t$ with $.345\le t\le1.605$, and the final straight has length $.78$. Use $s$ for the axis station from the middle, $\alpha_t(s)$ for the cumulative angle on that half and
$$
    h(s)=\min(2.50,1.25+(5/9)(8.25-s)).
$$
For $\sigma=1$ on the outside and $-1$ on the inside, the vertical products in the ideal model have longitudinal arclength
$$
             x=s+\sigma b\alpha_t(s).
$$
Take the two fixed intervals
$$
 I_\sigma=[.97,.97+6.5+\sigma 1.95b].
$$
The projection to the axis is unique throughout the products by the reach proof there. For the signed distance level at station $s$ the vertical product is valid through $|v|<h(s)$, since the planar closest foot can be used at the same height.

At each $x\in I_\sigma$ define $h_\sigma(x)$ to be the minimum of $h(s)$ over the clocks with that longitudinal coordinate. The coordinate is strictly increasing in $s$ and $\alpha_t$ is nondecreasing in $t$ pointwise. The minimum height is therefore attained on the outside at $t=.345$ and on the inside at $t=1.605$. These are piecewise affine height profiles. In particular the least value throughout either interval is $h(7.47)>1.68$.

Use the extra charts through
$$
                  x\in I_\sigma,\qquad |v|\le h_\sigma(x)-.02.      \tag{8}
$$
The cutoffs may be supported in $|v|<h_\sigma(x)-.005$ and a slightly larger longitude interval. Extend the minimum profiles by their definition there. Take the open buffers sufficiently small before smoothing the carrier. There is then a positive gap to every change of vertical product on the compact supports, including on the two neighboring straight stations. The smoothed material arclengths can be chosen arbitrarily close to the ideal ones in these charts. These are ordinary vertical product patches throughout the clock square, even across an angular join on the ideal axis. The smooth version uses the arclength of the smoothed parallel and the same identification on the equator. In particular after smoothing each chart can be taken on a common open rectangle about any compact subrectangle of this region.

For the Cauchy solution use the entire intervals $I_\sigma$ extended by $.06$ at each end, through the auxiliary height $V=2.51$. On these longitude intervals the prepared horizontal initial data of the crossing construction satisfy all of the following.

1. The curve is planar with second tangent vertical. The sign change on the outer lead is at $.75$, that on the inner final straight at distance $.45$ back from its end, and all the out-of-plane corrections are farther from the bends. The placement in these plane intervals includes the completed positional and angular corrections.
2. The signed longitudinal entry $p$ there has $|p|\ge\delta$ for a fixed small $\delta$ and $|p|\le.998$. On the added straight intervals away from the join modifications it has constant signed value of magnitude $\delta$. Indeed the last controls in these intervals are the planar controls inside the bends within $.015$ of their joins. Keep the smoothing of the joins within $.02$. The derivative bounds in Section 1 are uniform at fixed choices of the axis smoothing, $\delta$, and the sign-change preparation before $\mu$ is taken small. On these intervals the only dependence on the other parts of the prepared perimeter needed for the curvature is through the finite smooth planar pose corrections. One can use slightly larger intervals for the initial extensions in Section 2.
3. At $k=1$ these are exactly the ordinary signed horizontal Cauchy data and metric used to continue the equatorial solution. In a buffer of the added straights the data and hence the constant-data germs are fixed in the appropriate central or terminal frame.

Choose $k=1$ up to height $.71$ on the outside and $1.01$ on the inside, with $k=0$ from $.80$ and $1.10$, respectively, over all of (8) above those heights. Concretely use the translated profiles of Section 1, of transition length at most $.09$, with starting height constant at $.71$ or $1.01$ on a neighborhood of $I_\sigma$. Increase the starting height to above $V$ by longitude distance $.035$ outside $I_\sigma$ at each end. These are smooth choices with finite slopes, so some fixed $\lambda>0$ works. One may vary the start within the stated height windows by shortening the transition. The profiles can also be chosen independently on the upper and lower sides.

Apply Sections 1–2 in these charts. Near the lateral edges where the metric remains unchanged the solutions agree with the constant-data germs on smaller buffers through the whole required height. On the common lower portions where $k=1$ they agree with the original equatorial solution. To see the latter agreement, restrict the Cauchy comparison to a slightly longer signed interval containing the chart, using the same planar initial data on it. The small characteristic speeds in Section 2 apply there to the new and the constant-curvature solves from these data. For comparison to the original solution one can use the speeds of the solve on the longer interval for the difference equations, with derivatives of the original smooth solution as coefficients at fixed $\mu$. This gives agreement on the desired smaller interval. No Cauchy passage through a sign change at a zero of $p$ is needed here. The metric changes relative to the former horizontal preparation only above the heights assigned there, and in longitudes away from the middle and terminal annuli.

The new immersions can now be inserted into the full carrier. More explicitly, use them for the entire indicated region (8), keeping open margins. Near the sides first join within the equal-germ buffers to the horizontal charts of the crossing construction where those are used. For the parts above the original horizontal charts, revert to the smooth unassigned surface in a fixed longitudinal and height buffer outside (8). This can be done by cutoffs in the vertical product coordinates. One can equivalently start with the original prepared carrier, substitute the new strip with a cutoff equal to one near (8), and have its longitudinal cutoff vary only in the equal-germ buffers. On the lower portions in these buffers the assigned old and new maps agree. The straight comparison wedge at the middle used for the original middle to outer test can still be kept through height $1.85$ on the outer lead from $.43$ through the start of the first bend. The portion that enters the new strip has the new common metric on a full neighborhood, and the lateral buffers agree there whenever both prescriptions are used. No equality in that test depended on the particular value of the constant curvature in the common neighborhoods.

For fixed preliminary choices the new strips approach the products over the prepared curves in first jets by (2). Their second forms have norm below $.999$ for small $\mu$. As the preliminary choices approach the ideal ones, these first jets approach those of the desired ideal products. In the cutoffs the second forms are convex combinations up to a uniformly vanishing error, because derivatives of the fixed cutoffs multiply only first-jet differences. As in Section 3 of the concave taper construction, the strict two-sided radius follows by the short graph estimate in common tangent charts and the normal-chord inequalities with a strict margin on separated pairs. This argument uses convergence in first jets and a uniform shape margin, and does not require convergence of curvatures across a smoothed join. Diameter and both displacement witnesses persist. The terminal and middle preparations and their agreements with the old horizontal solutions near the cuts are unchanged.

## 4. Area and the rest of the sphere

Let $B=3.25/1.605$, $C=3.25/.345$. On the second turn the clock attaining $h_\sigma$ has radius $B$ outside and $C$ inside. The lost height relative to $2.50$ is $5(s-6)/9$ on $6<s\le7.47$. In area one must use the two different rates of change of $x$. Thus the area in (8), summed over both arms and both height signs, is at least
$$
 A_* = 4\left[2.48\cdot13-\frac5{18}(1.47)^2(2+b/B-b/C)\right]
          >123.2234 .                                              \tag{9}
$$
Here $J\ge1$ in (1). Counting only the parameter area above the end of each transition gives the flat area lower limit
$$
              A_*-4(.80\cdot8.4578+1.10\cdot4.5422)>76.1727.
$$
Adding the old connected constant negative region and removing overlap gives a lower limit on the common area of
$$
           65.16+A_*-4(.70\cdot8.4578+4.5422)>146.5327 .
$$
The old count here is the explicit union in Section 4 of the concave taper construction, using its indicated heights on the two horizontal walls. This union meets (8) only in those horizontal strips. All counts allow fixed open buffers and the stated strict bounds after smoothing.

The extra assignments remove the same area from each corresponding free disk at each time, by their common metric. They do not change the number of free disks. Smooth the boundaries inside the common collars, retaining (8). Area, volume and integrated mean curvature discrepancies relative to the ideal values still tend uniformly to zero by the convergence argument of Section 5 of the concave taper construction. For the three correcting bumps per free disk one can now use the outer flat lead at station $.60$ and height $2.22$, the outer cylinder near the middle of the first turn at height $2.497$, and the rounded shoulder there at angle $\pi/4$, with reflections as appropriate. In particular at that cylinder the cutoff has ended by height $2.495$, while the unrounded vertical surface lasts to $2.50$ in the limit. Use small fixed supports in these open gaps. The three limiting columns for area, volume and integrated mean curvature have uniform full rank by the flat, cylindrical and nonzero Gaussian curvature values, respectively. The small corrections and relative area registration of that proof therefore apply without disturbing the new assignments. This completes the common-metric claim on the indicated part. It does not determine the two remaining components of the area-normalized metric on the rest.
