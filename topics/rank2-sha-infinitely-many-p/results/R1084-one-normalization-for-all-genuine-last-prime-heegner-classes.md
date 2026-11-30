# One common normalization for all genuine last-prime Heegner classes

**会话核验：2026-11-30。** 承接[原旧非 core 全深度](R1084-full-noncore-cyclic-layers-and-the-actual-norm-isogeny.md)及[完整 compact 格](R1084-full-norm-kernel-finite-quotient-and-compact-norm.md)。根实读 Howard Proposition 1.7.4 原证明，核 (F−a)(F²−1)=a−(ℓ+1)F 的真实 reduction 分子及共同 tame reciprocity 框；没有通过任意全局线性变换改造 raw 类。

Fix E=389a1, K=Q(sqrt(-7)), the true oriented 389 source, the bad-ordinary hypothesis and a positive rank-two protected plane P,X with P a true point and X a strict compact class of primitive image in Tate-Sha. Fix n=p^m. Use a previously selected old R with the entire modified Selmer group
```
 H(R,m)=(Z/n)P_m direct sum (Z/n)X_m direct sum (Z/n)Z_m ,
```
where Z_m is the protected negative compact class. The raw classes are Kummer descents of products of the actual full-circle derivative operators applied to the cusp-based conductor points. We prove a common base scalar for all last primes, including those that are not cores. The conclusion uses no global change of variables on a Galois representation to simulate a local comparison map.

Take the deep rational inert last primes l outside p, 389, 7 and R for which their Frobenius is conjugate to c modulo the chosen p^A, A>=2m-1. Choose for each such l a generator sigma_l of the true complete ring-class circle of order l+1. Use arithmetic residue Frobenius Fr_(l^2) over K and define U_l from the finite local group to the transverse local group at level n by
```
     (U_l y)(sigma_l)=(F_l-a_l)y(Fr_(l^2)).
```
Here F_l is the rational arithmetic Frobenius on E[n] in the same geometric localization used to evaluate both sides. The transverse group projects isomorphically to its singular quotient. There is a genuine local map, independent of the remaining conductor, with this formula: Howard, The Heegner point Kolyvagin system, Proposition 1.7.4, pp.1457-58, gives the exact unmodified equality for the raw classes and the reduction formula. More explicitly, if z is the p-primary reduction of the previous derivative point and t any chosen p^M-division of z in the reduced curve, its Frobenius Kummer reading is (F_l^2-1)t. Its singular reading after adjoining l is (a_l-(l+1)F_l)t, by the original norm and reduction laws. Since
```
   (F_l-a_l)(F_l^2-1)=a_l-(l+1)F_l
```
as actual endomorphisms of the reduced curve, the claimed formula follows at full common depth M and then at m. It is independent of the chosen division and is invertible (F_l^2=1 and a_l=0 on E[n]). This derivation applies on every true face of Rlt. The inert l is principal over K so all previous ring-class coordinates are present with their original multiplicities.

Identify (1/n)Z/Z with Z/n via a/n -> a. For two finite local classes define
```
    L_l(y,z)= n inv_l( (U_l y) cup_Weil z )    in Z/n,
```
where the notation n inv means precisely the above numerator identification. The two inputs have finite evaluations at the indicated l. Under the two rational-Frobenius signs L_l pairs opposite finite coordinates perfectly and same-sign ones to zero. Indeed its transverse inertia evaluation and the finite evaluation are paired by the perfect Weil form, and F_l-a_l commutes with F_l. The finite positive and negative eigendirections reduce to the two complementary rank-one eigenlines, since p is odd. In particular L_l(P,Z) and L_l(Z,P) are units whenever both P and Z have primitive finite evaluations at l.

For the comparison across different local fields one may fix a single primitive zeta_n and require
```
     sigma_l(l^(1/n))/l^(1/n)=zeta_n .
```
This is an allowed generator normalization of the entire local circle. The degree-n radical extension over the unramified quadratic local field is tame and totally ramified, and its uniformizer l has trivial reciprocity action there: the local n-Hilbert symbol (l,l)_n is 1 since n is odd and the pairing is skew. Units from Q_l map trivially on its inertia n-quotient since their residue order l-1 is prime to p. Thus its degree-n character is precisely the degree-n quotient of the full ring-class circle, and any generator of that quotient lifts to a generator of the full circle. In this calibration L_l, expressed on Frobenius readings y_0,z_0, is the single common-sign discrete logarithm to zeta_n of the Weil product of (F_l-a_l)y_0 with z_0. Indeed an unramified character sending arithmetic Frobenius to 1 paired with the Kummer class of the actual uniformizer has invariant 1/n, up to the common cup and reciprocity ordering. This fixes all relative local units across rational primes; changing the uniform common sign only changes the common scalar below.

