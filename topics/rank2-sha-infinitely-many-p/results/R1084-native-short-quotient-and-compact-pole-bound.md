# A uniform compact pole bound for the original divided second function and the true degree-two trace space

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-30。

本条直接控制原规范 H_I，而不任意更换 primitive。完整算术读者使用原只有 SS 极点的 AS mass，所有水平修正同时进入明确的 compact coherent 空间。

Work at a sufficiently large supersingular p>=11 of E=389a1, w=p-1, d=p-2. Let g be f itself or any genuine integral linear combination of its prime-to-p pullback differentials, including the entire original q index. On the Igusa tower use Katz's ordinary Theta with the Tate expansion Q d/dQ in the transported frame, and the genuine functions
  h=Theta^d g mod p,
  J=(Theta^d g-Theta^(p(p-1)-1)g)/(p w) mod p,
  H=J-2 L h,       L=(E_w-1)/(p w) mod p.
H and h descend to the tame curve. We bound the poles of H as a rational function; previously the descended function was known to be meromorphic and regular on the ordinary locus but the degree of the coherent sheaf twist was left unspecified.

## Shortening the true divided exponent before applying integral modular brackets

On the full ordinary Igusa tower the SAME J equals
  J=(Theta^d g-Theta^(d+w)g)/p mod p.
At the Tate cusp this is the integral congruence modulo p^2
  Theta^(d+w^2)g = Theta^d g+w(Theta^(d+w)g-Theta^d g).
For a p-unit index n put x=n^w=1 mod p and expand x^w=1+w(x-1) mod p^2. At indices divisible by p all terms vanish since d>=2. The zero constant is harmless, and the same calculation applies to rational indices in (1/e)Z at every prime-to-p width e. Coefficient roots of unity remain in place. The congruence is for integral ordinary Katz functions, hence holds by the Igusa q-expansion principle on all components. No modulus is lost in shortening before division by p.

Use the integral first Rankin--Cohen bracket
  R_k(b)=E_w Theta b-(k/w)b Theta E_w
on a holomorphic weight-k form b. Its q-expansion is that of the usual modular bracket divided by the p-unit w, so it is a true holomorphic integral form of weight k+w+2=k+p+1. The cusp q-expansion principle on the genuine level gives the same ordinary Katz identity; on all cusps it remains integral. In particular on the integral ordinary tower write Lhat=(E_w-1)/(p w), so modulo p^2 the bracket is
  R_k=Theta+p(w Lhat Theta-k(Theta Lhat))
where the second term in parentheses acts by multiplication on b. Starting from F_0=g put F_(i+1)=R_(k_i)(F_i) with k_i=2+i(p+1). Thus F_i is an integral holomorphic cusp form of weight k_i, with ordinary reduction Theta^i g. More explicitly,
  F_i = Theta^i g + p B_i mod p^2,
  B_0=0,
  B_(i+1)=Theta B_i +w L Theta^(i+1) g-k_i (Theta L) Theta^i g .
It follows inductively that B_i is an integral residual linear combination of products (Theta^a L)(Theta^b g) with a+b=i. This expansion is used only to first order; multiplying successive corrections without their p factors would give an incorrect pole estimate.

Set n=d+w=2p-3. Then k_d=p(p-1), k_n=(p-1)(2p+1), and k_n-k_d=w(p+1). The equal-weight form
  W=(E_w^(p+1) F_d-F_n)/p
is holomorphic and integral. Indeed the two numerator sections coincide on the ordinary locus modulo p by the p-unit congruence for the d,n multipliers, hence coincide on the entire special fibre. Division by p is valid in the flat compact Hodge line and cusp lattice. In the ordinary trivialization its reduction satisfies
  W = J + B_d-B_n+(p+1)w L h .
Consequently H equals the function of this genuine compact W (division by A^(2p+1) in weight zero) plus B_n-B_d and a scalar multiple of L h. Every term here is a specified residual meromorphic function on an appropriate finite Igusa level. In particular this procedure does not claim that an uncorrected characteristic-zero ordinary theta iterate is compact.

## The fine supersingular pole accounting

