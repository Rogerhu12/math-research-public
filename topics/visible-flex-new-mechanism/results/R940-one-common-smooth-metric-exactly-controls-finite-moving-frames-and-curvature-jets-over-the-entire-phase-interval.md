# One common smooth metric exactly controls finitely many moving frames and their free curvature jets over the entire phase interval

**Proved, nonlinear and local in the requested changes.** In a regular negative substrip of a [moving exterior collar on the initial U sphere](R940-a-closed-thick-initial-U-sphere-carries-exact-moving-exterior-collars-on-all-four-sides-of-both-unchanged-disks.md), take the interior slice $s=b$ of the [two-speed calculation](R940-two-actual-negative-curvature-characteristic-families-control-entire-phase-functions-at-finitely-many-stations.md) and finitely many distinct interior stations $w_\ell$. Fix any integer $q\ge0$. At each station one can prescribe independently the following **smooth functions of the entire phase** $\lambda\in I=[.02,1]$, in a neighborhood of the original functions in the smooth topology:

* the position and oriented orthonormal frame;
* the entries $b_{ww},b_{sw}$ of the second fundamental form and all their transverse derivatives through order $q$.

There is one phase-independent metric for each such prescription. Its change on the moving strip is only in $g_{ww}$, is supported strictly before $b$ in disjoint small interior boxes, and is zero near the receiving stations. The immersion and metric are unchanged on the incoming side. The new fields are exact isometries, depending smoothly on phase here. In particular the prescription is **not** just a tangent vector, an approximation on a finite phase net or the exact satisfaction of finitely many phase moments. No size of a neighborhood uniform in the number of stations or derivative orders is asserted.

Use the receiving slice as a free end locally; one cannot infer smooth continuation of arbitrary such data through the subsequent elliptic region. We explain the material truncation and initial closed surface below.

