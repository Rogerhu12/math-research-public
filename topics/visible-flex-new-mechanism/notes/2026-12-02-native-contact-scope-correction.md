# 原 native 接触检查的范围更正

原公开run [46933999156 / job143650468312](https://github.com/Rogerhu12/math-research-public/actions/runs/46933999156/job/143650468312) 实际取得闭、连通、定向、Euler=0且顶点link合格的抽象三角面，以及全正的材料方形图。它当时没有给出独立的全空间嵌入证明。后续若把其“非邻三角候选剩余0”简写为“无非邻接触”或“0接触闭torus”，应按本页限制解释。

## 根独立复核的原源与原回执

root重读原科学blob de284febe05c6a6231c3619bdb8e3200818ed4e7 的 contacts()、separated_dyadic_triangles() 及同一次官log；没有重跑原科学。

contacts先由浮点KD-tree与AABB取对，再以浮点投影和按轴长度缩放的1e−13余量筛SAT。只有 keep=True 的对才进入 separated_dyadic_triangles 的精确二进有理轴判别。实际输出为：

| 原字段 | 实际值 |
| --- | ---: |
| after_box_pairs | 26381 |
| floating_disjoint_index_candidates | 0 |
| proven_separated_dyadic_candidates | 0 |
| disjoint_index_triangle_contact_candidates | 0 |

因此本次对全部被浮点筛掉的对，没有做独立有向判别，也没有在该源/记录中提供整个KD-tree/AABB/SAT的浮点舍入误差证明。实际有理后验循环没有待验对。固定浮点容差本身不能代替完整误差界。与面共享索引的局部空间扇形也不能只从Euler数推其无重叠。

这并不声称原网格存在自交；它准确指出当时嵌入性尚缺哪个证明。原源的 status=complete_positive_PL_chart 可保留，解释为完整正抽象图通过。真实两侧配对后的映射X仍连续定义在抽象torus上，无需预先空间单射即可证明整个图像的直径、同像移相和有限真实标签的全O3位移下界。

原summary9188 bytes/SHA256 c68a6bcd985b7607ea8318d72a4ac08beeadae111267c864340d70ddc3c56134，与原artifact15636177616/ZIP6b63d479f422ffe0b79b7d98fa0c05ed21c4dfb5f84247ea9282330b6af7cbe0完整保留。原实际外时50659471131ns含编译/导入/输出，内时16156957111ns包含于外时；此次只读，不新增该科学成本。

## 哪些后续结论仍保留

[三实际原方相位的完整有理结果](../results/the-three-actual-native-square-phases-have-macroscopic-labels-and-large-metric-defects.md)依赖已存X和材料方形图，完全不需要其空间单射：三组标号下界比分别大于.31145、.30883、.33456，正面积相对tensor Gram缺陷分别超过239、294、155；像始终相同。它们并非本题的C²共同度量闭族。

后来的[真解析entropy与完整真带接入](../results/the-first-entropic-graft-is-a-closed-C2-carrier-of-the-macroscopic-genuine-ribbon.md)用其自己的regular complex、解析level与全图同伦证明闭C²嵌入，不依赖上述浮点接触筛选；该结论不撤回。exact pinned deck只给抽象PL柱的度数一，同样不因此失效。

[新的逐面法向投影与整数绕数定理](../results/one-physical-winding-and-positive-face-projections-give-the-true-entropy-torus-chart.md)专门允许旧X有自交作为输入：只有全部真实面门和整数degree=1通过后，才推出实际X空间单射并得到真解析torus参数图。其首run46988275672刚排，不预填通过。

## 历史简写的解释位置

当前results索引已改正，原官返note加本更正入口。以下历史档原文完整保留；其中简写全部受本页限制，不能继续作为严格空间嵌入前提：

- state-before-whole-ruling-and-global-atlas，第30行附近；
- state-before-levi-civita-and-transfer-adjoints，第44行附近；
- state-before-actual-local-graph-and-canonical-ports，第50行附近；
- state-before-global-graft-contact-test，第46行附近；
- state-before-actual-inverse-and-edge-returns，第32行附近；
- state-before-two-independent-waist-modes，第42行附近；
- open-through-the-three-strict-initial-tubes，第65行附近。

以上均为notes/2026-12-02-开头的对应md文件。原官note“非邻三角候选剩余0”以及pinned官note“返回0个非邻接候选”本身是准确的候选计数；需改正的是将候选计数扩成完整严格几何结论的用法。
