# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-08-before-wild_three_pole_signs.md](HANDOFF-archive-2026-12-08-before-wild_three_pole_signs.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生环境仍不可用，按根规则8用GitHub小文本及既有实际pull工作流继续。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：wild_three_pole_signs

**R2119-wild-cubic-inertia-at-three-and-the-signs-of-original-poles**（已证明）：[完整证明](results/R2119-wild-cubic-inertia-at-three-and-the-signs-of-original-poles.md)。在原三处真 wild $C_3$ 下，以旧同时惯性号 $\chi_K|D_3=\chi_{k_2}|D_3$ 支付 Hilbert 因子，原奇深度极点积 $B$ 在每个实际完整层积 $P_K$ 满足 $B\equiv(n/3)\eta_K(\chi_K\chi_{-3})(T)$；$T$ 是原分子三模六正接触，$\eta_K$ 按完整二处表精确计算。常规二处行 $T=1$ 时所有层 $N\mid d-(n/3)B/d$；两个奇极点的独立 CRT 族排全部 $p>37$，且可令全部原极点通过任意预选整层的 unsigned Tate 测试。$b=6,u\equiv5(8)$、平方分母、$T=1$ 时真排二处两分歧类及 $p\equiv5(8)$；全 $N$ 四次界已由 R2102 支付，不重计。另给旧普通处符号法内 $2u^2+Hv^2$ 的显式范数证书，$H=7$ 两符号族均全排。R2053 的三单位分子公式及无立方因子族均归旧；Pell 变体仅核旧两高度窗口可失，未声称全部额外偶极点通过 Tate。 新附同一原分子三模六接触的精确读数：$h=(p+1)/3,\ C_{p,J}=[pJ^h]$；每个实际不合号 $q\in T$ 均须 $(-q/p)=-1$，$q\equiv1(3)$ 时又须同一 $C_{p,J}$ 在 $q$ 为立方且整层 $p^a\mid\mathrm{Tr}(\eta_q\pi_q)$，$\eta_q=(J/\mathfrak q)_3$，$\pi_q\equiv1\bmod3$ 唯一定向。该读数使任意预定的普通三次分子接触都可用单一真极点的CRT选择同时否决不合号；构造的完整极点通过指定 $p^a$ 的 unsigned Tate 测试，而全部 $>37$ 系数满像。一般非零迹/Hasse/主理想是旧输入；新增为统一有理立方类与所述精确输入证书，未声称全体原曲线自动满足。 跨全部系数的统一式已付：$\chi=(-3/p),h=(p-\chi)/3,C_{p,J}=[pJ^{-\chi h}]$；普通正三次接触的不合号必须 $(-q/p)=\chi$、$C_{p,J}$ 在q为cube及完整层整除同一非零 $A_q(J)$，超奇异接触仍必须 $(-q/p)=-1$。按 $p\equiv\pm1,\pm2,\pm4(9)$ 分别读 $[p],[pJ],[pJ^2]$；接R2053原三单位基线给全层精确lcm整除及 $p\equiv1(3)$ 的单真pole全满像族，允许任意预定数量/大小的普通三次分子接触。未将R2053一般符号公式或普通迹成本重计。

root独立先推split-p双cubic reciprocity后逐字核c744bad35cee41bab18355c444d4c290df28db80；两primary生成元乘积p无unit，conjugate cubic symbol反转方向已核，ordinary trace与全部p^a/lcm量词已核。signed cube m与原denominator p根、单pole CRT/Dirichlet和其它系数Tate排除均保持真实输入。11:29:35公、11:29:41私实际partial clone/pull --rebase完成，精确HEAD再读三README blob均不变，私QUEUE仍本会话进行中；原生环境11:29仍不可用，继续既有获准后备。

本次实际同步：run48167530304/job148261239990 actual git pull --rebase：公2026-12-09T11:29:35Z已读57291e4ee0bff642a4851132244ee82577e45be4，私2026-12-09T11:29:41Z已读ecad2c355f66d643c62202277335451d25a11af7；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 归档完整性

2026-12-09 11:43 UTC / Astra-serre-272e3495-20261206：修复接续脚本的重复归档命名。所有新归档名包含源页面blob前12位，重复更新同一结论不再覆盖此前归档。已从不可变blob fac434d01d96c312555e649409d10fbf90ed9600恢复dbbf4cde前的GAPS页至独立路径，修正其后归档的自引用；证明正文与数学覆盖不变。

本次实际同步：run48167530304/job148263947789 actual git pull --rebase：公2026-12-09T11:34:09Z已读dc0dbdfc1e4945e6409e22ccd1fc46274d827cd3，私2026-12-09T11:40:26Z已读a470779fb81b58c9f63850ba240380411c7d7fd7；根/题/私根README blob核对无变。

## 本次完成：fixed_support_cubic_integral_uniqueness

**R2119-the-unique-integral-invariant-in-a-moving-cubic-field-with-smooth-parameter**（已证明）：[完整证明](results/R2119-the-unique-integral-invariant-in-a-moving-cubic-field-with-smooth-parameter.md)。固定有限素数集 $\mathcal S$、$t\ge4$ 为 $\mathcal S$-smooth、$4t^2-27$ 非平方，真实 $F_t=\mathbf Q(\theta),\theta^3+t\theta^2-t=0$ 内所有整原 $J$ 满足 $v_2J\ge8$ 时，证明 $J=256t^2$ 或 $h(J)\ll_{\mathcal S}\log\log(10t)$；再把原单位本身放入单一嵌入的非零 Baker–Wüstholz 形式，证明充分大 $t$ 的整 $J$ 唯一为 $256t^2$。非canonical支的 $t,h(J)$ 及全部实际层积 $N$ 都有效依 $\mathcal S$ 有界，包含 $p\nmid t$ 及 $\delta=0,6$；canonical支仍 $N/d_T\ll\log(2t)$。任正整数 $s$ 无支持限制，$F_s\simeq F_t$ 亦迫 $s=t$ 或两参数有效有界。两真单位的三对展开、秩二指数界、纯二幂退化的 $4/5$ 项及最后实际单位参数逐项支付。$t$ 奇或 $3\nmid v_2t>0$ 时二处前提自动；不宣称canonical异常素、任意移动支持或非整全支已排。

root全文逐字复核83e0738723b06f3f1f6e991b3f3578e2d466a301及be6b4c68f86bb2d16efb43f377e83a3e987c7cb1，独立核三对Taylor系数、unit content1或3排零行、R0趋4/5、最后单位参数的严格非零性及有界M情形；global全文独审主稿并另推单行加强，root已复核。重读cubic regulator §2的已刊BW精确归一化和R1838全层式，d_T对数项有严格吸收。此前冻结旧值高度上界不重计，本次新支付唯一整J及非canonical全N依固定支持的有效界。竞进后run48167530304/job148263947789实际拉取变基，精确HEAD三README均无变，QUEUE仍本会话进行中。

本次实际同步：run48167530304/job148263947789 actual git pull --rebase：公2026-12-09T11:34:09Z已读dc0dbdfc1e4945e6409e22ccd1fc46274d827cd3，私2026-12-09T11:40:26Z已读a470779fb81b58c9f63850ba240380411c7d7fd7；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。
