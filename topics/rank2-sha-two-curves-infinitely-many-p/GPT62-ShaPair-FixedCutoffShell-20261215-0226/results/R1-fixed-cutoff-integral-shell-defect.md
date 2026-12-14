# R1. Fixed-cutoff integral shell bounds with globally sublinear error

2026-12-15. Proved intermediate result; original ordinary native jets and the actual two norm-lift rows. This removes the restriction to cutoffs depending on p in the previous one-layer shell computation (80b4075f95006c02c2a8df700c885959fa6c3e55). It supplies a uniform error budget for a common fixed cutoff, not a nonzero global determinant or a solution of G1.

## 1. Statement

Use exactly the ordinary unramified integral formal multiplicative frame of R32 (46fab499cfa58a69cb87482e519ea0d18d93b64f) and ShellMassSmith R1. Let p>=5 be an eligible ordinary study prime, O the complete unramified coefficient DVR, X the multiplicative coordinate, N>=1 an arbitrary integer cutoff (the SAME N may be used at every p), and R the tame-invariant centered jet of degree N. Let T=[b]^*-1 for an integer b topologically generating Z_p^times, and S=[pi]^* where pi is the original connected CM scalar of valuation 1. Put

$$
E_s=p^s(p-1),\qquad
a_s=\max(0,\lfloor(N+1-p^s)/E_s\rfloor),\qquad
D_p(N)=\sum_{s\ge0}(\lfloor N/E_s\rfloor-a_s).
$$

Only finitely many summands are nonzero. There is a canonical shell-mass surjection
$$
R/TR\twoheadrightarrow A_N=\bigoplus_{s\ge0}O/p^{a_s}O
$$
with kernel of length exactly D_p(N), and S induces the descending shift on A_N. The number of nonzero Smith factors of R/TR is exactly the number of positive a_s, i.e. floor(log_p(N+1)). If their exponents are lambda_s in decreasing order then lambda_s>=a_s and sum_s(lambda_s-a_s)=D_p(N). In particular D_p(N)<=floor(log_p(max(1,N/(p-1)))). For p(p-1)>N the surjection is an isomorphism. For N=p^n-1 the defect is zero and the complete-shell result is recovered.

For the original two depth-two rows, keep their actual identities
$$
G_d=F_d(T)(1-\kappa_d S)^{-1}e,\quad
F_d(Z)=\sum_{j\ge0} M_{j,d}Z^j,\quad
\kappa_d=(p/d)/\bar\pi,\quad d=137,219.
$$
Here e is the centered tame unit Dirac orbit, as in the preceding theorem. Write m_d=v_p(M_{0,d}), m=min_d m_d, M=max_d m_d (infinity allowed). Set
$$
B_p(N)=(a_0-m)_++\mathbf1_{\kappa_{137}\ne\kappa_{219}}(a_1-M)_+.
$$
For the actual joint one-inverse-layer quotient
$$
Q_p(N)=(R+O T^{-1}G_{137}+O T^{-1}G_{219})/R
$$
one has
$$
 B_p(N)\le\ell_O Q_p(N)\le B_p(N)+D_p(N).
$$
If both actual M_0 vanish, the quotient is zero, not just bounded by the defect. The bound retains both original norm signs and is uniform in the valuations of the genuine moments. In particular, summing over eligible rational p at ONE common N,
$$
0\le\sum_p(\ell_O Q_p(N)-B_p(N))\log p
\le \sum_pD_p(N)\log p=O(\sqrt N).
$$
The implied constant is absolute. This is a length formula with sublinear total uncertainty for the true one-layer quotients, not for a selected archimedean minor.

## 2. Exact Mahler degree of shell indicators

For m>=1 put P=p^m, h_m(x)=1_{P|x} on Z_p, h_0=1, and g_s=h_s-h_{s+1}. Let u_i(h)=Delta^i h(0), where Delta is translation by 1 minus the identity. The Newton interpolation identity at nonnegative integers follows by binomial inversion. The ordinary generating series of its coefficients is
$$
\sum_{i\ge0}u_i(h_m)Z^i
=\frac1{1+Z}\sum_{k\ge0}h_m(k)(Z/(1+Z))^k
=\frac{(1+Z)^{P-1}}{(1+Z)^P-Z^P}.
$$
These are formal power series identities: the substituted variable has zero constant term.

