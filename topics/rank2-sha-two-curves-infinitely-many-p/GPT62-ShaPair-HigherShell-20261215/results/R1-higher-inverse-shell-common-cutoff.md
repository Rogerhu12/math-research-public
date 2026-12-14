# R1. Higher inverse shells on a common cutoff: uniform weighted Smith defects and the actual two-row quotient

2026-12-15. Complete intermediate lemma, not G1 or G2. We retain the true ordinary native rows and their norm correction. The new range is growing cyclic size c<p, rather than fixed c; all primes are measured against the same cutoff N.

## Inputs and notation

Use the ordinary multiplicative coordinate, centered tame invariant native N-jet R over the unramified local DVR O, and actual depth-two rows from FixedCutoffShell R1, commit 45ec06df8cb36f6c5cbbd4efcf3e535a4b5913c8, §§1,4. We use the original arithmetic comparison there, inherited from 93e06dda R32 (46fab499cfa58a69cb87482e519ea0d18d93b64f), rather than asserting a new comparison with usual Sha. Write c=floor(N/(p-1)), assume 1<=c<p, and fix r>=1 independently of N. T=[b]^*-1, b a topological generator of Z_p^*, S=[pi]^*, pi the connected CM norm endomorphism of valuation one. The choice of b can vary with p. Let e be the centered tame unit Dirac orbit, the average of (1+X)^omega-1 over Teichmuller units omega. For d=137,219 the actual depth-two rows have the form
$$G_d=F_d(T)(1-\kappa_d S)^{-1}e,\qquad F_d(Z)=\sum_{j\ge0}M_{j,d}Z^j,\qquad \kappa_d=(p/d)/\bar\pi.$$
Here the coefficients are the original integral Mellin coefficients; all fixed excluded primes and the original coefficient extensions are as in the cited inputs.

## 1. Integral cyclic presentation

The mod-p expansion of e starts in degree p-1 with unit coefficient: average binom(a,k) over nonzero a in F_p for 1<=k<p-1, using the power sums, and for k=p-1 only a=p-1 contributes. In a strict integral tame-linearizing parameter W the invariant block has basis W^{j(p-1)} (1<=j<=c), truncated at N. On this block T equals the substitution difference for b/omega(b)=1+pa, a a unit. Its substitution mod p begins W+u W^p, u a unit: this follows from (1+X)^{1+pa}-1 in the multiplicative frame and is preserved by strict integral coordinate change. Thus T applied to a term with first degree j(p-1) has first degree (j+1)(p-1) mod p, with multiplier j(p-1)u, whenever j<c<p. Consequently e,Te,...,T^{c-1}e are an integral basis by the triangular mod-p determinant.

Put
$$\lambda_j=b^{j(p-1)}-1,\quad P(Z)=\prod_{j=1}^c(Z-\lambda_j).$$
The invariant logarithmic coordinate in characteristic zero diagonalizes T with these eigenvalues. All have valuation one, and lambda_j/p reduces to gamma*j with gamma=(b^{p-1}-1)/p a unit. Pairwise differences have valuation one. Cayley-Hamilton and the cyclic basis give R=O[Z]/P, e corresponding to 1 and T to Z. In particular
$$R/T^rR=O[Z]/(P,Z^r).$$
A presentation on the basis 1,Z,...,Z^{r-1} is the r by r lower Toeplitz matrix A_{ij}=P_{i-j}, where P_k=[Z^k]P and P_k=0 outside [0,c]. Its determinant is P_0^r, of valuation rc. This proof uses the true native lattice, not logarithmic-coordinate integrality.

## 2. Uniform weighted defect

For 1<=h<=r put delta_h equal to the minimum valuation of the h-rowed minors of A and
$$d_h=\max(0,h(c-r+h)),\qquad \delta_0=d_0=0.$$
For every nonzero minor term the valuation is at least hc minus the sum of row indices plus the sum of column indices. The largest possible difference of sums is h(r-h). Thus delta_h>=d_h. For h<=r-c take rows c,...,c+h-1 and columns 0,...,h-1; the minor is triangular with unit diagonal P_c, giving equality.

