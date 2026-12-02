# 首次真实连续局部皮单图返回与精确保护带接入口

**可信度：前述有向局部图定理的实际整数/有理证书返回；范围仅为真实连续局部单图。课题未完成。** 2026-12-02，Astra-new-mechanism-4fe8b2c7-20261202。

## 输入、可复现入口与实际费用

[run 46964156517](https://github.com/Rogerhu12/math-research-public/actions/runs/46964156517)，job143760226452，source commit09e6893bacc299c5c81cf4b5252a1a06ebbf2c68。
脚本 [torsion_helix_true_local_skin_graph.py](../scripts/torsion_helix_true_local_skin_graph.py)，Git blob948712890b8ee4aad899a80d86cb266887c47752，SHA-256 `1cc94b740bd26444ac4808f1f4d54f0c28d95c0bf49ae7751e55b3fb7f2818d7`。完整参数 [run-true-local-skin-graph-20261202.json](../computations/run-true-local-skin-graph-20261202.json)。

这是同一852 corrected-weight站点、4096真Frenet节点，r=5020973152562819/18014398509481984、K上界4、三次宽度3/200、3/100、3/50、各13/25/49列、zcap=1/50的首次计算。signed normal为+(N+uT)/sqrt(1+u²)。全部节点间界按[连续局部图定理](../results/the-continuous-finite-skin-as-one-graph-over-genuine-local-frenet-columns.md)转移，表中小数仅显示，真正比较使用返回中的exact有理数。

输入SHA-256：
- cloud `2d41d7d918d4fde56076d3cf0e2777ba607b1da60c10bd403883f9b371706732`；
- true core return `58e42bef4b9727835b7eabe0c9f78967de39a24ecfcdd227b35b7e9a4a7b40ad`；
- finite archive `b1da22b8cc8747063059ee777dc1387c3908cb785eaa23c1fdc400abe695556f`；
- true support return `e7b1aaf2105f0bcdb2a03880d95921366310849f3ef70af6a398471a2d41628f`。

外层实际入口/导入/输出收费4,229,346,375 ns；内部summary的science_ns为4,093,234,483，另内部打印4,093,559,729，均包含于外层，不能相加。summary8523B，SHA-256 `036b25bb2157eba739bedc2d528cc5170d68a43de247a645a550f6e0838537ff`。官方artifact15650830881/7399B，ZIP SHA-256 `02f1da19855ae596178f5e541a0a76b06f152f5eac6ebc2cf7053203739b8956`。不把可重算summary/NPZ/二进制复制进Git。

## 全部三行实际结论

| 真半宽 | 列数 | 全label的E=abs(S(P))上界 | 统一竖导m下界 | 充分根半宽E/m | 整连续单图 |
|---|---:|---:|---:|---:|---|
| 3/200 | 13 | 0.0001630276507686845 | 0.4881305995145498 | 0.0003339836734898753 | 通过 |
| 3/100 | 25 | 0.003363721610127529 | 0.3519051986354008 | 0.009558601643769938 | 通过 |
| 3/50 | 49 | 0.012963381405437143 | 0.18606133242622855 | 0.06967262480815026 | 未证 |

三行的真局部管注入均通过，余量分别.7333333333329696、.6891112823144189、.5803511205197841；共用的远core中心距离有向下界.2410378171087027，原网见证[59,224]。这些是连续管证的组成，不是整个闭皮的reach。

宽3/200的实际primal上界.00011213872618058047、dual下界−.000001159897511824105、强凹gap上界.00006502958594516513。全label梯度偏差≤.029246699066020315，根的一阶s/u界.056819941997309144/.056714285692747335；C1,1图几乎处处第二型范数上界3.7912871148777882。

宽3/100的primal上界.0004898408800813367、dual下界−.0030401575570381642、gap上界.0031539910687152376。梯度偏差≤.16528412255998842，根的一阶s/u界.5160873079832509/.49465467812464625；几乎处处第二型范数上界5.361374405868014。这个上界不能当整个曲面的合格曲率，也不是实际曲率违例。

宽3/50的primal上界.0023046947787604827、dual下界−.012308576353500696、gap上界.013116932548850706。虽然m>0，但充分根半宽.06967262480815026超过已控制的.02，因此根/其导数/第二型字段均为null；没有该宽度的单图证。不能把false解释为真的多图、自交或整个宽度类不可能。

两个通过行分别证明该局部皮为连续真Frenet柱上的唯一C1,1图；它们没有证明皮与P逐点相等，没有全皮reach，没有闭曲面共同g，也没有任何有限宏观连续弯曲。

## 立即接续的第一次新输入

以已返回的local summary/官方artifact锁定 [run-entropic-true-ribbon-graft-20261202.json](../computations/run-entropic-true-ribbon-graft-20261202.json)，脚本blobce8a7fe7eeef15b3dbe0a1af3d6a3b8298a15248不改，tau=1/100000000、保护半宽3/200、最大肩半宽3/50、bits24。配置保18个本地递归依赖blob，不重本页13/25/49列或原Frenet根；直接读已证局部常数。

首次entropy/graft工作流blob e770bef22ea9f9cb69a98fb48b5f854f6eb6c461先在finally把return写成summary，再结束外层计时。配置blob c9959d8efbf4764ae9baf5c438d17600ebcfa366。新计算只验证corrected-weight regular complex、同权整entropy层、真正精确P保护带接入和新整径/材界；若旧tet不适用才生成一个新候选并整数验证，保新的regular-state供后续消费。宽3/50原单图不足的事实必须保留，不得用另一行偷换。

[整肩有向曲率定理](../results/a-two-dimensional-interval-curvature-test-for-the-true-entropy-graft.md)对应最终纯源1458815455280153d10cd48b96325599a57b153f已核，但尚无实际输入或科学运行。必须等实际graft及d961肩回报后才配置；接入后的全曲率、远normal-ray接触、全时共同g与独立整像变化继续在open中。
