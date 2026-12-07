# R1 — Exact finite-node degree and the full weighted affine congruence lattice

**Proved intermediate results.** The original finite-cusp interface is taken from GPT62-ShaPair-0297677b, R1 §§2–4 (immutable commit 0d726219c6eac28201fe600bca072f7c3aabb12f), which keeps R174(7), its full-precision supplement and R176. That preceding result established surjectivity at degree 16Y and the scalar-only affine image. Here we determine the exact minimum interpolation degree and show that, for either original row separately, imposing all its weighted *nodewise* congruences has exactly the same possible scalar values as imposing the total congruence. We also give the exact local defect formula for two rows on a common harmonic input; this last calculation is conditional on such a common input and compatible targets, not a claim that independently normalized rows have a new common period. No nonvanishing of an original reading is asserted.

## 1. Exact digit rank, rather than a sufficient degree

Write O=Z[i], K=Q(i). Fix a nonempty finite set U of distinct nodes in O. At a Gaussian prime P=(varpi), let R be the completed DVR, residue field k of cardinality q. Choose digits representing k and enumerate R representatives b_n by the base-q expansion of n, least significant digit first. In every complete block of q^j consecutive indices, each residue mod varpi^j occurs once. Consequently

$$
 N_n(T)=\varpi^{-w(n)}\prod_{l<n}(T-b_l),\qquad
 w(n)=\sum_{j\ge1}\lfloor n/q^j\rfloor
$$

is integer-valued: at least floor(n/q^j) factors are divisible by varpi^j for each j. At T=b_n all these counts are exact. The N_n for 0<=n<=D are an R-basis of degree<=D integer-valued polynomials over Frac(R): subtract the preceding N_n successively by evaluation at b_n (N_n(b_n) is a unit), then the difference polynomial vanishes at D+1 distinct points. This also proves the leading coefficient bound v(c_n)>=-w(n) for degree n.

Let D_j=N_(q^j). On a fixed class T=a mod varpi^j with a the chosen representative, reduction of D_j(T) is a nonzero residue constant times (T-a)/varpi^j, since the remaining factors have total valuation w(q^j)-j and unit parts fixed on this class. In particular it depends only on T mod varpi^(j+1); as the next digit varies it takes every residue once. Thus the digit map

$$
 T\bmod\varpi^{J+1}\longmapsto
 (D_0(T),\ldots,D_J(T))\bmod\varpi
$$

is a bijection onto k^(J+1) preserving the lower-prefix equivalence classes. The base-q expansion n=sum a_j q^j has w(n)=sum a_j w(q^j). Hence the monomials prod D_j^(a_j) (0<=a_j<q), indexed by n<=D, have the same leading valuation as N_n. They form another basis by triangularity and units on the diagonal (express each in the N_n basis, then induct). Their reduced evaluation matrix is the evaluation matrix of digit monomials of weighted degree sum a_j q^j<=D.

Choose J>=0 large enough that all U are distinct modulo varpi^(J+1), and denote their image in k^(J+1) by V. For any V subset k^(J+1), let rho_J(V,D) be the reduced evaluation rank of these digit monomials. Set rho_J(empty,D)=0; in one digit rho_0(V,D)=min(|V|,D+1) for 0<=D<q, by Vandermonde. For D>=q^(J+1)-1 the rank is |V| (the entire tensor product basis). For 0<=D<q^(J+1), J>=1, write D=m q^J+r, 0<=r<q^J. For each lower-prefix t in k^J write S_t={z:(t,z) in V}, and V_m={t:|S_t|>m}. Then the exact rank is

$$
 \rho_J(V,D)=\sum_t\min(m,|S_t|)+\rho_{J-1}(V_m,r). \tag{1}
$$

Indeed all top digit powers 0,...,m-1 are accompanied by the entire lower digit basis, so on each fibre their values independently span a Vandermonde space of dimension min(m,|S_t|). In the quotient by that direct sum, the top digit power m is zero when |S_t|<=m and otherwise spans a nonzero one-dimensional direction. Its coefficient runs through precisely the lower digit degree<=r space evaluated on V_m. Distinct fibres are direct summands, so this quotient rank is exactly the second term of (1), not just an upper bound. The case m=0 has zero first term and the same argument.

Let d_J(V) be the first nonnegative D giving full rank for nonempty V. Write h=max_t |S_t|. Then

$$
 d_J(V)=(h-1)q^J+d_{J-1}(\{t:|S_t|=h\}),\qquad
 d_0(V)=|V|-1. \tag{2}
$$

If m<h-1 the largest fibre cannot be spanned by at most m+1 powers, even with arbitrary lower coefficients. For m=h-1 the only deficient fibres are those of size h, each by precisely one dimension. Formula (1) proves (2). It also shows the answer depends only on the actual residue collision tree, not the chosen digits. Full reduced rank is equivalent to exact surjectivity over R, since a square minor is then a unit, and conversely any surjection reduces to a surjection.

