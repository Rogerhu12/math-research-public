# Pending independent review — elliptic residue reciprocity for the actual fixed-field Robert correlations

This note supplements the fixed trace-one marker (ce587f695b3f27632130bae38776e7a838a9b98d) and the simultaneous split-prime sieve in R26 (63d5202ae06904ae3dcfc3955185695acab2375e). It gives a closed evaluation for a fixed Gaussian multiplier on a ray and a simple-pole trace-one marker suggested independently by the literature agent. The original binomial moments range over **all** the multipliers of a cyclic group, for which the coefficients of the formula need not be fixed. No new ordinary prime or upper bound for the original Selmer ranks follows yet.

Write \(K=\mathbf Q(i),E:y^2=x^3-x,\omega=dx/(2y), F'=K(\sqrt{137},\sqrt{219},E[5])\). Fix either one of the actual functions \(f=f_d=(d\log R_d)/\omega\) of R26. It is even, \(f(O)=0\), and its finite set of simple poles is \(D=\sum_B n_B[B]=\operatorname{div}R_d\), with residues \(n_B\) for \(f\omega\). All the marks are torsion. Enlarge fixed denominator/bad-prime exceptions as needed. Write \(\ell=\lambda\bar\lambda\equiv2,3\bmod5\) for the rational split prime in the prescribed sieve, \(m=\ell-1\), and \(S\) a nonzero point of \(E[\lambda]\). In all endomorphism formulas the symbol \(\lambda\) denotes the actual Gaussian generator chosen; the invariant differential pulls back by \(\lambda\).

## A marker with simple poles

Put \(T_0=(0,0),\ h=y/x\). This odd function has just two simple poles at \(O,T_0\), as follows from the local parameters \(x/y\) and \(y\), respectively. For an odd Gaussian \(\lambda\), \([\lambda]T_0=T_0\), since \([i]T_0=T_0\) and the sum of the real and imaginary parts of \(\lambda\) is odd. Comparing principal parts on both inverse images of \(O,T_0\) gives
\[
 \sum_{V\in E[\lambda]}h(P+V)=\lambda h([\lambda]P).
\]
The difference is constant and odd, hence zero. Take the two generators \(A_\pm\) of the distinct order-five axes as in ce587. The values \(h(A_\pm)\) are finite and nonzero, since the other zeros of \(h\) have order two. Put \(s_\pm=h([\lambda]A_\pm)/h(A_\pm)\). Multiplication by \(i\) acts on each axis as one of \(\pm2\bmod5\) and sends \(h\) to \(-i h\) for \([i](x,y)=(-x,iy)\). Hence \(s_\pm\in\mu_4\), and \(s_\pm^2\) are the quadratic characters of the two reductions of \(\lambda\) modulo the primes above 5. Their product is \((\ell/5)=-1\). In particular \(s_+\ne s_-\). Set
\[
 z(P)=\frac{s_- h(P+A_+)/h(A_+)-s_+ h(P+A_-)/h(A_-)}
              {s_+-s_-}.
\]
Thus \(z(O)=-1,\ \sum_{V\in E[\lambda]}z(V)=0,\ \sum_{0\ne V\in E[\lambda]}z(V)=1\). The table of possible \(z\)'s is finite and depends only on \(\lambda\bmod 5\); the two original curves use the same \(z\). The poles lie at \(-A_i,T_0-A_i\) and are all simple. A single integer clears the denominators of all \(z(S)\): on a potential good model at fixed bad places, the reduction of \(S\) is nonzero of order \(\ell\) away from \(\ell\), disjoint from any section of order dividing ten; at \(\ell\nmid10\) the four marks retain their orders 5 or 10, and the reduction of \(S\) has order dividing \(\ell\). Passing to one fixed potential-good model and comparing rational functions only entails fixed vertical multipliers. The fixed-field descent for the two moments in ce587 applies word for word to each of these markers.

Let
\[
 \mathcal D_{\lambda,u}=\sum_{0\ne V\in E[\lambda]}z(V)f([u]V).
\]
Here \(u\bmod\lambda\ne0\); the sum lies in \(F'\) and is independent of its Gaussian lift. If \(r\) is the chosen generator on this actual grid, the uncorrected fixed-field trace of the \(k\)-th moment is exactly \(C\sum_{j=0}^{m-1}\binom jk\mathcal D_{\lambda,r^j}\). In the sequential two-moment test the second uncorrected trace suffices after the first vanishes modulo the prime being tested.

## A logarithmic kernel and exact reciprocity

By pairing \(V,-V\), the divisor \(\sum_{0\ne V\in E[\lambda]}[V]-m[O]\) is principal; explicitly a product of one \(x-x(V)\) for each pair generates it. Let \(K_\lambda=(d\log\Psi_\lambda)/\omega\) for such a generator. It is an odd rational function over \(K\) with residue 1 at each nonzero kernel point and residue \(-m\) at \(O\), for \(K_\lambda\omega\). There is neither a period choice nor a scaling ambiguity in this algebraic definition.

Take any nonzero \(u\equiv r^j\bmod\lambda\) divisible by 10 in \(\mathbf Z[i]\), possible by CRT. Then \(f([u]P)\) vanishes to order at least two at each pole of \(z\): the pole orders of \(z\) are one and \(f\) is even and vanishes at \(O\). For the earlier \(x\)-marker it suffices that \(5\mid u\); its poles have order two. The product \(z(P)f([u]P)\) is regular at all these points. Its poles can otherwise only be simple, at the points \([u]P=B\), and its residue against \(\omega\) there is \(n_B z(P)/u\). The four fixed marker poles, the moving simple poles, and the nonzero \(\lambda\)-kernel points produce no intersection under the stated choice and exclusion of the finite primes dividing the order of a mark. The product vanishes at \(O\). The residue theorem for \(z(P)f([u]P)K_\lambda(P)\omega\) now gives the exact equality
\[
 \boxed{\displaystyle
 \mathcal D_{\lambda,u}=-\frac1u\sum_{B}n_B\sum_{[u]P=B}z(P)K_\lambda(P).}
\]

For fixed \(u\) the dependence on \(\lambda\) in this expression can be made explicit. In the complex uniformization \(\mathbf C/\Lambda\) with \(dt=\omega\), let \(Z(t)=\zeta_\Lambda(t)-c\bar t\). There is a \(c\) making this periodic: the quasi-period map of zeta satisfies \(\eta(iw)=-i\eta(w)\) by the square-lattice transformation formula; on a Gaussian basis this forces \(\eta(w)=c\bar w\). Consequently
\[
 K_\lambda(t)=\lambda Z(\lambda t)-N(\lambda)Z(t).
\]
The antiholomorphic terms cancel. Both sides have the same residues throughout the lattice and are odd, so their constant difference vanishes. Each \(Z(P)\) at a fixed nonzero torsion point is algebraic and Galois-equivariant over \(K\) in the specified frame: choose a rational odd integer \(b>1\) congruent to 1 modulo its order and use \(Z(P)=K_b(P)/(b-b^2)\). The same \(b\) works on any finite collection of such points. If \(N_D\) is a common positive multiple of the orders of the points \(B\), then \([uN_D]P=O\) on the preimage set. Fix \(u\) divisible by 10 and fix \(\lambda\bmod (uN_D)\). This also fixes the marker. Then exactly
\[
 \mathcal D_{\lambda,u}=c_{u,\lambda\bmod uN_D}\lambda+d_u N(\lambda),\qquad
 c=-u^{-1}\sum_{B,P} n_B z(P)Z([\lambda]P),\quad
 d_u=u^{-1}\sum_{B,P} n_B z(P)Z(P).
\]
Both coefficients are in \(F'\) by Galois invariance of the weighted pole divisor and the finite sums; \(d_u\) also depends on which marker in the finite table is used. The primes are coprime to \(uN_D\), so the displayed zeta values are all taken away from the origin. This shows what is fixed by imposing a ray. It does not replace the \(m\) literal weights by a single fixed \(u\).

There is also an unconditional smaller-grid variant. Choose a nearest Gaussian representative of \(r^j\bmod\lambda\), so \(0<N(u)\le N(\lambda)/2\). Let \(\mathcal P\) be the four marker poles. The exact formula becomes
\[
 \mathcal D_{\lambda,u}
 =-u^{-1}\sum_{B} n_B\!\!\sum_{\substack{[u]P=B\\P\notin\mathcal P}}z(P)K_\lambda(P)
   -\sum_{A\in\mathcal P}\operatorname{res}_A(z(P)f([u]P)K_\lambda(P)\omega).
\]
The last four terms involve only fixed marked locations, whether or not their \(u\)-images collide with poles of \(f\). In a parameter \(d t=\omega,\ t(A)=0\), write
\(z=a_{-1}/t+a_0+\cdots,\ f([u]P)=b_{-1}/t+b_0+\cdots,\ K_\lambda=k_0+k_1t+\cdots\).
The residue is \((a_{-1}b_0+a_0b_{-1})k_0+a_{-1}b_{-1}k_1\); allow \(b_{-1}=0\) at regular points. Here \(k_0=\lambda Z([\lambda]A)-N(\lambda)Z(A)\) and \(k_1=-\lambda^2 x([\lambda]A)+N(\lambda)x(A)\). The local coefficients of \(f\) are determined by the fixed point \([u]A\), the scaling \(u\) and its fixed Laurent expansion. The sums on the right run over fibers of size \(N(u)\) for each fixed mark. This formula alone is one reduction in degree, without a proved iterative reciprocity for arbitrary words of multipliers.

## Size of a single correlation

For either embedding of the Gaussian lattice, each \(\lambda\)-grid of norm \(\ell\) has spacing \(\asymp\ell^{-1/2}\) on the fixed complex torus. For any fixed torsion pole \(A\) of denominator \(b\) coprime to \(\ell\), its distance to this grid is \(\gg_b\ell^{-1/2}\) unless it is on the grid (the marked poles are disjoint). Indeed multiplying by \(b\) sends each difference to an \(\ell\)-grid point, and separately accounts for a zero resulting from multiplication by \(b\); in that case \(V=O\), and \(A\ne O\) stays a fixed distance away. A ring of radii \(j/\sqrt\ell,(j+1)/\sqrt\ell\) contains \(O(j+1)\) grid points by disjoint small discs. For either fixed merely simple-pole function, summing inverse distance squared over these rings gives \(O(\ell\log(2\ell))\) for its squared absolute values. Since \([u]\) permutes this grid, Cauchy–Schwarz gives \(|\mathcal D_{\lambda,u}|\ll\ell\log(2\ell)\), uniformly in \(u\), in every one of the finitely many embeddings. No estimate here compares the full binomial-weighted trace to the odd squarefree part of \(\ell-1\) strongly enough to force an original surviving prime.