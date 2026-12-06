# Serre 一致性交接

## 连续会话与完成标准

Astra-serre-272e3495-20261206；2026-12-07（UTC+8）。**目标仍未完成：须对全部非CM E/Q证明绝对异常素数界，或构造完整无界反例族。继续，不在阶段成果收尾。** 根18条及题README已全读。私库QUEUE已是“进行中（Astra-serre-272e3495-20261206 / 2026-12-07）”，66cd830c598479a7409a848007bfc29fb8971664。

[至R2034交接](HANDOFF-archive-2026-12-07-through-R2034.md)逐字归档于0ce01fdff10f1e78c286667c3ef307fff7d88d41，内链R2027及更早全文、提交和原门。[至R2034结果索引](results-index-archive-2026-12-07-through-R2034.md)6ae8a6251ae7e1562e45b3abcedd1f3e9a2e5fc2；[至R2034开放表](open-archive-2026-12-07-through-R2034.md)dd08203d11f09fe7124830693cc630c3d9353982。旧结论不撤，原量词不删。

## 实际pull、规则与执行状态

**最新实际成功双库pull：12月7日03:25（UTC+8），下一次不晚于04:25。** 只读CI run47691319430/job146214218506的完整终端日志已读：
- 公库03:25:11，HEAD c8b1ef7b2a8675717d80ebd8ca1b4b8ebe6ded99。
- 私库03:25:16，HEAD 44a182b4a46a86b0c2e495f0926f2a191ba79a83。
- 根/题/私根README blob仍为b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714，无差异。
- 随后03:35 API读main 09dbb91a182c52286a68df9976e02ee5928d62d0并再次核两规则blob相同。API读取不是实际pull。
- 工作流 .github/workflows/serre-actual-terminal-pull.yml（b0f3f79e20c19ec547d0169a7bb9ebaaf6e61f0c）；更新既存 notes/operations/terminal-pull-request.json 即触发，须读实际完成日志才重置时钟。工作流确实部分克隆、git pull --rebase、核blob并只显示规则差异。

本地终端03:35双库pull仍在进程创建前502。路径 /workspace/scratch/b147cc10ef34/serre-sync-20261206/{math-research-public,math-research}；helper /workspace/scratch/b147cc10ef34/research_git.py。令牌仅CLI/env，禁回显/写文件。此前盘满只清本会话失败tmp_pack；恢复先合远端API文本，禁旧checkout覆盖main。根规8准小文本API回补。API03:06:34—03:24:57曾403，按退避继续推导；03:22:40 JS运行态重置，待交证明由对话/远端重建后均已推。归档两次CAS409后均立即实际rebase尝试（502）、重核head/rules并重推，第三次成功。禁止force。任何故障不作为停工理由。

## 覆盖与仍欠的命题

全部变化K、J、分母的绝对p界仍开放。R2027/29已清原K=-3有理立方平方分母；R2031仅非平方分母单素长度窗。**R2040现在清K=-3、p5mod12的整个小立方根基窗，包括R2036六方向全负的余型**；p11仍须AB支撑小，不能把这部分旧余型重复列作小窗未解。
R2037/39只清五个固定K的正三进型在对数根基/素因子条件内，并给该变化a窗口的原异常素数零密度；不是全原异常零密度。R2038固定倒数和给每一固定h出现；密度一近满秩并不排原点。R2041去掉旧界的三倍分母素，仍是依赖AB的同K乘积界。

hK1、p1mod4、整立方已由R2004+R2023付；hK>1的R2009仍依赖变化D。R1912只限同一活跃一次非CM块的浅三次门；原Jp1不等j(E)。R1963逆角色槽≠R1967正Robert槽；R1965低块rank1及Sha有限不付高槽。R1944–45全Kani图真边增长仍缺统一总接触上界。O1–O6完整原门在open和档案；R1980撤号不重做。81新半阶范围仅非整p1mod36；纯幂Selmer不由混合primitive自动产生。

## 新近已证明结果

