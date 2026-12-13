# R1 — Fixed native Bernoulli differentials: ordinary integrality and exact Cartier blocks

2026-12-14. Intermediate theorem using the previously registered original local R32 input; not a proof of G1 or G2.

## 1. Statement and precise input

Keep the original E1, t=-x/y, z=∫dx/(2y), ω=dz and D=d/dz, and the two original centered even Robert functions f_d=Σ A_{d,n}z^n, d=137,219, over the fixed old coefficient field L. No change of marking. Use the fixed series of BernoulliNative R1 (85fc93d00d3bb2cdf7e13ab6965b222cabb84bd9):
$$V_{j,d}(t)=\sum_{n\ge2}A_{d,n}(B_n/n)^j z(t)^n.$$
At an eligible ordinary p, its exact integral Euler modification is
$$G_{p,j,d}=(1-p^{-1}[p]^*)^j V_{j,d}.$$
The registered proof constructs this integral centered series via the genuine smoothed Bernoulli measure acting on the centered original R32 inverse (BernoulliNative R1 §§2–3). The local input gives j≤2 unconditionally, and j≤4 when the original usual Q-primary Sha is infinite on that row. Both V and G begin in degree 2. Exclude the fixed finite exceptions of those inputs and any primes ramified in L. We use the old source as an input, not a fresh independent proof of all the arithmetic comparison.

**Theorem.** For each eligible j,d:
* The fixed differential η_{j,d}=dV_{j,d} is integral in the actual native parameter t at p; all D^s V_{j,d}, s≥1, are likewise integral. Thus the ordinary contribution N/4+o(N) to the common denominators of the undifferentiated V's disappears completely for their differentiated series (outside fixed exceptions).
* There is an explicit k-linear normalized Cartier operator C on native formal differentials over the residue field k such that
$$(C-1)^j\bar\eta_{j,d}=0,\qquad (C-1)^{j-1}\bar\eta_{j,d}\ne0$$
at all sufficiently large eligible p. Here C is a left inverse of the p-dilation on the *coefficient* of the invariant differential, not of the zero pullback on actual differentials.
* More precisely, simultaneously for both rows and all 1≤j≤r (r=2, or r=4 under simultaneous original infinitude), the span of their C-orbits is a direct sum of two unipotent Jordan blocks of each size 1,…,r. Its dimension is r(r+1), i.e. 6 or 20. The chains are independent modulo every sufficiently large eligible p, not merely in characteristic zero. This is a comparison of actual fixed native differential series at each p, not a transfer between different primes or an arbitrary vector in a local quotient.

## 2. Integral derivatives and exact Frobenius sum

Write P=[p]^* on functions. In characteristic zero the exact invariant differential identity [p]^*ω=pω gives DP=pPD. The same holds iteratively with p^a in place of p. The actual BernoulliNative R1 (8) is the coefficientwise convergent equality
$$V_{j,d}=\sum_{a\ge0}\binom{a+j-1}{j-1}p^{-a}P^aG_{p,j,d}.$$
Consequently, in the completed local coefficient ring,
$$D^sV_{j,d}=\sum_{a\ge0}\binom{a+j-1}{j-1}p^{(s-1)a}P^aD^sG_{p,j,d},\qquad s\ge1.$$
There is no division by p on this right hand side. D is integral since ω has unit coefficient in dt, and G is integral. For s=1 the terms converge coefficientwise: DG is centered, and in characteristic p, [p](t) has order p; in the unramified multiplicative coordinate the coefficients of [p^a](T) at each fixed positive order tend p-adically to zero by the binomial formula. Hence so do those of any centered integral function composed with [p^a]. For s≥2 the displayed p-factor gives convergence even without centeredness. Differentiation commutes with coefficientwise convergence since every finite jet of a derivative uses only finitely many input coefficients. This proves the first assertion, and in fact D^sV ≡ D^sG mod p for s≥2.

The global linear common denominator bound from BernoulliNative R1 §4 is retained for dV and D^sV: differentiation in t and multiplication by the inverse invariant differential are integral at good places; for the finitely many bad places a fixed scaling makes the coefficient series integral, costing at most O_s(N) in log denominator. Thus at good ordinary places the previous scalar denominator budget is not merely reduced, but removed. We do not assert a bound for the complex factorial contribution.

## 3. Native Cartier operator

Use bars for reduction. Write [p](t)=v(t^p) over k, where v(0)=0 and v'(0)≠0; this follows from ordinary height 1 and the derivative identity above, or reduction of the multiplicative formal group. Define the k-linear coefficient Cartier operation on formal differentials by
$$C_0(\sum_{m\ge0}c_m t^m dt)=\sum_{n\ge1}c_{pn-1}t^{n-1}dt.$$
This is the usual Cartier coefficient selection with the inverse-Frobenius action on constants omitted; no identification of semilinear eigenvalues is used. It kills exact differentials of integral reductions and satisfies C_0(h(t^p)α)=h(t)C_0(α). The constant term of C_0(barω) in dt is nonzero: for the original E1 the coefficient of t^(p-1) in dz is (-1)^ell binom(2ell,ell), ell=(p-1)/4, by the explicit formal logarithm, and 2ell<p. Define
$$S(g\bar\omega)=g(v(t^p))\bar\omega,\qquad
C(\alpha)=\left(\frac{C_0(\alpha)}{C_0(\bar\omega)}\right)(v^{-1}(t))\bar\omega.$$
The ratio is a formal function and v^{-1} exists. Direct substitution gives CS=1. Also C(d bar G)=0, by the coefficient formula, for every integral formal G. S is not the pullback of forms by [p] in characteristic p (that pullback is zero). It is the reduction of p^{-1}[p]^* on differentials in characteristic zero.

