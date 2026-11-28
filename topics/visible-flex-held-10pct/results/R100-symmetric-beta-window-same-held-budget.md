# R100：同保护窗的对称 Beta 多项式与完整核心改变界

**已证明：以下条件窗口、真积分曲率及核心变化命题。** 正式登记：2026-11-28，Astra-held10-7c4e33ee-20261128。沿用 [R91](R91-period-mean-compensation-and-wider-core-box.md) 与 [R94](R94-binary64-core-window-period-budget.md) 已付输入盒及真实参数舍入界。

本条是新核心设计的解析备用，尚未接入任何真实 BVP。当前主输入、原 material 模块、RHS/Jac 分组及全部科学验收门不变。这里证明正则性和显式真积分界，并未把当前有限角谱误差归因于窗口，也未声称有限 $M$ 的残差已经改善。

## 1. 实际旧窗及共同输入

当前 `scripts/resume_transfer/material_flattened_support_core.py` 的真实 SHA256 是 `1d655f2bdad53e1d320c1115a9873abe399a9b7ba930722c415d02dedb9b1f20`。其中

$$
W_4(t)=126t^5-420t^6+540t^7-315t^8+70t^9,
\qquad W_4'(t)=630t^4(1-t)^4.
$$

这是 degree 9、$r=4$ 的窗，接常数后为 $C^4$；不是 septic。新小证书同时核原文件 SHA 和 AST 中的完整字面系数。

以下固定同一真实支持核心、同一材料弧长 $u$、同一反射轴及三重中心。令 $T=2\pi/3$、$L=T/2$，原曲率为 $\kappa_0(u)$。沿用 R91/R94 的充分输入盒

$$
\frac9{17}\le\kappa_0\le9,\qquad k=\frac12,
\qquad\int_0^T\kappa_0(u)\,du=T.
$$

例如原支持半径的 $A\le8/9$ 充分保证该曲率盒。本条不重新证明该旧充分条件，也不把它当成必要条件。保护半窗和过渡宽度保持真实 binary64 值

$$
S_* =\frac{3039929748475085}{4503599627370496},
\qquad b_* =\frac{5404319552844595}{18014398509481984}.
$$

这些是 `.675` 和 `.3`，并非用近邻十进制有理数替代。令 $x=u-L$。窗口在 $|x|\le S_*$ 为零，在 $S_*<|x|<S_*+b_*$ 使用 $W_r((|x|-S_*)/b_*)$，在外部为一，并按材料周期 $T$ 延拓。

## 2. 可任意提高有限平滑阶的明确多项式

对整数 $r\ge0$ 定义

$$
C_r=\frac{(2r+1)!}{(r!)^2},\qquad
W_r(t)=C_r\int_0^t v^r(1-v)^r\,dv
=C_r\sum_{j=0}^{r}\frac{(-1)^j\binom rj}{r+j+1}\,t^{r+j+1}.
\tag{1}
$$

对 $\int_0^1 v^r(1-v)^r\,dv$ 作 $r$ 次分部积分得到 $r!^2/(2r+1)!$，因而归一化给出 $W_r(0)=0$、$W_r(1)=1$。密度非负且关于 $1/2$ 对称，因此

$$
0\le W_r\le1,\quad W_r'\ge0,\quad
W_r(t)+W_r(1-t)=1,\quad
\int_0^1 W_r(t)\,dt=\frac12.
\tag{2}
$$

两端 $1,\ldots,r$ 阶导数均为零，$W_r^{(r+1)}(0)=C_r r!\ne0$。接两侧常数后的窗口恰有 $C^r$ 正则性。

这也有无大系数相消的 Bernstein 表示。设 $n=2r+1$，则

$$
W_r(t)=\sum_{j=r+1}^{n}\binom nj t^j(1-t)^{n-j}.
\tag{3}
$$

其 Bernstein 系数只有零、一；原始积分 $P_r(t)=\int_0^tW_r(v)\,dv$ 的 degree $n+1$ 系数为

$$
p_j=\frac{\max(0,j-r-1)}{2r+2},
\qquad j=0,\ldots,2r+2.
\tag{4}
$$

对应的 $\int_0^t(1-W_r)$ 系数是 $\min(j,r+1)/(2r+2)$。这些公式给出未来实现的稳定选择；本条没有替换旧浮点求值器。

