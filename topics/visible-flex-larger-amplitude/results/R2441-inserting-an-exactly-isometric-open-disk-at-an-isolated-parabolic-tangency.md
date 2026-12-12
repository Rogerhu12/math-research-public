# R2441. Inserting an exactly isometric open disk at an isolated parabolic tangency

Let $F_0,F$ be oriented $C^2$ immersions of a material surface into $\mathbb R^3$ near $p$, with first forms $g_0,g$. One can replace $F$ on an open disk about $p$ by a rigid image of $F_0$, keep $F$ outside an arbitrarily small surrounding disk, and bound both the Gram error and principal curvature throughout the transition. The estimate uses the two jets at the center. It applies at an isolated characteristic tangency of a parabolic curve regardless of the order of contact and through a native $C^2$ seam.

Choose local coordinates $x$ with $p=0$ and $g_0(p)=I$. Write first derivatives as linear maps $\mathbb R^2\to\mathbb R^3$. Set $S=(g(p))^{1/2}$, $U=dF(p)S^{-1}$. An orientation-preserving spatial rigid motion takes $F_0$ to an immersion $P$ satisfying $P(p)=F(p)$, $dP(p)=U$. Its unit normal at $p$ is the normal $n$ of $F$. Put $d_0=\|g(p)-I\|_{\rm op}<1$, denote the corresponding two second forms by $B_0,B$, and set
$$
 k_*=\max_{\substack{0\le a\le1\\|v|=1}}
 \frac{|aB_0(v,v)+(1-a)B(v,v)|}
 {|[aI+(1-a)S]v|^2}.
$$
For every $\eta>0$, a $C^2$ immersion $Y$ with the stated exact disk and support can be chosen so that throughout the surrounding closed disk
$$
 \|g_0^{-1/2}(g_Y-g_0)g_0^{-1/2}\|_{\rm op}<d_0+\eta,
 \qquad \max_i|\kappa_i(Y)|<k_*+\eta.
$$
The displacement $\|Y-F\|_\infty$ can be arbitrarily small. Bounds outside the disk come directly from $F$.

**A radius estimate independent of the size of the inner core.** Take $r=|x|,\ L=\log(r_o/r_i)\ge1$, and
$$
 a(r)=\phi\big(\log(r_o/r)/L\big),\qquad Y=F+a(P-F),
$$
where $\phi$ is a fixed smooth transition equal to zero on $(-\infty,0]$ and one on $[1,\infty)$. In the annulus $r|da|+r^2|d^2a|\le C_\phi/L$. Let $\Delta=P-F$, $\tau=\|I-S\|$, and $\omega$ a common modulus of continuity for the two second derivatives. Uniformly for $r\le r_o$,
$$
 \Delta=U(I-S)x+O(r^2),\quad d\Delta=U(I-S)+O(r),\quad
 dY=U[aI+(1-a)S]+O(r+\tau/L).
$$
The normal component $n\cdot dY$ is $O(r)$, including the term $n\cdot\Delta\,da=O(r/L)$. The tangential part has its least singular value bounded away from zero for large $L$ and small $r_o$, since $aI+(1-a)S$ is uniformly positive. Consequently the oriented normal $N_Y$ satisfies $|N_Y-n|\le Cr$ independently of $r_i$. In particular
$$
 |N_Y\cdot d\Delta|\le Cr,\qquad |N_Y\cdot\Delta|\le Cr^2.
$$
The products $2\,da\odot d\Delta$ and $\Delta\,d^2a$ in the second derivative therefore cost at most $C/L$ in the normal second form even when their **tangential** components are large. On taking normal components one obtains
$$
 B_Y=aB_0+(1-a)B+O(r_o+\omega(r_o)+L^{-1})
$$
uniformly throughout the annulus. These estimates are uniform on the whole closed disk with the constant extensions of $a$. The limiting Gram matrix is $[aI+(1-a)S]^2$. Its eigenvalues lie between the eigenvalues of $S^2$ and 1 in their respective eigendirections, so its relative defect at the center is at most $d_0$. Continuity of $g_0$, uniform positivity of the metric, and the variational formula for principal curvature now give the assertions. First choose the logarithmic ratio $L$ large and then the outer radius $r_o$ small. The displacement is at most $C(\tau r_o+r_o^2)$.

**Curvature price in terms of original curvatures.** If each original absolute principal curvature at $p$ is at most $k$, then
$$
 k_*\le k\max_{s\in{\rm spec}(S)}\frac{(1+s)^2}{4s}.
$$
Indeed, in an eigendirection of $S$ the auxiliary quotient is $[a+(1-a)s^2]/[a+(1-a)s]^2$. Its maximum is $(1+s)^2/(4s)$, attained at $a=s/(1+s)$. In a general direction the same bound follows by summing the diagonal quadratic forms, while $|aB_0(v,v)+(1-a)B(v,v)|\le k[a|v|^2+(1-a)|Sv|^2]$. The excess factor is $(s-1)^2/(4s)$. The signed second forms in $k_*$ can give a smaller price.

Finitely many separated centers can be treated simultaneously by disjoint outer disks. For a compact time family continuous in $C^2$, with continuously chosen centers and uniform separation, positive smallest singular value and uniform strict margins, the same two radii work for every time. Use continuous material orthonormal frames locally in time, or the disks from the exponential coordinates of a smooth auxiliary metric with frame-invariant radial norms. The center matching rigid motion is intrinsic to the two differentials and the initial metric. In particular $Y_0=F_0$ if the time family starts at $F_0$. If the original compact surface is embedded, the replacement is embedded for small support. Orthogonally project into the central tangent plane, using $U$ for its coordinates. In a slightly larger convex coordinate disk the symmetric part of the projected differential stays uniformly positive, because it is close to $aI+(1-a)S$ inside the transition and close to $S$ outside. Integration along each segment gives injectivity throughout that disk. Its smaller central patch has positive ambient separation from the complement of the larger disk, which the vanishing displacement preserves. Compactness and uniform positivity give the same conclusion for the stated time families. The construction by itself does not reduce the error of the unmodified outer boundary or furnish a fixed practical core radius. Those quantities can be measured directly for the physical cap.
