# Request158：真实37查询模型之后的完整R334多项式与点态缺陷读回

本请求从真实actual98原件另起一条37查询轨迹，只执行原来的一次完整模型及真实新warm的原FD尝试，再消费同job保存的实际输入和最终候选。正在运行的155及其四数学源码不修改；actual141、110、118或155已经删除的warm不从SHA恢复，也不作为本请求父场。

原科学结果先完整输出。后置诊断有独立科学预算、退出码、覆盖和未决范围，不能改写原model、FD、域、RMS、merit或native判定。它是新的科学算术消费者，不是byte-only reader。本地只完成源码文本和身份工作，未导入、执行或编译科学。

## 1. 文件、原source闭包和依据

[Original interface specification, lines 8–31](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-15-request158-thirty-seven-complete-R334-post-model-interface.md?plain=1#L8-L31).

## 2. 唯一父对和原模型责任

父原件固定为actual98：

- run `43677587785`，source `918fdb11dbb7a424b6149b405e2c7fab3cc0c737`；
- artifact `14147700690`，名称 `visible-followup-condensedqp-43677587785-1`；
- ZIP 809042943 B / `9917774d965e86b0a8d46677a1f54c0fb23fc8fa61a67cbab998e7493d33151a`；
- 原warm 4927052 B / `b59f40c003bf924f3f3c10aa6783425a606b3e395fd86311cbba159b835feb67`；
- 原status 3379453 B / `b7ad389fad867fecf85edc4313145980d6e8686f207acf781ff6a050e7eae6ff`。

原512247运输核整个ZIP长度/SHA、安全索引和实际提取两个member的字节/CRC，不冒未提取member都已独审。四历史数学输入沿该source恢复，SHA为accepted `b4d2b98abc1da2dd149ca28e83ea17963a0d2a50b3c454baabc92f6229b412ff`、prepared `0f94dd88b4ad43a58694e25c8dded46cddcf96939abae1dc21416adb50042714`、tail anchor `e788a28deca2720f1b530c0f60a9301578cc83398b8fbf8aa451df25f320ba51`、T112 config `01930f3bcb365d77f7e7959b021b95e7c38a3f5c8d05671747ec6359349454c5`。完整路径仍由原recipe/helper给出。

本次是原453维前缀与零H affine-tail模型，不是非零native/fullDN。699节点、338物理分量、112 core、3参数、236036完整坐标不变。原全A/AT/W/b/g/H/C、lambda270、200 LSMR、200 dual sweeps、512 working set、17回溯、原RMS/域/线性reserve/真实merit与FD标准均不改。模型1200秒、凝聚600秒、90秒试探保留及30秒恢复保留仍为原值。

37集合是21个LEFT：

`463,464,465,466,467,468,469,470,471,472,473,475,477,479,480,481,482,484,485,486,487`

和16个MID：

`471,472,473,475,477,479,480,481,482,483,484,485,486,487,489,490`。

每query全部2048角，共75776行；24原A区间、29端点463..491、B局部9805坐标、原C4059及全部outside响应保留。诊断没有再次扩query或改B。已选query的非线性曲率拒绝和未选489/490的缺项是不同责任；新增query不预许大步、收敛或QP最优。

## 3. 只捕获已有返回值

capture核原observer/warm/domain/FFT/engine，再调用原observer.main。观察范围为：

1. 原CompleteResidual.evaluate返回的实际y/f和所选middle，附实际坐标身份与require_rms。
2. domain构造及原selected_actual_angles真正发生的angular_values返回：query、first、second、scalar、normal beta、cross beta全部原词。
3. 原37次control_jets返回，以及24个原A区间各自完整left/right J/P。
4. 原choose_feasible_descent最后真实z、A-action、Bz和选择报告。
5. 原direction-00.json.gz中的actual_scaled_direction与actual_coefficient_direction；不第二次除scale替代原词。

不新增RHS/J/QR/试步/FD/选向调用，不补算未返回query。观察器增加明确的R334_read_only_capture元数据；原科学返回数组不替换。所有私有alias在finally恢复。目录由原engine的fresh-output guard先建立，capture不提前mkdir。

每个NPZ保文件长度/SHA及全部数组shape/dtype/C序/raw SHA。每个interval保真实call_number与两个原J/P array_identity。同一node来自不同chunk而词不同不能合并；consumer的缓存键是node和两个完整矩阵身份，三者全同才复用相同精确动作。

复制与保存有实际成本，原墙钟预算未扩；不声称与无观察155逐位相同的轨迹、截止时刻或文件。观察不完整只导致后置诊断输入缺失，不能反推原数学失败。

## 4. 最后实际方向与affine参考

原coefficient direction包含全部物理、109 free core和3 parameter坐标。consumer按原ExactCoordinates.lift_direction布局形成699×453方向，保全部物理零模、core和参数常量；不从Bz反造它。每个chunk使用自己338×338 J和338×3 P。

同时保留两类对象：

- 原J/P词与方向词逐项整数dyadic乘加形成的准确实453 RHS线性动作，常量行按原捕获合同为零；
- 普通binary64矩阵动作、原Hermite公式及冻结完整FFT jet形成的参考方向词。这些是本次后置形成词，另存临时NPZ，不冒原producer输出，也不声称逐位等于原稀疏B.matvec。

每角参考共16个有限词：a0,a1,nu0,nu1,d0[3],d1[3],e0[3],e1[3]。零阶来自原返回，scalar斜率由实际control_jets与原dp形成，d1/e1由原完整FFT jet作用于形成的query方向得到。每词按准确dyadic实数解释。

这不是IEEE舍入程序的导数，也不把有限J词称为连续ODE真导数。原Bz全部75776词独立保全，绝不倒推为输入。

## 5. 九系数与17个完整Bernstein区间

定义

$$
Q(\alpha)=d(\alpha)\cdot d(\alpha),\quad
W(\alpha)=|d(\alpha)\times e(\alpha)|^2,\quad
P(\alpha)=a(\alpha)^2W(\alpha)-\nu(\alpha)^2Q(\alpha)^3.
$$

a、nu、d、e均为上一节的affine参考，P次数≤8。每行保存c0..c8全部九个整数系数与公共二幂指数，包括准确零；不截尾，不用float卷积判符号。

若输入共指数为2^e，正项a²W公因子是2^(6e)，负项nu²Q³公因子是2^(8e)。代码将两者移到min(6e,8e)共同指数后准确相减。对alpha_j=2^-j，j=0..16，各闭区间[0,alpha_j]的九个degree8 Bernstein系数为

$$
B_i=\sum_{k=0}^{i}c_k\alpha_j^k\frac{\binom{i}{k}}{\binom{8}{k}}.
$$

280是全部正分母的公共倍数。代码保存280B_i的整数与二幂指数，不做浮点符号判定。

每行/alpha分别记录：

- endpoint满足a>0和P>0；
- a两端皆正、九个Bernstein全正时，affine闭区间严格可行；
- 任一端点a≤0或P≤0时，该闭区间严格正性被端点反证；
- 端点正但Bernstein未全正时unresolved；负Bernstein本身不证明区间内P为负。

全部75776行和17档均遍历。原回溯未访alpha可以有affine代数读数，却没有实际trial结果。all-row bool只有全75776行都支付才可true。每档的全部非正、端点反证、未决行用闭整数区间完整保留，并有精确最小值和真实见证行，不是top-N。

## 6. 实际点态几何与453分量分拆

每个原alpha词与j=0..16逐字核同。首次candidate.evaluate的实际坐标和evaluation_index必须与selected query packet一致；随后require_rms=True重评只保原报告，不偷换成第一次trial向量。未调用trial、未返回selected query、nonfinite原query均明确全query/角范围，不补RHS或试步。

已有angular返回逐角保原normal beta与cross beta，另从原first/second/scalar词精确形成点态P。两公式不互换为原门。actual−affine的first/second/a/nu是原访问点上的准确差，不能冒整段alpha曲线包围。

Hermite分拆覆盖每个可定义actual trial、每个query、全部453分量。使用存储h和四权重定义准确实H(Y,F)，令deltaY是原方向、ell是原chunk J/P对它的准确dyadic动作、deltaq_hat是形成的query方向词：

$$
E_L=F_L^\alpha-F_L^0-\alpha\ell_L,\qquad
E_R=F_R^\alpha-F_R^0-\alpha\ell_R,
$$

$$
\kappa_0=q_0-H(Y_0,F_0),\qquad
\kappa_\alpha=q_\alpha-H(Y_\alpha,F_\alpha).
$$

LEFT保原CubicHermiteSpline实际query/station，MID保原state.middle[j]，均不假定与准确实Hermite公式逐位一致。准确分拆是

$$
\begin{aligned}
q_\alpha-q_0-\alpha\widehat{\delta q}
={}&w_0(Y_L^\alpha-Y_L^0-\alpha\delta Y_L)
+w_2(Y_R^\alpha-Y_R^0-\alpha\delta Y_R)\\
&+h(w_1E_L+w_3E_R)+(\kappa_\alpha-\kappa_0)\\
&+\alpha\{H(\delta Y,\ell)-\widehat{\delta q}\}.
\end{aligned}
$$

把q=H+κ代入并使用H线性性即得该恒等式。四项是端点形成、相对原literal J/P的RHS余项、query程序形成差、方向词形成差；代码逐分量准确核等，不把后二项默置零。

每项全向量只入临时exact ledger；日志保453核等计数、准确最大绝对见证、全部非零和未访分量区间、原端点身份。没有整个alpha段的RHS二阶导包围，不由单点/最坏行宣称唯一失败原因或普遍误差底线。

## 7. 原科学先行与预算

执行顺序：

1. 恢复一次真实actual98父对、四数学输入和78 source。
2. 调冻结run_batch，观察包装下执行一次原37模型。
3. 若原协议产生新warm且原paired身份成立，原run_batch照常做真实warm FD；model/FD没完成不能冒付。
4. print_batch完整输出原科学summary和所有trial，然后才运行独立consumer。后置完成与否不重判原结果。
5. always readback读原summary、存活原report、完整diagnostic result/summary、规则结果和必要原错误全文。
6. 完成readback marker后才由独立cleanup删除本请求owned临时目录。

全局6000秒从same-job入口起，包含历史/ZIP恢复、78source、fresh全J/模型/QR、FD与诊断实际耗时。下一child启动和等待按当时剩余量截断，保180秒读回清理余量。网络恢复仍受外层110分钟science step限制，其用时不从总计时排除。预算中断是resource_partial，不冒数学拒绝。超时只对实际PID及/proc starttime匹配的后代TERM/KILL，避免PID重用。

consumer最多1800秒，再按global余量clip。四份临时JSONL.gzip共享8589934592未压缩字节总额，并非各8GiB。全部后置float形成与整数算术都计时；没有未运行速度估计或全范围必完成承诺。

一行的九系数和17档完整写入后才提交计数；byte cap不会使计数超前。实际角和453分量亦逐记录提交。受控资源截止/SIGTERM保存实际前缀、完整未访后缀、准确cursor；极端硬杀只保最近完整checkpoint，明确checkpoint_only，不冒余下已付。压缩账SHA在写入时形成，收尾无需重复扫描大账。

job135分钟、science step110分钟、always readback15分钟。原内部科学预算不变。独立consumer退出0/3/2仅表示其完成/资源partial/输入或程序错误；原model与FD退出码并列保留。job颜色不是native接受或数学反证。

## 8. 全范围读回与清理

[Original interface specification, lines 168–182](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-15-request158-thirty-seven-complete-R334-post-model-interface.md?plain=1#L168-L182).

## 9. CLI、规则与当前状态

[Original interface specification, lines 184–195](https://github.com/Rogerhu12/math-research-public/blob/ccb79efd0c7231db9f93cc32baaeac9c2d1bce84/topics/visible-flex-larger-amplitude/notes/2026-11-15-request158-thirty-seven-complete-R334-post-model-interface.md?plain=1#L184-L195).

