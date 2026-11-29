# 同一原全商的 Krylov 边界回代：v21

会话：Astra-rank2-Sha-0b097461-20261127。**此提交仅部署 software；当前没有新实际PASS，也没有原306生产结论。**

## 1. 算法、原门和具体变化

[R1071§23](../results/R1071-original-descended-pencils-and-complete-thick-pullbacks.md)给完整原商的真实边界卷积。接受的 chain.A 未换成消元后的基，所有 canonical H 行经实际 rB=h 再返回实际 rC；反向包含、原低Y/X、两个独立immutable视图、全部原MN/MD及post-ideal拒绝均保。原2255链闭之后没有细回执，不能断言某一无日志步骤单独耗时。此次对H回代给具体算法替换并在完整依赖、H组装、两向包含、原域和paired返回增加阶段，不重跑同一v20。

新算法文件加入现有强Popov行与完整依赖等式；零长度/零主次/非循环及素域→实际二次域嵌入全部覆盖。旧源码不改；生产仍须99旧源码、原F/P、29/shadow/artinian/2453/64/minimal/false和全部厚验收门。

## 2. 公开软件的真实执行入口

新增 .github/workflows/rank2-sha-original-krylov-boundary-software.yml，仅用于本题新边界与完整原图软件验收。根03:07 UTC实际展开两库全部in_progress运行及jobs：14运行中job、0 queued，读取无错；此次只增加一个job。未修改或取消其他工作流。

同一固定Sage10.6镜像、4CPU/16GiB、network none、source只读、420s+15s、job10分钟；数学进程无凭据。host独立核Docker真实资源/退出码与同次完整RESULT/SHA，打印原stdout但不把可重算输出写入库。
45项固定软件源码=原43项逐字不变+新算法/检查；launcher固定整个request及manifest，worktree/source/两README/workflow同时绑定。新手动case d=(2,1,0)、eta=(0,1,2)，两原域三个实际视图；随后原8组双图比较/2 post-ideal污染/2 proper-subgraph拒绝均必须实际返回。旧软件PASS不替新PASS。

| 文件 | bytes | SHA256 |
| --- | ---: | --- |
| check-original-krylov-boundary-rows.py | 5367 | 8c6a2182eeb952918aef615dfb4e9a534f7ee217b90286fa3b8dceafd83e6dbb |
| launch-original-krylov-boundary-software.py | 14904 | 709a36c020b5965959fc337a9ed8dd641c75388205b79b0ff4add9164ca02023 |
| original-krylov-boundary-software-request.json | 8153 | 4fde72dc4f0f9cf7051d03465bbeed37301e29d1b5ffd448ff2cd0ed3d68d758 |
| original_krylov_boundary_rows.py | 16896 | 06c037b55f4eaff884f75ff7306db7bee56ab40d867655030962eeab3cdd7917 |
| rank2-sha-original-krylov-boundary-software.yml | 3390 | bbd35149cb0e760143f9669f65ffdaf689aca29b42b7200b4e59b7ccda3e9160 |

## 3. 当前真实状态

仅文本及AST复核；未在本地或code-mode执行数学。待此提交对应的公开run/job真实终态后，才根据结果安排原生产。软件通过不等于原306或shadow通过。

## 4. 真实公开软件成功及根逐字审计

source5ec9fefed80341aab3e8c23b1feb43ad5c144f4b，run46219042982，job141209475488；11-29 03:09:13启动、03:10:09已输出真实PUBLIC PASS，六个job步骤终态均success。根直接取得该job完整log43209B/SHA d8aa0dcb2f6eba78d120984fb30ea9638a95bb8ef98f46c589a548a67fdc2b35（218行），未将可重算log入库。
新fixture1957B/SHA 9878dc12bb6bbcb35c95ed069dcb252f4b687346be900a39e1cc7b4940c3da27；两域三实际视图d=(2,1,0)、eta=(0,1,2)，零长度、非成员及越界拒绝均实际返回。
同次完整旧双图为8组（原域4/二次域4），post-ideal污染2、proper-subgraph2全部拒；原三manual含非二项式域[22,1]。旧完整fixture SHA 951d375e5bcc8d9ab5566ae834e4fe084c7869aba01a579b5cf11e3d111b22ea。
PUBLIC8638B/SHA 5deb43bd9385fb614d17a60440d0e1b461fb0cf58386549447f8b3a3f620b257；HOST819B/SHA a4a167aa5a4a4baa8b308969bf9748aeb094477b54df3ffd123cd65e49999415。三对真实RESULT/SHA逐字一致。45源manifest ac0308ff37568d03ef0afd4c411649ff472c90edb4df0e0aaf0f9191418915b3，host实际Docker退出0、无凭据、完整只读源和4CPU/16GiB均核。运行环境508B/SHA b8fe46a2c1f4cd885f7a20952f8dcb0921ce66cd0b2bee4f567bb9f2c41b1926。
容器原stdout18631B/SHA 42e42be8b5c25dee81c99b98e0ecc4240497f8da3b0d5de01db2ee08b6267e76。下一步为同一原99源码与全部厚点的v21生产部署；当前软件没有执行原rank306几何。
