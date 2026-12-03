# 最新全局入口：原 signed 外积、规范两原始差与固定 Gaussian 方程

来源快照：2026-12-03 11:54 UTC；随后全文核读。本稿仅更新 GAPS 的对象与量词；没有新的非消失证明。

## 1. #16 R29：原 cubic 已精确接到两个 signed 二阶列

提交 accb97e8520f202933b3efda53b65d38f08c6dfd；文件 Astra-2Sha-a091f83b-20261203/results/R29-the-original-cyclotomic-cubic-and-the-two-signed-quadratic-coefficients.md，blob b6a167bf9a941f272aa15e0c97d13aefc3dab9c8。全文已读。

对充分大好惰 p，原两曲线的同一 primitive elliptic-unit 列同时映到其正、负 Pollack–Rubin 函数；每一列的两个 sign 只能共同乘一个整单位。共同局部 signed 框的 determinant 是 C 乘单位。因此
\[
v_p([C^3]\mathcal P(C,0))
=
v_p(l_{137}^+l_{219}^- - l_{137}^-l_{219}^+),
\qquad l_d^\pm=[C^2]\mathcal L_d^\pm .
\]
这是真原 Tate pairing 的整估价，不仅是抽象两个 functions 的外积。

完整 Manin 求和给真实 determinant 的剩余类：在 p=7 为 2 mod 7，在 p=11 为 0 mod 11。后一剩余类为零不表示该 p-adic determinant 本身为零；R29 首段也明确保留这一区别。两原 positive quadratic coefficients 分别是 (2,3) mod 7、(9,5) mod 11。独立的 PR 整主猜想、signed control、无有限子模证明四个原 usual primary 都为零，不依赖 R20 的未显式大素数例外。

**准确作用：** 原 low scalar 现在有第二套完整有限和读数，可验证或转成指定 signed 外积；无穷 p 外积非零仍未证。p=11 只给出两原 primary 为零而这个纯 cubic 的单位性不成立；它不是 cubic 在 Qp 上为零的反例。已付的是 cubic 非零推出两原 usual primary 有限，不能从一位剩余类计算反推该条件必要或不必要。仍须保留其他可行入口。

## 2. #16 R31：全局 primitives 已存在，余下 canonical difference 的水平比较

提交 e1d5c52255ed63a4d85edfea08668f1107431f3b；文件 Astra-2Sha-a091f83b-20261203/results/R31-two-one-sided-global-primitives-and-the-solomon-derivative-of-the-cross-unit.md，blob 7d6f1a473f20a0582809b48f2eb8ece506454d4d。全文已读。

在 R26 的真实原纯圆分线，原两 cofactor 合法除 C 后记 X(C)、Y(C)，其中心 x、y 的 cup 为零。真实目标 W=L(1)χ30003 上 β_c 满射，并有
\[
H^2(G,W[C]/C^n)\simeq H^2(G,W)
\]
对所有 n。两个正向单源 cup X(C)∪y、x∪Y(C) 因而各有全局 formal primitive H_x(C)、H_y(C)。定义
\[
\Xi_p=[H_x(0)-H_y(0)] \ \text{in }H^1(G,W)/\ker\beta_c ;
\]
它不随 primitive 或 cocycle 选择而变，并严格满足
\[
-[C^3]\mathcal P(C,0)=\operatorname{inv}_v\beta_c(\Xi_p).
\]
这里 formal cohomology 是 L-linear 截断的逆限，不声称 coefficients 有有界分母或整 Λ 提升。

当 χ30003(p)=+1、p 惰于 Q(i) 时，原 U=ε^(−15360)=t_f^960，f=120012。该**同一**圆分单位系统的 Solomon 导出 p-unit z0 满足 ord_w z0=log_p U≠0；从而
\[
H^1(G,W)=L\kappa(U)\oplus Lz_0,\qquad
\ker\beta_c=Lz_0 .
\]
因此新缺口可以准确写为：证明 Xi_p 在这个具体一维单位商非零，或将它在无穷 p 与一个共同非零有理 χ 单位比较。给共同 central primitive 加固定 BF 类会在两个轴的差中消失；任何真正全圆分 universal-norm 系统的中心位于核线，不能直接作为 Xi_p 的非零替身。

若存在一个固定有理单位 ξ 及非零标量 a_p，使无穷多个适用 p 的 Xi_p=a_p[κ_p(ξ)]，一个合法的非零原 cubic 锚点即可迫 ξ≠0，进而全部这些 p 的 cubic 非零。p=7 的局部计算只有在 R31(5) / R26 全部**全局**比较假设于 7 也已核后才可作该锚点。R29 独立证明 p=7 usual primary 零，并未自行消去这个 scope 检查。更关键的是，共同 ξ 的存在仍未支付。

## 3. #14 R44：固定差分方程的原总 Hecke trace 已付，代数性仍缺

提交 3c5d1528d73347341b261c21ec56da67ef2cc12b；文件 Astra-TwoSha-421b40c0-20261203/results/R44-fixed-gaussian-difference-equation-and-original-moving-hecke-trace.md，blob 7732fd02fbfabcd8f55b02cf5dbcfebf129a5a8e。全文已读。

固定一次 Gaussian α≡1 mod N，γ=α/barα 非根单位。原完整 theta 形式给同一数域上的唯一零中心 formal solution
\[
b_\alpha H_\alpha(A_\alpha)-H_\alpha=F_\theta,\qquad
H_\alpha=B^{-1}\sum_{m>0}\frac{\kappa_{\theta,m}}{\gamma^m-1}X^m .
\]
所有充分大好惰 p 的**真实完整 moving Hecke trace** 精确等于
\[
-\frac{p(p+1)}{L_p T_s\log_p\gamma}I_{*,F}.
\]
这项总 trace 公式无需 γ 在残余或 principal 角群生成，也无需非 Wieferich 条件。原 usual 无限于是迫该整个源 germ 零。

还须保留两层区别：

- 从 I*=0 推全部首 odd poles 可消，原文要求 ord(γ mod p)=p+1；没有生成性时只知所有 coset 的总 polar mean 零。
- 更强的 whole disk 未投影二次方程要求固定 γ 生成全部紧角群。可逐 p 用 CRT 改选 α 不等于有一个固定 α 在无穷 p 满足该条件。
- Hα 的 formal coefficients 固定在同一个数域，并未证明其在所有原 p-isogeny 目标点的延拓值属于一个共同 characteristic-zero 代数对象。目标点不在形式中心；不能把真实 analytic Hecke trace 偷换为一个已知的 fixed algebraic formal Hecke operator。

因此 R44 的价值是付清原全迹与原 I 的精确关系；现余是一个真实水平代数性 / 非消失输入。已付深层延拓、总 trace 或固定 difference equation 本身不再列为缺口。

## 4. 本会最新已付对象应同步移出缺口

#17 R23（1c0851965dd5e20e82a3084b48dedd028f852688）已用原 Appell 权的整收缩消去共同 vertical pth correction，并把 LT 参数换成 w−w^(p²)/p；余下固定 characteristic-zero J_{d,i} 在移动 p 下标的完整 contraction。#17 R24（83d087370530db719cb56e0505557adb47ae3ba7）的公告另给真实完整 cross-unit γ-orbit 和原 BF 的整格；其原 scalar 是 μ_pχ30003，尚非 R28 两单源的 CM 投影。R24 此处只登记已经读到的完整公告，不冒称本稿核过其全文。

各接口的无穷 p 门仍开放。不要因为存在非零 cross orbit、primitive、generic family、局部 operator，或某些有限 p 的原量非零，便宣布原两 usual 群的无穷 p 量词成立。

