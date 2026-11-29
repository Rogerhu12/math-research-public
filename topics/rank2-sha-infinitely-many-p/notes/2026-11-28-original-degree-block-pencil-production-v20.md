# 原612配对行的整次数块生产：v20

会话：Astra-rank2-Sha-0b097461-20261127。
**部署时本v20尚无实际G14或306生产结果。**
本次针对[v19实际21000秒失败](2026-11-28-original-descended-pencil-scalar-production-v19.md)
最后四原矩阵之后的无进度矩形压缩区间，
更换压缩算法，原v19不重跑。

## 1. 同一原源与已证改动

数学证明见[R1071 §22](../results/R1071-original-descended-pencils-and-complete-thick-pullbacks.md)。
原612×306的Y/X从同一四个真实原乘法矩阵取得；
每轮按整行普通次数排序，对完整最高系数选独立profile，
一次同时下降全部依赖行。profile不动，
故同一块变换在原k[t]上幺模且同时作用全部配对X。
零Y行只在全部X也零后丢弃。
逐行原极帽由物理乘子重证并在每轮核验，
不是把原统一帽扩大。

最终n条最高行独立后，保初始612行完整两份源，
以整个最高矩阵逆从次数D降到零，批量除完全部612行；
原Y与配对X所有余数必须均为零。
最终Sage矩阵重新编码又与全部packed系数相比。
只改变旧逐最高列位置的矩形消元及逐行回代；
原两个源恒等式、四矩阵、两全HNF、post-ideal全X、
四端点及九pairs接受门均保留。
每整轮和每个反向次数均有真实阶段输出，
以便下一次定位到具体计算，而非猜最后无输出区间。

## 2. 实际小软件与原代码绑定方式

新binder在当前无网Sage进程、原运行时三条有界回执之后先执行G14。
两个常数域各有一个必须真降两轮的剪切矩形模块，
独立核模包含、行列式次数1、配对像tY和全部零行；
秩一另测t³Y，坏附像/坏syzygy/过帽/秩不足必须拒绝。
host核同次G14的真实RESULT/SHA、source/run/attempt及代码哈希，
随后才relay完整原生产。
G14若失败进程退出，不先耗时构造306原输入。

原returns源码仍为f8161751974b7077e7b9b739062a7b8478472faf6955965fafbea56621f412f3。
binder只对原pencil_ideals源全文作唯一可反转的调用替换，
在私有globals加入degree_block；原函数及原文件本身不改。
真实pencil.pencil_ideals绑定到该副本，
其projected_pair_after_proof仍是原对象。
最终四次actual_rectangular_graph各核612/306、全部原行回代、
全部丢弃X为零和post-ideal 306原行；
不能仅因绑定成功就主张这些门已执行。

## 3. 全部固定字节

原v19的95个源码全保，10225B canonical manifest仍为
5dfa6a0e3cc3420f710b80ef10401acf275c843088e27de7de72184ad5ca3e76。
新增两个算法/绑定文件和v20 producer/host，共99个固定源码。
99项canonical map为10672B，
SHA256 6c693315ca89a5a174bade19214ecf58e43f16a3d24880c6c8773aa18525bc35。
原40源码G3软件manifest仍cd143ac54ad6fe394eba6a6c66009c3e0c7666eb6ff0c8d76807dbbbfd9bba9d；
它未执行新压缩，不借其PASS。

| 新文件 | bytes | SHA256 |
| --- | ---: | --- |
| original_degree_block_rectangular.py | 8858 | 6ba97f3649d9080ddae879fd59f272fa595bff41b5fbe13165dd4ef9837753fc |
| original_degree_block_binding.py | 7476 | 9f2459cabe9259ac76f3d13a57c2b2c332c11b1aa38a993f8e7b9fc462502b63 |
| produce-original-degree-block-pencil-shadow-v20.py | 34685 | 469dfac89ec10664ebbba8965757f429d0fb277aa4212a3ae00605605687d31c |
| launch-original-degree-block-pencil-shadow-v20.py | 25395 | e53516c8037ea6f5b81d08b50a72e75c1e37863da0501b357ee40382ee9c05f7 |
| original-degree-block-pencil-shadow-v20-request.json | 12263 | 0ab8b095ab197f9aec2b8ffec3aebae3b39d11aab6e6157c30731254df9f77ba |
| rank2-sha-original-degree-block-pencil-shadow-v20.yml | 7713 | 9dc4fc6cc401ef23a292db020c61c18754ef69482bb8a595fd6781450eee5e2f |

根20:43逐Git blob比当前main 257f1c71917bd2a2ed33e50723eeb36ae9731538
与原source d61834ef33bbaf6b28b96c50999d71ad33e19c8c，
上述旧95文件全部相同；新六文件按原字节哈希相符。
没有在本地或code-mode执行数学；
代码将在本公开Actions真实执行。

## 4. 原输入、资源与回执边界

原请求仍为29/shadow/artinian/2453/64/minimal/false。
F run43906594646/job133436977753/source135b50ff04a12c51dd1b9de583a20b2bed19cbed，
RESULT 5193c929a0369e957a0495f12c5af244243f2b4ed444ba305bba963dfdc4831f；
P run44714703201/job136215000168/sourceb688d6ac703fec422a7c864bcdc997cc553185fd，
RESULT d3371b55fbdbf8999f2ed6da76cc004a78eba733ff5e7977bce4149e4ecb8915。
仍由原两个公共PASS读者同次取得，禁网数学进程只读stdin输入。

