# R1. A balanced linear lift of the original inert rows with one singular locus and subexponential inert denominators

**Proved intermediate result; neither G1 nor G2.** Use the registered exact tables and discrepancy estimate of Astra-ShaPair-053b0974-20261205, R57.664–665 (results/R57-664.md, R57-665.md). Keep the original weights on the entire pair set, not a substitute angular coefficient.

For a sufficiently large inert study prime p take the same primary norm-p matrices B_k=G(s_k,t_k), and fixed integer color functions H_d(k,c) of R665, d=137,219. Put
$$a_k=N(s_k),\quad b_k=N(t_k),\quad a_k+b_k=p,\quad U_{kc}=s_k\bar s_c+t_k\bar t_c.$$
The diagonal weight is zero. Define
$$Y_{d,p}=\operatorname{Im}\sum_{k\ne c}H_d(k,c)
 \frac{-(s_k\bar s_c+3t_k\bar t_c)}{(a_k+3b_k)U_{kc}}.\tag{1}$$
Let B>=1 be a fixed derivative order for R665 (5) at the common congruence level, and put delta=1/(2B+2). For every epsilon>0,
$$Y_{d,p}\in\mathbf Z_{(p)},\qquad
Y_{d,p}\equiv Z_{d,p}\pmod p,\qquad
|Y_{d,p}|\ll_\epsilon p^{1-\delta+\epsilon}.\tag{2}$$
Here Z is the literal rational lift of R665 (1), not the Hecke lift of R662. On a fixed positive-density Chebotarev set of inert primes, v_2(Y_137,p)=4. The common denominator of the row factors a_k+3b_k has log o(p), the inert-prime part of the denominator of (1) has log o(p), and the total denominator has log o(p^2). These are bounds on the new actual lift, valid as p tends to infinity and common to both rows.

## 1. Exact row comparison

Let S_s(k), S_t(k) be the Gaussian row sums with the actual H weights and respective kernels
$$-\frac{\bar s_c}{\bar s_k U_{kc}},\qquad
-\frac{\bar t_c}{\bar t_k U_{kc}}.$$
Both coordinates of B_k are nonzero and prime to p, and U_{kc} is a p-unit off the diagonal by R664–665. Multiplying the two kernels by a_k,b_k and adding gives -1. The exact zero row sum in R665 therefore gives a_k S_s+b_k S_t=0. The new row is
$$\frac{a_kS_s+3b_kS_t}{a_k+3b_k}
 =\frac{-2a_k}{a_k+3b_k} S_s.\tag{3}$$
The multiplier is a p-unit congruent to 1 since b_k=-a_k mod p. Taking the imaginary coordinate in the integral basis 1,i preserves this congruence. This gives the first two parts of (2), and R665 (2) gives the same sufficient test for the original usual primary. The row denominator lies between p and 3p. There is no longer division by an individual coordinate s_k or t_k.

## 2. Two Haar cancellations, not requiring column balance

Normalize X=(x,y)=(s_k,t_k)/sqrt(p), W=(z,w)=(s_c,t_c)/sqrt(p). The complex kernel in (1) equals 1/p times
$$L(X,W)=-\frac{x\bar z+3y\bar w}{(|x|^2+3|y|^2)(x\bar z+y\bar w)}.$$
Write v=|x bar z+y bar w|. The first denominator is at least one. Let F_eta be Im L multiplied by a smooth real cutoff chi(v^2/eta^2), zero for v<=eta, one for v>=2eta, extended by zero, with 0<eta<1/4. For normalized Haar probability mu on the unit three-sphere,
$$\int F_\eta(X,W)d\mu(W)=0\quad(\text{every }X),\qquad
\int F_\eta(X,W)d\mu(X)=0\quad(\text{every }W).\tag{4}$$
Indeed simultaneous coordinatewise unit-phase rotations of X and W leave L and v invariant. Rotate whichever variable is fixed to make both its coordinates real, allowing an arbitrary phase on a zero coordinate. Conjugation of the other variable preserves Haar and cutoff and negates the imaginary part. This proves (4), without any assertion that the column sums of H vanish. Reality of the fixed integer H weights is essential.

