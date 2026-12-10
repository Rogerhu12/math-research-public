# A short integral relation for the actual CM evaluations at full level

**Proved.** This gives a rank-one tool beyond the case where a whole eigenspace has rank zero. Let $I=\mathbf Q(i)$, $O=\mathbf Z[i]$, $A:y^2=x^3-x$ with a fixed rational invariant differential and period lattice $\Omega O$. Let $p>37$ be an actual exceptional prime of $E/\mathbf Q$ with rotation field $I$. Put $N=12p$, $J=j(E)$, $H=h(J)$ the absolute logarithmic height and
$$
                   L=I(E[N],A[N]).
$$
Use the full arithmetic curve $X(N)$ and the product $\mathcal J$ of its component Jacobians. Use one embedding of $I$ and exterior coefficients in
$$
        \mathcal H=\operatorname{Hom}_{\overline{\mathbf Q}}(\mathcal J,A)
                                    \otimes_O\overline{\mathbf Q}.
$$
Write $Z$ for the original full marking minus the cusp average on its component, in the Jacobian with rational coefficients.

Let $W\subset\mathcal H$ have dimension $D>0$. Assume:

* It descends under exterior coefficient conjugation over $I$ and its rationalized maps are defined over $L$.
* For a basis of its differentials, the periods divided by $\Omega$ on the oriented Manin edges of all components have a common positive integer denominator $p^{O(1)}$ and absolute values at most $p^{O(1)}$ at **all** conjugates.
* In the usual width-$N$ parameters at standard cusps on the components, the Fourier coefficients of these same differentials at index $j$ have a simultaneous denominator dividing an integer $p^{O(1)}$ and all conjugates are bounded by $(p(1+j))^{O(1)}$.

If the evaluation $W\to A(L)\otimes_O\overline{\mathbf Q}$ at $Z$ has rank at most $D/2$, there is a **nonzero actual homomorphism** $F\in W$ with the following properties:

1. Its edge periods divided by $\Omega$ lie in $O$ and have absolute value at most $(p(1+H))^{C}$, with $C$ depending only on the absolute constants in the hypotheses.
2. On each component the map $P\mapsto F([P]-[c])$ takes every cusp to zero, for any choice of cusp $c$ on the component. It takes the original marked point to torsion killed by a positive integer $p^{O(1)}$.
3. The same periods bound its differential on any cusp disk: its coefficients at positive indices $j$ in $dt/t$ have modulus at most $(p(1+H))^{C'}(1+j)^{C'}$ with another absolute exponent.

The hypotheses concern a polynomial-size presentation over algebraic coefficients. They do not assume a small integral basis of actual maps, a bound for a regulator, or an estimate for the degree of a chosen isogeny to a CM power.

## 1. Integral periods and volume

Take the coordinate vector of normalized edge periods. There are $s\le p^{O(1)}$ edges, since each oriented Farey edge is a translate of $\{0,\infty\}$ and the full group of markings has polynomial size. The map is injective: on actual homomorphisms the closed periods detect the homomorphism, and their coordinates in $O$ preserve this injection on extending scalars. On a relative edge the period of a genuine homomorphism is in $I$, because its endpoints have torsion difference by Manin–Drinfeld. Thus these coordinates also respect **exterior** conjugation.

In the resulting $I$-rational subspace of $\mathbf C^s$ take the lattice $\Lambda=W\cap O^s$ (identifying maps with their period vectors). Its elements are actual homomorphisms. Indeed closed periods are integral combinations of the edges in the ideal triangulation compactified by cusps. Integration to $\mathbf C/\Omega O$ defines the required map, algebraic by the Jacobian property and algebraicity of complex homomorphisms, and the injectivity identifies it with the original element. It is defined over $L$ by descent, since the rationalized maps are defined there. Every two cusps on a component are joined by an edge path, so their difference maps to zero. Thus evaluation at $Z$ is simply the value at the point relative to any cusp; it belongs to $A(L)$ since the cusps are cyclotomic.

The real covolume of $\Lambda$ is at most $p^{C_0D}$. In fact $\Lambda$ is saturated in $O^s$ and $O$ is a PID, so the wedge of a lattice basis has primitive Plücker coordinates $z$ over $O$. Clearing the stated common denominator in the given algebraic basis and taking its wedge gives $a z$, with $a$ an algebraic integer by primitivity. All its conjugates have Euclidean norm $\le p^{O(D)}$ by Hadamard's inequality and $s\le p^{O(1)}$. At some embedding $|a|\ge1$ and $z$ has the same norm at both embeddings of $I$. The covolume equals $\|z\|^2$, by the Hermitian Gram determinant and covolume one of $O$.

