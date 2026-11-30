# Exact first surviving full Artin coefficient of the old non-core point

**会话核验：2026-11-30。** 承接同一旧非core源的[完整compact格](R1084-full-norm-kernel-finite-quotient-and-compact-norm.md)和[原双末统一尺度](R1084-one-normalization-for-all-genuine-last-prime-heegner-classes.md)。根核全circle系数恒等式、旧域上的逐群环有限—奇异公式、x² usual像、原389取向的共轭符号及整高一阶矩。mixed radical仅改变compact线，不沿用P-radical的wholeWC注入。

Use the original E=389a1, K=Q(sqrt(-7)), oriented split-389 ring-class construction, and the assumed bad usual Sha at a sufficiently large ordinary full-image p. Write R for the genuine old non-core conductor in the preceding theorems, and r for its even number of distinct inert factors. Here C/K is a fully supported degree N=p^j cyclic quotient of K[R]/K, G=<s>, x=s-1 and k=F_p. Every old local generator maps to a_i in (Z/N)^times. Set B_R=Tr_(K[R]/C) P_R, with no averaging. We prove something about this OLD point itself. If N>r+2, its reduction in the actual compact regular-plus-base lattice lies in the regular summand, with exact x-adic order r+1. Consequently its complete binomial moment of degree r+1 reads the original protected radical of the true Bockstein, at full allowed precision. The character point at each fully supported order-N direction has exact uniformizer valuation r+1 whenever phi(N)>r+1.

In the original configuration the radical is P: the two mixed cochains have all P,Z evaluations zero and exactly one X,Z unit. We allow also the same construction with prescribed mixed cochain values at more than one old prime. For the chosen cyclic direction define b_P(chi)=B_chi(P,Z), b_X(chi)=B_chi(X,Z) as the actual local-invariant numerators in Z/N; these are linear in the true local Artin exponents a_i. Require at least one of b_P,b_X to be a unit. Then set
```
    Y = b_X(chi) P - b_P(chi) X   (at level N).
```
The earlier full-level proof applies with this primitive line in place of P. Specifically pairing positive classes with Z cuts out exactly the line Y_j; testing the one negative direction against P or X kills it by the reverse mixed cochain formula. On every faithful quotient the residual mixed pair is nonzero. Parity and the bound on the second Selmer step give one divisible faithful summand and two finite factors killed by its uniformizer. Thus the full D=ker(N:Res E->E) has Selmer modulo its divisible group killed by x; the exact image from x^2 to x is the entire (Z/N)Y_j by the determinant argument on all faithful components. Choose any positive primitive compact lift Y of this line using coefficients in Z_p on P,X. The integral compact proof via x^(-1)=D_s/N gives
```
    T_C=Z_p[G]v direct sum res T'_K,       Nv=res Y,       cv=v .
```
In this formula Nv denotes the group norm applied to v and T'_K complements Y. The proof only uses equality of the line modulo N: v=(res Y-D_s W_C)/N has exactly that norm for any chosen lift. The construction does not need or presume non-capitulation when the line contains a non-Mordell--Weil class.

## The genuine single last-prime class over the old field

Choose a new deep inert q outside R splitting the study primes in its ring quotient (one may impose full required p-primary splitting by the fixed ratio-root prescription). Its evaluations on P,X,Z may be specified so that the original kappa_Rq mod p is a primitive positive base class independent of the reduction y of Y. Indeed choose P_q and Z_q primitive and choose a slope b_q so the line X-b_q P differs from k y. The original one-prime flip and raw core primitivity give precisely that line, up to a unit. This selection needs no divisibility assertion about M_C. All old ring fields split at the K-place of q since (q) is principal and its generator is rational.

