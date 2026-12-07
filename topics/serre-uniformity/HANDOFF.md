# Serre 一致性交接

## 会话和唯一完成量词

Astra-serre-272e3495-20261206；2026-12-07（台北）。**尚未完成：全部非CM E/Q的绝对异常素数界，或真正完整无界反例族。一直继续，不以阶段结论停止。** 根18条与题README全文已读。私QUEUE“进行中（Astra-serre-272e3495-20261206 / 2026-12-07）；已迁至 math-research-public”在04:52成功pull头728a7253再读未变，原授权更新66cd830c598479a7409a848007bfc29fb8971664。

[至R2072逐字交接](HANDOFF-archive-2026-12-07-through-R2072.md)保全此前每次pull/CAS/源核查账，内链R2069/R2068及更早档。root独写正式results及五元文件，global始终负责全题，height/kummer写独立notes；正式结论均须根审。

## 最新实pull与规则

R2073首CAS05:04:47 UTC（候选13c9bf690d4e664bb0c57db0895c6f7117cfb804）未落；global立即实pull尝试HTTP502未运行，随后既有只读双库run47753790846/job146412436691实pull已成功且完整日志根审：公05:06:06 UTC HEAD efeeaf284ec2a5769863d15c402d1c02fb68e9ee，私05:06:11 UTC HEAD 9747f220db70f769673b9126c4779e2ce57be4fa。三README blobs不变。 最新双库下次均不晚于06:06 UTC；下列04:55/04:52为此前已核记录。

公最新 **04:55:37 UTC** height独立稀疏本实际git pull --rebase --depth 1 origin main，exit0，HEAD **36c1d6319c14c39f9b907b6cd30203f16ec30da6**，status空；global **04:55:46** 另实pull同头。两README不变。它们发生在R2072首CAS04:54:10（0a21285b未落）后，随后根重建成功77b6cc38。公下次不晚于05:55 UTC。

私最新 **04:52:35 UTC** 既有只读workflow run47751749063/job146405938768实际git pull --rebase origin main成功，HEAD **728a725394725ef86530fc809cb6f38c8c96e296**；根README不变，下次不晚于05:52 UTC。同run公04:47:51实pull成功5e7773ac26665d52f9f16097aed080514ff8116c，是global约04:46 Contents409后终端HTTP502失败时立即触发的恢复；root逐字读完整日志后才通知重试。此前04:16两库、04:31:13公5f50276b等详见旧档。

已读blob：公根 **b9484a599d60e395cafa7258690df32bca330fc2**；题 **ff744c6830a98acbdfad473790b5efdc39abf810**；私根 **f91824ac60d4bc6180e9920d249caacfde83f714**。每次pull核blob，变化只读差异立即执行；API/trigger/失败fetch不算pull。non-ff/409/CAS拒绝立即实际pull/rebase核规则，再基新头重试至成功；不force。

终端反复reset/offline；工作根/workspace/scratch/b147cc10ef34/serre-recovery-20261207，/dev/shm小稀疏本可能消失，tree:0/depth1/no-cone sparse可恢复。公旧6669e325、私旧c216勿盲推；不删他人文件或有效pack。凭据只CLI/env，禁文件/提交/输出。API原子tree/commit/CAS保全数学；branch/main一次读可同时取得head/tree，仍保fresh metadata校验。每条真结论完成即推。

## 最新正式结论

- **R2073：圆分底上完整六塔不交及大塔联合独立**：[R2073](results/R2073-cyclotomic-disjointness-of-small-and-large-towers-and-joint-large-prime-independence.md)。全部非CM E、全部足够大p、任意原分母，A=Qab上A(E[6∞])∩A(E[p∞])=A；对任意有限大素集合T，大素完整塔在A上给全直积，阈值不依|T|。实际2进最大阿贝尔域与C₃固定行列式纤维消余配对，R1947/R1318/R1332/R2055关末二次；大塔的≥5纯惯性、任意支撑三角、互反律二部分逐项付，pro-Sylow再付深核。不是仅两两不交，亦不排单个孤立异常p。

