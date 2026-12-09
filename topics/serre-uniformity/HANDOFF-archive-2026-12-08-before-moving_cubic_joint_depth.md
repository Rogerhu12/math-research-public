# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-08-before-odd_frobenius_moving_cubic.md](HANDOFF-archive-2026-12-08-before-odd_frobenius_moving_cubic.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生环境仍不可用，按根规则8用GitHub小文本及既有实际pull工作流继续。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：odd_frobenius_moving_cubic

**R2119-an-odd-frobenius-trace-and-the-full-product-of-actual-cartan-levels-in-moving-cubic-fields**（已证明）：[完整证明](results/R2119-an-odd-frobenius-trace-and-the-full-product-of-actual-cartan-levels-in-moving-cubic-fields.md)。在真实全实 $S_3$ 二分域 $L$、实二次预解式判别式 $D$ 上，若 $q\equiv3\bmod4$ 处二挠未分歧且 Frobenius 为三循环，则原曲线有当地好二扭、同一个非零奇迹 $A_q$，全部负号层乘积整除 $A_q$，而其余全部层由同一 $c\mathrm{Fr}_q\in G_{k(i)}$ 给 $N/\gcd(N,|A_q|)\ll_\epsilon D^{1/4+\epsilon}$。$q=3$ 的超奇异奇迹 $\pm3$ 也给全 $N$，补 R2102 原 ordinary-three 行；wild3 且 $k_3\ne\mathbf Q_3(i)$ 同样成立。实际移动三次域 $F_t=\mathbf Q[X]/(X^3+tX^2-t)$ 在列明三处条件下对所有具有该二分域的原 $E$ 给 $N\ll_\epsilon |t|^{1/2+\epsilon}$，故固定 $\delta>0$、$|t|\le p^{2-\delta}$ 排充分大原异常 $p$，含 $t=2p,p\equiv11\bmod12$；不限制原分母。构造真实参数族 $v_2J=9,v_3J=3,v_pJ=5$ 检查新三处范围。常数承接 R2090 的无效性；不宣称绝对全题界或例子确有异常素。

root逐字核冻结4ec7d8ce61e968c42ccb21f444a60800c463843c；核好二扭有限惯性、own q 排除、单一共同群元素、Newton/Eisenstein 三处分歧、真实三次生成元及2/3/p赋值。重读 R2102 当前全文相关段、R2097主表及既有范围，height独立全文对照确认 b9/三处奇超奇异未由旧共同界覆盖。各 R2090 常数及剩余任大判别式量词保持。实际10:50公私pull及三README不变回执已写入。

本次实际同步：run48167530304/job148237760027 actual git pull --rebase：公2026-12-09T10:50:04Z已读9ce48aa0d6034685982b27b02fbced493e24b676，私2026-12-09T10:50:11Z已读b07b0c1d66cc8cab45347bb40fc3aebfbca5f74c；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：wild_three_pole_signs

**R2119-wild-cubic-inertia-at-three-and-the-signs-of-original-poles**（已证明）：[完整证明](results/R2119-wild-cubic-inertia-at-three-and-the-signs-of-original-poles.md)。在原三处真 wild $C_3$ 下，以旧同时惯性号 $\chi_K|D_3=\chi_{k_2}|D_3$ 支付 Hilbert 因子，原奇深度极点积 $B$ 在每个实际完整层积 $P_K$ 满足 $B\equiv(n/3)\eta_K(\chi_K\chi_{-3})(T)$；$T$ 是原分子三模六正接触，$\eta_K$ 按完整二处表精确计算。常规二处行 $T=1$ 时所有层 $N\mid d-(n/3)B/d$；两个奇极点的独立 CRT 族排全部 $p>37$，且可令全部原极点通过任意预选整层的 unsigned Tate 测试。$b=6,u\equiv5(8)$、平方分母、$T=1$ 时真排二处两分歧类及 $p\equiv5(8)$；全 $N$ 四次界已由 R2102 支付，不重计。另给旧普通处符号法内 $2u^2+Hv^2$ 的显式范数证书，$H=7$ 两符号族均全排。R2053 的三单位分子公式及无立方因子族均归旧；Pell 变体仅核旧两高度窗口可失，未声称全部额外偶极点通过 Tate。

root逐字核冻结c2586633b14cc421ddc013fb6f0cac506aa2d0f8与9fd5520d5db1ae067b5792eb06b1f883a413c60a；逐处验 Hilbert 正负号、真 wild3 支、own coefficient 接触、完整 dyadic 表、CRT 互素模数与 Dirichlet 条件、Pell 不等价于全部 Tate 通过、H=7 Hasse 系数。R2053全文去重；重读 R2102 当前 wild3 补充，删除已付全N四次范围的新覆盖宣称。仅准确记录新三处公式、精确极点相关与二处分歧类排除；全题仍未完成。

本次实际同步：run48167530304/job148237760027 actual git pull --rebase：公2026-12-09T10:50:04Z已读9ce48aa0d6034685982b27b02fbced493e24b676，私2026-12-09T10:50:11Z已读b07b0c1d66cc8cab45347bb40fc3aebfbca5f74c；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：wild_cyclotomic_free_classes

**R2119-free-wild-group-ring-submodules-in-the-ordinary-class-groups-of-an-original-fermat-lift**（已证明）：[完整证明](results/R2119-free-wild-group-ring-submodules-in-the-ordinary-class-groups-of-an-original-fermat-lift.md)。真全实二分域、own 正非三次接触及原 $\lambda,1-\lambda$ 的全局 $p^s$ 根，给每层 $K_j=k(\zeta_{p^j})$ 的真实普通根理想且范数恰相容。双负 $(c-,\iota-)$ capitulation 为零，有限局部群环 socle 检验使 $\bigoplus_{m\in\mathcal M_p}(\mathbf Z/p^s)[C_{p^{j-1}}]\chi_k\omega^m$ 忠实嵌入普通类群，$|\mathcal M_p|\ge(1/4-O(1/\log p))p$。普通 Stickelberger 整元遂在整个 wild 群环逐系数为零；真实圆分专化与整值 floor 测度给 $s\le v_p h(k)+v_p(\varepsilon_k^{p^2-1}-1)-1$，且 $p\equiv5(12)$ 时同时有 $s\le v_p h(k')+(v_{\mathfrak p}(\varepsilon_{k'}^{p-1}-1)-1)/2$，$k'=\mathbf Q(\sqrt{p\,\mathrm{disc}k})$。$s=1$ 恢复旧首层条件；新增是全 wild 普通子模和整个根深度，不假设移动类数或单位深度有绝对界。旧另一二次域的 $432$ 极点预算不重计。

root逐字核d665c5eb2ea1387e6f87b4dce301816378685308与b9983074a39d05b530eadba2c23d8a2291f45817，独立推范数、双负单位H¹、群环socle、Stickelberger精确方向、centered floor相容及Bernoulli矩；global独立全文复核两稿及母页。root直接读Dasgupta作者稿§4.1–4.3(40)–(42)，Greither普通整元此前已核。文字检索并核R768/R686固定p43与旧real-pole预算对象，排除重计；修正底层引用及submodule标题，保留非分裂声明及完整损失。

本次实际同步：run48167530304/job148237760027 actual git pull --rebase：公2026-12-09T10:50:04Z已读9ce48aa0d6034685982b27b02fbced493e24b676，私2026-12-09T10:50:11Z已读b07b0c1d66cc8cab45347bb40fc3aebfbca5f74c；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。
