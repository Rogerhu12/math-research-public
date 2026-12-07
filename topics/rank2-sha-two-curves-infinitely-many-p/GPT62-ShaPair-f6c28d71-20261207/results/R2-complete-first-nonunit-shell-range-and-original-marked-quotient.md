# R2 — Complete first nonunit-shell range and the original marked quotient

Status: proved intermediate result. This extends the physical Smith computation and the marked comparison of [R1](R1-first-noncyclic-own-p-shell-of-the-original-divided-congruence-lattice.md), commit 18fdfe5da072d072dd8a93d6ec494ec8dd07d7ce. All physical series and tests are those of R191, not a replacement unit-shell model.

Keep the notation O,p,h,s,k,t,v,b_j,L,L_u,S,D,alpha,c of R1. For the entire range
$$
                         p+1\le k\le 2p-2,
$$
the full physical invariant module has two elementary factors:
$$
                    (V/L)^{S=1}\simeq O/p^k\oplus O/p.                 \tag{1}
$$
It has generators represented by actual polynomials P/p^k and B/p with
$$
 \Theta[P]\equiv cD\pmod {p^k},\qquad
 \Theta[B]\equiv c\alpha V_pD\pmod p.                                  \tag{2}
$$
The entire own-p Fourier expansion is meant. These formulas give the exact original two-residue condition at all depths of this local quotient. They also give a simplification on the fixed full-old ray, where the added Frobenius direction produces no spurious relative ideal support.

## 1. The true lattice through the first shell

By R1 section 2, L is the intersection of the unit-shell lattice with the conditions of integral differences on all positive shells T_e. In this range the largest coefficient denominator of an element of L_u has valuation at most d_0=k+v_p(k!)=k+1<=2p-1. For two positive-shell arguments x,y,
$$
 v_p(x-y)\ge(p-1)e+1,\qquad
 v_p(x^j-y^j)\ge j(p-1)e+1.
