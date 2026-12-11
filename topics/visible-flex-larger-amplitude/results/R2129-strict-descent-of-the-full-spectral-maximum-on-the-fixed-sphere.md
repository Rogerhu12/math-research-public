# R2129. Strict descent of the true maximum on the fixed R2118 sphere

**Claim.** There is an arbitrarily small perturbation of the R2118 movie, leaving the initial phase and target metric unchanged, that strictly reduces its **actual maximum** relative spectral error over the entire surface and time interval. This holds with all the original symmetries if desired. It preserves the R2121 geometric bounds. The argument gives no uniform size of the decrease.

## 1. An equilibrium test for the true maximum

Fix one embedded $C^2$ surface map $F$ on a compact material surface with metric $g$. Write $a=dF\,dF^T$ and
$$
 E=\max_{p,v,\sigma}\sigma(a_p(v,v)-1),\qquad g_p(v,v)=1,\qquad \sigma=\pm1 .
$$
Suppose $E>0$ and all labels attaining it lie in a finite graph of regular smooth arcs and isolated points, allowing singularities at the vertices. Then a smooth ambient polynomial vector field $P$ gives a variation $V=P\circ F$ such that
$$
 2\sigma\,dF(v)\cdot dV(v)<0
$$
on the entire compact set of active triples.

Indeed, otherwise separate the linear space of first variations on that compact set from the open cone of strictly negative continuous functions. Hahn–Banach separation and Riesz representation give a nonzero positive measure $\mu$ on the active triples annihilating all variations. Ambient polynomials suffice to test all $C^1$ material variations. Extend by nearest-point projection with a smooth cutoff in a small tube and approximate in $C^1$ on a box by tensor Bernstein polynomials. The first derivative convergence follows from the first finite-difference formula and uniform continuity of the derivatives.

Push down the symmetric contravariant tensor measure
$$
 S=\pi_*(\sigma v\otimes v\,\mu),\qquad
 \int S^{ij}\partial_i F\cdot\partial_j V=0 .
$$
There can be no sign cancellation to zero in $S$: at any point the two signs use distinct $g$-orthogonal eigenspaces of $a$. Equivalently pair $S$ against $a-g$ to get $E\mu(1)>0$. For the local assertions one may dominate the two positive matrix measures by $\pi_*\mu$ and use their densities. Their ranges are in the respective eigenspaces, by the extremal equalities.

There are no atoms of $S$. In a chart shrink a cutoff affine test around the proposed atom. Its derivative is uniformly bounded, equals an arbitrary prescribed matrix there and tends to zero elsewhere. The injectivity of $dF$ then kills the atom. On an open edge use coordinates $(s,n)$ with the edge $n=0$. Tests zero on the edge with arbitrary transverse derivative give $S^{in}=0$ for both $i$. Symmetry leaves only $S^{ss}$. Thus
$$
 \partial_sF\,S^{ss}=c\,ds
$$
for a constant ambient vector $c$ along the connected edge, by testing tangential derivatives. If $c\ne0$, the image edge is a straight segment with monotone coordinate along $c$. The signed density never changes sign and uses just one sign of active direction, since the tensor there has rank one. Reparametrization preserving orientation does not change the force $c$.

At a vertex the incident endpoint forces balance, by integrating on the open edges and using absence of vertex atoms. To see the endpoint contributions even at a singular vertex, parametrize each loaded image segment by arc length. The material arc has finite length because $F$ is an immersion on a compact surface. Its endpoint tangent line is the inverse image of the segment direction under $dF$ there, by continuity of the tangent planes. A loaded edge of sign $\sigma$ can therefore only deliver a force in $dF$ of the corresponding extremal eigenspace at the vertex. The positive and negative subspaces have direct sum. Balance holds separately for each sign. In particular the union of positive edges alone annihilates every variation, as does the union of negative edges. Testing either with $V=F$ forces all its loads to be zero. This contradiction proves the claim.

## 2. The actual finite atlas

Use the exact finite R2118 controls on the 352 band and 224 disk radial cells. At a fixed phase, $a$ and $g$ are rational in the local radius and $\tan(q/2)$ away from the exceptional polar chart direction, using further angular charts if necessary. At the pole keep one isolated point. If
$$
 \det(a-\lambda g)
$$
does not vanish identically on any open cell for either $\lambda=1\pm E$, the active labels lie in a finite graph as required. Indeed clearing denominators gives a plane polynomial zero set on each patch. Remove repeated factors, split out vertical components, and cut at the finitely many exceptional projections from the discriminant and the chart edges. The implicit function theorem then gives the arcs. A zero set containing a chart edge contributes that edge separately. The finitely many polar arcs have the same endpoint at the pole. The waist reflection and meridian reflections cover the surface.

