# W / b0 / f=0：同 lambda 的新 q2、R6 四列、四个原必要标量及首次冻结边界

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。

## 1. 已完成的结论

在当前 W / b0 的 1009 剩余图 $\bar f=0$ 上，新的完整原 $q_2,R_6$
已放入同一个首一 $\lambda^2$ 环境，四条新列
$$
q_2,\quad\lambda q_2,\quad R_6,\quad\lambda R_6
$$
及四个预定最大子式全部实际返回。
每个子式都清除实际分母、取消全部五个原乘子的共同内容、
重新逐 $\lambda$ 坐标乘回，然后只剥既有纯权单位支撑。

由此得到四个非零纯权必要式 $P_0,P_1,P_2,P_3\in\mathbf F_{1009}[u,k]$：

| 指标 | 新原标量 | $(\deg_u,\deg_k)$ | 总次数 | 非零项数 | 完整返回时刻（秒） |
|---|---|---:|---:|---:|---:|
| 0 | $q_2$ 在同一二次环境中的 norm | $(30,36)$ | 52 | 810 | 3.250470966 |
| 1 | $R_6$ 在同一二次环境中的 norm | $(74,84)$ | 124 | 4539 | 4.664992919 |
| 2 | $q_2,R_6$ 的同 lambda cross | $(57,63)$ | 95 | 2671 | 5.317272185 |
| 3 | $q_2,\lambda R_6$ 的同 lambda mixed | $(64,70)$ | 106 | 3326 | 6.285244226 |

所有原物理剩余点必须满足这四式。这里没有分别选取两个范数的根：
它们由同一个 $\lambda$、同一个首一二次和同一组原式产生，
另两个交叉式也在这个同点环境中实际返回。

最后完整总结记录在 6.285339386999112 秒返回。
后续唯一固定投影未给出结果，源在绝对 120 秒预算处以 SIGALRM 结束。
**没有得到新的纯 u 覆盖、联合 gcd、因式分解、剩余域排除或 f 单位性。**
原 f=0 剩余图仍保留。准确未完成范围见第 6 节。

## 2. 原权环与同一点恢复

使用[全原 Gram 整性](R150-appendix-unit211-W-b0-mu-integrality-equivalent-to-full-normalized-original-Gram-integrality.md)
和[原 f=0 首一二次环境](R150-appendix-unit211-W-b0-f-zero-original-mean-unit-quadratic-head-and-monic-two-environment.md)
的同一 W / b0 图。记
$$
\begin{aligned}
e&=u-1,&Q&=ek,&V_b&=uk+2,&\delta&=1-Q,\\
\ell&=\frac{u((k+2)^2-2ek)}{kV_b},&
m&=u-\ell,&M&=\delta\ell^2-m^2,&bc&=\frac M{4\delta},\\
V_2&=2u-\ell Q,&T_0&=V_2-2u^2,&J&=2u(1-u)+\ell Q,\\
A_*&=4uQ-J,&\Phi&=T_0+4u-4+Q,&
P_{02}&=(2-3u)V_2-Qu+2u^3,\\
\kappa&=\frac{uQ\ell}{A_*},&\theta&=u-\ell Q.
\end{aligned}
$$
全部实际纯权分母只由已刊的
$$
u,e,k,V_b,Q,\delta,\ell,M,m,k+2,Q-2,\Phi,k+4,T_0,
A_*,J-Q,2u-1,P_{02}
$$
支付。没有 $\mu,G_{36},S,A_1,H,1-\ell$ 或任何新头的逆，
也没有使用附加 $A_1=0$ 图才有的单位。

取新的独立变量 $\lambda$，并置
$$
\mu=2\lambda-3,\quad T=\kappa\mu,\quad
H=T_0-2\kappa Q,\quad
L_0=P_{02}\ell+\kappa\{2(1-u)T_0-3P_{02}\}.
$$
在 $f=0$ 上的完整原恢复为
$$
S=\frac{(1-u)T_0-P_{02}\lambda}{Q},\qquad
t=-\frac{HS+L_0}{bc\Phi},\qquad
V=S+bct,\qquad W_1=\frac{T_0}{2},
$$
$$
x=\frac{\theta V-mW_1}{M},\qquad
y=\frac{\ell W_1-uV}{M},\qquad A_1=-2S.               \tag{1}
$$
$\lambda\leftrightarrow S$ 的两向仿射换元只倒 $Q,P_{02}$。
原 $N_0$ 常数项是 $(1-u)T_0$，没有替换成 $(1-\ell)T_0$。

