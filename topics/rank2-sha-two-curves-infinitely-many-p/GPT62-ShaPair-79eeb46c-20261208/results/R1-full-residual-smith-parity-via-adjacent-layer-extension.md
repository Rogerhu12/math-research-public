# R1 — Full residual Smith parity by the adjacent-layer Selmer extension

**Proved intermediate result, not horizontal nonvanishing.** The actual residual Smith exponents in the finite auxiliary Selmer presentation satisfy an even-multiplicity constraint throughout the full group ring, including the last interval invisible to all primitive character specializations. This uses a new finite-module extension instead of invoking a skew-Hermitian structure on a derived complex or asserting that arbitrary coefficient quotients are Tate modules of abelian varieties.

## 1. Actual inputs and statement

Fix either original E_d, d=137,219, an eligible sufficiently large odd study prime p (ordinary or supersingular), and a good inert auxiliary q with p^j exactly dividing q-1. Put n=p^j, k=F_p, G=C_n, R=Z_p[G], A=k[G]. Use the actual usual minimal presentation D_R of the compact Selmer dual over the degree-n subfield of Q(zeta_q). The arithmetic inputs are 93e06dda R3 §2 (ordinary) and b9d42e7c R2 §2 (supersingular), and the compatible presentation and base-change proof c72838c0 R1 §§1–2. All these are registered inputs, not independent newly proved arithmetic comparisons. Write D=D_R mod p. If g generates G then w=g-g^(-1) is a parameter in A, since it is (g-1) times a unit with constant 2. Thus A=k[w]/w^n with involution bar(w)=-w.

Let nu_1,...,nu_t be the actual Smith exponents of D over A (zero entries denoted n). Minimality gives 1<=nu_i<=n. We prove for every positive even a<n that

$$
m_a=\#\{i:\nu_i=a\}\equiv0\pmod 2.
$$

This improves the primitive truncation route: the latter observes indices strictly below e_j=(p-1)p^(j-1) only. The conclusion here also holds for e_j<=a<n. No determinant nonvanishing, finite ground primary or bound on the largest Smith exponent is assumed.

More generally for every 1<=a<n we construct a canonical nondegenerate form on an explicitly specified quotient of a Selmer group for a coefficient quotient of the *same* actual complex. Its dimension is m_a; it is alternating for even a and symmetric for odd a.

## 2. Coefficient Selmer functor on the fixed auxiliary complex

Set A_b=A/(w^b), V_b=E_d[p] tensor_k A_b for 1<=b<=n, and A_0=V_0=0. The action is the actual diagonal Galois action from the fixed auxiliary field; all A-linear coefficient maps induce Galois maps. Use on V_b the conditions induced by the fixed usual cone: at p the image of its rank-one local term after tensoring with A_b, at q and old bad primes zero, elsewhere unramified. These are intermediate finite-module conditions; the assertion about them is a statement about the residual exponents of the actual usual presentation, not a new usual-Sha criterion.

Here are the required verifications for the Selmer functor and local duality. At p, the full local complex of the induced module is R^2[-1], since the ground residual cohomology is concentrated in degree one of dimension two; the actual compact Kummer module is primitive free rank one and projects to the ground Kummer line. For ordinary primes this follows from the split formal line and nonanomalous local calculation in 93e06dda R3 §2; for supersingular primes it is exactly b9d42e7c R2 §2's integral normal-basis calculation and primitive local map. Its quotient is free rank one. Derived coefficient comparison (R3 §2) gives the full local H^1 on V_b as A_b^2 and the induced local line as A_b, functorially for every A-linear map of the coefficient modules used below. Indeed bounded finite free models for full local complex and rank-one term compute this tensor comparison, including nonflat quotients; the natural cochain comparison is the same finite free resolution argument there. Thus the local conditions at p form an exact sequence for each short exact sequence of coefficient modules in the proof.

Equip V_b with the perfect Galois-equivariant pairing
$$
h_b(x\otimes u,y\otimes v)=e_p(x,y)[w^{b-1}](u\bar v)
$$
where the Weil pairing is written additively in mu_p. The coefficient functional is perfect on A_b: a nonzero element of valuation c pairs nontrivially with a monomial of degree b-1-c. The sign of h_b under exchange is (-1)^b, because e_p is alternating and conjugation on the top coefficient has sign (-1)^(b-1). The tautological G-action preserves u bar(v), so these pairings are Galois-equivariant.

The p-local line is its own annihilator for h_b. To verify this without assuming that V_b is an abelian variety's full p-torsion, first take b=n. The actual local Kummer line is self-annihilating by usual Tate duality under Shapiro using coefficient of the identity on A (and the Weil pairing). More strongly the A-valued local cup on this line is zero: multiply one input by every element of A, still in the Kummer line, and use perfectness of the coefficient-of-identity functional on A. The A-valued cup is induced by the representation pairing e_p(x,y)u bar(v) with values in A(1). Local invariant H^2(Q_p,A(1))=A is functorial by tensoring the invariant over k. The A-valued cup projects to the analogous A_b-valued cup by coefficient quotient and functoriality of cup products; the local line surjects onto the A_b-line. Applying the top-coefficient functional gives isotropy for h_b, and the dimensions b and 2b give self-annihilation by local Tate duality.

