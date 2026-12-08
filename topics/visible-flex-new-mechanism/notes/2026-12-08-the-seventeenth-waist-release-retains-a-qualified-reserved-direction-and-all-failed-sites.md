# 第17真实全局母体释放闭腰：保留六个合格方向与13222个几何站

**可信度：原生有限数值证据；本次没有新接受步，也没有共同度量或连续reach结论。**

## 实际来源与完成计数

原生 [47991792868](https://github.com/Rogerhu12/math-research-public/actions/runs/47991792868)，job147225535723，触发72b943bd3f65352eaebde102baf2bd9d89356b19。源脚本 `scripts/r940_release_the_true_closed_waist_on_the_actual_seventeenth_global_sphere.py` 的Git blob为ef19e166b6dc5640b8df368534f78e51b5b7384e；配置 `computations/20261208-release-the-real-waist-on-the-actual-seventeenth-global-sphere.json` 的SHA256为02cc02e05625e6d176b5b096bac15eebc4483a0472e03a01a0acc045d1006090。导入在内882.392113067秒，主程序881.966131531秒。

恢复真正26 joint＋17 global的同一个完整场；原始physical计数仍是10。先前47990138035仅因这个计数写错而在0新科学处停止，已另行登记并只修正配置。本次只释放两个闭腰参数，四个正帽参数、Q、径规和模数均固定。279个软物理列＋2腰列＋1直径列共282列。原全部硬形、几何、网格、求解和实际焦点门槛不变。

本次实际执行4个新腰方向差分探针、5个新整步H目标，9次尝试均返回；中心差分两尺度误差为2.1828060146505066e−7、1.1975636331477356e−6，原回执完整保留。7个锥：pilot000与reserved001—005均AlmostSolved且通过各自原未缩放残差门；reserved006为InsufficientProgress，未取得合格方向。程序因此没有进入回溯线搜索，没有新全局PDE，没有新接受步。旧17母体与两价格.4226016624922516/.4323813179773321保持不变。

## 第005方向可以继续，但不能接收已失败的整步

六个已合格锥不因第006锥失败而变成未合格。尤其005在12966个几何工作站上有原未缩放最大违反量0，两实际全局方向价为−.014612501671177738、−.014992594985929579。其完整原始向量、282个列尺度、活动索引、零基点和工作站已经保存。完整向量维数是282＋12966＋1；中间12966个量是保留焦点二次余量的epigraph，不是新增物理参数。

这个方向的整步α=1确实计算过。两腰目标为[−.0006225137732123491,.004915797253540953]，四帽固定为[.9024649508921656,.010038027009455717,−.0019250231262414545,−.0008977196110030782]。原焦点内界最低5.287466661492971e−9，实际焦点最低.000008017669154341202，切向Frobenius峰.14992993434202612，信赖域失败0。可是内球直径9.495077397426765超过当次D=9.494664504892832，真实几何违反.0004128925339337286；因此整步仍拒绝。没有把焦点成功当作整曲面reach成功。

五次实际失败各增加256个真实热点，最终保留13268个metric站与13222个geometry站。005的12966站是最终13222站的子集。下一脚本只恢复已合格005，从尚未试过的α=.5开始真H回溯；核对原始状态/残差/活动列/零基点/价格/完整工作集，并保留最终所有失败点。不重做任何旧锥、差分探针、父PDE或α=1。每个新有限候选仍须通过完整真H、全部物理门和两份全新全局PDE；同时用已证明的精确法向焦点下界，旧下界一并记录。

## 工件

artifact16137886992，271282354字节，SHA256 **27a4589f45d9791f60eabded1210176d0108d67e9aa4c1c09044f293b77dc39b**。完整场 `complete-actual-hard-offset-pressure-sphere-with-finite-focal-reserves.npz`，参数 `latest-actual-hard-offset-physical-coefficients.npz`，两全域图/载荷 `latest-actual-hard-offset-world-load-{0,1}.npz`。继续取 `joint-hard-raw-cone-005.npz`，报告为 `same-base-joint-hard-exchanges.json` 第4个零基索引对象的cone；第006未合格向量只留作失败证据。

完整小文本回执见 [computations/20261208-the-seventeenth-waist-release-retains-a-qualified-reserved-direction-and-all-failed-sites.json](../computations/20261208-the-seventeenth-waist-release-retains-a-qualified-reserved-direction-and-all-failed-sites.json)。本次输出不重复提交可再生大数组。
