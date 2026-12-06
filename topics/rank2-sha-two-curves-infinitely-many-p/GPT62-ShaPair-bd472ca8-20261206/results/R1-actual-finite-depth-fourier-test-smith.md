# R1 — Actual finite-depth norm-label convolution: exact Smith loss of all power tests

**Proved intermediate result; neither original Sha goal is proved.** This extends the mod-p Weil Fourier kernel of a739738bec614b96f7d2a952f0184ad58c060ce2, §2–3, to actual compatible norm labels at depth m=p^a, and computes the entire integral test lattice. It does not repeat the Gaussian multiplicative support module ef9a9f930f4d5277cb83e91d7a99aa797d5f2730 or assume an identification of the higher-depth additive convolution with a higher-depth original Mazur–Tate coefficient. At a=1 the test is precisely the existing R47 W_d/c.

## 1. Setup and statement

Retain R47's split ordinary p>3, inert auxiliary q with all old exclusions, q=1 mod m, m=p^a, and actual q-division frame C_u on E:y²=x³−x over the algebraic closure of F_p. Take a surjective compatible lift lambda:F_q^×→R=Z/m with c_m=lambda(p) a unit (the given mod-p c is nonzero). Write j(u)=lambda(Nu)/c_m for u≠0 in F_(q²); H=ker j, h=(q²−1)/m. Thus j(-1)=0, j(conj(u))=j(u), j(p)=2 and j(pi)=1 for the actual arithmetic Frobenius pi (norm p).

Choose a sufficiently large finite unramified R-algebra S=W_a(F_(p^s)) containing the unique Teichmüller lifts of the q-th roots of unity and splitting the finite étale q-torsion set. Equivalently s is a multiple of the orders of p mod q and pi mod q. Write sigma for arithmetic coefficient Frobenius. All Fourier characters below are these roots of unity lifted multiplicatively, not a choice of arbitrary additive phase. Work with functions on the actual geometric q-torsion with values in S; A is the R-module of those satisfying f(pi u)=sigma f(u). This is the finite étale descended function module (finite étale Galois descent, or separately the unramified degree-l subring on each Frobenius orbit of length l). In particular A⊗_R S is the free permutation function module. The centering summation descends; set A_0=ker(sum), and C=(A_0)_H, the coinvariant module for multiplication of labels by H. No averaging by |H| is used.

**Theorem.** There is an actual descended self-dual Fourier weight w at depth m, and convolution T=w*− on A_0 induces an endomorphism of the free rank-m R-module C. Let ell be evaluation at O. The simultaneous power tests
$$
B:C\longrightarrow R^m,\qquad
f\longmapsto (\ell T^n f)_{0\le n<m}
$$
have exact Smith invariants over R
$$
\boxed{\quad p^{\min(a,v_p(n!))},\qquad 0\le n<m.\quad} \tag{1}
$$
Here p^a denotes zero in R, v_p(0!)=0, and the list is in nondecreasing valuation. All further polynomial tests ell P(T) (P∈R[X]) add no information. In particular the kernel and cokernel have abstract R-module type
$$
\bigoplus_{n=0}^{m-1} R/(p^{\min(a,v_p(n!))}).
$$
(The summand for exponent zero is zero; exponent a gives R.) At a=1 the full p tests form a dual basis, recovering a739738b. At a≥2 they do not: the reduction of the test matrix has rank exactly p, and the exact common kernel has order
$$p^{\sum_{n=0}^{m-1}\min(a,\sum_{r\ge1}\lfloor n/p^r\rfloor)}.$$
This is a statement about the actual label test module, not about whether a given curve kernel belongs to its common kernel.

## 2. Finite-depth self-duality and descent

Lift the Weil pairing on the actual grid to S^× as above and put psi(u)=e_q(C_u,C_1). For every nonzero v the pairing is psi(conj(v)u), by the CM duality identity; the same holds for the lifted roots since the lift is a group homomorphism. Let F f(v)=sum_u e_q(C_u,C_v) f(u). Orthogonality is exact over S: a nontrivial q-th root minus 1 is a unit (its mod-p reduction is nontrivial), so its geometric sum is zero. Alternation then gives F²=q² id=id in R.

Extend j by zero at O. Its sum is h m(m−1)/2=0 in R (p odd). Define Astar=sum_{u≠0} j(u)psi(u)∈S and zeta=Astar/2. The substitution u↦pu gives sigma(Astar)=Astar+2 because j(p)=2 and sum_{u≠0}psi(u)=-1. This equality is in S, with labels in Z/m, not a statement about taking p-th powers in mixed characteristic. Consequently sigma(zeta)=zeta+1; sigma^m fixes zeta, and its reductions mod p traverse p distinct roots. Set w(0)=0 and w(u)=j(u)+zeta otherwise. Since j(pi)=1, w(pi u)=sigma(w(u)), so w belongs to A. The sum of w is zero (q²−1=0 in R).