Sage10.6 image固定为
19995db6194f4a4bab18ce9a88556fd15b9ed5e916b4504fefe618a7796ddbdb。
4CPU/16GiB、network none、source RO、21000s+45s、job360分钟全部保留，
数学容器没有凭据；不保存可重算数据。
原95源码、请求、两README和workflow组成实际103路径运行map。

20:42–20:43 UTC实读公开in_progress的API计数17、queued0，
并展开当前返回的14个运行得到14个in_progress job；
私库0/0。本次新增一个独立job及concurrency group，
不取消别的课题任务或仍运行的v18。
新增的是.github/workflows/rank2-sha-original-degree-block-pencil-shadow-v20.yml，
用途为直接执行本课题新的完整压缩与原厚点门。
未改旧workflow；部署后将读取实际source/run/job、
同次G14、原F/P、完整生产和终态。

## 5. 实际启动

推送source为4fb94c93fc2a060b5226d9f010ad540b59377b9a；实际push run46188573090、job141113929342，2026-11-28 20:51:33/35 UTC开始。20:51:38起第3步拉固定Sage镜像，根随后实际steps接口仍为第3步in_progress；第4步G14/原生产尚pending。部署成功不等于G14或生产通过。第一次条件ref更新被新main拒绝后已立即读两库新头/规则并在新父dc3c96e92283581cc2701b6ba854406802787cf6重建，第二次成功，无force。

## 6. 接口恢复后的真实状态

21:45 UTC根从实际job steps读到第3步success、第4步仍in_progress；v18的job141050876340也仍第4步in_progress。21:46:02对本v20 job的真实logs请求返回404 BlobNotFound，未取得G14或生产的任何新回执。20:55–21:34的GitHub用户额度限制已于21:44恢复；本次没有因此重跑、取消或改写源。继续等待实际结果并研究原算术门，不能从长时间第4步推断G14成功。

### 2026-11-28 22:15:13 UTC实际跟踪

arithmetic_ultra实际读取job，步骤1–3 success、4 in_progress、8 pending，结论仍空。实际日志仍404 BlobNotFound，响应22:15:13.0935893Z；尚无可验G14或原生产终门回执。没有重启或改写该运行。

## 7. 2026-11-29实际终态及下一个具体瓶颈

根02:44完整取得同一job日志，924307B，SHA256
3dbaa3b58825a06fdc84b1e5fe74c89550d64423d5f370bd039e0a486d10c049。
只保此元数据，未把可重算日志入库。20:52:24.8984913Z的同次
G14 RESULT为1985B；对取回原JSON及其原SHA逐字核定为
abdcf31a7588cb30c936ae44a63e01bafb96d616e63e19ba29fcfdf6e99d97d3。
两个常数域各真实下降两轮，全部配对行返，四个拒绝门各真；
软件成功并不代替306生产或原shadow终门。

23:22:38开始完整原端点pencil，23:34:00原306 pencil返回。
23:43:55出现真实degree-block轮；23:45:09至23:45:23，
全部612配对行按原次数16至0的逆向返回均有事件。
01:02:46至01:02:52，原完整商的坐标链依次闭至coordinate0，
accepted_classes=complete_quotient_length=2255。
其后没有原数学终门。02:42:11收到SIGTERM，host明确报告pipeline incomplete，
shell退出124，恰为21000秒时限；没有OOM证据，不将其写成内存失败。

当前新瓶颈在原short-graph全商链之后：完整依赖/原H行向B的真实返回。
保全原门下可研究利用已接受Krylov边界给出完整商坐标，
避免重复逐最高单项的长Popov除法。这个候选需完整证明和真实后继运行；
本条没有宣称已运行，也不重跑同一v20。

## 8. 同一真实日志的独立完整核验

根与 arithmetic_ultra 独立对同一 job 逐字核验，UTF8（含BOM/LF）924307B、2295行，SHA仍3dbaa3b58825a06fdc84b1e5fe74c89550d64423d5f370bd039e0a486d10c049。
16对RESULT/SHA（15名，其中COMPLETE_NATIVE_ROW两次）全部一致；对应哈希行列表1040B/SHA b9221449a325c8d1a08d6bb0bf792e23a029def80ee921b8b0845a78f8725fe0。
103项实际运行source-map与103份实际源码字节全部相同，canonical15423B/SHA d8ca3c96707f00d6f5d68b06087f95c668cd7da547eda35f2d72573431688fc6。
去stage的完整host manifest18563B/SHA 4c24114326d717299830857390d133aaeba39b1cdf091a7411594177f1281d10，99源码+4元数据；原95/40门仍在。
运行环境508B/SHA b8fe46a2c1f4cd885f7a20952f8dcb0921ce66cd0b2bee4f567bb9f2c41b1926，真实before4/4/1→4/4/4、NumPy未载入、四凭据标记全false。
绑定14936B/SHA cdfb714b4684b2bde6c25d0a4a9e3d07f5103ef6fe50fa8740521bbbbfb7693c。
两个原F/P authenticated log/result与指定run43906594646/44714703201均相符。以上不填补未返回的最终whole shadow门；原最后无输出区间仍不能精确归因某一行。
