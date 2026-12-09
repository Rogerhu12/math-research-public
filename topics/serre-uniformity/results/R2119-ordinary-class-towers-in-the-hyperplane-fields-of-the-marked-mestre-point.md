# Infinite ordinary class towers above the marked division points of an original twist

Status: proved structural conclusion. Session Astra-serre-272e3495-20261206; 2026-12-09.

Fix an attained nonsplit-normalizer prime \(p>37\) of an original non-CM rational curve, with rotation field \(K\). Choose two distinct original denominator primes inert in \(K\), or one denominator prime split in \(K\). There are infinitely many rational Mestre twists \(C\), with first point \(P_1\), for which the following holds. Put \(V=C[p]\), \(L=\mathbf Q(V)\), \(g=[L:\mathbf Q]\), and \(X=L(p^{-1}P_1)\). The translation group of \(X/L\) is \(V\). For **every line** \(H\subset V\) the field \(M=X^H\) has
\[
 d_p\mathrm{Cl}(M)\ge g(1/2-3/(p+1))-1
\]
and an infinite ordinary unramified \(p\)-class field tower. The theorem uses the actual poles just specified, at any of their attained depths. It supplies no upper bound for these class ranks or exclusion of the original prime.

## Ramification of the marked extension

Use the coordinates \(X_1,g(t),c\) of the [signed two-pole Mestre comparison](R2119-two-prescribed-inert-poles-and-an-exact-quotient-of-full-level-selmer-groups.md) (the multiplier \(g(t)\) is distinct from the integer \(g\)). At two inert primes take the respective valuation-one neighborhoods of \(+1,-1\) in that proof; at a sole split prime take its valuation-one neighborhood of \(+1\). The computation of the branches at the node uses neither inertness nor the residue torus size: \(C\) is split multiplicative and \(P_1\) has component index \(1\) or \(-1\). At all unselected poles take the deep neighborhood of 1 from the same proof, giving local \(p\)-divisibility.

At the coefficient prime take \(t\) sufficiently close to zero. Then \(X_1\sim c/t^2\) and \(g(t)t^6\to c^3\ne0\). In this disk the local twist stabilizes to the fixed model \(c^3y^2=f(x)\) without changing the abscissa. The marked point tends to the identity, so belongs to the open subgroup of \(p\)-multiples by the formal logarithm, for any reduction type. All choices coexist by weak approximation. The fresh-prime congruences \(v_\ell(t^2+1)=1\) at good \(\ell=1\bmod 4\) introduce odd valuations of \(g(t)\), giving infinitely many distinct twists.

At each selected \(q\), residual inertia is trivial by the split Tate model and \(p\mid -v_q(j)\). At an inert \(q\) Frobenius is conjugate to \(\mathrm{diag}(-1,1)\) by the Tate sequence since \(q=-1\bmod p\), giving \(g/2\) places over \(q\) in \(L\). At a split \(q\) Frobenius is unipotent since \(q=1\bmod p\), so is trivial in the prime-to-\(p\) normalizer, giving \(g\) places. Over the completion of \(L\) the Tate period is a \(p\)-th power since all the \(p\)-torsion is rational. A Tate coordinate of the marked point has valuation prime to \(p\) by its component and the unramified base change. Its \(p\)-th root therefore gives exactly the Tate line (image of \(\mu_p\) in \(V\)) as inertia in \(X/L\). At every unselected pole and at \(p\) the extension splits by the local divisibility proved above. At all other finite places away from \(p\), the curve is potentially good and its finite inertia is trivial mod \(p\) over \(L\); the kernel \(1+pM_2(\mathbf Z_p)\) is torsion-free. Good reduction there and the étale multiplication-by-\(p\) map give unramifiedness.

