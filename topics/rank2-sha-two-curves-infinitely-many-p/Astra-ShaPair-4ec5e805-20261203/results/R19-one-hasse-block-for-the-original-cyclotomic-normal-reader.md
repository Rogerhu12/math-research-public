# R19：原圆分法向系数的一项 Hasse 块与两个指定 tame 分量

**已证明的中间结论。** 本文严格化简原系数，不宣称跨素数非零。

This is a reduction of equation (4) of [#16 R23](../../Astra-2Sha-a091f83b-20261203/results/R23-the-actual-cyclotomic-normal-derivative-of-the-mixed-tate-pairing.md), read at commit `134ee2b9a0ed97a396e513f6a2c2f7a4da2e2dec`, blob `f92edfa44b43991a74bcd294398a13cfc56439d6`. Its same-source comparison with the two original usual Selmer groups is kept throughout. Work with its actual inert prime p≥11, k=F_(p²), q=p², N=q−1, L=(p+1)q², and original normal coefficient [Z^r]Q modulo p for 0≤r≤5. Use exactly its generators, κ_p, e_uv, invariant frame, K, f_a, f_b and strictly normalized parameter w. Put F(w,z) for the special-fiber strict formal group law, H_n g(w)=[z^n]g(F(w,z)), and g^[s](w)=Σ_{k≡s (mod N)}g_k w^k for g(w)=Σg_k w^k. All computations below use coefficient extraction over k. For each u,v with e_uv≠0 set

E=q−up−v−2,     ν=(u+1)p³+(v+1)p²−1,

S_uv(h,k)=[w^ν](H_E f_a^[h])(w) f_b^[k](w).

Then the exact reduced formula is

[Z^r]Q mod p = −N⁻¹ Σ_{u,v} ((κ_p e_uv) S_uv(p−1,0)^p + (κ_p e_uv)^p S_uv(0,p−1))/(v+1).   (A)

No equality between these two tame packets is assumed. In particular the Frobenius on the first coefficient product and the Frobenius on the second scalar are not interchangeable.

## Formal integration by parts

Let d=L/q and f_δ(w)=f_b(δw), δ∈k×. The Hasse term used by R23 is H_m f_δ with m=jN−u−pv, 1≤j≤p+1. In the w-adic Laurent ring the identity

Res G(w)(H_m f)(w)dw=(−1)^m Res f(w)(H_m G)(w)dw

follows by putting W=F(w,z) and applying formal residue invariance coefficientwise in z. The inverse is F(W,−z), since [−1]w=−w in the strict tame frame. The invariant differential is dw, so no Jacobian factor appears. This applies to G=w^{q(m−d)}K. All coefficients at each fixed z-degree are well-defined Laurent series. It cancels precisely the (−1)^m in R23. The original minus sign from summing the wild group and the separate multiplier δ remain.

Let e=j+u+pv. Here 0<e<q−1 since u+v≤6 and p≥11. Thus m=jq−e and floor(m/q)=j−1. Because q fixes k and the q-Frobenius commutes with formally evaluating power series,

H_m(w^{q(m−d)}K)=Σ_{i=0}^{j−1}(H_i w^{m−d})^q H_{(j−i)q−e} K.  (B)

Write G(z)=K(F(w,z)); differentiation in z uses ω=dz, hence G′(z)=−f_a(F(w,z))^q by R23. Thus H_nK=0 whenever p∤n and q∤(n−1). For n=(j−i)q−e with 0<e<q−1 the second condition always holds. Consequently (B) vanishes unless p|e, or equivalently j+u=p. There is exactly one allowed j, namely j=p−u. Then m=(p−u)q−p(v+1) and m−d=−(u+1)q−p(v+1) is a multiple of p. Since i≤j−1<p, H_i w^{m−d}=0 for all i>0: a p-th power has only powers of z divisible by p. Only the term i=0 survives in (B).

## Removing K

In the strict characteristic-zero lift the formal logarithm, normalized to tangent one, is z+O(z^q), by the given Lubin–Tate endomorphism [−p]z=−pz+z^q. Hence the invariant H_p equals D^p/p! in the lift and reduces to −T in characteristic p, where T is the integral D^p/p of R13. In particular H_p applied in z to G(z) equals −f_a(F(w,z))^p. Because ∂_y F(z,y)=1, one has F(z,y)=z+y+c_p(z)y^p+O(y^(p+1)). Taking the y^p-coefficient expresses the invariant H_p on G as H_p^add G+c_p G′, where H_p^add is ordinary additive Hasse differentiation. We obtain

H_p^add G=−f_a(F(w,z))^p+c_p(z) f_a(F(w,z))^q.             (C)

Every monomial z^h of c_p is divisible in degree by p, since ∂_z F=1. The tame identity F(δz,δy)=δF(z,y) gives h+p≡1 mod N. Therefore the possible nonnegative h are q−p+k p(q−1), k≥0. For m=pM with M=(p−u)p−v−1, the coefficient of z^(m−p) in the second summand of (C) is zero. Indeed m−p≤p³−2p, below the second possible h; for the first h=q−p the remaining degree would be p(M−p), which is not divisible by q since M≡−v−1 mod p. The same proof works for any intermediate m_i=(j−i)q−p(v+1) with j−i≥1. Since binom(pM,p)≡M=−v−1 mod p and v+1 is nonzero in k, (C) now gives

H_m K= (H_E f_a)^p/(v+1),   E=M−1=q−up−v−2.                (D)

## Absolute Cartier and the tame trace

With j=p−u, equation (B) followed by (D) leaves the residue of w^(−q((u+1)q+p(v+1))) (H_E f_a)^p against δ f_b(δw) dw, divided by v+1. The form δ f_b(δw) dw is the actual logarithmic derivative dlog R_b(δw), so it is fixed by absolute Cartier. Using Res(ξ^p dlog R)=Res(ξ dlog R)^p, the residue is therefore C_δ^p/(v+1), where

C_δ=[w^ν](H_E f_a)(w) δ f_b(δw).

Consequently the unsummed expression is −N⁻² Σ_δ δ^(−p) Σ_uv Tr_(k/Fp)(κ_p e_uv C_δ^p)/(v+1). Expanding the trace, the first summand uses C_δ^p and selects coefficients of f_b with degree k≡0 mod N, since p(k+1)−p≡0. The second uses C_δ and selects k≡p−1 mod N. Each nonzero δ-sum is exactly N. The tame homogeneity of F says that a monomial of degree h in f_a contributes to H_E f_a only in degrees ≡h−E mod N. As ν+E≡p−1 mod N, the first selection forces h≡p−1 and the second h≡0. This proves (A), retaining the location of e_uv, κ_p and the outer character of R23. As a consistency check, absolute Cartier exchanges f_d^[0]dw and f_d^[p−1]dw because it fixes the full dlog and permutes the tame characters by p-Frobenius.

The coefficient (A) remains in the strict Lubin–Tate variable and involves the genuine Hasse index E and extraction degree ν, both varying with p. No identification with the fixed geometric Taylor coefficient of the translated Robert cross function, and no nonvanishing for infinitely many p, follows from this calculation.


## 与主目标的关系

原 R20/R23 已证明：若两条通常主群均无限，则本页 r=0,…,5 的六个原读数全部为零。因而在无穷多个研究 p 上证 (A) 中至少一个数非零即足够。本文没有改变曲线、local condition、tame 投影、圆分法向或 trace 位置；所删除的求和项是逐项恒零。剩余 S 的非零尚未证明，也未用固定几何移点系数替代它。

另一个已登记输入是 [#16 R13](../../Astra-2Sha-a091f83b-20261203/results/R13-integral-double-frobenius-operators-on-the-original-derivation.md)，blob `87623ddd0d2a096f99f095f95ce294feb7025042`；此处仅复用其原整算子 T 及 T(K)=f_a^p。所有新的有限 Hasse/Cartier/trace 化简证明在上文给出。
