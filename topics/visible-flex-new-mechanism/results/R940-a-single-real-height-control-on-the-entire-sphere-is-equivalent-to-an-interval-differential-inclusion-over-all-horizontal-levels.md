# A complete height-control problem in one independent variable

Fix a connected physical $C^2$ sphere with its oriented tangent data, a radius $r>0$, a diameter bound $d$, and a diagonal positive ray certificate. Consider all $C^2$ increasing changes of physical height, with prescribed rigid translations on hard height bands. The [eight-invariant formula](R940-the-full-focal-diameter-and-linear-ray-constraints-under-a-global-height-law-have-eight-exact-scalar-inputs-per-material-point.md) reduces existence of such a change satisfying the strict focal, diameter and single-ray support conditions to a scalar differential inclusion. This statement allows the complete height function to vary. Finite-dimensional searches can test a chosen subset of those laws.

At level $y$, write $h=\Psi(y)$, $p=\Psi'(y)>0$ and $a=p'(y)$. Diameter and support use only $(h,p)$. Each material point on this level has fixed data $n=N_y$, $m=1-n^2$, $T=\mathrm{tr}\,S$, $K=\det S$, $V=II(\nabla Y,\nabla Y)$. Write $\beta=1+(p^2-1)m$ and $\ell=\sqrt{\beta}/p$. For $m>0$ take the original orthonormal frame whose first vector points along $\nabla Y$. Its second form has entries
$$
h_{11}=V/m,\qquad h_{22}=T-h_{11},\qquad h_{12}^2=h_{11}h_{22}-K .
$$
The two positive focal pencils have diagonal entries $\beta\pm r(h_{11}+a n m/p)/\ell$, $1\pm r h_{22}/\ell$ and off-diagonal entries $\pm rh_{12}/\ell$. The necessary and sufficient strict tests are therefore
$$
C_\pm=1\pm rh_{22}/\ell>0,\qquad
\beta\pm rh_{11}/\ell-(r/\ell)^2h_{12}^2/C_\pm
\ \pm r n m a/(p\ell)>0 .
$$
For fixed state $(y,p)$ these are affine half-line constraints on $a$. A zero coefficient leaves a condition only on $p$. If $m=0$, the original world height has zero intrinsic gradient, both pencils reduce to $G\pm rII/\ell$, and again the test is independent of $a$. The inequalities apply also on critical level sets with several components.

Intersect all these constraints over the complete level. If any $C_\pm$ or slope-independent condition fails, the acceleration set is empty. Otherwise the intersection is an interval $I(y,p)$ with endpoint inclusion governed by the strict pointwise inequalities. Intersect the diameter and support windows over the same level to get a state set $D(y)$. A single admissible height law exists exactly when one can find a $C^1$ function $p>0$ and a $C^2$ function $h$ satisfying
$$
h'=p,\qquad p'(y)\in I(y,p(y)),\qquad (h(y),p(y))\in D(y)
$$
throughout the whole height range and meeting the prescribed hard-band translations. Necessity is substitution. Conversely the physical map defined by $h$ preserves embedding and orientation, the two Schur tests give the true focal bound, and the single positive ray theorem gives the tube bound. For a centrally symmetric sphere an odd law preserves the symmetry and the pointwise bound $2|F'|\le d$ is exact for its diameter. If full embeddings at a sequence of times are under consideration, use the common-material compatibility test as well.

No inequality here asserts reach to be equivalent to the existence of a single positive ray certificate. The equivalence describes the simultaneous focal, support and diameter conditions for the specified global class of height laws. A continuous solver needs enclosures of the original material invariants over every level, rank-complete horizontal fibers, and the actual boundary data. An optimization on finitely sampled levels reports a necessary screening constraint and the realized finite prices.
