# An explicit analytic majority boundary and a uniform signed-curvature collar by power series

**Proved.** The [majority disk](R940-one-exact-moving-disk-covers-more-than-half-the-initial-thick-sphere-and-ends-inside-a-negative-curvature-annulus.md) can use the following single regular analytic material boundary before adding its common saddle collar. The proof below derives a time-uniform Cauchy interval for the collar by direct majorization, with no analyticity in the transverse variable. It also checks the geometric estimates independently. The [two projected tangents](R940-a-short-projected-tangent-path-excludes-every-isometric-complement-of-the-majority-disk.md) forbid a common-metric completion retaining its two marked terminal jets.

## Exact boundary and movement

Use the analytic curve proposed for the construction,
$$
  T=(\cos^{256}\theta+\sin^{256}\theta)^{-1/256},\qquad
  v=1.019 T\sin\theta,\qquad
  s=(1.878+.170\exp(-(v/.21)^4))T\cos\theta .
$$
First this is radial parametrization of $x^{256}+y^{256}=1$ with positive radial factor. Its position and derivative have determinant $T^2>0$. The map $(x,y)\mapsto(s,v)$ then has determinant $1.019(1.878+.170\exp(-(v/.21)^4))>0$ and a global analytic inverse. The closed interior contains $|s|\le1.87$, $|v|\le1.015$ strictly because
$$
           (1.87/1.878)^{256}+(1.015/1.019)^{256}<.701.
$$
It also contains $v=0$, $|s|\le2.045$ strictly. Everywhere $|v|\le1.019$, $|s|\le2.048$, and when $|v|\ge.48$ the bound sharpens to $|s|<1.88$ since $(.48/.21)^4>27$. All inequalities persist with room for an extension in the two open rectangles of the majority construction.

For $.74\le a\le1$ use the map
$$
           (s,v)\longmapsto
       (a\cos v\,e^{is/a},\ \int_0^v\sqrt{1-a^2\sin^2 u}\,du).
$$
The angular derivative is horizontal of length $\cos v$, orthogonal to the unit $v$ derivative. Every angular interval here has length $<4.11<2\pi a$ in $s$. Hence the entire held disk is embedded, with area fraction on the initial round sphere at least $1.87\sin(1.015)/\pi>.50564436$. At $s=\pm2.045,\ v=0$, the initial half-chord minus the terminal one exceeds $.61649602$. This bounds below the largest of the two material displacements under any registration by the triangle inequality.

## Uniform realization of a changing curvature layer

In fact the following argument works with a compact parameter family of analytic boundary data of the same type. Use the round outward Fermi parametrization $(u,l)$ with $l$ arclength modulo the boundary length. The analytic regularity and compactness guarantee a common complex neighborhood in $l$. Let $J(0,l)=1$ and $Q(0,l)=J_u(0,l)$ be the round initial derivative data. Take $K(u)$ smooth, equal to 1 near zero, with $-.01\le K\le1$. Write $L,M,P$ for the $ll,lu,uu$ coefficients of the covariant $dN$ form and set $Q=J_u$. For the metric $du^2+J^2dl^2$, the nonzero connection terms are $\Gamma^u_{ll}=-JQ$, $\Gamma^l_{lu}=Q/J$, $\Gamma^l_{ll}=J_l/J$ and their symmetric counterparts. Thus the equations to solve are exactly
$$
 \begin{aligned}
    &J_u=Q,\qquad Q_u=-KJ,\qquad P=(M^2+KJ^2)/L,\\
    &L_u=M_l-J_l M/J+QL/J+JQP,\qquad M_u=P_l-QM/J.
 \end{aligned}                                                            \tag{1}
$$
Here $L,M$ start from the given spindle, in particular $L>0$ uniformly. The rational right side, after expanding $P_l$, has the form $U_u=A(U,K)U_l+B(U,K)$ with $U=(J,Q,L,M)$. It contains no transverse derivative of $K$.

Here are details of a uniform local proof, including the stability used after the short pulse. Fix any real boundary base point $l_*$, let $\xi=l-l_*$ and subtract the analytic initial field $U^0(l)$ to obtain $V=U-U^0$. Each entry in the coefficient of $V_l$ and the new zeroth-order term has a convergent expansion in $\xi,V_1,\ldots,V_4$. All coefficients of total degree $j$ are bounded by $Cr^{-j}$ for some uniform $C,r>0$ by the complex polydisk estimates. The estimates hold uniformly in real $u$, since $K$ enters only by its bounded values and $J,L$ stay separated from zero on a small polydisk about their initial data. They persist on a sufficiently small complex neighborhood of the spindle parameter interval.

