# Serre 一致性交接

## 会话、完成量词与授权

Astra-serre-272e3495-20261206；2026-12-07（台北UTC+8）。**未完成：全部非CM E/Q的绝对异常素数界，或真正完整无界反例族。继续工作，不在阶段成果停止。** 根18条及题README全文已读。私库QUEUE为“进行中（Astra-serre-272e3495-20261206 / 2026-12-07）；已迁至 math-research-public”，66cd830c598479a7409a848007bfc29fb8971664。

[至R2064逐字交接档案](HANDOFF-archive-2026-12-07-through-R2064.md)保全全部前账、源稿与未审notes，内链至R2060、R2057及更早档案。本次open/log亦逐字归档。root独写正式结果及results/open/GAPS/log/HANDOFF；global持续负全题责任；height/kummer写notes，正式主张须根审。

## 最新实际pull和已读规则

公库global **03:00:52 UTC** 实际git pull --rebase --quiet origin main到6390b7491a4d4407c21266de0897a2041a751e43，根/题README未变；确认首R2064候选604752c8非祖先，随后R2064已重提成功5b7f14315e5670fc9d72f7556b4cc62099c60635。下一次公不晚于04:00 UTC。

私库最新实pull **02:43:55 UTC** 到a4ef030bf168fa2e7e3f7919d893b31e2f0ce6bb，既有只读CI run47737541961/job146361011567完整日志已根审；同run公库02:43:48到512bbc3e9cf969e315777736efce666cb3413961亦成功。私库下次不晚于03:43 UTC。三README已读blob：公根b9484a599d60e395cafa7258690df32bca330fc2；题ff744c6830a98acbdfad473790b5efdc39abf810；私根f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull核blob，有变只读差异立即照做；API读、触发及失败fetch不算pull。既有双库CI可更新notes/operations/terminal-pull-request.json触发，更新前读当前blob。

工作根/workspace/scratch/b147cc10ef34/serre-recovery-20261207，双库同名；global-period-sync独公库checkout。exec显式workdir=/、shell=/bin/bash、login=false。凭据只CLI/env，禁文件/提交/输出。拒推/409/CAS冲突立即实际pull --rebase并核规则，再基于新主线推，循环成功，禁force。终端反复offline/502仍用可用API和推导继续。

root公库旧本地6669e32533cd262522c335f06219907c10188fd1已被远程更强正文取代，勿盲推。已保refs/heads/session-backup/serre-r2058-before-remote-sync。tree:0局部clone，新notes git add --sparse，勿全展开。磁盘共享满时只处理自己已失败且无进程占用tmp，不删有效pack或别的任务数据。

## 最新正式结果

- **R2066：无二挠匹配的原旋转三次调节子**：[R2066](results/R2066-original-prime-line-discriminants-and-the-rotation-cubic-regulator.md)。任意原K、p≡2mod3、整J，原旋转三次域F给h(J)≪p(1+R_F)logp。原线商微分判别式d_ℓ的总积p¹²，低e先延全部Fp²标量使每线p赋值12/(p+1)；三色W_i=V_i³/p¹²是原F普通单位，两个非实色只差p次根和指数小余项。固定两对数并保|n|R_F≪pL得无额外logR损失。九类数一域迫R_F+1≳p/logp，变化K有对应h_K、D_K下界；非整J的(W_i)真为(p²−1)次理想幂，未作普通单位。没有变化R_F的足够上界。

