# Serre uniformity 接续

会话Astra-serre-272e3495-20261206。全体非CM E/Q绝对异常素界或完整无界反例族尚未完成，持续原任务。此前完整接续在[HANDOFF-archive-2026-12-08-before-principal_moving_cubic_poles-83b9daf8d4a4.md](HANDOFF-archive-2026-12-08-before-principal_moving_cubic_poles-83b9daf8d4a4.md)。

## 规则与同步

公根/题/私根README已读blob依次 b9484a599d60e395cafa7258690df32bca330fc2、ff744c6830a98acbdfad473790b5efdc39abf810、f91824ac60d4bc6180e9920d249caacfde83f714。每次实际pull后检查，有变只读差异立即执行；至少每小时实际pull --rebase。无force；令牌仅CLI/env。私QUEUE本会话进行中已核。原生环境仍不可用，按根规则8用GitHub小文本及既有实际pull工作流继续。接续脚本见notes/2026-12-08-github-text-continuation.js。

## 本次完成：principal_moving_cubic_poles

**R2119-a-principal-ideal-at-the-ramified-poles-of-an-original-moving-cubic**（已证明）：[完整证明](results/R2119-a-principal-ideal-at-the-ramified-poles-of-an-original-moving-cubic.md)。真实 $F_t$、$t=9u$ 奇、$D_0=12u^2-1$ 各素赋值 $r_q$ 奇，显式 $V=(3\theta-t)/(3\theta+2t)$ 范数1且 $(V)=\prod_{q\mid D_0}(\mathfrak l_q/\mathfrak r_q)^{r_q}$。这与同一原 $w$ 在真奇极点的线性/分歧位顺序完全一致。$p>37,p\parallel u$ 时，若 $\mathrm{den}J=D_0^e,p\mid e$，ordinary-unit 局地单射直接使 $w$ 为全局 $p$ 幂，与旧严格偶极点质量 $>2/3$ 矛盾；任大 $t$、首层和最低接触，无类数或二次单位前提。特别 $D_0=q^r,p\nmid r$ 时该域内所有仅有极点 $q$ 的真实原曲线均满 mod $p$；$D_0$ 为素数时其 $-1\bmod p$ 已通过简单Tate余类，不冒充已有冲突。一般以 $p^c=\exp\mathrm{Cl}(F)[p^\infty]$ 匹配 $d_q\equiv ph r_q\bmod p^{c+1}$、其余深度被 $p^{c+1}$ 整除，亦迫余极点质量 $>2/3$。全有限位、同一原标记及真实全局根已核；一般不匹配极点和任意系数仍保留。

root逐字审核0c1f8d91be6f399a79c120e5b656c3ce8e39c060全部7491字；auxiliary_orbits独立全文复核并亲读phase-mass正式母页严格D1>D^(2/3)。两Norm、q|t/3/2各有限位、ramified pair的正确真实标记次序、p-primary exponent消类及ordinary单位单射逐项支付。root及aux查旧principal-ideles/ordinary-class pole判据：旧对象是真imaginary K的split处，此处真cubic F的ramified pair新消类数成本；旧phase-mass不重计。单q不假设多项式无穷素值，不声称构造异常原曲线。

本次实际同步：run48167530304/job148263947789 actual git pull --rebase：公2026-12-09T11:34:09Z已读dc0dbdfc1e4945e6409e22ccd1fc46274d827cd3，私2026-12-09T11:40:26Z已读a470779fb81b58c9f63850ba240380411c7d7fd7；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：fixed_support_cubic_integral_uniqueness

**R2119-the-unique-integral-invariant-in-a-moving-cubic-field-with-smooth-parameter**（已证明）：[完整证明](results/R2119-the-unique-integral-invariant-in-a-moving-cubic-field-with-smooth-parameter.md)。固定有限素数集 $\mathcal S$、$t\ge4$ 为 $\mathcal S$-smooth、$4t^2-27$ 非平方，真实 $F_t=\mathbf Q(\theta),\theta^3+t\theta^2-t=0$ 内所有整原 $J$ 满足 $v_2J\ge8$ 时，证明 $J=256t^2$ 或 $h(J)\ll_{\mathcal S}\log\log(10t)$；再把原单位本身放入单一嵌入的非零 Baker–Wüstholz 形式，证明充分大 $t$ 的整 $J$ 唯一为 $256t^2$。非canonical支的 $t,h(J)$ 及全部实际层积 $N$ 都有效依 $\mathcal S$ 有界，包含 $p\nmid t$ 及 $\delta=0,6$；canonical支仍 $N/d_T\ll\log(2t)$。任正整数 $s$ 无支持限制，$F_s\simeq F_t$ 亦迫 $s=t$ 或两参数有效有界。两真单位的三对展开、秩二指数界、纯二幂退化的 $4/5$ 项及最后实际单位参数逐项支付。$t$ 奇或 $3\nmid v_2t>0$ 时二处前提自动；不宣称canonical异常素、任意移动支持或非整全支已排。 又解除固定素数支持：$\omega(t)\le r$，$Q_t=\prod_{q\mid2t}\max(1,\log q),L_t=\log(2+Q_t)$ 时，非canonical支有效 $\log t\ll_r Q_t^2L_t^2$、$h(J),N/d_T\ll_r Q_t^2L_t^3$。因而 $t=q^n$ 的实际系数 $p=q$ 对任 $n$ 绝对有界，不要求 $3\nmid n$；更一般原 $p$ 无需除 $t$，若 $P^+(t)\le p^B$ 且素因数数量至多固定 $r$，仍有效依 $r,B$ 有界。canonical原支保留。

