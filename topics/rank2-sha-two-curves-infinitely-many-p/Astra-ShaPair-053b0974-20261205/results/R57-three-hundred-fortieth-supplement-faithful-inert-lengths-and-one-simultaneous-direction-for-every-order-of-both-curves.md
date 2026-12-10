# Faithful inert lengths and one simultaneous direction for every order of both curves

R57 Supplement 340. Use \(C,C_1,\omega,G_i(t),J_i,L_i\) from R333 for each original curve. Set \(N=p^2-1,\ D=\varphi(N)\), and \(L=\max_d L_{0,d}\). We prove for every sufficiently large inert study prime
\[
  2L\le\frac{D}{2\log p}
       \left(\log N+\sum_{\ell\mid N}\frac{\log\ell}{\ell-1}+O(1)\right),
       \qquad L\le(1/6+o(1))p^2.                                   \tag{1}
\]
The divisor sum is over primes. The first estimate is for **length**, not residual dimension. R282 gives a stronger estimate on the latter on its own sequence. We then show how to specialize the two independent Gauss variables by the same two constants, at every integral radius simultaneously, without altering a single measured valuation. In particular:

* For \(G_0,G_1\) on **both** curves, a proportion at least \(7/9-o(1)\) of pairs in \(\mathbf F_{p^4}^2\) work simultaneously. For **every** \(G_i\) on both, a proportion at least \(161/162-o(1)\) of pairs in \(\mathbf F_{p^6}^2\) work.
* R338's one-prime conditional success proportion for the two curves is at least \(25/36-o(1)\). There are infinitely many common study primes for which this and both directional proportions tend to one. The number \(B+1\) of ordinary integral powers in R336 is at most \((1/6+o(1))p^2\) in general and \(O(p^2/\log\log p)\) along the common sequence.

## The faithful lattice at the inert prime

We give the changes in R288's split-prime argument, in particular the coefficient degrees. At the inert prime put \(H=K(E[p])\), \(U=\mathcal O_H^\times/\mu_H\). By the independent R159 (first proof 328d32269d169f533deff37791fa0137f76c5699) the actual fixed smoothed Robert product of R288 evaluated at a nonzero division point is a global unit \(\eta\), with nonzero projection at the original \(\omega\). The augmentation difference \((s-1)\eta\), for \(s=-1\) in the division group, belongs modulo torsion to Rubin's elliptic units, by the ray-norm description in R159. We use additive notation on \(U\). The same \(s-1\) acts as \(-2\) at **every** faithful exponent.

Let \(F=\mathbf Q(\mu_N)\) and use the primitive rational factor of the cyclic group algebra. Every \(w\mid p\) in \(F\) now has residue degree **two** because \(p\) has order exactly two modulo \(N\). These primes label irreducible faithful \(\mathbf Q_p\)-components, each with two scalar embeddings. The corresponding summand of \(U\otimes\mathbf Z_p\) has rank one over \(\mathcal O_{F_w}\) by Dirichlet's unit theorem. Write \(\lambda_w\) for the length over that ring of the corresponding class summand. At the marked \(w\) this is precisely \(L_0\): extending scalars to \(O\) and projecting to **one** of the two embeddings keeps the length \(\lambda_w\). Rubin's finite Gras equality at every irreducible \(p\)-adic character, as used in R159 and R288, gives \(\eta_w\in p^{\lambda_w}U_w\), where \(U_w\) here denotes the global unit summand. Indeed \(H/K\) is abelian over the imaginary quadratic base of class number one and \(p>3\) is prime to \(4N\); equality of orders gives equality of lengths over the unramified quadratic ring. No comparison between different \(w\)'s is made.

The archimedean logarithms of \(\eta\) have bounded normalized mean square: in R288's disk count use the grid \(p^{-1}\mathcal L/\mathcal L\) of spacing comparable to \(p^{-1}\). The finitely many singularities are fixed torsion, so every nonzero grid point is at distance \(\gg 1/p\) from them, and the normalized shell sum is
\(\ll\sum_{j\le\log_2p+O(1)}(j+1)^2(p^{-2}+4^{-j})=O(1)\).
The division orbit consists of all \(N\) nonzero points. Exactly as in R288 (6) the operators supported on the primitive factor have integral lattice \(N\mathfrak D_F^{-1}\), where \(\mathfrak D_F\) is the different. At \(p\) one may therefore enlarge this lattice to
\[
                       I=N\mathfrak D_F^{-1}\prod_{w\mid p}w^{-\lambda_w}
\]
and still act on \(\eta\) into the integral global unit lattice: the local order at \(p\) splits into unramified integer rings, and away from \(p\) the supported integral operators are unchanged. Every \(0\ne b\in I\) gives a nontorsion unit because the primitive factor is a field and the marked projection is nonzero. Its height is \(O(\max_\sigma|\sigma b|)\) by diagonalizing the cyclic permutation on the logarithms. Since \(H/K\) is abelian, the fixed-base Amoroso--Zannier lower bound used in R288 is uniform. Thus Minkowski on the product of complex disks gives
\[
  1\ll\left(\frac{N^D}{|\mathrm{disc} F|^{1/2}}
                    p^{-2\sum_w\lambda_w}\right)^{1/D}.
\]
The cyclotomic discriminant formula proves (1), even with \(L_0\) replaced by \(\sum_w\lambda_w\) for each curve. The prime divisor sum is \(O(\log\log N)\) as in R288. Finally \(6\mid N\) gives \(D/N\le1/3\).

