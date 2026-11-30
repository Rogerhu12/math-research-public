# The original corrected second differential has a specified nonzero Cartier direction

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

原第二函数H的真实修正微分，付其固定level指定Vf系数非零。该非零比任意Serre矩阵元更具体，仍不等于原完整CM/Pic读数非零。

Let p>=11 be a sufficiently large supersingular study prime for E=389a1. Use the genuine full projective q frame, the chosen horizontal 389 line on its oriented fine marking, and the native index I over all q+1 lines. All equalities retain every Weil component. In fixed-level statements first work on the smooth modular stack, or compute in the local coordinates on a prime-to-p fine cover. The previous two-direction Hodge window uses the true S=SS divisor in those coordinates.

## Connection of the original second reader

For a genuine integral linear combination eta of pullback differentials of f, let h_eta=Theta^(p-2)eta, J_eta=(Theta^(p-2)-Theta^(p(p-1)-1))eta/(p(p-1)), and H_eta=J_eta-2L h_eta be the actual functions on the ordinary Igusa tower (H_eta and h_eta descend). The sign of the divided operator here is that of the original native manuscript. At a Tate cusp write eta=(sum a_n Q^n)dlog Q. Its mod-p coefficients at p-multiple indices vanish for the original f and for the true prime-to-p pullbacks. Then h_eta has coefficient a_n/n and J_eta has coefficient j(n)a_n/n when n is a p-unit, with zero coefficient at p-multiples. Indeed n^w=1+pw j(n) mod p^2 for w=p-1; the two exponents differ by w^2, and -w j(n)=j(n) mod p. Thus dh_eta=eta. At a cusp of width e use n in (1/e)Z and the genuine q root of unity in each pullback coefficient. All e involved are prime to p. This convention is the Tate value of the polarized Igusa basis, not a choice of a global Serre--Tate coordinate.

Define the corrected meromorphic differential on the tame curve by
  Omega(eta)=dH_eta+2 h_eta dL=dJ_eta-2 L eta.
Here S_L=L^p-L is invariant under all basis changes, hence dL=-dS_L descends. Each actual quotient arrow has h_(d_i^*f)=d_i^*h_f and H_(d_i^*f)=d_i^*H_f+(j(q)+2K_i)d_i^*h_f. Therefore
  Omega(d_i^*f)=d_i^*Omega(f)+(j(q)+2K_i)d_i^*f.
This follows by differentiating and using dK_i=d_i^*dL-dL, with the full target frame. Thus for a single original admissible prime having R_q(f)=sum K_i d_i^*f=c f:
  T_q Omega(f)=-2c f
since a_q(f)=0 mod p. Ordinary T_q denotes geometric trace on differentials, not the weighted R_q. At any good l the corresponding equality is
  T_l Omega(f)=a_l(f)Omega(f)-j(l)a_l(f)f-2R_l(f).
In particular the original fixed second differential has a nonzero unweighted transfer. The complete mixed Picard moment involves the indexed function H_I and its origin correction rather than this unweighted transfer.

## The exact first Cartier principal part of the source

On first Igusa put zeta=KS(a^2) for the canonical Hodge section a, a^(p-1)=A; write V eta=(eta/zeta)^p zeta and U(v)=C(v zeta)/zeta, where C is absolute Cartier. All expressions descend as required because the deck scalars on zeta are in F_p^x. At the Tate cusp zeta=dlog Q. Put Ecal=E_(p+1)/a^(p+1). The normalized Eisenstein series has Fourier expansion E_2 mod p by the standard Bernoulli congruence B_(p+1)/(p+1)=B_2/2 mod p. The normalized E_w gives the coefficient 2 sum_(d|n,p not dividing d)d^(-1) for L. For p-prime n its derivative coefficient is 2 sigma_1(n), and for p-multiple n it is zero. The q-expansion principle on first Igusa yields
  dL=(Ecal^p-Ecal)zeta/12 .
