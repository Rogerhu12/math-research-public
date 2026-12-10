# A scalar Dirichlet potential and two estimates for the measured mixed data

Use either actual positive rotational disk on a fixed strictly positive cut near its true root. Write $\ell$ for arclength outward from the pole, $g=d\ell^2+w^2d\theta^2,\ K=-w''/w>0$. Use the positive choice of the shape $S$, with coefficients $A,B,C$ in the orthonormal meridian-angular frame. We describe the exact nonlinear scalar Dirichlet problem for the boundary mixed row. We obtain a uniform all-disk comparison with the rotational solution and a uniform positive lower bound for its **radial** curvature at the rim for the actual south and north loads. Constants here may depend on the fixed positive cut. We also exhibit the southern upper barrier and the exact capacity that must be paid by a northern large-slope barrier.

## Two scalar equations with the same solutions

The vector $V=w\partial_\ell$ satisfies $\nabla V=w'I$, including through the regular pole. Symmetry and Codazzi imply $II(V,\cdot)$ is closed. Normalize its primitive $T$ by $T(0)=0$. Then
$$
 T_\ell=w A>0,\qquad T_\theta=w^2 B .
$$
Choose $u=\int d\ell/w^2$ with its arbitrary additive constant fixed, so $u\to-\infty$ at the pole. Set $a(u)=K w^4,\ W(u)=w'/w,\ P=T_u=w^3A,\ Q=T_\theta$. Gauss gives $H=(a+Q^2)/P=w C$. The remaining Codazzi equation is precisely
$$
                 \partial_u[(a+T_\theta^2)/T_u]-T_{\theta\theta}
                         =W T_u .                                  \tag{1}
$$
Indeed $(wC)_\ell-B_\theta=w'A$. The other Codazzi row is the closed-primitive equality. Conversely any regular-at-the-pole solution of (1) with $T_u>0$ gives a full positive Gauss–Codazzi tensor by these same formulas; on the disk it integrates to an isometric immersion. Its prescribed mixed row determines $T_b(\theta)=c_b+f(\theta)$ up to an additive constant, with $f'=w_b^2 B_b$, of zero period for the dihedral data.

Use $t=T$ as a coordinate and invert to $u=u(t,\theta)$ on the cylinder with upper graph $t=T_b(\theta)$ and lower pole value zero. If $F'(u)=a(u)$, (1) becomes
$$
             [F(u)]_{tt}+u_{\theta\theta}=W(u),\qquad
             W'(u)=-w'^2-Kw^2<0.                                  \tag{2}
$$
For example differentiating the inverse map gives
$u_{\theta\theta}=-T_{\theta\theta}/P+2Q P_\theta/P^2-Q^2P_u/P^3$.
The inverse equation is uniformly elliptic on any compact range of $u$ in the positive cap, even if the radial derivative of the inverse tends to zero. The behavior at the pole and the free constant of the upper graph are part of the problem. This scalar equivalence by itself supplies neither positive radial derivative at a limiting edge nor physical matching of the other entries.

## Comparison on the full material disk

If $T_1,T_0$ are two smooth positive solutions, take $d=T_1-T_0$. Average
$$
 k=w^2(a+Q^2)/P^2,\qquad h=2wQ/P
$$
on the straight segment of their two pairs $(P,Q)$, at each point separately. Differencing (1) and returning to the material metric gives
$$
 k\,\nabla^2_{\ell\ell}d-h\,\nabla^2_{\ell\hat\theta}d+
 \nabla^2_{\hat\theta\hat\theta}d+
 k_\ell d_\ell-h_\ell d_{\hat\theta}=0 .                         \tag{3}
$$
A hat denotes the angular *unit* vector. In detail the derivative in $\ell$ is
$\partial_\ell(kd_\ell-h d_\theta/w)$; completing the angular and mixed Hessians adds exactly the material connection terms in (3). Each principal matrix has positive determinant $w^2 a/P^2$ before averaging, so positivity is preserved. Near the pole all symmetric positive regular tensors have $A,C=\sqrt{K(0)}+O(\ell), B=O(\ell)$. Writing intermediate $P,Q$ as $w^3 A_s,w^2 B_s$ shows $k\to1,\ h\to0$ and $k_\ell,h_\ell$ bounded. The coefficients in an ordinary Cartesian pole chart are uniformly elliptic with bounded drift. The smooth potential difference extends through the pole, with differential zero there, and the equation holds there with the limiting principal part. The strong maximum principle therefore applies on the whole disk. In particular its upper and lower bounds are the extrema of its boundary values. This recovers uniqueness for a common mixed row (the difference has constant boundary, so is that constant everywhere and vanishes at the pole), compatibly with the prior boundary-line index proof.

