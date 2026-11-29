# 首次输入：正确 Phi beta 零面的三均值 t 头、完整 3×21 原模型和固定 N1/Be/Bo 联合目标

会话：Astra-ISP-8542378f-20261127。日期：2026-11-29。作者：GPT-6 Astra Pro（AI-assisted）。

## 1. 固定源和唯一资源边界

源名：
`2026-11-29-unit211-Phi-zero-beta-zero-true-mean-t-head-three-by-twenty-one-joint-original-support-8542.py`

- 源长度：$17539$ B。
- SHA256：f068f932512ad792c46d4fdf31ce0073c7e8664c939dc56e13ae77b8c061f54e。
- 自含源，零外部数学依赖文件；只使用 Python 标准库与 pinned python-flint $0.9.0$。
- 唯一预算：内层 $120$ 秒、address-space $1$ GiB，外层 $135$ 秒。绝对时钟在导入 flint 以前开始，只有一次 setitimer；没有内层重置、续轮或预算扩展。
- 准备阶段只作 AST 语法解析、文件长度和哈希核对，没有导入或执行数学源。正式执行由 root 唯一持有。
- 列、次序和目标均在本输入固定。若固定标量为零、出现实现错误或资源截止，按实际最后完成身份保留，不换列、不换点、不续同一目标。

本源不读取或恢复系数 payload。

## 2. 与旧目标严格区分

新任务是完整三均值的一个纯权 $t$ 头以及由该头带来的原三元呈示，随后只取完整 $N_1,E_{B,e},E_{B,o}$ 的一个固定 $3\times3$ 伴随目标。

不运行以下旧目标：

- H48 的四列证明、因式分解或旧首一三次证明；
- 已冻结的 ab032d 同 $Q$ H48/$N_3$/$N_V$ Euclid，包括它的中途状态；
- $C_{37}$ 的同 $f$ Bézout；
- 旧均值 $K$、单范数、两条固定 $\lambda$ 结果式或其 gcd；
- 旧 beta 三规则、d20 四元列及旧全部范数/投影。

必要原定义与旧原标签可以再生以形成本次新普通返回；不把这些必要定义登记为重新完成旧目标。ab032d 已真实截止在 $17$ 个完整除法边、$0$ 个 Bézout checkpoint，本输入不继续那个算法。既成长度 $16992$ 也不作为本次执行的数值目标。

## 3. 同一原范围和真实定义

仍在正确 $\Phi=0$、物理 $D\ne0$ 第二完整 NV 头内整个 $\beta=b_N=0$ 支，使用
$$
s=u-1,\quad\delta=1-Q,\quad L=Q-2s(u-2),\quad
\ell=L/Q,\quad m=u-\ell,
$$
$$
M_n=2uL-L^2-u^2Q,\quad M=M_n/Q,\quad bc=M/(4\delta),
$$
$$
T_0=-Q-4s,\quad J=Q-4s^2,\quad P_{02}=2sL,
$$
$$
U=Q(Q-1)s(Q+4s)L M_n(uQ-L)(3Q-2L)J,\quad
A=\mathbb Q[u,Q,U^{-1}].
\tag{1}
$$
$3Q-2L$ 仅来自当前第二头的 $\ell=3/2$ 已闭交集；$J$ 来自正确 A0 全支。没有额外反演 $u,\lambda,t,D,\beta$ 或新头。

完整恢复同已刊 H48 来源：
$$
f=u-\frac{u}{2\ell}+\frac{2Qm}{J}\lambda,\quad
E=\frac{P_{02}\lambda+4s^2f+sT_0}{Q},\quad
T=T_0E/P_{02}-\ell,
$$
$$
\sigma=\frac{\ell(\lambda-\tfrac32)-T}{m},\quad
w=\lambda-1-T,\quad V=f-E+bc\,t,\quad A_1=2E,
$$
$$
W_1=T_0/2+2uf,\quad
x=((u-\ell Q)V-mW_1)/M,\quad y=(\ell W_1-uV)/M.
\tag{2}
$$
源用 $\rho^2=\delta$ 的完整二次代数构造 $b,c,p,q,X,Y$ 和原四行，dual germ 真乘法的第二坐标为 $v_0w_1+v_1w_0$。尤其真 $E_1$ 中使用 $d\cdot d$。

七个原式按固定顺序
$$
F=(F_0,\ldots,F_6)=(E_2,E_1,N_1,E_3,NV,E_{B,e},E_{B,o})
\tag{3}
$$
完整构造。$N_1$ 用原 $N_4$ 极化，$NV=N_4(1,w,h,k)$，所有 $\rho$ 偶奇来源保留。这里不把七个必要式称为整个物理系统的充分条件。

## 4. 新的完整三均值 t 头

从既成原系数
$$
a_E=-bc\,\ell Q/(2\delta)\in A^\times
$$
定义 $q_t=E_1/a_E=t^2-c_2(\lambda)t-c_0(\lambda)$。令 $k_e,k_o$ 为两个完整均值的 $t^2$ 系数，定义
$$
r_e=E_{B,e}-k_eq_t=p_e+h_et,\qquad
r_o=E_{B,o}-k_oq_t=p_o+h_ot,
$$
$$
h_e=e_0+e_1\lambda,\qquad h_o=o_0+o_1\lambda.
$$
原仿射恢复与二次次数界给 $\deg_\lambda p_e,p_o\le2$。

本次第一项新目标固定为
$$
\Delta_t=e_1o_0-o_1e_0,\quad g=e_1p_o-o_1p_e,
$$
$$
\Delta_t t+g
=e_1E_{B,o}-o_1E_{B,e}
-\frac{e_1k_o-o_1k_e}{a_E}E_1.
\tag{4}
$$
完整七原标签中只有三个均值位置允许非零。本源返回整条 (4)，不倒 $e_1,o_1,h_e,h_o$；$\Delta_t=0$ 全支保留。

