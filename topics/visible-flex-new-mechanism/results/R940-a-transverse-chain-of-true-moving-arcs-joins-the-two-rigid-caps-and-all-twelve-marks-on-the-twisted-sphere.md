# A transverse chain of true moving arcs joins the two rigid caps and all twelve marks on the twisted sphere

**Proved.** The [twisted shell](R940-a-rounded-twisted-box-with-true-initial-diameter-and-two-sided-tube.md) admits a $C^2$ motion of embedded spheres with
$$
 D_0<9.80310,\qquad \inf\operatorname{reach}\ge 1,\qquad
 \delta_{\rm mat}>.3054D_0,\qquad \delta_{\rm E}>.004
$$
at the same last pose for both displacements. The following form **one connected region of a single exact metric**:

* Two rigid caps with all twelve marks, with the entrances on the long axis.
* A positive-width chain traversing the entire distance between those entrances. Its successive turns are transverse to the long axis. Each is an exact saddle replacement of a circular arc, with the true angular change, the true chord and both planar ends. All pass through zero turn. The successive return strips are rigid and join the flat ends without any change of the common metric.

The unpaid complement can be taken to be a single open disk. This is an alternative to a longitudinal connection. The transverse distance spanned by every return relative to the axial pitch has a fixed positive lower bound, and the connections use ordinary rigid planar strips. The construction gives no metric estimate approaching one part per million on the remaining disk.

The proof installs real material of positive width on the [scaled interpolation](R940-a-uniform-Hessian-bound-for-a-transverse-sequence-of-circular-hinges-and-return-strips.md). There are two different small parameters. A large but fixed number of rows determines the shape of the whole connection. After fixing the rows, each circular arc is replaced by an exact strip with sufficiently small errors in its first derivatives. Neither parameter is a refinement of a proposed metric on the unpaid disk.

## 1. Actual positions of the arms and the rigid returns

Use the end geometry, clock $-.19\le r\le .185$, $H=2.54$, and rotations $Q_\theta$ of the [axial joining construction](R940-joining-a-thin-axial-helicoid-to-both-rotating-caps-on-the-true-shell.md). In the horizontal plane write $e_\theta=Q_\theta(1,0)$, $n_\theta=Q_\theta(0,1)$ with $e_\theta'=n_\theta$. Use $E$ for the axial unit vector and $y$ for its coordinate. Fix $T>0$, for example $1000$, and for a large integer $N$ take
$$
 \delta=\frac{2H\cdot .19}{N},\quad h=H-T\delta,\quad
 L=\frac{2h}{N\delta},\quad
 q=r/.19,\quad \Omega=\frac{rH}{h}=\frac qL,\quad
 \gamma=q\delta,\quad
 \theta_j=-rH+j\gamma .
$$
In particular $\theta_N=rH$. The pitch $L$ tends to $1/.19$. The parameter $q$ can have either sign. Write $l=1.35$, $a=l/2$, $w=.002$ as in the scaled interpolation.

Place the $j$th circular bend, $0\le j<N$, along a horizontal traverse with center row
$$
                 y_j=-h+(j+.5)L\delta .
$$
Its curved length is $l\delta$, its turn $\gamma$, its incoming horizontal tangent $e_{\theta_j}$, its outgoing tangent $e_{\theta_{j+1}}$. The reference bend at axial coordinate $y$ has horizontal curve
$$
     P_j-a\delta e_{\theta_j}
          +\delta\int_{-a}^X e_{\theta_j+\gamma(v+a)/l}\,dv,
                         \qquad -a\le X\le a.                            \tag{1}
$$
The transverse direction is $E$. Its outgoing point must be $P_{j+1}+a\delta e_{\theta_{j+1}}$. The exact choice is
$$
\begin{aligned}
 P_0&=0,\\
 P_{j+1}-P_j
  &=l\delta\big(\operatorname{sinc}(\gamma/2)-\cos(\gamma/2)\big)
                          e_{\theta_j+\gamma/2}.                       \tag{2}
