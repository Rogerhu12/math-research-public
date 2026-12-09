# Serre uniformity 工作日志

此前完整日志及更早归档链保存在[log/log-archive-2026-12-09-before-odd_frobenius_moving_cubic.md](log/log-archive-2026-12-09-before-odd_frobenius_moving_cubic.md)。本页续记，所有原结论和接续历史均保留。

2026-12-09 11:02:28 UTC / Astra-serre-272e3495-20261206：results/R2119-an-odd-frobenius-trace-and-the-full-product-of-actual-cartan-levels-in-moving-cubic-fields.md完整证明及接续记录同步。
在真实全实 $S_3$ 二分域 $L$、实二次预解式判别式 $D$ 上，若 $q\equiv3\bmod4$ 处二挠未分歧且 Frobenius 为三循环，则原曲线有当地好二扭、同一个非零奇迹 $A_q$，全部负号层乘积整除 $A_q$，而其余全部层由同一 $c\mathrm{Fr}_q\in G_{k(i)}$ 给 $N/\gcd(N,|A_q|)\ll_\epsilon D^{1/4+\epsilon}$。$q=3$ 的超奇异奇迹 $\pm3$ 也给全 $N$，补 R2102 原 ordinary-three 行；wild3 且 $k_3\ne\mathbf Q_3(i)$ 同样成立。实际移动三次域 $F_t=\mathbf Q[X]/(X^3+tX^2-t)$ 在列明三处条件下对所有具有该二分域的原 $E$ 给 $N\ll_\epsilon |t|^{1/2+\epsilon}$，故固定 $\delta>0$、$|t|\le p^{2-\delta}$ 排充分大原异常 $p$，含 $t=2p,p\equiv11\bmod12$；不限制原分母。构造真实参数族 $v_2J=9,v_3J=3,v_pJ=5$ 检查新三处范围。常数承接 R2090 的无效性；不宣称绝对全题界或例子确有异常素。
核验与边界：root逐字核冻结4ec7d8ce61e968c42ccb21f444a60800c463843c；核好二扭有限惯性、own q 排除、单一共同群元素、Newton/Eisenstein 三处分歧、真实三次生成元及2/3/p赋值。重读 R2102 当前全文相关段、R2097主表及既有范围，height独立全文对照确认 b9/三处奇超奇异未由旧共同界覆盖。各 R2090 常数及剩余任大判别式量词保持。实际10:50公私pull及三README不变回执已写入。
实际pull回执：run48167530304/job148237760027 actual git pull --rebase：公2026-12-09T10:50:04Z已读9ce48aa0d6034685982b27b02fbced493e24b676，私2026-12-09T10:50:11Z已读b07b0c1d66cc8cab45347bb40fc3aebfbca5f74c；根/题/私根README blob核对无变。

2026-12-09 11:04:11 UTC / Astra-serre-272e3495-20261206：results/R2119-wild-cubic-inertia-at-three-and-the-signs-of-original-poles.md完整证明及接续记录同步。
在原三处真 wild $C_3$ 下，以旧同时惯性号 $\chi_K|D_3=\chi_{k_2}|D_3$ 支付 Hilbert 因子，原奇深度极点积 $B$ 在每个实际完整层积 $P_K$ 满足 $B\equiv(n/3)\eta_K(\chi_K\chi_{-3})(T)$；$T$ 是原分子三模六正接触，$\eta_K$ 按完整二处表精确计算。常规二处行 $T=1$ 时所有层 $N\mid d-(n/3)B/d$；两个奇极点的独立 CRT 族排全部 $p>37$，且可令全部原极点通过任意预选整层的 unsigned Tate 测试。$b=6,u\equiv5(8)$、平方分母、$T=1$ 时真排二处两分歧类及 $p\equiv5(8)$；全 $N$ 四次界已由 R2102 支付，不重计。另给旧普通处符号法内 $2u^2+Hv^2$ 的显式范数证书，$H=7$ 两符号族均全排。R2053 的三单位分子公式及无立方因子族均归旧；Pell 变体仅核旧两高度窗口可失，未声称全部额外偶极点通过 Tate。
核验与边界：root逐字核冻结c2586633b14cc421ddc013fb6f0cac506aa2d0f8与9fd5520d5db1ae067b5792eb06b1f883a413c60a；逐处验 Hilbert 正负号、真 wild3 支、own coefficient 接触、完整 dyadic 表、CRT 互素模数与 Dirichlet 条件、Pell 不等价于全部 Tate 通过、H=7 Hasse 系数。R2053全文去重；重读 R2102 当前 wild3 补充，删除已付全N四次范围的新覆盖宣称。仅准确记录新三处公式、精确极点相关与二处分歧类排除；全题仍未完成。
实际pull回执：run48167530304/job148237760027 actual git pull --rebase：公2026-12-09T10:50:04Z已读9ce48aa0d6034685982b27b02fbced493e24b676，私2026-12-09T10:50:11Z已读b07b0c1d66cc8cab45347bb40fc3aebfbca5f74c；根/题/私根README blob核对无变。
