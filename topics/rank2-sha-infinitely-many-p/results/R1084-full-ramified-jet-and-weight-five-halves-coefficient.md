# R1084：完整ramified Steinberg导数的固定5/2权theta系数

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

**完整原导数的固定5/2权首系数表达已证明；主目标未完成。** 在真p边格上，norm=1把原高次jet严格化为线性权；两Lie方向、两389旗与全单位质量全部保留。这里只证明指定首系数的内在性，没有宣称其它系数或Hecke本征性。

Use the research ray, the complete original 389-marked Heegner derivative, the generator corresponding to 1+theta in O_(Kp)^x/Z_p^x, and an auxiliary inert good l selected to kill every individual old parent modulo p as in the free-sections result. Write A=E(F_(l^2))/p over k=F_p, H=a_p(E) mod p, and retain the consistently oriented Artin convention in which loc_l Z_0=-alpha^-1 sum J_a. We first take the complete residual point as input; no nonvanishing assumption on that point is used.

1. Harmonic degree one on the actual edge lattice.
For a supersingular geometric point s=(C,G_389) in characteristic l write R_s=End(C,G_389), an Eichler order of level 389 in the definite quaternion algebra ramified at l and infinity. At p it is the full M_2(Z_p) acting on T_p C (p distinct from l and 389). Let M be any line in C[p], fix a Z_p-basis e1,e2 with e1 mod p spanning M, and put
  L_(s,M)={x in R_s : tr(x)=0, x mod p kills M and has image in M}.
For this lattice define Q(x)=Nrd(x)/p. In the displayed basis its local matrices are
  x=[[p a,v],[p w,-p a]],        Q(x)=-p a^2-vw.
Consequently Q is integral, globally positive definite; at p it is a hyperbolic plane and a rank-one form of valuation one. Its local quadratic discriminant group at p has order p and exponent p. Extra tame restrictions below do not alter this p-primary discriminant or introduce any extra p^2-level condition.

Use the actual all-line binary polynomial F_s from the previous result, formed with the values phi(C/L,G_389) in A for L in P(C[p]), and put B_(s,M)=(dF_s)_(e1)(e2) in A. If Q(x)=1 then x mod p is nonzero with unique M=ker x. Both v and w are units since vw=-1 mod p. Thus the original tensor for this oriented embedding is
  (dF_s)_(x e2)(e2) = v^(p-2) B_(s,M) = -w B_(s,M) mod p.
This equality uses the represented integer 1, not a general replacement of v^-1 by -w on the whole lattice. The residue x |-> w mod p is a linear functional on the integral lattice L_(s,M). Choose any Z-linear lift W_(s,M):L_(s,M)->Z by choosing its values on a lattice basis. It extends to a real linear homogeneous polynomial, harmonic for the positive quadratic form. No polynomial of growing degree or denominator at p is needed in the theta kernel.

2. Counting both orientations with their actual signs.
Write t(x) in F_389 for the scalar by which x acts on the actual marked cyclic subgroup G_389. This is a ring homomorphism R_s -> F_389, so is an integral tame periodic condition. Fix a quartic character epsilon of F_389^x, extended by zero; it is odd since (389-1)/4=97 is odd. Work in Z[i] and at a fixed residue prime above p (or enlarge k to k(i)). Let t_0 be the chosen root of -p mod 389 corresponding to the original CM ideal at 389; it is nonzero. Impose (1+x)/2 in R_s, equivalently x=1 mod 2R_s. For trace-zero x with norm p this condition says exactly that theta -> x induces an embedding of the full ring O_K; optimality follows from its maximality. A conjugacy class of such x has stabilizer exactly O_K^x={+-1} in R_s^x.

We use Cornut and Jetchev, Liftings of reduction maps for quaternion algebras, section 4.4 (tangent normalization) and section 4.10 Corollary 4.1 and Remark 6, printed pp. 15-16, https://webusers.imj-prg.fr/~christophe.cornut/papers/liftings.pdf . The geometric fiber over s corresponds to R_s^x-conjugacy classes of pairs of conjugate embeddings. Of each pair x,-x exactly one has the prescribed Lie action at l: the two roots are different since l is inert and l>3. This recovers the normalized complex CM embedding. The two actual 389 orientations exhaust all conductor-one Heegner points under this bijection.

The scalar J_s(x) above is odd in x, whilst epsilon(t(x)) is also odd, so their product is even. Both members of the embedding pair contribute equally. At every norm-one term the old vertex value phi(s) vanishes mod p under our auxiliary-prime prescription. Indeed this is assumed for each parent in the chosen 389 orbit, and is true for the opposite orbit by w_389 and phi w_389=-phi. The radial ambiguity in B_(s,M) hence vanishes there by F_s(e1)=(a_p-1)phi(s). The product is independent of the local basis at norm one and constant on conjugacy orbits: it is the already intrinsic original J_s(x) multiplied by its tame character. Two embedding orientations cannot be related by an automorphism of s because conjugation preserves Lie scalar, and at l the two scalars differ.