Use integral Picard iteration from $V=0$. A scalar majorant, with zero initial data and nonnegative coefficients, is
$$
           Y_u=\frac{C(1+4Y_\xi)}{1-(\xi+4Y)/r},
               \qquad Y=\frac{Cu}{1-(\xi+4Y)/r}.                            \tag{2}
$$
The second equation gives an analytic germ by the implicit function theorem. Differentiation verifies the first, and expansion of the implicit equation gives nonnegative coefficients. To justify the comparison even for merely continuous $K(u)$, expand each iterate in $\xi$. Majorize its coefficients in absolute value at real $u\ge0$ by the coefficients in $\xi$ of the corresponding scalar iterate, themselves nonnegative series in $u$. The geometric denominator in (2) includes each multivariate monomial with coefficient at least $Cr^{-j}$ after substitution of the common majorant for the four components. Differentiation in $\xi$, multiplication and integration from 0 to $u$ preserve the comparison. Successive differences satisfy the same comparison by the **difference** of successive scalar iterates, by telescoping each product one factor at a time. These scalar iterates increase coefficientwise and are bounded coefficientwise by the analytic solution of (2). Thus the system converges absolutely, locally uniformly with all needed $l$-derivatives on a smaller common neighborhood. Picard iterates themselves are defined by the same periodic formulas along the entire boundary, so the resulting local solutions agree on overlaps and are periodic. For uniqueness in this analytic class, the difference of two solutions satisfies a homogeneous first-order linear system with analytic coefficients on smaller strips. Iterating its integral equation $n$ times across a fixed strip loss $\sigma$ in $n$ equal widths gives the bound $(C_1n/\sigma)^n u^n/n!$ times the original difference bound. This tends to zero for a sufficiently short uniform interval. This also identifies the constructed solution with the spindle while $K=1$ initially.

Now choose $K=K_w$ supported as a change of 1 in $0<u<2w$, equal to $-.01$ on the middle third. The interval from (2) is independent of $w$. On $0\le u\le2w$ the uniform bounds on smaller strips give $U-U_{\rm round}=O(w)$ by integration. At $u=2w$ use the same construction again with $K=1$ and initial field
$$
                    U_{\rm round}(2w)+\lambda
                               (U(2w)-U_{\rm round}(2w)).
$$
The majorant constants remain uniform for complex $|\lambda|<c/w$ with $c$ fixed sufficiently small. Each iterate depends holomorphically on $\lambda$, hence so does the limit. Cauchy's estimate between $\lambda=0$ and 1 now gives $O(w)$ on a uniform shorter interval. This also bounds the needed angular derivatives on smaller strips, and (1) gives the transverse derivatives there. In particular one obtains a fixed $u_0>0$ with the asserted estimates up to $u_0$. Smooth dependence on $a$ follows from the same construction, and smoothness in $u$ for each $w>0$ follows from (1).

## Entire period and tube

For clarity the moving frame $(E,F,N)=(X_u,X_l/J,N)$ has equations
$$
 \begin{aligned}
 &E_u=-PN,\quad F_u=-(M/J)N,\quad N_u=PE+(M/J)F,\\
 &E_l=QF-MN,\quad F_l=-QE-(L/J)N,\quad N_l=ME+(L/J)F .
 \end{aligned}
$$
Mixed derivatives agree by (1). Integrate the first row from the actual periodic initial frame. The defect in the second row satisfies the homogeneous frame evolution in $u$ with zero initial data, so remains zero. Periodicity follows from uniqueness. Integrating $X_u=E$ from the given periodic position gives $X_l=JF$ since $(JF)_u=E_l$. This proves single-valued realization without any independent assumptions on period closure.

The spindle's circular and meridian curvature radii are $d=a\cos v/\sqrt{1-a^2\sin^2v}$ and $1/d$ by differentiation. Through $|v|\le1.35$ the smaller is at least $d(.74,1.35)>.23424656$, by monotonicity. In the new layer replace $K$ in $P$ only by 1 for comparison. The resulting orthonormal shape matrix is within $O(w)$ of the original one. The actual matrix differs by the nonpositive entry $(K-1)J^2/L$ in the $uu$ slot. Its larger eigenvalue is thus at most $1/.23424656+O(w)$ and at least $L/J^2\ge .23424656-O(w)$. A negative smaller eigenvalue has magnitude at most $.01/(.23424656-O(w))$ by the determinant. In particular the new absolute rates remain strictly below $1/.22$ for small $w$. The frame evolution has bounded coefficients even in the pulse. Across the pulse its difference from the old one is $O(w)$, and the later estimates and frame equations give $O(w)$ in $C^2$ of the position from $2w$ onwards up to $u_0$.