\end{aligned}
$$
Here $\operatorname{sinc}(v)=\sin v/v$ with value one at zero. Indeed the circular arc chord is $l\delta\operatorname{sinc}(\gamma/2)e_{\theta_j+\gamma/2}$, while the two half-length straight arms contribute $l\delta\cos(\gamma/2)e_{\theta_j+\gamma/2}$. Thus the difference in (2) must be retained. It is $O(\delta^3)$ per station and $P_j=O(\delta^2)$ uniformly. The rigid returns have the exact maps
$$
               (X,Y)\longmapsto P_i+\delta X e_{\theta_i}
                                  +(-h+\delta Y)E                         \tag{3}
$$
on the regions $B_i$ of the interpolation proof. The turns occupy its $A_j$, with (1) extended affinely in the two tangent directions in $X$. Specifically each tangent line is extended on its own side of the active interval. At $X\le-a$ this is just (3) with $i=j$, and at $X\ge a$ with $i=j+1$. The upright parts of the returns overlap these affine parts. The cap at the positive end will undergo the additional small translation $P_N$, so all of the chord discrepancies have been included.

Replace the active rectangle of each bend by the [exact six-saddle construction](R940-six-sliding-saddles-exactly-realize-the-end-frames-of-a-variable-circular-arc-at-unit-limiting-curvature-cost.md), using length $l\delta$, half-width $w\delta$ and angle range $[-\delta,\delta]$. Through the two end lines this has the exact prescribed positions and derivatives for every clock, and it is planar in one-sided end neighborhoods. The affine continuations therefore apply without a corner. At fixed $N$ choose all approximations arbitrarily close in $C^1$ to the reference bends and require on the active material rectangles
$$
                         |D^2 F[v,v]|< .78                                \tag{4}
$$
for every unit vector in ordinary length coordinates on the rectangle. Indeed the estimate in that theorem tends to at most $1/l<.741$ with $N$ fixed. Use, if necessary, open buffers inside the rectangles by finally retaining slightly smaller widths. Each strip has one exact metric across the full clock, and its placement by the rigid orientation and translation in (1) preserves that metric. All the overlaps with (3) are fixed Euclidean overlaps in material coordinates.

## 2. The scaled graph variable and the genuine upper bounds

Use a fixed smooth function $\chi(y)$ equal to zero near the negative end and one near the positive end, with its derivatives supported in the middle axial region. For now subtract $\chi(y)P_N$ from horizontal positions at fixed world $y$. This is an ambient diffeomorphism with difference from the identity of order $O(\delta^2)$ through two derivatives. It will be undone on the entire closed surface at the end of the proof. In these coordinates both caps have the original positions of the axial joining construction.

Use the graph system
$$
  y=-h+\delta Y,\qquad
  \big(\delta X e_{\Omega y}+\delta^2\,W(X,Y)n_{\Omega y},\,y\big),
                  \qquad U=W+\frac{qXY}{L}.                            \tag{5}
$$
The last coordinate in the ordered pair denotes the axial component. We use $X,Y$ for projected graph coordinates in (5), which can differ slightly from the labels in (1)–(3). For $|X|\le 2C$ with $C$ fixed, and $W$ uniformly bounded through two derivatives in scaled coordinates, the first form in ordinary coordinates $\delta X,\delta Y$ tends uniformly to the identity. In the upward normal convention the second form differs from $D^2 U$ by $o(1)$. Indeed the transverse second derivative projected on $n_{\Omega y}$ is $W_{XX}$. The mixed derivative adds precisely $\Omega$ to $W_{XY}$, and the axial second derivative gives $W_{YY}$ up to $O_C(\delta)$. The components in the $e_{\Omega y}$ direction are $O_C(\delta)$ and the normal converges uniformly to $n_{\Omega y}$. This computation also works with bounded first derivatives of $W$ and a bound on the actual second forms instead of assuming the second derivative bound on $W$: the coefficient of $D^2W$ in the normal second form is the scalar product of the unit normal with $n_{\Omega y}$, tending uniformly to one. Thus bounded actual second forms imply bounded scaled Hessians, with the same comparison.

The following function accounts for the cumulative shift in the height data:
$$
 d_N(Y)=\delta^{-2}\big(P(Y)-\chi(-h+\delta Y)P_N\big)\cdot n_{\Omega(-h+\delta Y)} .
