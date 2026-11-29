# 原完整Krylov边界 v22：精确原域多项式内核

**状态：新的公开软件检查已真实PASS并经根完整回读；原生产尚未PASS，主目标未完成。** v21真实终态已回读；v22不删任何原数学返回条件。

## v21的实际终态

生产source 239084a318b5e5a91ddb65ead231a5291b0f8acd，run [46220094927](https://github.com/Rogerhu12/math-research-public/actions/runs/46220094927)，job 141212618922。03:22:53启动，09:13:32在21000秒时限终止，exit124/signal15，非OOM。完整306行B乘法、B到H反包含、306行原Y/X均返回；随后原域boundary只返回96/306，终门未完成。完整已解码job日志按UTF-8（含初始BOM）字节数及SHA-256为：

974632；32cc855d5e5a23dfd5df5f9f7c3550df8c588bee17bf797d9bfc32f042e455f0。

日志/矩阵不入库；原run保有输出。前一软件PASS属于[v21原记录](2026-11-29-original-krylov-boundary-v21.md)的run46219042982/job141209475488；不把旧PASS移给新实现。

## 同一公式的本地多项式循环

原v21的original_krylov_boundary_rows.py整个文件及此前45个软件源哈希均保留。新binding仅替换BoundaryPlan和CompleteRowProducts两个实现。对原quotient列度数、链长eta和被接受的NORMAL余式给出的反向多项式W，仍计算

$$r_s=1_{d_s=0}h_s+\sum_i\lfloor x^{-\eta_i}h_iW_{i,s}\rfloor.$$

W未换成pivot约化余式。FLINT执行完整多项式乘法，nmod_poly_shift_right只作上述准确单项式商、保全部剩余系数；每行还由未改外层逐项核完整rB=h。B/C的右乘也保整个原域系数，无取值、随机投影、截断或分式求解。每个原实际常数域分别打包；二次域使用其真正生成元关系z²=u+vz，逐系数回到原域核对，不把两份不同域识别。全链、原Y/X、双包含、两实际不可变右视图及原厚几何门均不变。

## 新软件请求及资源

请求ci/original-krylov-native-v22-software-request.json固定48个源：旧45个完全不变，加新内核、binding和检查器。新增三份小输入在原素域、通常二次域和非二项式二次域直接对照独立旧boundary公式及Sage完整乘法；另核高次完整乘法和另一实际右视图。之后在同一容器原样运行旧v21检查器，保全部8个原图、零链、零主元、非循环二次域和4个负拒绝条件。主机验证完整新旧输出、源/run绑定和真实内核调用计数。

固定镜像、4CPU、16GB、network=none、只读源码和420秒+15秒终止，与旧软件环境相同。本地只做文本/哈希/AST，没有导入或执行数学代码。新增workflow仅手动触发；两库并发检查在2026-11-29 09:36:13 UTC实际查到至少25个运行job（一个大矩阵run分页尚有额外可能），故此刻没有启动新任务。token的REST读取曾遇403 rate limit，改用已连接只读工具取实际job状态；Git实际pull和README核验照常进行。

通过新软件之后才接同一原生产任务；生产最长仍为21000秒、完整返回条件不变。新实现未运行前不把速度估计或旧PASS写成完成。

## 固定文本哈希

| 文件 | SHA-256 |
|---|---|
| original_krylov_boundary_native_v22.pyx | 94773c2d3fae5bcab028502f5c79126791bf6b996e5432612b8cfbc885065200 |
| original_krylov_boundary_native_binding_v22.py | 68584934558ee732d14e9f3493b077ae10297332e778b22ca904c3427bf6e5f3 |
| check-original-krylov-native-v22.py | 23431a49a35d175821f8afd860438f9e65c9e096f11a6eb2bfb94692493c7e73 |
| launch-original-krylov-native-v22-software.py | d6d9eb583408c39aab92ff9d7cef5a95950b874b927292ffbb6c3ca715cedcad |
| original-krylov-native-v22-software-request.json | ab8ad54cdf924e090d1a951d56214d055fe59201d008ed9cfdbec6143a7b110d |
| rank2-sha-original-krylov-native-v22-software.yml | a82a008078351786b6e0bb1269152c09b2a146cb0d87d6944c126682d19683aa |

源清单SHA-256：f709a798f1acfe1bee79bbb7631fa6502b6be2d7f500f628f653c2dff8dfcdf6。

## 2026-11-29 12:49:09 UTC — 执行器中断下启动同一公开软件检查

执行器仍不可用，不能实际pull或用CLI派发。根README8的GitHub集成备用通道允许小文本更新；本次给同一workflow增加只匹配自身文件、仅main的push触发，原手动触发保留。没有改数学源、固定请求、48源清单、完整新旧图检查、容器资源或420秒时限。launcher原本把实际workflow SHA-256写入同run见证，workflow不在48源固定清单中；原记录的workflow哈希保留为修改前版本，待本run读回新哈希。

12:47:34—12:47:43 UTC逐14个非归档owned仓库核in_progress/queued/waiting/pending/requested并读全部16个实际job，均无分页遗漏/错误，未完成共16，本次加一为17≤20。12:48:39前读自10:50起103个run的两页，无native v22已有run；旧断连会话17934没有可用终态，不据此重复一个已知作业。新提交只请求一次软件检查；尚未把触发请求当作运行或PASS。完成后以实际run/job/同源完整返回为准。

本次API读公开 2587359c8f5b95c17baec27ae440b51ef8b61324、私库 370eb16304ca887636949ca696883e3a0d1077dc，四README同blob、QUEUE保持；实际pull仍为公开10:50:32/私库10:49:59，恢复后立即执行两库pull及README差异核验。

## 2026-11-29 12:55:05 UTC — 新公开软件真实PASS及根完整回读

source 86535e20039ca1e87086c926286cc2adbd9b7a47，run [46264245823](https://github.com/Rogerhu12/math-research-public/actions/runs/46264245823)，job 141350525537；12:49:53进入容器，12:50:16全部返回，六步终态均success。根取得完整解码日志（UTF-8含初始BOM），对五对唯一RESULT/SHA分别重算，并恢复完整attached stream及checker原字节，均与host见证一致。三实际常数域的直接检查与同一次旧完整图检查均返回，真实native计数覆盖两种原常数域。4CPU/16GB、network none、源码只读、无凭据、退出0均为实际合同记录。没有执行原rank306生产，不能把软件PASS当作原厚几何结论。

| 对象 | bytes | SHA-256 |
|---|---:|---|
| 完整job日志 | 56182 | ddc306da5dcd469f19383a93d8558b8fe5f2eaf206671841bd50a213ec5337f7 |
| 新fixture | 3723 | 458afe187f2ecf9d822a0bd801f7c1b0a099ab42cb16cfac4ec6d2ddde9b1f7a |
| PUBLIC | 10725 | ff9990de74379c967eb2640e11614f204097a217811be17bec936c6e9d47c711 |
| HOST | 820 | 2821892060acd5bcb7cd54309606a8be0c33cadae63e7d5b331a80a4d8ad7c1c |
| CONTRACT | 6476 | 7b45297de3fa52c5e7a123612f47f34878460b6dab99eb738336568d5b09c963 |
| runtime | 508 | b8fe46a2c1f4cd885f7a20952f8dcb0921ce66cd0b2bee4f567bb9f2c41b1926 |
| 完整attached stream | 24920 | d23e2d950990f3281c879fd29dd1c3370faadfa27a59ccfb443f0276885490df |
| 完整checker stdout | 6915 | d51fa0cccfb3e64ce59d1013c381fb1ce1bcb6790e19408116f08aa8dea9c215 |

同一次保留的旧boundary fixture SHA 9878dc12bb6bbcb35c95ed069dcb252f4b687346be900a39e1cc7b4940c3da27，完整旧graph SHA 951d375e5bcc8d9ab5566ae834e4fe084c7869aba01a579b5cf11e3d111b22ea。48源清单仍为 f709a798f1acfe1bee79bbb7631fa6502b6be2d7f500f628f653c2dff8dfcdf6；本次实际workflow（已加窄push触发）SHA 7f39eb9a5eefd77161c63d52d196b49f8e0709d57f6427cb90b4e2f3791c308e，launcher仍 d6d9eb583408c39aab92ff9d7cef5a95950b874b927292ffbb6c3ca715cedcad。仅这些源、参数、实际run和哈希入库，日志/矩阵不入库。

实际pull仍因执行器不可用停在公开10:50:32/私库10:49:59；本次API新父 ec5a9c4b640cc135627df7ae8e726a73cdc873e6，四README同blob、QUEUE保持。下一项是同一原生产的源码重建与有真实软件见证的部署，所有原门完整保留。

## 2026-11-29 13:03:16 UTC — 真实软件PASS后重建完整112源生产，账户额度阻止启动

旧盘草稿不可读，本次严格从已推v21 source86535e20039ca1e87086c926286cc2adbd9b7a47上的源和已核新binding重建。12个producer、10个launcher文本替换逐项可逆，逆转后恢复旧文件完整字节；全部数学gate函数保留。旧103源清单025277e4e00084b4372f8601b17155b4fbe1436cb38d0f9d80b404c08b5f64a1、软件48清单f709a798f1acfe1bee79bbb7631fa6502b6be2d7f500f628f653c2dff8dfcdf6均完全不变，新112清单514581d800ec4447d829b8951671e64f58c0d937aad8e3b83d1a8b3b1a6fee3f。先运行当前G14，再安装native BoundaryPlan/CompleteRowProducts；原同一几何源清单纳入新模块，终门还要求真实native调用计数。

真实新software source/run/job及fixture/PUBLIC/HOST/48源/工作流/launcher哈希写入两入口见证；保原两PASS读者、全部306 B/H/Y/X、原八个完整投影、整项乘法、双包含、原后置ideal、四端点及全部nilpotent条件。新执行前不宣称性能或数学PASS。执行器未恢复，未本地执行Python/数学；只作文本可逆性和SHA-256核对。

13:01:54—13:02:08 UTC枚举14个非归档owned仓库并读取所有运行job（含矩阵展开），实际22个未完成；queued/waiting/pending/requested均空，无分页遗漏或错误。因此本提交workflow仅workflow_dispatch，**没有启动新任务**。额度回到加一≤20后才启动；固定4CPU/16GB、network none、只读源码、原21000秒不变。

| 新文件 | bytes | SHA-256 |
|---|---:|---|
| scripts/produce-original-krylov-native-shadow-v22.py | 39264 | ebb69d0a46b212e13b5181ef0e91096679e1903ff613881527f2185955980a9a |
| scripts/launch-original-krylov-native-shadow-v22.py | 30506 | e195874c55f698047f744b5733974159f46355e0f6dd299ac73e88f831c94bd9 |
| ci/original-krylov-native-shadow-v22-request.json | 13752 | 31a61942a7f772cb6cf1823d0b9a3c13f6312f0b3b26d716f64cef999c35da65 |
| .github/workflows/rank2-sha-original-krylov-native-shadow-v22.yml | 1235 | c8aeb97e900dae511e27527d0b167e242e0e4ed81642fdf52235b1867c053c2f |

本次API读取公开 c828e7f7f8c27ddede0ac5ba948bdcb0650d71d8、私库 aa53216561c13fb87b56ccb65ee263f12038b699，四README同blob、QUEUE保持；实际pull缺口如HANDOFF，不能用本记录替代实际pull。旧失联草稿哈希不冒作本次新源哈希。

## 2026-11-29 13:24:20 UTC — 在账户额度内请求同一原生产

13:23:18—13:23:27 UTC重新枚举14个非归档owned仓库，逐in_progress/queued/waiting/pending/requested及全部实际job核查：11个未完成job，其他四状态无run，无分页遗漏/错误。本次单作业加入后12≤20。执行器仍不可用，故依根README8的备用通道，仅给已经保存的新生产workflow增加main窄push触发（四个专属文件），同步固定request中的workflow哈希。原112数学源及其清单、实际软件PASS见证、全部原门、容器4CPU/16GB/无网/只读与21000s时限均不变。

本次workflow SHA-256 b2f120671a182cbdd144c6551f210e791d6bfbc5f1196e40d283c08e1bb75112，request SHA-256 c37de834337d59686e798acd5b924169e43d99e71d6c01b9ba64e904036baef3；producer/launcher与上表一致。这是一次实际触发请求，待取得run/job后记实；尚无新的生产PASS。API已读公开68afcb784d3cebb0e94b8b98013fed3dcd57ee4a、私库3c566641554b2892bfe2c07b48a04391a9f084b5，四README/QUEUE保持；实际pull未恢复。

## 2026-11-29 13:33:13 UTC — 原生产实际启动

实际source53100ada5da2c29b1e03ce5fa06b10dc87590a3f，run [46267290603](https://github.com/Rogerhu12/math-research-public/actions/runs/46267290603)，job141360000052，attempt1。13:24:29开始，checkout成功；固定镜像于13:25:07拉取完成，原完整计算步骤自13:25:07运行。13:27 job仍in_progress，完整job日志端点尚BlobNotFound/404，故尚未核读G14/实际native计数/终门，也不作生产PASS声明。按该真实起点21000秒到19:15:07 UTC；仍按实际终态和完整日志核验，不以预计时间替代结果。


## 2026-11-29 — v22原生产的真实终态及剩余瓶颈

原source仍为53100ada5da2c29b1e03ce5fa06b10dc87590a3f，run [46267290603](https://github.com/Rogerhu12/math-research-public/actions/runs/46267290603)，job141360000052，attempt1。根在19:20:38 UTC取得终态：failure；计算步骤在19:15:07收到signal15并exit124，准确到达原21000秒上限。主机明确返回pipeline incomplete，**原生产没有PASS**；不是内存退出，也没有用已通过的小型软件替换原返回。

根取得完整解码job日志，保初始BOM，以UTF-8重算为942591 bytes，SHA-256：

\`af5c44ef0f30a6f0390667250e940fc5c445fba657774e2a4ecb873f19c2aa7c\`。

逐条解析全部16对RESULT/SHA，严格对原JSON字节重算，16对均相符。当前G14、实际生产binding、原两hook和两次完整原infinity row包含回执均返回。固定请求112源、前103源与48软件源见证保留；没有改原系数域或厚几何输入。

瓶颈可从真实stage定位：18:06:33之前原2255长的全部商链关闭；18:06:49全部306行、全部2255个依赖边界保留；18:07:10完整306行多项式Hermite边界组装完成。其后的canonical row full polynomial B product在19:09:25最后报告160/306，随后至时限仍未完成。该阶段每行仍需在原域验证完整的rB=h；不能因为已经得到候选H就删除这一核验。原Y/X、另一原右视图、双包含、postideal及最终完整投影返回未全部到达，不声称这些终门已通过。

本次不原样重跑。若继续计算，须在保留同一完整rB=h与后续所有原门的前提下，查清当前actual complete-product binding为何仍耗时，再给新的独立软件对照和实际资源证明；旧native软件PASS不自动给新代码。固定系数素数29的原AJ shadow，即使将来完整通过，也不等于主目标的无穷个系数素数p。

日志与矩阵均不入库，只登记源、参数、run、字节哈希和实际结果。19:20:38本地执行器实际仍“No usable execution environment”；本次小文本使用根README8备用通道，不把API读当成实际pull。
