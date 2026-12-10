# Two different cusp orders force rank at least two on the same Gaussian target

**Proved.** Use [the signed marking theorem](R2119-the-signed-four-level-mark-and-both-parts-of-the-original-gaussian-contact.md) with $K=I=\mathbf Q(i)$ the actual rotation field. Suppose
$$
       J=j(E)=t^3,\quad t\in\mathbf Q,\qquad
                         t-12\in \pm\mathbf Q^{\times2}.           \tag{1}
$$
For each $m=3,-3$ put $x_m=b^m/\Delta$, using the actual quartic discrepancy and rational discriminant there. Define $R_m$ to be the product of odd primes $q\ne p$ with $4\nmid v_q(x_m)$. Then for integral $J$,
$$
                   p\ll_\eta(1+R_m)^{1+\eta}
                          \qquad(\eta>0,\ m=3,-3) .                \tag{2}
$$
There is **no sign condition**. More generally (2) holds for rational $J$ under
$$
                 \log^+|J|> C p\log^2(p(2+h(J)))                  \tag{3}
$$
with an absolute $C$. Here $E/\mathbf Q$ is non-CM and $p>37$ is an actual exceptional prime. On the integral branch each tested side of the positive shifted contact away from $2,3,p$ must therefore grow separately, whatever the size of the other side.

The underlying rank assertion is as follows. Put $O=\mathbf Z[i]$, $A:y^2=x^3-x$ and $L=I(E[12p],A[12p])$. Use the same CM embedding, primitive signed orbit $\mathcal S$ and notation $\theta,\Xi_\theta,\kappa$ as in the signed marking theorem. For each of the two $m$ above and **every** member of that orbit, the projected actual evaluations taken together in the space
$$
  (A(L)\otimes_O\overline{\mathbf Q})
                  [\,\nu_\theta\,],\qquad
       \nu_\theta=\kappa_{x_m}\Xi_\theta^{-(1+m)}                 \tag{4}
$$
span at least two dimensions for sufficiently large $p$ under (3). Here one takes together all parameters with this same character, not two maps presumed independent just from distinct labels. The proof first establishes this rank assertion and then uses the negative derivative average as well as the positive value average.

## 1. The two lines and their distinct orders

Fix $m$. Take the full curve $X(12p)$ and all its components. Use the following two families from §§2–3 and §5 of the signed marking theorem, pulled back to this curve:

* the width $4p$ source with physical $p$-weight $\theta^{-m}$, by forgetting the marking at three;
* the width $12p$ source with the same weight and the actual color line in $\mathrm{St}_3$.

For each source use the span of deck translates of the seed projected to its indicated physical lines, not just a single initial translate. At two the special-linear character is the one selected by the primitive additive projection of that source. At three the first source is invariant, the second is on the specified line of the sum-zero representation. At $p$ the chosen full Cartan weight has multiplicity one. These are therefore at most one line each: at two the two determinant components of the shifted newvector span the two different special-linear characters once each, and the $3,p$ multiplicities are as in the cited proof. The underlying compact spans on the product of components are those of the single automorphic newvector translated at the indicated places. In particular we take no additional copies by separating components before translation.

At a standard cusp above the complex uniformization in the fundamental domain, write $z=\exp(2\pi i\tau/(12p))$. The second source has projected additive seed with first coefficient $H_{\theta,12}/3$ in $z\,dz/z$, the first has coefficient $3H_{\theta,4}$ at $z^3\,dz/z$ and no lower term, since its parameter is $z^3$. The $H_{\theta,j}$ are the respective finite $p$-overlaps of the signed marking theorem, allowing different nonzero frequencies.

