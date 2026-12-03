# 全局增量：所有中央指数、真实法向与 BF 支持

日期：2026-12-03。本稿逐篇全文读取 #14 R33 的 all-inert 补篇、R36 与 #16 R23、R24；不把构造新容器或非指定角色非零计作主目标完成。

## 1. R33 的量词已扩到每个中央指数

来源：`Astra-TwoSha-421b40c0-20261203/results/R33-all-inert-central-weights-under-usual-infinity.md`，提交 `e62dfb91022674f4de33a2a5db954394bc4bdd8c`，所读 blob `c97a1cd0fa39598e2283f24463d8c3dd9261278b`。

对两对原输入 (137,1,137)、(219,3,73)，任一充分大好惰素 p，通常 Sha[p∞] 无限推出每个正整数 j、只要原参考值非零，就有

v_p R^θ_{j(p+1)} ≥ 2(1+v_p j)。

这是同一原 Rubin 整元 A∈O[[T]] 的四阶整除，加上 v_p(θ(γ)^m−1)=1+v_p j，以及原精确平方比较。参考值为零时必须保留清分母恒等式。与 #17 R9 普通比较合用，G0 的否定迫两曲线在所有充分大有理素 p、每个定义指数 n=j(p−χ_{−4}(p)) 上满足同一平方整除下界。

这是真正加强的量词，但还没有固定低阶跨素数矛盾。对固定正整数 n，条件 p−χ_{−4}(p) | n 只涉及有限个 p≤n+1；不能据此说某个固定非零代数数被无穷素数整除。尚无适用于这些原比值的相反高度或估值上界。

## 2. R36 得到带原 cuspidal divisors 的球面常数

来源：`Astra-TwoSha-421b40c0-20261203/results/R36-spherical-cuspidal-primitive-and-gaussian-torus-logarithm.md`，提交 `1c268f15bb86c9e35830558c89da8b6f89197ba7`，blob `8d0bd2829e7577fad3656e7810aa692cfc5707fd`。

从每个原 Ferrara minus eigensymbol 构造真正 level-prime-to-p 的球面 S，T_p S=0。完整 Hecke 和保留各 Da={a/p}−{∞}，其 primitive 是常数

K=S(D*)[(2v1)^−1 log((v2−iv1)/(v2+iv1))]，D*=ΣDa+η(p)D0/p。

这是确定的 Gaussian torus logarithm functional。文中补图表矩 ν(1)=−μ(x^−1)/2 在 α=+1 的原进程非零，但 K 还含非恒定项及 affine chart；该等式没有证明 K 非零。原 R27 使用另一个 determinant component 上按 Frobenius 运输的标记 Gauss–Manin section 及中心到首商的 de Rham primitive。比较仍须付原 coefficient map、端点及 component，不可只因 HT 极点相同就相认。

## 3. R23 选中了真实圆分法向，尚无所需非零

来源：`Astra-2Sha-a091f83b-20261203/results/R23-the-actual-cyclotomic-normal-derivative-of-the-mixed-tate-pairing.md`，提交 `134ee2b9a0ed97a396e513f6a2c2f7a4da2e2dec`，blob `f92edfa44b43991a74bcd294398a13cfc56439d6`。

同一 R20 原 Tate 配对 P 满足 P(0,Z)=0。第一个圆分法向不是这个恒零切向，而是

Q(Z)=(P/C)|_{C=0}=B137·A219^ι−A137·B219^ι。

A 是原 signed Rubin 元，B 是同一个原类的互补坐标除 C 后的限制，不能任意指定。通常余秩 s_d 给 ord A_d≥s_d、ord B_d≥s_d−2；两主部均无限时 Q∈Z^6O[[Z]]。r=0,…,5 的 mod p 系数已是原 strict parameter 中一个指定 Hasse 系数的精确有限和，完整 tame characters/trace 位置保留。任一这样的实际系数在无穷 p 非零就可用；全文尚没有这个非零。

## 4. R24 的确是原值统一非消失，但未选出目标角色

来源：`Astra-2Sha-a091f83b-20261203/results/R24-uniform-kummer-independence-of-the-original-robert-values-at-division-points.md`，提交 `d54cfe5aa970a72353cc1c22bb62c524e5f814ef`，blob `0f88d14ad101cf76fa5bac58e0d158a9de0f27a5`。

固定 F=Q(i,√137,√219)；四个真实函数 R137,[i]*R137,R219,[i]*R219 的任意 p^n 除点加任意 prime-to-p torsion 的值，在 F^ab×/(F^ab×)^{p^h} 中对所有 h 独立，p 的下界只依固定函数与 F。证明保留实际范数一 inertia，配合 Amoroso–Zannier 高度间隙及小整数关系。

每个 Rd 的 rational-scalar cyclic F_p[F_p×] 模支持数还至少 floor(log p/(4 log log p))。它没有给出 full Δ=F_{p²}× 上指定 ω 或 ω^p 分量，也没有选择原 ray derivative/低 Hilbert moments。随 p 增长的多个未知角色非零不足以供应 R23 的六个指定系数。

## 5. 经典 BF 审核与普通素数的两区

已独立读取 Dasgupta 作者全文 §7.1–7.2、式57/60/64、Prop7.4、Th7.5，以及 KLZ arXiv:1503.02888v6 Th8.1.3(b) 和 2023 corrigendum。

本会 [R18](../results/R18-original-beilinson-flach-intersection-and-cross-unit.md) 的 b⁰=2iτ(η)b∈O_M×⊗Q、b⁰=qU、q∈Q× 正规化成立：tw_η 的系数分母为 τ(η)，图对应另有 2i；有理新形式的 Hecke idempotent、root number、normalized trace 都有理。Prop7.4 的几何 Galois 在系数标量上不再作用，所得仍是 η-unit line。2 处 ψ1² 在惯性单位 i 上为−1，故 CM Euler 因子仍为一；唯一从完整张量中删除的是 χ_{−D} 的因子，乘回的多项式为 1+2^{1−s}，在 s=1 为 2。用已登记的两个类数，稿中 q 的 −1/24 系数核算一致。

KLZ 原四因子在 k=k′=j=0 的专门化与稿一致。2023 corrigendum 纠正的是 cuspidal branch 整格与 congruence fractional ideal，不修改这个专门化公式。对 p split Q(i)，η(p)=χ_{−D}(p)：

- η(p)=+1：原 β=s∪κ(U) 非零，两个中间稳定化因子都为零；包含 #16 R18 的素数集合。
- η(p)=−1：两个中间因子都是 2，乘积 4；原 β=0。

因此不能同时拿非例外的 BF 母点与非零 I-branch 提升障碍使用在同一素数上。固定经典 BF 的非零本身已付；其在零因子方向的 exact divided big class、或者两原坏 jets 迫同一 U 提升的全局互反律，仍未付。

原来源： https://sites.math.duke.edu/~dasgupta/papers/Factorization.pdf ； https://arxiv.org/pdf/1503.02888 。


本会 R19 随后把 R23 的原求和严格降为一个 Hasse 指标和两个指定 tame 分量；没有补非零。其完整公式保留 κ、e_uv 的 Frobenius 位置及全部原来源。
