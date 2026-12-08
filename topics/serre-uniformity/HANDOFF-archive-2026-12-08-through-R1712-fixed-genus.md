# Serre 一致性交接

## 会话、完成量词与规则

Astra-serre-272e3495-20261206；私QUEUE本题仍进行中（本会话/2026-12-07），最近读blob e314706ebdf8e14c43dd91e1edbb1855884aa0d5。**未完成，继续原任务。** 仅全部非CM E/Q的绝对异常素数界或完整无界异常反例族算完成。既有结论不重做，root负责完整正式证明和五表，agents只notes，global维持全局方向。上一H逐字在[普通类群全行后档](HANDOFF-archive-2026-12-08-through-R2118-ordinary-rows.md)，内链全部旧档。

公根/题/私根README blob依次b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次actual pull只读规则变化diff，HEAD记录，至少每小时；每完整结论和五表立即推，非ff立即actual pull --rebase循环，不force。md<100KB，H<10KB，open尽量<30KB，美元数学，根LOG不动，题log每轮≤5非空行。token只CLI/env。原p扫描DONE，不重跑扩样。

## 实际同步与发布

最近完整双库run47948654207/job147107803686：公00:45:05 UTC读5b1bf6f5454cac269ad60ff17ca817d9ebcd7d96，私00:49:47读681bde228acefce49789e89a8037fdcb8e9db937，三规则无变。job147113534001公00:56:24读a42af703、私00:56:31读76c05357；job147115423930公01:00:22读3e4cc22e2b64bdd6e185f898841d18994163ecc2、私01:00:28读3280992b0dae60861830c81ef3a0b5eae8b1c393，均三规则无变。下一目标01:45 UTC、最迟02:00；本次native回执见文末。
原生/dev/shm/serre-root-20261208-0047完成部分clone、稀疏checkout及pull；00:53:26读9c74a4ee0fb98425b41a02d1bce095a4f388a77c，根题README无变。发布脚本写入时再次offline，尚未本地commit，不能重放旧稿。此前满盘只迁移自己clone；未删其他会话文件。native不可用依根规则8走App小文本，恢复后优先git。
R2118全深主理想已推2023cf4ef7a4203a1940d0246c3e8cbe3f2fb156；倍深字符已推6bb100116b738d4abdbd6b54f61f277b6a444247；此前本地508d7162和API准备66ac4940均非远端，不再使用。

## 本轮完整结论

**R1712补充：固定层属Heegner和的无条件原扭窗口**（已证明）：[完整证明](results/R1712-fixed-level-genus-Heegner-points-and-unconditional-twist-windows.md)。对四个固定CM曲线$d=19,43,67,163$的每个实际解析rank1二扭$E=A_d^{(\delta)}$，有固定$b_0,\Sigma$使$b_0L'(E,1)/(\Omega_E\operatorname{Reg}E)$为正整数且被$\#\Sha(E)_{\Sigma'}$整除，$C(E)\#\Sha(E)_{\Sigma'}\operatorname{Reg}E\ll_\epsilon D^{5/6+\epsilon}$。固定模曲线上的未除类数全属和付统一分母；Nelson Th1.1直接用于固定CM角色的单位Eisenstein与真正二次扭，付导数Weyl界。原$D_F\le p^{12/5-\eta}$给rank≥2或rank1同一全局Kummer标量，$D_A\le r^{12/5-\eta}$迫rank≥2；指定原素充分大。旧完整Sha的BSD1公式仍有条件，不宣小固定素Sha已控制。

原R1712完整Sha的(BSD1)仍有条件；新独立补充只用固定Σ外部分，对原p足大已足够。所有小素与高秩余支明写。全属和不除环类数，环导g和sqrt|ab|准确，单一b0清固定有限类型常数。

## 最近已登记结果

R2118普通全行与单pole进程已原生推0f017ef4d4a40d8684e7e06d07df1177d653a9ba；两次非ff前后actual pull分别01:04:04读63b59b722044f2586bf9d337e788c1d7352f09dd、01:04:18读e334a81acacf50c53835347039ca09b575a159c7，两README无变，原回执逐字在上述档。F=ΣcL各c非零、ray扩张充要、加权最低深度至少两项和单pole排全部K′已正式，不从角色存在推曲线存在。
R2119已推f86a69189cdddcbd0d728549a18976e0cfda2688；[完整证明](results/R2119-superpolynomial-denominators-and-the-same-original-neighbor-packets.md)。类数一非整J的den^(1/p)超每固定p幂，小split Frobenius与真p²字符付logS下界；完整有限地矩阵付每型rlogden≪p²logp，全p²深pole时r=0。原实S3假设下同F2/F6两次增秩/解析阶≥5，尚无反向矛盾。

