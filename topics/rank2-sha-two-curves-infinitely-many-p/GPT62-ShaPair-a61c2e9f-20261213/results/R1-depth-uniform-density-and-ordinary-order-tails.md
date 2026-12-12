# R1 — Depth-uniform optimal-coefficient density and the actual ordinary order tail

2026-12-13. Proved intermediate result from the registered R3/R4/R5/R7 inputs; the original infinitude and whole-Sha goals remain open. Unlike the preceding Bernoulli-germ route, this returns directly to the original absolute modular-symbol class C_q. No auxiliary replacement of C_q, and no uniformity in a growing governing field is assumed.

## 1. Statements

Let Q be the good auxiliary primes q ≡ 3 mod 4, n_q=(q−1)/2, and h_q=ord(C_q) for the original absolute class of [93e06dda R5](../../Astra-ShaPair-93e06dda-20261205/results/R5-all-odd-study-primes-and-optimal-original-classes.md). The zero class has order one. Fix the finite exception set S_0 required in R3/R5/R7. Use only good ordinary study primes p outside S_0. Define h_q^ord to be the part of h_q supported on these primes, and let P be the set of such p for which at least one of the two original usual primary groups is finite.

For each p in P choose one such color d (one may minimize the length). Write its actual ordinary usual ground Selmer dual as Z_p² ⊕ X_tors, A_p=length(X_tors), t_p=dim Sel_p(E_d/Q). Let U_p,W_p be the two intrinsic two-dimensional subspaces of Sel_p in [93e06dda R3 §2](../../Astra-ShaPair-93e06dda-20261205/results/R3-optimal-original-augmentation-coefficients-at-a-fixed-ordinary-prime.md), and c_p=dim(U_p∩W_p). Set
$$
\gamma_p=p^{-(t_p-1)(t_p-2)/2}(1-p^{-1})
\prod_{i=1}^{2-c_p}(1-p^{-i})>0.
$$

**A.** For any finite nonempty P_0⊂P and any integers j_p>A_p, on the entire simultaneous inert auxiliary progression v_p(n_q)=j_p (p∈P_0), the relative density of auxiliaries realizing the optimal valuation A_p in the chosen original quadratic sign component at every p is at least product γ_p. More precisely a Chebotarev subevent of that density realizes all the optimal valuations. The lower bound is independent of the depths j_p; no splitting at the old places, even in degree p, is imposed. The density of this subevent relative to all Q is product γ_p p^{-j_p}.

**B.** For any r-element subset P_0⊂P with r≥1, the lower density in Q of h_q^ord≥Y is
$$
\underline{\operatorname{dens}}_{\mathcal Q}(h_q^{ord}\ge Y)
 \gg_{P_0,(A_p),(\gamma_p)}\frac{(\log Y)^{r-1}}{Y}
 \qquad(Y\longrightarrow\infty).
$$
If P has exactly r≥1 elements, then the upper density is at most a constant depending on P times the same expression. If P is empty, h_q^ord=1 identically. Thus for a finite nonempty success set the actual ordinary order has a sharp logarithmic tail exponent r−1, not merely an upper bound on fractional moments. No claim of existence of the unconditioned tail density is needed for these two inequalities.

**C.** For 0<α<1 define M_α(X) as the mean of (h_q^ord)^α over q in Q up to X. Then for every finite P_0⊂P,
$$
\liminf_{X\to\infty}M_\alpha(X)\ge
 \prod_{p\in P_0}\left(1+
 \frac{\gamma_p p^{-A_p}(p^\alpha-1)}
 {(p-1)(1-p^{\alpha-1})}\right).                                      \tag{1}
$$
If P is finite of cardinality r, as α increases to 1 the liminf and limsup of M_α(X) are bounded above and below by positive constants times (1−α)^{-r} (for r=0 both equal 1). If P is infinite, the liminf exceeds every fixed power of (1−α)^{-1} in the sense that its ratio to that power tends to infinity. This tests arbitrarily sparse actual finite-primary sets; it does not require any divergence of the sum of their reciprocals. The order tail lower bound applies also to the full h_q, while the upper bound is asserted only for the indicated ordinary part.

