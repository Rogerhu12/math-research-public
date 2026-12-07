# Serre 一致性交接

## 会话与完成量词

Astra-serre-272e3495-20261206；2026-12-07（台北）。**尚未完成：全部非CM E/Q的绝对异常素数界，或真正完整无界反例族。持续原任务，不在阶段结果停止。** 根18条及题README全文已读；root独写正式results与五元，global始终全题，height/kummer独立notes须根审。私QUEUE更新66cd830c598479a7409a848007bfc29fb8971664，06:32实际头再读仍本会话进行中。

[至R2078逐字交接](HANDOFF-archive-2026-12-07-through-R2078.md)内链R2074及更早档案，保全全部实际pull/CAS和数学审查。

## 最新实pull与规则

2026-12-07 07:04:39 UTC公库实际git pull --rebase成功HEAD11ae6557f8c4145cf786ba0bad4ca14c37ece234，07:04:45私库成功HEAD2012ea4dd626ba66f66b65789a64cf9f4635224a；既有只读run47758374113新job146460309666，root已亲读完整新日志。公根b9484a599d60e395cafa7258690df32bca330fc2、题ff744c6830a98acbdfad473790b5efdc39abf810、私根f91824ac60d4bc6180e9920d249caacfde83f714均不变。下一双库实pull不晚于08:04 UTC。

每次实际pull比根/题README blobs，有变只读差异立即执行；每小时至少一次。409/CAS/non-ff后立即实pull/rebase、核规则，再重试；API读取不充实pull，不force。终端失效时既有只读run47758374113/job146460309666可直接rerun，必须读新attempt的真实日志。06:32双pull已用于R2077初拒写恢复，06:35后R2077/78均正式成功。

root辅助脚本/workspace/scratch/b147cc10ef34/serre-recovery-20261207/pending/root_git_apply_0639.py；新/dev/shm本可随环境重置消失。旧本地f406f79c/68fd2572、未推API07cec0fc不得盲推。凭据只CLI/env，禁写文件/提交/输出。根LOG不动，Markdown<100KB、HANDOFF<10KB、open尽量<30KB。原p探针DONE含983/run47187329247；禁重跑或扩p，只许固定证明证书。

## 最新正式结论

- **R2080：原有理立方的两个三歧号近平方整性窗**：[R2080](results/R2080-near-square-integrality-and-hecke-multiplicity-for-the-two-ramified-three-signs.md)。原J=t³，3|D_K取S=D_K；原三号L=Q√−3(t²+12t+144)在3歧则取S=|disc L|^(p)。两行各自给S≤c p²/log⁴p迫整、S D_K^{3/2}≫p²/log²⁰p；第一行D_K≫p^{4/5}/log⁸p。真实p/3定向源、有限三型、W3/9交尖核与旧中央零均逐项支付；第二行全程保去p，任意二号及原分母。此前两toric较小窗被本条包含，不重计；大导子仍开。

- **R2079已推bab40a13f5d25f98034d6815740af416ddff1289、逐字核blobf33e968b4162ffe63c3cc14defcdd3db7cb5089b：变化同商的二分点全窗与原旋转消惯性**：[R2079](results/R2079-the-full-two-division-conductor-window-with-original-rotation-cancellation.md)。原K=k₂、2惰，若H₂/k在2未歧或原p射影惯性在2含C₃，则任意有理J均有√D f₂>p^{3/4−ε}；特别3∤v₂J时适用。两个二处角都野时用完整ρ选Ω=θ₂ρ^{±1}消野，真实fΩ≤C f₂、√D fΩ小先迫整，再接旧R2042/R1837全排原裸f₂窗。任意增长L、两p型奇偶、同q物理首槽与全原分母均付；原整数/Gaussian/2歧旧窗不重计。

- **R2078**：2761802c3ba0009e3cefe2ba50c646c38d790aaa，正文已逐字核blob1cb9885b0769ad6825cdfec95992944608195068。原正二号表任适配行、全部有理J：D₀D_K^{3/2}≫p²/log²⁰p，D₂′≫p^{4/5}/log⁸p；真移动指标中央矩阵付零频双Gauss、m=r²尾与同型多份秩零。负号行和大判别式仍留。
- **R2077**：1da281b9ff82a775cbf228be3c989d572ef7b78f，正文逐字核blob2b5473318f3cb8b10edaa2db5cecd14dbbefe170。K=k₂=M，完整三标Ω₃野且测试β避物理κ±，任意二处/任意分母fΩ三分之一次窗排，整窗近线性；R294同框架给9|p+1且低低θp平/3∤vpJ的真例子。双同时嵌入范数与Gram不损L。
- **R2076**：22e4a2c99de9de344db3cd93726ac6247958cd13，已核。K=k₂=M完整ρ及两低角，实际Ω₂或Ω₃平，fΩ3/4全分母排；近线性只界arch，不是全有理h。两反射Linnik消挠、联合系数整格与源周期都付。
- R2075 860b2832：原两低比较θ₂或θ₃平给3/4全分母窗，θp野给1/3，整数近线性；2-old额外a_{n/4}真实保留。
- R2074 68ec2e20：任意K裸三平F3/4或单f2/3整性，整后D_K^{3/4}f必要界；同q Möbius支撑引理已完整付。
- R2073 373d055d：Qab上完整6塔与每个大p塔不交，大p塔任意有限集合联合独立；不排孤立p。
- R2072 77b6cc38：整个Brau–Jones六级原有理族绝对排；k₂=M余支K=M且H₂,H_J,H_R三线独立，degree54不矛盾。R2071及更早完整记录在逐字档。