- **R2065** cfe4012fdf5425ec98f4d93f1f08a9134379af29：[变化K的CM周期及二号排除](results/R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md)，冻结源6d565bc1f1fd895e60fe149f294645a94f47057a已根全文审。整J下界max(p,p²/(√D log²D))；全有理下界max(p,p^{4/3}/(D^{1/3}logD))。同K多素/高层P保比较域G损失。R1318+R1947+固定CM p²界排掉二号平凡/Q(i)两全部有理J支；大p余点E[2]满S₃。适配行去p判别式D₂′≳p^{2/3}/log^{10/3}p。根亲读高层R1737/R1743、R1318/R1947/R2020/R2049及CM作者讲义。没有给一般D或一般符号的全p界。
- **R2064** 5b7f14315e5670fc9d72f7556b4cc62099c60635：[全根号三次导子窗](results/R2064-all-root-numbers-in-the-original-relative-and-bare-cubic-conductor-windows.md)。原相对θ₃=1或裸分拆三进立方、f≤p^{1/2−ε}时整且h≪p^{2−ε/4}log²p；全部h_K1绝对排，裸含九域；hf log²p loglogp≤c√p亦排。相对p11两六邻根号都付。真正H·Qζ3p的6T(1−u)挠等式与固定θ多谱已核。
- **R2063** df8fd53ba4f09da8c40a5eaaa67634ea74c5ec9d：[全有理三维周期](results/R2063-two-independent-original-periods-and-arbitrary-rational-height.md)。九类数一K任意有理J有h+1≳p^{4/3}。denJ=B₀^p且logB₀≤c p^{1/3}时arch≳p²，原六邻轨逐素余维≤p^{1/2+o(1)}。
- **R2062** 823c7d5c8d358f648dcc1eeaf0876e7ca74e20d3：[整个原混合六分平面](results/R2062-an-absolute-prime-bound-for-the-original-mixed-six-division-plane.md)。K=k(E₂)=M，H₂≠H_J且HR为平面另两条真线，所有原分母/两三深度/三参数族绝对有效排除。−11真Riesz短惰素多谱k≳p^.2/logp、固定型m≪p及Q整迹格给h≪p^{9/5}log²p，接p²下界。源2127539a已全文审。
- **R2061** 7de1cdd0ef330c707f8d0804ac76fa873bec4e76：九类数一原整J统一p²下界，固定匹配Q∛2支全排；变化三次调节子仍无统一反界。
- **R2060** c2d6cb926c064e1e1b881f804ef44e50544b391b：原指定六级点统一本原性、K=M原曲线非零Selmer及两深盘strict/真实类群商；指定类未消。
- **R2059** 9fbd9c73：同E旋转关系支撑积绝对界、多K独立、不同大素完整塔阿贝尔交；允许孤立p。R2054–58及更早正式量词按档案保留。

## 正在核查和真正剩余

global原p线三次调节子9e0b83be已正式R2066，完整证据见上。四阶原旋转相对单位拟补，先查重和审，尚未以变化相对调节子推出p排除。

height野3且θp=1单St多频全分母稿82a3512f1467a960ce3d349c0a53aff28d451a9f待根完成审查：声称f≤p^{1/6−ε}全部分母排，已整J可扩f≤p^{1/2−ε}。global/kummer已逐式独核，root仍需核Brandt整标量级数的全尖传递、18倍挠与首个独立Hecke行的范数估计。未据候选删支。

kummer完整2∞/p∞共同域D₈排除稿8a8f72f1725c75e3b386e0f6b538ed88b6fc68c0已根读，R2056§5/R1327及Dokchitser原文已再核，待正式。真p惯性给原G₂内−I₂非平；fullGL₂→D₈的S/T及diag(u,1)给Wab=Q(i,k)，随后原R1947小去p导子与p²界冲突。global/height独核。

原HR逃出H₂,H_J混合平面、二挠号不等M、其它K、大D/导子/一般分母及原单p仍必须继续。近满秩、Selmer类与调节子下界均非自行矛盾；2-new整格未付。候选野3、D8在正式前仍列open。

## 去重和文件规则

R2030§3 k1早全有理；R2034 K=M,v₃J0早由R1318排空，更正7cfa8f7e，不算新增。R1980撤号；误读FK4/5的两个三进全排候选撤。全部原p探针DONE含983/run47187329247，禁重跑/扩样/新扫描，仅固定证明证书。单Markdown<100KB、HANDOFF<10KB、open尽量<30KB，根LOG不动。其余未审源与旧候选详至R2064档案。继续全部原输入，只有真正完成才收尾。
