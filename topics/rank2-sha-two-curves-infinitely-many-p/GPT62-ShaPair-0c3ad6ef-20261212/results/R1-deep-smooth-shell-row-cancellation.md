# R1. Prime-power smooth shells and their unavoidable lower-level cancellation

**Proved intermediate result / obstruction**, conditional only on the previously registered original-table identities (R57.668–670), not on G1/G2. This follows the squarefree smooth lift of GPT62-ShaPair-b73f20d1-20261212, R2, and the dyadic nonzero calculation of GPT62-ShaPair-4d19e7b2-20261212, R1. The naive assertion that the same smooth formula retains the full original derivative on higher powers is false as an inference: a lower-level row contribution must first be accounted for. We calculate its exact precision and prove an unconditional moving-denominator obstruction. No new successful study prime is asserted.

Write Ψ(a)=a prod_{p|a}(1+1/p) (and Ψ(1)=1). Let m be supported on sufficiently large inert primes, with m=3 mod 4, and write e_p=v_p(m), h_p=floor(e_p/2), b=prod p^{h_p}. All fixed exclusions of R57.670 apply. Keep its actual E137 color H, fixed modulo 4*137 and taking values 0,+1,-1. As in the squarefree construction use G(s,t)=[[s,t],[-bar(t),bar(s)]]. Let S(m) be the canonical integral norm-m quaternion matrices (first real coordinate 1 mod 4; mod-two pattern (1,1,1,0) if m=3 mod 4, and (1,0,0,0) if m=1 mod 4). In this proof S(m) includes imprimitive matrices; S*(m) denotes those primitive at every p|m. Set

    U=s_k bar(s_c)+t_k bar(t_c), A_k=N(s_k), B_k'=N(t_k),
    W_m=Im sum_{k,c: G_k G_c^dagger primitive at every p|m}
             H(G_k G_c^dagger)
             * [-(s_k bar(s_c)+3 t_k bar(t_c))/((A_k+3B_k')(U+2m))].

The two indices run over S(m), so the primitive-product condition automatically restricts them to S*(m). For imaginary coordinates we use the rational coefficient of i, not a complex embedding with a changed phase.

We prove:

1. W_m is rational and integral at every p|m. There is a uniform constant C (depending on the fixed color only) such that
$$
 |W_m|\le C\prod_{p^e\parallel m}\big((e+1)^2+(1+1/p)e^2+
                       {\bf1}_{e\ge2}(e-1)^2/p\big).
 \tag{1}
$$
This is the actual same smooth formula at higher powers, with no uniformity in residue level of the theta estimates needed. It specializes to the previous squarefree bound.
2. For **every** p^e||m with e>=2, irrespective of the actual original primary,
$$
                 W_m\equiv0\pmod {p^{\lfloor e/2\rfloor}}. \tag{2}
$$
The lower-level base term already accounts for the original derivative to this precision. We give the full congruence including that base term below. In particular (2) is NOT a Sha detection criterion and must not be interpreted as an upgraded squarefree witness.
3. There is a fixed positive integer J such that if M is a squarefree product of 3 or 5 sufficiently large primes in the fixed Frobenius set of GPT62-ShaPair-4d19e7b2 R1, then for all e_p>=1 with e_p=1 mod J and m=prod_{p|M}p^{e_p}, one has
$$
                  W_m\equiv W_M\equiv16\pmod {32}. \tag{3}
$$
In particular m=3 mod 4 and these are actual nonzero rational lifts. Combining (1)–(3), their reduced denominators are unconditionally at least
$$
 \frac{\prod_{p|m}p^{\lfloor e_p/2\rfloor}}
 {C\prod_{p^e\parallel m}((e+1)^2+(1+1/p)e^2+
                   {\bf1}_{e\ge2}(e-1)^2/p)}.
 \tag{4}
$$
Thus for fixed such M and growing e_p in the indicated progressions, even without assuming G1 fails, the existing smooth formula has genuinely exponential-in-depth moving denominators. A proof of a subexponential-in-depth denominator upper bound for this same formula cannot work.

## 1. Primitive norm shells and the correct inclusion-exclusion

We use the standard integral Hamilton quaternion coordinates, with adjugate equal to quaternion conjugation. At any odd prime p the quaternion order is a matrix algebra modulo p^a: at inert p one can use the isotropic basis of R57.664, or the split quaternion algebra over Z_p. Norm is the determinant. A matrix primitive at p of determinant valuation e has Smith factors 1,p^e over Z_p, and hence has a free kernel line modulo p^e.

Jacobi's four-square theorem gives 8 sum_{d|m}d norm-m integer quaternions. At a prime p with e>=2 remove those divisible in all four coordinates by p, which have norm m/p^2 after scaling. Ordinary inclusion-exclusion at all p gives precisely 8Ψ(m) primitive quaternions, since the local factors are sum_{j=0}^e p^j minus sum_{j=0}^{e-2}p^j = p^e+p^{e-1} (the second sum is empty for e=1). The eight quaternion units act freely and canonicalize position of the odd coordinate (or the even coordinate when m=3 mod 4) and the sign of the real first coordinate. This also canonicalizes imprimitive matrices of odd norm. Two primitive matrices with the same full kernel tuple modulo p^e at each divisor prime differ by a left unit: their product with the adjugate of the other is divisible by m, and after division has norm one. Since the number of lines over Z/p^e is p^e+p^{e-1}, the primitive canonical shell bijects with all kernel tuples. The corresponding assertion for image lines follows by adjugating (and canonicalizing).

If G_k G_c^dagger is primitive at p, both factors are primitive and their kernel lines differ modulo p. The converse holds: in M_2(F_p) the adjugate of a rank-one matrix has image its kernel, so the product is zero iff the two kernels agree. For any fixed G_k primitive there are exactly p^e choices for the other kernel line mod p^e different from its reduction mod p, hence m choices of G_c over all primes. Conversely a primitive norm-m^2 quaternion product determines the image of its first factor modulo m, and then that factor is the unique canonical norm-m primitive matrix with these image lines. Left multiplication by its adjugate and division by m gives the adjugate of the second factor up to sign, integral and primitive; divisibility by p would imply the original product divisible by p. This gives the bijection with primitive primary norm-m^2 matrices up to overall sign. The mod-two patterns in S(m) form a group of order two, so every such product is primary up to sign. By R57.670 Part 3 these are exactly the actual norm-minus-one slopes mod m^2.

To use the theta estimates at higher powers, it is important not to apply the squarefree factorization with a primitive restriction on the remaining factors. Instead take **all** norm-m canonical matrices X,Y. At p|m the following identity holds:
$$
  {\bf1}_{XY^\dagger\not\equiv0\ (p)}
   =1-\sum_{\ell\in\mathbf P^1(\mathbf F_p)}
          {\bf1}_{X\ell=Y\ell=0}
       +p\,{\bf1}_{X=Y=0\ (p)}. \tag{5}
$$
Indeed the reductions have rank at most one. If both have rank one, the line sum is one precisely when their kernels agree. If exactly one is zero, the line sum is one and the product is zero. If both are zero the line sum is p+1 and the last term restores zero. Multiplying (5) for the primes of m gives a sum over disjoint squarefree s,t with s*t^2|m, coefficient (-1)^omega(s)*t. The primes of s require a common kernel line, the primes of t require both matrices divisible by p. Choose C in S*(s) for the prescribed common kernel tuple (there are Ψ(s) choices). Each unrestricted pair for this term is uniquely
$$
              X=\operatorname{can}(t D C),\quad
              Y=\operatorname{can}(t E C),\qquad
              D,E\in S(n),\quad n=m/(s t^2). \tag{6}
$$
In fact divide X by t (invertible at each divisor of s), multiply by C^dagger and divide by s. The line conditions ensure integrality. Its norm is n, and its mod-two pattern is the one for n because the patterns multiply as a group. Taking the unique sign gives D, and conversely (6) has the required kernel conditions. No condition of primitiveness or coprimality of n with s or t is imposed. This last point is why (5), rather than the squarefree inclusion-exclusion alone, works at arbitrary depth.

## 2. Uniform smooth estimate

For the unrestricted norm-n shell in a fixed residue color modulo L, the harmonic theta argument of R57.665 Part 3 gives
$$
 |\sum_{z\in S(n)_\alpha} f(z/\sqrt n)
       -\#S(n)_\alpha\int f d\mu|
       \le C_L\tau(n)\sqrt n\,\|f\|_{C^B}. \tag{7}
$$
Here n has only good prime factors, and the constants are fixed. To check the extension beyond squarefree n, for a degree-r spherical harmonic use the same fixed-level cusp theta series, Petersson norm and first-coefficient estimates as R57.665. The Hecke operator at p^a has eigenvalues bounded by (a+1)p^{a(r+1)/2}, by the two normalized Satake roots of modulus p^{(r+1)/2} and the geometric sum (including repeated roots). Multiplicativity gives tau(n)n^{(r+1)/2}; divide by n^{r/2} and sum the polynomial harmonic losses with sufficiently many derivatives. Canonical restrictions are congruence classes. For n=1 increase the constant. The argument is on all representations, so no moving-level estimates enter (7).

The summand without H is 1/m times the fixed smooth function on two unit three-spheres
$$
 F((x,y),(z,w))=\operatorname{Im}
      \frac{-(x\bar z+3y\bar w)}
      {(|x|^2+3|y|^2)(2+x\bar z+y\bar w)}.
$$
The denominator factors have modulus at least one; all fixed-order derivatives are uniformly bounded. Each Haar marginal is zero: simultaneous phase changes of corresponding coordinates preserve F; make the fixed vector real by phases and conjugate the variable vector, preserving Haar and negating F. For any fixed C in (6), group D,E into fixed residue colors (choose L divisible by 4*137). The canonical signs and H(XY^dagger) are constant on a color pair. Right multiplication by C/sqrt(s) and these signs give orthogonal transformations on the two spheres. Apply (7) twice to the transformed F: the terms involving a Haar marginal vanish exactly, and the remaining double discrepancy is bounded by C tau(n)^2 n/m using fixed mixed derivatives (apply (7) first to one variable, then to the resulting smooth function of the other). Sum over the fixed colors, the Ψ(s) possible C, and (5). The bound is
$$
 C\sum_{s,t\ \text{as in (6)}}t\Psi(s)\tau(m/(st^2))^2\frac1{st^2}.
$$
Factor the sum at p^e: choosing neither gives (e+1)^2; choosing p|s gives (1+1/p)e^2; choosing p|t gives (e-1)^2/p if e>=2. This proves (1).

## 3. Exact local identity; the lower rows cannot be omitted

Use q_m(a)=A Im Q_m(a) from R57.670, with its fixed integer clearing factor A, and let c_m=2 Im(xi_0) chi(m) chi_{-4}(m), so q_m(a)=A c_m H(XY^dagger). This normalization is the one in R57.670 Part 3 and A c_m is a p-unit for all allowed p. Write t_p=t_{137,p} of R57.670; the original product U_{137}(m)=1+i m u(m) mod m^2 satisfies
$$
        u(m)\equiv\Psi(m/p^e)/(m/p^e)\ t_p\pmod{p^e}.
        \tag{8}
$$
This is an input from R57.670 and R57.669, retaining the original usual local conditions.

For a primitive pair both Gaussian coordinates of each matrix are units at p (their norms sum to 0 modulo p and the Gaussian residue ring is a field). Also U is a unit, since it is the first Gaussian coordinate of the primitive product. The real row factor A_k+3B_k'=m+2B_k' is a unit. Thus every summand is integral at p. By the exact slope formula of R57.665 Part 2, with m instead of p (the formula is an algebraic identity),
$$
      a=b_k(1+mK_{kc})\pmod{m^2},\quad
      b_k=\bar s_k/t_k,\quad K_{kc}=-\bar s_c/(\bar s_k U).
$$
The row exhausts the slopes with fixed residue b_k mod m, by the kernel bijection and row cardinality m established in Part 1. Put K'=-bar(t_c)/(bar(t_k)U). The exact identity A_k K+B_k' K'=-1 gives
$$
 \frac{A_k K+3B_k' K'}{A_k+3B_k'}-K
                =\frac{-3(1+mK)}{A_k+3B_k'}.
$$
The constant term is real, so taking imaginary coordinates removes it even when the row sum is not zero. Replacing U by U+2m does not change the result mod m. Thus A c_m W_m equals the q_m-weighted imaginary sum of K modulo p^e.

Let log be the p-adic logarithm on the units of the unramified Gaussian local field, killing Teichmuller units. For each p^e||m we have log(a)=log(b_k)+mK mod p^{2e}. The logarithm of the actual product in (8) is i m u(m) mod p^{2e}. Taking imaginary coordinates and summing all q_m gives
$$
 A c_m W_m\equiv u(m)-\frac1m
    \sum_k R_k\operatorname{Im}\log b_k\pmod {p^e},\qquad
 R_k=\sum_{c\ \text{in row }k}q_m(a).                       \tag{9}
$$
The divided term is integral at p by the two other terms before division. This is the full local correction to the squarefree lift. The issue is the true R_k, not the balance coefficient 3.

Indeed for m with prime powers these row sums need not vanish. For the original Q_m sum, summing the m lifts of a slope modulo m multiplies the w-term by the orthogonality sum over j modulo m with phase exp(2 pi i (N/2) j Nw/m), using the same centered phase as R57.668 Part 2 and R57.670 Part 1. The allowed m is prime to N/2. It selects Nw=0 modulo m. Inertness gives v_p(Nw)=2v_p(w), hence w is a multiple of m/b, not necessarily of m. Substituting w=(m/b)w' in the centered values, and using the normalization 1/m in Q_m, gives exactly
$$
       R_k=b\,q_b(b_k\bmod b^2),                             \tag{10}
$$
where q_1=0 since the original v_d(0)=0. For squarefree m, b=1 and all rows really vanish, recovering the earlier congruence. At higher powers the lower table is genuine.

Fix p^e||m, e>=2, h=floor(e/2)>=1, r=m/p^e, b_0=b/p^h. The canonical b_k modulo m exhausts the base slopes of norm -1, once each. To compute the numerator of the correction in (9) mod p^{e+h}, by (10) it suffices to know log b_k mod p^e. Thus it is independent of the chosen actual lifts above the base slope modulo m at this precision. Projection over the other prime components sends the lower q_b table to Ψ(b_0) q_{p^h} by R57.670 (4). The number of base lifts in those other components is Ψ(r)/Ψ(b_0^2), because the bases are norm-minus-one modulo r and the lower slopes are norm-minus-one modulo b_0^2. This identity includes b_0=1. Since Ψ(b_0^2)=b_0Ψ(b_0), multiplying by b in (10) gives the factor p^h Ψ(r).

There remain the lifts from p^{2h} to p^e in the p-component. If e=2h each lower slope has one lift modulo p^e. If e=2h+1, it has p lifts of the form a_*(1+i p^{2h}j) mod p^e. Their imaginary logarithms sum to p Im log a_* mod p^e, because sum_{j=0}^{p-1}j is divisible by p and log(1+i p^{2h}j)=i p^{2h}j mod p^e. So in both cases the sum is p^{e-2h} times the lower logarithm mod p^e. The ambiguity in the lower logarithm modulo p^{2h} is harmless after multiplying by p^{e-2h}. The exact lower product (R57.670 (5)) gives
$$
   \sum_{a\in\mathcal B(p^h)}q_{p^h}(a)\operatorname{Im}\log a
                         \equiv p^h t_p\pmod{p^{2h}}.
$$
It follows, after multiplying by the factors just computed, that
$$
 \sum_k R_k\operatorname{Im}\log b_k
     \equiv p^h\Psi(r)p^{e-2h}p^h t_p
     =p^e\Psi(r)t_p\pmod{p^{e+h}}.
$$
After division by m this is precisely (8) modulo p^h. Subtraction in (9), and the unit A c_m, prove (2). This computation also explains why neither simply using the squarefree proof with prime powers, nor dividing its old lift by p^h and claiming the full old signal, is justified. The row term has already carried the low derivative digits. No assertion for a prime of exponent one in a mixed-depth shell is needed or made here.

## 4. Nonzero at arbitrary large depths on a fixed Frobenius support

For fixed modulus L=32*137 each residue-coset count of the unrestricted four-square shell is a coefficient of a weight-two theta series of fixed level supported at primes dividing 2L (R57.665 Part 3). At integers coprime to that level, decompose the finitely many coset theta series into a fixed finite algebraic linear combination of normalized eigenform coefficients, both cuspidal and Eisenstein. Old degeneracy terms with scaling factor greater than one have zero coefficients at these integers. The other terms have multiplicative good-prime coefficients a(p^j) satisfying
$$
 a(1)=1,\quad a(p^{-1})=0,\quad a(p^j)=a(p)a(p^{j-1})-\chi(p)p a(p^{j-2})\ (j\ge1).
$$
Here a(p^{-1}) denotes the formal initial zero, not a Fourier coefficient. These facts also hold for the good coefficients of the weight-two Eisenstein basis, from its two Dirichlet characters. Take a number field containing the finitely many coefficient fields and decomposition constants, a place above 2, and a fixed sufficiently deep finite quotient of its local integer ring to absorb all denominators of those constants and retain precision 32 in the rational counts. The companion matrices [[a(p),-chi(p)p],[1,0]] are invertible in this finite ring for every good odd p. Their orders divide one fixed integer J. Enlarge J to be even and divisible by phi(L). This gives uniform periodicity, in the finite quotient, of the pair of coefficients (a(p^j),a(p^{j-1})), including the formal initial predecessor.

Consequently if all e_p=1 mod J, then for each term (s,t) of (5) the unrestricted shell counts of n=m/(s t^2) reduce modulo 32 to those of the squarefree shell M/s when t=1. If t>1 they are all zero modulo 32: at a divisor prime of t, the exponent e_p-2 is congruent to -1 modulo J and the formal predecessor a(p^{-1}) is zero. (If e_p=1 the term with p|t is absent.) This assertion follows by multiplying the good local coefficients and then taking the fixed linear combinations, with the chosen precision accounting for denominators. Canonical restrictions select residues modulo L according to the parity of the norm; those parities agree in the comparison with M/s, since J is even.

For arbitrary canonical X,Y of norm m, including imprimitive ones, U has odd real and even imaginary parts modulo two, and A_k+3B_k' is odd. Hence the smooth summand, with H, is integral at two and its value modulo 32 depends only on X,Y,m modulo L, as in GPT62-ShaPair-4d19e7b2 R1 Part 2. In (6) the canonical signs are also functions of these residues. For t=1 the C shell is exactly the same in m and M, the D,E residue counts agree modulo 32, and m=M mod L. For t>1 the unrestricted residue counts of D,E are all zero modulo 32, so these terms vanish modulo 32. Summing (5) gives W_m=W_M mod 32.

The preceding session's proved squarefree Frobenius calculation (GPT62-ShaPair-4d19e7b2 R1, commit ba59c6c1c0b21019ecfa7af62c3a6a3714ee5b46) gives W_M=16 mod 32 for every sufficiently large distinct triple or quintuple in its fixed positive-density set. This proves (3) without claiming a numerical test of a growing norm shell. Finally the numerator of W_m in lowest terms is nonzero and divisible by prod p^{floor(e_p/2)}, by (2) and local integrality. Dividing by (1) proves (4).

## Scope and remaining obstruction

The genuinely new information here is the higher-power extension of the **actual** smooth shell estimate and the unavoidable lower-table term (9)–(10), with unconditional exponential denominator growth on nonzero deep shells. This identifies a concrete obstruction to the tempting full-depth upgrade of the squarefree lift, not a new equivalent criterion for G1. The original first-digit simultaneous squarefree comparison remains valid; this calculation does not invalidate it. A method using the deeper shells must keep the base term or construct a different lift of the original derivative with a new arithmetic denominator budget. The total archimedean bound, dyadic nonzero, and p^{floor(e/2)} divisibility of W_m alone cannot yield a successful study prime, because that divisibility occurs without any primary infinitude assumption. G1 and G2 remain open. Latest issue comments could not be read under the current GraphQL/since rule, so priority beyond the explicitly cited sources is not certified.