## 2. Remove the splitting condition in the actual optimal coefficient construction

Fix p, d, and depth j>A_p. Use the square Selmer matrix D_R of R3 §§1–2 for the actual degree-p^j field M inside Q(ζ_q), R=Z_p[Gal(M/Q)], T=g−1. Its Fitting ideal equality with the original period-normalized theta element holds for all the inert q in question. The local ordinary condition is the formal line because the reduction group stays prime to p over every unramified p-power local extension; the listed bad places and q have acyclic residual cohomology. These are precisely R3 §§1–2, which did not assume old splitting. The only use of degree-p splitting in R3 §3 was to compare the actual first obstruction pairing with a dual-number local condition.

Here this comparison follows from the finite-flat result of [93e06dda R7](../../Astra-ShaPair-93e06dda-20261205/results/R7-distribution-of-original-unit-classes-on-all-inert-auxiliaries.md). To make the remaining local interface explicit, put D=F_p[ε]/ε². At p the degree-p character is unramified, so the lattice action on D is an unramified unipotent twist. R7's finite-flat group over Z_p is the descended E[p]⊗D, and its ordinary connected and étale pieces are the original pieces tensored with that same D. The étale quotient has Frobenius given by the nonanomalous unit eigenvalue α_p≠1 mod p times a unipotent matrix. Frobenius minus one is invertible on it; hence its flat H¹ over Z_p vanishes (étale cohomology of this unramified module). The flat Kummer subgroup of the middle representation therefore lies in the generic H¹ image of the formal line tensored with D. The latter has dimension two: its H⁰ vanishes by the nontrivial mod-p inertia character on the connected line and dévissage in D, and its H² vanishes by local Tate duality since the étale dual twist has no Frobenius invariants. Local Euler characteristic gives H¹ dimension two. R7 already proves dimension two for the flat middle Kummer group. Thus the two middle conditions agree, also at a nonsplit old p. At every other listed place they are zero or the same unramified condition, as R7 proves. In particular the dual-number base change of the R3 complex has exactly the local conditions used in the R7 symmetric obstruction pairing, not an enlarged Selmer group.

Let B_χ be the R7 symmetric obstruction form on V=Sel_p. Suppose its radical J is a common complement to U and W. Its left kernel equals the liftable subspace by the Morgan–Smith kernel identity in R7. Therefore the residual connecting matrix D_1 of R3 has kernel J. Its image is J^⊥ by R3 §3's finite functorial Poitou–Tate argument: the dual of the middle coefficient uses ε→−ε, and the now verified formal-line middle local condition is its own orthogonal. Consequently U→J^⊥→W* is an isomorphism. This argument uses only the radical, not an unproved equality of numerical Gram matrices in arbitrary bases.

Put D_0 in the Smith form diag(p^{a_1},...,p^{a_f},0,0). In D_R=D_0+TB(T), the bottom two rows have a factor T. Taking the coefficient modulo I³ forces all other rows to choose their diagonal constants, so the quadratic determinant coefficient is p^{A_p} times the determinant of the bottom two by two block of B(0). The latter is a unit by the preceding restriction isomorphism. The group I²/I³ is Z/p^j, as proved in R3 §4; since j>A_p, the coefficient is nonzero with valuation exactly A_p. The original Fitting generator and this determinant are associates in the local group ring. Their quadratic valuations coincide. The original absolute sign comparison in R5 preserves this valuation, so v_p(h_q)≥j−A_p. This does not assert that every optimal coefficient arises from our common-complement subevent.

## 3. Uniform count on the entire progression

