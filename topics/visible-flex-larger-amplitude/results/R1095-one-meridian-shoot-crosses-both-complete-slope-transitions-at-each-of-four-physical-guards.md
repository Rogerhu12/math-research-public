# R1095. A physical meridian shooting from each planar guard crosses both whole slope transitions on the same marked sphere

Use the single marked sphere of R1092 with its own initial metric $g_*$, the actual upper reciprocal disk of R1088, and the translated lower half of R1091. For every $\lambda$ in one fixed interval $[1,1+\epsilon]$, each of the four axial sides has an exact isometry of its *entire* roof-to-back width over the central flat guard, its two complete nonconstant-$p$ transitions, and a short further saturated flank at both ends. A single physical map on each axial side attains the prescribed spatial maps and frames at *both* radial ends. In particular the eight interfaces from the original guards into the slope transitions are really matched. We also give the elementary developing test on the remaining straight gaps. The specific propagated traces on those gaps require a change of the intermediate fields before they can be exactly joined to the R1092 corner fields.

## Physical coordinates inside the actual shoulder

Consider $x>0$ on the $x$-axial face. The angular coordinate is here the **material** $y$. Write $A=1.25,\ L=2.01,\ k=.28,\ B=5.95,\ R=1.75$. The R1092 modification of the old octagon leaves the horizontal line with normal $+e_x$ straight for $|y|\le L+\delta_0$ with some $\delta_0>0$, for each relevant seed point; there is ample room by the support cutback estimate in R1092. A Euclidean exterior parallel on this part does not change the $y$ coordinate. Above the new vertical belt the upper shoulder in initial world coordinates is
\[
                X(x,y)=(x,y,W(x)+P(y)),\qquad W(x)=P(x)+z(x).
\]
Here $z$ is the true, unsheared, convex upper quadrant (the height itself includes the true exterior parallel), $P'=p,\ p(x)=k$ on the relevant outward $x$ range, and $W(B)=P(B)$. Let $\beta\in(0,\pi/2)$ be the downward tangent angle before the world shear. On its strictly curved interior the seed has positive curvature and is analytic in the normal angle, including on each compact subarc below. The actual unsheared arclength is $(R+\rho(\beta))d\beta$, where $\rho\ge0$ is the seed's radius of curvature there. Consequently
\[
 \frac{dx}{d\beta}=(R+\rho)\cos\beta,\quad w=W'=k-\tan\beta,\quad
 -W''=\frac1{(R+\rho)\cos^3\beta}.
\]
Use the increasing radial coordinate
\[
 U(x)=\int_{x(\pi/12)}^x\sqrt{-W''(q)}\,dq,\quad
       0\le U\le H=U(x(\pi/3)).
\]
These are material coordinates of the once-fixed physical surface, with $H\ge\sqrt{1.75}\,\pi/4>1.038$; they are regular on a slightly larger compact interval. In the prescribed positive-normal convention its actual original second form in coordinates $U,y$, writing $l=II_{UU},m=II_{Uy},n=II_{yy}$, has
\[
 l_*=-D_0^{-1},\quad m_*=0,\quad n_*=p'(y)/D_0,\quad
 D_0=\sqrt{1+w^2+p(y)^2},\quad -\det II_*=p'(y)/D_0^2.               \tag{1}
\]
Indeed $X_{Uy}=0$, and the tangential term in $X_{UU}=x_U^2 X_{xx}+x_{UU}X_x$ makes no normal contribution. The metric is the actual pullback, including its mixed coefficient. The reference characteristic speeds in this radial coordinate are exactly $\pm\sqrt{p'(y)}$. The *whole* rising slope transition, all the way from the actual end of the guard through the maximum to the flat far wing, costs at most
\[
                   \int_A^L\sqrt{p'}\,dy\le\sqrt{(L-A)k}
                             =\sqrt{.2128}<.462 .                        \tag{2}
\]
There is no contribution on either flat angular side at the reference.

The correct upper data on the true shoulder are available on the whole radial interval used here and a little beyond, for $\lambda$ in a fixed neighborhood of 1. For an $x$-side put $\nu=\lambda$. Continue the upper disk by
\[
 C_\lambda(x,y)=(j_\nu(x),h_\lambda(y),\nu W(x)+P(y)/\nu),\qquad
 j_\nu(B)=f_\lambda(B),\quad
 j_\nu'=\sqrt{1+(1-\nu^2)w^2}.                                          \tag{3}
\]
On the bounded $\beta$-interval through $60^\circ$ the radical is uniformly positive on that neighborhood. At the true roof $w=k$ and the physical section flattens with zero curvature; the composition and true disk agree to order two. Every coefficient of the Gram form of (3) agrees directly with $X^*e$. For instance the mixed term is $wp$, and the two diagonals are $1+w^2,1+p^2$. The second form of (3) has zero mixed coefficient and its $l$ stays in the same uniformly nonzero branch as $l_*$ on the chosen radial interval. The lower solution here is the original world map translated by $1.9(\lambda-1)e_z$, including every prescribed lower surface and the portions of the upper quadrant where we choose that lower solution. For the two $y$-axial sides interchange the labels, replace $\nu$ by $1/\lambda$ and use the corresponding other lateral map; opposite outward sides are obtained by the actual horizontal reflections. Only the named shoulder sector is reflected, with the actual roof and marked mast kept in their assigned positions.

## A single true Cauchy curve across the central guard

On $y=0$ the geometry is a planar meridian times the straight horizontal extrusion direction $e_y$. Fix a short open core interval about $U=H/2$ with halfwidth .015. Its distance to either end is $>.504$. Construct a planar unit-speed curve, using the *original* physical arclength of the whole radial section. On the high-$U$ side prescribe the translated original section; on the low-$U$ side prescribe (3) at $y=0$. Their curvatures and arclengths depend smoothly on $\lambda$ in this compact window. Blend the two signed curvature functions with a fixed cutoff within the core, then add three scalar curvature controls with compact supports there. Start the plane frame at the lower side with its true prescribed position and tangent, and integrate the planar curvature/arclength equations through to the upper collar. Variation of a curvature at a point is an infinitesimal endpoint rotation about that point. The three columns in the coordinates of $SE(2)$ are, up to a fixed invertible transformation and choice of integration orientation,
\[
                   \int b_i(v)\,(1,X_1(v),X_2(v))\,dv ,
\]
where $v$ is actual initial arclength and $X(v)$ the actual planar meridian. In this open core its curvature is nonzero. Take three noncollinear points and sufficiently narrow smooth unit bumps about them; the resulting three columns are independent. By the ordinary implicit theorem the three controls choose precisely the required full planar pose on the upper collar continuously and smoothly for all sufficiently small $\lambda-1$, and vanish at the initial phase. Everything outside the core then agrees on open radial intervals with the corresponding genuine maps, not just with their tangent lines. The moving curve is an exact same-speed curve on the actual material labels.

Translate this one plane curve by $y e_y$ over $-A\le y\le A$. It meets both target end pieces throughout that guard and has exactly $g_*$ there. At its positive outgoing edge $m=0$; $a=\log|l|$ on the window is some smooth $a_{\rm in}(U)$ close to $a_*(U,A)=\log|l_*|$. The signed $l$ remains negative. In particular this supplies a special incoming state at the real zero of $p'$; arbitrarily assigned nonzero $m$ is not needed.

## Crossing the infinitely flat *incoming* angular edge

It is important to control both directions relative to a zero of $p'$. The outward energy in R1092, by itself, only gave forward passage when the curvature weight *decreased* to zero. We give the inverse-weight estimate for the newly required increasing side, for these actual data.

Write $D=p'(y)d(U,y)$, $d=D_0^{-2}>0,\ v=m/l,\ c^2=D e^{-2a}$. The Codazzi equations and Gauss equation have exactly R1092(4)'s form
\[
 (\partial_y-v\partial_U)a-v_U=A_1/l,\quad
 (\partial_y-v\partial_U)v-c^2a_U=(B_1-vA_1)/l-D_Ue^{-2a},           \tag{4}
\]
where $n/l=v^2-c^2$ and
\[
 A_1/l=\Gamma^U_{Uy}+(\Gamma^y_{Uy}-\Gamma^U_{UU})v-\Gamma^y_{UU}(v^2-c^2),
\qquad
 B_1/l=\Gamma^U_{yy}+(\Gamma^y_{yy}-\Gamma^U_{Uy})v-\Gamma^y_{Uy}(v^2-c^2).
\]
For the actual graph, $\Gamma^U_{Uy}=\Gamma^y_{Uy}=0$ because $X_{Uy}=0$; both Christoffels $\Gamma^i_{yy}$ are $p'$ times smooth functions of $U,y$ with uniformly bounded $U$-derivatives. This follows by projecting $X_{yy}=p'e_z$ onto the tangent plane and inverting its true nonsingular Gram. The remaining coefficients are smooth and bounded on this compact window.

Put $\gamma=\sqrt{p'},\ h=v/\gamma,\ e=d e^{-2a}$. On a portion beginning at the incoming edge where $\gamma>0$, (4) becomes
\[
 \begin{split}
 a_y&=\gamma h a_U+\gamma h_U+A_1/l,\\
 h_y&=\gamma h h_U+\gamma e a_U-(\gamma'/\gamma)h+
         (B_1-\gamma h A_1)/(\gamma l)-\gamma d_U e^{-2a}.
 \end{split}                                                           \tag{5}
\]
The apparent division by $\gamma$ leaves a smooth bounded expression even at zero: the constant in $B_1/l$ contains $p'=\gamma^2$, its linear term contains $v=\gamma h$, and $v^2-c^2=\gamma^2(h^2-e)$. In fact here every term in the last two source expressions after deleting the damping has a factor $\gamma$, since both mixed Christoffels vanish, $\Gamma^y_{yy}=O(\gamma^2)$ and $A_1/l=O(\gamma h+\gamma^2)$ on bounded sets. No $U$-derivative loses that factor.

Near the incoming edge, $\gamma'/\gamma\ge-C$. To check this for the specified R1088 input, $p'=b(y)/J'(p)$ where $J'(p)$ here means derivative of the smooth strictly increasing scalar $J$ with respect to $p$. The density $b$ is the convolution of a positive constant on its .72 interval with a smooth even probability bump supported on $[-.02,.02]$, chosen strictly positive inside that support. At the left edge the cumulative bump increases; near the right edge it decreases. The logarithmic derivative of $J'(p(y))$ is bounded. On interior compact intervals positivity also gives the required bound. At the outgoing edge the opposite inequality $\gamma'/\gamma\le C$ holds. No polynomial order of vanishing is used.

Here are details of the incoming construction. One may work on a fixed periodic $U$-extension of the compact physical interval (plus small collars) with smooth positive $d$, the reference $a_*$, and the factors multiplying $p'$ in $\Gamma^i_{yy}$ extended as such. Extend the other smooth coefficients and add bounded reference source corrections off the actual interval to keep $a_*,h_*=0$ a solution. These corrections can be chosen to retain the factor $\gamma$ in the second equation: its prescribed reference left side is zero and all of its nondamping right side already contains that factor. The outgoing dependence masks this extension near the physical radial boundaries by comparison there with the known top and lower solutions, as detailed below. Equivalently continue coefficients on a larger interval and restrict to characteristic cones.

Start at $y=A+\delta$, with $h=0,\ a=a_*(U,A+\delta)+a_{\rm in}(U)-a_*(U,A)$, extended smoothly with the phase-small difference on the larger interval. On this positive-$\gamma$ interval the usual local symmetric hyperbolic energy iteration applies. For $j\ge7$ use for the difference from the reference the energy
\[
 \sum_{i=0}^j\int\{ e\,|\partial_U^i(a-a_*)|^2+|\partial_U^i h|^2\}\,dU .
\]
The weights $e,e^{-1}$ stay bounded in a fixed small neighborhood. Mixed highest terms cancel by integration by parts since the $U$-principal matrix in (5) is $\gamma\left(\begin{smallmatrix}h&1\\e&h\end{smallmatrix}\right)$. Weight derivatives are bounded: $e_y$ uses $a_y$ from the first equation, which contains no damping. In a bounded $H^j$ neighborhood, ordinary one-dimensional product estimates bound all commutators by a constant times the difference energy. The differentiated damping contributes $-2(\gamma'/\gamma)\|\partial_U^i h\|^2$, bounded above by $2C\|\partial_U^i h\|^2$ uniformly in $\delta$. The reference has $h_*=0$, so there is no inhomogeneous damping in this difference inequality. Gronwall up to any fixed positive interior station therefore gives uniform phase-small norms and existence all the way to that station for small initial change. No inverse power of $\gamma(A+\delta)$ appears. Also $\|a_y\|_{H^{j-1}}$ is uniformly bounded. Integrating the actual equation with factor $\gamma$ gives
\[
 \|h(y)\|_{H^{j-1}}
 \le C\gamma(y)^{-1}\int_{A+\delta}^{y}\gamma(s)^2\,ds
 \le C' (y-A)\sup_{A<s<y}\gamma(s).
\]
The last inequality uses $\gamma(s)\le e^{C(y-s)}\gamma(y)$. The bound includes the bounded $a_U$ term and products on the chosen interval. Thus the limiting traces are the required $a_{\rm in},0$. Compactness on every strictly positive interior interval gives a classical solution in lower norms; the bound gives continuous traces at the true incoming edge. For differences of two limits, the same symmetric energy one or two orders lower uses a bounded higher derivative of the compared solution, and the *same* nonpositive-up-to-a-bounded-term damping. Start this estimate at $A+\delta'$ and let $\delta'\downarrow0$, using the strong limiting data just established. This proves uniqueness in this regular class and continuous dependence on the small phase. In physical variables $v$ and $a$, (4) also controls the one-sided actual $y$-derivatives at that seam; the zero profile of $p'$, the vanishing mixed Christoffels and $v(U,A)=0$ give the same derivatives as on the extruded guard. Taking a larger finite $j$ if necessary yields strong continuity for geometric two-jets.

On the interior continue by the strict hyperbolic estimate. On the outgoing part $(\log p')'\le C$; the decreasing-weight estimate R1092(5) in $(a,v)$ applies because all appearances of $a$ in the nonprincipal sources enter through $D e^{-2a}$ or $D_Ue^{-2a}$. It gives, through each fixed finite $j$, bounds for $v$ in $H^j$, $a$ in $H^{j-1}$, and $c\,\partial_U^j a$ in $L^2$; (4) then bounds both time derivatives in $H^{j-2}$. The strong limiting traces and the scalar triangular flat equations continue the solution a fixed short way into the saturated flank. Smoothness of the coefficient on the *original zero set* and these estimates have been used; the incoming argument does not suppose strict hyperbolicity at the flat guard.

## Domain of dependence and the actual two-ended patches

For a precise radial extension convention near either end of the $U$-window, extend $w(U)$ on a bounded larger interval with $w_U<0$ bounded away from zero. Define $x_U=-1/w_U,\ W_U=w x_U$ there, consistently with $-W''x_U^2=1$ on the given physical piece. This retains the graph formulas (1),(3), the special Christoffels and the exact upper and lower solutions on the extension for small phase. Take more than one unit of this extension at both ends before any transition to the artificial periodic coefficients used for estimates. All propagation lengths below are strictly less than one half; the extension manipulates neither physical trace.

The characteristic slopes in $U$ are $-v\pm c$. By the phase-small uniform norms and (1),(2), the greatest radial travel through the transition is at most $.462+o(1)$. The comparison with each of the original end solutions has this same limiting speed bound: at $\lambda=1$ each has speed $\sqrt{p'}$; all their coefficient changes are small. On strictly positive intermediate intervals the localized symmetric energy on the usual characteristic cones shows equality wherever the initial data agree on the backwards cone. At the increasing edge the same argument works with (5) on cones with a small strict extra speed and bounded positive symmetrizer. The damping still has its upper sign bound, and shrinking the trace surface to the true guard edge gives zero incoming difference there. On the far side use the outgoing energy and its strong trace. The short true saturated continuation costs $o(1)$ more since its reference and target mixed entry both vanish there. Thus for small common $\lambda-1$ the perturbed core still has a distance $>.02$ from *both* $U=0$ and $U=H$, except for the desired prescribed upper-end change, which is compared with its own actual solution (3). More explicitly the departure from (3) at $y=A$ can start at $H/2-.015$; the departure from the translated reference can start at $H/2+.015$ in the opposite direction. Even after .48 inward propagation neither can reach its respective nearer radial boundary. This argument compares solutions of the same physical Gauss–Codazzi system. It does not identify their ambient positions merely from equality of metrics.

Integrate the actual Gauss–Weingarten equations on the simply connected meridian-by-transition rectangle. Gauss and both Codazzi equations hold, with the real first form and the real connection and $n=(m^2-D)/l$. Anchor the oriented frame and position to the previously constructed curve at $y=A$. Its normal and transverse and angular tangents are the actual guarded ones. Along the low-$U$ collar this frame/position agrees, on the initial angular edge, exactly with (3); the reconstructed second form is already its own one throughout that open collar, so the first-order frame/position system gives (3) there throughout the full angular transition. The same argument on the high-$U$ collar gives the translated original map. Thus those actual full maps extend the construction to the roof, and past the intervening lower radial region all the way to the lower disk, without a seam or a discarded translational period. At the guard edge the prescribed curve data and the incoming solution give the same $l,m,n$, including $n=0$ there, so the full second jets match. The negative angular transition is obtained by the reflection $y\mapsto-y$ of both the true labels and the true world $y$-axis; it meets the *same* symmetric extruded guard rather than a separately selected Cauchy curve. The two ends reach the saturated regions at the actual angular labels $\pm L$. They may continue a short way farther. Reflection of the relevant coordinates, or interchange with the reciprocal change $\nu=1/\lambda$ in (3), gives all four claimed axial sides.

Choose $\epsilon>0$ common to those four sides and the 24 R1092 corners. Place all of them on their reported angular open intervals of that very same initially marked closed sphere. Since the intervening straight saturated gaps have positive length, the short flat flanks may be limited to leave open space between distinct patches. Put them into a *single* closed comparison by extending the small displacements across these gaps, keeping the whole reciprocal upper disk and the whole translated lower half. More explicitly choose a fixed smooth collar extension of the upper/lower displacement jets from each respective true incident disk to the housing in local material charts. On pieces with zero gaps at the roof, the displacement difference from that template has vanishing complete two-jet at the seam. Extend the difference locally from a sector across its angular endpoint in these charts by finite reflection and a fixed smooth angular cutoff in the gap, which preserves this zero jet on all incident labels. Away from the seams ordinary fixed cutoff interpolation suffices. On the disjoint reported exact sectors identify the maps with their genuine maps. Around any junction of roof and flank where a corner sector is used the rigid tile itself furnishes a common smooth extension. The construction is $C^2$-continuous in the phase and tends to the identity displacement uniformly with its two derivatives. Thus the genuine reach margin of the R1092 *whole* reference ($>.03D_0$, with $D_0<17.16$) persists for small phase, including cross-pairs in the interpolated gaps. The initial fixed open grip and moving upper mast remain the real ones. The small interval here has no proved terminal held-to-$D_0$ ratio .2. The reach conclusion gives no finite-angle permission to carry the local estimates up to $\lambda=2.2$.

## The exact condition on a remaining flat flank and a mismatch for these particular intermediate fields

The preceding choice did not ask independently exact pieces to agree on an unexamined curve. To identify the necessary *physical* transfer on the remaining flat cells, take one straight saturated facet, i.e. away from active corner rounding and both $p'$ regions. Its initial map has the form
\[
                        X(s,u)=s\,a+q(u)
\]
with constant nonzero $a$, including the actual affine shear. Write $E=a/|a|$, let $x=|a|s+E\cdot q(u)$ and $v=\int |q'-(E\cdot q')E|\,du$. These coordinates are regular on any of the indicated strictly turning transverse subbands because the axial generator is independent of the meridian velocity. They are true Euclidean material coordinates. Where $l=II_{vv}\ne0$ on an incident side, write $j=II_{xv}/l$. The ruling through $(x_L(v),v)$ departs in direction $(1,-j(v))$. Until any first loss of the nonzero bending chart or exit through a physical boundary, it is the actual straight material/world ruling, with both physical tangent vectors constant along it. For smooth fields this follows from $n=m^2/l$ and the flat Codazzi equation $j_x-j j_v=0$, followed by Gauss–Weingarten. For the special rigid incident trace used below one does not need differentiability of $II$.

For example, if it reaches a far transverse graph $x=x_R(v')$ at $t$, the traces in space must obey
\[
 \begin{split}
  &v'=v-tj(v),\qquad x_L(v)+t=x_R(v'),\\
  &F_R(v')=F_L(v)+t\,(F_{x,L}-j(v)F_{v,L}),\\
  &F_{x,R}(v')=F_{x,L}(v),\qquad F_{v,R}(v')=F_{v,L}(v).
 \end{split}                                                            \tag{6}
\]
The tangent conditions matter even if a comparison happens to hit the right spatial endpoints.

In particular consider the gap on the $+x,+y$ saturating flank between the end of the just-constructed $p'$ sector and the first R1092 rounded vertex sector. In an open interval about the *native* upper-quarter angle $\beta=75^\circ$, the axial-side construction gives the translated reference: this angle lies past $60^\circ$, on the prescribed high-$U$ side. The neighboring R1092 corner has the actual upper tile's proper rigid pose throughout its whole upper quadrant. On the straight saturated facet these radial sections are nonstraight, since $W''<0$. Projection orthogonal to the constant angular direction $a=(0,1,k)$ does not straighten the meridian: the $x,z$ section has nonzero signed curvature, and projection from that plane to $a^\perp$ is nonsingular. The left translated reference therefore gives $j=0$ and $l\ne0$ on this open interval. Each true generator, parallel to $a$, reaches the near edge of the rounded vertex keeping its radial upper angle. More precisely in the one-active seed column the second horizontal inequality first switches on at a label depending continuously on this angle; until that switch the offset map has exactly the single-support planar section extruded in $y$, including the subsequent affine shear. The angular extent is positive by the R1092 cutback and rounding margins. Thus its full segment at each fixed $v$ belongs to the developed facet up to that edge.

Here is a direct $C^2$ justification of rigidity along this segment for *these* incident data. In the true developed coordinates, take a constant ambient height $h=e\cdot F$ with $h_{vv}\ne0$ on a short interval of the given transverse section. Then $\det D^2h=0$, because the intrinsic coordinates are Euclidean and the rank of $II$ is at most one. With $p=h_v$, the partial Legendre height $h-pv$ has second $x$-derivative zero. The translated reference has $h_*(x,v)=\alpha x+b(v)$, so each $p=b'(v)$ and the Legendre initial value and $x$-slope on the given edge are fixed. The affine-in-$x$ Legendre solution gives precisely the same height on the forward neighborhood. Take three independent nearby $e$'s, by restricting to a smaller transverse subinterval so the relevant second derivatives stay nonzero. Resulting local equality continues along every compact subsegment of the ruling: at a first departure the received jet is still the actual reference jet with nonzero transverse curvature, hence precisely the same local Legendre argument applies across the reaching constant-$x$ section. One can equivalently march in a narrow interval of the reference $p$'s, or take nested subintervals reaching a fixed interior generator. Continuity gives the actual facet endpoint trace. This local method requires no differentiability of $II$.

But the upper tile maps $a=(0,1,k)$ to $(0,h_\lambda'(L),k/\lambda)$. For $\lambda>1$ this differs from $a$, whereas the specified lower pose on the other side is only a translation. The required tangent in (6) is different. Consequently these particular intermediate axial and corner prescriptions cannot simply be fitted together by an exact isometry of that unchanged straight gap, however one fills its interior. The full strong-$C^2$ comparison above was smooth interpolation there and paid no exact metric claim in that gap. This test does not exclude different endpoint traces, a different positive-curvature corner solution, a new initial gap with genuine curvature, or all exact completions with only the two original disks specified. Nor does it give a $10^{-6}$ exclusion. Its force here is to identify an actual outgoing *function* that must be changed in the remaining global construction, while retaining the genuine common guard-to-eight-slope-transition part just solved.
