# R1. Exact integral shell-mass Smith quotient on complete ordinary native jets

2026-12-15. Complete local algebra proof; intermediate result for the original two rows, using their registered norm-lift identities. No infinite-prime conclusion.

## 1. Setting and statement

Keep the original ordinary formal elliptic curve E1, the native even centered jet, and the original R32 norm-lifts. At a good ordinary prime p>=5 use the complete unramified coefficient DVR O, enlarging unramified coefficients to the completed multiplicative-frame ring if necessary, as in NativeSmith R2. The extension does not change p-Smith exponents. Let n>=1, N=p^n-1, c_j=(p^j-1)/(p-1) for j>=0. In the integral multiplicative frame X, let R be the tame-invariant submodule of the centered degree-N jet. It lies in the even native jet (where parity means elliptic negation, not X-parity). Put T=[b]^*-1 for a topological generator b of Z_p^×, and S=[pi]^* for the actual connected CM scalar pi=pv, v a unit. All operators act on the actual finite native jet. 

**Theorem.** There is a canonical shell-mass isomorphism
$$R/TR\simeq\bigoplus_{s=0}^{n-1}\mathcal O/p^{c_{n-s}}\mathcal O.$$
Under this map S sends (x_0,...,x_{n-1}) to (0,x_0,...,x_{n-2}), reducing each coordinate to its target modulus. In particular the nonunit Smith exponents of T are exactly c_n,c_{n-1},...,c_1, not just the previous residue ranks and largest exponent bounds. Multiplication by T^a identifies every successive quotient T^aR/T^{a+1}R with this same module, for a>=0. This does not assert a splitting of the extensions between these successive quotients. On the full even module the nontrivial tame blocks contribute no cokernel.

For the two actual norm lifts use the notation and integral identity of the 5e7ab0c4 result (858e6b54):
$$G_d=F_d(T)(1-\kappa_d S)^{-1}e,\qquad F_d(Z)=\sum_{j\ge0}M_{j,d}Z^j,$$
where G_d is the tame projection of the original Y_{2,d}, e is the centered tame Dirac orbit of 1, and the norm units are the actual kappa_d=(p/d)/bar(pi). Then the image of G_d in the displayed integral quotient is exactly
$$(M_{0,d}\kappa_d^s\bmod p^{c_{n-s}})_{0\le s<n}.$$
Write a_d=v_p(M_{0,d}), infinity when zero, a=min(a_137,a_219), A=max(a_137,a_219). Let Q be the joint inverse-one-layer quotient (R+sum_d O T^{-1}G_d)/R from 9d37c1b8 R1. Put
$$u=(c_n-a)_+,\qquad w=\mathbf1_{\kappa_{137}\ne\kappa_{219}}(c_{n-1}-A)_+,$$
where (c-infinity)_+=0. Then
$$Q\simeq \mathcal O/p^u\oplus\mathcal O/p^w,$$
with zero summands omitted, for **every** n. In particular its length is exactly u+w, not only a bound in terms of the largest denominator of each row. The two units are either equal or differ by a unit (opposite signs at odd p).

## 2. An integral approximation to each shell

For s>=0 let g_s(x)=1_{v_p(x)=s} on Z_p, with value zero at x=0. Write h_m(x)=1_{p^m|x}, so g_s=h_s-h_{s+1} and h_0=1. The Newton-Mahler coefficient a_i(h_m)=Delta^i h_m(0), for i>=1 and m>=1, is
$$a_i(h_m)=p^{-m}\sum_{\zeta^{p^m}=1}(\zeta-1)^i.$$
This follows by the root-of-unity filter on the nonnegative integers in the finite difference; the term zeta=1 vanishes. Group the remaining sum by primitive order p^h, 1<=h<=m. In K_h=Q_p(zeta_{p^h}), the uniformizer lambda=zeta_{p^h}-1 has ramification degree E_h=p^{h-1}(p-1) and different exponent D_h=h E_h-p^{h-1}. Indeed the translated cyclotomic polynomial is Eisenstein, the ring of integers is Z_p[zeta], and its derivative at zeta equals p^h zeta^{-1}/(zeta^{p^{h-1}}-1). The denominator has uniformizer valuation p^{h-1}.

