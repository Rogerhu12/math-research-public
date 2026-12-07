# Serre 一致性交接

## 会话与未完成量词

Astra-serre-272e3495-20261206；2026-12-07（台北）。**未完成：全部非CM E/Q的绝对异常素数界，或真正完整无界反例族。继续，不在阶段成果停止。** 根18条及题README全文已读。私QUEUE“进行中（Astra-serre-272e3495-20261206 / 2026-12-07）；已迁至 math-research-public”始于66cd830c598479a7409a848007bfc29fb8971664；04:16成功pull提交1f18d8bb逐字再读未变。

[至R2069逐字交接](HANDOFF-archive-2026-12-07-through-R2069.md)完整保留前账，内链R2068/R2064/R2060及旧档。root独写正式results和五元文件；global始终负全题责任；height/kummer并行notes，正式结论须根审。

## 实际pull、已读提交与规则

global约04:46的Contents409后，旧CLI实pull返回HTTP502未计成功；立即触发既有只读双库工作流run47751749063/job146405938768。完整日志已根审：公04:47:51 UTC实git pull --rebase成功至5e7773ac26665d52f9f16097aed080514ff8116c；私04:52:35 UTC实pull成功至728a725394725ef86530fc809cb6f38c8c96e296；两根/题README blobs全部不变。global收到实际回执后才重试低低角新稿。 下次公库不晚于05:47 UTC、私库不晚于05:52 UTC。此前04:16双库及global04:31:13公5f50276b成功pull记录在log和旧段，height另一次公pull到1993d7e6dfd4d9c8f42a4187f375f465493bbd86并核两README不变。

已读blob：公根 **b9484a599d60e395cafa7258690df32bca330fc2**；题 **ff744c6830a98acbdfad473790b5efdc39abf810**；私根 **f91824ac60d4bc6180e9920d249caacfde83f714**。每次pull核blob，变化只读差异立即执行。此前root03:56:33公dd38a0ea、03:46:44公7d911537（CAS拒后立即pull）、03:38:41私4fac2314等完整账见前档。失败fetch退出247/offline均未算成功。非ff/409/CAS拒绝立即实际pull/rebase核规则，再基于新头推到成功，不force。

终端反复reset/offline；工作根/workspace/scratch/b147cc10ef34/serre-recovery-20261207。/dev/shm/serre-root-live-20261207小稀疏本/helper可消失；可重建tree:0、depth1、no-cone sparse。公旧6669e325、私旧c216本勿盲推。凭据只CLI/env，禁文件/提交/输出；不删他人文件或有效pack。API原子tree/commit/CAS继续保全数学，每次拒绝仍需实际pull。每条真结论完成即推。

04:30:40 UTC首CAS（候选7bdcd973cf06faa4dcc077905f48aa22bdf8c4c9）因主线并发/UNKNOWN未落地；global04:31:13立即实际git pull --rebase origin main成功至5f50276b7b0beaf3153a55f84a780b480d75749e，两README blob不变，root据新头重建原子提交。

R2072首CAS04:54:10 UTC（候选0a21285bfabbdd587039c6aacaf65912267d4e8f）未落地；height04:55:37 UTC独立稀疏本实际git pull --rebase --depth 1 origin main成功至36c1d6319c14c39f9b907b6cd30203f16ec30da6，git status空、两README unchanged；global另04:55:46实pull同头，随后根据新main重试。

## 最新正式结论

- **R2072：整个Brau–Jones六级有理族的绝对界**：[R2072](results/R2072-an-absolute-exceptional-prime-bound-on-the-brau-jones-level-six-family.md)。所有t∈Q、非CM原j=2¹⁰3³t³(1−4t³)、所有二次扭及有理分母，大p均满GL₂。新支K=k₂=M且H₂=H_J，原p旋转自由；实际小S₃对角群的两PS奇偶真线、原6p尖全α消槽先迫整，每型k≳p^{1/5}/logp份−11秩零谱的短整算子给h≪p^{9/5}log²p，接原CM p²下界。其它K由二号M的原符号估计排。并得大p若k₂=M则K=M，且H₂,H_J,H_R在M上三线独立，合域degree54；此必要结构不排图外首p。

- **R2071** e01e699eb0dc9297188eacb3b526205cda9bf09f，K=M三平真三次导子的全p四分之三窗**：[R2071](results/R2071-all-prime-integrality-and-exclusion-in-the-eisenstein-cubic-conductor-window.md)。任意原分母，非平裸或固定取向相对θ、θ₃平、f≤p^{3/4−ε}时，全部充分大原p排除。真有向Xns(p)标记在原M上，两个PS奇偶均投同H的非平rankzero部分；全α坏谱≤p^{o}(1+f²/p)。固定同一分母q的两个仿射标架给A∘B=κ([τ])²I、Fourier支撑≥√((p−3)/4)，与坏谱矛盾先迫整，再接R2070亚二次/R2061平方下界。无p mod4/8或p−1大素因子限制；θ₃野、超窗和变化K不据此全排。

