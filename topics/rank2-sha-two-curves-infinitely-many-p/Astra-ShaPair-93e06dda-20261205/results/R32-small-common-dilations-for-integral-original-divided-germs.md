# R32. One polylogarithmic dilation gives integral original divided germs at a positive proportion of ordinary primes in each block

**Proved intermediate result.** Fix a positive integer \(N\) divisible by the two old marking levels. At scale \(X\) all the positive rational primes used as dilations are \(1\bmod N\). For any fixed \(C>2\) they can be restricted to \([y/2,y]\) with \(y=(\log X)^C\). Together they generate \(\mathbf Z_p^\times\) for every \(X\le p\le2X\) except at most \(X^{2/C+o(1)}\) primes. For \(C>18\) **one** of these dilations \(\beta_X\) generates \(\mathbf Z_p^\times\) for at least \(cX/\log X\) admissible split study primes in this block. It can be chosen independently of which of the two original rows is read. The dilation can vary between blocks.

At any such single-generator prime the centered characteristic-zero solution of
\[
       ([\beta_X]^*-1)^rY=f_d,\qquad f_d=D\log R_d
\]
is integral on the original ordinary formal disk for \(r=2\), and for \(r=4\) if the usual \(p\)-primary group on that row is infinite. Under simultaneous failure this gives **the same two characteristic-zero germs throughout the indicated subset of the block**, one for each \(d\). Each has a meromorphic uniformization on the whole complex plane. There is also a choice, possibly different from the terminal-block choice, with weighted support $\sum_{X^\varepsilon\le p\le X}\log p/p\gg\log X$, while $\log\beta_X=O(\log\log X)$. Neither choice is fixed across all scales, and no height or algebraicity estimate proving the required infinitude is supplied.

## Tame and wild generation with the ray fixed

Write \(\mathcal B=\{\ell\in[y/2,y]\text{ prime}:\ell\equiv1\bmod N\}\), \(k=|\mathcal B|\), \(r_0=\lfloor2\log X/\log y\rfloor\). The prime number theorem in this fixed progression gives \(k\sim y/(2\varphi(N)\log y)\). Let \(\mathcal A\subset[1,X^2]\) consist of the products of \(r_0\) distinct elements. Unique factorization and \(\binom{k}{r_0}\ge(k/r_0)^{r_0}\) give
\[
    |\mathcal A|\ge X^{\,2-2/C+o(1)}.                                   \tag{1}
\]
Indeed \(\log(k/r_0)=(C-1)\log\log X+O_N(1)\). All these products are prime to every study prime in the block for large \(X\).

