# One complete full-conductor Heegner point generates the bicyclic moving points up to p squared

**会话核验：2026-11-30。** 承接[同一双循环域全部方向的真 core](R1084-simultaneous-heegner-cores-in-every-bicyclic-direction.md)及[深标全 Sha 注入](R1084-whole-usual-sha-injects-into-a-deeply-marked-bicyclic-field.md)。所有 M_F 指 E(F) 的无 p 挠 p-adic 完成；“整点”及 p-adic 单位线性组合均在这个实际 Mordell–Weil 格内。根核全 Artin Euler 恒等式、精确原物理首位、一个共同归一化及整个 moving 格的 p² 指数界。

Use the ordinary simultaneous bicyclic construction for E=389a1 over K=Q(sqrt(-7)) with G=(Z/p)^2. Protect either a primitive completed positive Mordell--Weil point P or a primitive positive compact class Y whose image in Tate-Sha is primitive. If working with P the additional last-prime tests detecting the whole original usual Sha may be retained. The genuine ring-class field for Q is K[Q]; U is its indicated G-quotient and C_H=U^H for each of the p+1 lines H. The block of primes with local image H has size L; Q_H omits exactly this block. Each Q_H is an ordinary core for the chosen input. We first give the exact fiber identities, then their integral sizes and the global orbit assertion. No class with missing conductor is evaluated by falsely treating it as primitive at a missing prime.

## Keeping the finite Euler valuations exact

Take L arbitrarily large with L=1 mod (p-1). This meets all the earlier bounds on L and is odd. Set s=pL, the number of primes in each Q_H, and take the common Kolyvagin depth A as large as needed for all prescribed finite precisions, in particular A(p-1)>s and A>=s+2. At every auxiliary prime q we may require

    rho(Fr_q) = c + p^A Id mod p^(A+1)

in the chosen Frobenius frames, in addition to all the earlier prescriptions. In particular v_p(a_q)=A and a_q/p^A=2 mod p. This stronger requirement concerns an actual matrix, whose determinant is still -1 mod p^(A+1). It never prescribes a positive value to a class that was required to vanish at q.

Here is a justification including the deepest frozen old packet. Over K(E[p^A]), or over F=C_0(E[p^A]) when the known whole C_0-packet is locked at final probes, the next matrix kernel is the full additive End(E[p]). This follows from the full image and the disjointness of C_0 from K(E[p^(A+1)]) over K: its only possible abelian intersection is cyclotomic and would ramify at p. In the exact Lie kernel choose 1+p^A c, with c the matrix of a fixed arithmetic conjugation in the coefficient basis. Its Lie direction has trace zero. Over F the traceless Lie module is simple for the full matrix group for p>=5, with non-solvable conjugation image PSL_2(F_p) or larger. If using the extra solvable field imposing the splitting of the p-primes, the intersection with this next matrix field kills no traceless direction. Such an intersection is a quotient of the matrix kernel on which conjugation would also factor through the solvable field. The scalar and traceless modules split, so the chosen traceless element lifts fixing the radical field. To impose the whole division of old points as well, one may first enlarge F to the next matrix field times that radical. On the enlarged coefficient kernel all the original residual natural translations (old Mordell--Weil as well as any original residual test classes independent modulo them) remain available. The matrix congruence layer is a sum of conjugation modules with central -I positive, whereas the natural module is negative under -I. The solvable radical cannot carry its non-solvable conjugation action. The integral old point coordinates up to level A and the single protected compact coordinate when used can be adjusted by Nakayama as in the corresponding core proof. Equivalently, choose a lift of 1+p^A c fixing the radical, correct its degree-A old point translations to zero on this enlarged kernel, and use the residual translations modulo the whole old Kummers to meet exactly the earlier affine tests. Multiplication by c yields the displayed rational Frobenius. Its square has the same required effects on old divisions and signed tests at level A.

For a split study p, if (beta) is the chosen prime of K above p, the radical here may be taken as K(mu_(p^D),(beta/bar(beta))^(1/p^D)) for the desired quotient depth D (D=1 suffices for this statement). Using the one actual complex conjugation there makes the ratio a p^D-th power in each full local circle. Both p-primes therefore split in the indicated quotient including all its labels. Each map and comparison below works before imposing a p-adic logarithm.

## The exact integral fiber formula

Write P_Q,P_(Q_H),P_1 for the original conductor points, with the same orientation at 389. Define actual unaveraged points

    B=Tr_(K[Q]/U) P_Q,          B_H=Tr_(K[Q_H]/C_H) P_(Q_H),
    a(H)=product_(q in block H) a_q,          a(all)=product_(q|Q) a_q.

No prime-to-p labels have been discarded: each trace goes over its whole kernel in the indicated ring-class group. Every q is inert in K, its complete local circle has order q+1, and the true Euler norm down to the old conductor is a_q. Iteration and transitivity give

    N_H B = a(H) B_H,     N_G B=a(all) P_1.

Here N_H and N_G act in U with the smaller fields embedded there. Fields of missing blocks are the actual C_H because those characters kill the complete local circle at every omitted q. Consequently the integral group-ring equality sum_H N_H=p*1+N_G gives, including every translated fiber gB,

    p B = sum_H a(H) B_H - a(all) P_1.                        (1)