To handle the second 389 orbit without changing the original quantity, apply the genuine 389-isogeny of w_389. It commutes with every indicated p-quotient and transports x on C[p]; the 389 scalar on the reverse flag is -t_0. All p-neighbor values on E are negated since the optimal map takes w_389 to -1 and the cusp correction is zero. Its derivative J is therefore negated. Multiplication by the odd tame character cancels this second sign as well. Summing both 389 packets and both members of each embedding pair thus gives 4 epsilon(t_0) times the original sum of J_a. The factor 2/|R_s^x| converts the unaveraged x-sum into a sum of conjugacy classes, since the stabilizer has order two. The primes dividing these unit orders are at most three, hence the factors are integral at p.

3. The modular form and its exact first coefficient.
Apply any k-linear lambda:A->k to the coefficients B_(s,M), and lift each lambda B_(s,M) to an integer b_(s,M). Form the finite sum of scalar theta series
  G_(lambda,p,l)(z) =
   sum_(s,M) [2 b_(s,M)/|R_s^x|]
    sum_(x in L_(s,M), x=1 mod 2R_s)
       -W_(s,M)(x) epsilon(t(x)) exp(2 pi i z Q(x)).
The s range is the actual geometric supersingular marked point set, not the type classes modulo l-Frobenius. Every coefficient is p-integral and belongs to Q(i). This is a holomorphic theta form of weight 5/2 on a congruence subgroup. For completeness, replace all fixed-modulus factors at 2,389 by a linear combination of cosets of the sublattice 2*389 L_(s,M). For its even bilinear lattice with form Q the coset theta series are components of its finite discriminant-module theta vector. Poisson summation gives the usual finite Fourier matrix of that module under z -> -1/z; inserting the real linear harmonic polynomial multiplies the Gaussian transformation by one extra weight. Translations act by the corresponding quadratic phases. This proves the claimed modularity (and the discriminant level has p-primary part exactly p, since both tame multipliers are p-units). Equivalently the local p-lattice is self-dual on its hyperbolic-plane summand and has index p on the one-dimensional dual summand. No common fixed level in the auxiliary l is being asserted.

Every x in the coefficient of exp(2 pi i z) has norm p and appears for exactly one M. Parts 1 and 2 therefore give
  a_1(G_(lambda,p,l)) mod p
    = 4 epsilon(t_0) sum_(a in Pic(O_K)) lambda J_a
    = -4 epsilon(t_0) alpha lambda(loc_l Z_0 mod p).
This is independent of all integral polynomial lifts and of all edge bases, even though the other Fourier coefficients may change with these choices. It is a fixed-weight, principal-index calculation on the whole physical parent packet. No Hecke-eigenform assertion follows solely from this identity. In particular an extraneous unary or half-integral form's first coefficient, or a count of nonzero individual lattice terms, does not establish that the displayed coefficient is nonzero for infinitely many study primes.

## Compact statement and dependencies

In conventional notation, the genuine edge lattice and its norm are
\[
 x=\begin{pmatrix}pa&v\\pw&-pa\end{pmatrix},
 \qquad Q(x)=\operatorname{Nrd}(x)/p=-pa^2-vw.
\]
On \(Q(x)=1\), the equality \(v^{-1}=-w\bmod p\) is the precise reason that the actual degree-\(p-2\) jet becomes a harmonic linear polynomial. It is not asserted away from that represented shell.

For the theta form constructed above,
\[
 [q^1]G_{\lambda,p,\ell}
 =-4\epsilon(t_0)\alpha\,
   \lambda(\operatorname{loc}_\ell Z_0\bmod p)
 \pmod p.
\]
The original complete class and its signs are fixed by [the full wild tower](R1084-full-wild-anticyclotomic-tower-and-simple-zero.md) and [the two actual ideal sections and intrinsic residual jet](R1084-two-actual-ideal-sections-and-finite-steinberg-jet.md). The passage from geometric points to optimal embeddings uses Cornut–Jetchev, [*Liftings of Reduction Maps for Quaternion Algebras*](https://webusers.imj-prg.fr/~christophe.cornut/papers/liftings.pdf), §4.4 and §4.10, Corollary 4.1 and Remark 6. In particular the geometric supersingular points, both members of each conjugate embedding pair and both actual \(389\) orientations are all counted.

An arbitrary linear lift is sufficient for this one coefficient. A statement about all Fourier coefficients or all \(p\)-adic digits requires the separate paired-flag construction; this coefficient identity alone does not supply nonvanishing.
