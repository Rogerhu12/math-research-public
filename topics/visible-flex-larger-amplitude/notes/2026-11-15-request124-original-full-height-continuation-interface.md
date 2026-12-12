# Request124：原同一worker的完整H(s)延拓与full112交接

类型：独立科学入口与来源接口；尚无124实际run或数值结论。
作者：ChatGPT /root/exact_refinement，AI-assisted，2026-11-15。

## 1. 具体实验与原120证据

本入口以真实120首冷请求的失败为动机，只改变“如何给同一原尾worker到达当前完整物理高度H”的初猜策略。它重新使用实际119第3批的六个参数、原四数学输入及原完整预检，真实形成当前112维 $H_*$；不从120摘要重建H、场或尾checkpoint。

真实120为run43694844403，source ace38440324f09471482826136584da38960c417；compute132752997196失败、report132753527828成功。原紧凑摘要19463B、SHA256 4f2be484a9d33faf5b9072bbb0c22989d885351a28a229f504aed34d1f081b85。它记录第一次当前H请求报“Error: momentum branch D/S/A rejected”，lastIteration为null，没有原Newton试步或实际响应J，故不能当作已接受尾锚，也不能据字符串断定浮点原因。124不继承该失败状态。

参数顺序固定为 $[p_1,p_2,p_3,\theta_1,\theta_2,\theta_3]$，字面初值为：

    [0.41654476801167684, 0.23884336093393582, 0.5270922473095916,
     -0.13437878055563054, -0.005765450212224129, 0.4141025261683763]

仍选显式 $\lambda=0.001$、原完整112模/2048角及453态方形问题。三odd固定，前三p为3个active设计坐标，全部112core未知量含高109保留。旧零尾J仅用于原圆/低三初猜；无低三阈值、旧高核证书或“父native成功”前置门。

原807f入口、120workflow及122有限trace变分实验一字不改。本入口不改善primal算术精度，不替换root、RHS、RK、局部J、原576stage/cut/far/均值、尺度或阈值。

## 2. 完整文件身份

