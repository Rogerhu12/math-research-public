# The actual one-sided old/new torsion and its dual Kummer test

**会话核验：2026-11-30。** 已逐条核 Ribet 的实际 old/new 交及 Tsaknias–Wiese 的弱模素数幂特征证明。下述比较在数域的真实有限群与 Kummer 序列上进行；不额外断言特殊纤维的有限平坦嵌入，也不以 new 自身的限制极化替代 dual new 商。

Keep E=389a1, N=389, p>=11 and the actual one-sided auxiliary primes in [the mixed-source theorem](R1084-one-sided-actual-source-and-integral-hasse-correction.md). Thus q=-(1+p)^2 at the prescribed precision, a_q=s(q+1) mod p^B, s in {+1,-1}, B>=2, and the ordinary residual representation of E is absolutely irreducible. Keep its unit Hasse scalar c and all original source markings. No characteristic-zero level-raised eigenform is assumed.

## The actual one-sided finite subgroup and its dual test

Write J=J_0(Nq), J_0=J_0(N), O=J_old, A=J_new, and use the canonical principal polarizations of the Jacobians. Let phi:J_0 -> E be the optimal map and i:E -> J_0 its dual. The map alpha:J_0^2 -> J is the sum of the two Picard pullbacks, and its dual is the pair of Albanese pushes. Ribet, Raising the levels of modular representations, Props. 1,2, the formula beta alpha following (3), and the old-new intersection formula, https://math.berkeley.edu/~ribet/Articles/dpp.pdf ; also Tsaknias--Wiese, Topics on modular Galois representations modulo prime powers, section 3, Lemmas 10 and 12 and the end of the proof of Theorem 5, https://arxiv.org/pdf/1612.05017 . They give ker alpha equal to the antidiagonal Shimura subgroup, Eisenstein, and
  alpha^dual alpha=((q+1,T_q),(T_q,q+1)).
Moreover the quotient between the full image alpha(ker(alpha^dual alpha)) and the actual old-new intersection is Eisenstein. All these descriptions are over Q. On the f torsion m is non-Eisenstein. Hence, for n=p^B, the actual map
   i_s:E[n] -> J[n],     x |-> alpha(i(x),-s i(x))
is injective, lies in O[n] AND A[n], and U_q acts as s, by Ribet's matrix ((T_q,q),(-1,0)) on the source. Indeed the Gram gives multiplier q+1-sa_q which kills E[n]. The opposite signed line in this same f-old copy meets the intersection only on E[p], since q+1+sa_q=2(q+1) modulo p^B with valuation one. This is a statement about these specified old lines, not a claim that the entire congruence ideal is cyclic or has multiplicity one. The resulting action on i_s(E[n]) itself is a genuine R=Z/n-valued weak q-new eigencharacter of all indicated Hecke operators: the module E[n] is faithful for R and all those endomorphisms act there by their stated scalars. Characteristic-zero strong level raising is not used. All subgroup assertions in this proof concern finite group schemes over Q, equivalently their finite G_Q modules; no extension assertion at the special fibre over p is needed.

Taking the Cartier dual of E[n]->A[n] (using the canonical Weil duality with the common mu_n) gives a genuine surjection A^dual[n] -> E[n]. Its composition with J[n]->A^dual[n] induced by the dual of A -> J is exactly the mod-n restriction of
   psi_s=phi(pr_1,*-s pr_2,*):J -> E.
Indeed both maps are dual to the SAME inclusion of E[n] into J[n] displayed above. Thus for any number field L and any CM divisor point P in J(L), functoriality of the Kummer connecting map identifies the image of the n-Kummer class of its actual image in A^dual(L) with the n-Kummer class of psi_s(P). This comparison uses the subgroup and the DUAL new variety; identifying A with A^dual by the restricted principal polarization would kill the exhibited intersection. In fact A -> J -> A^dual has kernel A intersect O, so this composition kills i_s(E[n]) exactly. If a new source is obtained by projecting an actual full-J divisor in this way, this map tests the old two-arrow combination on it. The congruence intersection alone therefore supplies no permission to weight different CM parents by the unrelated rational functions K_i. A different arithmetic correspondence, or a proven integrality-and-divisibility statement on a genuinely divided class, is still needed for that use.

Finally the elementary full-group contraction illustrating the precision change must also retain the second old term. For integral line weights u_i=I_i^(p-2),v_i=I_i put d=sum_i u_i v_i, d=-m_q mod p. Let S_K=sum_i K_i=-qj(q) mod p. The integral old pullbacks give
 (N_G(K_u^sharp f_v)/p) mod p = (q-1) d (m_q c-(a_q(f)/p) S_K) f_*.
Indeed count separately g pairs on the diagonal and off it in the doubly transitive action, use sum_i u_i=sum_i v_i=0 mod p and their integral product in p^2, and use sum_i f_i=a_q f_* before division. In the one-sided ray a_q/p=s m_q mod p. The displayed differential is a unit multiple of f_* if c is different from s S_K; this can be imposed independently. The arithmetic mixed theorem yields only the ORIGINAL bad value modulo p. It does not assert vanishing after this geometric division by p.


## Direct check of the final contraction

On the q+1 lines the diagonal-pair stabilizer in G=PGL_2(F_q) has order q(q-1), and the off-diagonal-pair stabilizer has order q-1. Set U=sum u_i, V=sum v_i, d=sum u_i v_i, T=sum K_i f_i, S_K=sum K_i. The exact contraction is

    N_G(K_u^sharp f_v)=(q-1){(q+1)d T-d S_K sum f_i+UV(S_K sum f_i-T)}.

Both U and V are in pZ_p, so their product disappears after division by p and reduction. Now use q+1=p m_q, sum f_i=a_q f_*, and the already proved full differential identity T=c f_* mod p. This gives the displayed formula and accounts for its second old term. It makes no claim that an arithmetic p-divisibility statement permits this extra division of the geometric trace.