Write the denominator 1+U(Z). Its coefficient of degree k for 1<=k<P is binom(P,k) and has valuation m-v_p(k), by binom(P,k)=(P/k)binom(P-1,k-1), the latter binomial being a unit (reduce (1+Z)^{P-1} modulo p). If that valuation is v, then k<=v phi(P). Equality occurs only at v=1,k=phi(P): for v>=2, v phi(P)>P since p>=3; for v=1 the largest multiple of p^{m-1} below P is phi(P). In particular U lies in pO[Z].

Modulo p^a, a>=1, the inverse of 1+U is the finite geometric sum through power a-1. Every monomial surviving in that sum has total valuation cost <=a-1 and degree <=(a-1)phi(P). At equality in degree, the only contributing choice is a-1 copies of the degree phi(P) monomial in U, hence its coefficient has valuation exactly a-1. Multiplication by the numerator gives exact degree
$$
d_m(a)=P-1+(a-1)\phi(P)=p^{m-1}+a\phi(P)-1
$$
in (O/p^a)[Z]: the leading coefficient is nonzero, not necessarily a unit. The degree of h_{m-1} is strictly smaller (h_0 constant). Thus the Mahler series of g_s modulo p^a has exact degree d_{s+1}(a)=p^s+aE_s-1.

Consequently the degree-N Newton truncation P_s(x)=sum_{i=0}^N u_i(g_s) binom(x,i) agrees with g_s modulo p^{a_s} everywhere on Z_p. Indeed all later Newton coefficients vanish modulo this power; apply the finite Newton identity at each nonnegative integer and then continuity and density. P_s(0)=0. Moreover, a_s is the largest possible precision with an integer-valued polynomial of degree <=N: any such polynomial has Mahler coefficients zero beyond N, whereas the exact degree calculation gives a nonzero coefficient beyond N at precision a_s+1. This last optimality concerns individual shell functions; it does not assert that joint linear combinations cannot cancel leading degrees.

## 3. The actual finite-jet quotient

Use the same integral pairing as ShellMassSmith R1, L_P(J)=sum_i u_i(P)[X^i]J. It satisfies L_P([v]^*J)=L_{P(vx)}(J) for v in Z_p. Test on (1+X)^t-1 for t=1,...,N; the equality is evaluation of P at vt on both sides. These N jets span the rational centered space by the Vandermonde in log(1+X); the equality therefore holds integrally too.

Since g_s(bx)=g_s(x), the polynomial P_s(bx)-P_s(x) takes values divisible by p^{a_s}, so all its binomial coefficients are divisible by p^{a_s}. The shell-mass map L_{P_s} thus kills TR modulo p^{a_s}. The integral tame orbit e_t=(p-1)^{-1}sum_{omega in mu_{p-1}}((1+X)^{p^t omega}-1) has readout delta_{s,t} modulo p^{a_s}, proving simultaneous surjectivity. Since a_s decreases with s, the identity g_s(pi x)=g_{s-1}(x) for s>=1 and zero for s=0 gives the S shift by the same polynomial pairing, reducing the preceding coordinate to the smaller modulus.

Over the fraction field the rank of R is k=floor(N/(p-1)), by invariant logarithmic powers. Its integral lattice is free since tame averaging is an idempotent. The eigenvalues of T are b^{j(p-1)}-1, 1<=j<=k, of valuation 1+v_p(j) by LTE. Thus T is injective and
$$
\ell_O(R/TR)=k+v_p(k!)=\sum_{s\ge0}\lfloor N/E_s\rfloor.
$$
Subtracting the exact target length proves the defect identity. The s=0 term of D_p is zero, and for s>=1 each term is either zero or one because 0< (p^s-1)/E_s <1 (the max with zero cannot enlarge the difference). Only s with E_s<=N can contribute. This proves the bound on D_p, including the zero case p(p-1)>N. At N=p^n-1, the floors coincide for all s and the exact complete-shell theorem follows.

For clarity, the actual number of Smith factors can also be computed, without assuming the surjection splits. Work first on the full centered multiplicative jet modulo p. Its dual is the vector space of functions on Z_p represented by integer-valued polynomials of degree<=N with P(0)=0, using the binomial coefficient basis modulo p. Evaluation on the nonnegative integers is injective on this space by triangular Newton differences; the dual action of T is P(bx)-P(x). Thus an element in the kernel is a continuous function constant on the closure of every b-orbit. Since b generates Z_p^times, it is constant on each valuation shell; continuity and P(0)=0 imply it vanishes on a neighborhood of zero, so it is a finite combination of g_s. This argument applies to the residue field of O, endowed with the discrete topology. Each g_s modulo p has exact Mahler degree p^{s+1}-1 by section 2. These degrees are distinct, so a nonzero finite combination has degree equal to the largest degree with nonzero coefficient; no cancellation is possible. Therefore the kernel dimension is exactly the number of s with p^{s+1}-1<=N. Such functions are tame-invariant. Alternatively the other tame blocks have T with unit determinant by the logarithmic eigenvalues. The same kernel dimension holds on the tame summand. This is the number of nonunit Smith factors, and equals the number of positive a_s. Finally any surjection of finite DVR modules induces surjections on p^{j-1}A/p^jA at each j, so the decreasing exponent list of the source dominates that of the target termwise. Their difference sums to D_p. This does not identify an integral splitting at arbitrary cutoffs.

