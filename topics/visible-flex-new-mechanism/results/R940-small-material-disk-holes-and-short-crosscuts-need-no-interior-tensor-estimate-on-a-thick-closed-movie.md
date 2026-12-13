# Small material disk holes need no interior tensor calculation once a thick closed physical movie is available

**Proved.** Let $X$ be a fixed smooth closed initial embedded surface with its actual metric. For each refinement take an actual smooth closed embedding movie $F_t^n:X\to\mathbb R^3$, starting at inclusion, with a common strict lower reach bound $R>0$ and continuous in smooth topology over $0\le t\le1$. Suppose the [integrated stretch and area-loss condition](R940-turning-integrated-strain-into-uniform-strain-on-the-identical-physical-movie.md) tends uniformly to zero off finitely many material disks $\Omega_i^n$ with disjoint interiors. Disk count is allowed to grow. Write $P_i^n=\sup_t\operatorname{length} F_t^n(\partial\Omega_i^n)$. Suppose each closed disk is a smooth coordinate image $A_i^n$ of the unit disk with $\sup\|dA_i^n\|\le d_i^n$, and
$$
                   \sum_i(d_i^n)^2+\sum_i d_i^n P_i^n\longrightarrow0.       \tag{1}
$$
There is **no lower singular-value assumption** on these charts and no estimate on either derivative of the true physical maps in the disk interiors. On the identical physical movies, smooth material registrations starting at the same inclusion give whole-surface uniform relative Gram error tending to zero against the **unchanged initial metric**. Reach, initial diameter, volume and every unmarked physical-image observation are unchanged. Any strict material displacement witnessed by marks outside the disk interiors persists in the limit. Fixed labels on the rims are included.

For example on a finite-area outside region, uniform Gram convergence there suffices for the integrated hypothesis. If the moving rims obey a uniform upper stretch bound then $P_i^n\le C d_i^n$, so only the squared-size sum is needed. The question left in an application is to provide the original thick closed movies with the specified outside data and small mouths. An open surface with good interior rolling tests alone does not supply that hypothesis.

## Radial registration on one material disk

Temporarily drop $i,n$. Set $H_t=F_t\circ A:\overline{\mathbb D}\to\mathbb R^3$. Use a smooth radial diffeomorphism $\Phi(r,\theta)=(f(r),\theta)$ of the unit disk, equal to the identity on an open outer collar. Leave the physical image unchanged, replacing the registration by $H_t\circ\Phi$. In two dimensions a cofactor gives
$$
 \int_\Omega s_{\rm new}\,dA_X
       \le d\int_{\mathbb D}\|D(H_t\circ\Phi)\|\,dx ,
$$
where $s$ is the largest length singular value. Indeed the factor from $DA^{-1}$ multiplied by its change-of-variable area is bounded by the largest singular value of $DA$. This inequality uses only the upper chart scale and remains useful on arbitrarily skinny disks.

For any $\eta>0$ there is one such $\Phi$, simultaneously for all poses of this fixed movie, with
$$
 \int_{\mathbb D}\|D(H_t\circ\Phi)\|\,dx\le P+\eta,\qquad
 P=\sup_t\int_0^{2\pi}|H_{t,\theta}(1,\theta)|\,d\theta .                 \tag{2}
$$
In fact use the polar bound
$$
 \int_0^1\!\int_0^{2\pi}
       [r f'(r)|H_{t,r}(f(r),\theta)|+
                           |H_{t,\theta}(f(r),\theta)|]\,d\theta\,dr .
$$
First use compact-time smoothness to choose a sufficiently thin original collar $1-\delta\le\rho\le1$. Its complete radial integral $\int\!\int|H_{t,r}|d\theta\,d\rho$ is uniformly small, and its angular perimeters are uniformly at most $P+\eta/3$. Select a tiny domain radius $b>0$ and map $[0,b]$ linearly onto $[0,1-\delta]$. Both terms of the integral on that inner disk are at most $b/(1-\delta)$ times the corresponding integral for the unsqueezed map, uniformly bounded for this fixed compact family. Make them $<\eta/3$. Join increasingly from $1-\delta$ to $1$ on $[b,1]$, matching the linear germ at $b$ and the identity near 1. Such a smooth join follows by prescribing any positive derivative with the required total $\delta$: both end germs can be confined to arbitrarily short intervals. On this large annulus the first term is bounded by the full original collar radial integral using $r\le1$ and substitution. The second is bounded by its maximum perimeter. This proves (2), allowing arbitrarily large derivatives on a set of small initial area. It is a bound on length stretch; the squared-gradient energy would not obey the same compression law.