两个具体备选为 $r=6$ 和 $r=8$。独立代码保存完整精确系数，不以浮点拟合定义它们。

| $r$ | degree | 接常数的正则性 | $\max W_r'$ | 严格二阶导数界 |
|---|---:|---:|---:|---:|
| 4（当前） | 9 | $C^4$ | $315/128$ | $\max|W_4''|<10$ |
| 6 | 13 | $C^6$ | $3003/1024$ | $\max|W_6''|<14$ |
| 8 | 17 | $C^8$ | $109395/32768$ | $\max|W_8''|<18$ |

一般公式为

$$
\max W_r'=\frac{C_r}{4^r},\qquad
\max|W_r''|
=\frac{C_r r}{4^{r-1}}\left(\frac{2r-2}{2r-1}\right)^{r-1}
\frac1{\sqrt{2r-1}}\quad(r>1).
\tag{5}
$$

小证书核的是第二式的精确有理平方，再与表中整数平方比较。材料导数另乘 $b_*^{-1}$、$b_*^{-2}$。提高平滑阶会增加一些低阶导数峰值，不能只看阶数。

## 3. 保护窗、面积及原曲率预算保持；补偿数值通常改变

记材料窗口为 $W$、$\chi=1-W$，并设

$$
J=\int_0^T\chi\,du=2S_*+b_*,\qquad
D=\int_0^T W\,du=T-J,
\qquad
\beta_W=\frac{\int_0^T\chi(\kappa_0-k)\,du}{D}.
\tag{6}
$$

式 (2) 使 $J,D$ 对所有这些窗完全相同，故 R94 支付的 binary64 定义修正不变。真积分曲率仍定义为

$$
\kappa_{\lambda,W}
 =(1-\lambda)\kappa_0+
 \lambda\{k(1-W)+(\kappa_0+\beta_W)W\},
\quad 0\le\lambda\le1.
\tag{7}
$$

它保持总转角 $T$。由于 $\kappa_0\ge k$，有 $\beta_W\ge0$；并且

$$
\beta_W\le\frac{T-kJ}{T-J}.
\tag{8}
$$

因此原 R91/R94 的曲率下界 $1/2$ 与严格上界 $12.3$ 继续适用于这些**真积分核心**，无需假定新窗与旧窗有同一个补偿数值。在 $\lambda=1$ 的保护弧上仍恰有 $\kappa=k$，材料半宽仍为 $S_*$。圆心可以改变；各新场的真实圆心、姿态和完整闭图仍须重新绑定。

特别地，$\beta_{W_r}$ 通常不等于 $\beta_{W_4}$。新窗改变核心，属于新核心设计。即使另行冻结同一个目标 $g$，仍须重新求它的解；不能称作旧场的径向或角谱精化，也不能继承旧场的数值接受记录。

## 4. 已付的精确窗差及补偿差

在 $[0,1/2]$ 上，$W_4-W_r\ge0$；在右半区符号由反射反转。两项符号各由一个精确 Bernstein 盒证实。故

$$
\ell_r:=\int_0^1|W_r-W_4|\,dt
 =2\{P_4(1/2)-P_r(1/2)\}.
\tag{9}
$$

精确结果为

| 备选 | $\ell_r$ | $\|W_r-W_4\|_\infty$ | 同一 $\kappa_0$ 的 $|\beta_{W_r}-\beta_{W_4}|$ |
|---|---:|---:|---:|
| $r=6$ | $75/4096$ | $<1/23$ | $<21/200$ |
| $r=8$ | $3973/131072$ | $<3/40$ | $<7/40$ |

两个严格上界多项式各用了三个 Bernstein 叶，最深二层。所有系数和二分端点均为精确有理数。

补偿差不需要新的核心采样。因为 $\int(W_r-W_4)=0$，可在积分中减去 $(\kappa_{0,\max}+\kappa_{0,\min})/2$，得到

$$
|\beta_{W_r}-\beta_{W_4}|
\le \frac{b_*(\kappa_{0,\max}-\kappa_{0,\min})\ell_r}{D}.
\tag{10}
$$

代码用 $\kappa_{0,\max}-\kappa_{0,\min}=144/17$ 以及已用的 $T>111/53$，以 $D>111/53-(2S_*+b_*)$ 得出表中严格有理界。它不计算或猜测当前真实场的 $\beta$ 值。

## 5. 可连续接入的备用路径及真核心 $C^2$ 控制

