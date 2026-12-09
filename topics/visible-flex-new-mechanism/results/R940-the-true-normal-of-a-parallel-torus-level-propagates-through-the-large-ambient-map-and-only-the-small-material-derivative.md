# Sharper normal cones on a parallel level with a material-dependent displacement

On the actual G2 torus, the true middle-phase input is a map $Y$ onto an exact signed-distance level, followed by ambient changes and a registered additive displacement. Write $F=\Phi(Y)A+C$, with $C$ expressed through the material coordinates. At a material point the signed level normal is the normal at its unique original foot. The certified foot box therefore encloses $Y=X(q)+a n(q)$ directly at the fixed signed distance $a$. For the row-vector convention, the ambient part has normal direction $n(q)\operatorname{cof}(D\Phi\, A)$, with its final length normalized.

Let $T$ consist of the actual two parameter derivatives of $F$. Set $B=T-DC$, where $DC$ uses those same two parameter directions. If $BB^\top$ is nonsingular, then
$$
K=I+B^\top(BB^\top)^{-1}DC,\qquad BK=T.
$$
The final material normal direction is the already conditioned ambient normal multiplied by $\operatorname{cof} K$. This identity gives the tangent-plane transformation even without choosing an ambient extension of $C$. All nonzero norms and the sign when intersecting the original unit normal are checked. The interval width of the large raw tangents affects the second transformation through the small material derivative.

The G2 input has 123 genuinely enclosed middle-phase two-jets. The original fifteen and the additional 108 required 120 and 864 normal-coordinate inclusions, respectively. All 123 focal ratios at working radius 0.955 are rigorously below $1098783135021/1099511627776$. Among 15,006 ordered distinct normal–chord pairs, 14,171 were strictly covered and 835 remained undecided. The second source, run 48232101046, job 148058205877, is artifact 16250880526 (75,703 bytes, SHA-256 `43d525595a15b64f21e383ccbb4ec857b98a44da9048fcce7e4cd058e72a0ee5`). Its full diameter lower bound gives a required radius greater than 0.95110704.

This follow-up reuses the previously certified foot boxes. The rows in an interval Newton batch can return in a different order from the query. Within each batch, the calculation retains every foot whose reconstructed world position can meet the original position box of the material being priced. This includes all true assignments. The actual ambient Jacobian is evaluated on three independent world directions. The resulting position and normal enclosures are intersected with the original ones before repricing the unresolved chords. None of these pointwise comparisons asserts a full continuous tube.


On the same fixed G2 physical field, run 48232974821, job 148061106473, certified unique original foot-to-material assignments for all 123 boxes. The conditioned level-normal and position test certified another 455 of the original 835 uncertain chords. Among all 15,006 ordered pairs, 14,626 are now strictly covered at radius 0.955, 380 remain undecided and there are no strict exclusions in this bank. Its largest remaining ratio has upper bound $629314043/536870912$ at the ordered pair $84,82$. Artifact 16251435470 (18,980 bytes, SHA-256 `652650d0919e4ceafaaef7f04e4b0a17303b20eaff01e83ad8e0d056802ea3ca`) preserves every retained position, normal, and unresolved pair.


## A second-order chord test on the actual joined successor

Let $Y_i,Y_j$ be the true positions on the original parallel level, $e=Y_j-Y_i$, and $n$ the final normal at source $i$. For the actual post-level maps $F=\Phi(Y) A+C$, write $w=D\Phi(Y_i)A n$ in compatible column-vector notation, $\nu=\nabla d(Y_i)$, $c=w\cdot\nu$, and $w_T=w-c\nu$. Since $d(Y_i)=d(Y_j)$, Taylor's integral identity on the entire segment $L(s)=Y_i+se$ gives
$$
n\cdot(F_j-F_i)=w_T\cdot e+n\cdot(C_j-C_i)+\int_0^1(1-s)\big[n\cdot (D^2\Phi(L(s))[e,e]A)-c\,e^\top D^2d(L(s))e\big]ds.
$$
The same signed-level identity removes the uncertain first-order normal height on short physical chords. A subinterval contributes the exact nonnegative integral of $1-s$ times an enclosure of its integrand. The signed Hessian on each such subinterval is reconstructed from a normal-coordinate inclusion for the *entire spatial segment box*. The physical Hessian is evaluated on the same box and chord direction. The test requires control along the whole intervening segment inside the original normal tube; endpoint data alone do not establish the integral bound.

The first calculation applies this identity to the actual joined two-step physical image of run 48233595510. The material registration is an invertible relabelling of this image. Thirty-two configurations are selected adaptively from the broadest unresolved short ordered pairs only after all 15,006 ordinary tests have been repriced on the changed physical field.