Each family has a nonzero member by that overlap estimate, and the lines for all $\theta\in\mathcal S$ are nonzero by exterior coefficient conjugation over $I$. The first and second lines are independent as spaces of maps by their different $3$-types. Different $\theta$ have distinct $p$-types: the only other parameter for the same type is $\theta^p$, which has the other value on $i$. This also holds throughout with dual conventions. Thus their sum $W$ has dimension $D=2d$ for $d=|\mathcal S|=\varphi(2(p+1))/2$. It has the hypotheses on the presentation in [the short relation theorem](R2119-a-short-integral-relation-for-the-actual-cm-evaluations-at-full-level.md). Indeed choose a nonzero projected translate on each line. The Gaussian theta-row calculation gives the common denominator and the Fourier bounds, and the edge periods have polynomial size at every conjugate: the finite Fourier matrices are unitary there, and $E_1^*$ on nonzero division points of order dividing $4N$ is $O(N)$ on the fixed complex torus by its simple pole. The full-level forgetful pullback uses the same edge paths and only rescales the parameter. Arithmetic definition over $I(A[p])$ and exterior descent follow as in §3 there.

The two finite characters in the point module agree **exactly**. The ratio of the quartic parameters is $(t-12)^2$ modulo fourth powers, which is a fourth power by (1). In particular each source in a given $p$-type has the same evaluation character (4).

Let $d'$ be the number of distinct $\nu_\theta$. Their fibers have equal size $a=d/d'$ by transitivity over $I$, with $1\le a\le |1+m|\le4$. In fact the reference scalar at $p$ is surjective already on inertia by good supersingular CM reduction, so any two such parameters differ by a character killed by $1+m$ on the cyclic group of order $2(p+1)$. Write $W_\nu$ for the $2a$-dimensional block of a fiber. If the assertion about (4) fails, conjugation over $I$ makes the total evaluation rank at most $d'$.

## 2. Many independent short relations

Under that assumption, there are **more than $D-2d'$** independent actual maps $F_j$ in $W$ with integral edge periods after division by $\Omega$, bounded by $(p(2+H))^{O(1)}$ for $H=h(J)$, whose evaluations are torsion.

