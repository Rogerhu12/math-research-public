# One rational finite Selmer group for many original primes of both types at once

R57 Supplement 354. For a positive multiple \(t\) of four let
\[
 f_{d,t}=\operatorname{AI}_{\mathbf Q(i)}^{\mathbf Q}(\psi_d^{1+2t}),
 \qquad k=2+2t,\qquad d=137,219 .
\]
Use the primitive forms and the middle twist \(1+t\). These are rational newforms: the split coefficients are sums of conjugate Gaussian integers, the inert traces are zero, and strong multiplicity one (or the ideal theta expansion) gives rationality of the form. The levels are the original fixed levels because the old finite type has order dividing four. We denote by \(\mathcal B_d(t)\) the direct sum, over **all** rational primes, of the discrete usual Bloch–Kato groups of the integral realization below.

There is a fixed finite set \(S\) of primes, independent of \(t\), such that, for both curves and all sufficiently large \(4\mid t\), \(\mathcal B_d(t)\) is finite and
\[
 \mathcal B_d(t)[N]\ \simeq\ \operatorname{Sel}_N(E_d/\mathbf Q)
 \quad\text{whenever}\quad
 (N,\textstyle\prod_{p\in S}p)=1,\qquad
 \mathcal L(N):=\operatorname{lcm}_{p^m\parallel N}
       \big((p-\chi_{-4}(p))p^{m-1}\big)\mid t.                     \tag{1}
\]
Here \(N>1\). No coefficient extension occurs in (1). In particular one can always take \(t=\mathcal L(N)\) for large \(N\): this tends to infinity and
\[
             \mathcal L(N)\le (1+1/p_{\min})N ,
\]
where \(p_{\min}\) is the least prime divisor. Each term in the lcm is divisible by four, so multiplying them overcounts by at least \(4^{\omega(N)-1}\); this proves the bound. Only finitely many prime powers have the indicated period below any given bound.

Moreover, there are arbitrarily large \(t\) as above for which at least
\[
                \exp\left(0.32\,\frac{\log t}{\log\log t}\right)                 \tag{2}
\]
distinct **split** primes, and as many distinct **inert** primes, occur simultaneously in (1), with \(m=1\), for the same \(t\) and both curves. Thus each corresponding finite group has at least this many prime divisors of each type; every one divides the group order to exponent at least two. The product of these forced prime squares exceeds every fixed power of the weight for large \(t\) in the sequence.

## A rational integral realization and canonical reductions

At each prime \(p\) put \(M=T_pE_d\), \(R=\mathbf Z_p[i]\) meaning \(\mathbf Z[i]\otimes\mathbf Z_p\) also in the split case. This lattice is free of rank one over \(R\) by CM (equivalently use the complex uniformization on the division points). The Galois action is semilinear via its action on \(i\). Define
\[
        T_{d,t,p}=M^{\otimes_R(1+2t)}(-t)
\]
with diagonal semilinear action, taking the Tate twist over \(\mathbf Z_p\). This is a **rank-two \(\mathbf Z_p\)** lattice. Restricted to the CM field its rational characters after splitting are \(\psi_{d,p}^{1+2t}\chi_{\rm cyc}^{-t}\) and the conjugate, interchanged outside the CM field. Thus the cohomological representation is the middle twist in question: equivalently the inverse power times \(\chi_{\rm cyc}^{1+t}\) gives the other line. The isomorphism holds over \(\mathbf Q_p\) by equality of characters and absolute irreducibility. R353's bounded-conductor result gives \(L(f_{d,t},1+t)\ne0\) for all sufficiently large \(4\mid t\). Both sentences of [Kato, *Astérisque* 295, Theorem 14.2(2), p. 235](https://archive.numdam.org/item/AST_2004__295__117_0.pdf#page=120) now apply to the trivial character: each summand is finite and for **this fixed form** almost all summands vanish. This proves total finiteness without any uniform version of Kato's last assertion.

Let \(v\) be any \(R\)-basis of \(M\) and \(e_p\) the perfect Weil pairing with values in \(\mathbf Z_p(1)\). The element
\[
             b(v)=(v\otimes_R v)\otimes e_p(v,iv)^{-1}
                    \quad\text{in }M^{\otimes_R2}(-1)
\]
uses the dual generator to \(e_p(v,iv)\), which is primitive since \(v,iv\) are a \(\mathbf Z_p\)-basis. Replacing \(v\) by \(av\) multiplies the pairing by \(a\bar a\), so \(b(av)=(a/\bar a)b(v)\). Also
\(g b(v)=\chi_{-4}(g)b(gv)\)
since \(g i=\chi_{-4}(g)i\) on the coefficient ring. For odd \(p\), the norm-one units modulo \(p\) have order \(p-\chi_{-4}(p)\), and the principal kernel modulo \(p^m\) is killed by \(p^{m-1}\) by binomial expansion. Therefore when the displayed period in (1) divides \(t\), the reduction of \(b(v)^{\otimes t}\) modulo \(p^m\) is Galois invariant and independent of \(v\). Tensoring with this generator identifies \(M/p^m\) with \(T_{d,t,p}/p^m\) canonically.

## Usual local conditions and the global maps

Take \(S\) to contain 2, the old primes, and the fixed small exceptions in the local arguments. At inert \(p\), use R349's two-axis argument as proved in R353: the common residual representation is irreducible, both signs are \(+1\), both integral local finite lines are saturated primitive isotropic axes, and residual parity chooses the same axis. The proof only requires congruence modulo \(p^m\), not that the multiplier of \((p+1)p^{m-1}\) be one. The pairing from the determinant after transport by the displayed coefficient isomorphism is a unit multiple of the original, so the uniqueness of the lift applies. The argument after extension to the unramified quadratic ring descends by faithful flatness (finite cohomology and the propagated conditions commute with free scalar extension).