Here is an exact test excluding **any** constant generalized eigenvalue on **every** cell at all $t>0$. At the upper radius of a cell take both mirror angles $0,\pi/2$. At its lower radius take angle 0. At each, both metrics are diagonal. In order for one number to be a generalized eigenvalue at all three, it must equal at each point one of the radial or angular squared-length ratios against time zero. On the cap at radius zero take the limit of the angular ratio after dividing the two angular vectors by the radius. The R2118 first polar jet gives precisely the two horizontal first-harmonic coefficients. At the band end use the disk jet directly since the common nonzero radial factor cancels.

At each of the three points and in each time interval let $p(u)$ be the squared norm of the selected tangent numerator from the weighted degree-25 Bernstein representation in local time $u$. Divide by its value at the initial phase, evaluated in the first interval at $u=0$. The suppressed factor from the time denominator is identical for all choices. For each of the eight choices equate the three normalized polynomials by subtracting the last two from the first. In the first interval remove one exact factor $u$ from both differences. Their degree bound is then 49, otherwise 50.

Reduce modulo the prime $10000019$. All normalized initial squared lengths are units there. At least one difference retains the full degree bound and the two reduced differences have constant gcd in every case. This proves coprimality in characteristic zero. Indeed use the full-degree difference with unit leading coefficient to normalize it to monic over the localization at this prime. Any common monic factor over the rationals would then be integral there by Gauss's lemma, and division of the other difference by it would reduce modulo the prime as well.

Restore [exclude_cell.py](../notes/r2129-157.json) with the R1839 loader. Use Python 3.11 and NumPy 2.2.6 with the exact R2118 input as specified in R2101. Run 48835884476, job 150162389101. The checker uses a trial division primality check, exact binary significands, integer exponents and integer trigonometric values at the mirrors. The Bernstein transform uses integer binomial coefficients modulo the prime. Every length-26 product sum after reduction is below $26\cdot10000019^2$, within signed 64-bit range. Euclidean divisions use Python integers. All 8448 band pairs and 5376 cap pairs passed both degree and gcd checks. Artifact 16551646772 contains cell_result.json with SHA-256 `a761a05aa536bd9424a58ed0b6b62386c676f8406c4c8b19b78fcb2e2557d3e6`.

## 3. From a phase to the full maximum

Let $E$ now be the global maximum of the film. It is positive by the constant-eigenvalue exclusion, and only positive times can attain it. For each time attaining $E$, apply section 1. A fixed successful ambient field works for all global active triples at nearby times by compactness. Cover these times by finitely many such intervals away from zero. Take a smooth nonnegative partition in time, supported in these intervals and summing to one near the maximizing times. Multiply each field by its weight and add. For symmetries average the resulting field under the finite orthogonal reflection group, which preserves the set of active triples and the inequalities.

In more detail, denote the signed errors under this joint variation by $z+bL+b^2Q$, with time included among the indices. Let $m=\min_{\{z=E\}}(-L)>0$, $A=\max|Q|$, $B=\max(|L|+|Q|)$ and $d=E-\max_{\{L\ge-m/2\}}z>0$, taking $d=\infty$ for an empty set. Every single common step
$
 0<b\le\min\{1,m/(4A),d/(B+m/4)\}
$
gives maximum at most $E-bm/4$, omitting the middle bound for $A=0$. This follows separately on $L<-m/2$ by the quadratic term bound, and on the remaining indices by the gap $d$. These constants are existential and not evaluated here. Spatial $C^2$ continuity in time and the original initial phase are preserved. After further shortening if needed, compactness, strict R2118 slack and R2121 ensure the geometric bounds. No discretization of time or of the active curves enters the descent argument.

## 4. Repetition

The three-point test has open strict slack on every closed time interval in $(0,1]$. For each cell, the two generalized eigenvalues at each of its three marked labels are continuous ordered pairs. At the pole use the two limiting coordinate directions together as a basis. Minimize the spread of the three chosen numbers over the eight selections. The result is positive on the interval. This definition works for an arbitrary nearby immersion in the same material coordinates, with its full two-by-two eigenproblems. It does not require that the matrices stay diagonal.

Each move of section 3 can therefore be taken small enough to preserve this property, since its support avoids time zero. Composition with an ambient polynomial also preserves the spatial rational representation on each open cell. The same argument repeats at every finite stage. The steps may be made small enough in total $C^2$ norm to remain in a fixed geometric neighborhood satisfying the displacement estimate of R2121. This gives arbitrarily many strict reductions with the input, range and target metric fixed. It would be invalid to infer convergence to zero solely from these strict reductions.
