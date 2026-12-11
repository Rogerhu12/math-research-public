# Smooth positive collars with the same full differential density

The [simultaneous full-circle result](R634-one-pair-of-real-radial-controls-with-dense-spatial-and-angular-differentials.md) holds with **smooth** radial profiles on the positive shoulders, including agreement of every available metric jet with the original smooth positive pieces at the entry and with the round disks at the exit. The spatial and turning differential density still uses just smooth radial variations of compact support and zero slope integral in any sufficiently short terminal interval. The base shoulders can even be arranged in the indicated class in arbitrarily small fixed finite smooth neighborhoods of an already regular profile with the same open circle tests and a short analytic-angular solution near its exit. The claim in such a neighborhood concerns the shoulder and its terminal circle. It does not produce equality of the two Cauchy traces.

The main point is a smooth replacement for the separation argument in [the bracket reduction](R634-recovering-an-entire-family-of-radial-variations-from-one-physical-profile.md). Use its conventions and take $u$ smooth in the real evolution parameter. Say it is locally of class $G^r$ on an interval if on every compact subinterval
$$
             |u^{(n)}|\le A^{n+1}(n!)^r\qquad(n\ge0)
$$
for some $A$. A profile which is not $G^8$ on **any** nonempty open subinterval of the terminal interval suffices. We prove the separation assertion for such profiles directly.

## A bound for the differentiations in frozen slopes

Write $Y(s)=(C(s),w(s))$ and $\mathcal D_s=\mathcal D P_{s,L}$ on analytic variations as in the bracket reduction. Let $X_c$ be a fixed finite bracket of the analytic fields there, depending analytically on the additional constant slope $c$; parameter derivatives of fixed finite order are also allowed. In particular $X_c=\partial_c F_c$ is allowed. Set
$$
               H(s,c)=\mathcal D_s\big(X_c(Y(s))\big).
$$
For small final intervals the following bound holds uniformly at real $s$ and for the auxiliary slopes $c_i,c$ in small complex neighborhoods of the actual values:
$$
 \left|\mathcal D_s
   \left((\operatorname{ad}_{F_{c_1}}\cdots\operatorname{ad}_{F_{c_l}}X_c)
                 (Y(s))\right)\right|\le A^{l+1}(l!)^5.                     \tag{1}
$$
The constants may depend on the fixed $X$, the interval and the terminal functional. There are no real-time derivatives of $u$ in (1).

Here are details of the analytic scale estimate. Work in periodic Fourier norms $\sum (1+|n|)^2 e^{\rho|n|}|\widehat C_n|$ together with the scalar radius, in a small complex ball around the given data on each strip. The centers are bounded on a common larger strip and compatible under restriction. Fix strictly interior lower and upper widths and a small ball radius, so $w,j$ and the slope square roots are regular there, complexifying the Euclidean quadratic forms bilinearly. The fields $F_c$ admit local extensions off the constant-speed constraint by their explicit expressions using $C'/w$ and its derivative. They are bounded as maps to the angular norm without $(1+|n|)^2$ at the same width by the Fourier algebra inequality and convergence of the analytic expansions near the centers. Thus they cost at most $C_0\delta^{-2}$ as maps to the displayed norm with width smaller by $\delta$. The fixed finite differential field $X_c$ has a bounded cost after a fixed initial loss of width and ball radius. In particular this step is independent of $l$.

For a bracket of two maps, evaluate one derivative by the Banach-space Cauchy estimate on a ball smaller by $\eta$. Its argument is supplied by the other map in the intermediate strip. Explicitly for $DA(Y)B(Y)$ first use the loss for $B$ from the starting strip to the intermediate strip, then the bound for $A$ from that intermediate strip to the final strip, paying $\eta^{-1}$ in the derivative. For $DB(Y)A(Y)$ reverse the two losses. Compatibility of the balls under restriction permits both estimates at the same center. Each additional bracket with $F_{c_i}$ therefore costs at most $2C_0\eta^{-1}\delta^{-2}$, adding $\delta$ to the width loss and $\eta$ to the ball loss. Take both of order $1/(l+1)$ within fixed total budgets. The product is bounded by $C^{l+1}(l!)^3$, more than sufficient for (1). Reserve a final fixed width for the bounded map $\mathcal D_s$ on the analytic tangent data, as justified by short propagation in the reduction. All these estimates are uniform under the independent small complex slope changes by the strict real gap. In particular Taylor coefficients of total slope degree $k$ in (1), expanded separately in the $l+1$ slope arguments, are bounded by $A^{l+k+1}(l!)^5$ after increasing $A$.

## A constant implicit relation forces finite Gevrey order

Suppose $H(s,u(s))$ is constant and $|H_c(s,u(s))|\ge d>0$ on some compact interval of positive length. For formal Taylor series about any point $s$ in the interval use
$$
                    U(x)=u(s+x)-u(s)=\sum_{n\ge1}u_n x^n.