$$
For j>=2 the latter is at least 2p-1. Hence all terms of degree >=2 have integral differences for all positive shells, even with the worst denominator p^d_0. It follows that
$$
 L=\{H\in L_u:p^p H'(0)\in O\}.                                      \tag{3}
$$
Necessity follows by testing x=p^(p-1)(1+p), y=p^(p-1) on the first shell after removing the already integral higher terms. Sufficiency follows from the same bound on every positive shell. Derivatives here are with respect to t; they are well defined modulo constants.

The derivative of b_j at zero is the derivative of its numerator divided by p^j j!. That numerator derivative reduces modulo p to j(-1)^(j-1). Since p<k<2p, it is a unit at j=k. Thus v_p(b_k'(0))=-k-1, while v_p(b_j'(0))>=-j-v_p(j!)>-k-1 for j<k. In particular the derivative map of L_u is exactly p^(-k-1)O. Put d=k+1-p>=2, and
$$
 e_j=b_j-\frac{b_j'(0)}{b_k'(0)}b_k\quad(1\le j<k),\qquad
 e_k=p^d b_k.
$$
The coefficients b_j'(0)/b_k'(0) belong to pO. Formula (3) now says these e_j form an O-basis of L. The first k-1 generate its derivative-zero direct summand L_0. The derivative of e_k has valuation -p, and e_k/p is not in L.

## 2. The exact Smith computation

S-1 preserves L_0 because (SH)'(0)=(1+p)H'(0). On the rational derivative-zero subspace the eigenvalues of S are (1+p)^j for 2<=j<=k, as seen in the monomial basis modulo constants. Thus the determinant of S-1 on L_0 has valuation
$$
 \sum_{j=2}^k (1+v_p(j))=k.
$$
The mod-p reduction of its matrix on e_1,...,e_(k-1) is the upper-left (k-1)-block of the unit-shell binomial matrix. Indeed e_j=b_j mod pL_u, and the changes of the first k-1 coordinates induced by the b_k coefficients are zero (in fact each e_j has the same first k-1 coordinates as b_j). As in R1, the subdiagonal coefficients from b_j to b_(j-1) are units, and all diagonal coefficients of S-1 vanish mod p. This block has rank k-2. Consequently its only nontrivial Smith factor is p^k.

On L/L_0 the action of S is multiplication by 1+p via the derivative, so the last diagonal entry of S-1 in this basis is p. In the last column, all entries in the first k-1 rows are divisible by p^d: S-1 is integral on the b-basis, and the first k-1 coordinates in the e-basis agree with those in the b-basis. Integral row operations subtract appropriate multiples of the last row and remove this column. The matrix has therefore exactly the nontrivial Smith factors p^k,p. Passing to invariants of V/L gives (1), as in R1. In particular S-invariance is the same as principal-unit invariance, not a choice of a smaller group.

## 3. The exact generator on the ordinary direction

Define
$$
 H(t)=p^{-1}\sum_{j=1}^k(-1)^{j+1}(t-1)^j/j .
$$
For unit-shell arguments t=1+pv, this agrees with log(t)/p modulo p^k. Indeed for every j>=k+1 we have j-1-v_p(j)>=k: for k+1<=j<2p this is immediate, at j=2p it is 2p-2>=k, and for j>2p it follows either by the same valuation-one bound or, for powers divisible by p^2, from j>=p^2 and j-1-v_p(j)>2p-2. More explicitly for j>2p with v_p(j)=r>=2, j>=p^r and p^r-1-r>=2p-2. Thus the p-adic logarithm tail converges with the asserted precision. Also H'(0)=k/p, of valuation -1. Set
$$
                 P=H-\frac{H'(0)}{b_k'(0)}\,b_k .
$$
The correction coefficient has valuation k. Hence P agrees with log(t)/p modulo p^k on T_0, is primitive in L_u (its unit-shell reduction is v modulo constants), and has derivative zero. By (3) it belongs to L.

On positive shells its differences vanish modulo p^k, not merely modulo O. To see this, all coefficients of H have valuation at least -2, and all coefficients of the correction have valuation at least -1. Its coefficient of t^2 also has valuation at least -1: for H use the identity
$$
 H(t)-H(0)=\frac1p\sum_{m=1}^k(-1)^{m+1}\binom{k}{m}t^m/m,
$$
obtained by integrating H'(t)=[1-(1-t)^k]/(pt). The t^2 differences therefore have valuation at least (2p-1)-1=2p-2>=k. All higher-degree differences have valuation at least (3p-2)-2=3p-4>=k. The linear term is zero by construction. On T_0, SP-P is constant modulo p^k by the logarithm identity; on every T_e with e>=1 the two differences vanish as just shown. Applying R1 section 2 to (SP-P)/p^k gives invariance. The class P/p^k has order p^k because P is primitive already in L_u. Its complete primitive Fourier identity in (2) follows by the actual Gaussian shell reindexing: only the unit shell survives, with the original alpha^e multiplier at norm p^e n0, and the logarithm difference is c times the original D. No p-depletion of D is being substituted.

## 4. The other actual generator

Take B=e_k/(p^p e_k'(0)). The denominator is a unit by section 1, and p^p B'(0)=1. B is integral in L, has all its coefficients in p^-p O, and its unit-shell differences are divisible by p^d. For nonunit-shell arguments the higher-degree differences have valuation >=2p-1-p>=1. Thus modulo p its only surviving difference is (x-y)/p^p on T_1, with all higher shells zero. The same actual Fourier reindexing as in R1 yields Theta[B]=c alpha V_p D mod p. By the last column calculation in section 2, B/p is invariant. It is independent of the subgroup generated by P/p^k: the latter has derivative zero, whereas B/p has derivative of valuation -p-1 and hence cannot differ from any derivative-zero element by an element of L. These two cyclic subgroups account for the full order of (1), proving (2).

## 5. Both original marked tests, and the full-old simplification

Use the R191 global matrix and target mask as in R1 section 6, now clearing D through p^k and the special-fiber section F=alpha bar D^p/A at the first digit. Let B_i=M'_i(0) and R_i be the actual original residue of F, with exactly the same fixed test and mask. The use of B_i here is distinct from the polynomial B in (2). The comparison argument of R1 section 6 applies with p+1 replaced by k: equal-weight q-expansion, the same base-change lift, and the two unchanged partial-residue conditions. Its unrestricted target length is k+1. Its restricted local relative length is that of
$$
 \{(a,b)\in O/p^k\oplus O/p:\ a B_i+p^{k-1}bR_i=0\pmod {p^k},\ i=1,2\}.
$$
Write m=min(k,v B_1,v B_2). If m<k, let delta be zero when R mod p lies in the residue-field span of p^-m(B_1,B_2) mod p, and one otherwise. For m=k let delta be zero when R=0 and one otherwise. The restricted length is exactly m+1-delta: the first image is cyclic of length k-m, with intersection with p^(k-1)(O/p^k)^2 equal to that line, and the second image adds length delta. This proof also shows why a new Frobenius residue cannot automatically be interpreted as an original B_i nonzero.

There is a useful exact refinement on the fixed full-old Gaussian ray, where the connected CM Frobenius pi is 1 modulo the fixed integer m_0 covering every old torsion/isogeny mark. The second half of the following already-proved result establishes the actual action on every mark:
[Astra-ShaPair-053b0974, R186 supplement](https://github.com/Rogerhu12/math-research-public/blob/main/topics/rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-053b0974-20261205/results/R186-supplement-both-original-markings-on-the-full-integral-frobenius-span.md), blob d9f9aabee3bb032de97f3b4fc10959f017838f5a, section "The two Néron-normalized rows." Its pointwise proof identifies the target chart of V with the same marked curve and scales its differential by bar pi; thus V^j D at every actual mark equals bar pi^-j D at that mark. It applies to the section F above modulo p, with R191's t_2 modification regular at the interior marks and hence not changing the residues. Therefore
$$
                 (R_1,R_2)=\alpha\bar\pi^{-1}(B_1,B_2)\pmod p.
$$
In particular delta is identically zero on this ray: if m=0 it is in the indicated line, and if m>=1 it is zero. The restricted target length is exactly m+1, and the unrestricted-minus-restricted length is k-m. This ray is positive density (complete splitting in the fixed full CM torsion field is sufficient). For k=p the same equality of residues shows that R1's corrected length (6) is exactly min(p+1,v B_1,v B_2) on this ray: if B_i is a unit the correction cannot change it, and if it is not a unit the correction vanishes in the stated precision.

These are genuine refinements on the unchanged two original rows, but do not establish infinitely many p with m<k, much less with either derivative nonzero at infinitely many p. The Frobenius direction increases the unrestricted index by one and, on this full-old ray, increases the restricted index by precisely one as well. It cannot be counted as extra progress toward the quotient prime support. The other study primes retain the explicit delta condition; no implication from delta=1 to original B_i nonvanishing has been asserted. Both Sha goals remain unproved.
