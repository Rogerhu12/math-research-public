# Serre 一致性交接

## 会话、完成标准与授权状态

Astra-serre-272e3495-20261206；2026-12-07（UTC+8）。**尚未完成。须对全部非CM E/Q证明绝对异常素数界，或构造完整无界反例族。继续，不在阶段成果收尾。** 根18条和课题README已完整读。私库QUEUE已改且本地04:29再次核实：“进行中（Astra-serre-272e3495-20261206 / 2026-12-07）；已迁至 math-research-public”，原更新66cd830c598479a7409a848007bfc29fb8971664。

[至R2050逐字交接](HANDOFF-archive-2026-12-07-through-R2050.md)保R2047–49完整状态，内链[至R2046档案](HANDOFF-archive-2026-12-07-through-R2046.md)、[至R2034档案](HANDOFF-archive-2026-12-07-through-R2034.md)及全部旧结果/开放门。所有正式results证明仍在原路径；旧O1–O6量词不删。

## 实际pull及规则

**最新根公库本地实际pull 06:18:05（UTC+8），HEAD e6d62cceee67cd541c53cf54baa54dc2af855dae；私库最新实际成功为CI06:09:14，HEAD f8ccd8a15f67bf289c16fc59fb135c7b417f60d4。下次分别不晚于07:18/07:09。**
- 只读CI47708283911/job146267767731由af4b5974baa9d3b6ecf0ceb59a4b650a1e97381e触发；公06:09:08头7a175521d79b4eb61772157da42ef4dd0cbd7e1d、私如上，根已读成功日志。此前私本地fetch报invalid index-pack及signal9，不冒记成功。
- 根/题/私根README blob仍b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull都核对，同基线无变，不重读全文。
- 前轮CI47704976172/job146257321604：公05:36:53头1a38597ff88db48e14105ad8ed37a3a02233f2ea，私05:41:13头74cb483ccc65d1eba9a7b85403f905160ddb1b06；用于归档CAS409后立即补pull。归档503fafa5e6265fc3c470d02cb0b58cf12d29817c现已补推，链接有效。
- 更前CI47704104321/job146254579682：公05:28:32 a3442ec53b240c1123f584dd00d3fdf6cacc5c9a、私05:28:38 4d1f28cc198b7aa725053a1713be6dd0ca49ca4d；CI47702091691/job146248205287：公05:09:25 c366fd8018d6a9d37683aa5c1acf93806d4baf04、私05:13:51 795d955efca197b528a902d9ce8b88881d66e29f，全部根读且三规则相同。
- 根本地05:55:10实pull到23ed73c64c18bd26baa57b6bc3ecf077e54a34c3、06:05:05到fe2ae0650c054c9124e5df7cb6e3373e3d579fd9。global独占checkout05:48:53到017d2a1192ff0aad0190f94c78a5ddbc2f73c648、06:10:54到ed2c9a14154022cd7571fb67b30cae1d6a2855fb，规则全同。更早实际pull见逐字档案。
QUEUE06:04本地再核为本会话进行中。执行器05:04–05:48离线、06:13短暂断连后恢复；API05:25恢复后06:15再次403。继续纸证及CLI补交，未以API写冒称pull。工作根/workspace/scratch/b147cc10ef34/serre-recovery-20261207，双库同名；git_session.py凭据只CLI/env读，禁入文件/提交/输出。exec显式workdir=/、shell=/bin/bash、login=false。每次拒推立即真实pull --rebase并核规则，禁止force。只读CI触发文件最新blob07997d781e031580f0b02ca7c0473ec86faed9c2，变更前先读。

## 准确剩余量词与去重

1. 非立方J、K≠-3且任意大的|D_K|A。R2042有效同商积Π²≪ε(|D_K|A)^(3/4+ε)无分母/惯性限制，含R2037/39全部五域对数排除窗。
2. K=-3：p5的大A；p11的大AB。R2040清p5全部小A及六负号。若二挠号也为K=-3则B=1，不把此重合误归为大B余支。
3. 真立方J、D8同商K=K3的余域及一般非平方分母。R2050/51明确排除族现移出；族外仍无绝对界。旧hK=1、p1mod4整立方已R2004/R2023处理，R2009的hK>1仍依赖D_K。
4. 同一真实MW原像的反向控制。必要秩、中央正零、解析非零但几何不可见、另一个目标的低秩均不自动排原点。

R2045给三射影S4的全部不同K总深度积P²≪η(AB)^(1+η)，去三倍分母素；R2027/29清K=-3有理立方平方分母，R2031仅一般分母的单素长度窗。原R1912浅块、R1963逆槽/R1967正槽、R1965低块、R1944–45缺统一Kani接触上界均按旧文保留；撤号R1980不重用。

**R2030去重：** §3 k=1已给六级A上所有原有理J的满阶N=p+1。h=1缺失为空；不得再将满阶出现及其较弱“大阶”后果编新号。X8 Prym和X12三维簇是其他真实对象。