## Simultaneous specialization at infinitely many radii

For one \(i,d\), take finite generators of \(J_i\) and, for each degree \(j\), let \(b_j\) be the least coefficient valuation in that total degree. The lower envelope of \(b_j+tj\), \(t\ge1\), uses only degrees \(0\le j\le L_i\) by R333. Its active set (all minimizing degrees at a given \(t\)) has at most \(2L_i+1\) possible values: there are at most \(L_i+1\) distinct linear segments with decreasing slopes and at most \(L_i\) ties including a possible endpoint tie at 1. Equivalently each tie consumes at least one strict drop in slope, counting the largest tied slope at 1 as the initial one.

For each such set occurring at an integer \(t\), choose a generator with a coefficient meeting the minimum. Substitute \((Z_1,Z_2)=p^t(X,Y)\), divide by \(p^{G_i(t)}\) and reduce modulo \(p\). This gives a nonzero polynomial of degree at most \(L_i\) over \(k=\mathbf F_{p^2}\). The polynomial is the same whenever the active set is the same, since each active term is simply divided by its own exact coefficient power before reduction. If a pair \((x,y)\) in a finite extension of \(k\) avoids its zero locus then **any** lifts to the corresponding unramified integer ring give the correct valuation at every one of these radii. These are actual characters via \(\gamma_1\mapsto\rho(\gamma_1)(1+p^t\tilde x)\) and \(\gamma_2\mapsto\rho(\gamma_2)(1+p^t\tilde y)\), with the tame part kept. R333's cap \(tL_i+1\) still works. They are auxiliary deformations; we do not assert that these lifts are ordinary integer powers as in R336.

Over a field of size \(Q\) a nonzero polynomial of total degree \(j\) in two variables has at most \(jQ\) zeros, by univariate root counting on fibers. For \(i=0,1\) on both curves the excluded fraction is at most \(4(2L+1)L/Q\). Taking \(Q=p^4\) proves the first directional claim. For all indices \(L_{i,d}\le(L-i)_+\) by the Smith decomposition. With \(Q=p^6\) the excluded fraction is at most
\[
            \frac2{p^6}\sum_{j=1}^L (2j+1)j\le 1/162+o(1).
\]
There is no union bound over the infinitely many \(t\)'s. For any prescribed window, the direction avoiding the relevant polynomials can also be used in R338's rank-two readings: for a chosen class satisfying R338 use the same argument on its augmented maximal minors, whose entire lower envelope is \(G_1\). To retain both the zeroth reading and the augmented first, use exactly those two lists per curve in the first bound. For the latter the equality with the undeleted first ideal after specialization follows by inclusion and the common lower bound. The R338 Frobenius condition has relative proportion at least
\(\prod_d(1-(L_{1,d}+2)/p^2)\ge25/36-o(1)\).
This probability is for auxiliary primes conditional on splitting, separately from the finite-field count.

## A common sequence

Take the least prime \(p\equiv-1\) modulo \(4\prod_{\ell\le y}\ell\). Linnik's theorem and the lower bound from the modulus give \(\log\log p=\log y+O(1)\). Every prime up to \(y\) divides \(N\); hence \(D/N\le(e^{-\gamma}+o(1))/\log\log p\) by Mertens. Then (1) gives
\[
   \limsup\frac{L\log\log p}{p^2}\le e^{-\gamma}/2 .
\]
The same holds for R336's \(B\); its factorial loss is \(O(p/\log\log p)\). All the asserted proportions tend to one. To retain R328's common ray as well, omit 137 and 73 from the product, prescribe nonzero nonsquares modulo those two primes and retain \(p\equiv-1\bmod 3\) and \(p\equiv7\bmod8\). By quadratic reciprocity this gives both required symbols. The two omissions cost only fixed factors in Mertens, preserving all the orders of magnitude and limits of proportions. No estimate of a directional *difference* of valuations follows simply from these cardinality bounds. G1 and G2 remain open.
