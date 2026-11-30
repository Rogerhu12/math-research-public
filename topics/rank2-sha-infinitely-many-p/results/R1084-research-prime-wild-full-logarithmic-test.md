# R1084：原分歧导子p场的完整低精度对数判据

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

**原局部等价判据已证明；主目标未完成。** 完整norm强迫原点形阶至少3；随后在真正二面体分歧场内求J的逆，并保留e=p对数格的分母项，得到由完整原log至w^(p+2)决定的唯一Fp标量W。W非零足以经全域桥得到通常全Sha[p∞]有限，尚未证明无穷p上的W非零。

Use [the ramified global derivative](R1084-research-prime-wild-ring-class-sha-criterion.md) and its notation. Write K_v=Q_p(sqrt(-p)), L for the unique completion of F_p at v, and sigma for its order-p Artin generator. The ramified maximal-order prime is principal, so the unramified part of the full Hilbert class packet is completely split at v. The ring norm quotient at p is (O_K/p)^x/F_p^x, totally ramified with conductor exponent two: its defining kernel contains 1+pO_K=U^2 but not U^1. Thus L/K_v has the single lower break one. Over Q_p it is a totally ramified dihedral extension of degree 2p. Let c be any reflection induced by the chosen complex conjugation and write Lplus for its degree p fixed field. The residue fields here are all F_p.

After a unique half Artin shift of the whole point and multiplication by a bounded integer prime to all large p, the full source P=X_p satisfies cP=-P, N_sigma P=0 and P is formal at v. Indeed the 389 orientation supplies the fixed Artin shift, the horizontal old norm is torsion by Gross-Zagier over K of degree two (a uniform quadratic torsion bound suffices; alternatively disregard its prime-to-p torsion in the p-adic completion), and c acts identically on the residue so the reduction of an anti point is 2-torsion. Multiplying by 2 kills it. All of these changes preserve p-divisibility of D_p P. A p-primary torsion point over L is impossible: on ordinary E[p] the inertia characters are 1 and mod p cyclotomic; the only possible fixed line would give an etale point in E(F_p)[p], which is zero since a_p!=1. On the formal line mu_p times an unramified character, inertia is nontrivial because p-1 does not divide 2p. Thus one can test divisibility by injection into formal logarithms. Also E(F_p)[p]=0 shows that any divisor of a formal point by p must itself be formal.

Choose a uniformizer w of L with cw=-w; starting with any uniformizer, (w-cw)/2 is again a uniformizer since tame inertia of order 2 acts on the cotangent line by -1. Put z=w^2, a uniformizer of Lplus. Write sigma w=w+bw^2 mod w^3, with b a nonzero residue. If t is the Neron parameter on E at the origin, for a formal point with t-coordinate u w^k+O(w^(k+1)), coefficients in F_p lifted to Z_p, the formal difference (sigma-1) has leading term kbu w^(k+1) whenever p does not divide k. The ordinary subtraction power series differs from the ordinary difference by a multiplicative unit equal to 1 modulo w. Denote a_p modulo p by H. The actual p-series on this model starts modulo p with H t^p, equivalently the coefficient of t^(p-1) in the invariant differential is H; these are the Cartier formula and the ordinary Hasse-Witt identity over F_p.

If t(P)=u w+O(w^2), expand the genuine formal-group norm
  N_sigma P=sum_(j=0)^(p-1) binom(p,j+1) (sigma-1)^j P.
The terms at 1<=j<=p-2 have valuation strictly greater than p, by the p-series. The j=0 term has coefficient H u^p at w^p, and the j=p-1 term has coefficient (p-1)! b^(p-1)u=-u. Hence (H-1)u=0 from the *full* norm. On the specified ray u=0. Once the formal order is at least two, cP=-P and c(w)=-w force its first nonzero order to be odd, hence at least three. The formal logarithm is an isometry at this depth since 3>2p/(p-1). In particular L0=log_E P belongs to w^3 O_L, is anti under c, and has trace zero to K_v. This is why an individual downwards CM line with nonzero tangent cannot substitute for the full class trace.