The inverse different gives
$$v_p(\operatorname{Tr}_{K_h/\mathbf Q_p}\lambda^i)\ge\left\lfloor(i+D_h)/E_h\right\rfloor.$$
Explicitly, with l=floor((i+D_h)/E_h), the element p^{-l}lambda^i lies in the inverse different, whose trace is integral. This proves the inequality even when the trace is zero. Consequently the h-th trace summand of a_i(h_m) has valuation at least
$$\left\lfloor (i-p^{h-1})/E_h\right\rfloor+h-m.$$
For i>=p^n and 1<=h<=m<=n this is at least c_{n-h+1}+h-m, which is at least c_{n-m+1}: use c_{k+1}-c_k=p^k>=1. The trace bound also tends to infinity with i at each fixed m. Hence the Newton series converges uniformly on Z_p, because binom(x,i) is integral there. It represents h_m by Newton interpolation at every nonnegative integer and continuity/density. The same reasoning for g_s gives
$$P_s(x)=\sum_{i=0}^N a_i(g_s)\binom{x}{i}\equiv g_s(x)\pmod{p^{c_{n-s}}}\quad(x\in\mathbf Z_p),\quad 0\le s<n.$$
For s=0 use that h_0 is the constant polynomial; for other s the h_s tail has at least as high a valuation as the h_{s+1} tail. Here P_s(0)=0. These are genuine integer-valued polynomials of bounded degree in the same actual native cutoff; their coefficients in the binomial basis are integral.

## 3. Exact pairing and full Smith factors

For a polynomial P(x)=sum_{i=1}^N a_i binom(x,i), pair with a centered degree-N multiplicative jet J by L_P(J)=sum_i a_i[X^i]J. For any b in Z_p, including nonunits,
$$L_P([b]^*J)=L_{P(bx)}(J).$$
Indeed test on J=(1+X)^t-1 with t=1,...,N; both sides equal P(bt). These test jets span the centered vector space over the fraction field by the ordinary Vandermonde in log(1+X) (diagonal factors 1/i! are nonzero). This also proves the identity over the integral lattice. An integer-valued polynomial has integral binomial coefficients by finite differences, and if every value is divisible by p^l so are those coefficients.

Since g_s(bx)=g_s(x) for unit b, P_s(bx)-P_s(x) takes values divisible by p^{c_{n-s}}, so L_{P_s} kills TR modulo that modulus. Thus the shell-mass map to the direct sum in the theorem is well-defined. For each t=0,...,n-1, use the integral tame-centered Dirac orbit
$$e_t=(p-1)^{-1}\sum_{\omega\in\mu_{p-1}}((1+X)^{p^t\omega}-1).$$
The average is defined in O and belongs to R. Because P_s(0)=0 and the exponents all have valuation t,
$$L_{P_s}(e_t)=\delta_{s,t}\pmod{p^{c_{n-s}}}.$$
Surjectivity follows, with exact coordinate unit vectors, not just independent reductions.

It remains to prove no hidden kernel. In characteristic zero the invariant logarithm diagonalizes T on R, with eigenvalues b^{k(p-1)}-1 for 1<=k<=c_n. Since b is a topological generator, LTE gives valuation 1+v_p(k). The lattice R is free of that rank: tame averaging is an idempotent, and over the fraction field invariants are precisely powers of the invariant logarithm of degrees divisible by p-1. The determinant of T is nonzero. Hence
$$\ell_{\mathcal O}(R/TR)=c_n+v_p(c_n!)=\sum_{s=0}^{n-1}c_{n-s},$$
using floor(c_n/p^j)=c_{n-j} for 1<=j<=n. This is exactly the length of the target; surjectivity proves the claimed isomorphism. Nontrivial tame blocks have eigenvalues all units (as in NativeSmith R1), so contribute nothing. The same Smith exponents hold over the original coefficient DVR by faithful flatness of the frame extension. Injectivity of T over the fraction field proves the successive quotient assertion.

To check the S action, g_0(pi x)=0 for all x, and g_s(pi x)=g_{s-1}(x) for s>=1, including x=0. Since c_{n-s+1}>=c_{n-s}, the approximations at both shells and the pairing identity prove the shift formula modulo the exact target precisions. Thus S^n=0 on R/TR, and S^s e gives the s-th unit vector. This is also an exact O[S]-module presentation with generator e and relations S^n e=0, p^{c_{n-s}} S^s e=0 (0<=s<n); there are no additional relations except those generated by the displayed relations.