In particular a(H)=p^(LA) u_H with a true p-adic unit u_H.

## The physical normalization of every cyclic component

Put k=(s-1)/(p-1), an integer because L=1 mod (p-1). At a true core Q_H use the integral cyclic decomposition

    T_(C_H) = Z_p[G/H] v_H direct sum res T'_K,      N v_H=res Y

with Y=P in the Mordell--Weil case. In both cases M_(C_H) is saturated in T_(C_H), and the exact norm-zero part of M_(C_H) is I_(G/H) v_H. For a point source P this follows from the regular-plus-trivial point lattice. For non-Mordell--Weil Y it follows from M_(C_H)=I_(G/H) v_H direct sum M_K. Write B_H=d_H(gamma)v_H+res Z_H in the compact decomposition. Its norm, equal to (product_(q|Q_H) a_q) P_1, has content at least sA. Therefore the trivial rational projection N B_H/p belongs to p^(sA-1) M_K. In the regular group-ring coordinate the centered element B_H-N B_H/p is integral: the augmentation of d_H is divisible by p^(sA) by the direct decomposition, so subtracting its base piece is integral as well. The result is in I_(G/H)v_H.

Fix a faithful p-th root zeta and write pi=zeta-1. The genuine complete nontrivial eigenpoint at Q_H is

    sum_(a mod p) zeta^a gamma^a B_H
       = d_H(zeta^(-1)) sum_(a mod p) zeta^a gamma^a v_H.

The second factor is primitive in the full integral compact lattice tensored with Z_p[zeta], since its reduction is Nv_H=res Y_1 nonzero. On the physical side the eigenpoint has valuation exactly s. To see this, use the original full Artin labels at all q|Q_H. For a label exponent e_i the character is zeta_i^e_i with zeta_i primitive; write it as 1+(zeta_i^e_i-1). The term selecting every difference, divided by product_i(zeta_i-1), reduces to the actual raw derivative since (zeta_i^e_i-1)/(zeta_i-1)=e_i mod pi. All other terms omit at least one variable and have the complete corresponding Euler norm divisible by p^A, hence vanish after this division and reduction. Raw ordinary primitivity gives the nonzero residual class u res(Y_1), and finite Kummer injectivity holds over the full solvable ring field. Therefore d_H(zeta^(-1)) has pi-valuation exactly s. Subtracting the trivial base projection does not change this evaluation.

Evaluation at zeta^(-1) identifies the integral cyclic augmentation ideal I with pi Z_p[zeta], with no rational projector. Indeed the kernel in Z_p[C_p] is Z_p N, and I meets this kernel trivially, while gamma-1 maps to a uniformizer. It follows that

    b_H=B_H/p^k,            b_H^0=b_H-N_(C_H/K)b_H/p

are true points. In the integral norm-zero lattice I v_H the element b_H^0 corresponds to an element of valuation s-k(p-1)=1. It is a generator of that ENTIRE lattice over Z_p[G/H], and primitive as a point of M_(C_H). The actual contribution removed from b_H is p-integral by sA-1>=k. This proves that the content of B_H in its whole true Mordell--Weil group is exactly k, not merely a lower bound from one Fourier coefficient.

## One full-conductor point and the cost of all marked translations

Equation (1) with the precise Euler units shows that

    B^*= B/p^(LA-1+k) in M_U,      N_H B^*=p u_H b_H.

Integrality here follows by first dividing the right side of (1) by p^(LA+k). The exponent of the last scalar a(all) is (p+1)LA. No inference that the original undivided norm provides a primitive class has been made. The content of B itself is between LA-1+k and LA+k inclusive. For the upper bound take N_H in its true point lattice: norm maps p^b points of U to p^b points of C_H, and a(H) B_H has exact content LA+k.

The trivial part can also be removed on the original curve without assuming P_1=0. The point

    B^0=B^* - N_G B^*/p^2

is integral: its scalar base term is a(all) P_1 divided by p^(LA+1+k), still integral. It has trace zero to K and

    N_H B^0=p u_H b_H^0.

Thus p times each entire cyclic moving lattice ker(N_(C_H/K):M_(C_H)->M_K) lies in Z_p[G] B^0. If w is any point of M_U of trace zero, the exact identity p w=sum_H N_H w has each term in the corresponding cyclic norm kernel. We obtain the uniform integral inclusions

    p^2 ker(N_(U/K): M_U->M_K) subset Z_p[G] B^0
                                  subset ker(N_(U/K): M_U->M_K).       (2)

All elements of the middle module are genuine p-adic integral linear combinations of the complete original U-Artin fibers and their explicitly paid base correction after the single common normalization. There is no independent 1/p choice on each cyclic constituent. In particular after inverting p one complete full-conductor point, with this true base correction, generates the whole moving Mordell--Weil representation. Formula (2) gives an exponent-two-in-p bound for the integral quotient, not a uniform bound on its order. Nor does it identify the full ring-class field with U, or replace the derivative at a different conductor outside these full fibers.
