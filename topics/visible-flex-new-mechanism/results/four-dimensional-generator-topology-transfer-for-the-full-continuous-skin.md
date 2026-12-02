# Transferring the topology of a full continuous skin from an addressed rational torus

For either compact half-shrink generating family $J_i$ use squared physical radii $q^2$ and the signed defining function
$$
 S_i(x)=\min_\lambda\{|x-\bar c|^2+\tfrac12\operatorname{Var}_\lambda(c)-\operatorname{mean}_\lambda q^2\}.
$$
It has globally 2-Lipschitz gradient by the proximal formula. Fix one number $R$ greater than or equal to every generator radius in **both** families, including rounded original finite radii. Embed each family into $\mathbb R^4$ by $(c,q^2)\mapsto(c,h)$ with $h=\sqrt{R^2-q^2}$. Let $e$ be an upper bound on the ordinary Hausdorff distance between the two compact lifted sets.

For every $x\in\mathbb R^3$,
$$
 \big|\sqrt{S_1(x)+R^2}-\sqrt{S_0(x)+R^2}\big|\le e.                    \tag{1}
$$
Indeed use a minimizing finite probability combination in the first family, and choose a point in the other family within lifted distance $e$ for each support point. Preserve its probabilities. For any such combination the square root of its objective plus $R^2$ is the Hilbert norm of the three joint blocks
$$
        (x-\bar c,\ (c-\bar c)/\sqrt2,\ h).
$$
The last two blocks have the weighted $L^2$ norm. The squared norm of the difference between the two vectors is
$$
 |\overline{\Delta c}|^2+\tfrac12\operatorname{Var}(\Delta c)+\operatorname{mean}|\Delta h|^2
 \ \le\ \operatorname{mean}(|\Delta c|^2+|\Delta h|^2)\le e^2.
$$
Apply the triangle inequality and then take the minimum in the second family. Repeat in the opposite direction. Finite minimizing combinations exist by compactness of the convex hull of the center and squared-lift data.

Suppose each whole zero set $M_i=\{S_i=0\}$ has $|\nabla S_i|\ge2\rho>0$. Each $M_i$ has reach at least $\rho$ by the normal Taylor estimate. Assume
$$
                       2Re+e^2<\rho^2.                                \tag{2}
$$
Choose any $0<t<\rho$ with $B=2\rho t-t^2>2Re+e^2$. For $p\in M_i$, let $n=\nabla S_i(p)/|\nabla S_i(p)|$. Taylor's inequality on the two normal segments gives $S_i(p+tn)\ge B$ and $S_i(p-tn)\le-B$. In particular $B\le R^2$ since $S_i\ge-R^2$. For the positive end, $\sqrt{R^2+B}>R+e$, so (1) gives $S_{1-i}(p+tn)>0$. At the negative end, $2Re+e^2<B\le R^2$ implies $e<R$ and $\sqrt{R^2-B}<R-e$, hence $S_{1-i}(p-tn)<0$. Continuity supplies at least one point of $M_{1-i}$ within $t$ of $p$. Reversing the roles yields
$$
                          d_H(M_0,M_1)\le t<\rho .
$$

Restricting the two nearest-point projections gives continuous maps $p_i:M_{1-i}\to M_i$. On $M_0$ the composition $p_0p_1$ is homotopic to the identity by mapping $x$ at time $a$ to $p_0((1-a)x+a p_1(x))$. The segment is at distance at most $t$ from $M_0$, so this projection is defined throughout. The same proof on $M_1$ supplies its inverse homotopy. Thus the two full boundaries are homotopy equivalent. If $M_0$ is a connected torus, $M_1$ is a connected compact orientable surface of genus one, by regularity of the signed level and classification of closed surfaces. This argument needs no topological inference from the new sample grid.

## Directed comparison of the actual two families

The reference is the archived exact binary-rational finite skin with 840 original centers and twelve auxiliary centers. Its independently verified minimum half-gradient exceeds $224279867937642/10^{15}$. The new original centers range over **all** true Frenet labels and have the same exact physical radius $r$. The twelve fixed auxiliary centers retain their addressed positions and use the rigorous cap reductions of the continuous dual program. Use $R=279/1000$ and check every old and new squared radius against $R^2$.

On every angular-transverse material panel, the true center lies within $e_c+E_c$ of the convex hull of its four stored integer-grid corners. Choose any one original finite site, and take the largest distance from its rounded representative to those four corners. By convexity, after adding $e_c+E_c$ and the directed finite-site rounding error this bounds the new-to-old spatial distance **throughout** that panel. In the other direction, for each of the 840 old true-point coordinates select a new actual node and add its directed discrepancy $e_c$ and the old rounding error to the integer distance. A floating search merely selects these pairs. The implementation verifies every selected squared distance as an integer, proves coordinate overflow bounds and checks the old coordinate rounding against its actual binary rational value. It takes the maximum over every panel and every old site in its respective direction. Original lifted height discrepancies and all twelve auxiliary height changes are separately enclosed by rational integer-square-root comparisons. The auxiliary spatial changes vanish identically by an input coordinate comparison.

The program records the complete input hashes, the exact lifted upper bound and a rational $t$ satisfying (2) if available. This transfer can be evaluated before a completed continuous reach calculation. In that case it reports the explicit topology implication contingent on the stated whole-level gradient bound. Supplying the successful, addressed full dual result establishes that remaining premise; it may equivalently be combined later with the independently archived transfer result by checking the common geometry, target and two input hashes. The former finite tetrahedra and homology are preserved as inputs to the theorem and are not recomputed.


## Actual unconditional lift comparison and conditional conclusion

Run [46925676911](https://github.com/Rogerhu12/math-research-public/actions/runs/46925676911) compares the complete new true generator family with the previously certified finite family, without repeating the finite triangulation. With $R=279/1000$ it proves
$$e\le 5045389441833/281474976710656.$$
It also verifies the normal-fiber test in this theorem at $\rho=2413285256921/10995116277760$, $t=2413285256921/21990232555520$. Every endpoint radius change and whole-panel tail is included; the exact details and receipt are in [the compact state](../computations/true-material-topology-ring-returns-20261202.json). The new continuous half-gradient lower bound has not passed. Therefore the topology transfer is still conditional, even though the unconditional four-dimensional comparison and the scalar tube test are proved. The unresolved dual frontier is recorded separately, and is not an assertion of thinness or non-torus topology.