$$
Here $P(Y)$ is any smooth interpolation of $P_i$ at $Y=iL$, constant through the outside ends and interpolating each interval by a fixed smooth step flat near its ends. Then $d_N=O(1)$ with first and second derivatives $O(\delta)$ by (2). On bounded $Y$ intervals about $0$ and $NL$ it is $O_C(\delta)$ through two derivatives. A similar bounded tangential shift in (5) changes the projected $X$ by only $O(\delta)$.

On the true turn regions the scaled graph jets, in value and gradient, are
$$
          U=q(jX+f(X))+d_N(Y)+o(1),                                   \tag{6}
$$
with the function $f$ of the interpolation proof. On the returns they are
$$
          U=qiX+d_N(Y)+o(1).                                           \tag{7}
$$
Indeed $\Omega y=\theta_j+q\delta(Y/L-j)$ and $Y/L-j$ stays bounded on a turn. Expand (1) in the rotating frame. After dividing its height by $\delta^2$, the initial tangent and the linear-in-angle part of the integral give $q[(j-Y/L)X+f(X)]$. The affine extensions use the same formula. The $P_j$ contribution after undoing the small translation differs from $d_N$ by $O(\delta)$ there. The same expansion for (3) gives $q(i-Y/L)X$. These estimates hold through first derivatives with respect to the scaled labels on each such region. The extended end pads are included for fixed $C$. Before adding the bilinear term, projection changes the arguments by $O_C(\delta)$ in one derivative. Substitution in the expressions for $W$, whose first derivatives are bounded and Lipschitz, therefore has $O_C(\delta)$ cost. It is important to perform this substitution **before** adding $qXY/L$, since its transverse derivative can be large.

At each fixed $N$, take the exact saddle approximations sufficiently close that their additional projection and scaled first-jet errors in (6) are at most $\delta$. This is possible by the arbitrarily small $C^1$ error with exact end frames. In particular their projections remain single graphs on the required smaller regions. For example the scaled projected maps are $C^1$ small perturbations of the identity on each rectangular patch, so they cover any fixed inner buffer for large $N$ and are injective there. On the turns (4), the near-isometric projected charts and the comparison in (5) now give
$$
                       \|D^2 U\|<.80                                  \tag{8}
$$
for sufficiently large $N$. Here and below the norm is the operator norm. On rigid returns the bound is $o(1)$ by the same comparison. In these estimates the incoming and outgoing planes meet the actual strips with two derivatives. On their overlaps (6)–(7) estimate one and the same graph.

## 3. The outside of the interpolation and both ends

Let $U_1$ be the $C^{1,1}$ extension for unit amplitude in the scaled interpolation proof. We use $qU_1$ for the entire clock, with $L$ held fixed. Its Hessian norm is at most $.98$. For large fixed $C$ take a smooth cutoff $\zeta(X/C)$ equal to one on $|X|\le C/3$ and zero for $|X|\ge 2C/3$. First add
$$
                            \zeta(X/C)d_N(Y) .
$$
This addition has Hessian norm $O(C^{-2})+O(\delta)$ by the estimates above, with constants independent of $C$ away from the fixed-length end extensions. The estimate also holds in those extensions where $d_N=0$. In particular we can make the Hessian cost less than $.002$ by first taking $C$ sufficiently large and then taking $N$ sufficiently large. In the turn and return regions the cutoff is one, apart from the extended ends where $d_N$ is already $O_C(\delta)$. Thus (6)–(7) still compare to these jets. The added term vanishes in the outer matching region.

Here is the check of the outer boundary in (5). Work in a collar inside and about $|X|=1.5C$ and at the two outer axial ends of the scaled rectangle. Near an end of sign $\sigma=\pm1$, the other proof uses the fixed horizontal frame of angle $\sigma rH$, horizontal coordinate $\xi$ and outward coordinate $Y_{\rm out}=\sigma y-h$. Put $V=Y_{\rm out}/\delta$. The angle of the rotating graph frame in (5) relative to that end frame is $\sigma\Omega\delta V$. For bounded $V,X$ the expression for height in the end frame, divided by $\delta^2$, is therefore
$$
                         W+\sigma\Omega XV+o(1) .
