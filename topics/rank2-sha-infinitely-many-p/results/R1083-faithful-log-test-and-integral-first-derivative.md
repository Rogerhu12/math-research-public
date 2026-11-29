# R1083：真faithful椭圆对数检测与整首导本原判据

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-29。

**本条结论已核清，主目标未完成。** 选辅助ℓ全裂L而生成Q(µp^b)的Frob，使Φp^b不可约，单个有理点的faithful log检测真实点。原integral Kummer饱和，M0=kerN为O[ζp]自由，bq=0当且仅当X∈(s−1)M0；复/ℓlog非零不足以去除此整可除性。

Let K=Q(i), let E be 389a1, let p be a sufficiently large odd rational prime and let L/K be the anticyclotomic cyclic ring-class subextension of degree n=p^b at a good inert auxiliary prime q distinct from p. Write C=<s>=Gal(L/K). Actual projected Chow points have rational coefficients in §1; denominators may be cleared before applying the test. The given p-adic integral cohomology lattice, including its chosen comparison with the Tate module, is retained in §2.

## 1. One faithfully detecting auxiliary place

Take a fixed auxiliary number field F (for instance the normal closure of fixed tame marking and coefficient fields), and exclude its ramified primes from p. The field LF is unramified at p: so are K and this ring-class extension, once p is outside the fixed conductor. Every nontrivial subextension of Q(mu_n)/Q is ramified at p, since p is totally ramified in the whole extension. Thus the intersection of the normal closure of LF and Q(mu_n) is Q. Chebotarev gives a positive density of rational primes l, distinct from all displayed conductors and p, splitting completely in the first field and mapping to a generator in the second. One may impose good ordinarity for E: the bad primes are finite, and the supersingular primes of a non-CM elliptic curve over Q have density zero by Serre. Fix a place above such an l and an embedding into Q_l^alg. All coordinates of L and of F land in Q_l. The cyclotomic polynomial Phi_n has full degree over Q_l, since at l it is unramified and the residue Frobenius cyclically generates the full Galois group. The assertion of full degree after adjoining an auxiliary p-dependent field would require the same disjointness argument for its normal closure.

For X in E(L), set a_j=log_E,l(s^j X) in Q_l, using the same rational Néron differential at the fixed place for all j. Multiplying through by an integer extends the argument to E(L) tensor Q. For a primitive n-th root z the following are equivalent:

1. sum_{j=0}^{n-1} z^j a_j=0.
2. For each 0<=i<p^(b-1), all a_(i+hp^(b-1)), 0<=h<p, agree.
3. For every such i, all corresponding conjugate points agree in E(L) tensor Q.
4. The faithful rational C-isotypic component of X is zero.

Indeed the degree <n polynomial with coefficients a_j is divisible by the minimal polynomial 1+T^m+...+T^((p-1)m), m=p^(b-1). Its quotient has degree <m, so comparison gives exactly (2). The kernel of the normalized logarithm on E(Q_l) is torsion: multiplication by the finite index of a sufficiently small formal subgroup puts a point in a group on which the logarithm is injective. This gives (2) iff (3), including ordinary points outside the formal group. The kernel of s^m-1 on E(L) tensor Q is exactly the direct sum of the rational C-eigenspaces of order dividing m. This proves (4). The argument also gives a literal comparison for X,Y in E(L) tensor Q when the proposed multiplier is in Q(z). Represent the multiplier by a rational polynomial in s or s^(-1), according to the Fourier-evaluation convention, and apply the test to the resulting single rational point. For an arbitrary number-field linear combination, the numerical values a_j in Q_l do not give injectivity on F tensor E(L); no such injectivity is used. If a proposed ratio lies in F(z) rather than Q(z), one must prove the algebraic-ratio relation separately, for example with the analytic subgroup theorem.

## 2. Primitivity detected by the actual order-p derivative

Now b=1. Take a finite unramified coefficient extension O of Z_p. Set M=(E(L)/torsion) tensor O. Assume E(L)[p]=0, as holds for all sufficiently large p here: the mod-p representations of this E contain SL_2(F_p), whereas the Galois closure of L/Q is solvable. A nonzero invariant vector would force the normal image of G_L into a point stabilizer, excluding SL_2(F_p). Integral Kummer theory embeds M as a saturated submodule in H^1(L,T_p E tensor O). Indeed the Kummer sequences at the powers p^j give cokernel inside the inverse Tate module of H^1(L,E). This inverse Tate module is torsion free: if p(v_j)=0 in every component, the compatibility v_j=p v_(j+1) forces every v_j=0. The finite free base change to O preserves this result. Hence any actual integral class whose rational image lies in the rational Kummer span of the particular global points comes from M. This does not identify any uncomputed rational AJ comparison or its multiple.

Write N=sum_{j=0}^{p-1}s^j, D=sum_{j=0}^{p-1}j s^j, and M_0=ker(N|M). This kernel is a module over O[z]=O[C]/(N), with z acting as s, because N annihilates it. The ring is a DVR, as Phi_p(1+T) is Eisenstein over the unramified O. The torsion-free O-module M_0 is torsion free also over this DVR: every nonzero element of the DVR divides some power of p. It is therefore finite free over O[z].

Take the chosen physical integral X in M_0, with completed Kummer class as above. Suppose the Euler-system descent supplies b_q in H^1(K,E[p] tensor O/p) whose restriction to L is the reduction of D applied to this particular Kummer class. Restriction to L is injective by E(L)[p]=0 and inflation-restriction. Consequently
```
 b_q=0   iff   D X belongs to pM   iff   X belongs to (s-1)M_0.
```
For the first equivalence use the saturation just proved or the mod-p Kummer injection. To see the second, use (s-1)D=p-N and ND=(p(p-1)/2)N. If DX=pY then NY=0 follows from pNY=NDX=0 and O-torsion-freeness; applying s-1 now gives (s-1)Y=X. Conversely D(s-1)Y=pY for Y in M_0. This is a criterion in the full trace-zero MW lattice. Replacing that lattice by M in the right hand side changes the condition.

If c is complex conjugation and cX=-X, let u be the inverse of 2 modulo p. Delta=s^u-s^(-u)=(s-1)s^(-u), so it acts injectively on M_0 and generates the same maximal ideal on that module. In the case b_q=0, the unique Y in M_0 with Delta Y=X satisfies cY=Y, since c Delta c^(-1)=-Delta. If M_0 has positive rank greater than one, the equivalent rank-one statement uses the saturated line M_0 intersection Frac(O[z]) X. If X=0 the criterion remains valid without choosing a line. If the p-integral class was originally known only as a Q_p-linear combination of MW points, §1 does not turn that p-adic combination into a rational point. Both tests apply to a common X only when its rational-coefficient source is established.

These statements reduce the desired nonzero derivative to primitivity of the actual norm-zero point. A nonzero faithful component exhibits non-torsion and leaves its divisibility by z-1 open. In particular a nonzero logarithm, a nonzero complex height, and nonvanishing at infinitely many nontrivial finite characters do not settle this primitivity condition.
