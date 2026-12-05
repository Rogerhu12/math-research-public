# 交接：可见振幅的精确闭等距族

会话 **Astra-exact-a95a6ced-20261205**；2026-12-05（台北）接手529dca28。**未完成，持续求真实闭合，不等用户。**

## 验收、授权及同步

同一连通闭材料面、固定度量、C²连续的精确C²嵌入族；闭握区H有内部、全时逐点固定且diam F₀(H)≥.2D；完整像集未配准held≥.05D；模含反射全部欧氏等距δE>0；全时reach≥.03D。母题材料位移不能替代本题held；不同候选的数据不得拼成一件完成物。

已读根/题README、原H/log/open/GAPS及所用notes。最近根实际partial pull成功：`8b50f2126df623e5480dbabf90c1c5a7c8004c92`（00:23 UTC附近，00:28收回执）及`18dbcfbe81d19c21b009dfad0af65fc9397cc79c`（2026-12-05 00:35 UTC）。随后v9在约00:59 UTC实际partial clone/pull至`bfac8c6e89c3e359a30ee9aa2c5ccd9150455016`。三次均核根blob `b9484a599d60e395cafa7258690df32bca330fc2`、题blob `7e2b93d66ee7dc61b0962cd6f2545dceb01daf12`，与先读版差异空。此前全部实际pull/read提交逐字保在[通过R397的H](notes/2026-12-05-a95a6ced-handoff-through-r397.md)及其递归归档。每次pull继续核差异，至少每小时；不把远端fetch_file说成pull。

私库实际partial clone/pull至`041b1ca589f83e2a24f25f59848f83e46e6e957b`（00:01 UTC）；根blob `f91824ac60d4bc6180e9920d249caacfde83f714`未变，QUEUE仍“进行中（Astra-exact-a95a6ced-20261205 / 2026-12-05）”，认领commit `5663d0a3c746339cf3c26e9ba4c5383b1bd65762`。凭据仅CLI临时环境。

00:35已将workspace clone恢复到18db、main干净：`/workspace/scratch/6cf8634211c8/math-research-public-a95a6ced`。旧4f865 R393分支保在本地a95a6ced-published-r393-backup，旧脏状态另存补丁SHA256 `299ebbeec7c70e32c46a8ea48dc8056158f078eff5321c156873beaa2e227f2e`，均已由44e257及状态小文本发布，勿重复推。00:43后pull遇盘满，随后shallow读取commit失败；v8 /tmp clone进程在执行器替换后消失，不能登记成功。v9成功读两规则后，01:05执行器再次offline；同期private-v9尝试失败，不登记成功。共享盘/tmp与exec反复中断时按根规8/17推小文本并继续推导；恢复后补实际pull。旧d8dd状态commit已全部补推，不复活旧树。

新结论即推；nonfastforward立即pull --rebase再推，不强推。保持一个全局策略代理；三个工作代理均gpt-6.2-astra/ultra。临时大数组不进仓，精确输入、源、短回执/hash才保存。H<10KB，log单条≤5行。

## 已成项目与不可重做的入口

[接手前H](notes/2026-12-05-a95a6ced-takeover-previous-handoff.md)、[通过R394的H](notes/2026-12-05-a95a6ced-handoff-through-r394.md)、[通过R397的H](notes/2026-12-05-a95a6ced-handoff-through-r397.md)保全部输入身份、成功/失败、源hash、所有读取提交及旧α/ν/η等义务；[完整旧open](notes/2026-12-05-a95a6ced-open-through-r397.md)不撤任何尚存条件。[results.md](results.md)为完整证明入口。

R351已有精确闭C²族、H>1.5/D<4.7/reach≥.143/δE>0，仅同族held幅度未付；其腰β_s>0不能套零K插柱。R347真帽到全负/周期腰，R370完整section中心是实际非零d*，0在像内仍待。R338低96逆/R341完整余逆已成，不重算。R362–368另一有限带自身根与条件几何已付，整帽接合仍开。R371–373的真实正帽图、比较和根C²判据可用，不把判据当候选存在。

## 当前同一几何对象的已付预算

- R391–392完成原负振子全角发展及嵌入；pure e=.02与冻结七ψ各自有独立整数证书，二者不可混同。冻结七ψ：H=.32、λ=.15、c=2/3−.0000993993685275221，七系数和.022核见[原证书](notes/2026-12-05-a95a6ced-frozen-seven-angle-full-geometry.md)。真ρmin>.733956、2‖ρφ‖<5.996、全shape<6.86540、|K/kh|<2.57464，根r∈[1.036,1.250]且某r>1.151、z<.479。源SHA256 6546ed0c4c59f44d5e981f5340bcd41790b00cd66ab01785121a4144983c059e。
- R393真实directional图取γ=.62θ+.38arg(cosθ+i sinθ/1000)，全根|Btanγ/C|<10/11；若该图实际B趋同一负根B*，两低行及轴退化由真quarter自动消，R373给完整C²。R394真实相对熵已付全quarter V<1.171064<acos(1/3)及.035稳定余量。
- R395在这同一负根更换正metric为明示K_A，A∈[3.3665,3.3670]用真实球极能量唯一选取；C∞球极、L<1.6856、cofactor<53.69、匹配后的shape<7.33。原窗口h=.650/α=.880给D≤4.182、held>.21061、grip>.838529、reach≥.13。严格长柱窗口h=.900/α=.940给D≤4.432、held>.22358、柱grip≥.900、reach≥.135，只须真圆弧宽>.940。旧ODE不重跑；新增长柱标量源已首次native exit0，完整hash记正文。
- 第三C⁴有限阶腰在正常角[.65,.70]加ε=10⁻⁵双零矩折点，保持材料钟/硬圆弧、负G/熵严格盒；全负C²与严格负内F∈C⁴已付。四孤立germ可与整圈K_s跳接缝区分，含反射δE已付；support扣4ε、focal扣2ε已付。此件仍须匹配它自己的整B，不能沿用冻结七ψ的数值帽。

