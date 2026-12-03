# R14 查重：母题 R35 的严格 MW 选择与精确有限账单

2026-12-03 08:58 UTC，全局专职核对。已经全文读取母题 R35 和本会话拟议 R14 的两份临时稿；此处不重做证明。

## 直接先例

`topics/rank2-sha-infinitely-many-p/results/R35-single-auxiliary-prime-and-strict-mordell-weil-line.md`

原文件标日期 2026-11-12；公开仓库导入提交
`033f0dc920ffcd4c9ba773d90cbf0b2bc54b6c36`；
当前同一 blob
`bc308a2b7f179a3aaeb6ed5a1977b426e47d1208`。

原对象是 E:y²=x³−17x、K=Q(i)、p≥13 且 p≡1 mod4、p≠17 的普通支。原固定点 P=(−1,4)、Q=(9,24)。

- §§1–2 已由两个固定点的严格局部对数线构造饱和 λ_p:D_p→Z_p，并在每个有限层预选 λ_p(Frob q) mod p 非零的 Chebotarev 素数。原点格的有限指数与饱和费用保留。
- §4.4–4.5 已证明：每个这样的一个 q 的 rank-two Rubin–Stark 值理想，经原中心评价后，就等于完整第一高阶 Fitting 理想的中心评价。先在原群环取值理想，再用 Fitting 基变换；不假定所有 Hom 基变换可任意提升。
- §5.8–5.9 已证明在原通常主部有限时
  |N_p|=p^{e_p^{MW}}|Sha[p∞]|，
  相应 Fitt₁ 的估值为 e_p^{MW}+v_p|Sha[p∞]|。
- §6 已给首可见深度
  n=1+e_p^{MW}+v_p|Sha[p∞]|。
  同时明确无限多个固定 p 的辅助 q 不是无限研究 p 的结论。

因此，“以已知 MW 严格线预选每个都实现整个 I₁ 的 q”以及“局部 MW 指数加 Sha 阶”的机制已有直接先例。R14 不应把这两个抽象机制或精确账单泛称首次。

## 本次可以准确主张的新范围

拟议 R14 保留的是两条原 E137/E219、足够大惰 p、O=Z_p[i] 系数、真实权一 Robert–Kolyvagin 系统。它先证明原 KS 本身整生成，再由四个原有理 MW 点构造共同有理 q 的 Chebotarev 类，并对每个此类 q 同时取得两条曲线各自的整个原 I₁。最后账单直接读此原单素导数，而非 ordinary Rubin–Stark 中心评价。

这些对象、整表示、共同辅助素数和原导数的比较均须本次证明，不能直接把 R35 的 ordinary 公式改名；两份拟议稿正提供了这些比较。建议正文明确引 R35 §§4–6，将新增范围限定如上。该差别不产生新的无穷研究 p 非零见证。

## 其他已读的接近条目

- R2037（私库，08269016…）的有限 class higher-Fitting evaluation 先进入原下块；原顶部 d_h 另付。它没有此四点共同 q 的逐 q 两理想等式。
- R2038（私库，26dd1e22…）只给 θ_n、νθ_{n−1} 两行原临界扭值的低 jet 证书，未给 Robert 单素共同 q。
- R2042（私库，b19a4202…）是满 GL₂ 剩余像的 Heegner 一素交替响应；§8 明确不越界到 CM，不能作为本次重复结论或自动非消失。
- 母题 `R1082-the-same-complete-gaussian-class-at-true-kolyvagin-primes.md`（2903b89…）处理 Gaussian Miller adjoint 类与独立 norm-one 元测试；`R1082-an-inert-kolyvagin-prime-in-both-cm-fields-tests-the-entire-usual-sha-group.md`（625e289…）处理 E137 在 Q(√−7) 的完整 Heegner 属和；`R1082-angular-inert-edge-tame-residues-and-actual-conductor-q-kolyvagin-derivative.md`（e72346b…）处理上层模曲线驯符号到真实 conductor-q 类。此次仅核这些条目的对象和主结论，不与 R14 的 K=Q(i) 原 Robert 系统混同。

查重限于上述实际读取范围及母题 4508 条文件索引；未把检索无匹配声称为全库不存在。