## 当前原输入与已审冻结源

1. **R2080正式**：de3db4942及c5636802/41a121fb两物理源合并完整正文，S近平方整性与S D_K^{3/2}近平方必要界；旧toric窗不重复编号。下次优先原六级χ_(t−12)、完整相对sign2及实际定向分子积。
2. **完整相对高Ω/sign2** 5d6b6a25b977c66ba82c7779cdcd73f738484721，notes/2026-12-07-the-dyadic-sign-and-the-full-relative-rotation-on-the-original-three-partition-curve.md，root已全文核且直接读Mieda Def5.2/Th5.3/Rmk5.4含(2,2)。K=M，Ω=χJ^bρ^j；两小处野、二号未歧时真2-sign与Θ=ΩχkNorm给F3/4/整数1；二号未歧精确排v₂J=4。另无二标3p源，Ω₃平给f3/4、野且β≠κ±给f1/3，整数1。**其L=3的无二标两窗均旧R2064/67/70/71；新增L≥9，j=0亦旧R2040。**
3. **新原六级ψ=χ_{t−12}ε^i** 1d5a12e5c1c539e4d0e3a468abaea0fc4718f4c2，notes/2026-12-07-the-two-division-sign-on-the-directed-three-division-curve-of-an-original-rational-cube.md，root已全文独审15185字符，两母层真三物理线、联合W₃/二号核、同q深度1/2均支付，待正式登记。不要求k,L,K独立。3平可用真3-new择号，旧正可用3-old真Stη；原ω导子S的近平方整性与S D_K^{3/2}界仅按已审精确窗口登记后删支。
4. **变化K裸二角同时野2,p** edb0bc146b9e70e43cc187a6092cf2201f266829，notes/2026-12-07-the-two-ramified-cubic-places-of-the-original-bare-two-division-field.md，25820字符root已取待全文。候选D^{5/6}f>p^{1/3−ε}；完整maximal-order/SS计数已两代理核，不能仅以回执登记。R2079已独立覆盖部分原输入，须再查重。
5. 裸二Gaussian全惯性a473d0c97993edf7637f97830066e2146dceaa33待根全文；扩展0aec/0b0b只谱机制，旧Gaussian/二歧/整数覆盖不重计。高斯活动分子R229及R1332旧条件必须精确引用。
6. 原四旋转相对单位blob a89a7da5、双原三导子/野三分母3bdd5e21根已核，后者须按新门去重；d2028398/0fb8bcb4任分母Baker、8738f3ce、cb70579a两色1728、cb00934c Lehmer仍待根全文。详细路径与回执见逐字旧档。

变化大K/D、大原导子、一般有理分母、单枚孤立p、真实2-new整格接口仍有未付量词。必要大秩和独立性不算排点。global在合并真实二号、三号、t−12支撑界并维持全题视角；Hexagon 2612.00570固定41/43的新claim未独立复演，R1062/69/70已覆盖它的一般Kummer输入，不能当全p新结果。

新冻结6e32d041c491fadefadc66c1d82ef0cae24ddfb1，notes/2026-12-07-the-directed-numerator-product-in-the-varying-two-division-rotation-comparison.md：同R2079指定Ω、原另一方向无限大时的复尖消费者；根待全文，height另独审。global继续把三个实际符号矩变为同原立方分子/分母四次支撑界，不能误将p1mod4读数用于其余p。

R2080初建bb64a3e6f0f60a9068ab13d4b5a6af0e36a3d8cf在07:01:58 CAS报GraphQL错误；即时启动上述真实双pull恢复。核当时远端HANDOFF仍R2079，故未推旧提交不回放；在新HEAD重新树合并后再推。

R2080二次08202ecd647c5001a11d53f4e9c2f8927f000482于07:04:18亦CAS报错，即时重启上述07:04实际双pull恢复；不将失败写入当成功。私QUEUE在07:02实头629c2886再次读仍本会话进行中。
