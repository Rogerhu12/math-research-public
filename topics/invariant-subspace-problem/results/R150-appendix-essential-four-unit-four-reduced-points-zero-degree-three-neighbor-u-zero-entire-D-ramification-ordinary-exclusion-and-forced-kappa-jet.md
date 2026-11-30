# R150：整个真实 D 分歧面的原普通排除，以及剩余整图的 κjet 条件

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。  
本篇登记 4078 的唯一实际 FIRST 完成结果，并把已返回证书接回同一个原临界理想；不重新执行任何数学程序。

## 1. 结论及准确范围

令 I 为原 rank H4、四个约化单位活动点 A/B/C/D、孤立零点 w、恰三邻、活动 K4、u=0、w 真实投影分歧图上的**全部原**临界理想。真实固定 K、全部原尺度、P/H 的所有系数及活动 mean 均保留。此处 I 尚未加入 D 的分歧条件，也未加入 κjet=0。

在这个命名图中，写真实高次两行 p、q，并定义
\[
R_A=p_Cq_A-p_Aq_C,\qquad R_B=p_Cq_B-p_Bq_C,
\]
\[
\Delta_A=p_A-p_C,\quad\Delta_B=p_B-p_C,\quad
x=q_A-q_C,\quad y=q_B-q_C,\qquad
\mathscr D=\Delta_Bx-\Delta_Ay.
\]

本篇完成以下**普通理想**结论：
\[
\boxed{(I,R_A,R_B)=(1),\qquad (I,\mathscr D)=(1).} \tag{1}
\]
继已刊完整原乘积来源，得到
\[
\boxed{\kappa_{\rm jet}\in I.} \tag{2}
\]

因此真正 D 投影一阶分歧的整个面被排除，且整个剩余命名图满足 κjet=0。全部幂零厚度包含在 (1)–(2) 中，不是先删支集再处理交点。

**没有证明**剩余 κjet 图为空，也没有排除其它支撑分型、非 w 分歧图、整个 rank H4、整个 R150 或普通复 Hilbert 不变子空间问题。4074 的三边恢复因此可以用于整个此处剩余图，但其中未完成的原相容条件继续保留。

## 2. 不可变代码、输入与实际一次执行

完整原两行的纯来源是：

- [4069：整 E8 上的真 D 分歧两二次与自由16环境](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-entire-D-ramification-fixed-K-two-quadratics-and-sixteen-dimensional-original-model.md)，blob f0216de0e3937f5cfdddf085c48a637a02054cf3；
- [4067：真 P14/H9、完整乘积及 D 分歧普通理想](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-P14-H9-unit-normal-head-and-D-cusp-original-model.md)，blob 6facc853c51258e17b8316bf981cec938e7bc54f；
- [4078 完整首次输入](../notes/r150-unit4-u0-entire-D-ramification-full16-target-one-first-input.md)及[实际源码](../notes/r150-unit4-u0-entire-D-ramification-full16-target-one-first.py)。

唯一登记提交 f42295adfb5164df58fbc8370a2a7f85bc11ed90；helper pin 520184df82460f1417a1521757ce9df3a70e18a7。

| 项目 | 不可变身份 |
| --- | --- |
| source blob | 84b407b7f48cdd0ae040a7b2fb471ab1a76821ed |
| source bytes / lines | 50769 / 1178 |
| source SHA256 | e011cd3a4e1b17ad50768db7f0a8c108bf418822e2c7d311f6d8b67820d16b06 |
| input blob | 10d4615dbedafb5ff361d0b06c8bc70856eceeb7 |
| input bytes / lines | 25372 / 756 |
| input SHA256 | 7f80e37290fde43e7cdabbd3ea87acbfb5d7a81afb71e40cbb780709f87295f3 |
| invocation | ISP-8542-20261130-entire-D-full16-literal-one-4078-first |
| run / job / attempt | 46456526283 / 141980942986 / 1 |

