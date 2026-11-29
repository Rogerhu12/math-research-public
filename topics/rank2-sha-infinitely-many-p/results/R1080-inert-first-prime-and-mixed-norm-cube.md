# R1080 续：389a1 的惰性初始素数与原混合范数

会话：Astra-rank2-Sha-0b097461-20261127；2026-11-29。

**已证明的是条件定理。** 本稿将 [R1080 第一环类导数判据](R1080-first-ring-class-derivative-usual-selmer.md) 延伸到原惰性 $q^2$ 源；尚未证明原 $b_q\ne0$。保留原两 CM 角色，未加入新的 $q$ 处驯角色。

沿用原 −43 双 split 论文 §§1、8 和第一环类导数论文的整塔与素数条件。固定 p≥11，h=(p−1)/2 为奇数，j=h+1，k=2h+2，l=m=h+2。E=389a1，K=Q(√−43)，V=T/p≃E[p]⊗k₀ 在 G_K 上，k₀=F_(p²)，整环 O=W(k₀)。这里只在 V 上用 E[p] 延拓出的线性 c。原 K 范数、完整几何读数、在真实系数格上已证的底类 x₀=0 都照前。

## 一、原 q² 层及其精确乘子

取新 q∤2·43·389·p，K 中惰性，q≡−1 mod p，a_q(E)≡0 mod p。令 C_q 为导子 q 的环类域唯一阶 p 的子扩张。其地方商为 F_(q²)^×/F_q^× 的阶 p 商，类数一，±1 属于对角，qO_K 在 C_q/K 全分歧。对 I⊂{t,u}，t,u 是原双 split 试验素，各自取阶 p² 的环类子扩张。先在原 K[q∏I] 的 (3.7) 类，再真正 corestrict 到 C_q·∏C_i；底面省掉 q 同样定义。不除指数。原曲线级的提升是 q² ∏I。

在两 CM 腿的真实 norm 中用 pr₁₁+C pr_qq、pr₁₁+D pr_qq。χ_ψ(q)=−1，[qO_K]=1 故 C=D=−q^(−h−1)。主腿用 pr_qq。端点(E4)已在实际几何纤维证明，s_q=q(q−1) 在 p 处可逆。由底层 θ_ψ 的 T_q=0、χ_ψ(q)=−1 和主腿平凡 diamond，(E4) 先除 s_q 的四个值依次是

    a_q(f)^2−(q+1)q^(2h),
    +(q+1)q^(4h),  +(q+1)q^(4h),
    ((q+1)/q)q^(4h+2).

分别乘 1、D、C、CD 相加得到真实下层 norm 标量

$
Q_q=a_q(f)^2-(q+1)q^{2h-1}(q-1+2q^h).\tag{A}
$

这和 Marannino Prop.3.22(ii) 逐项相同。在 q≡−1 mod p、h 奇、a_q(f)≡0 mod p 时 Q_q≡−4(q+1) mod p²。特别 Q_q∈pO。此处不将只对全 split n 陈述的 Thm.3.24 套到 q。

混合层的 split 方向由 Prop.3.22(i) 在任意互素 n 的准确式给出。令所有 C_i 两向分裂：选 t,u 在 C_q 分裂，并使这些 split 素彼此按原证明双向分裂。qO_K=(q) 由有理数生成，在所有互素导子的环类群中已是单位类，故 qO_K 在 C_t,C_u 全分裂。所有 C_i 交平凡，因为各自在自己的新素处全分歧。对每个面只在已含的 split 素 i∈I 乘 −η(𝔦)/i^(k/2) 的积。精确 Laurent 范数在这些子塔中只需代 Fr=1；由 Thm.3.24 证明最后式，乘该单位恰给同一 L_i=P̃_i(1)。这同时保证 q 面保留 (A)。原有理层范数可在未投的整格(E5)中读，因为 K[q∏I] 可解、各残 SL₂ 不变量为零，H¹ 无 p 挠；源固定分母 (p−1)!h! 为单位。原上层在自己的好辅助位也整未分歧。当地 Galois 表示系数 T 未分歧，算术 Frobenius 的复绝对值为 Norm(w)^(1/2)，故 V_p=T⊗Frac(O) 的未分歧与可能的 tame 惯性两部分都消失（所需 Frobenius 特征值分别 1 和 Norm(w)）。因此整类为挠，向无挠 Hom(I,T) 的限制为零。此项直接作，并不假设 Prop.3.29 将所有混合 n 都纳入其定理陈述。