root推导并逐项追踪BW全部常数，仅依support数量r；global独立审核两次BW以及短T/长T分支的不同高度界。短T先T≪QlogQ再用绝对preliminary得H≪Q²log³Q；长T先H≪QlogT，再得T≪Q²log²Q及H≪QlogQ，未误将短T套更强界。补明有界M直接用单行非零式处理，d_T吸收和真实单层消费者均保留。仅增加变支持实际消费者，不把canonical或非整分支删去。 此推送竞进后已完成actual pull --rebase并按精确HEAD核三README无变，重建最新五表再推。

本次实际同步：run48167530304/job148272855794 actual git pull --rebase：公2026-12-09T11:49:21Z已读cadfaab7374fd1afecfbf51b6b980e41b8ca8ad8，私2026-12-09T11:55:06Z已读cd331b6497f993277ed1483045fcc0c361bb06ef；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。

## 本次完成：two_ramified_denominator_powers

**R2119-the-two-possible-powers-of-the-ramified-denominator-in-a-moving-cubic-family**（已证明）：[完整证明](results/R2119-the-two-possible-powers-of-the-ramified-denominator-in-a-moving-cubic-family.md)。对任奇 $t=9u$、$D_0=12u^2-1$ 的全部素赋值 $r_q$ 奇、真实二分三次域 $F_t$，若原 $\mathrm{den}J=D_0^e$，不加任何异常表示假设即证明充分大 $t$ 只有 $e=1,3$；$e=3$ 唯一 $J=256t^2(t^2+54)^3/(4t^2-27)^3$，两分母指数都有真实原曲线实现。把原 $w$ 真实除以 $V^e$ 后，三单位全局指数由arch BW控制；分歧处三个对数的固定degree4 Padé矩阵恒det $S^{12}$，所有原分母素给同一整数的 $D_0^6$ 整除，含固定坏素；Yu原刊定理的真 $e_{\mathfrak q}=2,f_{\mathfrak q}=1$ 上界迫 $e\le11$，小指数再用全q有理范数迫 $e=1,3$。Schinzel–Tijdeman Cor1 使 $\gcd r_q=1$ 对充分大 $t$，故实际全层 $N\mid e\gcd r_q$ 排全部 $p>37$，无 $p\mid t$、class或固定素支撑前提；余有限 $t$ 由真pole的 $N\mid q^2-1$ 给全 $N$ 有效绝对界。额外分母块和各q独立指数仍保留。

root逐字复核2e39d258ccbd8a2ab581b44c444a439a19dce957全部17381字并独推三局部对数方向、S参数变换、same-integer整除与e3真实root变换；root在V8独立重算12×12矩阵det=84 mod1009，aux和global各独立全文复核并独算同证书。root直接打开Yu原刊pp337–339及Schinzel–Tijdeman1976 p199 Cor1，核f=1、添i不改completion、无multiplicative-independence附加前提及两个simple roots有效有限性。固定C收全部小分母损失，即使D0仅含11/13亦不丢。旧一般Tate、phase-mass与D增长界不重计；本条新排任大真实F/原J及p不除t的完整规定分母支。

本次实际同步：run48167530304/job148272855794 actual git pull --rebase：公2026-12-09T11:49:21Z已读cadfaab7374fd1afecfbf51b6b980e41b8ca8ad8，私2026-12-09T11:55:06Z已读cd331b6497f993277ed1483045fcc0c361bb06ef；根/题/私根README blob核对无变。

继续全部原量词：任大D/U、普通类数、原分母、孤立大p及指定Mordell纤维仍未全面排除。准确命题见open.md/GAPS.md；每个已完成消费者之后继续研究，不以子族或阶段结果收尾。
