# Sharper normal cones on a parallel level with a material-dependent displacement

On the actual G2 torus, the true middle-phase input is a map $Y$ onto an exact signed-distance level, followed by ambient changes and a registered additive displacement. Write $F=\Phi(Y)A+C$, with $C$ expressed through the material coordinates. At a material point the signed level normal is the normal at its unique original foot. The certified foot box therefore encloses $Y=X(q)+a n(q)$ directly at the fixed signed distance $a$. For the row-vector convention, the ambient part has normal direction $n(q)\operatorname{cof}(D\Phi\, A)$, with its final length normalized.

Let $T$ consist of the actual two parameter derivatives of $F$. Set $B=T-DC$, where $DC$ uses those same two parameter directions. If $BB^\top$ is nonsingular, then
$$
K=I+B^\top(BB^\top)^{-1}DC,\qquad BK=T.
$$
The final material normal direction is the already conditioned ambient normal multiplied by $\operatorname{cof} K$. This identity gives the tangent-plane transformation even without choosing an ambient extension of $C$. All nonzero norms and the sign when intersecting the original unit normal are checked. The interval width of the large raw tangents affects the second transformation through the small material derivative.

The G2 input has 123 genuinely enclosed middle-phase two-jets. The original fifteen and the additional 108 required 120 and 864 normal-coordinate inclusions, respectively. All 123 focal ratios at working radius 0.955 are rigorously below $1098783135021/1099511627776$. Among 15,006 ordered distinct normal–chord pairs, 14,171 were strictly covered and 835 remained undecided. The second source, run 48232101046, job 148058205877, is artifact 16250880526 (75,703 bytes, SHA-256 `43d525595a15b64f21e383ccbb4ec857b98a44da9048fcce7e4cd058e72a0ee5`). Its full diameter lower bound gives a required radius greater than 0.95110704.

This follow-up reuses the previously certified foot boxes. The rows in an interval Newton batch can return in a different order from the query. Within each batch, the calculation retains every foot whose reconstructed world position can meet the original position box of the material being priced. This includes all true assignments. The actual ambient Jacobian is evaluated on three independent world directions. The resulting position and normal enclosures are intersected with the original ones before repricing the unresolved chords. None of these pointwise comparisons asserts a full continuous tube.