In the remaining range write k=r-h<=c. Use rows k,...,k+h-1 and columns 0,...,h-1. Since P_l=P_0(-1)^l e_l(lambda_1^{-1},...,lambda_c^{-1}), removing p^{h(c-k)} and reducing gives, up to a unit, the determinant
$$D_{c,r,h}=\det(e_{k+a-b}(1,1/2,\ldots,1/c))_{0\le a,b<h}.$$
Indices outside 0,...,c give zero. The common unit arises from P_0/p^c and -gamma^{-1}, since every nonzero term has sum of indices hk.

This rational determinant is strictly positive. Indeed in an r by r matrix let L be the subdiagonal shift. The entries of the product of I+j^{-1}L for j=1,...,c are the elementary symmetric functions in question. Each bidiagonal factor has nonnegative minors: any nonzero determinant term is an order-preserving matching, and there is at most one such matching. Cauchy-Binet gives nonnegativity for the product. For the indicated extreme minor one contribution shifts the consecutive h-index set by one in k factors and keeps it unchanged in all the others; k<=c makes this possible. Every contributing factor of that particular term is positive.

Let L_c=lcm(1,...,c) and B_{c,r,h}=L_c^{hk}D_{c,r,h}. This is a positive integer by the denominators of the elementary symmetric functions and the sum hk of the indices in every determinant term. Since p>c, L_c is a unit; p not dividing B implies delta_h=d_h. Also
$$\log B_{c,r,h}=O_r(c),$$
because log L_c=O(c) by Chebyshev, e_l(1,...,1/c)<= (1+log c)^l, and the determinant expansion has at most h! terms. For k=0 the determinant and B are 1. The top-left h-rowed minor P_0^h gives delta_h<=hc. Hence uniformly
$$0\le\delta_h-d_h\le h(r-h)$$
in the range k<=c, and the defect is zero in the complementary range. When all defects vanish the nonunit Smith exponents are |c-r|+1, |c-r|+3,...,c+r-1, with r-c zero exponents appended if r>c. For r=2, c>=1, the two exponents including a possible zero are c-1+epsilon,c+1-epsilon, where epsilon is 1 exactly when sum_{j=1}^c 1/j=0 mod p, otherwise 0. This follows by inspecting P_0 and P_1, including c=1.

The gain over the earlier fixed-c theorem is the following uniform global estimate, with the same N for all primes:
$$\sum_{\substack{p:\ 1\le c=\lfloor N/(p-1)\rfloor<p\\\exists h:\delta_h\ne d_h}}\log p=O_r(N^{2/3}),\qquad
\sum_{p:\ 1\le c<p}\sum_{h=1}^r(\delta_h-d_h)\log p=O_r(N^{2/3}).$$
We sum over eligible ordinary primes; discarding any of them only strengthens the bounds. For p<=N^{2/3}, Chebyshev already gives the first bound. Otherwise c<=2N^{1/3} for N sufficiently large. Every exceptional prime divides one B_{c,r,h} with c in that range. The product of all those positive integers has logarithm O_r(sum_{c<=2N^{1/3}}c)=O_r(N^{2/3}). The second assertion follows from the uniform bounded defects. This does not require simultaneous primitive generators at different primes.

## 3. Norm operator at higher inverse layers