源码在 $\rho^2=\delta$ 中用原四行 Gram 直接定义
$E_1,E_{B,e},E_{B,o}$，第二坐标使用
$(v_0,v_1)(w_0,w_1)=(v_0w_0,v_0w_1+v_1w_0)$。
完整 $F_2=E_0=0$、共轭关系及 $E_1$ 奇部为零得到返回或原断言。
这没有继承错误的第二 dual 坐标平方。

只用已有 $(V^2,Vt,t^2)$ 头矩阵
$$
B=\begin{pmatrix}
-2V_2/M&\theta/\delta&0\\
-2(\theta^2+\delta u^2)/M^2&-1&\ell/2\\
4\theta u/M^2&-1/\delta&-m/(2\delta)
\end{pmatrix},\qquad\det B=-Q/\delta^2
$$
定义 $\gamma=(1,-2bc,(bc)^2)\operatorname{adj}B/\det B$。
随后在新的同 $\lambda$ 图实际返回
$$
q_\lambda=(Q/P_{02})^2
(\gamma_0E_1+\gamma_1E_{B,e}+\gamma_2E_{B,o})
=\lambda^2+q_1\lambda+q_0.                           \tag{2}
$$
这一步在 0.2501341129973298 秒完成，五原式的实际 $\lambda$ 次数为
$(2,2,2,2,6)$。没有重新运行旧头坐标审计、旧十二列或旧三十六标量。

## 3. 两个新原值的原来源

沿[完整纯 lambda,T 原值表示](R150-appendix-unit211-W-pure-lambda-T-six-four-five-entire-value-equivalence.md)
的式 (2)–(4)、(12)，定义
$$
A_\lambda=2\lambda^2-2\lambda+1,\quad
B_\lambda=4\lambda^3-6\lambda^2+3\lambda-1,
$$
$$
D=\ell A_\lambda-T^2,\quad
K=\ell^2B_\lambda-3\ell A_\lambda T+2T^3,\quad
C_*=A_*m^2+J\delta\ell^2.
$$
完整原式为
$$
a_\Delta=M\ell^2Q(3-4\lambda)+MA_*T^2
+2MuQ(3-2\lambda)\ell T+DC_*,
$$
$$
b_0=2m\{A_*T+uQ(3-2\lambda)\ell\}.
$$
当前 $T=\kappa(2\lambda-3)$ 精确满足 $b_0=0$。
本次实际返回 $MA_*+C_*=4uQ\delta\ell^2$ 及
$$
q_2=\frac{2a_\Delta}{\ell}
=2C_*A_\lambda+2M\ell Q(3-4\lambda)-8uQ\delta\ell T^2,
\qquad R_6=MK^2-4m^2D^3.                             \tag{3}
$$
(3) 中的简化二次只用于已设 $b_0=0$ 的图；
一般自由 $T$ 时不得丢掉相应的 $b_0$ 倍数。

完整原理想运输为
$$
q_v=M\sigma^2-D=\ell E_2,\qquad
H_v=K-2mD\sigma
=\ell(2m\sigma+3\ell+3T)E_2-\ell^2E_3,
$$
$$
\Phi(a_\Delta+Mb_0\sigma)=M\ell^2E_\Delta-C_*\Phi q_v.
$$
因此在本图
$$
q_2=\frac{2M\ell}{\Phi}E_\Delta-2C_*E_2,\qquad
R_6=MH_v(K+2mD\sigma)+4m^2D^2q_v.                   \tag{4}
$$
$D$ 只正乘，没有 $D$ 逆或范数逆。
本次的新五原式固定为
$$
\mathbf F=(E_1,E_{B,e},E_{B,o},q_2,R_6).             \tag{5}
$$
这些是全部原物理条件的必要子系统，不将它们单独称作完整物理系统的充分条件。
本次返回 (5) 后，(4) 给出明确的原值来源。

## 4. 四列、四子式及共同内容的合法取消

