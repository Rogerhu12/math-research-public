# Four-corner enclosures for both orders of the annular normal balls

Use the [continuous rolling annulus](./R940-a-continuous-family-of-exact-closure-roots-and-global-separation-from-small-transverse-boxes.md) and [first-turn reduction](./R940-the-first-turn-has-both-tangent-balls-even-against-the-whole-oblique-flat-wing.md). The tests below are **sufficient** on the exact continuous family. In particular one can check all the nonlocal pairs using four corners of each small patch, even when a test using unconstrained distances between bounding boxes would fail.

## Interpolation of a patch

Cut the return at its actual ruling joins, and at any further fixed fractions of each midline length. Include the middle of the middle gap. Use the parameter $s$ of the midline relative to the exit at $v=0$, and $v\in[-.24,.24]$. Write $z=s-qv$ for longitudinal material coordinate relative to that same exit. On a gap the frame is constant, $X$ and $q$ are affine in $s$, and the surface point and its normal are
$$
 x=X+v(V-qT),\qquad n=N.
$$
All three of $x,n,z$ are exactly bilinear in the normalized midline coordinate and $v$. On a turn, $q$ and $V-qT$ are constant and $z$ is again bilinear.

Let $\ell$ be the cut length in $s$, and $K=1.078$. On a turn the Euclidean error in the bilinear interpolation of $x$ using **actual** corner values is at most $K\ell^2/8$, since $|X''|\le K$. For the normal one may use
$$
 K^2\ell^2/8+.00156.
$$
Indeed write $L$ for the entire length of the turn, $e=.00072$, $k$ for the mean signed midline curvature coefficient and $p=\sqrt{1+q^2}$. The normal moves on a unit circle with angle $kp$ times the integral of the two-ended ramp profile normalized to mean one. Compare with the constant-rate angle $kps$ measured from the turn's start. The cumulative delay before normalization is between $0$ and $e$ because the two omitted ramp areas sum to $e$. Thus the magnitude of the angle discrepancy is bounded by
$$
 |k|p\, Le/(L-e) \le K e < .00078.
$$
The constant-rate normal has second derivative norm at most $K^2$. Comparison at a point and interpolation of the endpoint errors costs at most twice $.00078$. This argument needs no derivative bound on the ramps.

It is convenient to take even the **corner** values on interior cuts from the simpler constant-rate arc, charging an additional $.00078$ in the normal and $.00057$ in position at such vertices. In fact the longitudinal tangent rotates about the same axis. Its difference has length at most the angle discrepancy. Integrating over length at most $.71$ gives the stated positional allowance. There is no extra error in $v(V-qT)$. At actual joins use the true endpoint enclosures without this substitution. This rule applies also to the reversed patches by the half turn, with $z$ reflected about the middle value.

For clarity, if $d$ is the distance from the beginning of a turn, $P=T+qV$, $Z=(kpd)^2$, $C(Z)=\cos\sqrt Z$, $S(Z)=\sin\sqrt Z/\sqrt Z$ with the removable value at zero, the untapered corner formulas before adding the ruling offset are
$$
 \begin{split}
 N_d&=C(Z)N+kdS(Z)P,\\
 X_d&=X+dT+d(S(Z)-1)P/p^2
       -kd^2 S(Z/4)^2N/2 .
 \end{split}
$$
They follow by integrating the circular rotation of $P/p,N$ and preserving the component of $T$ along the ruling.

## Support tests with the material separation retained

Fix $0<R\le.92$. For one patch use nominal vertices $x_i,n_i,z_i$, vertex errors $a_i,b_i,c_i$ in Euclidean norm or absolute value, and interpolation errors $A,B$ as above. For a translation $h=0,\pm R$ set
$$
 y_i(h)=x_i+h n_i,\qquad E_i(h)=a_i+A+|h|(b_i+B).
$$
Any actual translated point is within the bilinear average of $E_i(h)$ of the bilinear average of $y_i(h)$. The *same weights* bound its longitudinal variable by the averages of $z_i\pm c_i$.

For two patches in increasing parameter order first exclude a reverse longitudinal difference $\ge2.81$ by vertex bounds, and check that the longitudinal spread on a single patch is $<2.81$. Only $z'-z\ge2.81$ then needs an explicit test. For given $h,h',r$ choose any vector $w$ with $|w|\le1$ and any $m\ge0$. Check for all sixteen vertex pairs
$$
 w\cdot(y'_j(h')-y_i(h))-E_i(h)-E'_j(h')-r
 >
 m\big(z'_j+c'_j-z_i+c_i-2.809999\big).
$$
Taking the product of the two interpolation weights proves distance $>r$ for every required translated pair. In particular, this proof does not infer that all pairs of corners themselves must have large longitudinal difference. The multiplier may be proposed by intersecting linear bounds on $m$ and then verified directly.

Use $(h,h',r)=(0,0,2R)$ or all four $(\pm R,0,R),(0,\pm R,R)$. The former suffices by the triangle inequality. The latter directly give both orders and signs. The [short-segment argument](./R940-the-first-turn-has-both-tangent-balls-even-against-the-whole-oblique-flat-wing.md) covers the omitted longitudinal differences.

## Test against both entire wings

The [flat-graph reduction](./R940-all-mixed-normal-ball-tests-of-the-even-roll-reduce-to-two-flat-graphs.md) separates the curved core, and symmetry reduces the rest to the right plate against **both halves** of the return. Use an origin at the right exit at $v=0$, its outgoing planar directrix tangent $J$, and its plate normal $N_0$. Enlarge the plate to the whole half plane with $J$ coordinate nonpositive and $N_0$ coordinate zero. Let $x_*$ be this origin. For a return patch, $h,h',r$ as before, choose any $u\ge0,v\in\mathbb R$ with $u^2+v^2\le1$. It suffices to have at its four vertices
$$
 (uJ+vN_0)\cdot(y_i(h)-x_*)-v h'-E_i(h)>r .
$$
This is the support inequality against the enlarged translated plate, since its support is attained along the exit line. Again either the unshifted diameter test or the four signed radius tests suffice. The first gap and turn at each end are already covered even where this enlargement would be too coarse.

All choices of directions and multipliers above are witnesses for inequalities, so their construction does not require finding an exact optimum. Subdivision of a spatial patch allows new choices of these witnesses without changing the physical path or the control interpolation. The conclusion concerns the two-sided normal-ball inequalities on an annular subset. It includes neither cap nor any claim about nearest-point projection at its boundary.