On first Igusa take u with the base uniformizer t a unit times u^w, and a the canonical Hodge section with a^w=A. The differential zeta=KS(a^2) has u-order p (as a differential). Thus Theta=zeta^(-1)d can increase the u-pole order of a function by at most p+1. The original weight-two ordinary function g has u-pole at most 2; the fine prime-to-p arrows remain etale at supersingularities. Consequently pole_u(Theta^b g)<=2+b(p+1). These are pole bounds in the normalization of each actual local field, not estimates from a complex expansion.

The previously proved identities S_L=L^p-L=Theta^(p-2)Ecal/12 and Theta L=(Ecal^p-Ecal)/12, Ecal=E_(p+1)/a^(p+1), show the following. For a=0 the possibly wild L has base pole at most (p+1)/p, since S_L has base pole at most p+1 and a negative pole of L acquires p times its order in L^p-L. Use the valuation extended to second Igusa, normalized on the same base. For a=1, pole_u(Theta L)<=p(p+1). For a>=2, differentiating the last identity kills Ecal^p and gives pole_u(Theta^a L)<=a(p+1). The latter two bounds are already on first Igusa. The largest contribution to B_i for i<=2p-3 therefore occurs in the allowance for a=1 and is at most
  [p(p+1)+2+(i-1)(p+1)]/w <= [2+(3p-4)(p+1)]/(p-1)=3p+2
in base pole units. Terms with a>=2 have pole <=k_i/w. For a=0 the bound is k_i/w+(p+1)/p<=2p+1+(p+1)/p, also smaller. W/A^(2p+1) has base pole at most 2p+1, and the remaining L h term is smaller. Since H descends, its actual integral pole order at each fine supersingular point is at most 3p+2. There are no other poles by the true ordinary construction and the Tate cusp expansions. In fact one may exploit further cancellations for special inputs, but none is needed here. For h itself the bound remains p.

On the original q/H curve F=h_I and H_0=H_I obey these same bounds by etale descent. The genuine geometric Artin--Schreier coordinate y=(sum I_i K_i)/(q j(q)) has pole at most one. Therefore b_H=1-y^(p-1) has pole at most p-1 and the full actual weighted b_H H_0 has pole at most 4p+1. On each auxiliary horizontal edge, (pi_1^* b_H) K_l (pi_2^*F) has pole at most (p-1)+1+p=2p. This uses the original unit j(q) (p||q+1) and the indicated source normalization of b_H. If one instead uses an incidence multiplier with extra poles at the zeros of f, its different divisor must be retained separately.

For the degree-two genus-sieved coherent identity (and any already proved degree-two complete packet of this form), use the strict twist O(-S) itself. Indeed p^2-1>4p+1 for the stated study primes. The Frobenius-square pullback increases the vanishing at S from 1 to p^2, while multiplication by the displayed actual functions consumes at most 4p+1 of this order. Thus the induced fibre map is zero at every S, and the dual trace is on H^0(Omega^1(S)), the simple-pole window, including all of the original horizontal correction. No large unspecified b is used. At degree one O(-5S) suffices because 5(p-1)>4p+1. This same bound gives, directly and without polarizing with a second reader, C^2(H_I eta) in Omega^1(S) for every holomorphic differential eta on the actual frame curve. At all indicated tame levels the projected residual E[p] block of the simple-pole window is holomorphic; this follows from the full fine semistable supersingular residue exclusion, and is distinct from a claim of multiplicity one at varying level. The unprojected arithmetic trace still need not equal its residual projection.


The genuine Hasse/Igusa identities used here are proved in [the native second differential](R1084-native-second-differential-corrected-cartier-nonzero.md) and [the Hasse counterterm on actual edges](R1084-tame-hasse-counterterm-actual-edges.md). The arithmetic degree-two relation is [the complete Picard genus sieve](R1084-degree-two-complete-picard-genus-sieve.md), and the entire marked simple-residue exclusion is proved in [the full-level residue theorem](R1084-full-level-residues-and-actual-permutation-summand.md). The root verified the short-exponent congruence at every p-adic unit and nonunit before dividing by p, the equal-weight integral section W, all first-order Rankin--Cohen correction terms and their fine supersingular valuations. The proof uses the actual Igusa q-expansion principle; it does not rely on an unread external continuous-action statement. The bounds and vanishing of the fibre maps apply to the original unprojected arithmetic relation, with coordinate Frobenius and its proper linearization as already specified.
