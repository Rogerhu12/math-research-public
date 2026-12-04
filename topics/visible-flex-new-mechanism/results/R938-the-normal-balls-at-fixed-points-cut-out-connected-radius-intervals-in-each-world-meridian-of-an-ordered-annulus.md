# Fixed normal balls restrict each physical meridian of an ordered annulus

Let a connected annulus admit a world azimuth $\phi$ and a strictly increasing height coordinate $\eta=z/r^\lambda$ on each azimuthal meridian. Here $r>0$ denotes horizontal radius and $\lambda>0$ is fixed. Its position can be written
$$
Y(\phi,\eta)=r e_\phi+\eta r^\lambda e_z,
\qquad e_\phi=(\cos\phi,\sin\phi,0).
$$
The two rim positions supply the interval of $\eta$ and the required endpoint radii at each physical azimuth. Any changes of material labels that preserve this description give the same tests.

Take a fixed point $P$ on the completed carrier, with its true unit normal $N$, and a candidate tube radius $b>0$. Reach at least $b$ requires the open balls with centers $C=P\pm bN$ and radius $b$ to miss the entire carrier. This follows by applying normal injectivity at distances increasing to $b$ and taking the limit. For each such ball the permitted horizontal radii on a given world fiber satisfy
$$
H_C(r)=r^2+\eta^2r^{2\lambda}-2(e_\phi\cdot C)r
             -2\eta C_zr^\lambda+|C|^2-b^2\ \geq 0. \tag{1}
$$
The test includes equality. With $P,N$ frozen, (1) is exact for the directed ball from that source. It applies to the corresponding true hard geometry when its location and normal are enclosed with all errors. An experimentally selected interior source supplies the same equation for trials that actually fix its position and normal.

**Fiber components.** For fixed $(\phi,\eta)$, (1) has at most four positive roots unless the function vanishes identically. Combine equal powers among $0,\lambda,2\lambda,1,2$ and write $r=\exp t$. A nonzero combination of $k$ exponentials with distinct real exponents has at most $k-1$ real zeros counted with multiplicity. Divide by the first exponential, differentiate, apply induction, and use Rolle's theorem with multiplicities. Intersection of the permitted sets from any finite list of centers with a positive radius range is therefore a finite union of intervals or isolated points. There may be several permitted components. When $1/2\leq\lambda\leq1$ and $\eta C_z\geq0$, the second derivative
$$
2+2\lambda(2\lambda-1)\eta^2r^{2\lambda-2}
     +2\lambda(1-\lambda)\eta C_zr^{\lambda-2}
$$
is positive, so this particular ball removes at most one open interval.

**Necessary connection.** At one fixed azimuth, take the closed region between the two prescribed heights, impose all the directed inequalities (1), and impose any independently justified outer bound on $r$. The graph of a continuous physical meridian lies in this region and joins the two specified rim points. Disconnection of the rim points in any larger closed approximation excludes such a meridian. This implication already holds for one azimuth. A bound derived from a chosen design ball restricts the conclusion to that physical design class. A fully necessary radius bound can instead use $|Y-P_i|\leq D_{\max}$ at a fixed true carrier point whenever the hypotheses imply $D\leq D_{\max}$. For example a retained point with certified principal curvature magnitude $k_0>0$ implies $D\leq 10/k_0$ under the requested condition $D\max|k|\leq10$.

For a rigorous finite check, cover the entire permitted coordinate rectangle by finitely many closed boxes. Include radius zero as an outer relaxation if no strictly positive uniform lower bound has been paid. Discard a box only when all its points strictly violate some required constraint. Retain undecided boxes and any box touching a possible rim point. Join all retained boxes with nonempty intersection, including a single shared corner. On a rectangular grid this uses the eight neighboring boxes. A continuous meridian induces a connected set in this graph, since a separation into two vertex classes with disjoint unions of closed boxes would separate its compact image. Absence of a path between the two sets of possible rim boxes gives a certificate. A path can contain backwards motion in $\eta$ and gives no converse. A three-dimensional check allowing $\phi$ to vary must also retain corner neighbors and the periodic azimuthal identification.

**Construction with strict clearance.** Suppose a continuous interior section $r_0(\phi,\eta)$ already joins smooth prescribed rim collars. Assume that on the compact region where the section may be modified it stays inside the chosen radius range with positive margin and stays a positive distance from every forbidden hard ball. The family of centers may also be compact if the margin is uniform. There is then a $C^2$ world graph satisfying these same directed constraints and agreeing with the prescribed collars on smaller open collars. Approximate $r_0$ uniformly by smooth periodic functions on the compact parameter annulus. The map $r\mapsto Y$ is uniformly continuous there, with $r$ bounded below, so sufficient uniform accuracy preserves every margin. Use a smooth cutoff supported in the safe region, with the change zero on the smaller collars. The construction only needs continuity of the original radius in the interior. Alternatively one can construct the initial section by a partition of unity from local continuous choices, provided that at every base point all active choices belong to the same permitted interval with uniform interior clearance. The interval is convex in the scalar $r$.

At a fixed node, selecting a certified closed subinterval of a component makes (1) a pair of linear bounds in any shape coefficients that enter $r$ affinely. This gives a direct way to place trial radii while treating all fixed-source contacts simultaneously. Balls based at a moving source require its new unit normal. The reverse inequalities and the moving-source pairs must be evaluated on the resulting physical position. Neither a sequence of connected box unions nor a smooth section satisfying only the fixed-source tests proves the induced metric or the complete normal tube.
