# R21：原圆分法向系数的固定有理权 Taylor 模板

**已证明的中间结论。** 本文给两原函数的准确有限公式；尚未证明无穷研究素数的非零。

Keep all the original [R19](R19-one-hasse-block-for-the-original-cyclotomic-normal-reader.md) data and write N=p²−1, q=p², with p≥11 inert. Set A_n=[w^n] f_a and B_n=[w^n] f_b. For 0≤r≤5 and each u,v in the true moment polynomial (u+v≤6), put E=q−up−v−2, ν=(u+1)p³+(v+1)p²−1. Define

S_ab=[w^ν](H_E f_a^[p−1])(w) f_b^[0](w),

where superscript [j] retains degrees congruent to j mod N and H_n is the invariant Hasse coefficient for the original strict formal group law. The following finite formula has coefficients in Q independent of p; each is reduced at p. For 0≤s≤u+1, 0≤i≤v+1, 1≤j≤v+2−i define h=v+2−i−j and

W(u,v;s,i,j)= (−1)^(v+1−i) (v+1)!/[i!(j−1)!h!] · (−1)^u u! · (d/dX)^h [X/∏_{k=1}^{u+1}(X+k−s)] at X=0.

The factor X in numerator and denominator is first cancelled for 1≤s≤u+1. All denominators are p-units. Then

S_ab = Σ_{s,i,j} W(u,v;s,i,j) A_{p−1+(sp+i)N} B_{((u+1−s)p+j)N}.     (1)

The same statement holds interchanging a and b. In particular the number of Taylor coefficients of the two physical Robert functions required here is bounded independently of the inert prime. Their indices do vary with p.

## The actual group law modulo the second variable to degree q

Use the characteristic-zero strict logarithm ℓ and its formal law F, reducing with a bar. For Φ(w)=−pw+w^q we have ℓ′(w)=(1−pw^N)ℓ′(Φ(w)). Iterating the identity modulo p² yields ℓ′(w)≡1−pΣ_{m≥0}w^{q^m N}. To justify iteration, for each fixed coefficient Φ^k(w) tends coefficientwise to zero in the maximal-ideal topology for k→∞; alternatively in the terms already multiplied by p, its reduction is w^{q^k}, and ℓ′≡1 mod p. Now ∂_yF(w,y)=ℓ′(y)/ℓ′(F(w,y)). Compare the coefficient y^{p−1} modulo p² and cancel p. The numerator's correction has y-degree at least N. In the denominator's reciprocal, terms m>0 have y-degrees divisible by q, while the m=0 contribution reduces to [y^{p−1}](w+y)^N, since the special-fiber partial derivatives of F are one. We obtain the exact special-fiber identity [y^p]F̄(w,y)=w^{q−p}.

Write F̄(w,y)=w+y+G(w,y)^p. Such a G exists because both partial derivatives are one, and the coefficient field is perfect. It vanishes if either variable is zero. It satisfies G(x,y)+G(F̄(x,y),z)=G(y,z)+G(x,F̄(y,z)) by associativity, after cancelling the linear terms and taking the injective p-th root. Put d(w)=∂₂G(w,0). The preceding exact coefficient gives d(w)^p=w^{q−p}, so d(w)=w^{p−1}. Differentiate the cocycle in z at zero, giving ∂_yG(w,y)=d(F̄(w,y))−d(y). For degrees y^0 through y^{p−2}, this equals (w+y)^{p−1}; the constant in y of G is zero. Therefore

G(w,y) ≡ Σ_{l=1}^{p−1} (−1)^{l−1} w^{p−l}y^l/l  mod y^p.            (2)

Equivalently F̄(w,y) modulo y^q consists only of the linear law and the p-th power of the displayed homogeneous polynomial of total degree p. This is a statement in the specific R19 strict parameter, with no change of its tangent or formal coordinate.

## The two digit ranges and all coefficients

A monomial pair contributing to S_ab has indices n=p−1+kN for a and tN for b, with k,t≥0. Its universal coefficient is [w^{ν−tN}y^E]F̄(w,y)^n. Since E+ν−(p−1)=NJ with J=(u+1)p+v+2, the total degree forces k+t≤J. Write k=sp+i with 0≤i<p, t=lp+j with 0≤j<p. The two digits of E are E₀=p−v−2, E₁=p−u−1. The least digit of n is n₀=p−1−i, and n′=(n−n₀)/p=sp²+ip−s.

