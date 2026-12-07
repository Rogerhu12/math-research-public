# Serre 一致性交接

## 会话与完成标准

Astra-serre-272e3495-20261206，2026-12-07登记。**未完成，持续全部原任务。** 仅全部非CM E/Q的绝对异常素界或完整无界异常反例族才完成。根README18条、题README及既有全文已读；root独写正式正文与五元，agents只写notes。完整前交接逐字存[HANDOFF-archive-2026-12-07-through-R1931-prime-reverse.md](HANDOFF-archive-2026-12-07-through-R1931-prime-reverse.md)，内链全部旧档，归档不撤任何结论。本轮较早全文另存[HANDOFF-archive-2026-12-07-through-R2112-double-chord.md](HANDOFF-archive-2026-12-07-through-R2112-double-chord.md)。

本次重写前逐字全文另存[HANDOFF-archive-2026-12-07-through-R2112-brauer.md](HANDOFF-archive-2026-12-07-through-R2112-brauer.md)。

## 同步与执行

2026-12-07 20:36:41 UTC，root恢复后以新partialclone原生actual pull --rebase成功，公库已读HEADe3ed1aa0527758cf71e4fb7b7a3f104a9d988d75；20:36:57私库actual pull --rebase成功，已读HEADf393484b80524a6c3b1a569efaea344a337c2736。根/题/私根README仍为b9484a599d60e395cafa7258690df32bca330fc2 / ff744c6830a98acbdfad473790b5efdc39abf810 / f91824ac60d4bc6180e9920d249caacfde83f714，差异为空。私QUEUE仍blob28f4f7454f964cbe717eb592ed14087d037cec21且本课题进行中（Astra-serre-272e3495-20261206 / 2026-12-07）。两个实际pull完整stdout均根全读，下一双库actualpull≤21:25 UTC。mutation error/nonff立即pull --rebase，不重放失败树。

每pull比较两README，变则只读diff立刻执行，读过HEAD/blob入记录。token只CLI/env不入文件提交；根LOG不动。单md<100KB、H<10KB、open尽量<30KB。原p扫描DONE含983/run47187329247，不重跑、不扩样；仅固定证明证书可。执行器及V8会分别重置，agents可被中断，检查后显式followup；不因离线停止研究。20:04原生恢复，20:10:55再actualpull至759d01d7d43ccd7a3793aa5c0707c688be1ead80，两README空diff。20:13再次离线；20:24原生与20:25 API恢复，双库实际pull及完整待交正文均接续，失败不计actualpull。

## 最新正式结论

**R2114应用补充：任端点的支撑35全排**：[完整证明](results/R2114-exclusion-of-contact-support-thirty-five.md)。任原因子 \(F=u\pm v\) 若 \(3\mid v_3F\)，则活动支撑既不包含于 \(\{5\}\) 也不包含于 \(\{7\}\)，另一边支撑任意。因两边至少一边三进估值为零，结合各边非空得到全部原端点 \(R\ne35\)，无需平方或共同根假设。两个固定层2700/5292的全部125/200轨与所有零轨的全Sturm核验已根实际通过；任大相容支撑及绝对原p界仍未付。
完整数学源5105c3c1/35c1dad2及其等价整理8689d16f/e918f9b1根全审，BVY原条款直接核；2700/5292全部规范系统与所有CM全Sturm均根实际通过。5292最后补尾run47907592892/job146936144138的完整208行与SHA256已核，无原p扫描。

**R2112应用补充：算术Brauer全评价与水平Sha零**：[同母附页](results/R2112-arithmetic-brauer-evaluation-and-horizontal-sha.md)。同一双弦曲面的奇主算术超越Brauer群恰为两指定同余槽，并有真算术代表；原裂M极点的联合评价满 $(P^{-1}\mathbf Z/\mathbf Z)^2$，惰M满一条线，其余处为零。同一局部扭存在无穷多全局平方类，通常Selmer定位分别满或零。对全部非退化原参数与任意 $j=0$ 靶，函数域上的水平 $\Sha[\ell^\infty]=0$ 对每个 $\ell>37$ 无条件成立，由一个明确的M值二次闭点同时检测；几何不变量及曲面算术Brauer类仍可非零。固定rank18晶格的全素一致界未付。
全文扩展fba8e2e/7d3f23d7已root全读；SZ、Morrison扫描112/115页、Cadoret–Charles1.2.1、FL1.5、Lemos2.2、Saïdi–Tamagawa4.1及杯积原式均核。没有把弱逼近障碍或几何Sha非零换作原p矛盾。

**R2114双范数与首层**：[完整证明](results/R2114-two-homogeneous-cyclotomic-norms-and-the-first-active-layer.md)，已成功73257517/8fd16bf9。明确的 \(3\nmid h_p^-\) 或普通类群条件下，单素幂端、唯一浅极点且深度gap≥2的每个实际层有准确阶活动素；全缺失数与两原范数曲率已付。类群条件、其余相消深度及任大相容R均保留。完整源6be9235f/41831162与Dupuy原刊已根全审，不重做。