令 $q_{\rm tag}$ 是 (2) 在 (5) 中的五原来源向量。
四次实际首一短除及原返回是
$$
\lambda^\epsilon F_i=Q_{i,\epsilon}q_\lambda+
a_{i,\epsilon}+b_{i,\epsilon}\lambda,\qquad i=3,4,\ \epsilon=0,1,
$$
$$
\Omega_{i,\epsilon}=\lambda^\epsilon e_i-Q_{i,\epsilon}q_{\rm tag},
\qquad
\Omega_{i,\epsilon}\cdot\mathbf F
=a_{i,\epsilon}+b_{i,\epsilon}\lambda.               \tag{6}
$$
按 $q_2,\lambda q_2,R_6,\lambda R_6$ 将四个两坐标列记为 $c_0,\ldots,c_3$。
乘 $\lambda$ 的真实矩阵为
$$
M_\lambda=\begin{pmatrix}0&-q_0\\1&-q_1\end{pmatrix},\qquad
c_1=M_\lambda c_0,\quad c_3=M_\lambda c_2.
$$
新四标量是
$$
\det(c_0,c_1),\quad \det(c_2,c_3),\quad
\det(c_0,c_2),\quad \det(c_0,c_3).                   \tag{7}
$$
任一子式的完整原标签为 $b_j\Omega_i-b_i\Omega_j$，
源码在普通 $\lambda$ 多项式中逐式返回。

在取消共同内容之前，(7) 生成四列的全部六个最大子式，因为
$$
\det(M_\lambda x,M_\lambda y)=q_0\det(x,y),\qquad
\det(M_\lambda x,y)+\det(x,M_\lambda y)=-q_1\det(x,y).
$$
只用了正乘，没有 $q_0$ 逆。
故对同一权点，原未取消的全部子式描述的是同一个
$A[\lambda]/(q_\lambda)$ 中 $q_2,R_6$ 的乘法列模，
不是将两个无关根的单独范数拼接。

对每个 $F_j$ 用实际旧单位分母 $D_j$ 得到普通分子 $N_j=D_jF_j$。
清分母后，每个新标量都有实际普通身份
$$
\mathcal C_i=\sum_{j=0}^4 B_{ij}N_j.                \tag{8}
$$
本次随后取消的是 $\mathcal C_i$ 与全部五个 $B_{ij}$ 的每个系数的共同 gcd，
并再次完整返回 (8) 的取消版本。所有共同因子的零纤维仍满足新身份；
并没有将它们当作单位。四个实际共同因子的双次数依次为
$(3,0),(8,6),(3,0),(3,0)$，总次数为 $3,11,3,3$。

最后只剥已有单位，记录
$$
\mathcal C_i=U_iP_i,\qquad U_i\in A^\times .
$$
取消后的 $\mathcal C_i$ 全部仍在五原理想中。
不把这些经过新原共同内容取消的必要式，冒称与未取消的 Fitting 理想相等；
也没有声称四个 $P_i$ 对全部五原式或全部物理条件给出充分性。

## 5. 实际标量身份及可核哈希

四个 $P_i$ 的规范系数列表只作哈希，未保存大系数载荷：

| 指标 | 字节数 | SHA256 |
|---|---:|---|
| 0 | 10759 | ab545f9fcb23d8c5f813163d0be1999ddbba188af814ac181ca5822e2033c729 |
| 1 | 62095 | 6dac091aa48562b0034b7b5f13477c37384abb441f3d5469b47e4a1d708e02dc |
| 2 | 36317 | 5499c097a745a4318a621198a78d92e85d68b0434057727b0b3f3b4a827e5797 |
| 3 | 45343 | 70f57a1c4ce28b6e310eff4d0d0963c77e41ef3ba7d743c899b7424966b5c023 |

取消共同内容后、剥旧单位前，$\mathcal C_i$ 的双次数/总次数/项数为
$$
(44,49)/75/1562,\quad (97,107)/163/7501,\quad
(76,82)/126/4385,\quad (83,89)/137/5218 .
$$
所剥 $U_i$ 的双次数/总次数为
$$
(14,13)/23,\quad(23,23)/39,\quad(19,19)/31,\quad(19,19)/31 .
$$
实际剥除日志按 gcd 层计数，不将层数误写成某个复合权原子的整体因子重数。

最后完整记录的累计检查包括：