By R7's joint residual coordinate and commutator construction, conditional on each compatible base Frobenius, B_χ is uniform on the full space of symmetric forms on V for both colors and all prescribed distinct study primes simultaneously. The base contains the old order-p Kummer roots and the cyclotomic field specifying the exact depth j at each study prime. The translation at old nonsplit primes is inside the same symmetric form space; hence uniformity is unchanged. R7 proves this with any fixed list of prescribed exact depths and without imposing old splitting. R4 verifies the joint residual representation surjectivity despite common prime factors in the distinct division-field degrees. No bound on how large q must be for this density, or on the size of its governing field, is used below.

Count forms whose radical is a common complement. Write t=dim V, c=dim(U∩W), b=2−c. Split V=I⊕U'⊕W'⊕Z with I=U∩W, U=I⊕U', W=I⊕W'. Every complement to U is the graph of a linear map W'⊕Z→U, with p^{2(t−2)} choices. Its intersection with W is zero exactly when the projection W'→U' of that map is invertible: in a vector of the graph belonging to W, the Z component is zero and the U' component must vanish. The proportion is product_{i=1}^b(1−p^{-i}), including b=0. For each such J, forms with radical exactly J are the nonsingular symmetric forms on V/J of dimension 2, numbering p³−p² (R7's elementary count). Divide their product by p^{t(t+1)/2}, the total number of symmetric forms. Distinct J have disjoint form sets, and the result is exactly γ_p of §1. In the case t=2 this is 1−1/p as in R7; for finite nonzero primary groups it is still positive and independent of j.

These form subevents are conjugacy invariant: the radical is a common complement of the intrinsic U,W of R3, unchanged by changing the character by a scalar or by the natural cocycle identifications in R7. The residue-field character definition and its rescaling therefore do not affect the property. Chebotarev gives product γ_p conditional on the simultaneous progression. The relative prime density in Q of exact j_p≥1 is product (1/φ(p^{j_p})−1/φ(p^{j_p+1}))=product p^{-j_p}, by CRT and the fixed-modulus prime number theorem. This proves A. Only finite depths at a time are used.

## 4. The actual tail, with the two limits kept separate

For prescribed integers e_p≥1 take j_p=A_p+e_p. Part A gives a disjoint depth-vector subevent of density at least product γ_p p^{-A_p-e_p}, on which h_q^ord≥product p^{e_p}. Enumerate P_0={p_1,...,p_r}; for Y large choose e_1,...,e_{r−1}≥1 with sum_{i<r} e_i log p_i ≤ (log Y)/2, and take
$$
e_r=\left\lceil\frac{\log Y-\sum_{i<r}e_i\log p_i}{\log p_r}\right\rceil.
$$
There are ≫(log Y)^{r−1} choices, e.g. restrict each of the first r−1 exponents to a fixed positive fraction of log Y (for r=1 the empty tuple gives one choice). Each gives Y≤product p_i^{e_i}≤p_rY, and distinct tuples give disjoint exact-depth subevents. Each density is ≥(product γ_p p^{-A_p})/(p_rY). Sum over this finite list for each fixed Y, then let Y grow. This proves B's lower bound, without any effective Chebotarev claim or change of the original class.

For the upper bound assume P finite. The ordinary Fitting implication of R3/R5 implies all prime divisors of h_q^ord lie in P. Also h_q divides n_q, hence h_q^ord≤product_{p∈P}p^{v_p(n_q)}. For the latter product the depth distribution on Q is independent, with Pr(j=0)=(p−2)/(p−1) and Pr(j≥1 exact)=p^{-j}. This is initially a fixed-vector density assertion from CRT. To extend to all vectors, truncate at depth J and use that the upper density of any excluded tail is at most sum_{p∈P}1/φ(p^J)→0. Thus the upper tail density of our original order is bounded by the sum of product p^{-j_p} over vectors with sum j_p log p≥log Y. For any integer m≥0, the number of such vectors in the slab m≤sum j_p log p<m+1 is O_P((m+1)^{r−1}): choose the first r−1 coordinates in intervals of length O_P(m+1), and then the last coordinate has at most O_P(1) possibilities. Summing e^{-m} times this bound for m≥floor(log Y) proves the upper estimate. When P is empty the ordinary part is identically one. This completes B.

## 5. Near-critical moments of the true class

For any finite P_0 and integers e_p≥1, the lower density of the simultaneous events v_p(h_q)≥e_p is at least
$$\prod_{p\in P_0} \frac{\gamma_p p^{-A_p-e_p}}{1-1/p}.$$
Indeed sum A over the independent exact depths j_p≥A_p+e_p, first over finite boxes and then increase the boxes; this uses only lower densities. The same inequality holds for any subset of P_0. For m≥0, p^{αm}=1+sum_{e=1}^m(p^{αe}−p^{α(e−1)}). Multiply the identities for all p in P_0, use h_q^ord≥product_{p∈P_0}p^{v_p(h_q)}, and take liminf after first retaining finitely many nonnegative terms. Increasing the truncation and applying the joint lower densities gives (1), since the sum over e at each p is the elementary geometric series
$$\sum_{e\ge1}(p^{\alpha e}-p^{\alpha(e-1)})
\frac{\gamma_p p^{-A_p-e}}{1-1/p}
=\frac{\gamma_p p^{-A_p}(p^\alpha-1)}{(p-1)(1-p^{\alpha-1})}.$$

If P is finite, majorize (h_q^ord)^α by F(n_q) where F(p^j)=p^{αj} at p∈P and 1 at every other prime power. For completeness the normalized mean of this majorant converges to
$$\prod_{p\in P}\left(\frac{p-2}{p-1}+\frac{p^{\alpha-1}}{1-p^{\alpha-1}}\right).$$
Put g=F*μ, so g≥0 and supported on P-smooth integers. Choose 0<ε<1−α. Then sum_m g(m)/m^{1−ε}<∞ by the finite product of convergent geometric series. For m|n_q with m≤√X, Brun–Titchmarsh in the class 1+2m mod 4m bounds the normalized count by O(1/φ(m)). For m>√X the trivial count ≤X/(2m) contributes O(log X·X^{-ε/2} sum_m g(m)/m^{1−ε}) to the normalized mean. The intermediate m>Y tail at m≤√X is bounded by O(sum_{m>Y}g(m)/φ(m))→0. On the finite remaining m use CRT and the prime number theorem. This proves the displayed mean by the Euler product (the same argument as R6). For each fixed p both the lower factor in (1) and the upper factor in this mean grow as a positive constant times (1−α)^{-1} as α↑1. Taking the finite product proves C for finite P. For infinite P take any finite subset of size greater than the specified power and use (1). The constants may depend on the chosen actual primes and their actual finite primary lengths, and may be very small; α approaches 1 only after the X liminf. 

## 6. Relevance and limits

R3/R4 supplied witnesses at every fixed depth with old-place splitting; R7 supplied exact conditional density of the *unit* event. The new step is the uniform positive density of an optimal full-depth subevent on the entire inert auxiliary progression even for finite **nonzero** ordinary primary groups. The true order tail and near-critical moments consequently detect the number of finite ordinary primes without assuming a positive density or even divergent reciprocal sum of that set. This strengthens the distribution information about the same C_q, in particular the earlier R6 upper mean, without claiming a new unconditional lower bound on that number. R57.681/700 study different split-ray product order laws; R57.694 concerns common denominators of fixed rational series. Here the tail is of the original R5 absolute inert class itself.

To use this advance for G1 one still needs an independent actual tail lower bound larger than Y^{-1} times every fixed log power (or an equivalent near-critical lower bound for this same ordinary part), or a direct nonzero witness outside any prescribed finite study set. No such independent bound is proved here. The supersingular positive-valuation full-depth density is not inferred from this ordinary calculation. G2 is also open. This note uses only the indicated registered R3/R4/R5/R7 and classical prime counting; it does not import a new unreviewed external theorem, use Lean, or assert that the registered inputs have been independently re-proved in their entirety in this run.