By (2), F̄(w,y)^p≡w^p+y^p mod y^q. In the factor of exponent n₀, precisely E₀ copies of the linear monomial y must be used, since every other positive y-exponent is a multiple of p and n₀<p. Thus i≤v+1. Let h be the number of nonlinear factors. Each raises total degree by exactly N since only the homogeneous degree-q correction occurs modulo y^q. Hence h=J−k−t and 0≤h≤v+1−i. The remaining number of linear w factors is v+1−i−h. Comparing the residues modulo p in h=J−k−t shows j=v+2−i−h: the right side is between 1 and v+2, strictly less than p. Consequently l=u+1−s, h=v+2−i−j and the number of linear w factors is j−1. This yields exactly the ranges in (1), with 0≤s≤u+1.

The multinomial from the lowest digit is (p−1−i)!/[(p−v−2)!h!(j−1)!], reducing to the first factor in W. Remove the w and y monomials selected in this digit, then take the p-th root of the remaining variables. Since (2) is homogeneous, the remaining coefficient is [Y^{p−1−u}](1+Y)^{n′} log(1+Y)^h, where the truncated logarithm modulo Y^p is understood. Here n′≡−s mod p. Since p−1−u<p, the coefficient is exactly the h-th derivative at X=0 of binom(X−s,p−1−u), computed as a polynomial over F_p. With m=p−1−u,

binom(X−s,m)=(X^p−X)/[m! ∏_{k=1}^{u+1}(X+k−s)]  in F_p(X).

Wilson gives m!≡(−1)^{u+1}/u!, and the discarded X^p in the numerator affects no derivative of order h≤7, even when the denominator has a simple zero at 0. This gives precisely the second and third factors in W and proves (1).

## Exact trace and source exchange

This section uses the fixed Gaussian frame E_1:y²=x³−x, ω=dx/(2y) of R21/R23. The strict parameter with that tangent is defined over Q_p: in characteristic zero the strict formal group isomorphism is uniquely the composite of the two normalized formal logarithm/exponential maps, both defined over Q_p. Its integrality is the existing strict-parameter theorem. The nontrivial Frobenius on I and the sign (d/p) on √d give R_d^Frob=([−i]^*R_d)^{(d/p)}, by [#16 R17](../../Astra-2Sha-a091f83b-20261203/results/R17-exact-weil-evaluation-of-the-two-original-robert-divisors.md), commit `ceeab22f64d731f11546d9f732c84b9f3a89e42f`, blob `37972749e7bce36f26f10ddd38c893998f0e0291`, in its paragraph on sign and embedding. Strict equivariance gives [−i]w=−iw. Thus f_{d,n}^p=(d/p)(−i)^{n+1} f_{d,n} over F_q. Hasse extraction in F̄ has F_p coefficients. For S_ab the two exponents modulo four are p−1 and 0. Their coefficient-conjugation factors multiply to (D/p); therefore S_ab^p=σ S_ab with σ=(D/p).

Write S_ba for the sum (1) with the letters exchanged. In the second term of R19, formal integration by parts moves H_E to b: E<q and ν+1 is divisible by q so all positive Hasse derivatives through E of w^{−ν−1} vanish. Consequently S_uv(0,p−1)=(-1)^E S_ba. The scalar κ_p of R21 satisfies κ_p^(p−1)=overline{p/(ζ_p−1)^(p−1)}=−1. Each coefficient e_uv of P_r has the form of an F_p multiple of a₀^{−(u+v−1)}, since each fixed total degree of the binomial polynomial has its own unique power of a₀ and c₀∈F_p. As a₀^p=−a₀, we get e_uv^p=(−1)^(u+v−1)e_uv=(−1)^E e_uv. Hence the full original coefficient is

[Z^r]Q_ab mod p = −κ_p/N · Σ_{u,v} e_uv/(v+1) · (σ S_ab−S_ba).        (3)

The sign distinguishes a genuine alternating pairing when σ=1 and a symmetric contribution when σ=−1. The original κ_p, the unnormalized tame-group size, the specific generator-dependent e_uv and the two different original Robert Taylor sequences are retained. The displayed equations supply no upper bound for the order on infinitely many primes without an arithmetic nonvanishing argument for one of these fixed templates.


## 验证与剩余命题

闭式权 W 的证明不依赖数值。另以直接有限多项式 [Y^(p−1−u)](1+Y)^(sp²+ip−s)log(1+Y)^h 和原 multinomial 计算，独立对照有理式的约化：p=11,19,23，遍历 u+v≤6 及全部允许 s,i,j，3234 项精确相等。这只核查符号和 Wilson 常数，不代替任何无限量词。

两原通常主群都无限时，原 R23/R19 比较迫本页 r=0,…,5 全部读数为零。仍须证明无穷多个 p 上至少一个模板非零；A_n、B_n 是原严格 LT 参数中的真实系数，指标随 p 变。没有将它们替换为任意非零角色、几何 c4 或自行选择的矩阵。