For global Int_D(O), the completion equals the local lattice just used: the Newton bases exhibit full lattices, ordinary coefficient lattices outside q<=D; after clearing a common denominator, coefficientwise CRT proves that intersection of these local lattices has the specified completions. The global evaluation cokernel is finitely generated and vanishes iff all its completions vanish. Thus the *exact* minimum global degree is

$$
 D_{\min}(U)=\max\left(|U|-1,\ \max_{P\mid\prod_{x\ne y\in U}(x-y)} d_{J(P)}(V_P)\right). \tag{3}
$$

For singleton U the inner maximum is omitted. At any prime not dividing a difference there are no first-digit collisions and the degree is simply |U|-1. We may take J(P)=max_{x!=y}v_P(x-y). This is finite. At larger degrees (3) works for arbitrary exact O-values, not just congruences. Apply separately to each of the finitely many original R176 cosets and take their maximum for a common cutoff. This refines the preceding 16Y bound to a completely determined value for the actual nodes, without making assumptions on their signed weights.

For example for a split prime of norm q>=5 and h>=0, the four Gaussian nodes 0,varpi^h,i varpi^h,(1+i)varpi^h have mutual distinct next digits within one prefix (for h=0 use the first digit). Formula (2) gives local minimum 3q^h. They fit a disk of radius sqrt(q^h/2); thus a universal bound with linear coefficient strictly below 6 in Y cannot hold in general. This is an interpolation example, not a statement about the actual R176 nodes. We checked (1) against direct finite-field evaluation ranks on 300 randomly selected digit subsets/degrees in k=F_2,F_3,F_5; the proof above does not depend on this check.

## 2. Exact original scalar image with *nodewise* constraints

Fix either original d=137 or 219, and fix the actual common mask as in 0d726219 §2. Use its actual distinct nodes indexed by nu=(tau,w), with all repeated contributions at the same node combined, beta_nu=Tr_(F/K)(lambda_nu) in O, including the signs, cusp widths, old operators and fixed normalization. The actual unnormalized traced scalar is

$$
 A(x)=\sum_\nu \operatorname{Tr}_{K/\mathbf Q}(\beta_\nu x_\nu),\qquad x_\nu=P_\tau(w)\in O.
$$

Here and below we use that preceding finite-node residue interface, not any new choice of CM reading. For the full local precision fix odd M=q_0 prod_p p^a (choose the allowed calibration prime odd). Choose one compatible vector x^0 by the preceding R1 node CRT. Set t=A(x^0) mod M. For each nonzero beta put I_nu=(M):(beta_nu); a zero weight imposes no constraint. The actual permitted perturbations in the optimized nodewise congruences are exactly delta x_nu in I_nu, so each product beta_nu delta x_nu belongs to (M). This preserves every original residue, not only the total trace. Interpolation (3) realizes all such vectors without changing the degree cutoff.

For alpha in O nonzero, define c(alpha)=gcd(Re alpha,Im alpha)>0 (absolute gcd, allowing one coordinate zero). The trace of the principal ideal (alpha) has exact image 2c(alpha) Z, by evaluating on the basis 1,i and Bezout. For each nonzero beta,

$$
 \beta I=(\beta)\cap(M).
$$

Its generator gamma satisfies
$$
 c(\gamma)=\operatorname{lcm}(M,c(\beta)).
$$
To check this identity prime by prime: at a split rational prime l, the content valuation is min(v_P,v_barP); intersection of ideals takes max with v_l(M) at both primes. At an inert prime the content valuation is the one ideal exponent, and intersection again takes max. At 2 the ramified ideal exponent may be odd, but M is odd, so the intersection makes no change at that prime. This proves the identity. In particular
$$
 \operatorname{Tr}_{K/\mathbf Q}(\beta I)
   =\operatorname{lcm}(M,2c(\beta))\mathbf Z \tag{4}
$$
because M is odd. Zero beta contributes the zero lattice.

Let g=gcd_nu(2 Re beta_nu,-2 Im beta_nu), positive by the preceding calibration. Taking the sum of (4), gcd of the lcms is lcm(M,g) (the identity min_i max(a,b_i)=max(a,min_i b_i) at every rational prime). Therefore

$$
 \{A(x):x_\nu-x^0_\nu\in I_\nu\}
   =A(x^0)+\operatorname{lcm}(M,g)\mathbf Z
   =g\mathbf Z\cap(t+M\mathbf Z). \tag{5}
$$