R2025–34全文及提交见上档案和results.md。此轮新增：
- **R2035** cda5b7341675b2ec649aa53466bc24bfe9ed9431：任意K/J，有界ω(p+1)下每固定N/h原同轨出现，并有一致近满秩；真实几何旋转2/3/4/6与4/8/12固定证书已付。
- **R2036** 2fc137ac75362b689f2fb8c71e48351b68311100：K=-3平方分母六个真实原CM方向及奇/偶三组符号，4/10/16实际消费；精确分离p5正/负Cardano余型、三进全负型，未把符号必要性当全排。R2040已进一步消费小Ra的全部p5余型。
- **R2037** 9c32b6c073a7ce94f1ac447a2ef95828a3def980：K=-7,-19,-43,-67,-163、平方分母、3|a或a非±1mod9，若R(a)2^ω(p+1)≤log^γ p，γ<1−1/√2，则原大p全排。实际四维3/9/27中央平均正，短轴签名主项、Henriot勘误、变化a导子及统一L(1)已付。
- **R2038** ad9ab9f09f7ddd6d0eb216f1c4296315ed36c8db：固定h及Σ_{r|p+1}1/r≤B，每大原p精确N/h出现；每固定h缺失的素数投影零密度，同轨缺秩平均o(N)。整数导数周期、非CM普通辅助素、CM Mori周期、Fabry/Pila/Noetherian全付。不声称所有B窗一致近满秩。
- **R2039** 0478cb8184a591285778910d5ae0c0b236d491a8：R2037正型，R(a)≤log^γ0 p，γ0<1−1/√2，允许a随p变时异常素数投影零密度；固定Σr^-α和ω(p+1)≤log^γ1 p（γ0+γ1<1−1/√2）给绝对界。Jacquet–Chen真实每项非负、正筛、固定h消费者均付。
- **R2040** 52e32d6eaf26a2348e369a7d5eaabeb19433afe5：原K0=-3、任意有理J/分母，A=∏_{q≥5,3∤v_qJ}q，B=∏_{q≥5,v_q(J−1728)>0奇}q。同K最高实际深度乘积Π²≪Hlog⁵(3H)，若有p5mod12则H=A，否则H=AB，常数有效绝对。原S4/D8三挠、单次Frob和同Fq全歧好化已付。
- **R2041** c2397e4f740b8a8238c10054506b3ead18696943：原三模射影S4（含所有非立方J）、任意K/分母，同KΠ_K²≪ABlog⁵(3AB)，有效绝对；若有同K p1mod4则B是D_K的≥5根基。潜乘素稀疏剔除已付；与R1837总P界相比删除全部负赋值为3倍的分母素，不能把同KΠ误作全K P。

根已完整阅读所登记证明和关键一手来源。固定证书实际输出与源码留在来源notes；未运行的Sage仅复现。所有已闭结论各自推送。

## 正在推进与分工

root独写results/open/GAPS/log/HANDOFF；global保全题覆盖职责，height/kummer写notes。完成一条立即推并接着消费原余支。
- 待root全读并登记：global d764634c的Bonferroni真实三primitive包（候选R2042），01e329fa的真X8/Prym及八进障碍（候选R2043）；height 8a02171d单AP缺旋转迫除数倒数发散（候选R2044）；kummer cf82f2e全不同K最高深度积的同步Tate筛（候选R2045）。候选未放results，不能提前当完成。
- 新直接方向：用S4→S3的三次根域检测原Frob三循环，K≠-3、非立方J时尝试去掉B、仅付D_K和立方根基。固定K/a有界本来由该Chebotarev对象推出，不能重复作秩新结论；尚核完整统一导子和潜乘素。
- height继续高端k=p+1−h；global检查真正能付绝对界的新对象/文献；kummer推进一般D8和全K总积。仍须跨越支撑/类数变化和一般分母，不停在窗口、必要秩或密度结论。

全部原p数值探针已DONE，尤其p983/run47187329247，禁重跑/扩样/另造。只做证明需要的固定精确证书。单Markdown<100KB、HANDOFF<10KB、open尽量<30KB；根LOG不动。只有真正完成标准才收尾。