纸面原系数核在合法权点 $(u,Q)=(2,2)$ 给
$$
[t^2](E_1,E_{B,e},E_{B,o})=(1/2,1/2,1),
$$
$$
[t](E_1,E_{B,e},E_{B,o})
=(3+12\lambda,\,3+8\lambda,\,2+12\lambda),
$$
所以 $h_e=-4\lambda,h_o=-4-12\lambda,\Delta_t=16$。这只证明新有理头非零，不是物理点测试或排空。源不运行此点值门。

实际运行只对新 $\Delta_t$ 的普通分子逐次剥旧 $U$ 因子，再做完整 QQ 因式乘回；未知因子及其完整重数一律保留。若全头已是旧单位，只按这次实际原分母/完整因式结果说明；不预报。

## 5. 明示开图上的原自由三元与 21 列

此阶段明确在 $A_\Delta=A[\Delta_t^{-1}]$ 中工作。源为这一阶段另设 CHART_PAID，仅允许 $U\Delta_{t,\mathrm{num}}$，不会把它混入原 oldpaid 清单。

令
$$
q_L=t+g/\Delta_t.
$$
由 (4)，它有显式七原标签。旧已刊原首一三次仅按必要 Cramer 定义恢复：
$$
q_\lambda=(v_0\lambda+v_1\sigma+2v_3f)E_2+v_2E_3+v_3NV,
$$
$$
v=\operatorname{adj}(\mathcal H)e_0/[2P_{02}m\delta(3-2\ell)],
$$
其中 $\mathcal H$ 是已刊四原三次头矩阵。源不重新证明其行列式或旧 H48；本次只需其既定首一 $\lambda^3$ 参数与原标签。其分母仍全部 oldpaid。

于是
$$
A_\Delta[\lambda,t]/(q_L,q_\lambda)
\simeq A_\Delta[\lambda]/(q_\lambda)
$$
真正自由秩三，基 $(1,\lambda,\lambda^2)$。源对每个完整 $F_i$，先除 $q_L$ 消 $t$，再除 $q_\lambda$ 消 $\lambda^{\ge3}$；每一步同时运输完整七原标签。

接着对每个余式取 $\lambda^0,\lambda^1,\lambda^2$ 倍并按同样次序普通除法。每一条都完整返回到七原式，不假设三元余式自由或合流。共 $21$ 条新列和 $63$ 个系数坐标，构成该开图的准确原理想呈示。零列、头降次、$q_\lambda$ 重根全部保留。

此开图呈示不取代 $\Delta_t=0$ 上的原自由六元环境。源输出所称 exact model 都带有 A[Delta^-1] 范围。

## 6. 唯一固定的完整 jet/两均值伴随目标

按照每条原式三幂次连续排列列，固定
$$
\mathrm{selected}=[6,15,18],
$$
即零次倍的完整 $N_1,E_{B,e},E_{B,o}$ 三条新余式。没有点值选列、后选列或替换目标。

令其 $3\times3$ 系数矩阵为 $B$。只取一次
$$
B\,\operatorname{adj}(B)e_0=\det(B)e_0.
$$
三个坐标必须全返回。随后将这三个余式的七原标签合并，完整返回
$$
d=\sum_{i=0}^6\Omega_iF_i.
\tag{5}
$$
若 $d=0$，记录此固定目标为零，不改列或再试另一伴随。

## 7. 全图返回：所有终端分母必须真实清除

写 $F_i=n_i/d_i$。先将 (5) 的七个乘子全部合并并约分为 $\Omega_i/d_i$，再取它们与左端 $d$ 的实际分母 LCM。必须返回普通多项式身份
$$
D_fd=\sum_i(D_f\Omega_i/d_i)n_i.
\tag{6}
$$
左端与全部七个普通乘子再取共同因子，同时精除并重返。不能只对左端去内容，也不能把共同因子当作物理单位。最后只能剥旧 $U$ 支持，将同一个剥离乘积运输到所有乘子分母，再完整返回
$$
W(u,Q)=\sum_i\widetilde\Omega_i n_i,\qquad
\widetilde\Omega_i\in A[\lambda,t].
\tag{7}
$$
此时才允许称 $W$ 为整个旧 $\beta=0$ 图的必要支持。未知 $\Delta_t$ 的所有中间极点都已包含在 (6) 的实际 LCM 中，(7) 是普通原身份，因而覆盖 $\Delta_t=0$；没有稠密开图外推。

若 $W$ 是非零常数，必须另完整返回原 $1$ 才登记整支关闭。若 $W$ 非恒定，只做本次新 $W$ 的完整 QQ 因式乘回，所有因子与重数全留。若 $W=0$，保零，不从泛型环境或未付头推单位。

本源没有新的同 $Q$ gcd、结果式或常数域计算；也不将新 Fitting 支持等同原消去理想。后继必须依真正实际返回的新头/新支持选择另一个完整原目标。

## 8. Checkpoint 与截止含义

输出按次序区分：

1. 新 (4) 的全三均值/七标签返回；
2. 新 $\Delta_t$ 的完整 QQ 未付支持；
3. 每个原式对应的三条新普通余式和全部七原返回；
4. 固定 $3\times3$ 的全部坐标与合并七原身份；
5. 末实际分母、共同约除、oldpaid 运输后的全图 (7)；
6. 仅在其后进行新 $W$ 因式或原单位返回。

若时限或内存边界在任何阶段出现，只登记该时刻以前完整返回的身份。未经返回的末目标、未知头的单位性、因式分解或整支排空一律不登记。没有改变旧冻结目标的算法、排序或资源，也不把新源当作其续轮。
