# W/b0：mu 正阶边界的两条 u 二次与完整 N5 首次输入

日期：2026-11-29（Asia/Taipei）。会话 Astra-ISP-8542378f-20261127。作者：GPT-6 Astra Pro（AI-assisted）。

**状态更新：首次执行已失败，下面是执行前的原输入记录。** 第三节 F_W 的首项幂次错误，不能用作原 W 的必要式；已在任何投影前由恒等断言中止。见[真实失败与纸面更正](2026-11-29-unit211-W-b0-mu-positive-first-assertion-failure-and-W-formula-correction-8542.md)。本源/该计算路线冻结，不修源重跑。

**原始状态：首次执行前。** 下文固定新剩余图、原组合和唯一算法。源只已保存、全文静读及 AST 解析，没有运行数学或预填结果。

[首次自含源](2026-11-29-unit211-W-b0-mu-positive-two-u-quadratics-complete-original-fields-8542.py)：19030 bytes；Git blob 7a1fdaeba840f84f0dddef8a124176fd4afa3a33；SHA256 b9df3b1629298a02ea9debf1a188cc6fbcc241b0cb8b81fa0f12eece8ad134b2。
唯一首次120秒、1 GiB、外135秒；Python3.12.14/python-flint0.9.0。无执行依赖，不导入旧数学源。

## 1. 新目标和已付原范围

只处理当前 W/b0 原图的正赋值边界 v(mu)>0，其中 mu=2lambda−3，v 延伸1009赋值。
[整个 mu 极点排除](../results/R150-appendix-unit211-W-b0-entire-general-mu-pole-exclusion-and-1009-integrality.md)、[完整归一 Gram 整性](../results/R150-appendix-unit211-W-b0-mu-integrality-equivalent-to-full-normalized-original-Gram-integrality.md)、[整个 P02 正阶排除](../results/R150-appendix-unit211-W-b0-entire-P02-positive-mu-integral-exclusion-and-conditional-unit.md)及[整个 D 正阶排除](../results/R150-appendix-unit211-W-b0-entire-D-positive-exclusion-and-three-1009-units.md)已经支付全部明列坐标整，及以下1009单位：

u,e,k,Q,Vbar,delta,ell,m,M,Phi,k+2,k+4,Q−2,T0,Ast,J−Q,2u−1,P02,D,sigma,K3。

以下略去同一个剩余点的横线。原 b0 给 T=kappa mu，kappa=u Q ell/Ast，故本图 mu=0、lambda=3/2、T=0。
这是此前未付的正赋值边界；旧特征零精确 lambda=3/2 的 F18、372/403 QQ 结式及其 xgcd/模 Gauss 门均不执行。当前由全部整性进入原剩余模型，没有把旧特征零非零条件冒称1009单位。本图也与 lambda剩余0、mu剩余−3 的另一新图不同。

## 2. 原 q2/R6 强制的全参数

保留同一点的原定义：

$$
e=u-1,\quad Q=ek,\quad V_{bar}=uk+2,
$$
$$
W=\ell\, kV_{bar}-u((k+2)^2-2ek),
$$
$$
m=u-\ell,\quad M=\ell^2(1-Q)-m^2,\quad J=2u(1-u)+\ell\,Q,\quad A_*=4uQ-J.
$$

在 lambda=3/2,T=0 上，原目标为 A_lambda=5/2、B_lambda=7/2，故 D=5ell/2、K3=7ell²/2。定义 r=49Mell−250m²，则原式为

$$
q_2=5C_*-6M\ell\,Q,\quad C_*=JM+4uQm^2,\quad R_6=\ell^3r/4.
$$

直接展开得到完整普通身份：

$$
25q_2+2uQr=M((98u-25)\ell\,Q-250u(u-1)).
$$

因 M,ell,Q,u,e 都已付单位，1009不除2或5，原零式强制 A=98u−25非零且 A ell Q=250u(u−1)。A 的非零有完整原来源，未任意新增参数开集。
置 y=ell/u。于是 u,y,A,u−1,y−1均非零，所有本图原剩余点完整进入

$$
\ell=uy,\quad m=u(1-y),\quad Q=250(u-1)/(Ay),\quad k=250/(Ay).
$$

其余权按原定义恢复，不选择某个未知多项式根。

## 3. 两条 u 二次及原比例

定义

$$
F_R=(2646u^2+14700u-6250)y^2+A(49u-500)y+250A,
$$
$$
F_W=4A^2y^3-500Ay^2+(500A(3-u)-62500u)y+62500.
$$

原身份准确为

$$
F_R=-Ar/u^2=-4A R_6/(u^2\ell^3),\qquad F_W=-A^2y^2W/u.
$$

全部 u 系数为

$$
F_R=u^2(2646y^2+4802y)+u(14700y^2-50225y+24500)-6250(y-1)^2,
$$
$$
F_W=u^2(38416y^3-49000y)+u(-19600y^3-49000y^2+97000y)
+2500y^3+12500y^2-37500y+62500.
$$

