# A closed-root lower bound for the frozen KW pairing using the area and the axial conformal Killing field

**Correction to the northern first integral.** The previous version used $Y(s)$ to propagate the physical radius. For $Y(s)=.4175+.5825\cosh s+.75\sinh s$, the actual equation gives $w\sqrt{Y(2s)}=\mathrm{constant}$. The earlier numbers $.58962774$, $1.41390130$ and $.81381$ came from the incorrect northern integrand. The recalculated values and the updated receipts below use the corrected first integral; the earlier sources and receipts remain in the Git history.

Suppose both polar caps and the material annulus give an actual regular closed zero of the whole-output augmented row ${\cal B}_2$ of [R501](../results/R501-an-exact-self-adjoint-newton-row-by-an-angular-change-of-the-residual.md). Use its real joint ball of radius $\epsilon\le10^{-5}$ about the fixed 96-mode physical base plus $|c|\le10^{-8}$. Assume $|\kappa|\le10^{-4}$. Let $r=\sqrt{2v}$, $\bar g=(g-dr^2)/r^2$, let $X$ be the true axial conformal Killing field of $\bar g$, and set $j=\log(l_b/l)$. Then $K_{\bar g}=1+\kappa e^jZ$. Write $d\mu=dA_{\bar g}/(2\pi)$ on the entire sphere. By the [previous true-profile proof](2026-12-06-e68bc6c3-amplitude-green-bulk-and-effective-profile.md), $|j|\le13.7\epsilon$ and $Z=-a_0\chi\tanh(H_0-h_0)$, $1.99947<a_0<2$. It follows from Gauss–Bonnet that
$$
 {2\over1+2|\kappa|e^{13.7\epsilon}}\le\mu(\mathbb S^2)
 \le{2\over1-2|\kappa|e^{13.7\epsilon}}.
$$

## Allocation of the actual spherical area

Put $f=\chi\operatorname{sech}^2(H_0-h_0)$ on the annulus and zero on the caps. Its integral satisfies the strengthened bound
$$
 a_0\int f\,d\mu>1.45760 .
$$
Here are details of the constraint imposed by the total area. On the true annulus one has $d\mu\ge D w_b^2\,d\tau d\theta/(2\pi)$ with $D=.0853$, by the previous joint-ball bounds. Subtract this measure on the annulus only, retaining the two full cap measures. The contribution of the subtracted measure to $\int f\,d\mu$ exceeds $D(3.44848891)$. For the difference measure, the already certified intrinsic cap bound $|dw/ds|>.9997$ gives both cap areas in $g$ per $2\pi$ at most $.00021526e^{2\epsilon}$. At both cuts $r>2.1021$ by the true base traces and the pointwise $\epsilon+|c|$ bound. The intrinsic distance to either cap pole is at most $w_{\rm cut}/.9997$, so $|\nabla r|<1$ yields $r>2.05$ throughout the caps. Their joint $\bar g$ area per $2\pi$ is therefore at most $.000051223$.

Partition the full cut annulus in physical units $1/128$, extending the upper-cost ledger to $\tau=12$ past the actual end. On each cell let $w_i$ be a genuine upper bound for the entire $w_b$ there. In the two outer regions use the exact polar formulas of the earlier proof. Between their entries $4.625$ and $6.8125$ enclose the integral of $u$ with 280 new directed midpoints, in both directions, using the earlier true entry values and the error $9.55\Delta^2/4$ on each integral. These nodes are disjoint from the earlier 4480 midpoints. The known $|u|<1.001$ moves each estimate to the full cell. The sum $P=\sum_i w_i^2\Delta$ is $<6.218232$.

The true normalized area density on the annulus is at most $e^{2\epsilon}w_i^2/r_i^2$, for the following whole-cell lower radii $r_i$. Besides $r\ge1.0837$, the identity $W=r^2(1-|\nabla r|_g^2)\ge .6314$ implies
$$
 |\nabla_g\sqrt{r^2-.6314}|\le1.
$$
Hence from either cut, if $\ell_i$ is the sum of $e^\epsilon w_i\Delta$ up to the far edge of the cell, then $r_i^2\ge .6314+\max(0,\sqrt{2.1021^2-.6314}-\ell_i)^2$ in the sense that this expression is an admissible lower bound for $r^2$. Use the largest of the three lower bounds. Starting the northern distance sum at $12$ increases its upper bound and is safe. On each core cell the earlier positive-convolution argument gives $f_i\le f$ from every affected FE node and all 24 nonconstant modes. Use $f_i=0$ outside $[.5,11.4375]$.

The nonnegative measure left **on the annulus** after subtracting $D w_b^2$ has mass at least
$$
 E={2\over1+2(10^{-4})e^{13.7(10^{-5})}}-DP-.000051223>1.46913 .
$$
Its cellwise mass per angle is at most $c_i=\Delta w_i^2(e^{2\epsilon}/r_i^2-D)$. For any $0\le b\le1$ its contribution to the desired integral thus exceeds $bE-\sum (b-f_i)_+c_i$. This is the pointwise inequality $f\ge b-(b-f_i)_+$ integrated against the positive difference measure. Extending the two upper-cost sums past the true end only decreases the reported lower bound. The single test $b=.505$, along with the base measure contribution, gives $\int f\,d\mu>.72899530$. Hence the stated bound after multiplying by $a_0$. This is an area bound on candidates satisfying the indicated *whole* augmented equation.

## A localized divergence bound using only the size of the axial field