The proof uses [R. S. Hamilton, *The inverse function theorem of Nash and Moser*, 1982, Part II, Corollaries 1.3.7–8, and Part III, Theorem 1.1.3](https://www.ams.org/journals/bull/1982-07-01/S0273-0979-1982-15004-2/S0273-0979-1982-15004-2.pdf). Compare his Part III, Theorem 3.2.3 for extending one boundary on a negatively curved annulus. Here an extra requirement is to control outgoing data for infinitely many embeddings by **one** material tensor. We verify the smooth tame splitting for this requirement.

## Unknowns on shrinking strips

Take one station, write $a=b-\epsilon$, and use $t=(s-b)/\epsilon$, $x=(w-w_\ell)/\epsilon$. Use a closed trapezoid $-1\le t\le0$, $|x|\le L_0-L_1 t$ where $L_1$ strictly exceeds all absolute characteristic speeds on the extended chart, $L_0$ is sufficiently large compared with $1+L_1$, and $\epsilon>0$ is sufficiently small. All backward characteristics stay in the trapezoid. Choose disjoint trapezoids when there are several stations. The analytic base immersion is $Y$. Take as unknowns

1. $Z=Y+V$ with $V$ smooth jointly on the trapezoid times $I$ and flat to all orders on its incoming face;
2. an arbitrary smooth real function $p(t,x)$ on the trapezoid, independent of phase. Its effective material action is $R=\epsilon^{-1}\chi p$ with fixed cutoff $\chi$ supported in the interior, away from both time faces, equal to one on the control charts used below.

The map sends these to the symmetric tensor
$$
 \tfrac12\big((dZ)^TdZ-(dY)^TdY\big)-R\,dw^2
$$
(flat on the incoming face), and to the indicated station functions of $Z$. Here $d$ differentiates in material coordinates only. Take the oriented frame given by normalizing $Z_w$, the surface normal and their oriented completion, in local rotation coordinates relative to the base frame. Use actual normal components $b_{ij}$ in unscaled coordinates. These function spaces are tame: straighten the trapezoid to a rectangle and use the extension construction of Hamilton in each variable, bounded in each $C^j$ norm separately. For flatness at only the incoming face take the double across that face, extend a flat function by zero and project by identity minus the extension of the restriction to the opposite half. This is a tame direct summand on the double, not a claim about complementation inside the original half. The displayed map is smooth tame by differentiation, restriction, products and smooth finite-dimensional operations on a neighborhood of immersions.

## Derivative at an arbitrary nearby pair

Use the Christoffel symbols of $Z$ and write $L=b_{ss}$, $M=b_{sw}$, $N=b_{ww}$. For the unknown variation $W$ put $P=Z_s\cdot W$, $Q=Z_w\cdot W$, $U=(P,Q)^T$, $\gamma=\mathcal N\cdot W$. To produce a specified symmetric tensor $H$ in the derivative let $B=H+\dot R\,dw^2$. Direct differentiation gives
$$
 \gamma=(Q_w-\Gamma_{ww}\cdot U-B_{ww})/N,\qquad
 P_s=\Gamma_{ss}\cdot U+L\gamma+B_{ss},\qquad
 Q_s=-P_w+2\Gamma_{sw}\cdot U+2M\gamma+2B_{sw}.
$$
These covariant components require no Fermi assumption at a trial immersion. The principal matrix of $U_s=A U_w+\cdots$ and the control vector are
$$
 A=\begin{pmatrix}0&L/N\\-1&2M/N\end{pmatrix},\qquad
 v=(-L/N,-2M/N)^T,\qquad \det(v,Av)=-(L/N)^2 .
$$
At the analytic base the speeds are exactly those of the two-speed calculation since $b_{ww}=r^2 N_{\rm unit}$ and $b_{sw}=rM_{\rm unit}$. Thus $N,L$ are nonzero, both characteristic input coefficients are nonzero, the speeds have disjoint ranges and each speed has phase derivative bounded away from zero. All persist on a neighborhood in finitely many norms. If needed extend $Z-Y$ a little beyond $I$ by the fixed smooth extension operator, with the base itself extended analytically.

First solve the two transport equations with $\dot R=0$, zero incoming data and arbitrary $H$. Recover $W$ from its components. Flatness of $H$ and the equations give flatness at the incoming face. Subtract this solution's station outputs. This step depends smoothly tamely on $(Z,H)$; transport estimates used here and below are detailed in the next section.

For the remaining problem $H=0$ and $\dot R=0$ near the receiving face. Given the station targets for the derivative, it is enough to be able to prescribe all $w$-jets of $U$ of orders $0,\ldots,D=q+3$ there. In fact $P,Q,Q_w$ give the three position components. The in-plane rotation uses $P_w$ with nonzero factor after the position is fixed (differentiate $Z_s\cdot W$ in $w$ and use zero metric variation). The two normal rotations use $\mathcal N\cdot W_w,\mathcal N\cdot W_s$, whose leading terms are
$$
 Q_{ww}/N,\qquad (-P_{ww}+2(M/N)Q_{ww})/N.
$$
This follows by differentiating $\gamma$ and substituting the equation for $Q_s$. Frame changes and these components are equivalent because the tangent Gram variation vanishes. The variations of $b_{ww},b_{sw}$ have the same leading pair with one more $w$ derivative, by differentiating the normal components and subtracting terms of lower order. The same holds successively for the $q$ derivatives. All conversions are smooth tame triangular isomorphisms at each phase. This leaves the problem of assigning the $2(D+1)$ functions of phase in $U$ jets.

## Smooth transport and the gain at a switch

Use a smooth diagonalization $T A T^{-1}=\operatorname{diag}(c_i)$ and variable $TU$. In scaled coordinates the lower-order matrix has an $\epsilon$ factor, while for $\dot R=\epsilon^{-1}F$ the source is $Tv F$. Include the diagonal zero-order term in scalar transport. Write $X_i(t;y,\lambda)$ for the foot on the $i$-th branch, starting at $x=y$ on the top, with derivative $-c_i$. Station jets can equivalently be taken in $y$ for $TU$ at $y=0$, by invertible triangular conversion.

For an arbitrary smooth source, homogeneous propagation between any two times on the trapezoid consists of direct evaluations on the two characteristics and integration between them against a smooth kernel up to both edges. For the scaled control this gives, component by component, direct terms
$$
 \int A_i(t,y,\lambda)F(t,X_i(t;y,\lambda))\,dt
$$
and tails of the form
$$
 \int\!\int_{X_-(t;y,\lambda)}^{X_+(t;y,\lambda)}
       K_i(t,y,\lambda,z)F(t,z)\,dz\,dt .                 \tag{1}
$$
The direct amplitude at $\epsilon=0$ is $(Tv)_i$ at the base station; the tails contain at least one off-diagonal factor. Both representations apply before prescribing $F$.

Here are explicit regularity details for this assertion. Expand by the number $m\ge1$ of switches as in the [two-front kernel](R940-the-two-analytic-propagation-fronts-control-a-whole-window-of-transverse-labels-and-all-phases.md). Split the two total leg lengths $u,v$ among their $r_+,r_-$ legs by unit simplex parameters. At fixed total time the foot $z$ has derivative $c_+^0-c_-^0+O(\epsilon)$ with respect to $u$ in the scaled variables, uniformly over all itineraries, including zero leg lengths. This follows by differentiating each leg with its fractional duration: the absolute derivatives of the durations sum to at most two, all speeds differ from the frozen ones by $O(\epsilon)$, and the spatial and time derivatives of the scaled speeds are $O(\epsilon)$. Use smooth coefficient extensions just outside the trapezoid for endpoint differentiation. The change from $u$ to $z$ is thus smooth with a uniformly bounded inverse derivative, including at coincident times by using $(u+v,z)$ as coordinates. The density factor is $u^{r_+-1}v^{r_--1}$ before the Jacobian. This gives (1) by summing; the two integration endpoints do not depend on the simplex parameters.

For precision about tameness, with low coefficient norms bounded, each fixed output norm of order $j$ of a term in the density is bounded before simplex integration by
$$
 C_j^{m+1}(1+m)^{C_j}
       (1+\|Z\|_{j+c})
$$
for a fixed shift $c$ independent of $j,m$ (constants may use the fixed strip). The same estimate with an additional sum of high norms of the directions holds for any fixed number of parameter variations on bounded low norms, increasing $c$ by a fixed amount per variation. To see the derivative count, write the characteristic flow as the integral equation along the successive legs rescaled to unit intervals, with each right side multiplied by its duration. The first variation of the evolving point has scalar propagator bounded by the exponential of a constant times the sum of absolute durations. Higher derivatives satisfy that same linear equation with chain-rule products of lower derivatives. In each factor differentiated $l$ times in its arguments charge $(l-1)_+$ derivatives above first order; a product for the $j$-th derivative of a composition has total charge at most $j-1$, by adding the charges of the inner derivatives to that of the outer one. Duration parameters are linear with bounded summed derivatives. Induction and interpolation between bounded low and high norms therefore give the bound with a single high norm, also for the inverse foot by implicit differentiation with its first derivative separated from zero. The coefficients use at most three derivatives of $Z$, and the change-of-variable Jacobian costs one additional differentiation. Products of switch coefficients cost at most $m^j$ choices of differentiated factors; derivatives of the powers of the durations likewise cost only polynomial factors at each order. Parameter variations are counted as extra derivatives by using affine parameter lines in $Z$. This proves the asserted bounds, allowing fixed extra low derivatives for interpolation. The simplex volumes $1/((r_+-1)!(r_--1)!)$ make all these estimates summable. Direct terms obey the same estimates without the sum. For a general source integrate over the initial time, with smooth variable limits at intermediate slices; this proves the earlier smooth tame transport assertion by the same product and composition estimates.

The relevant gain is particularly simple: at fixed $t,z$ the scalar $F(t,z)$ does not depend on $y$ **or on phase**. After $j\ge1$ derivatives in $y,\lambda$ the tails in (1) require at most $j-1$ derivatives of $F$ at their endpoints and no derivatives on the interior. There is no such gain for the direct evaluations.

## A right inverse smooth tame on a single neighborhood

Use $\xi_i(\lambda)$ equal to the **original** speed at the station in each branch. These are fixed coordinate charts. For $t$ in a fixed compact subinterval of $(-1,0)$ the two maps $\lambda\mapsto X_i(t;0,\lambda)$ have disjoint ranges and are diffeomorphisms onto their images, also with a small extension. Write $\Lambda_i$ for the actual inverse on these charts. Choose smooth $a_h(t)$ supported in this subinterval with
$$
 \int a_h(t)(-t)^{-d}\,dt=\delta_{dh},\qquad 0\le d,h\le D,
$$
by weighted Gram inversion. Take
$$
 F(t,x)=\sum_{h=0}^D a_h(t) f_{ih}(\xi_i(\Lambda_i(t,x)))
$$
on the two charts, zero elsewhere. The unknowns $f_{ih}$ are functions on the fixed intervals $\xi_i(I)$ with the first $h$ initial data $f_{ih}^{(l)}=0$, $0\le l<h$, at the left endpoint. Extend each smoothly by the fixed linear extension and taper strictly within the extended chart. This is bounded at every finite order separately and matches the full jets on the original intervals. The cutoff $\chi$ in the map is one on all these supports for nearby $Z$. This construction of $F$ is smooth tame, by the same flow estimates and inversion of one-variable diffeomorphisms with derivative bounded away from zero. It is **one function of material coordinates**.

Denote by $B_Z f$ the receiving $(i,d)$ jet of $TU$ as a function of $\xi=\xi_i(\lambda)$ for this input. For a single fixed $j_0>D+2$ use $C^{j_0}$ on the unknowns and $C^{j_0-d}$ on the respective output rows. At the frozen limit the operator is
$$
 (B_0 f)_{id}=v_i^0 f_{id}^{(d)}(\xi),\qquad v_i^0=(Tv)_i^0\ne0 .
$$
It is an isomorphism by integration with the prescribed constants. At the base the error in this operator norm is $O(\epsilon)$ as in the two-speed calculation. This estimate persists with an additional arbitrarily small error on a neighborhood in finitely many norms. To check the highest derivatives, note that on each actual direct foot at $y=0$ the function argument is **identically** $\xi$, independent of $t$. Its first $y$ derivative tends to $(-t)^{-1}$ and higher ones to zero with all required fixed phase derivatives as the strip shrinks at the base. Small changes of $Z$ preserve the corresponding bounds. For the tails use (1) and the small factor $\epsilon$ in their kernels. Thus there is no appeal to norm continuity of translations of the highest derivative. Fix $\epsilon$ small and the neighborhood so the low inverse is uniformly bounded by the Neumann series.

We now keep this same strip and neighborhood for *all* higher norms. The direct terms in row $(i,d)$ are ordinary differential operators of order $d$ in $\xi$ on the functions $f_{ih}$. Their leading row is
$$
 B_{idh}^{\rm top}(\xi)=\int A_i(t,0,\lambda)a_h(t)
 \left(\left.\partial_y[\xi_i(\Lambda_i(t,X_i(t;y,\lambda)))]\right|_{y=0}\right)^d dt .
$$
For each $i$ this square matrix in $d,h$ is uniformly invertible by closeness to $v_i^0$ times the identity. Given smooth right side $g$, differentiate row $(i,d)$ exactly $j-d$ times, $j>j_0$. The unknown derivatives of order $j$ occur only with this matrix; the remaining direct terms and (1) use at most $j-1$. This argument works first in distributions in the open interval when $f$ is only $C^{j-1}$: the right sides after moving lower terms across are continuous through both endpoints, hence the recovered derivatives extend continuously. Induction proves smoothness. No smallness condition depending on $j$ has been imposed.

For clarity, denote the maximum function norm by $|f|_j$ and the shifted row norm by $[g]_j=\max_{i,d}\|g_{id}\|_{j-d}$. The lower terms just described have bounds
$$
 C_j\big(|f|_{j-1}+(1+\|Z\|_{j+c'})|f|_{j_0}\big)
$$
with $c'$ fixed, depending on $D$. Indeed the finitely many direct coefficients, including the leading matrix, are smooth tame functions of $Z$ with a fixed shift. When at least one derivative hits a leading coefficient, count that derivative in its low norm and apply the product inequality with the remaining derivatives. Lower differential orders already have the spare derivative. For each endpoint term in (1) take the first derivative producing the endpoint separately, then apply the product and composition inequality to the remaining at most $j-1$ derivatives, with $F$ obtained by composing $f$ with the inverse chart. For the interior terms only the kernel is differentiated. These bounds follow also by interpolation of the chain-rule products: a factor with $l$ derivatives on $f$, $j_0<l\le j-1$, uses fraction $(l-j_0)/(j-1-j_0)$ of its high norm, and the other coefficients need at most $j-l$ additional derivatives; allowing one coefficient derivative in the low norm leaves the complementary interpolation fraction. For $j=j_0+1$ use only the low norm of $f$. Enlarge the fixed low bound on $Z$ as necessary. The inverse of the top matrix is bounded in order zero. Induction from the low inverse gives
$$
 |B_Z^{-1}g|_j\le C_j\big([g]_j+(1+\|Z\|_{j+c'})[g]_{j_0}\big).
$$
This is a tame estimate on bounded low sets. Smooth dependence follows from the difference identity
$$
 B_{Z'}^{-1}g'-B_Z^{-1}g
 = B_{Z'}^{-1}\left(g'-g-(B_{Z'}-B_Z)B_Z^{-1}g\right).
$$
It first gives continuity in the smooth topology, then by difference quotients the derivative formula with $B_{Z'}^{-1}$ replaced at the limit by $B_Z^{-1}$. Iteration gives smooth tame derivatives since the direct operator family is smooth tame and each derivative uses finitely many such compositions. The count of lost derivatives can depend on the number of parameter differentiations but not on the norm index.

Take $\dot p=F$ and add the recovered $W$ to the previous solution for $H$. This gives a smooth tame family of right inverses for the **full derivative at all nearby pairs**. Independent trapezoids use a finite product of the same construction. Hamilton's surjective inverse function theorem now gives a local smooth tame section through the base, with tensor output set identically to zero and station outputs as prescribed. The resulting metric is positive by closeness.

## Exact gluing and its limits

At the bottom the fields agree to every order. Near the sloping sides the entire backward cones avoid the compact control supports, by the choice of $L_0$ and the speed bound. There the difference of the two exact immersions solves the *homogeneous* linearized metric equation at their midpoint, because Gram is quadratic. This midpoint remains in the same strictly hyperbolic neighborhood. Zero incoming data and the transport equations prove the difference vanishes on these side neighborhoods. Thus the construction really glues to the old moving material along these three sides. At the receiving side the prescribed data and perturbed field are retained; no spatial cutoff is used to claim an outgoing isometry.

One may take the moving material up to this slice on the affected subarc, turning its free edge back into the old exterior collar in the unchanged side neighborhoods and keeping the old collar elsewhere. It still surrounds the whole original disk, since the trapezoids lie strictly outside the original perimeter. To close the **initial phase only**, extend the small position difference across the free edge by a bounded smooth extension with cutoff inside the original larger chart. Choose the controls close enough for the extension to remain arbitrarily small in $C^2$. The [initial-sphere stability argument](R940-a-closed-thick-initial-U-sphere-carries-exact-moving-exterior-collars-on-all-four-sides-of-both-unchanged-disks.md) applies with the strict margins there (one can start the base construction with a slightly higher radius than $.975$ and slightly smaller diameter than $9.741$). It keeps $D_0<9.741$, initial reach at least $.975$, and the ordered ball bounds at $.975$ on the claimed moving pieces. The initial induced metric extends the controlled one; both terminal hard witnesses are unchanged. The full complementary isometry through all phases remains required, and finite station control does not imply control of a whole outgoing edge in a uniform norm.
