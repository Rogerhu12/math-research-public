# The single turn at a proposed displacement witness

The two-end spherical tangent envelope in [R934, section 2](R934-boundary-scattering-and-full-time-correction-on-one-frozen-annular-metric.md) applies to a single physical geodesic. Here both portions of one such geodesic must accommodate the *same* displacement witness. This gives a joint turning cost at its internal crossing, even when the material has the three component errors allowed by the README.

Use the fixed R938 half-disk connector and the [clipped-meridian estimate](R938-a-one-point-zero-five-height-cap-from-nearly-minimizing-meridians.md). For any free material point $W$ on the source surface, take its actual same-angle hard endpoints $A,B$ and the unit-speed physical minimizing geodesic $\gamma$ between them, of total length $\ell\leq\sqrt{1+2\cdot10^{-6}}\,15/4$. All three positions, endpoint normals and test directions below are in that **one** physical source frame. At a crossing of the witness latitude there is a point $P$ of $\gamma$ with $|P-W|<\delta=.034$. That crossing estimate only used the comparison length, the clipped coordinate and angular variation. It therefore applies to every $W$ without an extremum assumption. The quadratic vertical improvement in the separate height theorem needed an extremum and is not used here.

Let $u,v$ be any unit vectors, with $u$ tested from $A$ toward $P$ and $v$ from $P$ toward $B$. Write $d_a=|W-A|$, $d_b=|B-W|$. The two physical arc lengths on the sides of $P$ are at least $(d_a-\delta)_+$ and $(d_b-\delta)_+$. Choose a common interval length $h\geq0$ no greater than either of these lower bounds, and set $h_a=(d_a-\delta)_+-h$, $h_b=(d_b-\delta)_+-h$. Write
$$
F(\alpha,x)=\tau\!\left[\alpha-\sin\alpha-
     \big((\alpha-x/\tau)_+-\sin((\alpha-x/\tau)_+)\big)\right] .
$$
This is the integral from zero to $x$ of $1-\cos((\alpha-t/\tau)_+)$. Put $\alpha_a=\arcsin|u\cdot n_A|$, $\alpha_b=\arcsin|v\cdot n_B|$ and $\theta=\arccos(u\cdot v)$. Then necessarily
$$
\begin{split}
\ell \ \geq\ &(W-A)\cdot u+(B-W)\cdot v-\delta|u-v|\\
&+F(\alpha_a,h_a)+F(\alpha_b,h_b)+2F(\theta/2,h).
\end{split}
$$

Indeed each endpoint tangent belongs to its own physical tangent plane, hence makes at least its stated angle with the test vector. The angular speed of the tangent on the actual geodesic is at most $1/\tau$. The two disjoint end portions therefore contribute the first two displayed losses. For the two middle portions measure time $t$ away from $P$ on each side while keeping **both** tangents oriented from $A$ towards $B$. Their spherical separation is at most $2t/\tau$. If their mismatches from $u,v$ are $a,b$, the spherical triangle inequality gives $a+b\geq(\theta-2t/\tau)_+$. For $a+b\leq\pi$, the identity $\cos a+\cos b=2\cos((a+b)/2)\cos((a-b)/2)$ bounds their sum by $2\cos((\theta/2-t/\tau)_+)$. For $a+b>\pi$ that sum is nonpositive and the same upper bound holds. Integrating the two deficits gives $2F(\theta/2,h)$. The four pieces have disjoint interiors. All other directional losses are nonnegative. Finally the two signed projections of the actual chords are $(P-A)\cdot u+(B-P)\cdot v$. Their sum differs from the one using $W$ by $(P-W)\cdot(u-v)$, yielding the stated single error allowance.

Taking $u=(W-A)/d_a,\ v=(B-W)/d_b$ when both distances are positive makes the first two terms $d_a+d_b$. One can also fix rational directions on an entire box, and choose several different $h$ independently to strengthen a lower bound. For an **exact** fixed-metric realization its own material meridian is a unit-speed geodesic, so one may set $P=W$, $\delta=0$ and use the actual prescribed endpoint tangents or their tangent planes. For the nonzero tolerance, the argument uses only the tangent planes of the two actual hard points and the true geodesic through $P$. The source angle and phase still enter both ends simultaneously. A violating bound must rule out all allowed common choices before it excludes a phase-independent candidate region.