若以后确有输入理由，可以使用外部设计参数

$$
W_\eta=(1-\eta)W_4+\eta W_r,\qquad 0\le\eta\le1.
\tag{11}
$$

单调、范围、面积及保护窗全部保持，且对固定 $\kappa_0$，$\beta_\eta=(1-\eta)\beta_4+\eta\beta_r$ 精确成立。中间 $\eta<1$ 仍只保证旧 $C^4$ 阶；更高阶的收益出现在新端点 $\eta=1$。没有宣称原 BVP 的解一定沿此参数继续存在。

令 $h=\eta_b-\eta_a$、$\Delta W=W_r-W_4$、$\dot\beta=\beta_r-\beta_4$。固定 $\lambda$，原曲率公式给出

$$
\kappa_b-\kappa_a
=\lambda h\{\Delta W(\kappa_0-k+\beta_a)+\dot\beta W_b\}.
\tag{12}
$$

原支持曲线的余弦参数化使 $\kappa_0(L+x)=\kappa_0(L-x)$。取真实切向角共同锚 $\Phi_\eta(L)=L$。对 $0\le x\le L$，令

$$
q_b(x)=\frac{\int_0^x W_b(L+v)\,dv}{D/2}\in[0,1],
\quad g_a(v)=\kappa_0(L+v)-k+\beta_a.
$$

由式 (6) 及半区反射，得到完整相位差

$$
\Phi_b(L+x)-\Phi_a(L+x)
=\lambda h\left\{
\int_0^x\Delta W(L+v)g_a(v)\,dv
-q_b(x)\int_0^L\Delta W(L+v)g_a(v)\,dv\right\}.
\tag{13}
$$

核函数在前、后两个子区间分别为 $1-q_b$、$-q_b$，绝对值都不超过一。令

$$
B_J=\frac{111/53-kJ}{111/53-J},\qquad G=9-k+B_J.
$$

于是

$$
\|\Phi_b-\Phi_a\|_\infty
\le\lambda|h|G b_*\ell_r,
\qquad
\|\kappa_b-\kappa_a\|_\infty
\le\lambda|h|\{G\|\Delta W\|_\infty+|\dot\beta|\}.
\tag{14}
$$

独立有理核实得可用的系数

| 备选 | 相位差系数 $c_\Phi$ | 曲率差系数 $c_\kappa$ |
|---|---:|---:|
| $r=6$ | $1/16$ | $3/5$ |
| $r=8$ | $21/200$ | $21/20$ |

这里的表意为差不超过 $\lambda|h|$ 乘该系数；非零步时原有理上界还严格小于表值。

真实单位速曲线满足 $\Gamma'_\eta=i e^{i\Phi_\eta}$、$\Gamma_\eta(u+T)=e^{iT}\Gamma_\eta(u)$，其三重中心固定。因此对每个 $u$ 都有

$$
(e^{iT}-1)\Gamma_\eta(u)=\int_u^{u+T}i e^{i\Phi_\eta(v)}\,dv.
\tag{15}
$$

由 $|e^{iT}-1|=\sqrt3$ 及已用的 $T/\sqrt3<44/35$，得到

$$
\|\Delta\Gamma\|_\infty\le\frac{44}{35}\|\Delta\Phi\|_\infty,
\quad\|\Delta\Gamma'\|_\infty\le\|\Delta\Phi\|_\infty,
\quad\|\Delta\Gamma''\|_\infty
\le\|\Delta\kappa\|_\infty+\frac{123}{10}\|\Delta\Phi\|_\infty.
\tag{16}
$$

例如 $r=6$ 时，位置、一阶、二阶差分别不超过

$$
\lambda|h|\left(\frac{11}{140},\frac1{16},\frac{219}{160}\right).
\tag{17}
$$

这给出一个有完整核心量级控制的备用连续输入，并非用“高阶更好”代替具体改变。它只控制真核心，不是完整前缀/尾 BVP 的存在或闭图证书。

## 6. 确切正则收益及有限角谱的限制

正支持半径下，有限 Fourier 支持函数的真实材料反演是解析的。因此在有限个窗口分片内，所有真核心字段解析；唯一新增非光滑点是窗口接头。

在过渡起点，曲率第 $r+1$ 阶导数的跳量绝对值为