The full division fiber is contained in \(X\), normal over \(\mathbf Q\) since \(P_1\) is rational. Its translations form a nonzero stable subspace by the computed inertia and are all of \(V\) by irreducibility. For each selected \(q\), the inertia lines at its places occupy one \(\mathrm{Gal}(L/\mathbf Q)\)-orbit with equal multiplicity. The projective rotation subgroup acts freely on the rational lines and has order at least \((p+1)/3\) by [R294](R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md), (294.5)–(294.6), applied to the actual twist. The linear inertia bound there gives \(g\ge(p^2-1)/3\). Each selected place ramifies in \(M/L\) unless its inertia line equals \(H\). There are \(g\) selected places altogether, hence at least \(g(1-3/(p+1))\) ramify. For a full normalizer their exact ramified count is \(2p(p-1)\).

## The ordinary class bound

Let \(\Delta=\mathrm{Gal}(M/L)\), of order \(p\), and write \(t\) for the number of ramified places. Both fields contain \(\mu_p\), hence are totally imaginary. Chevalley's ambiguous class formula gives
\[
 |\mathrm{Cl}(M)^\Delta|=|\mathrm{Cl}(L)|p^{t-1}/
 [\mathcal O_L^\times:\mathcal O_L^\times\cap N_{M/L} M^\times].
\]
The unit index is at most \(p^{g/2}\) by Dirichlet since all \(p\)-th powers are norms. The quotient of the ambiguous group by the extended classes from \(L\) is killed by \(p\): extending the norm of an invariant class gives its \(p\)-th power. Its dimension is therefore at least \(t-1-g/2\), since the extended group has size at most \(|\mathrm{Cl}(L)|\). An elementary quotient of a subgroup of a finite abelian group has dimension at most the ambient \(p\)-rank, giving the claimed bound.

Schoof (3.2) gives an infinite ordinary tower when the rank is at least \(2+2\sqrt{pg/2+1}\), since \(M\) has degree \(pg\) and contains \(\mu_p\). For \(p\ge41\), \(g\ge(p^2-1)/3\ge560\), \(g/p>13\). The rank bound is at least \(3g/7-1\); the threshold is at most \(4+2g/\sqrt{26}\). The former exceeds the latter because \((3/7-2/\sqrt{26})560>5\).

R1733 and R1737 assume an integral invariant and use the adjoint off-diagonal module and splitting at the coefficient prime. R1827 uses the **projective** field and the rotation character \(\lambda^{1-p}\); the module here is \(C[p]\). R1890 §3 already constructs rational twist points with ramified Tate Kummer class and a single inert-pole ordinary Selmer quotient. The tower is the added conclusion for the indicated hyperplane fields of this marked extension. The earlier disjointness theorem for ordinary towers of quadratic fields concerns their intersection with the full original torsion field, with a different base and assertion.

Sources: Chia-Fu Yu, “Ambiguous class number formulas”, Theorem 1.1 and ordinary specialization after (1.2), https://archive.mpim-bonn.mpg.de/id/eprint/3296/1/preprint_2014_68.pdf . René Schoof, “Infinite class field towers of quadratic fields”, J. reine angew. Math. 372 (1986), 209–220, (3.2), https://reneschoof.github.io/crelle0372.pdf .

For a full residual normalizer the exact count gives the stronger bound \(d_p\mathrm{Cl}(M)\ge p^2-2p\), for every hyperplane field. This does not require a class-group vanishing hypothesis for \(L\): the quotient of ambiguous classes used above is elementary of the stated rank even when classes capitulate.

## Verification and scope

The root checked the two actual signed local branches, the formal-group divisibility at the coefficient prime, the unramifiedness at every other place, the full translation group by irreducibility, and the uniform line-orbit count. It read Yu, Theorem 1.1 and its ordinary specialization, and Schoof (3.2) on page 214, and checked that the argument supplies p-rank rather than just p-divisibility of a class number. The displayed numerical inequality covers every p>37 without a scan.

These are fields of divisions of a specified rational point, not merely torsion fields. Their new assertion is distinct from the [ordinary tower above the original Tate pole](R2119-an-infinite-ordinary-tower-split-at-the-coefficient-prime-in-the-original-division-field.md), whose base is an actual finite torsion layer. Neither result gives an absolute exceptional-prime bound or the specified nonzero companion localization needed for G1/G5.
