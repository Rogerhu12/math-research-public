# Successive genuine divisions up to the first nonzero integral coefficient of n/y^(p-1)

**已证明（2026-11-30）。** 同一原真混合点可沿实际 $t$-除法做到 $p-2$ 层：若过程中每个指定 $K$-下降均为通常类，则原 $z_0$ 的范数障碍被 $p^{m-1}$ 杀掉；否则出现明确的原 ramified WC 类。结论保留该二择，不把局部奇异支省略。

Continue [the original two-axis division](R1084-the-original-mixed-two-axis-division-and-fixed-bottom.md) and [all finite first tests](R1084-the-original-one-axis-norm-class-and-all-finite-first-tests.md), using [the same original mixed lattice](R1084-the-original-integrated-orbit-and-exact-mixed-point-lattice.md). Source checkpoint: 272f93ddc43fe9f56a3c7e4ce1c604e16fa6b94641a8c692dc8f44c3fbecdd44. The compact $v_0,v_1$ remain Selmer vectors; every asserted division below is separately paid in the actual point lattice.

Continue the same integrated two-block construction with the exact full finite tester theorem. We work at n=p^m, p>=5, with the notation of the previous divided-point result. There is the following quantitative alternative on the original K. Either one of a specified finite sequence of original classes has nonzero singular localization at an actual R0 or R1 prime and nevertheless splits over U, or the calibrated one-sided norm defect delta(z0) has order dividing p^(m-1), strictly improving its original bound p^m. The argument does not assert that the singular alternative cannot occur or identify a ramified class with an element of the usual Sha.

For consistency choose the high-precision one-sided point z in ker N_s and set the mixed integral lift exactly Z=yz. This is available since z is congruent to xw_L to arbitrarily prescribed finite depth; the entire mixed-index theorem holds for any such Z. Fix the genuine generator z0 by N_t z=x z0 as before. Let W=(Z/n)[s]v0 in the finite t-bottom over C0, and write z0=x e(s)v0 for a unit e in R'_s=Z_p[s]/(N_s). Lift e and its inverse to units of the group ring when needed; a unit of the local quotient has a lift with unit augmentation and is therefore a unit of the original local group ring. Put D_t=sum i t^i, y=t-1, U_s=(N_s-n)/x, U_t=(N_t-n)/y. The previous exact point Q=U_sU_t Z/n belongs to M_mix. The bottom map theta on ker N_t M_U satisfies

    theta(Z)=-x z0,        theta(Q)=c theta(g),        theta(g)=-res X2_n,

where g=yv1 is the pure second-axis generator and c is the calibrated unit. The first identity follows integrally at coefficient n from y D_t=n-N_t and N_t z=x z0. For any s-fixed finite bottom, write a for its unique original K-descent. If a is usual then it belongs to the span of X1_n,X2_n as proved before (the whole Sha plane, R1 point gauges, and the unit pairing of v0 against res Z). Every bottom supplied by a point of the true t-norm kernel belongs to its divisible x_t-socle. In particular the first pairing vanishes on it; the same remains true after subtracting z0 times any scalar, since the preceding all-finite tester theorem proves the first pairing of z0 against every bottom vanishes. This observation will be used only for the last s-fixed class, when it need not be known yet to be divisible.

Choose a particular mixed supplier for X1_n. In the polynomial ring put K_s=(N_s-n-binom(n,2)x)/x^2 and let

    Q1=-e(s)^(-1) K_s Z.

Modulo n, x^2 K_s=N_s; the preceding formula for theta(Z) gives theta(Q1)=N_s v0=res X1_n. There is a second, distinct identity in the genuine integral lattice. Since y Q=-U_s Z and x K_s=U_s-binom(n,2),

    x Q1 /y = e(s)^(-1) Q + e(s)^(-1) binom(n,2) Z/y.            (1)

The last term is integral, since n/y belongs to R'_t. In fact it is a polynomial multiple of Z; its theta belongs to xW, as theta(Z)=-x z0. The first term's theta is the corresponding unit times res X2_n, because this label is s-fixed and e has unit augmentation. Thus theta(x Q1/y) modulo xW is an exact order-n multiple of res X2_n. Its independence from W follows already from the free regular plus base complement in the C0 compact lattice and the finite-coefficient injection. Identity (1) uses the true source calibration z0; it is not a particular choice of splitting of the bottom group.