[实际 Actions run](https://github.com/Rogerhu12/math-research-public/actions/runs/46456526283)使用 Python 3.12.14、python-flint 0.9.0。固定预算为内部120秒、地址空间1 GiB、外部135秒；定义、导入、所有数学与输出包含于同一次预算。编写及静审阶段的数学/import/AST/pilot 次数均为0。

开始 2026-11-30T15:59:11.591501+00:00，结束 15:59:21.177185+00:00。总墙钟 **9.585545571000011秒**，returncode **0**，峰值 RSS **49064 KiB**，stderr 0字节。stdout 5965字节，共 **12条完整数学记录**，SHA256：
\[
\texttt{8cad375d3368ba210d2e00b4cf1931f2f34d22a548afb7a3a27c214121355928}.
\]

本次无数学重启或第二目标。最终明确返回 resourceTail=false。机器外层回执的 unreturnedWorkFrozen=true 是恒定的“任何未返尾不得重启”政策字段；此处不表示有尚未完成的登记阶段。

## 3. 规则读取与完整返回次序

登记前实际 git pull --rebase main 于 15:58:59.875151 完成，读过提交 aadcd64135bb469b96a7c4f8917850d7cd5fbb95；登记于 15:59:03.534271 推入 main。数学前再次实际 pull 于 15:59:11.264151 完成，读过提交 f42295adfb5164df58fbc8370a2a7f85bc11ed90。

两次根 README blob 都为 99c5ad8d06e939e6cfbbab1afdeffa5463f15f18，课题 README blob 都为 5fbd905291dd044c88d35bd9c07ac0e586ff795a；均未变化。不是将只读 API 冒称 git pull。

关键数学 checkpoint（秒数为源码同一总时钟）：

| 完成事项 | 秒数 |
| --- | ---: |
| 完整固定 K 与真 Q1/Q2 原行 | 0.16590534199997364 |
| 整 E8、10条旧付款、真首一自由16 | 4.123166040000001 |
| 全16列及完整普通商 | 6.356536043999995 |
| 唯一字面1成员、实际QQ秩16 | 6.421930943000007 |
| QQ[s,ω]中普通1全系数回乘 | 9.456147532999978 |
| 全原11标签、rho/三根/尺度/矩/u普通回返 | 9.516439423000008 |
| FINAL：命名整 D 分歧面排除 | 9.517148323000015 |

另外四条列前缀记录分别完整返回4、8、12、16列；它们没有更换目标或提前丢列。完整十二条及所有 hash 保存在[实际 metadata](../notes/2026-11-30-entire-D-full16-FIRST-metadata-8542.json)。

## 4. 完整有限代数中的字面 1

整个必要基代数为
\[
K_8=\mathbb Q[s]/(E/5),\quad
E=5s^8+50s^7+153s^6-936s^5-2888s^4
+15936s^3-3392s^2-25472s+9600.
\]
其两个真来源 Q1、Q2 是同一个固定六阶 K 经真实位置帧得到的普通式，不是任意二次或拟合矩阵。原记号为
\[
A=\bar K_{11},\ B=\bar K_{04},\ C=\bar K_{44},\
T=\bar K_{14},\ H=T-\omega B,\ M=AT-Bb_2,
\]
\[
Q_1=HM-CA^2,
\]
\[
Q_2=AH(\bar K_{35}\bar K_{24}-\bar K_{25}\bar K_{34})
-CA\bar K_{35}b_2+
(CA\bar K_{25}-BH\bar K_{35})b_3+BH^2\bar K_{25}.
\]

实际 rho 清分母返回
\[
N_1=D_0^{18}Q_1(s,L_0/D_0,\omega),\qquad
N_2=D_0^{21}Q_2(s,L_0/D_0,\omega).
\]
这里真实 D0 是四次、5项多项式；N1 的(s,ω)双次数为(90,2)、237项，N2 为(108,2)、279项。全部分母幂及有限 rho 差商被保存，没有以规范代表代替原 NUM/DEN。

全 K8 的旧单位证书给 α 及完整 E 商，使
\[
q_\omega=\alpha N_1+EV_1
\]
对 ω 字面首一二次；另有实际
\[
D_0^{21}\beta+E\beta_E=1.
\]
固定基
\[
1,s,\ldots,s^7,\omega,s\omega,\ldots,s^7\omega
\]
的全部16个真 Q2 乘法列，均以 \(\beta N_2\) 构造，同时记录 qω 与 E 的两条普通除法商。

实际16×16矩阵的256个元素均非零，完整矩阵 hash 为
\[
\texttt{dc6b6f89b6fc03f7d903e2faf82f300896c08a56a613da547a9086769a97cc93}.
\]
一次固定 QQ Gaussian 返回秩16和字面目标e0的解；所有枢轴只为非零有理数。完整行变换、逆变换、全部原列和目标逐项乘回。

若 \(V_Q\) 是返回的16坐标解，\(W_1,W_E\) 是相同线性组合的两条普通商，则实际检查
\[
V_Q\beta N_2-1=W_1q_\omega+EW_E.
\]
从而
\[
\boxed{1=\mu_1N_1+\mu_2N_2+\mu_EE,\quad
\mu_1=-W_1\alpha,\ \mu_2=V_Q\beta,\
\mu_E=-W_E-W_1V_1.} \tag{3}
\]
这是**实际全系数**普通返回，不是仅凭满秩外推。三个乘子的(s,ω)次数/项数分别为(136,1)/235、(14,1)/30、(218,3)/821；其逐一 hash 保完整 metadata。没有选择 E 的因子、ω 的根或任何幅度支持。

## 5. 从字面 1 回到原 11 个标签

用原 \(U=Q_T(s,\rho),V=Q(s,\rho),W_0=b_0+3a_0\rho\)，保已有完整身份
\[
R_\rho=D_0\rho-L_0=W_0U-9a_0V,\qquad
s^2E=C_UU+C_VV.
\]
每一实际 Qi 的 rho 桥是
\[
D_0^{d_i}Q_i-N_i=R_\rho T_i.
\]
设 \(T_*=\mu_1T_1+\mu_2T_2\)，则 (3) 先精确成为
\[
1=\mu_1D_0^{18}Q_1+\mu_2D_0^{21}Q_2+\mu_EE-R_\rho T_*.
\]
乘 \(s^2(\rho-s)^3\)，用原
\[
\epsilon_0=(\rho-s)^2V,\qquad
\epsilon_D=(\rho-s)^3U-(3+\omega)\epsilon_0,
\]
即得已实际组成的普通身份
\[
(\rho-s)^3s^2=u_1Q_1+u_2Q_2+e_D\epsilon_D+e_0\epsilon_0. \tag{4}
\]
其全部正幂乘子在输入(I15)与代码中明确，没有删掉 E 或 rho 的费用。

再用真实 Z2/Z3/Z4 身份乘 A，并对同三个实际根 \(t_A,t_B,t_C\) 用完整三阶 Lagrange。正乘因子为
\[
Z_{\rm root}=(t_At_Bt_C)^3
\bigl((t_A-t_B)(t_A-t_C)(t_B-t_C)\bigr)^2.
\]
所有九条 cofactor 身份及 \(t_i^2,t_i^3\) 的正多项式商均已返回，C 根未删除。代入
\[
F_a(t_i)=\frac{\kappa_i}{v_ip_C}R_i,\quad
a=q_C/p_C,\quad R_C=0
\]
（最后一式是字面定义）后，得到真实位置目标
\[
W_{\rm pos}=A p_Cv_Av_Bv_C Z_{\rm root}(\rho-s)^3s^2
\]
向 \(R_A,R_B,F_\omega(t_A),F_\omega(t_B),F_\omega(t_C),
\epsilon_0,\epsilon_D\) 的普通返回。

这里必须继续回原物理低 jet。最终源码确实保留了：

- 同一实际三点基 \((1,v,v^2-v)\) 的九条正 cofactor、实际内部度数和 D 列的定义；
- 全部 \(u,r_2,r_3\) 误差，而不先施加矩商；
- 完整原 N 的共同、三角和 e 方向，实际 \(M_\lambda,M_e\) 及原 H0 费用；
- 原 P/N 一 jet 的完整 \(C_P,C_N\)，按固定次序分解为 u、r2、r3 的普通有限乘子；
- 旧 \(4Q_{\lambda,1}\) 项与它的完整 H0 补偿，两者字面抵消而非先丢掉其中一个；
- \(r_2=E_w/(4m^2)\)、\(r_3=\mathcal C_w/(4m^3)+3E_w/(8m^2)\)，以及 \(\mathcal C_w=P_0\) 的实际重复来源。

准确使用的是
\[
F_{P,1}=-6z\zeta_1+C_P,\qquad
F_{Nj}=2\mathcal N_{01}x_1+2h_*y_1+2zU_{12}\zeta_1+C_N.
\]
原 Fω 的系数因而乘 \(F_{P,1}-C_P\) 和 \(F_{Nj}-C_N\)，两项负号均保留。所有显式尺度 Laurent 幂已由
\[
D_{\rm phys}=6znh_*m^3R\,
\gamma_w\gamma_D'\gamma_A'\gamma_B'\gamma_C'
\]
正乘为非负。实际 Cramer 坐标中的旧邻值差逆属于原已付局部化，其 cofactor 与定义误差也完整保留；不将它们冒称自由参数或常数范数。

最终返回的是
\[
\boxed{
\mathscr W:=D_{\rm phys}W_{\rm pos}
=c_A R_A+c_B R_B+E_*,\qquad E_*\in I,} \tag{5}
\]
其中 E* 的实际原标签恰为
\[
K(w,u_D),\ x_1,\ P_0,\ P_1,\ H_0,\ H_1,\ E_w,\ \mathcal C_w,\ u.
\]
和 RA、RB 合计十一标签。这里低次 P1 与下一节的最高相邻系数 \(\mathsf P_1=DP(p)[q]\) 是不同的既有原系数；两者都来自完整原 P，多项式输入保留了各自位置。

(5) 的完整有限 DAG 返回 **817个表达节点、26个实际多项式叶、14条证明规则**；最终规则13，目标节点812。表达 hash 为
\[
\texttt{0e03c9547dcdb7ee3b3db9729a688f7a206534e3f8c33eb64dc959c70258b2b4},
\]
证明 hash 为
\[
\texttt{2f5d5e0e05ce2909a5b6dfd5d74f1d554cd02c60dc8acb1fb7831bc6dbc9277a}.
\]
这里实际叶在运行内完整保存；仓库保冻结代码、输入、完整小回执和 hash，没有以只有名称的节点代替运算，也不提交可再生的巨大系数表。

目标 \(\mathscr W\) 的每个因子均已有真原付款。特别 A 使用整个旧 E8 的实际分子证书及完整 rho 差：
\[
1=D_0^{d_A}A A_{\rm inv}+E E_A-R_\rho T_A A_{\rm inv}.
\]
E 与 Rρ 再按 (4) 的原 U/V 来源返回；这不把 A 的规范值当未取商单位。其余 \(p_C,v_i,t_i\)、位置差、z/n/h*/m/R 和实际尺度均由当前命名图已付。没有反演幅度 a 或任一未知 norm。故 \(\mathscr W\) 在 \(\mathscr R/I\) 中有普通单位证书，(5) 给出 (1) 的第一式。

## 6. 支付 D 的整个原逆元

现在回到尚未添加 RA、RB 的同一个 I。令
\[
\Pi=P(p),\quad \mathsf P_1=DP(p)[q],\quad
g_i=DP(p)[e_i],\quad G=g_A+g_B+g_C=-\frac32dJ_p.
\]
G 是已付旧单位，来源是整个当前图的 d 与 Jp；不依赖 κjet 或 D 的取逆。

4067 的实际未取商身份为
\[
G R_A=3x\Pi-\Delta_A\mathsf P_1-g_B\mathscr D,\qquad
G R_B=3y\Pi-\Delta_B\mathsf P_1+g_A\mathscr D. \tag{6}
\]
把它们代入 **本次实际** (5)，定义
\[
v_D=\frac{-c_Ag_B+c_Bg_A}{G},
\]
\[
E_D^*=E_*+
\frac{3(c_Ax+c_By)\Pi-(c_A\Delta_A+c_B\Delta_B)\mathsf P_1}{G}.
\]
则有字面
\[
\boxed{\mathscr W=v_D\mathscr D+E_D^*,\qquad E_D^*\in I.} \tag{7}
\]
这里两项最高原来源不是新添偏导：
\[
\Pi=\lambda^{-3}(\widehat F_{P,15}-\epsilon_0^3),\qquad
\mathsf P_1=\lambda^{-3}
(\widehat F_{P,14}-3\epsilon_0^2r_4).
\]
真实 \(\epsilon_0\) 由
\(U_D^{\rm phys}=\lambda\gamma_w^2\delta\epsilon_0\)
返回，故全部费用仍在 I 中。

取已有目标付款
\[
1-i_W\mathscr W=e_W,\qquad e_W\in I.
\]
于是
\[
\boxed{
i_D=i_Wv_D,\qquad
1-i_D\mathscr D=e_W+i_WE_D^*\in I.} \tag{8}
\]
这是 D 的实际普通逆元来源，没有先假定 D 为单位，也没有只证明其没有 reduced 零点。

## 7. 整个剩余图必须满足 κjet=0

保 4067 的同一真实定义
\[
\ell_i=Gh_i-Hg_i,\quad
\kappa_{\rm jet}=U_B\ell_A-U_A\ell_B,\quad
B_\Delta=U_A\Delta_A+U_B\Delta_B=1-\Pi/T_c.
\]
其中 \(h_i=DN_M(p)[e_i]\)、\(H=\sum_{i=A,B,C}h_i\)，
\(U_A,U_B\) 来自完整有限多项式差商，\(T_c=-dnR p_C^3/2\) 是旧单位。两个单差从未取逆。

其原普通乘积是
\[
\kappa_{\rm jet}\mathscr D
=B_\Delta(G\mathsf N_1-H\mathsf P_1)
-(U_Ax+U_By)(2G\mathcal N-3H\Pi)\in I. \tag{9}
\]
这里 \(\mathcal N=N_M(p)\)、\(\mathsf N_1=DN_M(p)[q]\) 精确由
\[
\widehat F_{H,10}=2\lambda^3\mathcal N+C_m\epsilon_0^2,\qquad
\widehat F_{H,9}=2\lambda^3\mathsf N_1+2C_m\epsilon_0r_4
\]
回返。\(C_m=1+2\epsilon_m\)、
\(\epsilon_m=M_1+d\delta\epsilon_0\)
的原矩误差不省略。本文引用的 4067 在 (5)–(10) 又保原 ED 及实际梯度的全部定义差。

最后，用 (8) 作有限普通乘回：
\[
\boxed{
\kappa_{\rm jet}
=i_D(\kappa_{\rm jet}\mathscr D)
+(1-i_D\mathscr D)\kappa_{\rm jet}\in I.} \tag{10}
\]
因此 (2) 包含全厚度；D 为单位也排除了 κ 与 D 同零的整个原边界。这里没有把乘积零的几何并集当成普通理想等式。

## 8. 保留接口与禁止重复

[4074整κjet三边恢复](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-entire-kappa-jet-three-edge-linear-recovery-and-original-ideal-equivalence.md)的准确原理想等价和 \(M=\delta\bar M\) 现在覆盖整个此处剩余图。其三条真实 K 边、所有原 P/H/mean、物理尺度及后续相容仍须共同满足；本篇不把这套必要模型宣布为空。

旧4049/S960、3971/98列、3988及4075整45列的未返尾保持冻结。4078已经完整完成，不另测目标、因子、幂或替换算法。后续只能使用这里新支付的真实 D 逆元、强制 κjet 与真正新增的原来源继续。

本篇终端 (5) 来自唯一实际执行；(7)–(10) 是有限普通身份的纸面组合，没有新数学程序。root 全文静审源码与输入并独立手推低 jet；geometry 又定点手核 (6) 的符号、G 的同图付款及 P15/P14/ε0/H10/H9 费用。未把这种局部复核冒称独立重跑。普通 ISP 的完成标准尚未达到。