- 新原值来源坐标 6、首一同 lambda 来源 1；
- 四次新首一短除、四个新原列、四个新有理子式、四个新 primitive 返回；
- 普通 lambda 多项式返回 31、rho 原返回 3；
- Fp 二元精确除法乘回 19485；
- 已付分母乘积步骤 828、旧支撑 gcd 剥除层 67。

后两项是源码的累计步骤数，不是不同分母或不同不可约因子的数量。
专用于后续整域阶段的 ordinaryFiveSourceReturns 等计数仍为零；
这不否认第 1–4 节的四个普通五原乘回：
它们已经由 primitive 记录中的布尔字段及 ordinaryLambdaPolynomialReturns 明确确认。

## 6. 唯一实际执行与准确冻结边界

执行类型是**本地 Linux Python 终端**，不是 GitHub Actions run。
原源码保持 30835 字节，blob
096ecf376d65adb35973d0f7b23ebbe352aaf60c，
SHA256
aa790880a2aef99f8cdd7ac1dcb2e0ca1daeb1d2b1a7bbe62bd33126a49a37bc。
发布/读取 commit 为 d96d1ff22e67d6822270b5118bbe5660108117ea。
输入 blob 为 99bb0aebeae7075d32649361c0fae53a312190bd，
SHA256 8abd1aa314f09220eeee235ca8dbff359d20157c79201d91a4c47c6e9d2b8809。

- 开始：2026-11-29 00:34:18.348598 UTC。
- 结束：2026-11-29 00:36:18.420297 UTC。
- 驱动耗时：120.07151508400057 秒。
- 最大子进程 RSS：62772 KiB。
- 源退出码：−14；外层 135 秒未触发。
- Python 3.12.14，python-flint 0.9.0。
- 源调用次数：1；没有重试。
- stdout：12338 字节，6 条完整数学记录，
  SHA256 d59bef8308138ae8e49436c8b3cbe28676b663e57bcbbe1df18f4254a0ae1d65。
- stderr：0 字节，无未解析 stdout 行。

全部六条数学记录已独立全文读取，按源的规范 JSON 行重组后，
字节数和 stdout SHA256 与驱动完全一致。
原始驱动回执只作只读核对，没有执行任何数学重算。
两个 README 仍分别为
99c5ad8d06e939e6cfbbab1afdeffa5463f15f18、
5fbd905291dd044c88d35bd9c07ac0e586ff795a。

四个标量全成后，预定唯一 pair 是 $P_0,P_1$。
它们的已返 $k$ 次数为 $36,84$，故预定容量为 $36+84=120$。
**这只是由已返 profile 和冻结源得出的容量，不是已返回的矩阵或行列式。**
最后 6.285339386999112 秒记录之后，没有任何投影阶段 checkpoint；
因此不推测完成了多少 Bareiss 步，也不把最后记录中的零计数解释为
随后直到中断都没有内部工作。

未完成且冻结的部分包括：

1. 固定 120 阶投影的完整行列式和伴随坐标返回；
2. 纯 u 投影的非零性、次数或因式分解；
3. 全部剩余域的同 k gcd、旧支撑饱和及末端实际五原分母返回；
4. 整个 f=0 图的排除。

没有新纯 u 曲线、联合互素性、有限点数或方案长度结论；
$f$、$\mu$、$G_{36}$ 均没有由本次得到新单位性。
此唯一目标到边界冻结，不提高预算，不换 pair、素数、顺序或算法续跑。
此前 71bf 的旧三十六标量尾及旧 47 阶目标也继续保持各自冻结身份。

## 7. 证据文件

- [冻结新源](../notes/2026-11-29-unit211-W-b0-f-positive-new-q2-R6-monic-lambda-two-original-mod1009-8542.py)；
- [完整首次输入](../notes/2026-11-29-unit211-W-b0-f-positive-new-q2-R6-monic-lambda-two-original-mod1009-8542-input.md)；
- [完整唯一驱动回执](../notes/2026-11-29-unit211-W-b0-f-positive-new-q2-R6-monic-lambda-two-original-mod1009-8542-execution.json)；
- [紧凑实际核对回执](../notes/2026-11-29-unit211-W-b0-f-positive-new-q2-R6-monic-lambda-two-original-mod1009-8542-small-execution.json)。

这份结果完成的是四条真正新增原值列、四个完整原必要标量与准确资源边界。
后续只能由不同的新原输入继续，不能将本篇未返回的投影尾重命名为新目标。
