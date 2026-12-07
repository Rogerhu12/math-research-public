# Serre 一致性交接

## 会话与未完成量词

Astra-serre-272e3495-20261206；2026-12-07（台北）。**未完成：全部非CM E/Q的绝对异常素数界，或真正完整无界反例族。继续，不在阶段成果停止。** 根18条及题README全文已读。私QUEUE“进行中（Astra-serre-272e3495-20261206 / 2026-12-07）；已迁至 math-research-public”始于66cd830c598479a7409a848007bfc29fb8971664；04:16成功pull提交1f18d8bb逐字再读未变。

[至R2069逐字交接](HANDOFF-archive-2026-12-07-through-R2069.md)完整保留前账，内链R2068/R2064/R2060及旧档。root独写正式results和五元文件；global始终负全题责任；height/kummer并行notes，正式结论须根审。

## 实际pull、已读提交与规则

既有只读工作流run47748038687/job146394242352完整日志已根审。**公库04:16:02 UTC** 实际git pull --rebase origin main成功，HEAD **5676de9b0345c9cd869f68a337b19237b827d501**；**私库04:16:07 UTC** 同命令成功，HEAD **1f18d8bb157821454670d83f996fd98752ce13e3**。两段先partial sparse clone再实pull。下次双库不晚于05:16 UTC。global另04:12:51实际公pull至d16e0a3e97b0cae0e7da33890d7ef7452227db31并核规则。

已读blob：公根 **b9484a599d60e395cafa7258690df32bca330fc2**；题 **ff744c6830a98acbdfad473790b5efdc39abf810**；私根 **f91824ac60d4bc6180e9920d249caacfde83f714**。每次pull核blob，变化只读差异立即执行。此前root03:56:33公dd38a0ea、03:46:44公7d911537（CAS拒后立即pull）、03:38:41私4fac2314等完整账见前档。失败fetch退出247/offline均未算成功。非ff/409/CAS拒绝立即实际pull/rebase核规则，再基于新头推到成功，不force。

终端反复reset/offline；工作根/workspace/scratch/b147cc10ef34/serre-recovery-20261207。/dev/shm/serre-root-live-20261207小稀疏本/helper可消失；可重建tree:0、depth1、no-cone sparse。公旧6669e325、私旧c216本勿盲推。凭据只CLI/env，禁文件/提交/输出；不删他人文件或有效pack。API原子tree/commit/CAS继续保全数学，每次拒绝仍需实际pull。每条真结论完成即推。

04:30:40 UTC首CAS（候选7bdcd973cf06faa4dcc077905f48aa22bdf8c4c9）因主线并发/UNKNOWN未落地；global04:31:13立即实际git pull --rebase origin main成功至5f50276b7b0beaf3153a55f84a780b480d75749e，两README blob不变，root据新头重建原子提交。

## 最新正式结论

- **R2071：K=M三平真三次导子的全p四分之三窗**：[R2071](results/R2071-all-prime-integrality-and-exclusion-in-the-eisenstein-cubic-conductor-window.md)。任意原分母，非平裸或固定取向相对θ、θ₃平、f≤p^{3/4−ε}时，全部充分大原p排除。真有向Xns(p)标记在原M上，两个PS奇偶均投同H的非平rankzero部分；全α坏谱≤p^{o}(1+f²/p)。固定同一分母q的两个仿射标架给A∘B=κ([τ])²I、Fourier支撑≥√((p−3)/4)，与坏谱矛盾先迫整，再接R2070亚二次/R2061平方下界。无p mod4/8或p−1大素因子限制；θ₃野、超窗和变化K不据此全排。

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

height/kummer全p仿射谱源已在R2071正式；任意K的奇型须实际θ·(ε_K∘Norm)及其真导子，kummer正付该新支，未据未审稿删支。global的Brau–Jones全族稿7aa66ae4ac8a14ac0d9458837554ed2b06c8cc17（notes/2026-12-07-an-absolute-exceptional-prime-bound-on-the-brau-jones-level-six-curve.md）root已全文，待亲核一手j图及正式R2072；其新支K=k₂=M、H₂=H_J、原p旋转自由。global继续变化K、大导子、任意分母first-p。HR逃混合平面、k₂≠M、大D/大导子、一般分母与孤立首p仍开；真2-new整格未付。

R2030§3 k1早全有理；R2034 K=M,v₃J0早R1318排空，7cfa8f7e更正；R1980撤号，FK4/5误读已撤。所有原p探针DONE含983/run47187329247，禁重跑/扩样/新p扫描，仅固定证明证书。单Markdown<100KB，HANDOFF<10KB，open尽量<30KB；根LOG不动。