[Original interface specification, lines 22–40](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-15-request124-original-full-height-continuation-interface.md?plain=1#L22-L40).

## 3. H路径、参数和同一owner

目标路径为

$$H(s)=sH_*,\qquad 0\le s\le1.$$

每次都保全部112个坐标，不删高模、不对小量阈值化、不把物理H当作raw Q或另做端口换算。中间数组为逐坐标binary64乘法；最终$s=1$直接复制原始H星号数组的词，不再次乘1，也不从前一成功点或报告插值。

项|本次明确值与语义
-|-
初始请求|真正原worker、112个正零、jacobian:false、audit:false
首个正增量|$1/64$
原响应成功后|用实际本次$\Delta s$乘2，上限$1/4$
已绑定的原数学拒绝后|同一上一成功点不动，实际本次$\Delta s$除2
最小拟议增量|$2^{-20}$；再缩小则资源partial
最大bootstrap请求数|64，包含零请求、失败请求和末端完整J请求
末端请求|原H星号完整数组、jacobian:true、audit:false
总科学墙钟|18000秒，覆盖新预检、bootstrap、原FD/fullDN，不是每请求重新计时
原后续预算|native32次Newton/每次10档，fullDN8个outer/原17试步；全部照原配置

本次按主控明确选择，在**第一次到达$s=1$的请求里直接要求完整J**，不额外先做同H的无返回J请求。这样没有把一个先前无J响应冒成末端成功；末端这一次完整原请求本身可能失败。

中间jacobian:false仍执行原Newton每轮withJ和保留的flow Jacobians；只控制请求末端完整338×112响应J的输出，不能称作省掉原Newton导数的廉价无J求解。所有中间收敛仅为H路径尾解；它们既不是当前完整prefix场的解，也未付最终audit。

helper借用由新adapter创建的唯一SharedNativeClient，不创建第二worker，不给cache_key/cache_value/worker last/tangentPredictor赋值。helper不关闭owner；结束后原adapter/原fullDN保持单一关闭责任。helper要求初次client.calls=0且无checkpoint/cache，避免把任意历史状态冒本次零起点。

零点的原tangent predictor可能unavailable；原amplitude warm从零点计算高度比可能无效。该情况照原fallback进入cold initial，不能虚构warm方向。缩小s也不保证原normalized残差更好。

## 4. 只有原真实数学拒绝才缩步

原TailClient先读worker JSON并把完整request/response/config/source/capacity/seconds写临时gzip，再检查原converged、严格残差、全部jets/均值、所请求J与audit。新helper在每次请求前保存in-flight状态，原调用返回或抛异常后读取**这个call的完整原gzip**及本次新增trace/trials字节，核：

- Python原request的112个H词、jacobian/audit、client.calls增量恰1；
- 完整原config/source/capacity等于当前原client持有的真实对象；
- 原trace中恰一个同call/request和一个相符的终端response或failure，没有混入别的call；
- 原成功由原client全部验证返回，再由未改SharedNativeClient核完整当前H；
- 原失败只有明确原数学消息或正常converged:false，并且Python缓存仍是请求前对象/高度，才可不推进last_s并缩步。

原worker的最外层catch也包trace/checkpoint/I/O。它在sol.converged后先更新last，再写response记录，因此“Python异常”或任意failed字符串都不是可安全缩步的证据。缺失/损坏JSON、原记录写入失败、trace不全、未知failed、已收敛却缺J/jet、原成功协议不匹配、意外缓存命中、source/call不一致一律停止为protocol-or-record-partial。不得拿失败checkpoint或accepted-trial-recovery-only文件替换原收敛last。

可识别原数学错误的literal集合仅来自所钉源码：momentum profile范围、D/S/A、momentum SPD/line search/iteration、initial mean root/iteration、tail graph chart singular、Fourier-product/physical-jet/batched momentum Jacobian不正，以及带完整有限norm后缀的原multiple-shooting line search失败。集合外不猜测类别。后者不是新残差接受阈值，只是原失败消息识别；原client的所有真正数值判据不改。

零H本身若被原数学拒绝，无上一个成功零基点可回退，直接结束并记录该事实；不据此证明正路径无解。最小增量、64请求及墙钟耗尽只记录尚未到达的$s=1$和最后真实成功s。异常记录不完整时，不声称worker last未变化。

## 5. D/S/A：现有源码能定位到哪里

下列是实际读取的原文件位置，不是124新增root观察器。

来源|位置与范围
-|-
78718-tail-fourier-root-momentum.mjs，13809B，SHA cbf753894f32e3460e646725757cbaed1f227b166f9693dda54829ee46ecfc88|evaluateL第45行，唯一同文throw：$D>floor,S>floor,A>floor$的联合否定；没有r/角/三个值
repro/source-root/.../general_root_tail_momentum.mjs，13095B，SHA182847f2ff1b27ff211364729c2969e4b417973efe0bba5977b2ef26e500528c|原通用evaluateL第38行，同文throw；仍是依赖/原初始化factory的一部分
78718-tail-tangent-core.mjs，17250B，SHA ac2fc99923962d1ee63257a3d118a1bccd25ed1aca64c4fd10460e675c3295b3|initial第68–74行只graphs/gains线性填态，无root或DSA throw；evaluate第94–99行给异常附stage/rawCell/rawSegment
同core原trial循环第145–153行|若试步evaluate失败，既有trialDiagnostic可保stage/rawCell/rawSegment；不保r/角/DSA值
78718-prefix-tail-tangent-fourier-worker.mjs，12294B，SHA36cf8235d42dfdb2477e6e709dfb721633ac39259b45aeadff2e13491e64864a|外catch只String(e)、lastIteration/checkpoint，不输出附着的stage属性

120/124 ready后的fourier-root backend走product-flow/rhsWithJacobian/Fourier root，split RHS接已经得到的knownRoot。原通用split内部root没有被当作同一次额外真实root调用。原root对内部trial的DSA异常有既有catch；外部同文异常不告诉读者这是哪一次RK/root或哪个角。

若一个冷请求原failed确为DSA、没有warm/iteration/trial且lastIteration为null，按这些原调用顺序可标“首次完整withJ evaluate未返回”，并排除在纯线性initial()中抛DSA的解释。仍不能给具体stage、r、角、D/S/A或浮点主因。helper只记录这条明确源码推断和原字段；后续有trial时，直接保其真实定位，不补假数值。

## 6. 回到原完整FD/fullDN与最终门

仅在同worker返回原$s=1$完整H/J、原严格残差和全部jets均已通过后，新adapter沿807f原文继续：

1. 原actual_boundary_fd：原三处扰动、原方向、原步长/Richardson层与$5\times10^{-5}$阈值、原二阶收缩合同。
2. 同一owner交回未改original_full_solve，原完整banded/core主循环、全部453行、112core与3activep、全node/mid/RMS/BC和17试步保留。
3. 每个后续新H仍实际原native求解，最终当前H完整J与原audit、physical cut/seam、场与边界门仍由原代码决定。

helper完成不设置success/new_coupled_finite_acceptance。只有原fullDN driver原最终结果能令这些字段为真。H路径s、core目标幅度lambda、曲面族相位t是不同参数。即便本次完整有限field接受，原无限尾、闭合、全t强C²、同场metric、reach/held与整任务责任仍不能从bootstrap继承。

## 7. 真实输出与partial

临时目录结构如下；全部保留到对应reader用完，再由workflow只删本request RUNNER_TEMP目录。

- execution/process-status.json与science-stdout-stderr.log：原子进程状态、总预算、返回码/外信号，wrapper不推论科学接受。
- science/adapter-status.json：原preflight/当前H/FD/fullDN实际阶段与height-path停止原因。
- science/height-path/height-path-input-binding.json：完整pre-path adapter binding、原source/config/ready、policy与原H星号字面/词SHA。
- science/height-path/original-H-star.f64le：896个原字节，仅临时；保负零位置。
- science/height-path/height-path-status.json与height-path-requests.jsonl：所有实际请求，包括in-flight尚未完成项。
- 每请求trace/trials分段副本：完整原新增字节，不重evaluate；原full-DN/true-tail_####.json.gz与trace/trials仍原地保存。
- 原initial-guess、actual-H-response、full-DN所有原文件沿原接口生成；某阶段没有进入就保持缺失。

Python原request可逐词绑定；worker JSON会把负零写为正零，所以其checkpoint/trace只按原JSON有限数值身份，不假称保存序列化前全部负零词。到$s=1$的**输入**始终核原H星号词SHA。

每个请求的compute stdout保完整实际response摘要、原trace和trials、消息与metadata SHA。独立report job输出至多90000B：优先保全部最多64条bootstrap主表、H星号、真实末s/状态、原J/失败/lastIteration/试步计数和后续FD/fullDN结果。大trace/trial详细段会显式改成计数与SHA，标summary_complete:false；不借读回裁剪通过任何科学门。主表的H原词SHA与worker JSON规范摘要SHA分别命名，不混用。

原首次请求H现在是零；reader的native.first_actual_requested_H因此是零。实际目标应读actual_current_H和height_path.H_star，不能拿“第一次请求”字段误当120原目标。

## 8. 执行接口、来源恢复和预算

[Original interface specification, lines 130–149](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-15-request124-original-full-height-continuation-interface.md?plain=1#L130-L149).

## 9. 静态事实与尚未执行范围

已在隔离JS文本环境对真实旧source完整SHA、所有精确replacement次数、正反全文恢复、新文件SHA/Gitblob、请求pins/CLI字符串作检查。原active_profile、curve_with_exact_nodes、bound_original_preflight、prepare_problem、actual_boundary_fd、original_full_solve六个函数全文逐字相同。SharedNativeClient和owner关闭/原接收条件也未改。

终端在首个helper写入中断；该无回执调用已终止，旧/tmp版本不能作为交付。最终完整小文本已用现有GitHub连接创建独立blob，没有任何branch/tree/ref变更。**本地未运行Python AST、bash-n、模块import、fixture或科学计算**；workflow沿原起步完整source AST验证，正式执行仍只由主控在公开Actions发起。这个环境限制不是新数学验收门，也没有用合成数值代替实际实验。

当前只交付可运行源码与原件身份；没有124结果、H路径可达性、成功native/fullDN或新几何结论。若首次正H仍拒绝、tangent predictor无法建立、末端J失败或资源用完，报告其原证据与最后真实s，不推断无解、路径单调改善或全局精度底线。