At split \(p\), \(M\) is the direct sum of its two integral ordinary characters. The local finite line is the cohomology of the connected character, with zero condition on the étale character. Indeed the two residual characters, and their Tate duals, have no invariants: the étale unit root reduces to \(a_p\not\equiv1\bmod p\) by full rational 2-torsion and the Hasse bound, and the connected residual character is nontrivial on inertia. This persists under the congruence. In the transformed lattice the labelled exponents are \(1+t,-t\) on these same two axes. Each has local rational cohomology dimension one by local duality and Euler characteristic. The finite dimensions are one and zero by the Bloch–Kato fundamental exact sequence. Cohomology on both integral axes is free and reduces exactly at every finite depth by the same residual vanishing. The coefficient comparison is \(R\)-linear and preserves the axes, proving the assertion also in this case.

At old bad primes inertia retains its fixed nontrivial finite scalar on the two CM lines over \(K\), as in R344; the Tate twist is unramified there. The local cohomology vanishes, by restriction of degree at most two and the scalar argument. Everywhere else away from \(p\) the propagated finite condition is unramified: the lattices are unramified and the Frobenius eigenvalues have complex absolute value the square root of the residue cardinality, so Frobenius minus one is surjective on the divisible coefficients. Thus the finite-depth comparison preserves all local conditions. As global residual invariants vanish, the finite group is the exact \(p^m\)-torsion of the discrete group. The original groups are those for actual Kummer images. Taking the direct sum over the prime powers proves (1).

For \(N\mid N'\) and independently chosen weights satisfying the respective period conditions, the natural inclusion and reduction maps on the original groups are realized on these finite groups. In the \(p^m,p^n\) coordinates with \(m\le n\), identify through the canonical generators at depth \(m\), multiplying by \(p^{n-m}\) for the inclusion into depth \(n\) or first reducing for the reverse map, as in R353 (2). They compose at intermediate weights. In particular the direct limit for \(t=\mathcal L(N)\) over divisibility is the prime-to-\(S\) discrete elliptic Selmer group. For each \(N\) as in (1) the Kummer sequence gives
\[
            \frac{\#\mathcal B_d(t)[N]}{N^2}
                    = \#\mathrm{Sha}(E_d/\mathbf Q)[N].             \tag{3}
\]
Here \(S\) includes rational torsion primes. Uniform boundedness of (3) over \(N\) would be equivalent to finiteness of the prime-to-\(S\) part; the primes in \(S\) still require separate treatment.

## Many primes of both kinds for the very same form

We use the shifted-prime divisor argument of Prachar with two signs, keeping the lcm common. We recall the precise unconditional input from Alford–Granville–Pomerance, [*There are infinitely many Carmichael numbers*, Annals 139 (1994), (1.3), §3](https://dms.umontreal.ca/~andrew/PDF/carmichael.pdf). For \(B=0.41<5/12\), at each sufficiently large \(x\) there is a set of boundedly many exceptional integers, all exceeding \(\log x\), such that
\[
 \pi(y;m,a)\ge\frac{\pi(y)}{2\varphi(m)}
\]
if \((a,m)=1\), \(m\le\min(x^B,y/x^{1-B})\), and none of the exceptional integers divides \(m\).

Let \(L\) initially be the product of the odd primes at most \(1.6\log x\). For every exceptional integer dividing \(4L\) remove one of its odd prime factors from \(L\), possible by its size and the 2-part of \(4L\). With \(r=\omega(L)\) after removal,
\[
 \log L=(1.6+o(1))\log x,\qquad
 r=(1.6+o(1))\log x/\log\log x
\]
by the prime number theorem. Form \(m=4d'\) with \(d'\) a product of exactly \(\lfloor r/4\rfloor\) of these primes. Even the upper bound \(4(1.6\log x)^{r/4}\) is \(x^{0.40+o(1)}<x^B\). Take \(y=m x^{1-B}\). The theorem supplies \(\gg x^{1-B}/\log x\) primes \(p=mk+\sigma\) at each \(m\) for **each** \(\sigma=1,-1\), with \(1\le k\le2x^{1-B}\). Fixed small primes can be discarded.

For each sign separately some \(k_\sigma\) occurs at
\(\gg\binom r{\lfloor r/4\rfloor}/\log x\) different moduli, with distinct primes. Take
\[
                            t=4Lk_+k_- .
\]
For each of these primes \(p\equiv\sigma\bmod4\), \(p-\chi_{-4}(p)=m k_\sigma\mid t\). Both lists therefore occur in (1) for the same parameter. Now \(\log t\le(2.78+o(1))\log x\) and \(\log\log t\sim\log\log x\). With \(H(s)=-s\log s-(1-s)\log(1-s)\), Stirling gives the lower exponent constant \(1.6H(1/4)/2.78>0.32\), proving (2). In particular the assertion about the forced product follows already from the number of factors.

Take \(N\) to be the squarefree product of the two prime lists. If the original infinite-prime goal fails, for all sufficiently large primes both usual Sha coranks are positive and hence at least two by parity and rank two. The primes in the lists tend uniformly to infinity since \(m\) does. Thus on this sequence, failure forces
\[
                  N^4\mid\#\mathcal B_d(t)[N]\qquad(d=137,219)
\]
for all sufficiently large \(x\), by (3). Conversely if either group has order **less** than \(N^4\) on an unbounded subsequence, some prime in each such union has \(\mathrm{Sha}(E_d/\mathbf Q)[p]=0\) for one curve: the residual dimension is even, so otherwise every factor would contribute at least four dimensions. The estimates here are lower bounds. They do not establish that strict upper bound or either original target.