Define the anti difference J=sigma^((p+1)/2)-sigma^(-(p+1)/2). It is sigma^((p-1)/2)(sigma-1). Its kernel in L is K_v, and it interchanges the c-signs. Its restriction to Lplus has kernel exactly Q_p. The trace-zero anti space in L has dimension p-1 over Q_p, so there is a unique solution
  JY0=L0,       Y0=sum_(j=1)^(p-1) C_j z^j
with no constant in the power basis. All C_j belong to Z_p. In fact the leading valuation of J z^j is exactly 2j+1 for j=1,...,p-1, with leading coefficient a common nonzero b' times 2j; these valuations are distinct modulo 2p. Any C_j of negative valuation would yield an uncancellable valuation at most -1, impossible. To compute C_1,...,C_m modulo p one needs L0 only through w^(2m+1), by triangular substitution in these columns.

Put y=Y0-Tr_(Lplus/Qp)(Y0)/p. The trace is divisible by p: every nonconstant integral power z^j has trace divisible by p, by Newton and the Eisenstein polynomial. The trace from L to K_v of an element of Lplus is the same scalar. It follows that y is the trace-zero solution Jy=L0. In the trace-zero subspace, I D_p=p where I=sigma-1; therefore D_p L0/p is a sigma power of y. Since the log lattice is Galois-stable and p-primary torsion is absent,
  D_p P in pE(L)  iff  y in log_E E_1(Lplus).
For the descent to Lplus use log injectivity and c(y)=y. No unramified or transverse condition has been imposed on the descended global class.

Write the Eisenstein polynomial of z as
  z^p+p sum_(i=0)^(p-1) c_i z^i=0,
put A=-c_0 mod p, h=(p-1)/2. The extension L/K_v has different exponent 2(p-1), K_v/Q_p and L/Lplus are tamely quadratic, with different exponent one. The tower formulas yield different exponent 3(p-1)/2 for Lplus/Q_p. Computing v_(Lplus)(f'(z)) therefore gives
  c_1,...,c_(h-1) in pZ_p,  c_h a unit.
Indeed the term p z^(p-1) has valuation 2p-1; the other possibly smaller terms j p c_j z^(j-1) have respective valuations p+j-1 if c_j is a unit and are distinct modulo p. In particular z^p/p=A mod z^2 (p>=7).

In Lplus the logarithm is an isomorphism on the second formal filtration, since 2>p/(p-1). Write it as sum_(n>=1) B_(n-1)t^n/n with B_i integral and B_0=1. At the point with formal parameter z, only n=1,p survive modulo z^2: for n>=2 other than p, n-p v_p(n)>=2. The second coefficient in question B_(p-1)=H mod p. Thus log_E E_1(Lplus) modulo z^2 is the single F_p line with coordinates (HA,1) in the basis (1,z). This does not discard a fractional logarithmic term at the ramified place. For j<p, Newton's power-sum identities give Tr(z^j)/p = -j c_(p-j) mod p, since all the other contributions involve a multiple of p times a positive power trace divisible by p. The exact remaining local obstruction is therefore the single unaveraged test
  D_p P not in pE(L) iff
  W(P)=sum_(j=1)^(h+1) j c_(p-j) C_j - HA C_1 !=0 in F_p .
Its last coefficient (h+1)c_h is a unit and its preceding terms are part of the actual answer. The input is the whole class-traced physical L0 through degree 2(h+1)+1=p+2 in w. Both the local proof and the global implication hold without a general formula for the coordinates of the quasi-canonical points in their deformation discs. They do not on their own determine W(P), or establish that it is nonzero at infinitely many p.


## Normalization and logical scope

The actual field, the unique prime-to-$p$ trace and the global implication are fixed in [the preceding wild ring-class theorem](R1084-research-prime-wild-ring-class-sha-criterion.md). In the present local calculation $L^+$ means the degree-$p$ subfield fixed by the chosen reflection; it is not an unramified auxiliary field. The residue of its Eisenstein coefficients is used only after the different calculation.

The scalar $W(P)$ includes all the indicated lower coefficients. In particular the last nonzero coefficient of its linear expression does not prove that its value on the full CM trace is nonzero. The value of $P$ must still be supplied by the physical complete class packet, with the original $389$ flag.