$$
\lambda\,\frac{C_r r!}{b_*^{r+1}}
\{\kappa_0(a)-k+\beta_W\}.
\tag{18}
$$

它在 $\lambda>0$ 时非零，因为括号至少为 $1/34$。接头方向会改变符号，不改变该正则阶结论。故新真曲率为 $C^r$，真积分曲线为 $C^{r+2}$。第 $r+1$ 阶曲率导数及第 $r+3$ 阶曲线导数在全周期上有有界变差。

对 $2\pi$ 周期 Fourier 系数，分布分部积分给出

$$
|\widehat\kappa(m)|
\le\frac{\operatorname{TV}(\kappa^{(r+1)})}{2\pi|m|^{r+2}},
\qquad
|\widehat\Gamma(m)|
\le\frac{\operatorname{TV}(\Gamma^{(r+3)})}{2\pi|m|^{r+4}}.
\tag{19}
$$

相应 $\kappa_{uu}$ 的幂是 $|m|^{-r}$。这是真正消除旧接头低阶跳量的收益：

| 窗 | 真曲率 | 真核心曲线 | $\widehat{\kappa_{uu}}$ 保证幂 | $\widehat\Gamma$ 保证幂 |
|---|---:|---:|---:|---:|
| 当前 $r=4$ | $C^4$ | $C^6$ | $O(|m|^{-4})$ | $O(|m|^{-8})$ |
| $r=6$ | $C^6$ | $C^8$ | $O(|m|^{-6})$ | $O(|m|^{-10})$ |
| $r=8$ | $C^8$ | $C^{10}$ | $O(|m|^{-8})$ | $O(|m|^{-12})$ |

这些阶数没有给出尚未计算的真实变差常数。特别地，首非匹配导数系数相对旧窗增加为 $572$ 或 $583440$；每单位接头 gap 的高频主项比例包含 $572/(b_*^2m^2)$ 或 $583440/(b_*^4m^4)$，而实际 gap 又随 $\beta$ 改变。不能由阶数单独宣称 $M32/M48$ 的真实误差更小，也不能把已有平台归因于该项。

## 7. 若以后启用，必须重新支付的部分

需要新的明确窗口来源和模型合同；不能把新窗伪装成原 r4 run。完整核心位置、参数 jets、补偿、圆心和有限 GL 表达误差必须针对新窗重新绑定。GL12 对 degree 13/17 的裸多项式积分有通常的精确性，并不使含 $\kappa_0$、材料反演或 $e^{i\Phi}$ 的实际积分变成多项式；原有限积分与真实积分误差证书不能因此搬用。

后继若从旧场形成初猜，仍须原完整非线性前缀残差、所有域门、BC/RMS/metric、完整 physical-H、原非线性尾及全部 outer。全闭图的连续 metric/geometry、reach、活动与固定 $g$ 精化也属于新场自己的责任。保护材料窗和真核心曲率预算保留，不等于这些责任已经完成。

## 8. 实际小证书

独立入口 `scripts/resume_20261128/analytic/symmetric_beta_window_exact_certificate.py` 的 SHA256 为 `e6311287b0ef82a6266e4be0fc827fed992bd11b1ccf7dbc10b92cecac4f8d08`。真实工具 `5450d1` 返回 exit 0，耗时 0.03443633200004115 秒、峰值 14464 KiB；全部精确恒等、端点 jets、Bernstein 符号、严格窗差和上述新有理系数核过。

实际输出在 `held10-analytic-work/symmetric-beta-window-exact-20261128-a/report.json`，SHA256 为 `ad8aac32f1d72eb7c52ae8c3a700bfa229e7ca79ba25173aff0cfd852f681012`；原完整输出只留在 scratch；[小运行摘要](../notes/2026-11-28-analytic-symmetric-beta-window-candidate.json)只保源码、参数、运行标识、哈希及标量结果，不入库可再生多项式/Bernstein系数。复现命令为 `python topics/visible-flex-held-10pct/scripts/resume_20261128/analytic/symmetric_beta_window_exact_certificate.py --outdir /scratch/NEW-beta-window-certificate`；输出目录须在仓库外且尚不存在。程序仅读取旧源码确认其 r4 字面身份，不加载物理场、不组 J、不跑 BVP、不更换当前输入。推导期一份 V8 草稿曾在括号语法检查处失败，未执行该草稿的证书；本条实际通过的回执明确属于上述独立 Python 入口。