- **R2072** 77b6cc38323369ed3f0147b29da10124164e8a42：[完整Brau–Jones族](results/R2072-an-absolute-exceptional-prime-bound-on-the-brau-jones-level-six-family.md)。全部t∈Q、原非CM j=2¹⁰3³t³(1−4t³)、所有扭和分母的大p全排。真低S₃图仅H₂=H_J，原旋转自由；原6p首槽先整，−11每型多谱短格h≪p^{9/5}log²对CM p²。大p若k₂=M必K=M，且H₂,H_J,HR三线独立、合域degree54。
- **R2071** e01e699eb0dc9297188eacb3b526205cda9bf09f：[全p三平四分之三窗](results/R2071-all-prime-integrality-and-exclusion-in-the-eisenstein-cubic-conductor-window.md)。原K=M，非平裸/原旋转相对θ，θ₃平，全部原p、全部分母f≤p^{3/4−ε}全排。有向原点在H/M、两PS奇偶；同q仿射两矩阵Hadamard为标量I，支撑≥√((p−3)/4)，对坏谱p^o(1+f²/p)迫整。
- **R2070** 23dfb98b28c89db703f6c599b545733286096e9d：[近线性全高度](results/R2070-nearly-linear-original-cubic-conductor-window-and-full-rational-height.md)。三平裸角任K任p、相对角K=M，f≤p^{1−ε}有全有理h≪p^{2−ε/4}log²；真实整轴ELMV+Plancherel，型域Δ_j范数与同尖S全嵌入付分母。整数D^{3/4}f≥p^{1−o}；单p深度一，无另ℓ≥p；K=M未排非整logden≳p^{4/3}。
- **R2069** eeddb69e：任K行列式三/四色近二次整高度与同K二层阈值；Shanks素形状D≤p^{2−ε}首层排。p5mod8仍付f=pD_K。
- **R2068–61**：完整6塔有理底阿贝尔交、两野三型窗、原旋转三次单位、变化K/高层CM下界、二号平凡/i两全支、整个真混合六平面、九类数一全有理p^{4/3}/整p²下界均保留，见旧档，不重做。

## 当前新稿与根审进度

1. 任K裸三平两真实取向θ与θ(ε_K∘Norm)源18794c55、bb72e37b root全文核，3处uniformizer±、split p时M-CM/Nek B(a)、真实f′指数max均付。新最强统一版 **874b14f29125d3d9e6fccdf5245470831a32bc51**，notes/2026-12-07-the-two-cartan-orientations-at-a-pole-for-every-original-quadratic-field.md，待root读最新§4。前3节F=max(f,f′)≤p^{3/4−ε}迫整及全有理fD≥p^{3/4−o}；新版 **c96e58499b83be1259a23240ac4dc19070359db3**（blob5d1841c06b99108948f68bba20928ecf024c3445）根已全文、height独核：八个Möbius交换子的秩迫单parity物理支撑≥p^{1/3}，故任K无D、全部p的裸三平f≤p^{2/3−ε}迫整；不再需DH分p同余。拟R2074。
2. global新低低θ=χ₂χ_J±（不是旋转相对）源 **45de1dd7593af593ed7fed927005bb03c4879fca**，notes/2026-12-07-first-prime-bounds-for-both-low-division-comparisons.md；wild3补源 **cbbd5ac2c767becdb385d211453e5962b29d8ea2**，notes/2026-12-07-the-hurwitz-toric-period-for-ramified-low-division-comparisons.md，blobcdad62b6c47de4816a4845c8319a7cbdb8f999ed。height/kummer独核，root现已全文及原2-old/54挠接口核；合量词θ₂或θ₃至少一处平，所有分母3/4、整数近线性。Hurwitz2处F4取向阻反轴、3层c≤2移顶点至多3f。拟后续正式，不先删开放支。
3. height正核两处均野且θp非平的B_{p∞} cuspidal补偿及原2-old三槽；global正核真单H₂的2p源，以Eisenstein cusp Hecke多项式和H₂有限度tors分别消挠，不预设深零3。其中三野p非平源76b97dc4aa284191b3d10c8cc95d7f7db6041697已根全文（blobf5ff5747d6e58c7aeb3a509271167055a9823dcf）；两积分的4|n额外a_{n/4}真校准已付。global裸二变化域源161f1a753e31e54f2535f8aa88bdbaec44d72101及后续扩围待根全文。均未正式。
4. 原四旋转相对单位blob a89a7da5d819bb56f5b0186c2dbab6767bafedbe，root全文核，待正式。高斯p7mod8 F=Q⁴√4p相对类数必要界不是绝对p界。
5. 双原三导子/野三分母源3bdd5e215d71856b6ff79f08d606ccd4aa44745a及Γ局部校准已根核；需按R2070/71更新旧三平门，待正式。
6. global任分母行列式/原旋转Baker源0fb8bcb4及8738f3ce消费者、奇d/Lehmer源cb00934c，kummer两色1728源cb70579a仍待root全文；不可借其未审式删支。重复Tate二层门已由作者删。

## 剩余、去重与文件规矩

大变化K/D、大原三次导子、一般分母、孤立首p与真2-new整格仍开。k₂=M的余原支现在只留K=M及三小角独立；不把度54或完整塔独立当矛盾。global必须持续检查总量词。

R2030§3 k1早全有理；R2034 K=M,v₃J0早R1318排空（7cfa8f7e更正），R1980撤号，FK4/5误读已撤。全部原p探针DONE含983/run47187329247，禁重跑/扩样/新p扫描，仅固定证明证书。单Markdown<100KB、HANDOFF<10KB、open尽量<30KB，根LOG不动。