The last equality holds because A(x^0) is in both sets and their homogeneous intersection is lcm(M,g)Z. The preceding 0d726219 §4 established the right hand side for scalar-only constraints. Equation (5) is stronger: every scalar in that affine lattice, including its centered minimal absolute representative, is attainable under ALL of the actual optimized termwise congruences, at the exact finite-node cutoff (3). Constructively use Bezout in each principal trace ideal and across the finitely many nonzero node ideals, then interpolate the resulting values; no individual coefficient height bound is claimed.

If the original readings are zero mod p^a for all p in the study list, the unit calibration implies the representative is nonzero and divisible by B=prod_p p^a. Thus no optimization of the interpolation or of the allowed node representatives within this fixed mask and these congruences can by itself make a nonzero calibrated integer strictly smaller than B. Formula (5) removes the possible extra scalar obstruction from termwise compatibility; it does not bound the actual residue t or improve the mask.

## 3. Exact local two-row defect, if a common harmonic input is used

For clarity the following is the linear-algebra interface for two actual rows on a common node vector, using a union of node sets and zero weights for missing nodes. It only applies to comparing affine targets when a common compatible x^0 has actually been established; separate original normalizations do not automatically give this. No assertion of such a new comparison, or of a unit determinant for the actual rows, is needed for (5).

Let beta_(d,nu) be the two actual Gaussian trace weights, and L the joint image in Z^2. Fix odd p and localize over Z_p. For split p each node gives two independent column blocks (one per Gaussian place), each with a vector b=(beta_137^+,beta_219^+) or the minus analogue in Z_p^2. For inert p the node gives a two-column block with columns (2 Re beta_137,2 Re beta_219), (-2 Im beta_137,-2 Im beta_219), from the basis 1,i of O_p. Ignore zero blocks. For each block j let m_j be the minimum valuation among its entries. Write its columns b_i=p^(m_j)c_i. At least one c_i per block is primitive, since one entry of the normalized block is a unit.

The termwise constraints on both Gaussian products at precision p^a are precisely that the input of each block j belongs to p^max(0,a-m_j) times its integral input module. For split p this is immediate from the two independent DVRs. For inert p, both products are divisible by p^a iff the valuation of the input plus min_d v_p(beta_d) is >=a; m_j is this minimum because 2 is a unit and 1,i is an integral basis with residue basis. Therefore the simultaneous homogeneous termwise scalar image is exactly

$$
 L^{\rm term}_a=\sum_i \mathbf Z_p\, p^{\max(a,m_{j(i)})}c_i. \tag{6}
$$

This is a genuine lattice formula for the original coefficient columns, not independent artificial signed values. The scalar-only homogeneous constraint on the same input is L_p intersect p^a Z_p^2, where L_p is the original image. In rank two let b_1<=b_2 be its Smith exponents. That intersection has relative-to-Z_p^2 exponents max(a,b_1),max(a,b_2). Set h_i=v_p(content(c_i)), ignoring any zero columns; use v_p(0)=infinity for zero determinants. By the elementary determinantal ideals for a rank-two matrix, the two Smith exponents of (6) sum to

$$
 s(a)=\min_{i<l}\{\max(a,m_{j(i)})+\max(a,m_{j(l)})
                              +v_p(\det(c_i,c_l))\},
$$

and the first is min_i (max(a,m_{j(i)})+h_i). Thus the index of the true termwise image in the scalar-only image is exactly

$$
 p^{\,s(a)-\max(a,b_1)-\max(a,b_2)}. \tag{7}
$$

In particular at a>=max(b_2,max_j m_j), (6) is p^a L_prim, where L_prim=sum_i Z_p c_i, whereas the scalar-only lattice is p^a Z_p^2. As L_prim contains a primitive vector, the defect is cyclic of order p^e, with
$$
 e=\min_{i<l}v_p(\det(c_i,c_l)).
$$
It is independent of the precision a in this range for the fixed mask and fixed nodes. It vanishes precisely when two normalized columns have distinct nonzero directions in F_p^2. In rank one, L_prim is the saturated rank-one line (it contains a primitive vector), so there is no defect at sufficiently large a; indeed choose a primitive basis of that line, and each block's image is p^m_j times the basis ideal, which gives equality at all a by the same min-max identity as (4). Rank zero is vacuous. Nothing here supplies a bound uniform in moving p or moving C, nor nonzero original scalar targets.

## Remaining arithmetic

The proof makes the finite interpolation and the affine trace constraints exact, including termwise preservation. The next genuinely arithmetic problem is not another scalar CRT approximation: it is a uniform improvement for the actual coupled mask/weights or nonvanishing of the actual original residue itself. No new successful study prime, no infinite usual-primary finiteness theorem, and no whole-Sha finiteness theorem follows. The original C_q nonzero outside every finite set, in 93e06dda R5/GAPS, is still unproved. We do not use an unproved external theorem.