$$
Expand $H(s+x,u(s+x))$ first with its second argument frozen. Repeated integration of $J_X'=J_{[F_u,X]}$ expresses the term of length $l$ as an integral over $0<t_l<\cdots<t_1<x$ of a pairing from (1) at time $s$, with the successive slope arguments $u(s+t_i)$ in the bracket order prescribed by integration. The outer parameter of $X$ is $u(s+x)$. This identity is needed only to finite order: after $n$ integrations the next bounded integrand gives a remainder $O(x^{n+1})$. It therefore holds at the level of Taylor coefficients for smooth inputs without assuming convergence of their series.

After $t_i=xv_i$, the length $l$ term carries $x^l$ and the simplex has volume at most one. For a monomial of total slope degree $k$ contributing to order $n$, its $k$ positive indices $i_j$ obey $l+\sum i_j=n$. Thus
$$
               (l!)^5\prod_j(i_j!)^7\le(n!)^7 .
$$
Write $V_n=|u_n|/(n!)^7$ and use a formal majorant $V(x)=\sum_{n\ge1}V_n x^n$. The only term at order $n$ containing $u_n$ has $l=0,k=1$ and coefficient $H_c(s,u(s))$. By (1), after division by $(n!)^7$ and isolation of this term, $V_n$ is bounded by the coefficient of $x^n$ in
$$
 \frac{A}{d}\left[
       \frac{(A V)^2}{1-A V}
      +\sum_{l\ge1}\frac{(A x)^l}{(1-A V)^{l+1}}\right].                 \tag{2}
$$
The power $l+1$ counts all independent slope slots including that of $X$. The right side is an analytic power series in $x,V$ near zero with nonnegative coefficients, zero constant term and zero derivative in $V$ at the origin. The equation setting an unknown series equal to this right side therefore has a convergent solution by the ordinary analytic implicit function theorem. Induction bounds every $V_n$ by its corresponding coefficient, uniformly over the compact interval. Hence $|u^{(n)}|\le C^{n+1}(n!)^8$ there.

For the stated nowhere-$G^8$ profile this proves $H_c(s,u(s))=0$ identically whenever $H(s,u(s))$ is constant. Apply the argument to each further $c$ derivative and use analyticity in $c$. This gives exactly the frozen-slope separation of the earlier reduction, first for $\partial_c F_c$ and then for every needed outer bracket $[F_c,X]$. The subsequent density proof is unchanged.

## Profiles and endpoint matching

Smooth real functions failing $G^8$ on every open subinterval form a dense residual set on a compact interval. Indeed take countably many rational subintervals and integer bounds $A$ in the defining estimates. For each choice the set satisfying all derivative bounds is closed and has empty interior in the smooth topology. A high frequency sine with amplitude small in any prescribed finite number of derivatives breaks the next fixed higher derivative bound, using a frequency large enough to attain its maximum on the subinterval. The same argument works in the subspace of functions supported on a closed terminal interval and flat at both ends, considering rational subintervals of its interior, and also imposing zero integral. In the latter case use a cutoff sine and correct its integral by a fixed bump. Adding any fixed smooth profile to this subspace does not affect the argument.

For the actual construction choose the terminal slopes as before and start just inside the genuine positive wings, close enough that all open geometric tests persist. In $y=r/\epsilon$ prescribe
$$
 u_y=A\beta(y)+\epsilon\chi_0(y)u_{\rm old,r}(\epsilon y)
               +\epsilon\chi_1(y)(1-u^2)/w,\qquad w_y=-\epsilon u .
$$
The old derivative here is in the inward direction, measured from the chosen cut. Take nonnegative smooth cutoffs equal to one at their respective ends, zero away from those ends, and a smooth unit-integral nonnegative $\beta$ flat at the endpoints, positive in the interior. Choose $A$ by $u(1)=m$ as in the reduction. The smooth metric has precisely the old and round jets by differentiating the equations at each end, and $u_y>0$ everywhere. The scaled analytic evolution estimate and limiting circle calculation use only bounded coefficients in $y$. Thus for sufficiently short fixed pieces the two sets of strict geometric tests hold. Finally perturb $u$ in the flat zero-integral subspace just described, on a small terminal interval, to be nowhere $G^8$ there. This leaves length, terminal radius and every endpoint jet fixed. Strict positivity and all open angular conditions persist by $C^1$ smallness of the profile change and continuous dependence in the angular analytic estimate. This last operation also proves the neighborhood assertion at a regular profile with strictly positive terminal curvature. The actual control variations are still taken smooth and of compact support inside that interval.

This smooth version changes neither the absence of a uniform inverse estimate nor the thickness cost of a short shoulder.