Since S commutes with T and e is cyclic, S acts by a polynomial s(Z) of degree<c. Its values at lambda_j are pi^{j(p-1)}, by the same characteristic-zero logarithmic diagonalization. Interpolation gives
$$s(Z)/P(Z)=\sum_{j=1}^c\frac{\pi^{j(p-1)}}{P'(\lambda_j)(Z-\lambda_j)}.$$
In this characteristic-zero expression v(P'(lambda_j))=c-1. The coefficient at Z^n of the expansion at zero has valuation at least p-c-n-1. Therefore if c+r<=p, the first r coefficients of s/P are integral. Truncating them gives s in (P,Z^r) over O, so S is identically zero on R/T^rR. This is an integral higher-layer conclusion; the characteristic-zero formula alone would not suffice.

For every c<p, including c+r>p, ordinary Lagrange interpolation of s itself gives v([Z^j]s)>=p-1-j for j<c: the numerator coefficient in degree j in the product over the other roots has valuation at least c-1-j, the denominator has valuation c-1, and the norm eigenvalue has valuation at least p-1. Thus s is integral with s(0) in pO, and 1-kappa_d s is a unit in O[Z]/Z^r.

The exceptional range c<p<c+r lies in a narrow strip: N<p(p-1), N>=(p-r+1)(p-1). For fixed r and large N these imply sqrt(N)<p<=sqrt(N)+r. At the common cutoff there are at most O_r(1) such primes. A quantity between 0 and rc on this strip contributes O_r(sqrt(N) log N) to a logarithmically weighted sum.

## 4. Exact actual two-row quotient, retaining the moments

Define
$$Q_{p,r}=(R+O T^{-r}G_{137}+O T^{-r}G_{219})/R.$$
Multiplication by T^r identifies this with the submodule generated by the two actual G_d in R/T^rR. No splitting between successive inverse layers is assumed. Define the column v_d to be the r coefficients of
$$F_d(Z)/(1-\kappa_d s(Z))\pmod {Z^r}.$$
These are integral by section 3. The formal F_d(T) is legitimate on the native finite module: T is topologically nilpotent since its reduction strictly raises degree on the centered invariant block. Under c+r<=p the column can instead be F_d mod Z^r, since s belongs to (P,Z^r) and the norm unit acts as the identity in the quotient. Thus exactly
$$\operatorname{length}_O Q_{p,r}=rc-\min_{J,\ |J|=r}v_p\det [A\mid v_{137}\mid v_{219}]_J.$$
The formula follows by the determinantal-ideal formula for the length of the cokernel of a full-rank rectangular matrix over a DVR, followed by subtracting its length from rc. Zero minors have infinite valuation. The formula treats the two columns jointly; it does not add independent scalar inverse budgets.

For r=2 and c+2<=p this specializes to 2c minus the minimum of
$$2c,\quad c+v(M_{0,d}),\quad v(P_0M_{1,d}-P_1M_{0,d})\ (d=137,219),\quad
v(M_{0,137}M_{1,219}-M_{0,219}M_{1,137}).$$
Indeed these are the valuations of every possible two-rowed minor, with columns of A=( (P_0,P_1)^t,(0,P_0)^t ). If both M_0 vanish the length is (c-min_d v(M_{1,d}))_+. If both M_0 and both M_1 vanish the length is zero, also in the exceptional strip because then F_d is divisible by T^2 before norm correction.

For arbitrary fixed r the norm-free presentation gives the exact length on the upper band except the narrow strip in section 3; using the full s formula there is exact as well. Replacing it by the norm-free formula everywhere in the band costs at most O_r(sqrt(N) log N) in the weighted sum, since both lengths are between 0 and rc. Together with section 2 this supplies uniform common-cutoff control of the ambient higher inverse shells, while retaining the actual original moment columns.

## 5. Limitations and next step

The cyclic argument does not cover c>=p. More importantly, under simultaneous usual-primary infinity the known R32 zero moments make the actual two additional inverse layers trivial; the ambient Smith length is not a lower bound on the actual two-row length. The formula neither proves a nonzero moment on a new prime nor supplies a fixed global nonzero archimedean minor with positive net budget. It must not be used to infer G1 from ambient index growth. No conditional external theorem is used. G1 and G2 remain open.