At q and the fixed bad places the full residual local cohomology is zero on every V_b by filtration with quotients E_d[p] and the vanishing in R3 §1, R5 §2. Elsewhere outside p and the listed places the representations are unramified. Unramified H^1 is self-annihilating under local Tate duality, since the residue characteristic is different from p and the cup of unramified classes is zero. It has half the dimension for a self-dual module: H^1_ur has dimension H^0 (the dimension of Frobenius coinvariants equals that of invariants) and the Euler characteristic and local duality give total H^1 dimension twice H^0. For exactness of these local conditions in a short exact sequence of unramified modules, unramified H^1 is the Frobenius coinvariant functor and hence right exact; the preimage of the middle unramified condition in the first full H^1 is unramified, since restriction to inertia with its trivial action is a Hom group and is injective on coefficient inclusions. At the real place modified cohomology is zero (p odd). This verifies the exactness and orthogonality conditions for the finite Galois module category of Morgan–Smith below.

For each b, the Selmer group S_b of V_b with precisely these conditions is naturally H^1 of the base-changed actual complex. At the listed places the local H^0 error is zero by the preceding vanishing and at p by the free local model; the outside unramified conditions are the same as those of the fixed cone. All global H^0 vanish by the filtration and E_d[p](Q)=0. In particular S_b=ker(D mod w^b:A_b^t -> A_b^t). These identifications are functorial for the coefficient maps: the comparison is formed by tensoring the same complex and the same local map, not by choosing independent generators at different b.

## 3. The adjacent-layer extension

Fix 1<=a<n. There is the following exact sequence of coefficient modules:
$$
0\longrightarrow A_a\xrightarrow{i}A_{a+1}\oplus A_{a-1}
\xrightarrow{r} A_a\longrightarrow0,
\qquad i(x)=(wx,x\bmod w^{a-1}),\quad r(y,z)=y-wz\bmod w^a .
$$
Both maps are well-defined and A-linear. Multiplication by w into A_{a+1} is injective on A_a, r is onto by its first coordinate, ri=0, and dimensions then give exactness. Tensoring with E_d[p] and equipping the terms with the conditions in §2 yields an exact sequence of Selmerable modules (Morgan–Smith's exact structure requires precisely the image and preimage conditions checked there).

Write h_M=h_{a+1} direct-sum h_{a-1} for the middle pairing (omitting A_0 when a=1). It has sign -epsilon where epsilon=(-1)^a is the endpoint sign of h_a. The identity
$$
h_M(i(x),(y,z))=h_a(x,r(y,z))
$$
holds: on coefficient pairings, the w in the first component of i lowers the top extraction by one, and the minus w in r contributes plus w after conjugation, giving exactly the second top extraction. This calculation is valid at a=1 with the second term absent. Consequently, writing lambda(x)=h_a(x,-) and lambda_M similarly, we have lambda_M i=r^vee lambda and i^vee lambda_M=-lambda r. All are morphisms of Selmerable modules by the verified local self-annihilation. The three vertical maps (lambda,lambda_M,-lambda) give an isomorphism of this extension E with its Cartier-dual extension.

Use A. Morgan and A. Smith, *The Cassels–Tate pairing for finite Galois modules*, Theorem 1.3 (arXiv:2103.08530; see also their published *Field change for the Cassels–Tate pairing and applications to class groups*, Research in Number Theory 10 (2024), 61, §2.2.2, equations (2.3),(2.5)). The pairing CTP_E has left radical r(S_{a+1} direct-sum S_{a-1}), and the duality identity interchanges the inputs when passing to E^vee with no minus sign. Naturality for the above morphism, with bidual evaluation beta and lambda^vee beta=epsilon lambda, gives for B(x,y)=CTP_E(x,lambda y):
$$
\epsilon B(x,y)=CTP_{E^\vee}(-\lambda x,\beta y)=-B(y,x).
$$
Thus B has exchange sign -epsilon=(-1)^(a-1). Its values are p-torsion in Q/Z and we can identify that target with k. Its right radical equals its left radical by this symmetry. Hence
$$
S_a/r(S_{a+1}\oplus S_{a-1})
$$
carries a perfect k-valued pairing, alternating if a is even and symmetric if a is odd. This is a form on an actual coefficient functor of the usual complex, not an arbitrary model for its ranks.

## 4. Dimension and the complete parity theorem

Smith reduction of D over A can be applied simultaneously to all its coefficient quotients and commutes with i,r (these are scalar coefficient maps). It suffices to calculate on a single diagonal w^nu, where nu=n denotes a zero entry. The kernel over A_b is w^max(b-nu,0) A_b.

If nu<a, then nu<=a-1 and w times the kernel over A_{a-1} maps surjectively to w^(a-nu) A_a, which is the kernel over A_a. If nu=a, the first kernel over A_{a+1} is w A_{a+1}; the second kernel is all A_{a-1}, and r of both kernels is exactly w A_a, of codimension one in the endpoint A_a. If nu>a, then nu>=a+1 and the first kernel is the full A_{a+1}; its projection alone surjects onto the full endpoint kernel. These calculations include the zero diagonal and the endpoint a=n-1. Hence the above paired quotient has dimension exactly m_a.

For even a it is a symplectic k-space, forcing m_a even. This proves the announced constraint for all observable exponents of the actual full finite ring, including e_j<=a<n. In particular, if F_b=dim_k S_b, F_0=0, then every even a<n satisfies
$$
2F_a-F_{a-1}-F_{a+1}=m_a\equiv0\pmod2 .
$$
Equivalently the residual filtration jumps F_b-F_{b-1} at adjacent b=a,a+1 have equal parity for even a. No restriction at the unobservable exponent n (which is odd) is claimed.

This is stronger in range than applying the primitive trace-kernel pairing to c72838c0 R1's truncation at e_j. The construction of the adjacent-layer extension is the new ingredient: its two middle summands fit in the same A even when 2a>n, unlike the usual extension A_{2a} of A_a by itself. It neither assumes a rank-zero primitive factor nor requires passing to a different auxiliary q. It does not prove anything about nonzero original quadratic coefficients as p varies. Both main goals remain open in this work.