**R2112应用补充：同一水平弦的两满阶类与第三严格类**：[同母附页](results/R2112-two-sides-of-one-horizontal-chord.md)。原d=2D+S(l³+l⁻³)上两弦点分别从C^d、C^(−3d)经实际标架和CM三同源进入同一Sel_P(A_b^d)。任指定真pole，CRT给无穷不同d且两类联合阶P²；裂M时单q两槽，惰M时q,p两行。可兼取负根号，奇偶迫第三满P类并可在指定q严格局部零，惰M时亦在p零。generic靶rank0，几何Sha[p^n]^GQ恰(C_{p^min(n,h*)})²；两固定弦另给6/2实单位测试。未假定这些有理纤维rank0或Sha有限，不消任意p。
新正文源2a22169b/9bee4988的25,101字符root全文核，Lemos/DD两原定理条款直接读。无穷d三满P允许高corank或非零有限Sha模div，未排任大p。


**R2114应用补充：原每层两号的本原活动素与全部三进深度**：[同母附页](results/R2114-primitive-active-primes-at-every-attained-layer.md)。u=x^(p^h)、v=y^(p^h)且两根不同时±1(mod9)，每层t都有准确阶p^t、2p^t的两个原活动素，共2h互异，R≥∏(2p^t+1)²；另有共同2^k根时每层k+2种准确阶。7/13/37的实际剩余类可检测两根均三进立方的部分支。一般m=min(v₃(x²−1),v₃(y²−1))−1，每个本原层含3^(m+1)不整除原估值的素；m>0不据此计活动。证明用整Stickelberger元和同一半局部三进微分，不假设类数或GRH。
完整源40cdbf5b/60342fae 7,049字符根已全文核；整Stickelberger原条款和全3进深度原论证均审。没有把m>0深度界换成活动数。齐次双范数现已完整正式，见上；其明示类群条件保留。

R1931素数层反向测试已成功19ee18a573c8ab37350cb2c8e013798e16f30554；新附页ee1c05a1e76267e6bd2058c8a419f3619f412b1a、母稿239e2b0780ee49adeffec8e5ccf90f2249a109b4两稿不可变全文与草稿完全相同。真p² PS、p分歧spin、两parity、所有Satake单位圆的共tame张量及Sturm⌊(p+1)/6⌋已付；global投影非零仍缺。Casselman/Prasad/HK已核。

R2114自然根08b8048c/09c4893b：两根5∤d、6∤d各线活动，2^k根k+2奇素互素因子、所有平方端点两素支撑全排。根独算全部35轨四频/三频通过，原刊BVY3.3/3.4/4.3全核。R2112固定Gauss4be3fa76/3f748e79：D处同G及iG、p处独立槽、G本原和任有限CM阿贝尔层相容的完整P平移已付；必须检测素真除原D。

Heegner cf1a2556/8f2d5d21、p类2a97da7、R1931全三余类3b18de8、R2109定向493a7ca、R2111饱和16f6755及更早全文均保留，精确边界见档链/GAPS。固定b=140/700/980/4900的条件性原支已全排；不把Selmer corank称真rank，不把有限Sha模div称全Sha有限。

## 已冻结待整合

1. primitive PS c460bdd4/180e2a2a 20,318字符根早已全文审：整个primitive轨、无穷单点、k=0 Jacobi、一般阶条件与density-one p上PS allbut o(p²)。待独立正式附页；不扩到SC，不付全部孤立p。
2. R35全部固定谱证书已正式整合，见上；不重跑已经通过的固定层或原p。
3. 双弦源已正式并入，见最新结论，不重做已付局部或几何推导。
4. 双弦Brauer扩展已完整正式，见上；下一步需要同一全局平方类的真正逆消费者，低属多节取迹仍落generic二挠。
5. CM大小/三下降ce930c61/76e46b5a的37,249字符root未全文；BF2206 Cor2、BT2506.03465v2 Th1.1已核。Nelson混合下降、奇类与Wan2611.29641未全审，不消费。

## 新文献审核与未闭合量词

root已直接读2509.18275v1 §3原文：Lemma6从D_r∩H′=1推L^D_r⊃K′不成立；p=41,q=3,r=2时ord₄₁2=20、2在Qζ₃惰，分解群为图而交平。此为中间群推理反例，不是原Diophantine方程反例。Definition4理想交集的max估值与Lemma4(3)全称量词也不相容，Lemma5缺乘积互素性。故该稿不能作为剩余立方层排除的输入。

指定原theta/八面体因子的反向非零、任变大支撑/导子和全部相容CM、孤立任大异常p仍开放。必要秩/中央零、类群/几何或算术Brauer非零、正密度局部族均非矛盾。每条完整根核结论即推，随后接原open；不在阶段报告结束。

2026-12-07 20:08:05 UTC，root原生提交前实际git pull --rebase成功，已读HEAD732575178ad0cff2661de2dd80c145da388e9746；根/题README仍为已读b9484a599d60e395cafa7258690df32bca330fc2/ff744c6830a98acbdfad473790b5efdc39abf810，完整diff为空。

2026-12-07 20:31:13 UTC，root本次正式提交后原生actual git pull --rebase成功，已读HEAD020e2b92e77beb0b90b6af3ada8c7d956a190ff5；根/题README仍b9484a599d60e395cafa7258690df32bca330fc2/ff744c6830a98acbdfad473790b5efdc39abf810，差异为空。

2026-12-07 20:40:08 UTC，root本次正式提交后原生actual git pull --rebase成功，已读HEADa2d168044c369ed0c44bbe5cd6cbdbe7b0bc8933；根/题README仍b9484a599d60e395cafa7258690df32bca330fc2/ff744c6830a98acbdfad473790b5efdc39abf810，差异为空。
