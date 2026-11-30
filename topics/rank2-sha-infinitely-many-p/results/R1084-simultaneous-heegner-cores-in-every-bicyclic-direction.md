# Simultaneous actual Heegner cores for every direction of an elementary bicyclic field

**会话核验：2026-11-30。** 本文循环全格输入是[精确压缩与真实整范数](R1084-exact-degree-cyclic-compression-integral-norms-and-full-lattices.md)。根核全部 p+1 个原导子同时演化、两符号的实际 Chebotarev 读数及共同深度；附后的真正 p 位分裂条件与先前循环输入保持一致。本结论不把任一缺导子角色当作全导子角色。

Fix E=389a1, K=Q(sqrt(-7)), and the original oriented split-389 modular parametrization and ring-class points P_n. Take a sufficiently large nonanomalous good ordinary p with full p-adic image. Use the actual usual finite Selmer groups H(n,b) on E[p^b] over K with the finite condition replaced by the transverse condition exactly at the primes of the squarefree inert conductor n. Write T_K for the compact usual Selmer group and M_F=E(F) tensor Z_p. Let Y be any primitive positive compact class and y=Y mod p. Put t=max(d_+-1,d_-), where d_+,d_- are the starting residual sign dimensions. Here d_+ is even and d_- odd, and t is odd. All the ordinary core rigidity, full ring-circle norms and local faithful twists used below are those of the already proved cyclic Heegner compression theorem, with the true unaveraged Artin sums and delta=0.

## 1. All the conductors at once

Choose m>=1. Let L be any odd positive integer such that s=pL>=t. Fix A sufficiently large that A>=2m-1, A>=(s+1)m, and A(p-1)>s. Let G be a two-dimensional F_p vector space. There is a squarefree conductor Q and a quotient Gal(K[Q]/K) -> G whose local inertia at exactly L primes maps onto each of the p+1 lines H of G. Fix generators arbitrarily for these complete local circles and choose any one nonzero image on the indicated line for each generator. For each H let Q_H omit from Q just the L primes with image in H. Then

    H(Q_H,1)^+ = F_p y,         H(Q_H,1)^- = 0,
    H(Q_H,m) = (Z/p^m) Y_m

for every H. Every selected q has rational Frobenius c on E[p^A] up to conjugacy. In particular both a_q and q+1 are divisible by p^A. The assertion holds however large t is relative to p.

Proof. Process in any fixed order the (p+1)L labels, a label being an inertia line for one new, distinct rational prime. Maintain the p+1 actual intermediate conductors, one for each eventual quotient G/H. At a label J the degree-p characters killing J acquire no new conductor. Each of the other p conductors acquires the same new q. Require loc_q(Y_m)=0 throughout. This keeps Y_m globally in every current modified group, including at all previously selected primes.

For each affected positive residual group of dimension >1 choose a class outside F_p y. For each affected nonzero negative group choose one nonzero class. There are at most p such requirements per sign. Among all linear functionals on the positive span killing y, failure to detect any specified positive choice is a proper linear hyperplane. On the negative span the corresponding hyperplanes are also proper. No union of at most p proper linear hyperplanes contains an F_p-vector space. Indeed, inside the complement of one hyperplane, each other distinct hyperplane covers just (p-1)p^(d-2) of the (p-1)p^(d-1) vectors when d>=2. The case d<=1 is immediate. Choose a detecting functional in each sign separately.

Here these are arithmetic evaluations, not independent formal tests on arbitrarily identified local spaces. Over K(E[p^A]) the joint cocycle translations for any basis of the indicated residual spans together with y fill the direct sum of their copies of E[p]. The image is a submodule of a sum of copies of the absolutely simple natural module. A proper submodule would give a scalar linear dependence on the coefficient kernel, hence on G_K by inflation and the central -I. The same argument and Nakayama give the translations on the single primitive coordinate Y_m at full precision. Starting with a residual choice making Y zero, multiply a lift of a translation by p to correct its Y_m-value in pE[p^m] while fixing all residual coordinates. Fix a complex conjugation c and use a rational Frobenius representative c times the resulting element of the coefficient kernel. Its square at the inert place of K performs 1+c on positive vector values and 1-c on negative values, up to the common choice of side of multiplication. These maps surject onto their prescribed sign lines since 2 is invertible. Chebotarev in the actual finite joint cocycle field gives the required new q, avoiding all earlier primes. Requiring c on E[p^A] specifies the matrix congruence, not an element c of G_K.