## Exact two-prime reciprocity

Choose matched auxiliary t at which the evaluations of P_m and Z_m are both primitive. Let b_t in Z/n satisfy loc_t X_m=b_t loc_t P_m. The elementary last-prime flip gives H(Rt,m)=(Z/n)(X_m-b_t P_m). Ordinary raw core primitivity gives a unit u_t with
```
                    kappa_(Rt,m)=u_t(X_m-b_tP_m).
```
There are infinitely many choices for any prescribed b_t. In particular after fixing any old fully supported cyclic field C of the non-core family one can match the rational Frobenius on the actual p^m-division of its entire Mordell--Weil group, its full original Artin data at that depth, and the finite Kummer readings P_m,Z_m. To see this, start with one Frobenius where P_m,Z_m are primitive. On the kernel over C(E[p^A]) of all old point translations, the translations of X_m give the full E[p^m] by the proved whole non-capitulation. To retain Z_m use the signed involution on these translations: compose h with d h d^(-1), where d=c tau^(-1) and tau belongs to G_C with rho(tau)=rho(c) to the required level. The division field is normal, the square-product doubles the positive X evaluation and kills the negative Z evaluation. The same c and tau preserve the old data. The rational Frobenius squared to pass to K doubles the chosen positive coordinate once more, by a unit. Chebotarev then gives each desired slope with the same P_m,Z_m readings and all the indicated old divisions. This uses the matching argument on ONE fixed old field; it is not simultaneous on the full unconstrained old compositum.

First, at each such t, loc_t kappa_Rt=0. By the true finite--singular map loc_t kappa_R=0 as well. Choosing two values of b_t with unit difference and primitive Z_t kills every coefficient in H(R,m): the two signs separate, and the two positive tests are independent. Thus
```
                          kappa_(R,m)=0.
```
For two matched primes t,s sum the local invariants of kappa_(Rts,m) paired with Z_m. At all places other than t,s the local conditions are the same self-annihilating conditions (at R, even Z is zero). Global reciprocity and the genuine comparisons on the two faces give exactly
```
  (b_t-b_s) (u_s L_t(P,Z)-u_t L_s(P,Z))=0 in Z/n .
```
Hence u_t/L_t(P,Z) is one unit c_R independent of t: use direct cancellation whenever b_t-b_s is a unit, and a third prime with residual slope different from both to compare the remaining pairs. The same comparison also handles any other tested t with primitive Z_t and P_t, even if it was not initially in the chosen matched family.

## Every deep inert prime, and the original complete point reading

Let l now be any of the deep inert primes, allowing its two local evaluations to vanish. Since kappa_R=0, the true comparison and transversality give loc_l kappa_Rl=0. It belongs to H(R,m), and we may write kappa_Rl=A_l X_m+B_l P_m+C_l Z_m. Pair kappa_Rlt first with P_m, at l and at a calibration prime t distinct from l. At l the input kappa_Rt is positive and L_l(+,P)=0. At t the only possible contribution is C_l L_t(Z,P). This proves C_l=0. Pair instead with Z_m. Reciprocity gives
```
   (A_l b_t+B_l)L_t(P,Z)
      + u_t (L_l(X,Z)-b_t L_l(P,Z))=0 .
```
Using two calibration primes of unit slope difference gives, over Z/n itself,
```
   kappa_(Rl,m)=c_R ( L_l(P,Z) X_m - L_l(X,Z) P_m ).       (1)
```
The scalar c_R is a true unit independent of l. The whole original source is covered, even for l where the modified group is not cyclic and neither initial evaluation is primitive. In the calibrated matched family L_t(P,Z) is a fixed unit, since the matrix and both physical evaluations are matched. Thus the different raw classes in that family have the identical normalization and satisfy exact differences which are multiples of the original point P_m, even when the difference of slopes is not a unit.

In particular take any inert test prime v outside all conductors with E[n] rational over the quadratic local residue field. Since v splits in every corresponding ring-class field over K, evaluate (1) in the usual finite Kummer chart there. Its left side is the true full D_R D_l P_Rl reduction, retaining every complete Artin fiber, and the right side is the indicated determinant on the two original base local readings at v. One may instead use the complete cyclic binomial compression of the same source at the precision and cyclic depth specified in that theorem, without introducing inverse degrees; the fixed direction coefficients multiply (1) by their known product. These equalities determine the values of the complete readings. They do not assert that varying-l correspondences at v already factor geometrically through the old point-division field. An independent such factorization would impose a further constraint, since (1) still involves the genuine non-Mordell--Weil translation of X_m.

Primary source: https://doi.org/10.1112/S0010437X04000569 , especially Proposition 1.7.4 and its proof.
