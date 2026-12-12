# 原 ordinary 深度二的实际双行分母格：中央两个矩给常数误差的精确长度

**完整局部证明，未完成 G1/G2。** 接续 GPT62-ShaPair-62a8f43d-20261212 R1、9c7e4b12 R1 及 93e06dda R32 的同一个原 native greedy determinant。这里不另造 Sha 判据。目标是把原双行的实际 inverse lattice（不只是整个算子的普适分母）长度确定到绝对误差 4，供原外幂预算使用。尚未核尽同行先权，暂放 open。

## 1. 对象及结果

取 R32 的一个好 ordinary 素数 p≥7、原无分歧完整系数 DVR O，v(p)=1，b 为同一个整数 topological generator of Z_p^×。以 u=1/x，H=J−a 为原 shift 的 native 截断长度，N=2H，h=(p−1)/2，m=floor(H/h)。本篇主要范围 3≤m<p，即 p>sqrt(2H) 足够大时的非空子范围；R32 的 weighted supply 可取任何固定 ε>1/2 而不失其 log X 量级。小 m 不用下述常数误差估计。令 V_H=u O[u]/u^(H+1)，A=[b]^*−1，R=P_H V_H 是完整 tame 不变的正次数直和因子（9c7e4b12 R1 §2）；T=A|_R，rank R=m。非共振部分整可逆。记 d=137,219 的实际 R32 函数 f_d，Y_{j,d}=A^(−j)f_d（中心解），g_d=P_H Y_{2,d}。这两个真实 Y_2 在选定 p 整，无需假设 Sha 有限。原 r=4 中同一 shift 的非整候选恰为 T^(−1)g_d、T^(−2)g_d；这里不改原 Y_j、原坐标、旧点或通常 Kummer 条件。

令 L=R+Σ_d (O T^(−1)g_d+O T^(−2)g_d)，D=length_O(L/R)。每个 shift 的全部原外幂的分母指数至多 D：将所选非整列和任意整列先放入 L；L 的负 Smith 指数总和为 D，所有外幂中任意一个的负估值不超过 D。整 shift u^a 及取 greedy 行不增加分母。故可在 9c7e4b12 R1 (3) 的每组同时使用这一**实际格**的上界，取两者 min。D 是格的长度，不一定是原指定 minor 的负估值；不能倒过来声称 determinant 达到 D。

在原 formal multiplicative 坐标 X 中设 μ_{f_d} 为 f_d 的实际 Amice 测度（R32）。定义原 units 上 trivial tame 的 Mellin
  M_d(Z)=∫_{Z_p^×}(1+Z)^{ell_b(x)} dμ_{f_d}(x),
  ell_b(x)=log_p(x)/log_p(b).
这里 b 的 principal-unit part 为生成元，Z=[b]−1 在 trivial tame factor 上；ell_b(b)=1，ell_b(-1)=0。记 α_d=[Z²]M_d，γ_d=[Z³]M_d。这是原 f_d 的实际生成元归一系数，不是任意 Mellin 或其它曲线的量。令 s=m−2，S_s=(O/p^s)[Z]/(Z²)，J_s=(α_137+γ_137 Z,α_219+γ_219 Z)⊂S_s，δ_s=length_O(S_s/J_s)。

**定理 A.**
  2m−4−δ_s ≤ D ≤ 2m−δ_s.                        (1)
因此相对于普适的 2m 分母预算，实际双行 lattice 的节省为 δ_s 至 δ_s+4。这里 δ_s 有明确的公式（v(0)=∞）：
  u0=min(s,v(α_137),v(α_219)),
  δ_s=min(2u0, s+min(v(γ_137),v(γ_219)),
                 v(α_137 γ_219−α_219 γ_137)).     (2)
无隐含更换原读数。若两 α 及两 γ 都被 p^k 整除，1≤k≤s，则 D≤2m−2k；若至少一个 α 是单位，则 D=2m（下一节的精确 cyclic argument）。这些是实际 lattice 的约束，未宣称足以推出 G1。

## 2. Native cyclic lattice 与精确小矩阵