Start with the genuine P1=(Q-cg)/y already constructed. It satisfies x P1=n Z/y^2 and belongs to ker N_t M_U. Inductively, for 1<=k<=p-3, assume P_k is a point in this true lattice and

    xP_k=n Z/y^(k+1).

We know n belongs to y^(p-1)R'_t from the integral norm polynomial. Therefore xP_k/y is an integral R'_t-multiple of Z for all these k. It follows that theta(P_k) is s-fixed and descends to an original a_k. If it is not usual, its WC image is the announced nonzero ramified class split by U. Otherwise write its bottom as r res X1_n plus a scalar multiple of theta(g). Subtract rQ1 and u g for the appropriate u, and divide by y using the equality of the full bottom classes:

    P'=(P_k-r Q1-u g)/y in ker N_t M_U .

For every such P' the full-tester theorem says x theta(P') belongs to xW. On the other hand theta(xP_k/y) belongs to xW, because xP_k/y is an integral polynomial multiple of Z and the t-action is trivial on its bottom. Also xg=0, and (1) has order exactly n modulo xW. Computing x theta(P') therefore forces r=0 mod n. We may choose zero as its lift and set P_(k+1)=(P_k-u g)/y without any correction involving X1. This preserves xP_(k+1)=n Z/y^(k+2) exactly. In particular the procedure is on actual U-points at each step and every s-fixed label before the endpoint which is usual is a multiple of res X2_n. The c-sign of an arbitrarily chosen integrated lift is not needed for this conclusion.

If all these steps continue, P_(p-2) belongs to ker N_t M_U and

    xP_(p-2)=H(y) Z,           H(y)=n/y^(p-1) in R'_t.

For the augmentation H(0) modulo n write the equation N_t(y)=n A(y)+y^(p-1) B(y)=0, where A uses the initial terms of degrees 0,...,p-2, A(0)=1, and B(0)=binom(n,p). Then H=-B/A, so

    h=H(0) = -binom(n,p) mod n,       v_p(h)=m-1.

Here evaluation at y=0 on R'_t means evaluation in Z/n, since N_t(0)=n. The valuation follows from binom(n,p)=(n/p)binom(n-1,p-1) with the last factor 1 modulo p. For m=1 the same polynomial expression applies, including B(0)=1.

It follows that x theta(P_(p-2))=-h x z0. Thus theta(P_(p-2))+h z0 is s-fixed. Its unique K-descent has usual conditions away from R0,R1 and is transverse at R1. Its restriction to U is an actual n-Kummer: theta(P_(p-2)) comes from a point of the t-kernel, and z0 itself is a genuine C0 point. If it is not usual over K the stated singular alternative again occurs. If it is usual, its image in Sha(K) lies in the full split plane; its positive point component vanishes by the actual R1 gauges, and its possible Z coefficient vanishes by pairing against v0. Indeed theta(P_(p-2)) is divisible-bottom and z0 pairs to zero against v0 by the genuine all-finite result. The descended class is therefore in the span of X1_n,X2_n. Each of these two labels comes from an actual mixed t-kernel point, respectively Q1 and Q. We conclude that h z0 itself belongs to the genuine divisible t-socle furnished by points.

For the last norm deduction let T in ker N_t M_U supply that bottom. The finite n-Kummer of res(h z0) over U equals that of D_t T. Hence h z0-D_t T is divisible by n in M_U itself. Its quotient has t-norm h z0 because N_t D_t T=0. Thus h z0 is a genuine global U/C0 point norm. Since h is p^(m-1) times a unit in Z/n and n z0 is always a norm, also p^(m-1) z0 is such a norm, as claimed. No local-to-global norm principle has been presumed. At m=1 this branch is actual full normhood of z0. Even that branch is compatible with the original coaugmentation model and does not in itself contradict the bad usual-Sha hypothesis.