## 4. Original two-row length and global budget

The identities for G_d are inherited with exactly their original norm units and Mellin moments from 858e6b54e4afe13558f061d404ba6caeeee4d65c and R32. The formal power series in T converge on the finite native jet since T is nilpotent modulo p. The norm factor is invertible since S is nilpotent modulo p (its characteristic-zero diagonal eigenvalues are divisible by p). In the shell quotient T=0 and the descending S shift is nilpotent. Hence the actual two row images in A_N are precisely
$$
(M_{0,d}\kappa_d^s\bmod p^{a_s})_s.
$$
Multiplication by T identifies Q_p(N) with the actual submodule generated by the two G_d classes in R/TR. Its projection onto their span in A_N has kernel of length between zero and D_p(N).

Compute the image length as follows. If the norm units agree, the two vectors are multiples of one vector with unit first coordinate; the generated module has length (a_0-m)_+. If a_1=0 this conclusion also holds with opposite signs. Otherwise the norms are opposite signs times the common unit 1/bar(pi), so their difference is a unit. Projection onto coordinates zero and one is injective on their span, by the recurrence for L_s=u kappa_137^s+v kappa_219^s,
$$
L_{s+2}=(\kappa_{137}+\kappa_{219})L_{s+1}-\kappa_{137}\kappa_{219}L_s.
$$
Vanishing in the first two coordinates forces vanishing in the subsequent descending moduli. The quotient of O/p^{a_0} plus O/p^{a_1} by the span is presented by columns (p^{a_0},0), (0,p^{a_1}), (M_{0,137},kappa_137 M_{0,137}), (M_{0,219},kappa_219 M_{0,219}). The minimum valuation of its 2x2 minors is min(a_0+a_1,a_1+m,m+M). This holds also with a zero moment (infinite valuation); the unit difference handles the last minor. Subtracting from the ambient length gives (a_0-m)_++(a_1-M)_+, as required. If both M_0 vanish, both F_d are divisible by T and the actual Q_p(N) vanishes integrally. No claim that the bounds are always equal is needed.

The global estimate uses D_p=0 when p(p-1)>N, hence its support lies in p<=sqrt(N)+1. On that support D_p log p<=log N, by section 3. The elementary Chebyshev prime-counting bound pi(x)=O(x/log x) gives sum_p D_p log p=O(sqrt N) for N>=2, increasing the constant for small N. The estimate uses the same N at every prime; all unknown moment discounts are retained. At a prime p>N+1, the tame rank is zero, so the displayed sum is finite. If different original completions are used, the inequalities hold at each separately with the same defect; one may also take maxima over those completions without increasing the error bound per rational prime. For p in the linear window p~N, the exact length is already determined by (floor(N/(p-1))-m)_+.

## 5. Scope and remaining issue

This proof gives a common-cutoff replacement for the previous p^n-1 shell formula, including a sharp individual shell approximation degree and a uniform sublinear global error. The ordinary arithmetic identification of the two rows and their norm signs is inherited, not independently reproved. It does not give a second inverse-layer splitting or an original small complex minor whose p-adic divisibility is controlled by these lengths. Indeed the exact image is zero when the first actual moments vanish, and growing ambient lengths do not prevent that. Under G1 failure both first moments are zero at all sufficiently large ordinary study primes by R32. Nothing here contradicts that hypothesis; the new bound removes a common-cutoff accounting problem, not the cross-prime nonvanishing problem. G1 and G2 both remain open.

Sources: 93e06dda R32 at 46fab499cfa58a69cb87482e519ea0d18d93b64f; 5e7ab0c4 R1 at 858e6b54e4afe13558f061d404ba6caeeee4d65c; 9d37c1b8 R1 integral annihilator; ShellMassSmith R1 at 80b4075f95006c02c2a8df700c885959fa6c3e55; NativeSmith R1/R2 for the preceding ambient determinant and higher-layer estimates. The exact arbitrary-cutoff shell degree, surjection, Smith count, defect and joint global bound are proved here. No finite numerical example or unverified literature is used as a proof.
