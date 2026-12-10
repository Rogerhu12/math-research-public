# Exact local cancellation and a leading constant for the unprojected comparison

R57 Supplement 319. We use [R314](R57-three-hundred-fourteenth-supplement-the-global-algebraic-quadratic-cubic-comparison-and-its-conjugate-places.md), in particular its (10)–(11). Those statements already give the nonvanishing of \(Y\), its compulsory lower bounds and the averaged \(21/8\) excess budget. Here we determine the exact cancellation at the distinguished place and refine the archimedean estimate simultaneously over all the coefficient embeddings.

Keep \(K=\mathbf Q(i),\ E=E_d,\ d=137,219,\ f=8d,\ N=p^2-1,\ F=\mathbf Q(\mu_N),\ n=\varphi(N)/2,\ L=F(E[p])\), for the same sufficiently large good inert primes. Write \(P=P_\star=-\Omega_d/p,\ w=-x/y,\ X_j=N^{-1}\sum_{a\ne0}\omega(a)^j(D_z^j B)([a]P)\), and \(Y=N(w(P)X_2+32X_1)\). Thus \(w\) is R314's rational function. The coefficient embeddings \(u\bmod N\) fix \(K\), so \((u,N)=1,\ u\equiv1\bmod4\); all valuations are normalized by \(v_u(p)=1\). Use the same \(t_1,b,\tau,M_j,\Lambda_{j+1}\) as there.

## Local calculation