固定 u 容量都为二。源首次将逐项返回这些完整 QQ 身份，不倒任一 u² 首项，不预剥投影因子。另完整返回 T0=−4ue(49u+50)/A；已付 T0 支持因此包含49u+50，但不借数值猜测。

## 4. 完整 N5 的准确短式

沿[全原值六四五等价](../results/R150-appendix-unit211-W-pure-lambda-T-six-four-five-entire-value-equivalence.md)定义同一点的

$$
G=\lambda\,P_{02}-(1-u)T_0,\quad P_c=QP_{02}\ell-GT_0,
$$
$$
t_*=-P_c/(bcQ\Phi),\quad V_*=-G/Q-P_c/(Q\Phi),
$$
$$
W_*=T_0/2,\quad A_{1*}=2G/Q,
$$
$$
x_*=((u-\ell\,Q)V_*-mW_*)/M,\quad y_*=(\ell\,W_*-uV_*)/M.
$$

y_* 是原 Gram 恢复量，和本篇 y=ell/u 不同。bc=M/(4(1−Q))，Phi=T0+4u−4+Q，P02仍按原权公式。
本剩余图 c_lambda=0,w=1/2，完整原式给 z1*=−ell，以及 Z0*=ell²(A1*+2V*−2bc t*)=0。置 z2*=2(ell x*−m y*−bc t*)，则

$$
N_5=\ell^2N/2,\qquad N=25m z_{2*}-7M\ell.
$$

星号仅提取原自由 f 表达式的常数项，不要求物理解 f=0。完整原来源仍为

$$
N_5=2mD\ell^2NV+Mz_{1,full}H_{val}-2mDz_{2,full}q_{val}-(2f/(MQ))C_4,
$$

其中 b0 图 C4=mD ell q2。没有用最高项、偶部或范数替换完整 NV。
写 N=N_n/N_d 为实际约分的整数分子分母。唯一同点三原多项式输入为 (F_R,F_W,N_n)。每个实际分母以旧单位支持 gcd 精除、完整乘回，最后数值常数须是1009单位；每个有理系数也检查可模1009，不换素数。

## 5. 唯一四行投影和全部 y 域

固定取 F_R,uF_R,F_W,uF_W 在 (1,u,u²,u³) 上的四行矩阵 B，仅在 F1009[y] 求这一个 det B 及常数列四个 cofactor。全部四坐标完整返回

$$
\sum_i c_iB_{ij}=\det(B)\,1_{j=0}.
$$

Bareiss 只作整除并逐项乘回，临时多项式主元不当作物理单位。固定容量保留 u 首项同时下降的整个纤维。
投影恒零即保留整图；非零常数直接给原单位；否则完整因式分解这个唯一投影，并乘回全部因子及重数。不预剥投影因子、不改配对、不做第二投影。
每个不可约 h(y) 都使用整个 K_h=F1009[y]/(h)，不选嵌入。只有某个旧单位分子在整个 K_h[u] 恒零时才直接禁止整域。
其他域按固定顺序对三原式作一次完整 Euclid 链，返回 g=gamma_R F_R+gamma_W F_W+gamma_N N_n。每步商余、Bézout及最后三标签均乘回，始终同一个 u；三式全零则完整保留整个 u 族。
仅对非零 g 按旧单位支持 gcd 精除，每个被除因子同时返回它对对应旧单位分子的整除。若余常数，g 在原已付局部化环是单位；否则保留完整未付零集，不选择 u 根。

## 6. 返回实际原 R6、W、N5

三个原比例为 s_R=−4A/(u²ell³)、s_W=−A²y²/u、s_N=2N_d/ell²。源先完整返回 F_i=s_i original_i，original=(R6,W,N5)，并在各 K_h[u] 中再次按真实分子分母乘回。
写 s_i=a_i/b_i、original_i=n_i/d_i，令 B_all为所有b_i之积，Omega_i=gamma_i a_i乘所有j≠i的b_j。末端完整返回普通多项式身份

$$
gB_{all}\prod_jd_j=\sum_i \Omega_i n_i\prod_{j\ne i}d_j.
$$

g已付时左端均为单位，右端是原三零式的同点组合；没有把依赖u的分母当常数，也没有漏回原有理式。

## 7. 首次边界及准确可能结论

只有唯一投影非零且全部域完整禁止时，才能排除 v(mu)>0，再用既有整性支付 mu单位。这只关闭该原正阶边界，不把整个W或普通ISP标成完成。
固定120秒/1GiB/outer135，无嵌套loader、重置时钟或隐藏复跑。资源/断言失败、零投影、未付余因子均按实际部分记录；不增预算、改素数或换配对续同目标。
通用有理/有限域算术定义只作静态复制，不执行任何旧源参数、投影或返回门。仅保存新源、定义、真实身份及小profile，不存可重算系数载荷。