Use the full circular parallels of the spindle as receiver. At the cut $|v|=1.35$ a circular meridian tip tangent to the spindle has radius $d$. In normal elevation $\beta$, measured from horizontal, let $b$ denote the meridian radius. An upper tip from $\beta_0$ to $\pi/2$ requires $\int_{\beta_0}^{\pi/2} b\sin\beta\,d\beta=a\cos(1.35)$. Smoothly switch from the original $b$ near the cut to an adjustable constant within a short fixed angle. The coefficient of that constant tends to $\cos\beta_0>0$ uniformly, so the solved constant tends to $d$. Both $b$ and its remaining $\sin\beta$-weighted average, the circular radius, exceed $.22$ for a sufficiently short switch. Reflect at the equator. At $a=1$ all these radii are 1. This compact smooth family of convex receivers has reach at least $.22$. Indeed with support function $h$ the spherical Hessian plus value times the round metric of $h-.22$ is positive. Thus $h-.22$ extends by homogeneity to a convex function, giving an inner convex summand with the radius $.22$ ball. Exterior balls follow by convexity. The material azimuth agrees with $s/a$ on the needed interval and extends with positive speed on the remaining arc by the strict angular slack. One may blend its lift with the ordinary longitude near the tips, using increasing smooth latitude coordinates and the identity material parametrization at $a=1$.

Join the position maps back to the receiver by a fixed smooth cutoff in $u_0/2<u<u_0$. Its $C^2$ cost is $O(w)$. The resulting closed family is uniformly $C^1$ close to the compact embedded original family and hence embedded. Its absolute curvature bound stays strictly below $1/.205$. For small material separations work in graphs over tangent planes, with arbitrarily small fixed slope by uniform $C^1$ closeness. A uniform graph radius exists by the same closeness and compactness. The Hessian norm of a graph of slope at most $\eta$ is at most $(1+\eta^2)^{3/2}$ times the surface curvature bound. Taylor's formula therefore bounds the normal component of a short chord by its squared length divided by $2(.205)$, taking $\eta$ sufficiently small. For the remaining separated feet this same bound follows from the strict $.22$ margin and compactness. The two inequalities for the two normal signs give the full $.205$ tube. The initial diameter is $2+O(w)$, and the area fraction of the disk to $u=w$ stays above $.505$ for small $w$. The metric is the same through $u_0/2$, including across its entire negative annulus. The support widths of the initial sphere are uniformly $2+O(w)$ in all directions, while a terminal horizontal width is at most $1.48+O(w)$. Hausdorff distance under any rigid registration is at least half this width difference, hence greater than $.25$.

Finally the rational bounds for the three wrapped half-chords in the two reserved rectangles are $.21901701,.23408011,.23402668$. With angular difference above $\pi$ in world coordinates the half-chord is bounded below by
$a\sqrt{\cos v\cos v'}\sin(|s-s'|/(2a))$.
The sine argument lies between $\pi/2$ and $\pi$ here. Taking maximal absolute latitudes and maximal longitude differences in each pair of rectangles and decreasing $a$ to $.74$ gives the three stated bounds. The ordinary inverse chord bound for distances below $.41$ on a $.22$ receiver is at most $.44\arcsin(.41/.44)<.527732<2(1.35-1.02)$. Thus a corresponding short path cannot reach a replaced polar cap. These strict bounds concern the original direct chord tests. They are consistent with failure of the stronger projected tangent test.

[Independent script](../scripts/r940_independent_rational_reconstruction_of_the_moving_spindle_and_two_mark_planes.py) uses only rational comparisons. It bounds $\pi$ by Machin's identity and alternating arctangent sums and evaluates alternating sine and cosine bounds at the original exact arguments. The exponential estimate uses $e^{27}>1+27+27^2/2$. It also checks the sixteen right sums of the tangent obstruction.

The independent [run 49221131156](https://github.com/Rogerhu12/math-research-public/actions/runs/49221131156) at revision 85559e56bad192a788e0e4d8313f8ad03ea4544c completed every rational comparison in job 151422790280. The source SHA-256 was 769923c8462c91ddf46e08a2e623972a84ccd616a82499168c9d541cd23a86ca.