Use finitely many common residue colors alpha, including all primary sign/parity requirements. Write nu_alpha for the empirical counting measure in color alpha minus n_alpha mu. By R665 (5),
$$|\nu_\alpha(f)|\ll \sqrt p\,\|f\|_{C^B}.$$
For each color pair the two marginals (4) kill every Haar-containing term in the product measures. Apply the discrepancy twice: the first estimate also bounds derivatives through B in the other variable, and the second estimate then costs another sqrt(p). After the outer 1/p, the bound for the smoothed weighted sum is O(||F_eta||_{C^{B,B}}). The finite sum over color pairs costs a fixed constant. A derivative of total order j of the smooth cutoff reciprocal chi(|u|^2/eta^2)/u on the bounded u-plane is O_j(eta^{-j-1}), by rescaling on the transition and differentiating 1/u outside it. Composition with the smooth inner product and multiplication by the smooth remaining factors give
$$\|F_\eta\|_{C^{B,B}}\ll \eta^{-(2B+1)}.\tag{5}$$
Thus even for a fixed cutoff the complete smooth contribution is O(1), rather than O(sqrt(p)). The two marginal cancellations themselves hold for any bounded real fixed color matrix, while exact row balance is needed for (3).

## 3. Absolute control of the remaining singular locus

For k ne c the primitive quaternion B_k B_c^dagger has norm p^2 and Gaussian coordinates U_{kc},V_{kc}, with
$$N(U_{kc})+N(V_{kc})=p^2.$$
Both are nonzero by primitivity and inertness. The bounded multiplicity of this product is the exact ordered pair parametrization of R664 (7). For v asymp h, h>=1/p, the pair count is O_epsilon(p^{2+epsilon} h^2): there are O(p^2 h^2) possibilities for U in the disk, and at most r_2(p^2-N(U))=O_epsilon(p^epsilon) choices for V by the divisor bound (renaming epsilon). The sign choice only costs a constant. Since |L|<=C/v, the discarded absolute contribution on this block is O_epsilon(p^{1+epsilon}h) after division by p. The geometric sum for h<=2eta is O_epsilon(p^{1+epsilon}eta), also valid when no pairs occur. Unlike R665's original kernel, there is no second small-coordinate locus and no eta^(1/2) loss. Therefore
$$|Y_{d,p}|\ll_\epsilon p^{1+\epsilon}\eta+\eta^{-(2B+1)}.$$
Taking eta=p^{-1/(2B+2)} proves (2). For comparison the direct one-variable discrepancy and two singularities in the R665 argument at derivative order B give bounds O(sqrt(p) eta^{-(B+2)})+O_epsilon(p^{1+epsilon}eta^{1/2}), whose balanced saving is 1/(4B+10). This is an improved estimate on a different, exactly congruent lift, not a bound on the old Z itself.

## 4. A positive-density set where the new lift is nonzero

The primary conventions give a_k=2 mod 4 and b_k odd; a_k+3b_k is odd, and U_{kc} is a Gaussian 2-unit by R665 Part 2. Formula (1) is integral at two. Its value modulo 32 for the 137 row is a fixed quadratic expression in counts of norm-p matrices in residue classes modulo 32*137, with no changing dyadic precision. The diagonal convention is included in the fixed color matrix.

At p=3 use the four pairs and the H matrix of R665 Part 5. Every row has a_k=2,b_k=1. The old Gaussian sum is (12-4i)/5, so (3) gives (-48+16i)/25; the imaginary part is 16 mod 32. This only evaluates the fixed finite expression at 3; it does not use the large-study-prime comparison at that prime.

The Frobenian proof of R665 Part 5 applies at precision 32: the counts are prime coefficients of fixed lattice-coset weight-two theta series. Decompose into Eisenstein and cusp eigenforms over one fixed number field. Cusp coefficients are traces of their 2-adic representations (Deligne, Formes modulaires et representations l-adiques, Seminaire Bourbaki 355, 1969); Eisenstein coefficients are combinations of Dirichlet values and p times such values. Reduce stable lattices to fixed precision sufficient for all finite basis-change denominators. All finite representations are unramified at 3 since the level has prime factors only 2,137. Include the cyclotomic character modulo four. Chebotarev applied to the joint conjugacy class of Frobenius at 3 gives a positive-density set of inert p with the same count vector modulo 32. Hence v_2(Y_137,p)=4 there. If G1 fails, the reduced numerator of this nonzero rational number is a nonzero multiple of p at all sufficiently large such primes, by (2) and R665. Its reduced denominator is consequently >>_epsilon p^{delta-epsilon}.

## 5. A uniform finite-sieve denominator estimate