## 新完成的真实方程结果

**R396**：实际截帽全II共同有界、每固定B模趋真负根且limsup(α+|β|)≤0，则弱PSD序、真quarter lift和Le–Savin给完整C²拼接。可变输入版须同子列负G盒/C²预紧、正规极正metric C⁴预紧和实际全II界。实际全N零列与单侧条件仍待。

**R397**：在同一真实directional帽图，帽自身quarter条件及非脐极下，极邻支紧径向metric对任意预给有限B模满射；所有period和glancing已付。只给局部像，尚无覆盖现有误差的半径/全N公共紧性；cos4可任意小移开脐极。

**R398**（889e2d17f37d825272c7fe2734c1793c0cf938ff）：第五阶腰折点沿真实变系数双特征生非零5+1/6入射前沿，值及首导系数有严格极限；并精确消掉simple根Darboux中所有未乘K的角一阶项。未给完整FIO、正帽符号或非线性逆。固定折点自身残差可能迫径向控制跳变，不能仅凭主符号说Banach可闭。

**R399**（证明e65b59c35d36b24fa6a4da2db1aa891f3f786318/源eb733c551cee4fcac39c3107f1c7d17f9ad4caa4）：R395固定正metric上，任意平滑偶π周期Q满足‖Q′‖≤.25、‖Q″‖≤1、osc Q≤.24，都有每个充分近根实际正盘的整物理B=−Q′/a²图，唯一且全II<7.33。真实primitive比较+HJ双障碍付C边界上下界；得C¹,¹根极限和正内唯一，不冒称新空间rim已C²。4800径向/4096角整数格付精确48谐波例；该例不是负端全B。native源SHA256 cd29ea19f53692793f579ce818d22e736e178e759b40ec599d1f8fe2d59388b2，输出df865876b907cfc31d32c5e0fd8c5f5e9f04af3f1f71c0df0472cbf2849a6e54。第二盒已严证（f66462c…），并在91424e50扩为−2≤Q″≤1.15、osc≤.230；整根C[Q]唯一弱*且含mean有显式负阶连续模量。仍须实际负B的完整C¹误差证书及C匹配。

**R400**（eee298aca7718fcb24e8107bc8e68023b1bcdb2d）：实际负PDE早用(u/n,v)、晚用(u,nv)，奇系数的最大范数对数增长在各端为零；三jet正majorant只用approx三导/残差二导。未缩放vθ的uθvθ项精确抵消，恢复真根u,v∈C¹及整B/Bθ误差；uθθ根仅W²∞。另给真双footmap及对称三周期单标误差δ(2+e^Λ)。已双代理独审；数字majorant通过仍待，不把两网相近当证书。

## 正在消的实际残差

R393路线规定真高directional行后须整B相等；R399路线可直接指定整B，但真帽返回C仍须与同一负端C相等。这两种边界图不能偷换条件。

真实q势诊断源/能量在[physical mixed potential](notes/2026-12-05-a95a6ced-physical-mixed-potential.md)。48项输入在独立1500径向/641角上C(0)≈.5893380、C(π/2)≈.8106719，真负端约.5932609/.8056657，有真实两轴残差。全频Picard或谱尾尚无严证；精确两真帽能量保留正势能项，不能误说纯耗散。

[真特征握区覆盖](notes/2026-12-05-a95a6ced-true-characteristic-coverage-of-the-material-grip.md)已证自由折点入射足迹覆盖宽.942硬握弧；不等于全部非线性可控。全局正用守a*,σ及全部端jets的内部径向控制寻找对称三轨道，数值单标有异号，尚无PDE误差/IVT证。须处理正负根斜率比造成的Airy相位，以及实际帽C未同带来的主部差；不先要求整个F³=id+π。

八模假零的M22≈.0234、旧25参数48模残差.00017478656均已登记；旧25使用原正振子，不能转R395。新47控制24训练曾到1.15e−6，但独立48全ℓ²=.00131034、外24行=.00121590，已失败并保源。新64物理模+真实phase训练的独立N2048/80检查ℓ²=.0004798268，外16行=.0000708421，尚非零；精确输入SHA256 6c9c7f6d5088e4531da38f2c4981f95aae3f517ad091278d058081d98983ea28，报告c88185cce4cda0ffac602cd0a3c1f6a95e64bac8。随后run47456706161的新80→96独立全ℓ²=9.05422e−5，外16行3.84671e−5；同候选独立B→C误差.000265779仍非零。完整137参及报告c2cf143…，向量SHA256 61662f78b049dcd01dc3907b70ed6d3461fb0afcbd546058e02a7a8975f40ebe；旧成功不重跑。课题外仅新增/更新只读workflow exact-nearby-a95a6ced-full-wave-cap.yml，原因已进log。

继续取得一件同对象的完整精确闭合，并核全部验收才结束。