On the punctured sphere use the oriented conformal coordinate of [R483](../results/R483-a-scalar-border-that-vanishes-by-the-axial-kazdan-warner-identity.md), taking the two ordered poles to zero and infinity. The real dilation field $X=\partial_{\log|\zeta|}$ generates conformal automorphisms. In the complex coordinate $\zeta$ it is the real radial generator and in $1/\zeta$ its negative; these expressions extend smoothly and vanish at their respective poles. It is therefore a globally defined conformal Killing field, determined by the two ordered poles. Multiplication by $\chi$ gives a compactly supported field strictly inside the annulus, so the following integration is independent of the endpoint charts. All terms are square integrable. For a finite-regularity solution the identity can equivalently be tested weakly with compact support: the rough Laplacian identity below is a distributional consequence of the conformal Killing equation and commutation of covariant derivatives.

Write $\Delta_B=\nabla^i\nabla_i$ for the rough Laplacian with nonpositive integration sign. The two-dimensional conformal Killing equation is $\nabla_i X_j+\nabla_jX_i=(\operatorname{div}X)\bar g_{ij}$. Taking $\nabla^i$, the commutator contribution in the second term is $+\mathrm{Ric}_{j k}X^k$ and the divergence gradients cancel. Thus $-\Delta_B X=K_{\bar g}X$. Integrating against $\chi^2 X$ and expanding the two cross terms gives exactly
$$
 \int|\nabla(\chi X)|^2\,d\mu
 =\int\chi^2 K_{\bar g}|X|^2\,d\mu+\int |d\chi|^2|X|^2\,d\mu.
$$
Set $M=\sup_{\mathrm{supp}\chi}\sqrt{|X^\tau|^2+|X^\theta|^2}$ in physical material coordinates. One has $|X|_{\bar g}\le(w/r)M$ with $w/r<1.58902$. Moreover $\bar g^{-1}\le r^4/(W w^2)I$ in this chart, so $|d\chi|^2|X|^2\le(r^2/W)(\chi_\tau)^2M^2\le7.008(\chi_\tau)^2M^2$. The two genuine cut bounds give $\int|\chi_\tau|d\mu<.00026760$ and hence $\int(\chi_\tau)^2d\mu<50(.00026760)$. With $\mu(\mathbb S^2)<2.000401$ and $K_{\bar g}<1.000201$, the energy above is $<5.146M^2$. The pointwise trace bound $|\operatorname{div}V|\le\sqrt2|\nabla V|$ now gives
$$
 \int\chi|\operatorname{div}X|\,d\mu
 \le\sqrt{2\mu(\mathbb S^2)}
        \left(\int|\nabla(\chi X)|^2\,d\mu\right)^{1/2}
      +\int|d\chi(X)|\,d\mu <4.55M.
$$
This does not require any pointwise estimate for the Hessian of the genuine Green coordinate or for $\operatorname{div}X$.

For the signed pairing divided by $2\pi$, integration by parts and $|Z|\le2\chi$ bound the change from $Z$ to $e^j Z$ by $9.1(e^{13.7\epsilon}-1)M<.001248M$ on the whole ball. The previous proof gives a normalized total cutoff price $b=.00053520$. If $dH_0(X)\ge h\ge0$ on the cutoff support, then
$$
 -\int d(e^j Z)(X)\,d\mu
 \ge 1.45760h-b\sup|X^\tau|-9.1(e^{13.7\epsilon}-1)M .
$$
Positivity implies $\kappa=0$ by the axial Kazdan–Warner identity.

## Direct test for a posteriori Green gradient bounds

Use the flattened time $ds=d\tau/a$, its determinant-one conductivity $\widetilde A$, and a joined trial $H_*$ on this same metric. Suppose $\|\widetilde A\|_{\rm op}\le L$, $(\nabla H_*)^\top\widetilde A\nabla H_*\ge d_0$, and $|\nabla H-\nabla H_*|\le E$ in Euclidean $(s,\theta)$ gradient. Put $t=\sqrt{d_0/L}$ and let $\Delta$ bound $|\nabla H_0-\nabla H_*|$ in the same coordinates. From physical bounds $\delta_\tau,\delta_\theta$ and an additional physical radial mean correction bounded by $m$, one may use $\Delta=\sqrt{a_{\max}^2(\delta_\tau+m)^2+\delta_\theta^2}$. Set
$$
 d=\Delta+
 {b\,a_{\max}+9.1(e^{13.7\epsilon}-1)\max(1,a_{\max})\over1.45760}.
$$
A sufficient strictly positive pairing test is
$$
 d<t,\qquad E<t\,{t-d\over t+d}.
$$
Indeed write $v_*=\widetilde A^{1/2}\nabla H_*$ and $u=\widetilde A^{1/2}\nabla H$. Then $|u-v_*|\le\sqrt L E<|v_*|$. From $2v_*\cdot u=|v_*|^2+|u|^2-|u-v_*|^2$ the lowest possible $(v_*\cdot u)/|u|^2$ in this disk is $|v_*|/(|v_*|+\sqrt LE)\ge t/(t+E)$. In the flattened coordinates $|X|_{\rm Euclidean}\le1/(t-E)$ and therefore $dH_0(X)\ge t/(t+E)-\Delta/(t-E)$. The two material vector suprema cost at most $a_{\max}/(t-E)$ and $\max(1,a_{\max})/(t-E)$. Substitution proves the test. The numerical Green input must refer to the same field or be transferred to it. The present computation proves the mass and localization constants, without assuming a passing value of $E$.

The [source](2026-12-06-e68bc6c3-amplitude-green-closed-area-and-killing-pairing.mjs) consumes the prior compact mass receipt, the true metric inputs and the frozen FE coordinate. The [new receipt](2026-12-06-e68bc6c3-amplitude-green-closed-area-and-killing-pairing-receipt.json) contains the directed output.