Consequently the Euclidean ball of radius $B\ge1$ contains at least
$$
                         (B/p^{C_1})^{2D}                         \tag{1}
$$
lattice vectors. Indeed a translate of the ball of radius $B/2$ contains at least its volume divided by the covolume in lattice points, and subtraction of one of them suffices. The unit ball volume costs only a further $p^{O(D)}$.

## 2. Analytic norm control

For a vector of radius $B$, write $\omega$ for the pullback differential. Its squared norm $(i/2)\int\omega\wedge\bar\omega$ is $O(p^{C_2} B^2)$. To see this take the simplicial cup product of the two edge integration cochains, in a common ordering of the vertices, and evaluate on the oriented fundamental cycle. By de Rham comparison this is the wedge integral. On every triangle the contribution is a product of two edge integrals, up to sign.
 The ideal Farey triangles after adding the cusps give this calculation also with identified sides, using the ordered triangular cell structure: adjacent vertices in a triangle are distinct modulo the full level since the primitive columns have determinant one. There are polynomially many faces. In particular each nonconstant component map to $A$ has degree $O(p^{C_2}B^2)$, by the area formula with the fixed area of $A$.

For the coefficient estimate write $\omega=F(\tau)d\tau$, $\tau=X+iY$. On any translate of the usual fundamental region with the coordinate restored to $\Im\tau\ge\sqrt3/2$, the disk of radius $Y/4$ around $\tau$ injects into the full-level component when $Y\le N$. Indeed a matrix with nonzero lower left entry of absolute value at least $N$ would take its points to imaginary part at most $1/(N^2(3Y/4))$, while translations have step $N$. The mean-value inequality gives $Y|F(\tau)|\ll\|\omega\|_2$. Higher in the cusp, at $Y>N$, use holomorphy and vanishing at $t=0$ in $t=\exp(2\pi i\tau/N)$ and the maximum principle on the circle $Y=N$ applied to $F/t$. This gives the same invariant bound, hence it holds everywhere by translating the fundamental regions. Fourier integration at $Y=N/j$ now gives $|b_j|\ll j\|\omega\|_2$ in $dt/t$. This proves the asserted analytic control.

## 3. Height of the original values on many short maps

First fix $B=p^{C_3}$ with $C_3$ a sufficiently large absolute constant. We can extract $r>3D/4$ independent vectors over $O$ in that ball. Otherwise all the vectors lie in a real subspace of dimension at most $3D/2$ (take the complex span). Distinct points of $O^s$ are at distance at least one, so packing gives at most $(1+2B)^{3D/2}$ points, contradicting (1). Denote the selected maps by $F_i$.

For $P_i=F_i(Z)$ we claim
$$
                         \widehat h(P_i)\le p^{C_4}(1+H).         \tag{2}
$$
We give the height argument to avoid any uniformity assumption about the maps. Use the component of the original point, based at its standard cusp. A constant map is zero. Otherwise $u=x_A\circ F_i$ on this pointed curve has degree $d\le p^{O(1)}$ by §2; the modular function $j$ has degree $e\le p^{O(1)}$. There is a polynomial relation over $\overline{\mathbf Q}$ of degree at most $d$ in $j$ and at most $e$ in $u$: take the image in $\mathbf P^1\times\mathbf P^1$ and intersect with its two fiber classes. We show a relation with polynomial logarithmic height exists.

The coefficient vector of $F_i$ in the original algebraic basis is obtained from one invertible $D$-row minor of the edge period matrix. By the bounds for the cleared entries of this matrix and the integral edge vector of size $B$, Cramer's rule gives height $p^{O(1)}$ for each coordinate, using the absolute logarithmic height throughout. Indeed every cleared determinant is integral with all conjugates of modulus at most $p^{O(D)}$. Thus all Fourier coefficients of the differential through any polynomially bounded index have heights at most $p^{O(1)}$ by the last hypothesis. The same holds after formal integration in $t$ with zero constant term, dividing the $j$-th coefficient by $j$.

Explicitly, at the origin of $A$ put $w=-x_A/y_A$, $v=1/x_A$. Then $v=w^2(1-v^2)$, so $v$ is a fixed integral series in $w$ of order two, convergent over $\mathbf C$ near zero. The fixed differential $dx_A/(2y_A)$ is $w\,dv/(2v)$. Its series has coefficients with at most exponential growth and denominators dividing two. A different fixed rational normalization is harmless. Its formal integral has nonzero linear term, and its inverse series has coefficients of polynomial logarithmic height through each polynomial cutoff. For example, Lagrange inversion expresses the degree-$a$ coefficient by $1/a$ times a coefficient of the $a$-th power of the reciprocal of the integral divided by $w$. Through order $a$ the original integral coefficients have a common denominator dividing a fixed exponential times $(a+1)!$. The truncated geometric-series expansion therefore has logarithmic height polynomial in $a$.