$$
Also $\xi/\delta=X+o(1)$. Both estimates for the smooth prescribed matching model hold through two scaled derivatives on compact sets away from the end origins, by expansion of the sine and cosine. At the negative end $V=-Y$ so the displayed leading expression is $U$. At the positive end $V=Y-NL$ it is $U-qNX$. Consequently the two prescribed conical heights of the axial joining proof correspond exactly at leading order to $qU_-$ and $q(U_+-NX)$ of the interpolation proof. We use the same smoothed profile $B$ in the two proofs. In the intermediate sector from $V=-2|\xi|/\delta$ to $V=-3|\xi|/\delta$ the two end-frame expressions interpolated there differ by $O_C(\delta^2)$ in scaled height through two derivatives on the collar. Farther down, the pure helicoid is just $W=0$ in (5). Thus the actual outside data to be installed on that collar have $U$ jets differing from $qU_1$ by $o(1)$ in two derivatives, uniformly on the full collar. Their scaled Hessians are below $.97$ for large $N$.

Across the outer axial ends, where the fixed end-frame graph is a plane, use the exact plane also in the entrance parts $B_0,B_N$. The full extensions agree with the outside model in the overlap at large $|X|$ since its profile vanishes near the flat side. Across the central part of the end line the affine prescription (3) gives that same plane on both sides of the line through a positive buffer. In particular no conical singularity remains at the origins. This gives a flat open passage in actual end coordinates toward $Y_{\rm out}>0$ at both ends.

## 4. Joining the actual maps and the surface

Convolve $qU_1$ in the scaled plane with a smooth even kernel of small radius $\rho>0$. Its values and gradients change by $O(\rho^2)$ and $O(\rho)$ respectively, uniformly in $N$, and the Hessian norm does not increase. Use this in place of $qU_1$ in the starting interpolation of Section 3. The extra shift term is already smooth. The difference from the bilinear function in (5) stays bounded through two derivatives by a constant depending on $C$, by the last estimate of the interpolation proof.

Use cutoffs with supports strictly inside the prescribed open rectangles, their overlaps and the outer matching region, replacing the smoothed interpolation there by the actual graph functions from Sections 2 and 3. Here are details of the buffers.

* On each turn and return keep a smaller connected ribbon through the indicated route. A center line can run along the turn out to $X=a+2w$, then along that upright return to the next horizontal line, then back over to $X=-a-2w$ before going to the next turn. Round its corners within distance $w/4$ of their positions. A still smaller fixed positive width in scaled coordinates lies in the given regions with room to spare. At the two ends keep the full needed flat passage, connecting the ribbon to the central part of the end plane. Material neighborhoods of these routes are covered for large $N$ by the graph regions with open buffers, since the small projection changes tend to zero. The cutoffs may therefore be chosen in the scaled graph coordinates with fixed bounds, equal to one on open sets containing these actual material neighborhoods. The rigid and active formulas are identical on their overlaps.
* Exact outside matching can be imposed, for example, near and beyond $|X|=1.5C$ within the scaled rectangle and near the outer axial edges. All the cutoffs have uniform bounds for fixed $C,w$: the central ones are translates of a fixed finite system of cutoffs with bounded overlap multiplicity. Where supports overlap the prescribed actual maps agree. One can equivalently use a single multiplier on their union, equal to one on the smaller required neighborhoods.
* The Hessian at each replacement is the convex combination of the two Hessians plus an error at most a fixed constant times the value and first derivative errors on the cutoff support. These errors are $O(\rho)+o(1)$ by (6), (7) and Section 3. The constant can depend on the fixed widths and $C$. Choose $\rho$ sufficiently small, then take $N$ sufficiently large and the true arc replacements sufficiently close as specified. Thus throughout this interpolation the Hessian norm of $U$ can be kept below $.99$. The maps are $C^2$ and depend continuously in $C^2$ on $r$ for this fixed construction. The scaled chart changes and inversions are continuous in this topology, including at zero turn.