Here are the quantitative details of the strengthening of the short relation theorem. In its §3 choose $B=p^{C_3}$ large enough to extract $r>D-d'/4$ independent maps: the packing proof is unchanged since $d'/D\ge1/8$. The selected values have heights $\le p^{O(1)}(1+H)$. Make the Gaussian integer combinations of its §4 with both coordinates from $0$ to $T$. In the real point lattice modulo torsion the dimension is at most $2d'$. The largest fiber of the box over a common evaluation class has size at least
$$
             (T+1)^{2r}/(1+p^{C_0}T\sqrt{1+H})^{2d'}.
$$
If all differences in that fiber span at most $D-2d'$ dimensions over $I$, they lie in a real subspace of dimension at most $2(D-2d')$. Packing in the coefficient box after subtracting one base point bounds the fiber by $(1+4\sqrt{2r}\,T)^{2(D-2d')}$. But $r-d'>D-5d'/4$ and $d'\ge D/8$, so $T=\lceil(p(2+H))^{C_1}\rceil$ with a sufficiently large absolute $C_1$ contradicts this bound. The differences give the asserted maps.

## 3. Projection of the zero integral, with repeated characters

Write $e_\theta$ for the finite central projector onto the corresponding $p$-type. Its coefficients have denominator dividing $|\mathrm{GL}_2(\mathbf F_p)|$ and polynomial absolute values at all embeddings by the finite character formula. It acts on edge periods by a combination of permutations of the marked edges, allowing reversals. These coefficients belong to $F=I(\zeta_{2(p+1)})$ and exterior conjugation takes $e_\theta$ to the conjugate projector. Write $e_\nu=\sum_{\nu_\theta=\nu} e_\theta$ on $W$.

We do **not** infer torsion after applying an arbitrary $e_\theta$ to a relation. For $\sigma\in G_I$ instead take the actual homomorphism
$$
       \mathcal R_\sigma F_j=(\sigma_{\rm ar}F_j)
                                      \circ (r_{\rho_{E,N}(\sigma)})_*,
                       \qquad N=12p .
$$
Its evaluation on $Z$ is $\sigma F_j(Z)$ by equivariance of the cuspidal average. All cusps on each component are still identified by this map. The arithmetic and physical character formulas of the signed marking theorem give the identity on $W$
$$
                   \mathcal R_\sigma=\sum_\nu \nu(\sigma)e_\nu . \tag{5}
$$
In particular its edge periods are bounded by $(p(2+H))^{O(1)}$ even though this is an arithmetic conjugation. They are integral after normalization since the map is actual and identifies the cusps.

Let $\mathcal I$ denote the normalized complex integral on the chosen cusp path to the original point. The torsion multiplier from §4 of the short relation theorem sends $\mathcal I(\mathcal R_\sigma F_j)$ into $O$. The analytic bound of §2 there makes this multiple $O((p(2+H))^{C_2}|z|)$, where
$$
                          |z|=\exp(-(\log|J|+O(1))/(12p)).
$$
It is therefore zero under (3). Applying character independence to (5) gives $\mathcal I(e_\nu F_j)=0$ for every $j,\nu$.

At least one block has the $e_\nu F_j$ spanning at least $2a-1$ dimensions: otherwise their total rank would be at most $d'(2a-2)=D-2d'$. This holds on every block by exterior conjugation, since the $F_j$ are actual. Fix one block and one $\theta$ in it. We can thus find a nonzero combination $Y_\theta$ of the $e_\nu F_j$ supported on the two lines belonging to this $\theta$ alone. Moreover its normalized edge coordinates are in $F$, with a common denominator at most $(p(2+H))^{C_3}$ and all conjugates bounded by this quantity.

Indeed take $2a-1$ independent block vectors. Killing the other $2a-2$ lines amounts to requiring that the projection by $e_\nu-e_\theta$ vanish in edge coordinates. The coefficient matrix has rank at most $2a-2$ and the indicated bounds by the central projectors. Solve using a full-rank minor of that size or smaller, clearing the determinant. Independence ensures a nonzero result. Every conjugate $Y_{\theta^\sigma}$ obtained by the same operation with conjugate coefficients satisfies
$$
                     \mathcal I(Y_{\theta^\sigma})=0 ,            \tag{6}
$$
since each conjugate is still a combination of the corresponding block projections, whose integrals already vanish. This does not conjugate a transcendental path integral.

## 4. A quantitative supply of first slots

For each of the two sources $l=4,12$, at least $c d/\log(2p)$ members of $\mathcal S$ have
$$
                        H_{\theta,l}\ge 1/(4(p+1)).                \tag{7}
$$
To prove this use the character computation in §2 of the signed marking theorem with the given source frequency. Set $n=p+1$. There, before averaging, the formula for $pn H_{\theta,l}$ is $p$ plus a Fourier sum on the signed cyclic group $S$ of order $2n$ with each summand coefficient $O(\sqrt p)$ by the bounded-degree rational phase estimate. Concretely the coefficient at $u$ groups the pairs $(x,\alpha)$ by $[\alpha(x+\delta)^{-a_0}]=u$, with $a_0=-m$ (or $m$ with dual conventions). The estimated coefficients are independent of the parameter. Thus Parseval on $S$, bounding a subset by the whole dual for the squared error, gives
$$
       \sum_{\theta\in\mathcal S}|pnH_{\theta,l}-p|^2
                   \ll (2n)^2p,\qquad
       \sum_{\theta\in\mathcal S} H_{\theta,l}^2\ll 1/p .
$$
The first moment there is $(1+o(1))d/n$. The members satisfying (7) carry total at least $d/(2n)$, so Cauchy–Schwarz gives at least $c_0d^2/p$ members. Finally $d\gg p/\log(2p)$, for example by bounding the successive prime factors in the product for $2n/\varphi(2n)$ below by $2,3,4,\ldots$. This proves (7).

## 5. Separation on the original path

Use the rational projector averaging the full marking group at three to separate the first source from the second, and its complement to retain the second. These preserve the edge bounds up to an absolute factor. If the second component of $Y_\theta$ is nonzero choose $l=12$ and put $j_0=1$; otherwise choose $l=4$ and $j_0=3$. The same choice works on all exterior conjugates. No smaller index occurs, and only the chosen source contributes at $j_0$.

Choose a nonzero normalized edge coordinate $\alpha\in F$ of that component. Write $X=p(2+H)$. The common denominator and all absolute values over $I$ are at most $X^{C_4}$. Since $\mathcal S$ is a transitive coefficient orbit, (7) holds on at least a fraction $c/\log(2p)$ of the embeddings over $I$. At one such embedding
$$
                       |\sigma\alpha|\ge X^{-C_5\log(2p)} .
$$
Indeed the product over these embeddings and the others of the absolute values after clearing the denominator is at least one by the norm to $\mathbf Z[i]$. On this chosen line the projected additive seed of §1 has edge coordinates at most $p^{O(1)}$ and first coefficient at $j_0$ of absolute value $\gg1/p$ by (7). Comparing the same edge coordinate on a one-dimensional space shows that the $j_0$-th coefficient of $Y_{\theta^\sigma}$ has modulus at least $X^{-C_6\log(2p)}$.

The analytic estimate in §2 of the short relation theorem holds for arbitrary linear combinations with the stated edge bounds (its proof only uses the cup product and the analytic mean-value inequality). Hence the path integral has leading term of modulus at least $c_1 X^{-C_6\log(2p)}|z|^{j_0}$ and tail $O(X^{C_7}|z|^{j_0+1})$. For sufficiently large $C$ in (3) this contradicts (6). This proves the rank assertion (4). For integral $J$ the bound $h(J)\gg p^2$ from [R2061, Part A](R2061-mixed-period-lower-bounds-and-exclusion-of-the-fixed-cubic-matching-field.md) implies (3) for large $p$, since $H/\log^2(p(2+H))$ is then increasing.

## 6. Consuming both signs

If $p>c_\eta(1+R_m)^{1+\eta}$ with sufficiently large constant, the character $\Phi_{\theta,m}=\psi_{A_{x_m}}\Xi_\theta^{1+m}$ of the signed theorem has a member of analytic order at most one. For positive sign this is §4 there. For negative sign the same Gaussian mean uses the derivative smoothing of [the primitive-orbit theorem, §§1–3](R2119-primitive-central-values-without-a-prime-factor-count-on-the-actual-rotation-order.md). To specify the argument, the projective kernel is bounded by $2|1+m|$, the conductor scale $C_m$ is comparable to $R_m$, and the shortest-line estimate of the signed theorem uses the same Gaussian lattice and omitted diagonals for both signs. In (9) of the primitive-orbit proof the shortest-line cost acquires at most $O(\log p)$; the planar remainder still costs $O(2^{\omega(p+1)}\sqrt{C_m/p})$ by integrating $E_1(y^2)$. The main term in (10) now uses $\chi_{-4}$ and is $\gg\log p/(1+\log\log(3C_m^2))$, dominating the two errors exactly as in that proof. The parameters are counted with their actual uniform fibers, so a nonzero derivative occurs among the retained characters.

In either case the modular rank-zero or rank-one theorem and the CM quadratic self-twist bound the dimension of the $\nu_\theta$ point space by one, by the last paragraph of §3 of the primitive-orbit proof: $\nu_\theta=(\Phi_{\theta,m}/\psi_A)^{-1}$ in exactly the embedding of (4). This contradicts (4) and proves (2). Bounded primes can be absorbed in the constant.

This argument uses the actual second low type, and does not infer two independent points merely from the two determinant components of a self-twist. It leaves the case of simultaneous large supports and the other quartic classes open.