At each affected vertex the two self-dual local lines flip. In the positive sign dimension d>1 drops by one, and dimension one increases to two because its only class y has local value zero. In the negative sign positive dimension drops by one and zero increases to one. Other vertices do not change. Each final vertex is affected exactly s times. Starting from d_+, d_-, these rules give (1,0) at the last step since s is odd, s>=d_+-1 and s>=d_-. The opposite signs never had to share one residual evaluation functional.

The true higher-precision structure at a residual core gives a cyclic H(Q_H,m) of order p^m. The primitive Y_m lying in it has order p^m and so generates it. The ordinary raw Kolyvagin rigidity gives the class of the full multiplicative derivative D_(Q_H) equal to a unit times Y_m. The local class groups form a product since h_K=1 and the only units are +/-1. Thus the chosen quotient to G exists. For any nontrivial character of G with kernel H, its conductor in this construction is exactly Q_H. At every q|Q_H its local order is exactly p. The points used to read it are P_(Q_H), not P_Q. Passing all omitted primes out of P_Q by norm would instead multiply by the product of their actual a_q and lose the primitive reader.

## 2. The realized spectra and the integral base-change bounds

Let U be the field of the quotient and C_H=U^H. Every one of the p+1 degree-p fields C_H is the cyclic full-support quotient of the actual conductor Q_H. The centered exact raw-core theorem, applied separately to these actual conductors with the same m and with degree p, yields a compact v_H with cor_(C_H/K) v_H=Y, together with

    T_(C_H) = Z_p[G/H] v_H direct sum res T'_K.

Every one of the p^2-1 individually specified nontrivial characters has a non-torsion complete Heegner eigenpoint (ordinary faithful twist over K of rank one and entire p-primary Sha zero). The rational dimension of each of T_U and M_U is therefore the respective base dimension plus p^2-1. Indeed the nontrivial rational characters form p+1 separate cyclotomic packets, each occurring once on the appropriate cyclic field. The equality of rational character spaces with those invariants follows on compact Selmer groups and points by restriction and norm after inverting p.

If Y=P is a true primitive completed point, each v_H is a true point and

    M_(C_H) = Z_p[G/H] v_H direct sum res M'_K.

If Y has primitive Tate-Sha image x, then instead

    M_(C_H) = I_(G/H) v_H direct sum res M_K.

All occurrences of the base and the points here are in the same U via the actual restrictions. Without any saturation assumption one has, for points and separately for compact classes,

    p M_U subset sum_H res M_(C_H),    p T_U subset sum_H res T_(C_H).

Indeed sum_H N_H = p*1+N_G in Z[G], including the full constant norm with coefficient one. Taking each genuine norm then restricting back to U proves both inclusions. In particular the quotient by the sum of the complete cyclic packets has exponent at most p. This does not identify the quotient with zero or give a simultaneous top of norm Y from U.

For true P, the restriction of the p-primary Weil--Chatelet group from K to each C_H is injective by the cyclic point lattice. Consequently the kernel of restriction from K to U is killed by p: for any class in the latter kernel, corestrict from U to C_H and use [U:C_H]=p. The same assertion holds for the whole usual Sha. For primitive non-Mordell--Weil Y the corresponding bound is that p times this kernel is contained in the one cyclic subgroup generated by x_1 in the p-primary Weil--Chatelet group of K, since this is the exact restriction kernel of each C_H individually. The element x_1 itself capitulates in every C_H. These statements concern the original classes; they provide no additional disappearance or persistence over the bicyclic field at order p without a further argument.

## Keeping the actual study-prime splitting throughout

When p splits in K, choose a generator b of one prime above p and adjoin mu_(p^D) and (b/bar b)^(1/p^D), using D=1 here or the prescribed higher coordinate depth. Over the full coefficient field its remaining radical group is a subgroup of mu_(p^D), with cyclotomic conjugation because b/bar b lies in K. A lift of a residual scalar u in F_p^times with u not in {1,-1} acts on each residual radical layer by u^2, on matrix-congruence and cyclotomic-congruence layers by 1, and on each natural cocycle/Kummer translation by u. The three weights are distinct. Thus adding these radicals removes no natural simple quotient from the joint translation space; the protected full-depth coordinate remains surjective by Nakayama. In the version freezing an old point packet, first quotient by the genuine old point coordinates and apply the same argument to the remaining natural quotients. Prescribe the same actual complex conjugation on the radical field, with the selected root on the unit circle. At the new rational prime its reduction is inverted by Frobenius, so the root itself lies in the norm-one circle and b/bar b is a p^D-th power there. The two actual p-prime Artin symbols therefore vanish in the whole chosen quotient. This can be imposed at every step of the construction without changing its signed hyperplane avoidance.