For each fixed refinement take the charts simultaneously. Choose the tolerances so that the sum of the $d_i\eta_i$ tends to zero. At the initial time use identity registration. To pass continuously to the chosen radial clocks, take a sufficiently short initial time window on which $\|dF_t\|\le2$ on $X$, then interpolate $f_t$ smoothly and increasingly between $r$ and the final $f(r)$ and leave it fixed afterwards. Throughout that initial window $\|dH_t\|\le2d$ and
$$
 \int_{\mathbb D}\|D(H_t\circ\Phi_t)\|\,dx
   \le 4\pi d\int_0^1[r f_t'(r)+f_t(r)]\,dr =4\pi d .
$$
The equality uses integration by parts and $f_t(1)=1$. Thus the early window costs at most $4\pi d^2$ in the physical integral. All registrations agree with the original near the disk boundaries, so the actual material maps extend smoothly across the rims and stay unchanged on the outside and on its marks.

The positive part of $1-sq$, with $q$ the other length singular value, is at most one. Its integral over all bad disks is at most $\pi\sum d_i^2$. Adding (2) and the outside hypothesis gives $I_n\to0$ in the integrated-to-uniform theorem. Apply that theorem to these registered smooth embeddings. The output differs in position from them by $O_R(\sqrt{I_n})$ uniformly; the re-registered disks' interior material labels need not stay close to their **old** positions. Outside marks do. This proves the asserted fixed-target and unchanged-image result. In particular a strict initial diameter, tube and marked margin supplied by such physical movies transfers with the full uniform Gram conclusion.

## Long thin gaps with crosscuts

A strip of initial length bounded by a constant and width $w_n\to0$ can be covered by $O(1/d_n)$ rectangles of length comparable to $d_n$ and width at most $d_n$, with $d_n\to0$, if genuine material crosscuts at that spacing are available. Assume the initial rectangle parametrizations have $O(d_n)$ upper scale after rescaling to the unit square, and every pose gives each rectangular rim length $O(d_n)$, including its two actual crosscuts. No pointwise metric control is required on the crosscuts. Then the two sums in (1) are $O(d_n)$. This covers arbitrarily large aspect ratios and only a one-dimensional length check at each true cut.

One can use a square chart directly in the radial argument. Approximate its boundary from inside by $\ell^{2k}$ unit circles in square coordinates. The radial radius as a function of Euclidean angle and its first derivative are uniformly bounded independently of $k$. Those boundaries converge piecewise smoothly to the square rim away from its four corner rays; uniform bounded derivatives give convergence of the integrated lengths, also uniformly over the fixed compact smooth movie. The omitted corner sets have arbitrarily small initial area, and at each fixed refinement the original smooth stretches there are bounded, so one may choose $k$ making their true integrated contribution arbitrarily small before registering the inscribed rounded disks. If parametrizing the inscribed rounded disk from the unit round disk, use the radial map outside radius $1/2$ and interpolate its radial multiplier increasingly from the identity in the inside; take it exactly linear near zero. Its upper Lipschitz constant is uniformly bounded. All changes are the identity near the original crosscuts. The same reasoning works in uniformly bounded upper-scale material charts for such rectangles.

When the two long sides slide a fixed distance with no short crosscuts, the [sharp cylinder registration price](R940-the-least-area-of-a-common-short-target-has-a-three-contact-formula-and-an-exact-registration-free-flat-collar-price.md) explains why merely shrinking their separation does not give this conclusion. The short true crosscuts, or another replacement for their length estimate, are part of the positive criterion.