For centered coefficient forms S raises the order of the coefficient in barω by at least p. Hence their infinite S-sums converge in the t-adic sense. Reducing the integral derivative identity gives exactly, for u_{j,d}=d bar G_{p,j,d},
$$\bar\eta_{j,d}=\sum_{a\ge0}\binom{a+j-1}{j-1}S^a u_{j,d},\quad C u_{j,d}=0. \tag{1}$$
The reduction is legitimate coefficientwise by the convergence already proved and the growing degree of the reduced terms. C is continuous for the t-adic topology, since each finite output jet requires only finitely many input coefficients. Applying C to (1) shifts the coefficient sequence a↦a+1. The forward difference of the binomial sequence binom(a+j-1,j-1) is binom(a+j-1,j-2); after j-1 differences it is identically 1, and after j differences it is zero. These are integer identities and survive reduction even in small characteristic. We obtain
$$(C-1)^{j-1}\bar\eta_{j,d}=B_{j,d}:=\sum_{a\ge0}S^a u_{j,d},\quad (1-S)B_{j,d}=u_{j,d},\quad(C-1)^j\bar\eta_{j,d}=0.\tag{2}$$
In particular the last nonzero step is exact whenever u_{j,d} is nonzero. Its first coefficient is twice the original quadratic coefficient A_{d,2}((1-p)/12)^j, a unit outside fixed exceptions (BernoulliNative R1 (3)); this already proves the single-chain assertion.

## 4. Independence of the actual simultaneous chains

The fixed characteristic-zero series dV_{j,d} are linearly independent over L: a constant-coefficient relation among them integrates to a relation among V_{j,d} and 1, impossible by BernoulliNative R1 §5. Therefore there are finitely many fixed jet rows giving a nonzero square 2r-by-2r coefficient determinant. This follows from stabilization of the kernels of the finite jet projections on a finite-dimensional vector space. Fix such rows once, say all are below order M. Outside the finitely many primes dividing the denominators or numerator norm of this determinant, the same determinant is a unit. This is not a uniform-in-r assertion; r is at most 4 here.

For every p>M+2, the low jets of dG_{p,j,d} agree with those of dV_{j,d} modulo p. Indeed differentiation of G=(1-p^{-1}P)^j V gives DG=(1-P)^j DV. After reduction the nonidentity terms contain at least one S and hence have coefficient order at least p, because DV is centered and integral. This establishes independence of all 2r actual u_{j,d} at the same p. It uses no change of chosen native rows. The B_{j,d} are then independent by (2), applying 1-S to a putative relation.

For the complete chains, suppose a nonzero k-linear combination of (C-1)^a barη_{j,d}, 0≤a<j, is zero. Let h be the largest j-a among its nonzero coefficients. Apply (C-1)^(h-1). Terms with j-a<h vanish; the others give a nonempty linear combination of the distinct B_{j,d}. For each fixed pair (j,d) only one a has j-a=h. This contradicts independence of the B's. Thus all chain vectors are independent and span a C-invariant module with exactly the stated blocks.

## 5. Range and missing step

The new ordinary integrality is a statement for fixed derived series, not for arbitrary native columns of NativeSmith R2. It is compatible with that result's sharp J log J cost for the full ambient lattice. The exact Jordan dimension uses the genuine original Euler factor; without differentiating, removing p^-a would be invalid. The extra four rows under G1 failure now give a dimension 20 actual formal Cartier module and no ordinary denominators for the differential coefficients. There is still no algebraic or differential-algebraic global bound on the Cartier module of these factorially growing fixed series that contradicts dimension 20, nor a small nonzero Padé minor with enough divisibility. In particular the classical results on p-curvature of algebraic connections cannot be applied to an arbitrary divergent formal series. No new successful research prime follows here.

G1 remains the statement for every finite S that some original d has usual-primary corank zero at a p outside S. G2 remains the same fixed curve's Sha[p]=0 away from finitely many p and finiteness at the exceptions. Both open.

Inputs: 93e06dda R32, section “The integral ideal and the full original formal germ”; GPT62-ShaPair-BernoulliNative-20261214-a61e/results/R1-fixed-bernoulli-native-series-and-linear-denominators.md, (1),(3),(7),(8), §5; JetWeight R1 explicit log. The new differential and Cartier arguments above are independent of any new external nonvanishing theorem. Prior source assumptions and full upstream arithmetic verification remain as recorded in their HANDOFFs.