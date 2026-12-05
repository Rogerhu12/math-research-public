# Cyclic order and reach shortcuts bound the two curved legs of a cylindrical sphere for every boundary reparametrization

**Proved.** Let $\Sigma$ be a closed embedded $C^2$ sphere of reach at least $r$. Four disjoint simple curves are prescribed as four successive latitudes in a rotational reference metric. The second and third curves bound a true product cylinder of physical height $b$ and section arclength factor $P$. Its end curves are denoted $C_-,C_+$ and the outer curves $A,B$. Suppose a material registration has pointwise metric bounds $(1-\epsilon)g\le I\le (1+\epsilon)g$. On each of the four spatial circles allow an arbitrary degree-one or orientation-reversing homeomorphism of the angular label. Write $L_-,L_c,L_+$ for the successive meridian lengths in $g$.

For two spatial circles $V,W$, let $F(V,W)$ be the infimum over all circle homeomorphisms $f$ of $\max_u |V(u)-W(f(u))|$. Each reference meridian gives an actual path of length at most $\sqrt{1+\epsilon}$ times the reference separation. The whole set of these meridians induces a single homeomorphism between the two boundary circles. Hence
$$
 F(A,C_-)\le\sqrt{1+\epsilon}L_-,\qquad
 F(C_+,B)\le\sqrt{1+\epsilon}L_+ .
$$
The same argument on the closed material subannulus between the central circles gives $b\le\sqrt{1+\epsilon}L_c$, since its meridian remains in the true product cylinder. A physical axial generator gives the reverse bound $\sqrt{1-\epsilon}L_c\le b$. This last assertion uses the global reference meridian coordinate, whose variation along any surface path is bounded by its $g$-length. It applies also to routes leaving the central subannulus.

## Lower bounds for all cyclic matchings

Partition the two parameter circles into $n$ and $m$ equal angular cells. For each pair $(i,j)$ find an integer $d_{ij}$ with $d_{ij}/S$ no greater than the Euclidean distance between any two points of their whole cells. An enclosing spatial ball per cell and a downward integer square root for the center distance give such entries.

For a threshold $t$, mark cells with $d_{ij}\le t$. Lift both indices periodically and allow horizontal, vertical and diagonal forward moves between marked cells. An increasing homeomorphism with maximal distance at most $t/S$ supplies a path from some $(0,j)$ to $(n,j+m)$, with $0\le j<m$. Indeed, start inside the zeroth source arc, lift the continuous angular graph and follow it for one turn. Each crossing goes to a successive source or target cell. A corner crossing can advance both indices at once. If an endpoint lies exactly on a division, the incident closed cells contain that physical endpoint and the same choice can be made at both ends. For a decreasing homeomorphism first reverse the target cyclic order. Thus the smallest feasible integer threshold divided by $S$, minimized over the two orientations, is a rigorous lower bound for $F$. Even when the threshold is feasible, an actual bounded-distance matching still needs its own construction. Keeping the stronger rigid-phase correspondence instead requires the two original arclength parameterizations up to sign and constant shift.

A finite decision procedure propagates sets of possible starting indices. In each admitted cell take the union from the previous source row, the preceding target column and their diagonal predecessor. On the initial row insert the starting index of each cell in the first target period. Disallowed cells carry the empty set. After $n$ source advances the answer is positive exactly when row $n$, column $j+m$, contains the bit $j$. Bisection on integer thresholds computes the discrete bottleneck. The symmetric Hausdorff lower bound follows by taking the greater of the two directed max-min values in the same distance table.

## Upper bounds and elimination of three lengths

For any hard point $X$ and any cylinder point $Y$ with $d=|X-Y|<2r$, the full surface contains a route of length at most $2r\arcsin(d/(2r))$ from $X$ to $Y$. Following an axial generator to the chosen cylinder end adds exactly the difference of the two physical heights. The resulting upper costs $U_-,U_+$ obey $\sqrt{1-\epsilon}L_i\le U_i$. Independently, a cross-circle route of length at most $U$ gives $\sqrt{1-\epsilon}(L_-+L_c+L_+)\le U$. These are full-surface upper estimates. The argument only needs the four circles to be successive material latitudes and the middle subannulus to be the stated physical cylinder.

If $M_-,M_+$ are lower bounds obtained from the matching table, every feasible registration satisfies
$$
 M_i\sqrt{1-\epsilon}\le U_i\sqrt{1+\epsilon},\qquad
 (M_-+b+M_+)\sqrt{1-\epsilon}
 \le \min(U,U_-+b+U_+)\sqrt{1+\epsilon}.
$$
An unavailable upper estimate can be omitted. When the outer hard labels are fixed up to rigid phases, the [all-phase outer distance](R938-a-separating-nonround-cylindrical-band-controls-all-registered-cap-distances-and-both-orders-of-hard-normal-balls.md) supplies an additional lower bound for the left-hand numerator. For a tested lower and upper pair $(A,D)$ with $A>D$ the relative error is at least $(A^2-D^2)/(A^2+D^2)$. The four-latitude assertion imposes a specific material placement on the two ends of the cylinder. Without that placement the separately bounded $L_i$ have no prescribed meaning. [Directed cyclic-order and short-route calculation](../scripts/r939_bound_each_curved_cylindrical_leg_under_arbitrary_material_circle_labels_by_cyclic_frechet_paths_and_reach_shortcuts.py)