This yields a single graph agreeing with the prescribed outside on open collars. The true terminal collar can be taken at the transverse size of the axial joining rule: in its end frame the transverse coordinate differs from $\delta X$ by $o(\delta)$ on these bounded scaled end sectors, and in the middle the pure helicoid is unchanged outside. If using the smoothly varying graph frame of that proof, the two transverse sizes on the helicoid differ by a factor between $\cos(.01)$ and $1$ up to $o(1)$. Thus one may take the outer rule at size $1.6C\delta$ with room on both sides. For positive outward coordinate use a smooth homogeneous size majorizing the maximum of the two coordinate magnitudes, equal to that maximum where their ratio is outside $[1/2,2]$. For example smooth the absolute difference in the formula for the maximum by an even convex majorant at small differences relative to the sum. The outer axial edges then have room for the same plane up to the required size in the end sectors. The end rule then continues the passage to each group of marks. In particular all normalized transition choices are fixed before decreasing $\delta$.

The first derivative deviation from the original local surface tends to zero uniformly. In (5) the transverse and axial slope costs from $W$ are $O_C(\delta)$, and the underlying helicoid angle differs from $ry$ by $O(T\delta)$. At the two ends the originally prescribed end graphs have the same limiting first jets. The second fundamental forms have a strict uniform margin below one by (5) and the bound $.99$ on the interior, and by the axial joining rule outside. Now undo the translation correction on the **whole** sphere by adding $\chi(y)P_N$. This changes the estimates by $O(\delta^2)$ and gives exactly (1)–(3) with their actual saddle replacements on the retained strip. The rigid end regions are translated by constants there, zero at the negative end and $P_N$ at the positive end. The free axial walls undergo the corresponding smooth interpolation. Thus the normal-radius conclusion of the axial joining rule holds, including across all the new pieces. In detail, the local graphs are single and converge in first derivatives to the original ones. Any violating separated pair would contradict the old strict radius by compactness. Any violating pair converging together contradicts the uniform strict curvature bound by Taylor's formula in a sufficiently small common tangent graph. This proves embeddedness and reach at least one throughout the continuous family.

## 5. Labels, topology and the two amplitudes

Choose in each rigid end region a compact disk neighborhood of the entrance and the six marks with open margins. This is possible by thickening a finite tree of paths inside the connected rigid patch of the [end-cap construction](R940-smooth-rotating-end-caps-with-connected-flat-entrances-and-full-reach.md). Attach the retained positive-width chain to these disks at its two ends. The turns and returns have no nonadjacent contacts, since in scaled coordinates they stay in the disjoint corridors of the interpolation and are single graphs. One may trim the two attachments and smooth boundary corners inside the open agreements. The union is a closed disk with open margins on a sphere. Its complement is one open disk.

The labels just used are actual material labels on the two caps, all the rigid returns and all the exact saddle strips. Their maps agree on open collars in those labels. These labels extend to the rest of the spheres continuously in $C^2$. For instance on a short parameter interval identify nearby surfaces by a smooth ambient transverse field to the starting surface, using local projection along this field. A smooth transverse field exists by uniformly approximating the continuous unit normal in a tubular neighborhood. Its small segments give product charts by transversality and compactness. The resulting near-identity identification differs in $C^2$ by a small amount from the prescribed label transport on its open material neighborhood. Cut off this difference in the ambient space within the neighborhood and project back to the new surface along the same transverse field. The resulting map is a diffeomorphism by first derivative smallness and compactness and equals the material transport on a slightly smaller neighborhood. A finite subdivision of the parameter interval supplies the labels on the entire sphere. The restriction of the initial metric to the assigned neighborhood is therefore the actual metric of all the poses there.

The upper graph changes, end regularizations and translations converge uniformly to the [original rounded geometries](R940-a-rounded-twisted-box-with-true-initial-diameter-and-two-sided-tube.md), and the rigid marks to the designated twelve marks there. The additional displacement (2) is $O(\delta^2)$. Thus all errors can be kept inside the strict tolerances of the [twelve-mark proof](R940-twelve-rigid-end-marks-beat-all-reflections-on-a-twisted-shell.md), giving the diameter and the two simultaneous lower bounds at the start of this note, including comparisons by improper rigid motions.

The installed chain need only use one sufficiently large finite number of turns and one finite exact saddle replacement in each. Increasing the number of turns or narrowing the free disk is not a proof of a common metric on the remaining side wall.