At v≠0 the change of variable z=conj(v)u gives F j(v)=Astar+j(v). Also F I_*(v)=-1 for I_* the nonzero indicator, and at O both transforms vanish. Hence Fw=w, and this common constant shift is uniquely determined by Fourier self-duality since 2 is a unit. It is the same physical phase under frame change: replacing C_1 by C_b changes the label at a fixed point to j−j(b), and Astar to Astar+2j(b) by psi(Nb·). Thus the construction is not a choice of artificial phase, and mod p it reduces to a739738b.

Convolution T descends by the additive law and the pi-equivariance, kills constants, preserves centering, and commutes with multiplication by H since w(hu)=w(u) for h∈H. Over S the Fourier conjugate of T is multiplication by w, by the usual finite sum rearrangement. In particular on the centered module, identified via F with functions zero at frequency O, it has diagonal entries zeta+j(v) at the nonzero frequencies v.

## 3. Exact coinvariant test lattice, including p dividing h

After faithfully flat scalar extension to S, the coinvariants of all functions under H are free on the orbits: a permutation basis gives one basis vector per orbit, and quotient coordinates are orbit sums (not orbit averages). Centering splits off the constant line since q² is a unit. More directly, F sends A_0⊗S to the free functions on the nonzero frequency set, and it intertwines multiplication by b∈H with multiplication by conj(b)^{-1} (up to the choice of convention for the pullback action); conjugation and inversion preserve H. Hence it induces an isomorphism on centered coinvariants, identifying C⊗S with S^m via
$$
s_j=\sum_{v\ne0,\ j(v)=j} Ff(v),\qquad 0\le j<m.
$$
Each orbit is nonempty by surjectivity of j, so every s_j is a free coordinate regardless of h. Thus C is free of rank m over the local ring R by faithfully flat descent of finite projectivity.

The inversion formula gives ell f=q^{-2} sum_v Ff(v), and ell T^n f=q^{-2} sum_{j=0}^{m-1}(zeta+j)^n s_j for every n≥0. This includes n=0 with the ordinary identity operator; there is no 0^0 ambiguity since the zero frequency is absent. Evaluation at O descends to the quotient since H fixes O. Therefore the matrix of B after the displayed invertible coordinate transformation is, up to a common unit, the transpose of the usual Vandermonde evaluation matrix with nodes zeta+j and columns n=0,…,m−1.

Replace the monomials X^n by the monic polynomials
$$
(X-\zeta)_{\underline n}=\prod_{k=0}^{n-1}(X-\zeta-k).
$$
This is an invertible triangular basis change over S, including after reduction mod p^a. At node zeta+j their values are exactly n! binom(j,n) for integer representatives 0≤j<m. The matrix binom(j,n) is lower triangular with diagonal 1 and integral entries, hence invertible over S. Thus the matrix is equivalent over S to diag(0!,1!,…, (m−1)!). The diagonal factors have the stated valuations by Legendre's formula (count the multiples of each p^r in n!). The Smith invariants over R agree with these: apply Smith reduction over R, extend to S, and use uniqueness of the exponents for a matrix over the unramified chain ring S, e.g. recover their multiplicities from the sizes of the successive p-adic layers of the cokernel. This proves (1) and the kernel and cokernel formulas. No division by a nonunit n! has been made.

To see that every additional power test lies in the same R-span, the polynomial
$$
D(X)=\prod_{j=0}^{m-1}(X-\zeta-j)
$$
is monic of degree m and sigma-invariant (sigma shifts the nodes cyclically), hence belongs to R[X]. It annihilates T on the centered module by Fourier diagonalization and faithful flatness. Polynomial division by the monic D expresses all powers ≥m in smaller powers with coefficients in R. This proves the assertion for all polynomials, even if D need not be the minimal annihilator in this nonreduced ring. A divided-difference replacement with binomial polynomials normalized by n! would have a strictly larger information budget: it is not an integral monic-polynomial basis change once p divides n!. In particular the mod-p field argument does not lift to a dual power basis at higher depth.

## 4. Relation to the original pair and limits

At a=1 the weight and first test are exactly the prior a739738b §2–3. In the actual R47 kernel K_{d,p} (d=137,219), the full unweighted sum on nonzero q-torsion is zero and W_d/c=sum j(u)K_{d,p}(C_u). To apply the centered module, replace K by K−K(O) (q²=1 in F_p, and sum over nonzero torsion is zero). This changes neither its first test nor the W_d/c pairing, since sum w=0 and w(0)=0. Thus the theorem genuinely extends the label operator of that original test; it has not changed the old marks or norm phase. There is no asserted lift of K or of the p-adic Selmer coefficient to depth a here. Even when the full dual is available at a=1, a nonzero higher test cannot replace ell TK. At a≥2, arbitrary polynomial tests cannot even reconstruct the whole finite-depth label quotient. The new exact Smith loss rules out obtaining that full quotient by merely iterating the existing integral convolution operator. A different arithmetic operation would require a new original comparison.

The cross-prime nonzero of the specific original W_d, or the full excluded-progression C_q of 93e06dda R5, is still missing; no new successful study prime or whole-Sha conclusion follows. No external unproved result or Lean/GRH claim is invoked.