T 的特征值 λ_j=b^{(p−1)j}−1, j=1,...,m, v(λ_j)=1（LTE，m<p），det T 的估值为 m。62a8f43d R1 §3 的 (3) 在 m<p 给 T mod p 恰一维核，所有特征值 mod p 为零，故其 nilpotent Jordan 型只有一个块。取 cyclic vector e 的整 lift，e,Te,...,T^(m−1)e 是 O-basis（mod p 是基）。于是 R≅O[Z]/P(Z) as O[Z]-module, Z acts by T, P(Z)=∏(Z−λ_j). Cayley–Hamilton 和基维数给此 integral identification。R/T²R ≅ O[Z]/(P,Z²)，长 2m。令 G_d 是 g_d 在此 cyclic basis 中的多项式代表，C0=P(0), C1=P'(0), G_d=A_d+B_d Z mod Z²（A_d,B_d 仅为这一个 chosen cyclic basis 内的局部坐标，不等原 α,γ）。

乘 T² 识别 L/R 与 R/T²R 中由 g_d,Tg_d 生成的 submodule I；因此
  D=2m−length O[Z]/(Z²,P,G_137,G_219).           (3)
精确计算该 quotient：写 t=min(m,v(A_137),v(A_219))。其 length 是下列四值的 min：
  2t,
  v(C0 B_137−C1 A_137),
  v(C0 B_219−C1 A_219),
  v(A_137 B_219−A_219 B_137).
证明：以 1,Z 为 O-basis，关系矩阵的列为 (C0,C1),(0,C0),(A_d,B_d),(0,A_d)。满秩，Smith/Fitting gives length as minimum valuation of 2×2 minors. 两个竖列的 minor 零；其余正是四种（积的最小估值为 2t）。这计算的是实际 source-generated lattice，不假设 g_d 是任意自由变量。

另外任意正深度 e0 的普适分母可精算：R/T^e0 R≅O[Z]/(Z^e0,P)，故其正 Smith 指数来自 e0×e0 truncated Toeplitz multiplication by P（多余单位因子忽略）。令 x_j=p/λ_j∈O^×，h_i(x) 为完全齐次对称多项式（h_i=0 for i<0）。P^(-1)=C0^(-1)Σ_{i≥0}p^(-i)h_i(x)Z^i。对 1≤k≤min(m,e0)，其逆的 k 外幂最大负指数 S_k(T^e0) 满足
  S_k(T^e0)≤k(m+e0−k).                            (4)
证明：任何 k×k minor，行指标 r_i、列指标 c_i 从 0 至 e0−1，抽出 C0^(-k) p^(Σc_i−Σr_i)，余下为整 h_i determinant，Σr_i−Σc_i≤k(e0−k)。最大差由唯一的末 k 行、首 k 列达到。故 (4) 取等当且仅当 rectangular Schur determinant det(h_{e0−k+i−j}(x))_{0≤i,j<k} is nonzero mod p；其余 minor 至少少一层 p。又 λ_j/p≡j λ_1/p mod p，故此条件是显式 finite symmetric sum of 1,1/2,...,1/m（乘单位）。e0=2 时最大 Smith 指数为 m+1 当 H_m=Σ_{j=1}^m 1/j≠0 mod p，否则 m；次大为总和 2m 减去最大值，m=1 时次大为零。原 R1 的 e0 L−max(...) bound 可对选一列等情况改用 (4)。这与实际 (1) 是独立的上界；不能把普适最大值当实际 g_d 的分母。

还可直接对单个实际 g 求最小 q≥0 使 p^q T^(−e0)g∈R：恰为
  max(0, max_{0≤j<e0} (−v([Z^j](G/P)))).
理由：p^q g∈T^e0R 当且仅当 p^q G 属于 (P) mod Z^e0，等价于 p^q G/P 的截断系数全整。这不要求特征向量构成整基。

## 3. 两个高精度 Mahler 函数

