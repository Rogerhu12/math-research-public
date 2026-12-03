# R30 — Fixed constants and simultaneous original Robert correlation units

**Proved intermediate result.** There are infinitely many ordinary primes \(p\) for which the two original marked Robert functions have simultaneously nonzero correlations at one common prime of a fixed number field, using one common split Gaussian auxiliary. The same assertion holds separately after averaging both functions over \(\mu_4\). For that average, a second argument gives simultaneous units at every place above every sufficiently large ordinary study prime, on infinitely many genuine double-admissible auxiliaries for that prime. These are actual original functions. The correlations are not the original first or second binomial moments, and this result does not prove that either original usual \(\Sha[p^\infty]\) is finite.

Write \(K=\mathbf Q(i)\), \(E:y^2=x^3-x\), \(\omega=dx/(2y)\), and
\[
F'=K(\sqrt{137},\sqrt{219},E[5]).
\]
Use the exact functions \(R_d,f_d=(d\log R_d)/\omega\), with their fixed primary dyadic markings, in [R25](R25-two-original-binomial-moments-at-one-auxiliary-prime.md) and its [original-projection supplement](R25-supplement-original-projection-and-integral-budget.md). Their source is the exact rational-function identity of [a091 R28](../../Astra-2Sha-a091f83b-20261203/results/R28-original-integral-robert-system-and-quadratic-anticyclotomic-moment.md). In particular \(f_d\) is even, \(f_d(O)=0\), and its poles are simple fixed torsion points with nonzero primitive \(d\)-part. Its coefficients lie in \(K(\sqrt d)\).

## 1. Exact trace-one marker

Choose generators \(A_+,A_-\) of the two order-five CM axes and put \(T_0=(0,0)\), \(h=y/x\). The differential \(h\omega\) has residues \(-1,+1\) at \(O,T_0\). The function is odd. An odd Gaussian integer \(\lambda\) fixes \(T_0\), and comparison of principal parts gives
\[
\sum_{V\in E[\lambda]}h(P+V)=\lambda h([\lambda]P).
\tag{1}
\]
The difference is constant and odd, hence zero.

Take a split auxiliary prime \(\ell=N\lambda\equiv2\) or \(3\pmod5\). Let \(m=\ell-1\). Define
\[
s_\pm=\frac{h([\lambda]A_\pm)}{h(A_\pm)}.
\]
The CM action \([i](x,y)=(-x,iy)\) sends \(h\) to \(-ih\). Thus \(s_\pm\in\mu_4\). Their squares are the quadratic characters of the two reductions of \(\lambda\) modulo the primes above 5; their product is \((\ell/5)=-1\). In particular \(s_+/s_-=\pm i\). Put
\[
z_\lambda(P)=
\frac{s_-\,h(P+A_+)/h(A_+)-s_+\,h(P+A_-)/h(A_-)}
     {s_+-s_-}.
\tag{2}
\]
This is one of finitely many functions, determined by \(\lambda\bmod5\). Its poles are simple and lie at \(-A_\pm,T_0-A_\pm\). Equation (1) gives
\[
z_\lambda(O)=-1,\qquad
\sum_{V\in E[\lambda]}z_\lambda(V)=0,\qquad
\sum_{V\ne O}z_\lambda(V)=1.
\tag{3}
\]
Both original rows use the same marker.

For a primitive \(S\in E[\lambda]\), the field \(H'=F'(E[\lambda])\) has cyclic Galois group of order \(m\) over \(F'\): the original CM action has full inertia at \((\lambda)\), whereas \(F'/K\) is unramified there outside a fixed finite set. Consequently the last sum in (3) is the actual field trace.

All evaluations needed below have fixed denominators. To see this uniformly, pass to one fixed extension and potential-good model at the finitely many bad places of the curve and markings. A nonzero \(\ell\)-torsion section cannot meet a fixed pole of order dividing \(20\cdot137\cdot219\) in reduction: away from \(\ell\) it retains order \(\ell\); at \(\ell\) each fixed pole retains its nonzero prime-to-\(\ell\) order. Fixed changes of model and the vertical divisors of the finite list of rational functions require only one fixed multiplier. We enlarge the finite excluded set by its divisors.