**R2034更正已推7cfa8f7ed4de82d0a0313e80bbb836f2078e6fab：** K=-3且v₃J=0的全部原输入早由R1318排空。k=Q√(J−1728)三未歧，而原K三分歧与奇分歧包含矛盾；v₃J<0也由Tate已排。R2034不新增原点覆盖，已前置更正并在当前索引/open/GAPS/log标出，历史解析/固定系数保留供合法输入另用。不自动撤回v₃J>0的R2036等结果。

## 最近正式结论

- R2047 b1d3ff3548fe35b007abbe63af30136b4272c25e：全有理J缺真子槽N/h，h≤√p，给h(J)≪p²(log(2h)/logp+1/loglogp)。第二原p²层或另q≥cp异常迫每个h≤p^δ出现、近满同轨；单孤立第一层未排。逐列Newton、平滑集、同一圆分范数已付。
- R2048 0a2b63de5832870ec7f3f4e4c0588cd370420063：J立方、k=K的真X12三维目标Res_{Q(e)/Q}E₀^(f′(e))，首λ/λ²/λ³及实际S3角分别非挠；零/1728轴端与额外4/5槽均付。R2046的X8两个真Rankin中央零析取仍欠同时非零。
- R2049 daeb4a24ddc555e4f7095037923f886e1b26ce2d：整数J在h2^ω(N/h)≤clogp的变化真子层出现，并给无界ω的逐素近满秩；有理J只付无穷位o(p)。root读Bombieri权界并算逐极点Hc1维数；全分母和反向秩未付。
- **R2050** ad82c6ed44b94a518f7dce0ab5b1eee59f1d8287：同一原L=Q(PE[3])，三分歧全裂、每个q≥5分歧Frob按q模4精确为1/z；普通/三环类及二野H2/H6、e=f=2准确。合并任意二类秩、过三检查、全7mod12及偶判别式的无界K排除族，末素数密度1/8、1/32、1/16；同一个C4的普通C8提升也付。根全读五稿、Lemos1.3/1.4及所有二次差。
- **R2051** dcb9c7bf791df480a08541e42ae28e7041334d5a：n奇、N=n²+16，D为奇数枚3mod4素数且每一枚在所有q|N非剩余；v₂(w)=0且v_q(Nw)>0时，J=1728±D(Nw)²全部非CM成员对所有p>37满射。D、其支撑与有理分母均可变，全部候选K无1mod4分歧素。新even contact给同一Gaussian偶坐标，再由n+4i的模二单位和虚部4矛盾；任意原J还付p1mod4的所有正接触/全深度。三挠另选同一3整除坐标，排通过指定C8、R119/R15旧无序测试的K族。R1927 §5旧ram/p1 parity明确不重计。root亲读R119/R1318/R1927、Zywina原2.3，核饱和格、所有K子集和射线交域。

R2051及R2034更正的results/open/GAPS/log已同步，末提交5b0316eaeaa63dbcad5ac7d993a38e107e670ea2。正式正文含完整来源，不以候选笔记代替已证排除。

## R2052及正在推进

**R2052已推9c28c7f9571b97cd3d3d189065a15a6fc219f2c5**：同一T的p11二号、p5四次分母/真三次方向，a=c=0，正整p17的v≡±1mod8。一次同向消任意多枚大惰/分裂素，真实余导子R_rev=1给绝对阈值；7c三进类原M族无L值排除；A+iB=(81+106i)(x+iy)³指定局地族对全部p>37满射、分母无界，HBM给无正split Gaussian接触的无限子族；另单四次分母族全p满。根全审七稿及R294、R1986，亲读FK/FY/HBM，独核32二进式/π13固定证书。原R2034空支、R1986二惯性、R2030满阶和旧单惰素不再计数。正式92.4KB，勿再无界追加到此单文件。

root独写results/open/GAPS/log/HANDOFF；global保全题责任，height/kummer独占notes。继续原余支：
- global已有ee75d513真CM锚/秩1稿、7bf99335原diagonal cubic真rank0稿；根尚未全文审。新原尖三挠整性稿在global-period-sync/的notes/2026-12-07-the-original-diagonal-cubic-integrality-from-a-ramified-cusp-class.md；kummer审通过但旧rank0依赖仍待root。新Whittaker分母稿独占checkout仅本地提交12b9896dae5cb49616ef955e62f80f741b507c0b，push缺认证，尚未远端；须root协助补推后审。
- height由同一γ转到真3同源Selmer，在3∥p+1原支尝试付所有分子/分母的局部Kummer，未计为原点排除；任意有限ordinary素及只用0/1728/∞主元的局限只保边界，不另编号。
- kummer任意K有符号分子乘积候选已保pending/2026-12-07-a-signed-numerator-product-for-every-original-cartan-field.md，约8.6KB；API403未推，须协助推notes，先查R1579/R2009等去重。13族更宽条件暂不纳入已推R2052。

全部原p数值探针已DONE，尤其p983/run47187329247；禁止重跑、扩样、新探针。仅固定证明证书。单Markdown<100KB、HANDOFF<10KB、open尽量<30KB、根LOG不动。未达完成标准，继续。
