# mixed15 真完整锚之后的全变量续接与实际 DN/固定g入口

## 目前的准确状态

首个新的固定物理mixed15输入已在run46299708489/job141462119995实际严格接受，943节点/全部原门通过，详情见[首真锚](2026-11-29-f9f458c8-native-mixed15-strict-anchor.md)。本文的后继完整执行现以这个真正返回启动；原598点prepare本身始终单列为初猜。

## 恢复原完整真场

`resume_f9f458c8_mixed15_transport.py` 从该原run的输入与返回artifact恢复同一绝对布局。它要求collector的accepted=true，并以accepted_gauge重核原run/raw/physical quintic、所有原source/input SHA、实际全24p/23尺度、全部原RMS/BC/独立metric门、实际G=.0002、固定有理profile及真chart/port。原初猜seed字节另以事件提交cb573a8ddf15638545cea1445b05e8bce65771eb中的51deb版本核验。首accepted本身不重新求解。

新增seed的可选mesh参数只让同一个物理解析种子在已经真实接受的全部x节点上重算全部73态；默认初猜算法不改。它检查完整严格递增[0,1]和每个原profile断点，全部节点与尺度一致才用于运输。

首个新目标G=.0003在原真网格上构造完整三阶场，并以
\[
 Y_{\rm pred}=Y_{\rm cubic,new}+(Y_{\rm accepted}-Y_{\rm cubic,old}),\qquad
 p_{\rm pred}=p_{\rm cubic,new}+(p_{\rm accepted}-p_{\rm cubic,old})
\]
搬运实际完整场与原初猜的差。这里Y是全部73行，p是全部24个原物理参数坐标；没有固定第九模份额。新实际δ和G来自真正新的flow/core，预测随后照原全方程与所有门接受或拒绝。

第二个实际真场取得后，用较旧原PPoly(axis=1)在最新全部节点评估，全部73态和全部24p同时作两锚secant。较大步失败按原程序退步；升频也由完整原模式提升与相同G的原门控制。R119-B的系数向量只作为距离诊断和目标G=.1422的来源，实际高控制从不被强制等于该有理核。

## 真非线性尾、固定g与执行记录

到实际目标G后，`mixed15_actual.py`绑定这个真正物理profile和本支目标G，进入完整原非线性DN。只有DN全门通过，才冻结其真实返回δ及全物理支持，再进入原first_fixed_actual。进程重入的--native-source经过同一实际入口，故不会继承旧.142959706目标。回执将actual_profile与target_gauge_reference分别列清；引用R119-B不声称其核等于本支实际返回核。

每个严格接受即时保存带实际a9/G的标量artifact；第一个新接受还保存完整场，终态保存最新完整原节点/p/尺度。仅mixed15后继增加12分钟的原标量快照：只读原phase、原linear-events/linear-solves完整行和原子pre-J指针，过滤有限标量、记录原mtime，单份<10KB/3日。不读取大NPZ/CSR，不改变科学命令/信号/输入/验收；服务失败不阻原计算。原有G001/G012流程不加载此辅助器。

共享程序每50分钟实际pull根/题规则；变更或读取失败按已登记规则退出并保存原状态。执行主程序、全部物理输入与原返回的哈希将由真后续job逐项给出。最终完成仍需同源闭图、全时metric与嵌入/reach、固定H、整像差/全E(3)、同g多方向精化及多t网格，不能以本代码或任一小幅前缀结束课题。