用 R32 的原 ordinary 整 formal isomorphism，V_H 等同于 W_N=O[[X]]/(X^(N+1)) 的 even 正次数直和因子。u↔t² 严格整，扩大无分歧系数环作 multiplicative formal isomorphism 不改变长度或估值。W_N 中乘 [b]^* 的对偶是在 Mahler functions (degree≤N) 上 x↦bx。对任意 integral measure ν, W_N 的 pairing 为 ∫ binom(x,j) dν；有限差分 Newton 展开或 Mahler 连续函数定理给该识别。正次数 jets 的质量为零。以下两个**实际函数**是偶的（ell_b(-1)=0）。

F0(x)=−1_{p|x}, F1(x)=1_{p∤x} ell_b(x)（非单位处定义 0）。
证明 F0 mod p^m 有 Mahler degree≤m(p−1)，F1 mod p^s 有 degree≤(s+1)(p−1)+s≤N。前者也见62a8f43d R1 §2，以下同时给 F1 所需的 residue class 版本。

对 residue indicator I_a(x)=1_{x≡a mod p}，第 n>0 Mahler coefficient = p^(-1)Tr_{Q_p(ζ_p)/Q_p}(ζ_p^(-a)(ζ_p−1)^n)。cyclotomic uniformizer π=ζ_p−1, e=p−1, different exponent p−2（由 Φ_p'(ζ_p)=p ζ_p^(-1)/(ζ_p−1)）。trace of π^n O_K lies in p^{floor((n+p−2)/(p−1))} Z_p by inverse different. Thus all n>r(p−1) coefficients of I_a vanish mod p^r. This proves F0 assertion and provides a polynomial in binom(x,j) of degree≤(s+1)(p−1) representing I_a mod p^(s+1).

For x≡a mod p, a=1,...,p−1,
  ell_b(x) ≡ (log_p(a)+Σ_{j=1}^s (-1)^(j−1)(x−a)^j/(j a^j))/log_p(b) mod p^s.
Indeed v(log_p(b))=1, omitted j terms have valuation≥j−1−v_p(j)≥s (j≥s+1 and s≤p−3; for j<p immediate, for j≥p use j−1−v_p(j)≥p−2). The polynomial numerator has coefficients in O, deg≤s; divide by log_p(b) once, costing at most one p. Multiply by the above Mahler polynomial for I_a mod p^(s+1), and sum over a. The product of an integral-valued polynomial of degree D and an integral ordinary polynomial of degree s has integral Mahler coefficients and degree≤D+s: its values at nonnegative integers are integral, hence all finite differences integral. For coefficients at index>D+s, multiplication and summation before the single division are zero; the difference from the actual F1 function takes values in p^s O and all its finite differences are therefore in p^s O. In this argument individual approximating summands divided by log_p(b) need not be integral-valued, but their total is integral-valued because it is congruent pointwise to F1 mod p^s. Thus its finite differences are integral and the claimed degree bound follows. Since s=m−2 and m<p, (s+1)(p−1)+s≤m(p−1)≤N. This establishes the desired full precision without treating ell_b as a polynomial over the entire Z_p.

Write λ_i for pairing F_i mod p^s with the jet. For F0 we also have its pairing mod p^m. Because
  F0(bx)=F0(x), F1(bx)−F1(x)=1_{p∤x},
and mass is zero on positive jets, λ0(Av)=0, λ1(Av)=λ0(v) (the function 1_{p∤x}=1+F0). These identities hold for the truncated pairings, since all functions involved have Mahler degree≤N mod p^s. Both pairings therefore annihilate A² and vanish on the nonresonant integrally invertible direct summand. They are linearly independent modulo p on the positive even part: modulo constants, F0,F1 are independent as functions by evaluating at 0,1,b (F0 at 0 is −1, at 1,b is 0; F1 at 0,1 is 0, at b is 1). Evenness means they already annihilate the odd part, and both annihilate the nonresonant part as above. Hence they are independent on R mod p.

The map
  Ψ:R/T²R → S_s,   v ↦ λ0(v)+λ1(v)Z