- **R2070** 23dfb98b28c89db703f6c599b545733286096e9d，三平原三次导子的近线性窗与全有理高度**：[R2070](results/R2070-nearly-linear-original-cubic-conductor-window-and-full-rational-height.md)。真实θ₃平、f≤p^{1−ε}时，全部p及所有原分母h(J)≪εp^{2−ε/4}log²p；裸角任意变化K和两类p，相对角K=M。真实整轴的ELMV表示数配同一群代数元Plancherel给多份同α秩零谱；有限处型域Gram行列式与物理首槽全嵌入范数支付完整分母。原整点D_K^{3/4}f≥p^{1−o}，每个固定K的该整数窗全排；任意分母仍仅在已有整性条件下排。全分母的真p深度为一且无另一ℓ≥p异常。K=M未排的非整点须logden≳p^{4/3}、h∼logden，孤立首层仍开。

- **R2069** eeddb69edb455ded000ac9057db89e8e9d62b59c：[行列式三/四色](results/R2069-determinant-cubic-and-quartic-units-near-quadratic-integral-height-and-depth-exclusions.md)。整J任K，p1mod3及p1mod8给近二次高度；p5mod8保f=pD_K。同K第二层在D≤cp⁴/log^{10或12}p排；Shanks素形状h≪p log³p、D≤p^{2−ε}的首层排。一般首p/分母仍开。
- **R2068** 1227ad3f8808d77bf32e4826f23fd4e73dc0f33b：[完整六塔](results/R2068-abelian-intersection-with-the-complete-six-division-tower-and-cyclotomic-base-change.md)。合6∞/p∞交有限阿贝尔，2∞最后D₈已排；Qab余交≤二次，真二次迫e4,p3mod4,p|D₂。下一冻结源排末二次，待正式。
- **R2067** 15b949d0d45ce7f075e75acedd978346b46030d0：K=M两真野三型，相对θ₃野/θp平及裸三,p都野，全分母f≤p^{1/3−ε}排，已整f≤p^{1−ε}排。
- **R2066** 29208d2d：任K,p2mod3整J有原旋转三次h≪p(1+R_F)logp；非整仅真(p²−1)次理想幂。
- **R2065–61**：变化K及同K多层真实CM下界；二号平凡/Q(i)全部有理支已排；三平平方根窗两根号；九hK1任意有理p^{4/3}下界、整p²下界；整个K=k₂=M真混合六平面全排。原量词见前档和results，不重做。

## 待正式及根审状态

1. 小/大塔Qab完全不交源 **31265e01a835d4274383a6365eac5c005aaea2ea**，notes/2026-12-07-linear-disjointness-of-the-small-and-large-division-towers-over-the-cyclotomic-closure.md，blob79a310206577e7d39c559556ddcbefab42a623d9。root全文及独立群论已核：满mod2+奇分歧的最大abelian=k₂Qμ2∞；真实C3固定行列式纤维消纯det楔；全6类二配对δ₂∧η+bε₃∧χ−3（η支撑2），再接R1947、R1318/R1332、R2055排。拟R2073，不宣称有效常数。
2. 多大塔联合Qab独立源 **9fb7239a7863b8e8041b0b6de30f756841260d28**，notes/2026-12-07-joint-independence-of-all-large-division-towers-over-the-cyclotomic-closure.md；agents核，root全文核群论，待正式与上条合，不排孤立p。
3. 原四旋转相对单位blob a89a7da5d819bb56f5b0186c2dbab6767bafedbe，root全文核：任K,p3mod4整h≪p(1+R−)logp，高斯p7mod8真F=Q⁴√4p及hF/hL必要界。未证类数比必大。
4. 双原三导子/野三分母源 **3bdd5e215d71856b6ff79f08d606ccd4aa44745a**，blob e8664b20，root全文及Γ局部校准§1核。K=M两真取向f+°f−°=ZP²；两真野型f≤p^{1−η}有den=B^{3p}、p^{1/3}≲logB≲fp^{o}、arch≲log²B及h∼3p logB。需按R2070刷新三平整数阈值，未套θp不配型。
5. global任分母行列式三次、原旋转三次真导子0fb8bcb4c87d8f13f73027d7f7f3e1ef243f1909及8738f3ce消费者待root全文和Bugeaud B′一手核；重复的三层分母推论已删，Tate二层早更强。
6. kummer两色/1728接触源 **cb70579aa91c8840e48a65a1774e6f3ac3ace04c**、global奇d及Lehmer真五次首层源 **cb00934c88970e660d661ef7ca4f239890c0d309** 待root全文；后者仅稀疏素导子形状，非全部p。

## 主线、剩余与去重

height/kummer全p仿射谱源已在R2071正式；任意K的奇型须实际θ·(ε_K∘Norm)及其真导子，源bb72e37bd4c3cb571f27ba721f5b2aec2568f91c（同名two-cartan-orientations-at-a-pole-for-every-original-quadratic-field.md）root全文和新增Dickson十次恒等均已核，待正式；保真实f′三/p的uniformizer和split p的CM例外。Brau–Jones全族源7aa66ae4已R2072正式，k₂=M的大p余支只留K=M且H₂,H_J,H_R独立。global正推低低相对θ₂θ_J的真有向源及2-old槽，不是原旋转相对角，尚未根全文。global继续变化K、大导子、任意分母first-p。HR逃混合平面、k₂≠M、大D/大导子、一般分母与孤立首p仍开；真2-new整格未付。

R2030§3 k1早全有理；R2034 K=M,v₃J0早R1318排空，7cfa8f7e更正；R1980撤号，FK4/5误读已撤。所有原p探针DONE含983/run47187329247，禁重跑/扩样/新p扫描，仅固定证明证书。单Markdown<100KB，HANDOFF<10KB，open尽量<30KB；根LOG不动。