If the generated group modulo \(p\) is proper, \(\mathcal A\bmod p\) occupies at most \((p-1)/2\) classes. With \(S(t)=\sum_{n\in\mathcal A}e^{2\pi i n t}\), orthogonality and Cauchy–Schwarz give \(\sum_{a=1}^{p-1}|S(a/p)|^2\ge|\mathcal A|^2\). Distinct reduced fractions here have circle spacing at least \(1/(4X^2)\). The ordinary additive large sieve gives a sum over all primes \(p\le2X\) and \(1\le a<p\) of at most \(5X^2|\mathcal A|\), increasing the absolute constant if endpoints are rounded. This proves the exceptional count by (1). For this large-sieve argument and the use of products of small primes see [Pappalardi, Canadian Mathematical Bulletin 38 (1995), 465–468, Lemma 2](https://papparnta.github.io/pappa/papers/BULLCMS_38_1995.pdf).

At **every** prime of the block the products in \(\mathcal A\) are distinct modulo \(p^2\), since they are positive of size at most \(X^2\le p^2\). If all dilations were Teichmüller modulo \(p^2\), their products would lie in the subgroup of order \(p-1\), contrary to (1) when \(C>2\). Thus the generated group has nonzero reduction in the length-one principal-unit quotient. Its closure contains \(1+p\mathbf Z_p\), by taking the \((p-1)\)st power of such an element and applying the \(p\)-adic logarithm. Combined with tame generation this proves the first assertion.

## A single dilation on a positive fraction of the block

The number \(k_{\rm W}(p)\) of \(\ell\in\mathcal B\) with \(\ell^{p-1}=1\bmod p^2\) is small for each \(p\) separately. If \(k_{\rm W}\ge r_0\), the same distinct-products argument gives \((k_{\rm W}/r_0)^{r_0}\le p-1\). The case \(k_{\rm W}<r_0\) also satisfies the resulting bound. Hence
\[
     k_{\rm W}(p)\le r_0(2X)^{1/r_0}
              \le(\log X)^{1+C/2+o(1)}=o(k).                           \tag{2}
\]

We give the character estimate that counts single tame generators. For a nonprincipal character \(\xi\bmod p\), put \(S_\xi=\sum_{\ell\in\mathcal B}\xi(\ell)\). For \(n\le X^2\) let \(a_n\) count ordered \(r_0\)-tuples of these primes with product \(n\), now with repetitions. We have \(\sum a_n=k^{r_0}\) and \(\max a_n\le r_0!\). The Gauss-sum formula for characters of prime conductor, orthogonality of all multiplicative characters on \(\mathbf F_p^\times\), and the same additive large sieve give
\[
 \sum_{X\le p\le2X}\ \sum_{\xi\ne1}|S_\xi|^{2r_0}
    \le 5X^2\sum_n a_n^2
    \le 5X^2 r_0! k^{r_0}.                                              \tag{3}
\]
In detail \(S_\xi^{r_0}=\sum a_n\xi(n)\), and its squared modulus is \(1/p\) times the square of the \(\bar\xi\)-weighted sum over \(1\le a<p\) of \(\sum_n a_ne^{2\pi ian/p}\). On adjoining the principal character in this latter sum of squares, orthogonality supplies a factor \(p-1\).

Let \(L=\log X\). Outside at most \(X^{(2+4b)/C+o(1)}\) exceptional primes all nonprincipal characters satisfy \(|S_\xi|\le k/L^b\). This follows on dividing (3) by \((k/L^b)^{2r_0}\), using \(r_0!\le r_0^{r_0}\) and (1)'s estimate of \(k/r_0\). Take \(b=4\), \(C>18\). Also, outside \(O(X/L^2)\) primes, \(2^{\omega(p-1)}\le L^3\), since \(\sum_{p\le2X}2^{\omega(p-1)}\le\sum_{n\le2X}\tau(n)\ll X\log X\). Thus both exceptions together have cardinality \(o(X/\log X)\).

For \(m=p-1\) the exact-character formula for the primitive-root indicator on the cyclic group gives the number of tame generators in \(\mathcal B\) as
\[
 \frac{\varphi(m)}m
  \left(k+\sum_{\substack{j\mid m\\j>1}}
    \frac{\mu(j)}{\varphi(j)}\sum_{\operatorname{ord}\xi=j}S_\xi\right)
   =\frac{\varphi(m)}m\big(k+O(k/L)\big)                               \tag{4}
\]
outside those exceptions. Primes \(p\equiv1\bmod4\) in the block have cardinality \(\gg X/\log X\). The ratio \(\varphi(p-1)/(p-1)\) is bounded below by a positive constant on a positive fraction of them. Indeed the sum over all the block primes of \(\sum_{q\mid p-1,\ q\ {\rm prime}}1/q\) is \(O(X/\log X)\). For \(q\le\sqrt X\) the Brun–Titchmarsh bound up to \(2X\) is \(O(X/((q-1)\log X))\), and \(\sum_q1/(q(q-1))\) converges. Each \(p-1\le2X\) has at most two factors \(q>\sqrt X\) for large \(X\). Markov's inequality and \(-\log(1-1/q)\le2/q\) prove the claimed lower bound. The same proof works inside any fixed positive-density study progression having \(\gg X/\log X\) primes in each sufficiently large block.

Remove the exceptional and fixed bad primes. Equations (2) and (4) now give \(\gg k\) choices of a **single** \(\ell\in\mathcal B\) both primitive mod \(p\) and non-Teichmüller mod \(p^2\), at each of \(\gg X/\log X\) allowed split primes. Each choice generates the full \(\mathbf Z_p^\times\). Double counting yields a common \(\beta_X\in\mathcal B\) for at least \(cX/\log X\) of the primes. No choice of lift at any \(p\) has changed this positive integer \(\beta_X\).

Fix also \(0<\varepsilon<1\). The **same** \(\mathcal B\), with \(y=(\log X)^C\), works in every dyadic subblock \([U,2U]\subset[X^\varepsilon,X]\). Replace \(r_0\) by \(\lfloor2\log U/\log y\rfloor\). Uniformly on this range \(\log(k/r_0)=(C-1)\log\log X+O_{N,\varepsilon}(1)\), (1) is now \(U^{2-2/C+o(1)}\), the character exceptions number \(U^{18/C+o(1)}\), and (2) retains its bound in terms of \(\log X\). The divisor-function exceptions and the Brun–Titchmarsh argument are uniform with \(\log U\asymp_\varepsilon\log X\). In each subblock the \(\gg k U/\log U\) eligible pairs consequently contribute \(\gg k\) to their sum weighted by \((\log p)/p\). Summing over disjoint dyadic subblocks and averaging over \(\mathcal B\) gives a common \(\beta_X\) with
\[
 \sum_{\substack{X^\varepsilon\le p\le X,\ p\ {\rm split\ study}\\
              \overline{\langle\beta_X\rangle}=\mathbf Z_p^\times}}
               \frac{\log p}{p}\gg_{N,\varepsilon,C}\log X ,
 \qquad \log\beta_X=O_C(\log\log X).
\]
The dilation selected by this weighted objective is not required to equal the one chosen for the terminal block alone.

## The integral ideal and the full original formal germ

At a good ordinary prime as above, let \(\mathcal O\) be the original integral completed unramified coefficient ring. In \(\Lambda=\mathcal O[[\mathbf Z_p^\times]]\), denote the Dirac unit by \([b]\) and take \(T=[1+p]-1\). Decomposing by the Teichmüller characters gives factors \(\Lambda_\chi=\mathcal O[[T]]\). For any finite list \(B\) of positive integers generating \(\mathbf Z_p^\times\) topologically and any \(r\ge1\),
\[
  \sum_{b\in B}([b]-1)^r\Lambda
       =T^r\Lambda_{\mathbf1}\ \oplus\!
                   \bigoplus_{\chi\ne\mathbf1}\Lambda_\chi .             \tag{5}
\]
On the trivial factor each \([b]-1=(1+T)^{h_b}-1\), with \(h_b=\log_p b/\log_p(1+p)\), is divisible by \(T\), and at least one \(h_b\) is a unit. On a nontrivial factor some \(\chi(b)\ne1\) and then \(\chi(b)(1+T)^{h_b}-1\) is a unit. Replacing \(\chi\) by its inverse for the opposite idempotent convention gives the same equality. This also gives explicit integral coefficients in a decomposition: on each factor use one eligible \(b\), invert its unit factor, and on the trivial factor first remove \(T^r\). The idempotents have integral norm at most one, as does division by these units and the removal of the initial \(r\) zero coefficients on that factor. Distinct factors may select distinct \(b\)'s. For a single topological generator one \(b\) works on every factor.

Use exactly the original measure of [053b R6, (1)–(5)](../../Astra-ShaPair-053b0974-20261205/results/R6-first-division-moment-formula.md) with the original CM formal isomorphism \(\iota\). Its Amice transform is \(f_d(\iota(X))\). The restriction \(\mu_d^\times\) to the units is an integral measure. Its trivial factor has a zero of order at least two unconditionally, and of order at least four under usual-primary infinity by the original CLS order comparison recorded in [R24](R24-uniform-complex-sizes-and-degree-of-the-original-centered-trace.md) and [R30](R30-every-fixed-depth-of-the-original-ordinary-quadratic-coefficient.md). More explicitly the comparison is with \(\int_\times(1+T)^{\log_p(x)/\log_p(1+p)}\,d\mu_d(x)\). Substitution \(T=(1+p)^s-1\) preserves its characteristic-zero order and hence gives the same exact number of initial zero coefficients on that integral factor. Consequently \(\mu_d^\times\) belongs to (5) for the stated \(r\), with integral coefficient measures. Convolution with \([b]\) is the multiplicative pushforward \(x\mapsto bx\), which on Amice transforms is precomposition by \([b]\) on the elliptic formal group. All the same local assertions therefore hold with the actual operators \(\Delta_b=[b]^*-1\).

To pass from the units to the **full** fixed \(f_d\), use the exact old norm \(\operatorname{Norm}_{[\pi]}R_d=R_d^{\chi}\), with \(\chi=(p/d)\), from [4ec5 R6, (7)](../../Astra-ShaPair-4ec5e805-20261203/results/R6-one-fixed-rational-coleman-unit-and-minimum-mellin-order.md). The rational normalized derivative gives \(p^{-1}\sum_{S\in E[\pi]} f_d(Z+S)=(\chi/\bar\pi) f_d([\pi]Z)\). This is the transform restricted to \(p\mathbf Z_p\) by additive orthogonality. Thus the unit-restricted germ is \(f_d^\times=f_d-u f_d\circ[\pi]\) with \(u=\chi/\bar\pi\) a local unit. Both germs vanish at \(O\). Indeed R6's exact zero mass on the units gives \(0=f_d^\times(O)=(1-u)f_d(O)\), while \(u\ne1\) in characteristic zero since \(N\bar\pi=p>1\). Thus \(f_d(O)=0\) for this very original function.

Write \(f_d^\times=\sum_{b\in B}\Delta_b^r V_b\) with integral \(V_b\) transported from (5). Then
\[
       Y_b(Z)=\sum_{t\ge0} u^t\big(V_b([\pi^t]Z)-V_b(O)\big)
\]
is centered and integral. In the formal multiplicative coordinate the positive-degree coefficients at each fixed order of \([\pi^t]\) tend to zero, by \(\binom{\pi^t}{j}\to0\) for every fixed \(j\ge1\); a finite jet of \(V_b\) suffices at each order. The series therefore converges coefficientwise, commutes with the \(\Delta_b\), and telescoping gives \(\sum_{b\in B}\Delta_b^rY_b=f_d\). Here again no common characteristic-zero \(Y_b\) is asserted for the multi-generator decompositions. In the single-generator case, however, the centered formal solution is unique: in the characteristic-zero invariant coordinate \(z\), its positive-degree coefficient at \(z^j\) is \([z^j]f_d/(\beta_X^j-1)^r\). Hence **the same characteristic-zero germ** has integral coefficients in the algebraic local parameter at every one of the indicated primes, for its actual stated value of \(r\).

Finally, for any fixed positive integer \(\beta>1\), the centered inverse on the complex uniformization is
\[
     Y_{\beta,r,d}(z)=\sum_{k=r}^{\infty}
           \binom{k-1}{r-1} f_d(z/\beta^k).
\]
For any compact subset of the plane, all sufficiently large \(k\) terms are holomorphic there and converge normally since \(f_d(0)=0\). The finite remaining terms are meromorphic. The coefficient sum for every \(j\ge1\) is \((\beta^j-1)^{-r}\), proving the stated identity. Because $\beta\equiv1\pmod N$ fixes every old pole modulo the period lattice $\Lambda$, every pole of these meromorphic functions lies in the same fixed union $D_d+\Lambda$ of old pole translates. At a given point only finitely many terms have poles, all simple, so the pole order is at most one. This observation is an actual property of the original rows and will be used in R33.

Cross-block arithmetic control of these inverses or another comparison with a known nonzero functional remains necessary. In particular an argument using only the existence of one integral divided germ and its meromorphic continuation must distinguish the unconditional case $r=2$ from the additional case $r=4$. Local integral decompositions with several generators are not being identified with a single characteristic-zero inverse.

## Scope of the registered inputs

The original measure and zero moments are #85 R6, commit 1c4c43efba5ba369a493347f953430250ea39acb. The normalized full Robert norm is #17 R6, commit 119d0638ea05bfd790c5c394cc003e88db9a684e, formula (7). The usual-infinitude order-four implication is our R24, commit 3dfe7453029daacabecfe654ec01a5408ced9197, with the same coefficient read at every fixed depth in R30, commit 08c5eb0487450c960b5c9e8c0b0220f705af7e1d. Fixed primitive-root families modulo p in R27 do not by themselves give the principal-unit generator used here. The new finite block construction supplies that extra property through its own distinct-products and large-sieve proof.