Compose this fixed inverse with the integrated differential and then with $v(w)$ to obtain $v(t)=1/u(t)$; it is regular at the cusp. All required coefficients of this composition have height $p^{O(1)}$: truncated powers of positive-order series involve at most the cutoff many factors, and one may use the joint affine height of their inputs (bounded by the sum of their heights), with polynomial degree and polynomial logarithm of the number and size of the terms. This also explains the preceding reciprocal-series estimate. The usual expansion of $j$ in $t^N$ has the same bounds, directly from $E_4^3/\Delta$ and the product for $\Delta$.

Use $v$ in place of $u$, which leaves the bidegree bounds unchanged. Require all coefficients of the linear combination of the monomials $j^a v^b$, $0\le a\le d$, $0\le b\le e$, from index $-Nd$ through $2de$ to vanish at the cusp. These are polynomially many linear equations of polynomial logarithmic height in polynomially many unknowns, with nonzero kernel by the image relation. Conversely they imply the identity because the total pole degree is at most $2de$. Minors yield a nonzero coefficient vector of height $p^{O(1)}$ (fix one free coordinate and solve an invertible subsystem). If every coefficient in $v$ vanishes at $j=J$, divide out the largest common power of $j-J$; equivalently use the first nonzero divided derivative at $J$. This is still a relation in the function field after division, so its specialization at a finite $v(P_0)$ is valid. The specialized polynomial is nonzero with height $\le p^{O(1)}(1+H)$. The elementary root height bound, invariance under inversion and the fixed comparison of canonical and naive height on $A$ give (2); a zero or pole of $u$ is already a torsion value.

## 4. The point lattice and an integral collision

Two distinct primes $\ell_1,\ell_2$ of size $p^{O(1)}$ congruent to $-1\bmod N$ give a common annihilator $p^{O(1)}$ of $A(L)_{\rm tors}$, as in [the signed marking theorem, §§3,5](R2119-the-signed-four-level-mark-and-both-parts-of-the-original-gaussian-contact.md). One uses Linnik's theorem with the second modulus enlarged by $\ell_1$. At either prime the residue degree divides a fixed even $s$: both actions on $p$-torsion have square one, by the actual field $I$ and the congruence, and the level twelve groups have bounded exponent. Thus $M_\ell=|(-\ell)^{s/2}-1|$ kills the reduction of every $A(L)$-point at every prime above $\ell$.

The same observation yields a lower bound $p^{-C_5}$ for the positive canonical heights in $A(L)$. Indeed the ramification index at $\ell$ is bounded absolutely. On $E[p]$ the potentially good inertia at $\ell>3$ has bounded order, and in potentially multiplicative reduction the unipotent part is absent by the normalizer, so only a possible quadratic sign remains. The level-twelve factors have bounded sizes and the reference has good reduction there. For a nontorsion point $Q$, the nonzero $M_\ell Q$ lies in the formal disk of zero at every place above $\ell$, giving $-v_\ell(x_A(M_\ell Q))\ge 2/e_{\rm ram}$ there. Thus $h(x_A(M_\ell Q))\gg\log\ell$. Comparing to $2M_\ell^2\widehat h(Q)$ up to a fixed additive constant proves the bound for large $p$; bounded levels can be absorbed by the bounded-degree Northcott property.

The $O$-span of the $P_i$ modulo torsion is a Euclidean lattice in the canonical-height norm of **real** dimension at most $D$, because its $I$-dimension is at most $D/2$. Its nonzero distances are at least $p^{-C_5/2}$. Form combinations with coefficients $a_i+i b_i$ (here $i=\sqrt{-1}$ in the coefficient), with both integer parts from $0$ through $T$. Their norms are $\le p^{C_6} T\sqrt{1+H}$ by (2), the triangle inequality and the CM norm law. Packing bounds the number of distinct classes by
$$
                     (1+p^{C_7}T\sqrt{1+H})^D .
$$
Since $2r>3D/2$, taking $T$ the ceiling of $(p(1+H))^{C_8}$ with a sufficiently large absolute exponent makes this less than $(T+1)^{2r}$. Subtract the two combinations with the same class. Independence of the $F_i$ makes the resulting map nonzero, its edge coordinates satisfy the required bound and its value is torsion. The earlier analytic estimate proves the final assertion.

This lemma supplies a bounded relation if evaluation loses half the dimension. It does not by itself separate two different leading terms after projection to a common arithmetic character.