Taking rotations of a single reference and passing to difference quotients shows that $T_\theta$ is bounded between its boundary extrema and zero. Reflection also gives the corresponding sign test on each mirror sector. In particular the complete weighted mixed entry $w^2B$ is controlled by its rim values.

For the positive rotational solution write $T_*$; its shape is $C_*=q/w,\ A_*=Kw/q$, $q=\sqrt{1-w'^2}$. Thus
$$
              T_*(\ell)=\int_0^\ell w\,d(\arccos w').
$$
Comparison with $T_*$ controls the unknown constant in $T_b=c_b+f$, since $T-T_*=0$ at the pole and its boundary values have both weak signs. More specifically, for every $\theta$ and $0<\ell_0<\ell_b$,
$$
 \Delta T_*-\operatorname{osc} f
 \le T_b(\theta)-T(\ell_0,\theta)
 \le\Delta T_*+\operatorname{osc} f,\qquad
 \Delta T_*=T_*(\ell_b)-T_*(\ell_0).                              \tag{4}
$$
The unknown additive constant cancels without costing twice the oscillation.

## Positive rim slope and one-sided barriers

Suppose $T_*(\ell_b)>\operatorname{osc}f$. This condition is open under changes of the cut and holds on the whole path from zero load to $f$ by scalar multiplication. Choose $\ell_0>0$ with the lower bound in (4) at least $\delta>0$. On the fixed closed annulus $u_0\le u\le u_b$ use
$$
    T^{\rm cmp}=T_b(\theta)-\int_u^{u_b}p(v)\,dv,\qquad p>0 .
$$
The left side of (1) less the right side on this test is
$$
 E=\frac{a'}p-\frac{(a+f'^2)p'}{p^2}-f''-Wp .                     \tag{5}
$$
Here $a'$ means $d a/du$. Positive $E$ gives an upper solution; this follows either at first interior contact or by taking the elliptic difference operator as for (3). Choose $p=p_b\exp[C(u_b-u)]$ with $C$ large enough that $a'+Ca\ge1$ throughout this strictly positive cut annulus. Then $E>0$ for sufficiently small $p_b>0$, uniformly whenever $f$ and its first two derivatives are bounded. Also $\int p<\delta$, so the upper solution dominates at the inner edge by (4) and agrees at the outer edge. Comparison and differentiation at the common boundary give $T_u(u_b,\theta)\ge p_b$. Thus a rim degeneration with radial curvature tending to zero is excluded for all such mixed data.

When $W>0$ on an entire outer test annulus one also has the reverse bound. Use a constant $p=P_0$ large enough to make $E<0$ and $\int p>\Delta T_*+\operatorname{osc}f$. The lower solution gives $T_u(u_b,\theta)\le P_0$. In particular if (4) pays the lower-slope hypothesis on the south disk and its strictly positive $w'$ is retained, both rim principal curvatures stay bounded on each fixed cut and on the full homotopy of smooth prescribed mixed rows: $A=P/w^3,\ B=f'/w^2,\ C=(K+B^2)/A$. The existing positive trace maximum and the smooth shear boundary chart then give continuation there. For clarity, the trace maximum transfers the rim curvature bound to the whole disk. The positive minimum of $K$ gives a lower eigenvalue bound, and the regular elliptic Codazzi system with the prescribed smooth mixed row has the same boundary regularity and compactness as the existing [positive cap charts](R634-complete-threefold-positive-disks-for-the-nonlinear-middle-traces.md). Its inverse at every regular positive solution gives openness; these bounds give closedness. The full prescribed mixed coefficient on a fixed disk still leaves the other physical Cauchy entry to be compared.

On the north actual rim, the original scaled mixed coefficient has $|P_{\rm old}|<.22564,\ w_b<1.728$. On a full mirror half-sector $\operatorname{osc}f\le(\pi/3)1.728(.22564)<.409$, and reflection repeats its range. In north pole-to-boundary orientation $w'_b<-.230,\ w_b>1.44,\ell_b<2.73$ by the [physical Gauss sheet estimate](R634-one-gauss-sheet-between-the-two-actual-folds.md) and the polar length bound. On the interval of slopes $[0,.1]$, $w\ge w_{\max}-.1\ell_b>1.167$; on $[-.230,0]$, $w\ge w_b>1.44$. Therefore
$$
  T_*(\ell_b)>1.167\arcsin(.1)+1.44\arcsin(.230)>.451>.409 .
$$
All these inequalities are strict and persist at sufficiently near positive cuts of the smooth incoming collar. They give the northern positive lower radial curvature bound on each such cut. For its upper bound $W<0$ near the northern rim, so a constant large test fails (5). On a strip with affine angular boundary data of slope $m$ an exact comparison ansatz has
$$
 p=(a+m^2)/\sqrt{C_0-w'^2-m^2/w^2}.
$$
This follows by integrating $([(a+m^2)/p]^2)'=2W(a+m^2)$, using $({-w'^2})'=2Wa,\ (-1/w^2)'=2W$. It describes the finite distance available to a steep northern barrier. Curved angular data require the $f''$ term of (5) or a different comparison.

On the south the same actual half-sector estimate gives $\operatorname{osc} f<(\pi/3)1.004(.57610)<.606$. The positive-barrier criterion above is correspondingly $T_*(\ell_b)>.606$.


On an entire positive cap with $w'>0$, the rotational integral also admits a lower bound using just the total meridian length $L$:
$$
 T_*(\ell_b)\ge w_b\{\arccos(w'_b)-\arccos(w_b/L)\}.
$$
Indeed integrate by parts with independent variable $w$, then apply Jensen to the concave increasing function $y\mapsto\arccos(1/y)$ and $\int_0^{w_b}dw/w'=L$. In the actual normalization $w_b>.998,\ w'_b<.065$, the sufficient meridian upper bound $L<1.60$ already gives $T_*(\ell_b)>.60726$. Equivalently the integrated positive curvature angle on the original southern spherical part can supply the same test directly.

For a northern lower barrier there is a scalar one-dimensional test retaining the improvement from a decreasing $a$ near a simple turn. Let $M_1=\|f'\|_\infty,M_2=\|f''\|_\infty$. Beginning at the rim with $R_b>0$, integrate $R=1/p$ backwards by
$$
 D=W/R-M_2-a'R,\qquad
 R'=D/a\quad(D\le0),\qquad R'=D/(a+M_1^2)\quad(D\ge0).
$$
On any interval where $R>0$ this makes (5) nonpositive at all angles. If $\int_{u_0}^{u_b}du/R>\Delta T_*+\operatorname{osc} f$ the lower barrier is paid. The choice of denominator takes the worst angular slope for the actual sign of $R'$. On the negative-derivative branch $Y=aR$ satisfies $Y'=Wa/Y-M_2$, which keeps the cancellation between the steep slope of $a$ and the incidence term. This gives a single ODE inequality to price with the actual northern data.

Finally, for bounded families of smooth prescribed $f$ with the strict gap in (4), the inverse functions $u(t,\theta)$ are smoothly precompact up to their complete upper graph in a strip of uniform positive height (use a slightly thinner closed strip at the end). Indeed the gap shows $u\in[u_0,u_b]$ when $0\le T_b(\theta)-t\le\delta$. Equation (2) is a scalar uniformly elliptic divergence equation there, with coefficient matrix $\operatorname{diag}(a(u),1)$ and smooth bounded $W(u)$. Translate by the bounded constants of the boundary graphs and use the uniform smooth bounds for their profiles when flattening; the Dirichlet datum is constant. Boundary and interior Hölder estimates give a positive uniform Hölder exponent for $u$; divergence Schauder estimates then give $C^{1,\alpha}$ locally up to the upper graph, and successive differentiation gives all fixed higher orders for smooth uniformly controlled data. On a northern cut where $W(u_b)\ne0$, the nonnegative derivative $u_t$ in a limit is positive in the interior of this strip, by its linear equation $(a(u)u_t)_{tt}+(u_t)_{\theta\theta}-W'(u)u_t=0$ and the strong minimum principle (or Harnack). An identically zero derivative would make $u$ a function of angle alone; the constant graph values on its entire upper edge force $u\equiv u_b$, contradicting $W(u_b)\ne0$. If the derivative vanishes on the upper graph, $u_\theta=-f'u_t=0$ there and $(u_t)_\theta=-f'(u_t)_t$ at the nonnegative minimum. Twice differentiating $u(T_b(\theta),\theta)=u_b$ and using (2) gives exactly
$$
                 u_{tt}=W(u_b)/(a(u_b)+f'(\theta)^2)
$$
at that point. Thus the remaining northern large-slope degeneration at a fixed cut is a well-defined scalar critical point with this prescribed second derivative.