## 2. Fixed-field descent of the two original moments

Let \(\sigma S=[r]S\), where \(r\) generates \((\mathbf Z[i]/\lambda)^\times\), and retain the actual moments
\[
B_k=\sum_{j=0}^{m-1}\binom jk f_d([r]^jS),\qquad B_0=0.
\]
Let \(C\) clear their fixed denominators, \(b'_k=CB_k\), \(v=Cf_d(S)\). Put
\[
t=\sum_{j=0}^{m-1}j\,\sigma^jz_\lambda(S),\quad
b_1=\operatorname{Tr}(z_\lambda(S)b'_1),\quad
b_2=\operatorname{Tr}\bigl(z_\lambda(S)(b'_2-tb'_1)\bigr).
\tag{4}
\]
The two \(b_i\) belong to the same fixed field \(F'\). Equation (3) and the actual wrap identities give
\[
(\sigma-1)t=mz_\lambda(S)-1,\quad
(\sigma-1)b'_1=mv,\quad
(\sigma-1)b'_2=-b'_1+\frac{m(m-3)}2v.
\]
If \(M\) is the odd part of \(m\), then \(b'_1\) and \(b'_2-tb'_1\) are invariant modulo \(M\). For any such invariant \(y\),
\[
\operatorname{Tr}(z_\lambda(S)y)\equiv
y\,\operatorname{Tr}(z_\lambda(S))=y\pmod M.
\]
Therefore
\[
b'_1\equiv b_1,\qquad b'_2\equiv t b_1+b_2\pmod M.
\tag{5}
\]
At every retained \(p\mid M\), simultaneous vanishing of the original two moments at all places upstairs is equivalent to vanishing of the two fixed-field quantities. In the sequential test, after \(b_1=0\bmod p\), the uncorrected second trace suffices. Equation (5) does not supply nonvanishing of either \(b_i\).

Define the fixed-field correlations
\[
\mathcal D_d(\lambda,u)=
\sum_{0\ne V\in E[\lambda]}z_\lambda(V)f_d([u]V)
\quad(u\bmod\lambda\ne0).
\tag{6}
\]
Then \(\operatorname{Tr}(z_\lambda(S)B_k)=
\sum_j\binom jk\mathcal D_d(\lambda,r^j)\). The weights remain the literal multiplicative discrete-log weights.

## 3. Residue reciprocity for the fixed multiplier \(u=1\)

Write the complex curve as \(\mathbf C/\Lambda\) with \(dt=\omega\). The Gaussian lattice permits a periodic completed zeta function
\[
Z(t)=\zeta_\Lambda(t)-c\,\overline t.
\]
Indeed the quasi-period map satisfies \(\eta(iw)=-i\eta(w)\), so on a Gaussian basis it has the form \(c\overline w\). This also gives \(Z(-t)=-Z(t)\) and \(Z(it)=-iZ(t)\).

Let
\[
\Psi_\lambda=\prod_{V\in(E[\lambda]\setminus\{O\})/\{\pm1\}}
(x-x(V)),\qquad K_\lambda=(d\log\Psi_\lambda)/\omega.
\]
The divisor is \(\sum_{V\ne O}[V]-m[O]\). Comparing residues and using oddness shows
\[
K_\lambda(P)=\lambda Z([\lambda]P)-\ell Z(P).
\tag{7}
\]
The antiholomorphic terms cancel. At a nonzero torsion point \(P\), choose an odd integer \(b>1\) with \(b\equiv1\pmod{\operatorname{ord}P}\). Equation (7) for \([b]\) gives
\[
Z(P)=\frac{K_b(P)}{b-b^2}.
\tag{8}
\]
Thus every torsion value used here is algebraic and \(K\)-Galois equivariant, with no transcendental period ambiguity.

The poles of \(f_d\) and \(z_\lambda\) are disjoint. The product \(g_d=z_\lambda f_d\) has simple poles at fixed torsion points, and \(g_d(O)=0\). Write
\[
a_A=\operatorname{res}_A(g_d\omega),\quad
c_{d,\lambda}=\sum_A a_AZ(A),\quad
b_{d,\lambda}=\sum_A a_AZ([\lambda]A).
\]
The residue theorem applied to \(g_dK_\lambda\omega\) proves the exact formula
\[
\boxed{\ \mathcal D_d(\lambda,1)=
\lambda\bigl(c_{d,\lambda}\overline\lambda-b_{d,\lambda}\bigr).\ }
\tag{9}
\]
Both coefficients lie in \(F'\) by Galois equivariance. The coefficient \(c_{d,\lambda}\) depends only on the finite marker phase. The coefficient \(b_{d,\lambda}\) depends only on \(\lambda\bmod20d\). Consequently a fixed integer \(C'\) makes
\[
U_d(\lambda)=C'\mathcal D_d(\lambda,1)/\lambda
\]
integral in \(F'\), and every complex conjugate satisfies \(|U_d(\lambda)|\ll\sqrt\ell\).

For completeness there is also an exact formula at every other fixed multiplier. If \(10\mid u\) and \(u\bmod\lambda\ne0\), the zeros of \(f_d([u]P)\) cancel the four marker poles. If \(\operatorname{div}R_d=\sum_B n_B[B]\), the same residue theorem gives
\[
\mathcal D_d(\lambda,u)=
-\frac1u\sum_B n_B\sum_{[u]P=B}z_\lambda(P)K_\lambda(P).
\tag{10}
\]
For fixed \(u\) and fixed \(\lambda\bmod u(20d)\), this is \(c_u\lambda+d_u\ell\), with fixed algebraic coefficients. The \(m\) multipliers in a binomial moment are not one fixed \(u\); no uniform replacement by (10) with fixed coefficients is being made.

## 4. Nonzero leading constants: a finite exact certificate

The original divisor and \(f_d(O)=0\) give a concrete formula. Choose the original dyadic half \(Q\) of \(T_0\) and a Gaussian generator \(T\) of \(E[d]\). With
\[
B_g=Q+[g]T,\qquad \chi(g)=(N(g)/d),
\]
one has
\[
\operatorname{div}R_d=2\sum_{g\in(\mathbf Z[i]/d)^\times}
\chi(g)([B_g]-[-B_g]),\qquad
f_Q(P)=4\sum_g\chi(g)\frac{y(B_g)}{x(P)-x(B_g)}.
\tag{11}
\]
The second equality follows by matching all residues and the value at \(O\). Translation by \(T_0\) negates the divisor; hence \(f_Q(P+T_0)=-f_Q(P)\).

For \(w_A(P)=h(P+A)/h(A)\), denote by \(c_A(Q)\) the constant \(\sum\operatorname{res}(w_Af_Q\omega)Z\). The two marker residues, the addition formula for \(Z\), and (11) give
\[
\begin{split}
h(A)c_A(Q)={}&
2\sum_g\chi(g)\bigl(h(B_g+A)+h(-B_g+A)\bigr)Z(B_g)\\
&+f_Q(A)\bigl(2Z(A)+h(A)\bigr).
\end{split}
\tag{12}
\]
Here \(Z(T_0-A)=-Z(A)-h(A)\). These identities hold algebraically by (8).

The [exact certificate](../scripts/verify-r30-robert-correlation-constants.js) evaluates (12) in two prime fields, with no numerical approximation. The data are:

| \(d\) | prime \(s\) | \(i\bmod s\) | Gaussian generator \(T\) | \(A_+\) | \(A_-\) |
|---|---:|---:|---|---|---|
|137|120121601|10960|(33804004,45579677)|(40375670,24317714)|(108055961,46923358)|
|219|76737601|8760|(53235133,69139083)|(61968270,72625560)|(32940978,18249118)|

Take \(Q=(i,1-i)\). In the order \(A_+,A_-,2A_+,2A_-\), the exact reductions of \(c_A\) are:

| \(d\) | dyadic half | four constants modulo \(s\) |
|---|---|---|
|137|\(Q\)|(50874562,46340500,95877468,82018417)|
|137|\(iQ\)|(6716268,68211564,19272322,102370629)|
|219|\(Q\)|(33920378,75134672,63383652,67479880)|
|219|\(iQ\)|(32489316,62729304,62217393,75414658)|

The script trial-certifies the two primes, checks every stated curve point and order, the two distinct five-axes, \(2Q=T_0\), and that \(T\) generates the full Gaussian \(d\)-torsion. For \(137=11^2+4^2\), both \([11\pm4i]T\) are nonzero. For \(219=3\cdot73\), \([73]T\ne O\) and both \([8\pm3i]([3]T)\ne O\). It enumerates all \(136^2\), respectively \(8\cdot72^2\), units \(g\), and uses only finite-field addition, inversion and integer arithmetic.

The \(Z\)-values are evaluated by exact addition chains:
\[
Z(P+Q)=Z(P)+Z(Q)+\frac{y(P)-y(Q)}{x(P)-x(Q)},\qquad Z(iP)=-iZ(P),
\]
with the tangent version on the diagonal. The relation \([d]T=0\) fixes \(Z(T)\) by computing \([d-1]T=-T\); \(2Q=T_0\) fixes \(Z(Q)\); and \([2]A_\pm=\pm[i]A_\pm\) fixes \(Z(A_\pm)\). All divisions in the certificate are nonzero. Smooth prime-to-\(s\) torsion lifting identifies these calculations with reductions of the algebraic values (8).

For every row in the table and \(j\in\{1,3\}\), \(k\in\{2,4\}\), the script checks
\[
c_j^2+c_k^2\ne0\pmod s.
\tag{13}
\]
Since \(s_+/s_-=\pm i\), (13) proves that the constant for (2) is nonzero for every marker phase. Replacing \(A\) by \(-A\) leaves its constant unchanged; replacing \(Q\) by \(-Q\) negates the whole function; replacing \(T\) by any other Gaussian generator multiplies it by \(\chi(g_0)\). Thus the finite certificate covers the actual primary labeling, not a newly selected unmarked function.

There is a separate certificate for the \(\mu_4\)-average
\[
f_d^\sharp(P)=\sum_{e\in\mu_4}f_d([e]P).
\]
Formula (11) implies \(f_Q(iP)=i f_{iQ}(P)\), so \(f_d^\sharp=2(f_Q+i f_{iQ})\). Omitting the harmless factor 2, the constants become
\[
(26630429,8237316,26630429,8237316)\quad(d=137),
\]
\[
(20566429,65876951,20566429,65876951)\quad(d=219).
\]
Their cross-axis sums of squares are also nonzero modulo the respective \(s\). The independently run verifier passes all 37 assertions, including every table entry and the \(\mu_4\) checks.

## 5. A common ordinary prime for both rows

Let \(\mathcal S\) be any finite set of study primes. Enlarge it by the primes ramifying in \(F'\), the fixed denominators and all fixed bad primes above. Apply [R26](R26-sifted-gaussian-auxiliaries-and-simultaneous-integral-third-differences.md), using its permitted progression \(\ell\equiv2\) or \(3\pmod5\). There are
\[
\gg_{\mathcal S}\frac{X}{(\log X)^{3/2}}
\]
split auxiliary primes \(\ell\le X\) with
\[
\ell-1=2^aM,\quad a\in\{2,3\},\quad
M\text{ squarefree},\quad
p\mid M\Longrightarrow p\equiv1\pmod4,\ p\notin\mathcal S.
\tag{14}
\]

Suppose \(M\mid U_{137}(\lambda)U_{219}(\lambda)\) as an ideal divisibility in \(\mathcal O_{F'}\). Since \(M\ge(\ell-1)/8\) and every conjugate of the numerator is \(O(\ell)\), the algebraic integer
\[
\kappa=\frac{U_{137}(\lambda)U_{219}(\lambda)}M
\]
has all conjugates bounded by a constant independent of \(\lambda\). It belongs to a finite set: the ring of integers is a lattice in its full Minkowski embedding. There are also only finitely many marker phases, rays modulo \(20\cdot137\cdot219\), and values of \(a\).

Fix any one such combination. In a chosen complex embedding, (9) gives
\[
(c_{137}\overline\lambda-b_{137})
(c_{219}\overline\lambda-b_{219})
=\kappa'(\lambda\overline\lambda-1)
\tag{15}
\]
for a fixed \(\kappa'\), absorbing \(C'\) and \(2^a\). Both leading constants are nonzero by §4. Dividing by \(\ell\) gives
\[
c_{137}c_{219}\frac{\overline\lambda}{\lambda}
=\kappa'+O(|\lambda|^{-1}).
\tag{16}
\]
If \(|\kappa'/(c_{137}c_{219})|\ne1\), there are only boundedly many solutions. Otherwise (16) puts \(\lambda\) within a fixed distance of one of two fixed rays. Each such strip contains \(O(\sqrt X)\) Gaussian lattice points with norm at most \(X\), by covering it with unit squares. Since there are finitely many combinations, only \(O(\sqrt X)\) of the auxiliaries in (14) can satisfy the asserted divisibility.

The sieve count is larger. For all the other auxiliaries there is a prime \(p\mid M\) for which \(U_{137}U_{219}\notin p\mathcal O_{F'}\). The prime \(p\) is unramified in \(F'\), so \(p\mathcal O_{F'}\) is radical. At some common prime \(\mathfrak P\mid p\), both factors are nonzero modulo \(\mathfrak P\). The elements \(C'\) and \(\lambda\) are units there. Hence
\[
\mathcal D_{137}(\lambda,1)\not\equiv0,\qquad
\mathcal D_{219}(\lambda,1)\not\equiv0\pmod{\mathfrak P}.
\tag{17}
\]
As the initial finite set \(\mathcal S\) was arbitrary, this proves infinitely many distinct ordinary \(p\) with this simultaneous same-place property.

Repeating exactly this argument with the separately certified \(f_d^\sharp\) proves the analogous infinitude for the two \(\mu_4\)-averaged correlations. The two versions are separate infinitude assertions; we do not claim all four values survive at the same prime.


## 6. A fixed nonzero value on genuine double-admissible auxiliary rays

The \(\mu_4\)-averaged version admits a stronger and different quantifier. For every sufficiently large ordinary study prime \(p\), there are infinitely many split auxiliaries \(\lambda\) with \(p\parallel N\lambda-1\), admissible for both actual original residual CM characters, on which the two averaged correlations are units at **every** place above \(p\).

Fix one permitted pair of fifth-torsion phases, for example \(s_+=1\), \(s_-=\pm i\). This is a condition on \(\lambda\bmod5\). It fixes both nonzero leading constants \(c_d^\sharp\) in §4. Impose in addition
\[
\lambda\equiv1\pmod{(1+i)^3},\qquad
\lambda\equiv-1\pmod{137\cdot219},\qquad
\lambda\equiv1+p\pmod{p^2}.
\tag{19}
\]
The moduli are coprime for the retained \(p\), so the Gaussian CRT gives a unit ray class. The prime ideal theorem in that fixed ray class supplies infinitely many degree-one prime ideals with a generator satisfying (19) and the chosen fifth-torsion phases. Prime ideals of higher degree have density zero here. The last congruence gives \(N\lambda\equiv1+2p\pmod{p^2}\), hence \(p\parallel N\lambda-1\). Moreover \(\chi_d(N\lambda)=1\) and \(\lambda\equiv1\pmod p\). The actual CM Frobenius \(\chi_d(N\lambda)\lambda\) is therefore \(1\) modulo \(p\) for both original curves. No auxiliary Euler factor that required these conditions has been silently changed.

We prove the exact identity
\[
\boxed{\ \mathcal D_d^\sharp(\lambda,1)/\lambda
=c_d^\sharp(\overline\lambda+1).\ }
\tag{20}
\]
Let \(\beta=-1\pm2i\), choosing either prime above 5. It fixes the original dyadic marking and permutes the odd marked divisor with character \(\chi_d(5)\). Comparing divisors of rational functions gives
\[
\prod_{V\in E[\beta]}R_d(P+V)
=\text{constant}\cdot R_d([\beta]P)^{\chi_d(5)}.
\]
After logarithmic differentiation,
\[
\sum_{V\in E[\beta]}f_d(P+V)
=\chi_d(5)\beta f_d([\beta]P).
\]
At \(P=O\) the right side is zero. The four nonzero points in \(E[\beta]\) are the \(\mu_4\)-orbit of the corresponding \(A_\pm\). Thus
\[
f_d^\sharp(A_\pm)=0,\qquad
f_d^\sharp(T_0\pm A_\pm)=0,
\]
the latter using translation by \(T_0\) and evenness. Hence \(g=z_\lambda f_d^\sharp\) has no pole at any of the four marker points: its poles are only original \(4d\)-torsion marks. It also vanishes at \(O\) and \(T_0\).

At each remaining pole \(A\), (19) fixes its dyadic part \(Q'\), whose double is \(T_0\), and negates its odd part. Therefore \([\lambda]A=T_0-A\). Writing \(a_A=\operatorname{res}_A(g\omega)\), the residue theorem applied to \(gh\omega\) gives
\(\sum_Aa_Ah(A)=0\), since the possible poles at \(O,T_0\) are canceled. The zeta addition formula gives
\[
Z(T_0-A)=-Z(A)-h(A).
\]
It follows that
\[
b^\sharp_{d,\lambda}
=\sum_Aa_AZ([\lambda]A)
=-\sum_Aa_AZ(A)=-c_d^\sharp.
\]
Substitution into (9) proves (20).

Exclude the finitely many rational primes dividing the fixed denominators or the nonzero norms of \(2c_{137}^\sharp c_{219}^\sharp\). For every remaining \(p\), (19) and (20) give the same fixed reductions
\[
\mathcal D_d^\sharp(\lambda,1)/\lambda
\equiv2c_d^\sharp\pmod{\mathfrak P}
\qquad\text{for every }\mathfrak P\mid p,
\tag{21}
\]
which are units simultaneously in both rows. These auxiliaries need not satisfy the squarefree restriction (14); §5 and §6 establish their distinct stated assertions.

## 7. The unresolved original projection

The exact first-moment relation for the two orientations is
\[
\operatorname{Tr}(z_\lambda B_1(r))+
\operatorname{Tr}(z_\lambda B_1(r^{-1}))
=-m\,\mathcal D_d(\lambda,1).
\tag{18}
\]
It has a factor \(m\). Thus (17) does not imply that either first moment is nonzero modulo a prime dividing \(m\). The same caution applies to the second moment in (5).

The original descended Kolyvagin object at a chosen \(p\mid m\) also requires the trivial character of the prime-to-\(p\) auxiliary subgroup. The \(\mu_4\) average removes only the fixed four-element part; in general the remaining factor \((\ell-1)/(4p)\) has not been removed. The stronger admissible statement (21) still does not remove this subgroup. The actual original simultaneous low-moment conditions in R25/R26 may hold both at the primes of (17) and on the auxiliaries of (21). The next required step is this marked projection or a direct original usual Selmer bound, not another interpretation of correlation nonzero as Sha finiteness.