原文：Luca Marannino，*Diagonal cycles and anticyclotomic twists of modular forms at inert primes*，Research in the Mathematical Sciences 13, article 70 (2026)，[Lemmas 3.19–3.20、(3.7)、Prop.3.22(i),(ii)及Remark 3.26](https://link.springer.com/article/10.1007/s40687-026-00651-w)。整端点的全部四个退化见[原证明 §8](../notes/2026-11-29-two-split-euler-system-residual-selmer.md)。

## 二、原混合八层给同一 usual 全 Sha 桥

模 p² 的八个 Shapiro 余循环可按原一阶导数稿 §3 容斥同步。对 q 面范数乘子用 Q_q，t,u 面用 L_t,L_u。三者都在 pO。故对各子集有真实 D_S Z_S=N_S b_S mod p。特别 b_q 是首个增广值 −[σ_q−1]Z_q，模 p 先把 aug Z_q 调为零。全局下降和选择代表无关，理由同 §3。对 t,u，实际的当地 (4) 不变，因为其它子塔在这些位全部裂。设 Y 是有理 strict mod p Selmer 中 loc_Qq=0 的子空间。Fr_q|E[p] 的特征值在 F_p 是 1 与 −1，因此 H¹_ur(Q_q,E[p]) 一维，Y 余维至多一。尽管 K 在 q 惰性且 H¹_ur(K_q,V) 为二维，Y 内的类限制到这一个 K 位依旧为零；这一维数计算必须在 Q 上作。

若 b_q⁻ 非零，则一枚 t 的有限—奇异配对与任一 0≠s∈Y 给矛盾，故 strict≤1。若 b_q 非零且 b_q=b_q^c，t 上的两处 singular 值反号且非零，故 b_qt⁻ 非零；当 dim Y≥2，取 0≠s∈Y 同时于 t 处零，再用 u 的两处配对得矛盾，故 strict≤2。这两个步骤都不需把惰性 q 处 y 的二维空间假装为一维。原来的通常 Selmer 上界、Dokchitser–Dokchitser p-parity 及有限后 Cassels 交替配对依次给 Sha(E/Q)[p^∞]=0。尚须实际证明 b_q 真非零。

## 三、最低精度的原当地 y

还可令 v_p(q+1)=1，且在表示 T(f)(−h) 中取算术 Fr_q 模 p² 共轭于

$
M=\operatorname{diag}(1+pa,-1+pb),\qquad a,b,b-a\in\mathbf F_p^\times.
$

其行列式是 −1+p(b−a) mod p²。因大像中的 SL₂、det 为圆分、K 在 43 分歧而这个第一腿表示在 43 未分歧，可以选这样的 q 对 K 惰性。具体地，在模 p² 像取所需 determinant 提升，再用满 SL₂(Z/p²) 调 M，并在 K 的不交二次分量指定非平凡元。对于唯一 w=qO_K，η(w)=1；F=T(Fr_w)=M² 模 p²。因此 A=(F−1)/p∈GL₂(O)，它的约化特征值为 2a、−2b。M 的剩余与有理 E[p] 相差一个二次圆分标量，在此为 −1；只将 E[p] 的 1/−1 标号用在它自己的有理有限/奇异线上。

取 y 为 (3.7) 真正 corestrict 到 C_q 的整原类在 (C_q)_w 上的未分歧值，即 y∈T/(F−1)T=V。令 τ 为 tame 惯性使其在 C_q 中作用 σ_q^ε，选 ε=1（换选只改单位），φ 是 C_q 当地分解群里 lift Fr_w 的元素。未分歧 Shapiro 代表的 τ 值是 0、φ 值是 N_q y；剩余域大小 q²≡1 mod p。真 Z_q 与此代表差 ∂B，而同步的 Z_∅≡0 mod p。取增广有

    (F−1)aug B = Q_q Z_∅(φ) − p y ≡ −p y mod p².
    b_q(τ)=−ε aug B ≡ ε A⁻¹ y mod p.                              (B)

换 y 的代表只加 (F−1)T=pT，不影响 (B)。换 φ 的上层惯性不改 y。若 y≠0，则 b_q≠0，第二节给通常全 Sha 消失。本结论没有假设特征零 T 自共轭，也未从惰性导子的两个 Cartan 取向的标准字符迹推出 y≠0。

## 四、仅在有实际 strict 试验时的符号

若再有一个真正有理 strict 类 s，在 Q_q 的有限线上非零，则 res_K s 的 loc_w 仍非零：Frob_(q²) 值为 (1+Fr_q)s(Fr_q)，在 1 特征线上乘 2。b_q 与 s 的全部互反和中，只有 q 的一个 K 位可能贡献。局部 Gal(K_w/Q_q) 的非平凡元作用在 tame singular 值为 q⁻¹ Fr_q|E[p]=−Fr_q|E[p]，在有限坐标为 Fr_q|E[p]；故 c-even singular 为 E[p] 的 −1 线。它与 c-even finite 的 +1 线给非退化 local Tate 配对。c-odd 份额与 c-even 的 s 配对为零（局部不变量受场同构保持且 2 可逆）。全局互反遂强制 b_q 的 singular c-even 分量为零；若 (B) 的 y 非零，则 b_q⁻ 非零。这只在已有上述 s 的 q 才使用。

所余数学输入是对无穷不同 p，以真实上层导子 q 的本地未分歧 Frobenius 值或另一原始系数检出 b_q。单独的源向量、局部特征零 period 和单个有取向 CM 点均未作此识别。
