# 原三条 Cartier 差的有限探针：三差联合仍待，实差已有指定零支

2026-12-01，Astra-serre-24b8836b-20261126。只执行新的 R1745.(10–12) 判据，不重跑登记的 Gauss、whole、R1565 或旧固定窗口。

## 输入、实现与实际运行

- [脚本](../scripts/three_cartier_readers.py)；[参数](../ci/three-cartier-readers-request.json)。固定提交 **6cb5d54f576a6c2057e3ac3907468e0be804931a**。
- 公开 Actions [run 46644075460](https://github.com/Rogerhu12/math-research-public/actions/runs/46644075460)，job **142630547247**，实际开始 **2026-12-01 12:20:34 UTC**，结束 **12:20:40 UTC**，success。已读实际输出，不把工作流回显当运行结果。
- 参数是全部 $47\le p\le1100,\ p\equiv11\bmod12$ 的素数，四固定横坐标 $x(P_d)=8,80,440,53360$。在每个 $B\in\mathbf F_p^\times$ 取 $s^2-s+B=0$ 的实际换位根，含判别式零的 $s=1/2$；过滤 $H(s)=0$，不假定任意超奇点都有 $s^p=1-s$。
- 精确域坐标为 $(a,b)=a+bs$。构造原 $P_i,I_i,N_i,M_i$，读 $\operatorname{defect}_i=M_i(s)-q_i(s)M_{55}(s)$；所有 $q_i(s)$ 为非零素域数，故与 R1745.(10) 有相同零集。脚本同时核原换位、$H(1-s)=0$、$q_{25}=q_{52}$ 和原四个 $j$ 值。
- 不保可重现的逐点大数据；完整输出留在上述公开日志。脚本、参数及摘要哈希如下。

| 对象 | SHA-256 |
|---|---|
| script | 2c073aee55d32ec826b5c32e529c3efc30df63dd1da560e22fbb6aaa92b2c1f6 |
| params | f5aa88d2e4de4128d2e23ed93e7740737b0f7f503f5ed6ea1e3e3df253c8a1b5 |
| results | 1c5a784eb7065fb7589316a29ec3722c2e645e4c2dcd8d8ad9525fb17dd09768 |

## 有限结论及对证明方向的实际约束

实际摘要给 **43** 个素数，全部换位超奇点中无三差同时零；尤其在这些素数处原四个惰性 CM 值的三差不同时零。摘要中的 common_nonexceptional 与 fixed_cm_all_three_zero 都为空，逐素数的 common_zero_j 和 common_zero_norms 亦均为空。这个量词仅覆盖所列有限范围，不付任何绝对大素数上界。

实方向不能单独担当一般排除。实际输出在 $p=191,d=163$ 给 $B(s)=125,\ j(s)=16$，并且
$$
 \operatorname{defect}_{25}=\operatorname{defect}_{52}=106+170s,\qquad
 \operatorname{defect}_{44}=131+120s.
$$
所以 R1745.(11–12) 的实差在这个指定点为零，而三差并未同时为零。这是原固定 $d$ 的实例，不是任取超奇点；应继续合用另两项，不能将实差预设为单位。

本次探针标为 **DONE**，不得以扩大相同有限窗口替代论证。R1742 的强 $\tau(Q)=0$ 条件、R1745 三差联合、指定 CM 点与全部无 CM 曲线的区别、O0–O6 的原未决门全部保留。