Put D_row(p)=lcm_k(a_k+3b_k). Fix a real L0>1. Primes q<=p/L0 cost at most
$$\vartheta(p/L0)+\sum_{j\ge2}\vartheta((3p)^{1/j})
=O(p/L0+\sqrt p\log p) \tag{6}$$
since each row denominator is <=3p, and terms with argument <2 vanish. For q>p/L0 and large p only exponent one is possible. A necessary condition is a_k+3b_k=mq for some integer 1<=m<=3L0. Then b_k=(mq-p)/2 is a sum of two squares.

For each fixed m choose a finite set R of inert primes r>=7 not dividing m. For all sufficiently large p and q>p/L0, p and q are units at every r in R. The sum-of-two-squares condition excludes valuation exactly one of mq-p at r. Among the r(r-1) unit classes of q modulo r^2, exactly r-1 are forbidden. CRT and the prime number theorem in the fixed modulus product of r^2 give a limsup bound for the number of candidate primes q<=3p, divided by p/log p, of
$$3\prod_{r\in R}(1-1/r).$$
The residue classes depend on p, but there are only finitely many choices for this fixed modulus, hence the PNT error is uniform. The reciprocal sum over inert primes diverges by the PNT in the progression 3 mod 4. Let R grow after taking the limsup; the bound tends to zero. There are only finitely many m for fixed L0. Thus the large-prime cost is o_L0(p). Taking limsup in (6) divided by p, and then L0 to infinity, proves log D_row=o(p).

Now let D_U,inert(p) be the product of q^{max_{k ne c} v_q(U_{kc})} over inert rational q, with v_q the largest power of q dividing both Gaussian coordinates. This exponent, not twice it, clears 1/U at an inert prime. Since q^h|U implies q^h<=p, the small q<=p/L0 cost O(p/L0+sqrt(p)log p). For q>p/L0 write U=qC and m=N(C) with 1<=m<=L0^2; exponent one is the only possibility. Necessarily
$$p^2-mq^2=N(V_{kc})\quad\text{is a sum of two squares}.\tag{7}$$
For fixed positive m, the inert primes r not dividing 2m for which m is a nonzero square mod r have divergent reciprocal sum: if m is a square this is immediate; otherwise the real quadratic character of m and the imaginary character modulo four are independent, so the condition holds on a positive proportion of reduced residue classes in a fixed modulus by quadratic reciprocity. Choose a finite set R of these primes. For large p and q>p/L0 the equation p^2-mq^2=0 mod r has exactly two distinct nonzero roots in q, each with exactly one lift to r^2 since 2mq is a unit. Thus 2(r-1) unit residue classes modulo r^2 give valuation exactly one and are forbidden by (7). CRT and the fixed-modulus PNT bound the limsup of the number of candidates q<=p divided by p/log p by the product over R of (1-2/r). Let R grow, sum over the finitely many m, and then let L0 grow after taking the limsup of the total log cost. This proves log D_U,inert=o(p). No distribution result uniform in a varying discriminant is needed.

For completeness put D_U,norm=lcm_{k ne c}N(U_{kc}), which clears all Gaussian inverses. At scale p^2 the identical finite-sieve argument proves log D_U,norm=o(p^2): q<=p^2/L0 costs O(p^2/L0+p log p); q>p^2/L0 has exponent one and N(U)=mq for fixed 1<=m<=L0, so p^2-mq=N(V) is a sum of two squares. At each inert r not dividing 2m the forbidden unit fraction is 1/r, as in the row proof. Apply the fixed-modulus PNT at scale p^2 and let the finite sieve grow, then L0 grow. The numerator in (1) is Gaussian integral before division; its rational denominator divides D_row D_U,norm, and its inert part divides the inert part of D_row times D_U,inert. Taking the imaginary coordinate adds no denominators. All bounds are common to both rows.

## 6. Scope

One moving coordinate pole is removed, both Haar marginals cancel, and a subexponential denominator budget holds for the row factors and the full inert part of this new literal lift. However o(p) is much larger than log p, and the split part can still be large. A different rational lift at each p is not one small nonzero integer bearing all the varying p-divisibilities. The denominator lower bound on the positive-density set is compatible with all upper bounds. Neither G1 nor G2 nor infinitely many successful study primes has been proved. Priority checked against latest accessible R665/HANDOFF/results index; compliant incremental issue comments not accessible here.
