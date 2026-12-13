# From unlabeled moving middle surfaces to one comparison metric with a sharp first-order price

**Proved.** Let $S_0,S_1$ be connected closed $C^2$ surfaces embedded in three-space with reach at least $R$. There is no prescribed identification. Write
$$
 e=d_H(S_0,S_1)/R\le1/2,\qquad
 L(e)=2\operatorname{arctanh}e+ e^{-1}\log(1-e^2),
 \quad L(0)=0 .
$$
There is a $C^1$ diffeomorphism $T:S_0\to S_1$ with
$$
 \begin{split}
 |Tx-x|&\le Re,\\
 \exp(-L(e))|v|\le |DT_xv|&\le\exp(L(e))|v|,\\
 |DT_xv-v|&\le6\exp(L(e))\sqrt e\,|v|.
 \end{split}                                                      \tag{1}
$$
One can take $C^2$ registrations with arbitrarily small positive additive slack in all the constants, with the slack applied to $L$ in the middle line. This gives
$$
 e\le L(e)=\sum_{j=0}^\infty\frac{e^{2j+1}}{(j+1)(2j+1)}
      \le e+\frac{e^3}{6(1-e^2)}.
$$
The coefficient of $e$ is best possible, as concentric spheres of radii $R$ and $R(1+e)$ require log length distortion at least $\log(1+e)$ by area. The position estimate is exact. The registration can respect common finite ambient symmetries.

In particular a tail budget on **unmarked image differences** of physical targets suffices to convert their Gram errors to a **single** comparison metric, without re-solving the material calibration of the different poses separately. Explicit bounds and the scope of this statement are below.

## Normal transport with a signed strain estimate

Scale to $R=1$ and use the signed distances $f_i$ positive outside. The deep-side argument in the [projection link](./R940-an-entire-thick-time-link-with-quadratic-losses-using-only-jumps-of-positions-and-differentials.md) only needs Hausdorff distance below one. In detail, the two regions of $|f_0|>e$ are each connected by pushing paths out along normal fibers, and the deep exterior is outside $S_1$. The deep interior is inside $S_1$, as otherwise the entire bounded side of $S_1$ would lie in $|f_0|\le e$, which contains no open unit ball. For the latter fact move from any putative center along the nearer direction of the normal fiber to distance just above $e$. Opposite signs at any point then imply $|f_0|+|f_1|\le e$ by following that fiber to the deep side, and equal signs give the usual distance comparison. Thus $|f_0-f_1|\le e$ globally.

Put $c=1-t$, $p=tc$. On the zero set of $f=cf_0+tf_1$ write $a=f_0-f_1$, $z=|a|$, so $(f_0,f_1)=(ta,-ca)$. Put $v_i=\nabla f_i$ and $b=\nabla f$. The two unit tangent ball centers from opposite sides of the two images have separation at least $2-e$ by the signed distance bound. Choosing the order for which both normal coefficients are smaller gives
$$
 (2-z)^2-(1-tz)(1-cz)|v_0-v_1|^2\ge(2-e)^2 .
$$
In particular $|v_0-v_1|^2\le4e$ (also by averaging the two orders). Since $p/(1-z+pz^2)\le1/(2-z)^2$,
$$
                   |b|^2=1-p|v_0-v_1|^2
                   \ge \frac{(2-e)^2}{(2-z)^2}.                   \tag{2}
$$
This makes the zero family regular. Flow by $V=a b/|b|^2$ from time zero to one. It is $C^1$ near the compact zero family and transports onto it, by continuation and uniqueness also backwards. Its speed is at most $z(2-z)/(2-e)\le e$. Along each trajectory the sign of $a$ is fixed, as any point with $a=0$ on the moving surface lies on both inputs and stays stationary.

For a transported tangent $w\ne0$ use $\widehat w=w/|w|$. Then
$$
   \frac{d}{dt}\log|w|=\frac{a}{|b|^2}D^2 f[\widehat w,\widehat w].
$$
At signed offset $s$ each distance Hessian lies between $-I/(1-s)$ and $I/(1+s)$ by the parallel-surface formula. Hence for **either** sign of $a$,
$$
 -\frac{z}{|b|^2}\left(\frac{c}{1-tz}+\frac{t}{1+cz}\right)
 \le \frac{d}{dt}\log|w|
 \le\frac{z}{|b|^2}\left(\frac{c}{1+tz}+\frac{t}{1-cz}\right).       \tag{3}
$$
In each parenthesis the linear terms cancel, leaving one plus
$pz^2/((1\pm tz)(1\mp cz))$, increasing with $z$. Also $z/|b|^2\le z(2-z)^2/(2-e)^2\le e$ since $z\le1/2$. Thus replacing $z$ throughout the parentheses by $e$ is valid, and the integrals of the two bounds over time are opposite. Their absolute value is
$$
                 2e\int_0^1\frac{1-t}{1-t^2e^2}\,dt=L(e).