Let K[q] denote the genuine complete ring class field of the last prime. As h_K=1 and the order units are +/-1, the full circles at R and q give independent direct factors. Put
```
   B'_Rq=Tr_(K[Rq]/(C K[q])) P_Rq ,
   D_q=sum_(a=0)^q a sigma_q^a .
```
The full norm in the q coordinate sends B'_Rq to a_q B_R. Hence the mod-p Kummer class of D_q B'_Rq over C K[q] is invariant over C by (sigma_q-1)D_q=q+1-N_q. It descends to a unique eta_q in H^1(C,E[p]) by inflation-restriction since E[p](C K[q])=0. This class is usual at all places other than q. Away from q and the study and bad places its restriction is a point Kummer over an unramified extension and hence is unramified. At the study places choose q so the p-primary q quotient splits; a remaining prime-to-p extension preserves and detects the finite condition by trace. The bad place is treated likewise (or by the original vanishing or splitting prescription). At the old primes the q-extension is split, since their rational generators have trivial ring Artin symbol. Thus no ramification of the old field at those places creates a new local obstruction for eta_q.

At each w of C over q, the local singular reading of eta_q is the true finite--singular image of the local finite Kummer of B_R. More generally the same assertion holds for t(s) eta_q and the single actual point t(s) B_R for EVERY t(s) in Z_p[G]. Fix the same prime above w in applying the full circle. The norm of the linear combination is a_q t(s) B_R; its reduction is F_q applied to the reduction of t(s) B_R. Indeed the prime-by-prime original congruence P_Rq=F_q P_R holds at every such prime. Applying an old Artin automorphism transports the chosen prime and conjugates its indicated rational Frobenius accordingly, giving exactly the residue-field q-power endomorphism at the fixed target prime. Summing over the old kernel and over t(s) preserves the equality. This is the finite-level argument in Howard, (13), Proposition 1.7.4, and the explicit arbitrary group-ring transfer in his Lemma 2.3.5. The finite--singular formula is obtained by dividing the norm identity and using (F_q-a_q)(F_q^2-1)=a_q-(q+1)F_q on the good reduction. Only the implication from zero local finite Kummer of t(s)B_R to zero singular part is needed. In particular if t(s)B_R vanishes in M_C/p, then t(s) eta_q belongs to the entire genuine usual Sel_p(E/C).

## The two-step Selmer bound and the exact order

For 0<=a<N set V_a=sum_(i=0)^(N-1) binom(i,a) s^i. In k[G] the generating identity is
```
   sum_i s^i(1+T)^i=(x+sT)^(N-1),     V_a=(-1)^a s^a x^(N-1-a).
```
For a<=r<N, binom(i,a) mod p is periodic modulo N by Vandermonde. On expanding the old-coordinate exponent as sum a_i j_i, all terms missing an old coordinate give the complete old Euler face and vanish modulo p. For degree r the sole remaining term is (product a_i) times the product of the original old derivative exponents. Therefore
```
    V_r eta_q = (product a_i) res_(C/K) kappa_(Rq,1),
    V_r B_R   = (product a_i) res_(C/K) kappa_(R,1) = 0  (Kummer).
```
For the first equality compare on K[Rq], where both are the Kummer classes of the two integral weighted sums. Restriction from C is injective because the full field has no p-torsion. In the second equality the old class is zero, as seen by two original last-prime core tests of independent positive slopes and nonzero Z. These identities keep every prime-to-p and deep local label in the actual traces.

On the other hand if z is any usual Sel_p(E/C) then x^2 z in H^1(C,E[p]) lies in the regular summand k[G]v of T_C/p. Indeed Shapiro identifies z with a usual class on Res E. Apply x:Res E->D to this finite class; it belongs to the actual Sel_p(D/K). The second x on this class has image in the divisible primary Selmer of D because its finite quotient is killed by x. Since D(K)[p]=0, its finite representative is the reduction of an integral compact W in T_D, using the identification of the p-torsion of the divisible group with T_D/p. Include D in Res E: the transported compact W_C has norm zero, and the displayed integral compact decomposition gives ker N= x Z_p[G]v. This proves the bound on x^2 z with no division by p or use of a local-to-global Sha conjecture.

