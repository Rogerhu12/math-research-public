# 指定来源增量核对：2026-12-03 08:29 UTC

只读增量审计。以下不修改主命题、不重跑已登记证明。

## 1. 母题没有新路径提交

公开库 topics/rank2-sha-infinitely-many-p 的路径提交列表截至本次读取，最新仍为 e6a0056de09a04f1c76674997dd5fea2646751cc（2026-12-01T23:36:18Z，rational squareclasses exclude central cancellation）。这只说明该路径的提交时间，不声称整个库无新内容。

## 2. 正 39 原首系数扩大 prime 范围：已付比较，不是非零

私库提交 d4f92f49ce3e1e664a2dbf24f100e2321d013ef7；
topics/bsd-rank-two-sha-finite/Astra-Sha2-834295e7-20261202/results/R78-appendix-all-good-split-first-coefficient.md。
112 行全文核读。

保持该会话原正 39 曲线、完整旧标记、quartic root u^4=-39、Igusa frame 和 raw Kummer 归一。对每个 good split p>=17，原 r_p=B'_p(0)/eta_p 属于 Z_p，且

r_p!=0 iff usual Sha(E39/Q)[p^infinity] finite；
在有限分支 v_p(r_p)=w_p+length(Sha[p^infinity])/2。

原文明确不将其他整 Katz 全盘归一都扩到同一 prime 范围，也没有证明任何新素数处 r_p!=0。不能作为本题 E137/E219 非零输入。

## 3. 正 39 全支撑范数伴簇：原可除余秩仍在

私库提交 24c6afa65ddc90b9913040a2d252af265a39f4c2；
topics/bsd-rank-two-sha-finite/Astra-Sha2-484698d4-20261201/GAPS.md 的“同一全支撑在真正范数伴簇及整个扩域范数核”新增段。完整新增证明已读，未重读整份此前 GAPS。

用原全部 r 个 Selmer 行选实际辅助素数和全导子 eta，L/Q 次数 p，A=ker(Res_L/Q E -> E)，pi=1-sigma。该辅助 A 整个 Sha 有限，pi-Selmer=0、Sha(A)[p^infinity]=0。

但是原 G0=Sha(E/Q)[p^infinity] 到 GL=Sha(E/L)[p^infinity] 的 restriction I 单射，corestriction C 满射，并且

I G0=p GL，ker C=GL[p]=I(G0[p])，维数 r-2。

原可除余秩 c 不变；有限因子 p^{b_i} 变为 p^{b_i+1}。证明保留了全局点范数像只有维二、局部范数商维 r，因此余核维 r-2；没有把全部 Selmer 评价像当作全局点范数像。

这可直接参照 actual augmentation gluing 的风险边界。rank0 辅助 Sha 有限或某辅助残余 Selmer 为零不消去原通常 Sha 未知余秩。

## 4. 新公开作者 GitHub all-rank 声称已有直接来源审计

私库提交 03492943092cbec74e0256f5b0bf4027ade8b488；
topics/bsd-rank-two-sha-finite/Astra-Sha2-834295e7-20261202/notes/global-ofi-finiteness-chain-audit.md。
111 行来源审计全文已读。本代理没有独立读取外部 PDF，不冒称进行了第二份 PDF 核验。

原外部来源：
JEsca1997/Birch-Swinnerton-Dyer，固定提交 3901934f4e5f7d694f87a0192269760443c8074e 的 BSD.pdf。
该审计记录作者会话实际校验了 PDF Git blob 1d6b16a6d21f76b2bdd37fb2c80ec0b97044e0ee、全文页数11及相关精确页码，并针对 Theorem4.2 T1–T4 给直接反例。

完整证明的失效环节包括：
- Lambda/(T^r) 的 characteristic order 是 r，而 coinvariants 的 Z_p 秩是 1；不能把两者认同。
- Q_p/Z_p 有有限 corank 但不是有限群；必须证明原 usual Selmer 的 corank 恰等于 MW rank。
- classical interpolation 不给 complex s 与 p-adic character 变量的中央导数阶相等。
- 各 primary 分别有限还需同一曲线的有限支撑；单一 eligible prime 结论更不足。
- 其辅助算子定义 Df=f'、If=integral_0^x f 时，[ID,DI]=0，非求值算子。

这些是不采用该固定稿作为定理的明确理由，不是反驳 BSD 结论。用户允许引用仓库已登记结论，因此无需在本题重造这份来源审计。当前主节点未获新的正向输入。
