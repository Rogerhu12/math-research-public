# Removing each actual unequal Artin factor before cyclic descent

This concerns the original unaveraged point and the same cyclic field as in [the unequal-inertia calculation](R1084-unequal-inertia-in-the-original-old-character-points.md) and [the two-axis construction](R1084-both-original-axis-fields-and-the-exact-total-cyclic-cost.md). Source checkpoint: e4d803846b77b1ad5c3d2a3c4bdac51b5af0f9e0. The root audit checks each full-circle Euler face, saturation of the actual point quotient, and the loss of one digit under each successive monic cyclotomic division.

Use one original two-block plane conductor R and its actual oriented point P_R over L=K[R], with the complete Artin exponent t_k at each old prime, 0<=t_k<q_k+1. More generally the argument works with the two original independent compact directions of the non-core theorem, provided the individual true secondaries there are known. Write M_L=E(L) tensor Z_p. For a cyclic quotient C/K of order n=p^j inside L write its nonzero local exponents a_k as nonnegative representatives modulo n. In this paragraph assume every exponent is nonzero and put h=max_k v_p(a_k)<j; at least one entry is a unit. The true two complete individual secondaries H_k in M_L read the linear combination

    sum_k a_k H_k = lambda res Y mod p^j,

in finite Kummer cohomology over L, with lambda a unit and Y the actual mixed radical b_X(chi)P-b_P(chi)X, or the corresponding combination a X1-b X2 in the plane field. Here H_k has binom(t_k,2) at that mark and t_s at all others. Choose the common temporary and Frobenius depths sufficiently high before the conductor is fixed, exactly as in the high-depth individual theorem. Then the original Sha class of Y reduced at p^(j-h) dies in the SAME C. In particular in the two-nonpoint case this gives a subgroup of order p^(j-h) of the expected line inside the actual usual restriction kernel, as well as its prior containment in that line. The cost h depends only on the largest depth of partial inertia.

## The integral polynomial and its high roots

For an integer t>=0 write [t]_U=1+U+...+U^(t-1), with [0]_U=0. Define

    G(T) = sum_g (product_k [t_k]_(T^(a_k))) g P_R,
    H(T) = (G(T)-G(1))/(T-1) in M_L[T].

The genuine G(1) is the raw old derivative D_R P_R, p^B-divisible in M_L at any preliminary protected depth B used here because the true old kappa_R is zero there and the point Kummer is injective. The actual derivative is H(1)=sum_k a_k H_k. Let Q=M_L/M_C, a free Z_p-module: invariants commute with the finite flat scalar extension and E(L)[p]=0 ensures ordinary completed point saturation (equivalently, a p-multiple invariant forces the point to be invariant in the p-torsion-free lattice).

At every primitive p^i-th root z_i for h<i<=j the product all label factors z_i^(a_k)-1 is nonzero. Expand the product after multiplying G(z_i) by these factors. Its top term is the exact full character point sum_g z_i^(sum a_k t_k) gP_R which is invariant under Gal(L/C) and hence belongs to M_C tensor O_i for O_i=Z_p[z_i]. Every term missing a mark k contains the true full norm N_k P_R=a_(q_k)P_(R/q_k); this is a multiple of p^A by the actual auxiliary Frobenius condition. This uses the full ring circles, including their prime-to-p parts. Hence the image of G(z_i) in Q tensor O_i has p-adic valuation at least A-r/(p-1), where r is the number of labels: each denominator has p-valuation p^(v_p a_k)/phi(p^i)<=1/(p-1). Dividing G(z_i)-G(1) by z_i-1 still leaves any fixed precision B0<=min(B,A-ceil(r/(p-1)))-1. Choose B0>=j. No denominator depending on the size of a_k was introduced in defining H.

For the descending list i=j,j-1,...,h+1 divide the image of H over Q integrally by the monic minimal polynomial Phi_(p^i)(T). On the first division its degree-less remainder is p^B0-divisible coefficientwise: evaluation gives Q tensor Z_p[T]/Phi=Q tensor O_i with its genuine integral power basis. At every remaining lower root z_l one has Phi_(p^i)(z_l)=p exactly. The next quotient can thus lose one digit at all those roots; after k such divisions its remainder is divisible by p^(B0-k). This calculation never treats different cyclotomic factors as comaximal over Z_p. Evaluate the full division algorithm at T=1. Each previous factor contributes precisely p, so all remainder terms are divisible by p^B0 and the last term is divisible by p^(j-h). We obtain H(1) in M_C+p^(j-h) M_L. Its actual point class modulo p^(j-h) is the restriction of lambda Y_(j-h) to L, by the known complete individual components. Restriction H^1(C,E[p^(j-h)])->H^1(L,E[p^(j-h)]) is injective by E(L)[p]=0. Therefore this same class over C is a genuine point Kummer, proving the statement.

## An exact nonzero physical term at an omitted mark

In the original one-point/one-nonpoint normalization let H_1 read -lambda X and H_2 read lambda P at residual precision, with X primitive in Tate-Sha. Take C of order p^j with a_1=0 and a_2 a unit and assume all the remaining a_k are nonzero. The true mixed test against Z proves that xi_1, the order-p Sha class of X, survives over C. Hence H_1 is outside M_C+p M_L: if it were a point there, the same restriction injection would make res_C X_1 a Kummer. For each i satisfying v_p(a_k)<i for every k other than the omitted first mark, put

    G_1(T)=sum_g binom(t_1,2)(product_(k!=1) [t_k]_(T^(a_k)))gP_R.

It has G_1(1)=H_1. Thus its value at z_i is primitive over O_i even in the quotient Q tensor O_i, at EVERY such true order. Multiplying it by product_(k!=1)(z_i^(a_k)-1) and adding back the actual Euler faces gives the unreduced complete vector

    sum_g binom(t_1,2) z_i^(sum_(k!=1) a_k t_k) g P_R.

Its valuation in Q tensor O_i is exactly sum_(k!=1) p^(v_p a_k), in uniformizer units. Here all smaller faces still retain binom(t_1,2) but miss a different genuine norm and are deep p^A; choose A above the specified bound. When the remaining entries are all units this value is r-1 for every i. This is a nonzero result IN the quotient by points of the retained cyclic field. It explains concretely a missing-mark term that cannot be silently projected into that field when extending the integral division argument to the remaining low roots.