Write B_R=d(s)v+res U with U in T'_K. Its norm is (product_(l|R) a_l) P_1, including every whole Euler face. The old depth A may and will be chosen so the product is divisible by p^(j+1); if a factor is zero the norm is zero. Projecting to the base complement gives U=0 mod p. Thus B_R mod p is entirely in k[G]v. If it were killed by x^(N-3-r), the local result above would make z=x^(N-3-r)eta_q usual. Hence x^(N-1-r)eta_q=x^2 z would belong to the regular summand. But V_r eta_q is the restriction of a protected positive class independent of y. The only G-fixed line of the regular summand is res k y, and restriction on the base residual Selmer is injective. This is a contradiction. We have proved that B_R mod p has finite order of vanishing d in x with
```
                    r+1 <= d <= r+2.
```
The lower bound follows from V_r B_R=0, the upper one from the nonvanishing just proved.

The actual complex conjugation fixes the sign: c B_R=-s^b B_R for some genuine old Artin exponent b. On the CM moduli description, conjugating the original split-389 subgroup reverses its orientation, and w_389 reverses it back; the fixed-conductor subgroup with that orientation is an orbit under the proper ring class group. Thus the discrepancy is an Artin translation, retained as s^b in C. The involution w_389 acts on the optimal quotient by -1, since the rational newform has global sign +1 and prime level. Its cusp offset is rational torsion and E(Q)_tors=0. The moduli argument includes all original labels prior to trace. Since cv=v and cxc^(-1)=-s^(-1)x, the action on the d-th associated quotient is (-1)^d. Translation by s^b acts there by 1. Therefore d is odd. The old conductor length r is even, so the exact answer is d=r+1.

## The full integral binomial term and the faithful Mordell--Weil factors

At coefficient precision p^a<=p^j take j>=a+floor(log_p(r+2)), and choose all old arithmetic depths so rA-j>=a and the protected classes and Bockstein computations exist through level j. For every i<=r the complete V_i B_R is zero modulo p^a: the periodicity is the integral binomial bound, the missing-coordinate terms contain p^A, and the degree-r term is the level-p^a raw old class zero. This is an equality on points by the Kummer injection. The group-ring relation
```
    x V_(r+1) = binom(N,r+1) - s V_r
```
makes V_(r+1)B_R G-invariant modulo p^a. Its T'_K component vanishes by the norm bound on U. The fixed submodule of the regular Z/p^a group ring is the line of the actual group norm. Since d=r+1, V_(r+1)B_R reduces to a nonzero multiple of res y. It follows that
```
      V_(r+1) B_R = unit times res Y_a  in Sel_(p^a)(E/C).
```
Thus one additional degree of the old complete Artin polynomial itself, with no new conductor in this final expression, reads the indicated protected direction. In particular B_R is a primitive completed point in E(C).

If phi(p^j)>r+1 (and N>r+2), substitute s=zeta_N^(-1) in d(s). Its first mod-p coefficient in x is in degree r+1 and has unit coefficient, while p has uniformizer valuation phi(p^j). Therefore d(zeta_N^(-1)) has EXACT uniformizer valuation r+1. The true faithful character sum of B_R equals d(zeta_N^(-1)) times sum_i zeta_N^i s^i v in the compact regular lattice tensored with Z_p[zeta_N]; the latter vector is primitive by its unit coordinates. The invariant base complement contributes zero to this character sum. The actual Mordell--Weil lattice is saturated in the compact lattice (quotient Tate-Sha is torsion-free), also after this finite free base change. Thus the same exact order holds in the genuine point lattice, and the faithful quotient really has point rank one, saturating its previously determined compact rank. This upper-level conclusion does not posit any lower faithful point components outside the specified numerical range.

Sources: Howard, https://doi.org/10.1112/S0010437X04000569 ; Gross--Zagier, Heegner points and derivatives of L-series, Part I Section 1, https://doi.org/10.1007/BF01388809 .
