# A weak initial bend with a single direction of strain on the complete turned-back sphere

Use the unbent **complete** scale-four meridian, upper Enneper patch, rounded quarters, side, lower disk, and three marks of the [initial reference construction](R938-a-complete-marked-reference-sphere-with-a-large-bending-disk-and-one-frozen-metric.md). Write their actual Cartesian coordinates as $(u,y,-1+h)$; the original mild cylindrical bend is omitted in this definition. Use the same $A=-.40$, $r=.28$, $e=1/256$, $B=A+r\pi+e$ and the same nondecreasing $\alpha$ from $0$ to $\pi$ as in the [turned-back sphere](R938-a-complete-turned-back-bending-sphere-with-a-large-labelled-amplitude.md). This is a new fixed metric. Put $\epsilon=1/4096$, $\epsilon\le a\le1$, and set
$$
 F_a=(C_a(u)+h\sin(a\alpha(u)),\ y,\ -1-J_a(u)+h\cos(a\alpha(u))),
 \qquad (C'_a,J'_a)=(\cos(a\alpha),\sin(a\alpha)),
$$
with $(C_a,J_a)=(u,0)$ to the left of $A$. Start the family at $F_\epsilon$ and freeze $g_\epsilon=F_\epsilon^*e$. All phases, including the first, refer to this same material. The unbent lower marks have $h\ne0$ only on the unturned left open side. With $h_*=-.02$, each offset $(C_a,-1-J_a)+h_*n_a$ is the supported convex curve in the turned-back proof; its derivative is $(1+h_*a\alpha')T_a>0$. Its exterior normals give distinct points for all the true input heights $h>h_*$. Thus every $F_a$ is an embedded closed sphere, continuously in $C^2$. The two lower affine tails and the marked region are the same material subsets throughout.

## The complete new first fundamental form

The tangent and normal in the generating plane are $T_a=(\cos(a\alpha),-\sin(a\alpha))$ and $n_a=(\sin(a\alpha),\cos(a\alpha))$. In the ambient frame $(T_a,e_y,n_a)$,
$$
 dF_a=((1+ha\alpha')du,dy,dh),\qquad
 F_a^*e-g_\epsilon
 =[(1+ha\alpha')^2-(1+h\epsilon\alpha')^2]\,du\otimes du .
$$
These are identities of tensors pulled back to the entire given sphere. On each surface point where $du\ne0$, the relative operator has one eigenvalue exactly one; the other is $1+[(1+ha\alpha')^2-(1+h\epsilon\alpha')^2]|du|^2_{g_\epsilon}$. For tangent vectors in the kernel of $du$, their lengths and their inner products with *all* material directions already have their target values. On both full affine tails and the entire lower disk the whole metric is exact. The cylindrical bend of the lower disk has physical arclength curvature at most $1/.28$ and total turn at most $\pi$. The convex-offset proof gives both orders of its ball inequalities up to any smaller radius on the unmarked disk. The same mark margins as before work at $.2696$: $1-.2696/.2799>.036$, and its product with $.0173^2$ exceeds $10^{-5}$.

At the particular rim angle $R\cos p=-.25$ from the [old sign obstruction](R938-the-signed-curvature-at-the-earlier-hinge-boundary-of-the-scale-four-reference.md), the initial inner normal form now already has $\mathrm{II}_{pp}=-\epsilon\alpha'(u)R^2\sin^2p<0$. At the terminal disk it is $-\alpha'(u)R^2\sin^2p$ for the same orientation. In fact the intrinsic Gaussian curvature on an immediately adjacent outer interval is negative. In the new deformed cylindrical frame the lower return has radial height $h=j(v)$, planar radius $R+c(v)$, and in the unbent planar base coordinates $(u,y)$ it is the graph $h=H(u,y)$. Writing $b=\epsilon\alpha'(u)>0$ near this label, the metric ambient map is $(C,-1-J)+h n$, with tangential differential $1+bh$. An unnormalized graph normal is $n-H_u T/(1+bh)-H_y e_y$. At the chosen label the profile Hessian is
$$
 D^2H=H_{rr}e_re_r^T+(H_r/r)e_\phi e_\phi^T,\qquad
 H_r>0,\quad H_{rr}>0,\quad H_r=o(H_{rr})
$$
near the join. For the analytic quarter $H_r=O(v^4)$ and $H_{rr}$ has positive leading term of order $v^3$. The signed normal second form in base coordinates equals $D^2H-b(1+bh)e_ue_u^T+O(|\nabla H|^2)$ locally, since $b$ is constant inside the chosen turning plateau. The transverse $yy$ coefficient of $H_{rr}e_re_r^T$ is $H_{rr}\sin^2p$; hence the determinant has leading term $-b H_{rr}\sin^2p<0$. This removes the specific contradictory old positive-curvature sign at this port. It does not solve the released upper metric.

## Initial diameter and both revised amplitudes

The unbent template differs from the [already bounded original sphere](R938-a-common-enclosing-ball-for-the-complete-initial-scale-four-sphere.md) by less than $.0045$ in Euclidean distance: the published component allowances are $.00001$ horizontally and $.00441$ vertically. On the whole template $|u|<1.312$, $|h|<1.10$ and $|\epsilon\alpha|<.00077$. Since $|u-A|<1.72$ in the changed zone, the planar centerline displacement has components at most $1.72(.00077)^2/2$ and $1.72(.00077)$. The transverse vector changes in norm by at most $1.10(.00077)$. Thus the additional displacement is below $.0022$. The true initial diameter satisfies $D_\epsilon<2.682+2(.0045+.0022)<2.696$. The absolute rolling radius $.2696$ suffices for this particular fixed reference.

Take the two original $v=5/32$ lower-quarter labels at $p=0,\pi$. With the quarter inequalities $c>.147$, $0\le j<.042$ proved for the analytic quarter, the negative point is unchanged even at $a=\epsilon$; the positive point's initial horizontal displacement is bounded by $1.72(.00077)^2/2+.042(.00077)<.00004$. The same labels therefore have initial chord greater than $2.303$. At $a=1$ the positive horizontal coordinate is exactly $A+B-(1.005+c)$, with the negative coordinate $-(1.005+c)$, by the reflected-angle symmetry. The absolute vertical difference is $J(B)+2j<.564+.084=.648$. Their chord is consequently less than $.655$, and
$$
 \delta_{\rm mat}\ge(2.303-.655)/2=.824>.3D_\epsilon .
$$
The initial and terminal material labels are the same, so both proper and improper rigid alignments obey this lower bound. At the upper quarter entrance the original heights are $.085$. At $a=1$ the two vertical positions are $.085$ and $-1-J(B)-1.085$, with $J(B)\ge.56$. Thus the terminal diameter exceeds $2.729$. Its unlabelled quotient distance from $F_\epsilon$ exceeds $(2.729-2.696)/2$. The upper quarter can later be released, leaving the three distinguished marks and the lower tip as a separate noncongruence witness for regular candidates with no new singular mark exponents. Every remaining full-shell rolling-ball and metric claim still needs to concern the same corrected family. A finite primitive must use its own six derivatives and report the discrepancy from the analytic tensor identity.