## 4. The true two-row joint quotient

The integral norm identity above uses the actual unit Mellin series, not arbitrary freely chosen moments. The power series F_d(T) is convergent on R since T is nilpotent modulo p (its eigenvalues are all in pO), and reduces to its constant term modulo TR. The norm factor reduces to a finite geometric sum because S^n=0 in the quotient. This proves the exact coordinates stated for G_d. By multiplication with T, the inverse-layer quotient Q identifies with the submodule generated by these two vectors in R/TR.

If the norm units agree, the two vectors are multiples of one fixed vector whose order is p^{c_n} (its first coordinate is 1), so Q is cyclic of length u. If n=1 the same conclusion holds irrespective of the signs; c_0=0 gives w=0. For n>=2 and opposite signs, project onto the first two coordinates of the shell-mass isomorphism. On the span of the two row vectors this projection is injective. Indeed any sequence L_s=alpha M_{0,137} kappa_{137}^s+beta M_{0,219} kappa_{219}^s obeys
$$L_{s+2}=(\kappa_{137}+\kappa_{219})L_{s+1}-\kappa_{137}\kappa_{219}L_s.$$
If L_0 and L_1 vanish modulo p^{c_n}, p^{c_{n-1}} respectively, all later L_s vanish modulo the descending moduli p^{c_{n-s}} by induction.

In the first two coordinates the quotient of the ambient module by Q has presentation with columns
$$(p^{c_n},0),\ (0,p^{c_{n-1}}),\ (M_{0,137},\kappa_{137}M_{0,137}),\ (M_{0,219},\kappa_{219}M_{0,219}).$$
The minimum valuation of its maximal minors is
$$\min(c_n+c_{n-1},\, c_{n-1}+a,\, a+A).$$
All norms are units and their difference is a unit. If one or both moments vanish, the same calculation applies with infinite valuations for zero minors. Subtraction from the ambient length c_n+c_{n-1} gives (c_n-a)_++(c_{n-1}-A)_+ (split into a>=c_n, a<c_n<=A, or a<c_n and A<c_n, and use c_{n-1}<=c_n). The exponent of Q is exactly p^u since each generating vector has largest coordinate order at shell zero and at least one attains p^u. Q has at most two generators, so its Smith exponents are u,w. This proves the exact formula including both sign cases.

## 5. Scope and use for the original target

The new result resolves the full *one-step* integral native Smith filtration at complete cutoffs p^n-1 and the exact original two-row joint one-inverse-layer length. The earlier 5e7ab0c4 theorem concerns the first residue image and 9d37c1b8 bounds the full joint length; this proves equality at t=1 without an eventual-n qualification. It also identifies the complete simultaneous shell functionals through their precise p-adic moduli, which are not independent diagonal eigenvalues of the rational logarithmic matrix. The proof of the quotient itself needs no arithmetic hypothesis about Sha.

For the genuine rows the arithmetic input remains R32: at ordinary primes f_d is in the second dilation image, and simultaneous infinitude of the usual primary groups forces both into the fourth. The two extra successive integral quotients each have the above exact Smith profile, but an extension of them need not split. In particular vanishing of the two first actual moments gives zero joint one-step image; the growth of the ambient shell moduli alone cannot force actual nonzero moments. The cutoffs depend on p; neither a fixed archimedean small minor with these divisibilities nor a global lower bound for the true native high-series denominator has been constructed here. Do not count the multiple shells at one prime as different study primes. A nonzero first moment on infinitely many ordinary primes would suffice via R32, but the present theorem does not supply it. G1 and G2 are open.

Inputs: Astra-ShaPair-93e06dda-20261205 R32 (46fab499cfa58a69cb87482e519ea0d18d93b64f); GPT62-ShaPair-5e7ab0c4-20261208 R1 (858e6b54e4afe13558f061d404ba6caeeee4d65c) §§1–4, including the norm reconstruction (7ad39bf3683ddebd0c526a290905ffa601e189c2); GPT62-ShaPair-9d37c1b8-20261209 R1 §§1–4; GPT62-ShaPair-NativeSmith-20261214-6e2c R1/R2. Only the existing original arithmetic identification is inherited, not independently re-proved. The shell approximation, Smith isomorphism, S action and exact two-row length are proved above. No numerical calculation, unverified external preprint, or additional Selmer local-condition hypothesis is used.