$$
In particular the length upper bound holds at every intermediate time as well. This proves the second line of (1). For the last line, the differential of inversion $b\mapsto b/|b|^2$ has norm $1/|b|^2$. Thus
$$
 \|DV\|\le\frac{2\sqrt e}{1-e/2}+
               \frac{e}{(1-e)(1-e/2)^2}<6\sqrt e
$$
for $0<e\le1/2$. Integrate $\dot w=DV w$. The identity suffices when $e=0$.

To obtain $C^2$ maps, approximate $T$ into ambient space in $C^1$, then project to $S_1$ along a smooth field uniformly close to its normal in a small neighborhood. The short projection is $C^2$ by transversality, fixes $S_1$ and preserves convergence in $C^1$. The approximants on $S_1$ are eventually local diffeomorphisms and have absolute degree one by closeness. For finite symmetry groups the flow is equivariant and one can average the ambient approximants and the transverse fields.

## One registration of a whole movie

Let $S_j$ be the physical references of a sequence of movies, each equipped with its actual induced metric $g_j$. Use a prescribed $C^2$ identification of the labels of movie $j$ with $S_j$. The movie maps are written $F_{j,t}:S_j\to\mathbb R^3$. Suppose
$$
  (1-E_j)g_j\le F_{j,t}^*g_{\rm Eucl}\le(1+E_j)g_j
$$
throughout that movie. Here $S_j$ can be an actual pose of the movie, or an auxiliary embedded middle. If the original $E_j$ was computed against an unrelated tensor, and the reference is a pose of that movie, one can instead use $2E_j/(1-E_j)$ by two comparisons, when small enough.

Assume the references have reach at least $R$, with $e_j=d_H(S_j,S_{j+1})/R\le1/2$ and $\sum e_j<\infty$. Rigidly aligning the **references** first is allowed. Take $C^2$ maps $T_j$ as in (1) with arbitrary positive summable slacks $\eta_j$, using $R\eta_j$ for positions. Write
$$
 P_1=\mathrm{id},\qquad P_{j+1}=T_j P_j,\qquad
 B_j=\sum_{l\ge j}(L(e_l)+\eta_l).
$$
Then $G_j=P_j^*g_j$ converge uniformly on $S_1$ to one continuous positive metric $G$. Indeed the length quotients at indices $m>j$ lie between $\exp(\pm B_j)$, which gives uniform boundedness and the uniform Cauchy estimate by polarization. On this **fixed** metric the whole movie $F_{j,t}\circ P_j$ has relative Gram error bounded by
$$
                          (1+E_j)\exp(2B_j)-1.                    \tag{4}
$$
Thus, for example, $E_j\le.9$ ppm and $B_j\le4.9\cdot10^{-8}$ give error below one ppm. Every registration is independent of time. Absolute material displacement modulo rigid motions is unchanged because the same bijection is used at both compared times. So are the image displacement, initial diameter, reach and spatial $C^2$ continuity in time.

If $\sum_j\sqrt{e_j}<\infty$, the same argument and the third bound of (1) show that $P_j$ converge in ambient $C^1$ to a $C^1$ immersion $P_\infty$ with $P_\infty^*g_{\rm Eucl}=G$. It is injective. The intrinsic distances between the images of two distinct labels are bounded below by their $S_1$ distance times $\exp(-B_1)$. If their chords tended to zero the intrinsic distances would also tend to zero by projecting the straight segments in the uniform tubes. Indeed the foot map has norm of the differential at most $1/(1-d/R)$ at distance $d<R$. The limit image has reach at least $R$ by passing the two signed normal inequalities to the limit. In particular one obtains a physical limit metric even if there was no prescribed correspondence between the original targets.

A useful variant does not require summability of the full sequence. If the references are in a fixed bounded window, then for **any prescribed** positive sequence $b_k$ one can select a subsequence with $B_k\le b_k$ and $\sum_k\sqrt{e_k}<\infty$ in its new indexing. Take a Hausdorff convergent subsequence by successive finite box approximations and further thin it so that $e_k\le 4^{-k-2}\min(1,b_1,\ldots,b_k)$, with $\eta_k$ bounded by the same expression. Since $L(e)\le2e$, summation gives the claim. This is an existence statement. To use (4) for a computed refinement one needs verifiable control of the tail, for example from successive corrections with a proved contraction.

The criterion handles the registration of different physical targets. It does not provide closeness of the movies at positive times across refinements or verify a common parameter construction, convergence to a particular flex, a rate of descent of $E_j$, or the interior times if only separate poses were fitted. Those requirements are independent of (4).
