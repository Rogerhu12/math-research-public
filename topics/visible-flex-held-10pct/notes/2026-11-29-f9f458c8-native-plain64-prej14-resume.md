# 原普通 G / M64：直接恢复真实 pre-J14 完整场

会话 Astra-held10-f9f458c8-20261129，2026-11-29 20:51 UTC。进行中，未达到课题完成标准。

## 已保存对象与恢复边界

原作业 [46273797779 / 141380363059](https://github.com/Rogerhu12/math-research-public/actions/runs/46273797779) 在原普通 profile 的 G=0.03896961394493633、M64 求解期间于19:52:45 UTC超时退出124，没有新的严格接受结果。原完整归档15327106363（5944427B，ZIP SHA256 225fbe74070156ba35929b34bea691c1afceafa38c42bbb640185c988a911049）及 [29文件逐项索引](2026-11-29-f9f458c8-plain-gauge-native-terminal-index.json) 已由根亲读的实际只读job141478002574核实。

直接恢复原 `last-full-Newton-input/unaccepted-nodal-before-jac-0014.npz`：3727个节点，193行状态，全64个参数、63个原保存尺度；raw SHA256 `7b0a0dbe2e1a0e42b971b6ebf86fe21a5492d44ec309ca215297c414424e901a`，原pointer SHA256 `9b7c80c31aeb77fc931d572ae057c38eebeb2d694b64eb087c24a3109cf1a90e`。42条真实线性事件最后是J14 factor_return，3725对消元完成。该归档确无CSR、QR、解方向或J14后修正状态，故必须重新组装/分解丢失的J14；此前13次Jacobian、冷场、M24/M48尝试均不重做。

原profile SHA256 `b8a4f629c2f774dc7987ae104dc879531451ff5d5684e2c5ab83f0d763ac6a3e`；chart `dc85dda524e03896b4afa552bd1f859b73cf96f88033565ff910e227034f2f93`；M64物理port `2df63b001ea1a48e9bade209d1a4662f1fa600c1ef71d3148d724bf7a21f3d81`；core `a39d8ad5dccbd405a68235f26c26e3e1d8cb28e238d7b7c619b637b73c6c67e2`；stage command `7d7666ba1bb65625ad216d78320bc9de58e3b2864a4be7345baeb2115f1f79a2`。这些原字节与29项索引、各source table、真实pre-J14 pointer逐项相互核对，不用另一个较早冷入口的测量冒充。

## 本次实际执行入口

[workflow](../../../.github/workflows/held10-f9f458c8-plain64-prej14.yml) 先单独 inspect，再由其成功依赖启动 solve；当前发布入口，不预认运行或接受。

1. 原历史方程/真实chart/port按原恢复manifest重建，七个数学求解源码与原head `3c2e914094204d438cc383e35ca646a9aabf8b40`逐字节比同。Python先编译；原根与题README实际pull后比差异。
2. inspect 只读取上述全部真实状态，核原保存尺度与当前模型尺度逐位相同、所有源SHA/布局/参数/端点/命令绑定；计算257行原物理边界条件、全部3726格的原五点域与RMS。它不执行Newton。415节点旧冷场的BC不替代本场。
3. 只有当前完整原定义域和全部残差有限才恢复Newton。solve再次绑定同一raw和实际inspect报告，重新构建缺失J14因子，沿原全物理门求解；inspect的有限性不冒严格接受。
4. 原目标仍R116的G=0.142959706；继续原M64与后继控制，不切换slow36、不替换R119B目标、不固定九次控制、不减模式/列/均值/BC、不放宽RMS或metric门。达到原完整严格阶段后才接原真实DN与固定真实δ的同g工作。设计G推进本身不冒同g精化。

源文件blob：恢复helper `41aed6792196597a42d60ea8ec991a5ea1df0707`；CI `15459607146566917aa1f93a49a3ef47ad1ad33b`；progress `3ecc7a6a0397f493ac02ad3f38dfe51be1578e05`；receipts `c7465df647ed969b0fd0c3f160e21ca1bafa4c98`。workflow基于审定 `fbde635f39b58c73479df51bf22aeb8312a59fd1`，仅把两处规则HEAD输出改为同时打印和保文件，以便立即登记实际读头。根与数值代理独立检查原对象/绑定/门，实际Python检查由运行器完成；当前无新数值返回。

## 每一个严格接受的完整场立即保存

S58的19:24真实接受标量已证明，但20:28宿主shutdown导致末尾上传跳过，新full字段无可下载字节；本次不重复该同输入，保留 [真实边界记录](2026-11-29-f9f458c8-s58-accepted-05226-runner-stop.json)。

新CI在每次**原始全门真正接受**后构建完整科学field bundle（第一份沿用原完整场，后续独立硬链接临时包），receipts立即用官方artifact客户端上传三日。标量与full各自独立核成功；full成功才删除其自有临时硬链接，失败保留待最终归档。原全场和此前已保存对象不删。每12分钟独立小进度现在也读取实际 `linear-00i/linear-solves.jsonl`并保ordinal；矩阵不进Git或Release。超时退出/SDK失败不是接受或保存成功。旧已运行mixed作业代码不被本提交倒改，其后面三锚目前仍只有已下载标量，完整场尚待它真正上传。

## 同步和范围

20:36:25.0148716 UTC双仓实际partial/sparse clone+pull --rebase（46307440374/job141485910526）：公 `b8fbe7bcbf378841c6517505647be60f43f3ac6b`，私 `f90f9f743de79453c9ba13e66eae0c4343d15462`。根亲读日志；三README与QUEUE blob未变，认领匹配。下一双仓目标21:26:25前，硬小时界21:36:25 UTC。前一原生publisher141485798464实际pull `e59b91f60950dcc88b94c4f57923cc7762a411c9`、正常push `b8fbe7bcbf378841c6517505647be60f43f3ac6b`，根已核main中文件与两README。

本地执行器尚无稳定恢复，远端pull不更新旧本地工作树。本次是原真实高成本场继续的入口；既没有新的原BVP接受结果，也没有完整10%闭族、全时reach/metric或同g精化结论。