It suffices to check the invariant pullback in the ordinary expansion and continue as meromorphic differentials. Also S_L=Theta^(p-2)Ecal/12: at a p-prime index the latter is -2 sigma_1(n)/n, exactly the coefficient of L^p-L, and at all other indices both are zero. On the first Igusa curve Ecal has pole at most p+1 in its tame supersingular uniformizer u. The derivative Theta=zeta^(-1)d can increase the pole order by at most p+1. Thus S_L has base pole at most p+1 and dL at most p+2. These are actual bounds on canonical rational functions and differentials, without the ambiguity of adding a pth power to a primitive.

A stronger direction follows from the genuine level-one logarithmic differential
  Dlog = Ecal zeta = (p-1)^(-1) dlog(Delta^(p-1)/A^12).
The modular unit expression here is a rational function whose divisor is supported at cusps and supersingularities. Indeed Delta is nowhere zero on smooth elliptic curves, the Hasse divisor is reduced, and the weight in the quotient is zero. The equality follows from the q-expansion A=1, Dlog=E_2 dlog Q at the ordinary Tate cusp. At every fine supersingular point Dlog has simple-pole residue -12/(p-1)=12 in F_p. Cusps may have simple poles; h_eta is a cusp function vanishing there. Since C(h_eta zeta)=0 by its p-depleted q-expansion, one obtains
  C Omega(eta)=2 C(h_eta dL)=-(1/6) C(h_eta Dlog).
At each supersingular point x choose a fine uniformizer t. The only possible negative term of h_eta, whose pole is at most p and differential regular, is alpha_x^p/t^p. This pole bound follows from the holomorphic-weight Theta construction of the original h_f and remains so under every prime-to-p degeneracy and linear combination. The displayed Cartier differential consequently has pole at most two and precisely the leading term
  C Omega(eta) = -2 alpha_x dt/t^2 + (at most a simple pole).
This principal double pole is invariantly the derivative of 2 alpha_x/t, modulo simple poles. At any genuine nonzero eta at least one alpha_x is nonzero: otherwise h_eta would be regular on the complete curve and eta=dh_eta would vanish.

For eta=f on the fixed unmarked level N the nonzero class of C Omega(f) in Omega(2S)/Omega(S) is an eigenvector for exactly the original geometric away system. Indeed at each l away from Np, sum_i d_i^*h_f=a_l(f)h_f by the integral primitive and actual unweighted trace. Thus
  T_l C(h_f Dlog)-a_l C(h_f Dlog)
    = C sum_i d_i^*h_f (d_i^*Dlog-Dlog).
At supersingular points the difference in parentheses is regular, since both prime-to-p arrows are etale in fine coordinates and the two residues are the same universal 12. At cusps both multiplied terms have no poles, as the relevant h vanishes and any tame pullback of Dlog is logarithmic. The product thus has poles at most p on S, and its Cartier image has at most simple poles there. This proves the asserted eigenclass. On the fixed level the established two-direction theorem gives
  e_m C Omega(f)=a_0 f+b_0 Vf,        b_0 != 0,
  e_m C^2 Omega(f)=b_0 f !=0
over F_p (otherwise take the inverse Frobenius on b_0). Indeed the eigen-principal-part survives e_m, while the entire simple-pole m-part is the holomorphic line f. This proves a genuinely specified nonzero direction for the corrected native second differential, uniformly for all sufficiently large supersingular p. The nonzero b_0 need not have a fixed value as p varies. For the primes q of the single-prime theorem, its corrected weighted transfer on the whole fixed two-dimensional block also has nonzero V coefficient c b_0. This uses the actual meromorphic Cartier calculation, not an extrapolation of the rank-one holomorphic theorem.



Dependencies are the [actual whole holomorphic Hasse operator](R1084-single-q-rank-one-actual-holomorphic-operator.md), the [full fixed low-pole window](R1084-actual-low-pole-hecke-window.md), and the [true Cartier predecessor return](R1084-actual-hasse-cartier-predecessor-return.md). The root and arithmetic_ultra independently checked both sections, including the sign of J, the genuine arrow frame, the residue 12, and the inverse-Frobenius action on coefficients. The fixed-level nonzero Cartier coefficient has not been promoted to a nonzero complete marked Picard moment.
