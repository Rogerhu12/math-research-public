# Pending independent review — a fixed trace-one marker for the actual split auxiliary moments

Use the two marked functions \(f_d\), their common denominator \(C\), and the split Gaussian auxiliaries in the all-Gaussian moment proof (commit 71bedd730181b79434149057be69eba178da2234). Write \(K=\mathbf Q(i),F=K(\sqrt{137},\sqrt{219}),E=E_1\). This note supplies exact descent of both moments to a fixed number field and a distribution formula for their correlation sums. It supplies no nonzero residue or horizontal bound.

Take the two primes over 5 in \(\mathbf Z[i]\); choose \(A_+,A_-\) generating the two order-five axes on \(E\), and put \(F'=F(E[5])\). Their \(x\)-coordinates are nonzero since \(x=0\) on \(E\) is a point of order two. Set
\[
 z(T)=-\tfrac12\left({x(T+A_+)\over x(A_+)}
                         +{x(T+A_-)\over x(A_-)}\right).
\]
In the split-prime sieve impose \(\ell\equiv2\) or \(3\bmod5\), and \(\ell\equiv-1\) at each other odd element of the prescribed finite set. One may choose just one of 2 and 3. Both the residue and its difference from 1 are units modulo 5, and the sieve hypotheses at all other primes stay the same. Thus the same lower bound and the same squarefree restriction on the odd part of \(m=\ell-1\) apply, with 5 excluded. Take either Gaussian ideal \((\lambda)\mid\ell\), a primitive generator \(S\in E[\lambda]\), and the same generator \(r\in(\mathbf Z[i]/\lambda)^\times\) used for the full moments. Discard the finite bad primes throughout. The action over \(F'\) on \(S\) is still the full cyclic group of order \(m\): inertia at \((\lambda)\) is full, while \(F'/K\) is unramified there. Write \(H'=F'(E[\lambda])\), \(G=\mathrm{Gal}(H'/F')=\langle\sigma\rangle\) with \(\sigma S=[r]S\).

For any \(A\) away from the kernel poles, elliptic distribution gives
\[
  \sum_{T\in E[\lambda]}x(A+T)=\lambda^2 x([\lambda]A).
\]
Indeed both sides have the same double principal parts and their difference is constant. At the origin this constant is \(\sum_{0\ne T\in E[\lambda]}x(T)=0\) since \([i]\) preserves the kernel and negates \(x\); both leading Laurent expansions have zero constant for our short equation and invariant differential. On each order-five axis \([i]\) is multiplication by 2 or \(-2\). Thus
\[
 {x([\lambda]A_\pm)\over x(A_\pm)}
      =\left({\lambda\bmod\mathfrak p_{5,\pm}\over5}\right).
\]
The two signs are opposite because their product is \((\ell/5)=-1\). The sum of the two complete traces of the normalized \(x\)-coordinates is zero, whereas \(z(O)=-1\). After dropping the origin one obtains the exact characteristic-zero identity \(\mathrm{Tr}_{H'/F'} z(S)=1\).

Only a fixed denominator is required. Away from a fixed set containing 2,5 and the nonunit places of \(x(A_\pm)\), the curve and the chosen sections have smooth integral models. At a place of residue characteristic different from \(\ell,5\), the reductions of \(A_\pm\) retain order five and those of \(S\) retain order \(\ell\). Their sums do not reduce to the origin. At a place above \(\ell\) a reduction of \(S\) has order dividing \(\ell\); the reduction of \(A_\pm\) remains of order five, with the same conclusion. At residue characteristic 5 the \(\ell\)-torsion specializes injectively at good reduction and cannot cancel a reduction of order dividing five. At the remaining fixed places, one may work over fixed extensions of potential good reduction and use one fixed Weierstrass change and one fixed multiplier to clear denominators. Hence a fixed integer \(D\) makes all \(Dz(S)\) and its conjugates integral, uniformly in \(\lambda\). In what follows work in \(\mathcal O_{F'}[1/(2CD)]\) and upstairs, or use \(C B_j\) and only invert \(2D\). Enlarge the sieve exception set by the finitely many odd divisors of this denominator.

Write \(b'_j=C B_j\), \(v=C f_d(S)\), and form
\[
 t=\sum_{j=0}^{m-1}j\,\sigma^j z(S),\qquad
 b_1=\mathrm{Tr}(z(S)b'_1),\qquad
 b_2=\mathrm{Tr}\big(z(S)(b'_2-tb'_1)\big).
\]
Thus \(b_1,b_2\) are actual elements of the fixed field \(F'\) with at most the fixed denominators \(D,D^2\). Since \(N z(S)=1\), one has \((\sigma-1)t=mz(S)-1\). The actual moment identities give \((\sigma-1)b'_1=mv\) and \((\sigma-1)b'_2=-b'_1+\tfrac12m(m-3)v\). Consequently, modulo the odd part \(M\) of \(m\), \(b'_1\) and \(b'_2-tb'_1\) are \(G\)-invariant. If \(y\) is invariant modulo \(M\), then \(y\equiv\mathrm{Tr}(z(S)y)\bmod M\), directly by the trace-one identity term by term. In particular, simultaneously at all retained factors of \(M\),
\[
       b'_1\equiv b_1,\qquad b'_2\equiv t b_1+b_2\pmod{M}.
\]
For each rational prime divisor of \(M\), the two vanishing tests in \(H'\) are equivalent to the two tests on \(b_1,b_2\) in \(F'\). In a sequential test, once \(b_1=0\bmod p\) the uncorrected \(\mathrm{Tr}(z(S)b'_2)\) also has the same second residue. Neither fixed-field trace is asserted nonzero in characteristic zero. For a single inert rational auxiliary \(q\), the earlier one-point version uses \(z=x(A+S)\), for which \(\mathrm{Tr} z=q^2x(qA)-x(A)\); at \(q\equiv 2,3\bmod5,\ p\mid q+1\) this is \(x(2A)-x(A)\), a fixed nonzero value at all but finitely many \(p\). The exact trace-one formula above specifically uses the split auxiliary family.

For the uncorrected traces put \(u=r^j\in(\mathbf Z[i]/\lambda)^\times\) and
\[
 \mathcal D_{\lambda,u}=\sum_{T\in E[\lambda]\setminus\{O\}} z(T)f_d([u]T).
\]
Then \(\mathrm{Tr}(z(S)b'_k)=C\sum_j\binom jk\mathcal D_{\lambda,r^j}\). All \(\mathcal D_{\lambda,u}\) belong to \(F'\); they do not depend on a lift of \(u\). The summand at \(T=O\) would be zero since \(f_d(O)=0\). This is a correlation of two fixed functions on the same grid. The separate single-function distribution formula does not factor a trace of their product. The coefficient still depends on the literal multiplicative permutation of that grid, and the weights on \(j\) are the original ones.