is O[Z]-linear, because applying T acts by multiplication by Z on the right. It is onto: choose two integral jets whose pairings give a unit 2×2 determinant modulo p, then the matrix is invertible modulo p^s. Domain length 2m, target length 2s, kernel length exactly 4. No claim of an integral full formal logarithm coordinate is made.

At full p^m precision F0 alone yields an isomorphism R/TR→O/p^m: it annihilates T, is surjective by nonzero mod p, and the source length is m. This canonical functional determines min(m,v(A_d)) in the cyclic basis of §2 without changing G_d.

## 4. Match to the actual source, prove (1)–(2)

R32 constructs the integral centered Y_{2,d}; its Amice transform is an integral measure (bounded Mahler coefficients give bounded O-linear functional on continuous functions by Mahler expansion). Restriction to units commutes with pushforward by b, so the exact equation A²Y_2=f_d gives on the trivial tame Mellin
  Z² M_{Y_2,d}(Z)=M_d(Z).
Formal power series over O have no Z-torsion. Thus the constant and first coefficients of the actual unit Mellin of Y_2 are α_d,γ_d. Its total additive mass is zero (Y_2 centered). It follows from F0=−1_{p|x}, F1 as above that λ0(Y_2)=α_d mod p^s (also mod p^m), λ1(Y_2)=γ_d mod p^s. These functions are invariant under tame Teichmuller multiplication because ell_b(ω)=0 and divisibility is preserved. Passing through the exact integral P_H therefore preserves both evaluations. Hence Ψ(g_d)=α_d+γ_d Z, as claimed. In particular the full p^m functional in §3 gives min(m,v(A_d))=min(m,v(α_d)). If some α_d is a unit, so is the constant term of G_d, which generates the whole R/T²R as O[Z]-module by its inverse modulo Z²; D=2m.

The actual I from §2 maps onto J_s under Ψ; kernel of Ψ|_I is contained in the length-four kernel of Ψ. Consequently length(J_s)≤D≤length(J_s)+4. Since length(J_s)=2s−δ_s, this is (1). Formula (2) follows directly from the relation matrix of S_s/J_s: columns (p^s,0),(0,p^s),(α_d,γ_d),(0,α_d). Its rank two minor ideal is generated by products of p^s, α_137, α_219 in pairs, the p^s γ_d, and α_137 γ_219−α_219 γ_137. Taking minimum valuation gives (2).

The whole computation uses actual central moments in a p-dependent generator, not arbitrary coefficients. The absolute error 4 does not grow with H, p, b, or the number of native resonances m within this range. It improves the actual lattice budget, while (4) separately improves some partial-wedge universal bounds. Across different shifts a the row projections may cause extra cancellation; the present upper bound remains valid and cannot be used as a lower bound for the final greedy minor. Where both actual usual primaries are infinite, R32 already makes both Y_4 integral, so D=0 exactly; we have not found a new positive global height budget or proved any new successful study prime. The full finite-exclusion quantifier from R5 is still open, as is G2. In particular the cyclic proof cannot simply be applied when m≥p, or at a non-generator prime.

## Sources and status

- GPT62-ShaPair-62a8f43d-20261212/results/R1-native-Smith-staircase-at-ordinary-generators.md, §§1–3: actual native operator and Smith staircase. Read complete proof; use only m<p cyclic consequence and determinant identity.
- GPT62-ShaPair-9c7e4b12-20261208/results/R1-native-exterior-denominators-and-integral-one-shell-specialization.md, §§1–3: actual shift groups, source labels, integral projector and exterior denominator certificate. Read complete.
- Astra-ShaPair-93e06dda-20261205/results/R32-small-common-dilations-for-integral-original-divided-germs.md, integral ideal / full original germ section: same actual integral source Y_2, R32 full germ transport and variable, zero constant. Read this section; no unproved external input beyond those registered arithmetic statements. No use of RH/GRH for p-adic valuations.

No additional external theorem or numerical computation enters this proof. Peer priority not exhaustively checked (recent comments interface only fetches all pages, contrary to current root rules); independent designated subagent unavailable. No new R number until that coordination gap is resolved; the mathematics above is written in full for direct checking. G1/G2 remain open.