By the R314 identity just after (11),
\[
 Y=\frac{Np\tau}{fb^2M_1t_1}
   \left(\frac{w(P)}{bt_1}\frac{M_1}{M_2}\Lambda_3+32\Lambda_2\right).
\]
In the strict frame, with \(D=d^2\), the integral expansion is
\[
 w(t)=bt+(2D/5)b^5t^5+O(t^9).
\]
Indeed \(w'=x^{-1/2}\) gives \(w=w'/\sqrt{1-D(w')^4}\) and \(z=w'+D(w')^5/10+\cdots\); up to this fixed degree \(z=b t\). The assertion here concerns coefficients at zero, and evaluating the integral series \(w(t)\) at \(t=t_1\) gives \(v_p(w(t_1)/(bt_1)-1)=4/N\). Put \(A=(M_1/M_2)\Lambda_3+32\Lambda_2\). At the original place the valuations of \(A\) and \((w(t_1)/(bt_1)-1)(M_1/M_2)\Lambda_3\) cannot be equal, as the latter has nonintegral valuation. Equation (3) with this pointwise multiplier thus gives the exact formula
\[
 v_p(Y)=1-1/N+\min\{v_p(A),v_p(\Lambda_3)+4/N\}.                 \tag{10}
\]
In particular \(v_p(Y)\ge5+3/N\) is equivalent to \(v_p(A)\ge5,\ v_p(\Lambda_3)\ge4\), and follows if the usual original group is infinite. At each \(u\ne1\) the two summands have different fractional parts, \((1-2u)/N,-u/N\bmod\mathbf Z\). The valuation there is also exactly the minimum of their individual valuations; from their leading powers alone it is at least
\[
 g(u)=\min\{(1+N-[2u]_N)/N,\ (N-u)/N\}.
\]
These formulas apply to the unique place of \(L\) over each indicated place of \(F\), using \(v(p)=1\).


When \(p\mid u\) we can replace \(g(u)\) by \(g(u)+1\). Indeed for \(r=N-[ju]_N\) the coefficient \([t^r]D_z^j B\) is congruent to
\(b^{-j}(r+1)\cdots(r+j)[t^{r+j}]B\bmod p\)
by the strict logarithm derivative. The packet is regular at zero. For \(j=1\), \(r+1\equiv0\bmod p\); for \(j=2\) either \(r+1\) or \(r+2\) vanishes according as \(2u<N\) or \(2u>N\). The next possible exponents have gained a full period \(N\), giving the assertion by the Teichmüller sums.

## An archimedean leading constant for the pointwise comparison

For every \(K\)-embedding \(u\), the same complete cubic Mellin comparison at the old marks gives
\[
 |N X_{2,u}|=2 f^2p^3\Omega_d^{-3}
       \big|L_{fp}(\bar\psi^3(\omega^{2u}\circ\psi),3)\big|.         \tag{11}
\]
One can apply the explicit second \(z\)-derivative and CRT proof of R312 (2) with angular weight \(\omega^{2u}\). At the inverse-oriented first-division point the new phase contributes \(\omega(-f)^{-2u}\), and \(\bar\varepsilon(p)^{-1}\) is a sign. The \(\mu_4\)-factor on the old mark is preserved since \(u=1\bmod4\). The smoothing factors do not occur, as \(X_2\) uses the original \(B\). All these statements concern the algebraic normalizations embedded in \(\mathbf C\). The absolute Euler product bounds (11) both above and below by fixed positive multiples of \(p^3\). The direct double-pole shell bound also gives \(|X_{1,u}|\ll\log p\), uniformly. In particular \(r_u=32X_{1,u}/X_{2,u}\) satisfies \(|r_u|\ll\log p/p\) at every complex embedding.

The geometric mean of the absolute \(L\)-values in (11) tends to one as the study prime varies. For a fixed prime ideal \(\mathfrak l\) away from \(f\), and fixed \(k\ge1\), the order \(m\) of \(\omega(\psi(\mathfrak l))^{2k}\) tends to infinity: bounded order would force \(p\) to divide one of finitely many fixed nonzero Gaussian integers \(\psi(\mathfrak l)^{2kb}-1\). The average of a primitive \(m\)-th root over the indicated coefficient embeddings is \(O(1/\varphi(m))\). For \(4\nmid m\) the full rational cyclotomic trace is a Ramanujan sum of absolute value at most one. For \(4\mid m\) the relative trace selecting \(u=1\bmod4\) is half the sum of that Ramanujan sum and the Gauss sum of the induced character \(\chi_{-4}\) modulo \(m\). The latter has magnitude at most two: inclusion-exclusion at odd prime divisors of \(m\) leaves only the term whose modulus is four, since lifting a residue modulo four has geometric phase sum zero at every larger multiple of four. The restriction from \({\rm Gal}(F/K)\) to each such cyclotomic subfield is surjective over its intersection with \(K\). Dominated convergence now applies to the log Euler products, bounded termwise after summing by \(\sum_{\mathfrak l,k}(N\mathfrak l)^{-3k/2}/k\). Omitting the moving prime \(p\) changes no limit.

There is also a closed product for the archimedean contribution of \(w\). Write \(\psi^{\rm div}_p(x)=p\prod_{Q\in(E[p]\setminus0)/\{\pm1\}}(x-x(Q))\) for the odd division polynomial and \(F_E(x)=x^3-d^2x\). For each of its three roots \(e\) and every odd positive \(h\),
\[
 |\psi^{\rm div}_h(e)|=|F_E'(e)|^{(h^2-1)/4}.
\]
Indeed the initial \(h=1,3\) values have these magnitudes, using \(\psi^{\rm div}_3(e)=-F_E'(e)^2\). In the recursion for \(\psi^{\rm div}_{2j+1}\) only its all-odd product survives because every even division polynomial vanishes on a point of order two. Both possible exponents equal \(j(j+1)\). Pairing \(P\) with \(-P\), using \(w(P)w(-P)=-x(P)/(x(P)^2-d^2)\), consequently yields
\[
 \prod_{P\in E[p]\setminus0}|w(P)|
 =\left|p{\psi^{\rm div}_p(0)\over\psi^{\rm div}_p(d)\psi^{\rm div}_p(-d)}\right|
 =p(4d^2)^{-N/4}.                                                   \tag{12}
\]
For a fixed \(u\), the relative conjugates of \(Y\) have absolute values
\[
 |N X_{2,u}|\,|w([a]P)+\omega(a)^u r_u|.
\]
The average of \(1/|w([a]P)|\) is bounded independently of \(p\), since its only poles are simple at \(O,T\) and the nonzero division points avoid them by distance \(\gg1/p\). The inequality \(\log|w+e|\le\log|w|+|e|/|w|\) and (12) show that the average logarithm of the second factor is at most \(-\log(4d^2)/4+O_d(\log p/p)\), including at \(u=1\). Together with (11) this proves
\[
 \limsup_{\substack{p\to\infty\\p=3\bmod4}}
 \frac{|\mathrm N_{L/K}Y|^{1/[L:K]}}{p^3}
       \ \le\ {2 f^2\over\Omega_d^3\sqrt{2d}}.                     \tag{13}
\]
Its effect on the sum of normalized valuations is the upper bound \(3n+O_d(n/\log p)\). This uses the full multiplicative division orbit and the marked factors at every coefficient embedding. It does not determine the particular valuation in (10).