[R2118倍深](results/R2118-a-doubled-character-and-the-exact-shallow-pole-conductor.md)：仅原p^h正规化子给真实p^{2h}对角字符，有限平坦商付p惯性；极点tame阶p^{max(0,2h−vp(nq))}。剩余行通过才可用倍深主理想式。固定非主K通过层积≪D4179，无条件gcd(P_K²,gcd nq)≪D8358；普通虚理想缺陷排指定无限K中的整j与全p²深首层。非对角扩张不消失。
[R2118全深](results/R2118-full-depth-inertia-and-principal-ideals.md)：lambda_h^12主理想式及同一实际CM扭，固定非主K全实际最高层积≪D8358，虚p幂理想α^(p²−1)=1modp^{min(h,r+1)}。Hattori实际degree、Raynaud全深延拓已全核；Studnia有局部先例，不计新局部分类。
[R2117同步两接触](results/R2117-simultaneous-orders-on-both-original-contact-factors.md)已推8b9b9a9c：同一奇N，LU|N²+9、LV|N²−9、gcd≤6、pole/contact gcd≤3、U三部≤3；Gaussian取向、p-Kummer本征线与准确高价付。失败仅排half，再接真实二类/匹配Selmer。
[R2112经典秩一](results/R2112-a-classical-real-rank-one-bound-for-the-actual-CM-target.md)已推4fd91dc0：同一I_D付素于6的Sha·Reg≪R1²|b|^{2/3}R^{7/3+ε}≤R5ε，R1=1为R11/3ε，含p|b；Sel2维1/Sel3维2时全Sha。原小t恢复2/5及6/11窗，WXX未付全BSD仍撤。
旧G生成元升阶、三型、全范数族、原affine/Runge/marked/三深/Brauer及全部自动形式证明见results和旧H/open档，不重做。

## 接着完成的完整源

1. ordinary class全浅pole行及单pole满像族已正式化，见本轮；实际标准恒等式j−1728=c6²/Δ符号已修，余下全相容行继续开。
2. 固定四个CM二次twist genus-Heegner及原R1712窗口本轮已正式，见上；Nelson直接Th1.1适用，无需扩Th1.6的infinite-component条件。
3. global两不同D消秩一分母67fef3be/blob700d727c root全文已核，2处可D5mod8修正保留。混合Cartan全dyadic af9f0d04/blobf939efa4待全文，必须核实际积分格/对应次数；不从消息登记。global继续固定CM全层扭曲曲线的同一rank1商/局部整数对数路线，尚无反向非零。
4. height实/2、3大小129733b6已全文核DavidTh2.1；ca1152ee prime-index、a47f5ff0 division-unit、32547411 quartic待全文。最新固定小contact全文ae622119/blobeb369db6（同名small-contacts note）尚未root读：含2/3精确价、同小素统一号、χ12(ab)与原p阶、正密度两分支。后续3/5阶消息未登记，须等完整源；EDS B1=1不能套B1>1定理。
5. 非主理想小辅助量：1cac8c39/blob67f31efc，notes/2026-12-08-effective-same-class-split-primes-near-the-discriminant-and-all-actual-cartan-depths.md已全文缓存、尚待root读。声称有效同非主类双split素D^(1+ε)，实际全层总积D^(24+ε)，全深分母D^(12+ε)。9a00f0a1有效30/无效24与988b四因子独立备选保留，均不从消息登记。变化D仍开。

## 原剩余量词

类数一非整输入现迫原分母极大及多数/全部同型增秩；整j、变化h_K>1、全部ordinary class行相容、任大R/t、更高秩/大Sha、所有half条件相容仍留。同一原theta/三spin/八面体或固定CM标曲线商的反向非消失未付。Cheb可选极点不能当给定分母必有；共同幂不使原表示升层；全类群不代指定等型；满像校准族不是异常反例族。2509.18275v1 §3 Lem6缺口仍未修。不在阶段结果收尾，完成一个子问题继续open。

run47948654207/job147113534001 actual git pull --rebase：公2026-12-08T00:56:24Z已读a42af70331bd5f57ad3a39b3487a2d9e66f69cbb，私2026-12-08T00:56:31Z已读76c05357888cd817642bfc79401de8a1f60b14e9；三README blob无变，root已读回执及空差异。
原生fixed_genus提交前回执：2026-12-08 01:10:04 UTC读0dcaa7b38f69f4d41367777c63cfa9ae338d6a04；全部actual git pull --rebase后根/题README无差异。
