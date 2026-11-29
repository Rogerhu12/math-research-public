# R150：唯一 2+2 半权全 mean 的行列式单位、三阶平衡面运输与准确四次余模型

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29 UTC。

**结论。** 在四约化活动点、孤立零点邻接全部四点且原 $m\ne0$、唯一 $2+2$ 半权划分的完整原图上，
$$
 \mathscr K=16(\alpha+\beta)^2-AB S^2
$$
是普通单位。这里 $\alpha=Ax,\beta=By$，$x,y$ 是两条真实块内边，$S$ 是完整交叉混合坐标。证明保 $h=0,k=0$ 及所有交叉边零面，不把平衡面上才已付的 $h,k,Z$ 外推。

新纯证明的实质是：在 $\mathscr K=0$ 商中，全部四 mean 给准确 CRT 的两分量；其中 $\alpha=\beta$ 分量由完整原加权节点迹直接返回旧单位，另一分量是 $(\alpha+\beta,S)^3=0$ 的平衡面厚化。已完成的平衡面原返回通过这三阶幂零关系运输，关闭整个头零面。

随后全部四 mean 精确等价于三个仿射恢复与一个普通乘积
$$
 (\alpha-\beta)\mathscr J=0,
$$
其中 $\mathscr J$ 关于 $S$ 为四次，最高系数 $A^3B^3$ 是旧单位。两个因子的整零面均保留；本文不排空一般唯一 $2+2$ 图，也不启动任何数学程序。

## 1. 原对象与已付款

引用：

1. [唯一 2+2 的全部四 mean 与块内零边厚度归约](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-internal-zero-edge-nilpotent-reduction.md)。
2. [完整共同零面排除与两条块内边单位](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-common-zero-exclusion-and-internal-edge-units.md)。
3. [平衡面完整 trace 与普通参数恢复](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-balanced-internal-sum-mixed-zero-original-trace-quadratic.md)。
4. [平衡面四原节点模型](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-balanced-two-parameter-four-original-node-model.md)及其[3816 唯一实际全域返回](../notes/2026-11-29-unique-two-pair-balanced-four-entire-first-success-8542.md)。

保同一实际权与原图：
$$
 a+b=c+d=\frac12,\quad
 A=ab,\ B=cd,\ h=b-a,\ k=d-c,\ \Delta=A-B.
$$
原 $A,B,\Delta,x,y$ 均已付单位。令
$$
 \alpha=Ax,\quad \beta=By,\quad
 T=\alpha+\beta,\quad U=\alpha-\beta.
$$
所以 $\alpha,\beta$ 为单位，而且
$$
 T^2-U^2=4\alpha\beta\in\mathcal A^\times.                \tag{1}
$$
本篇的 $T,U$ 是块内边的和差，不是原零点的四个邻值；后者仍写 $U_i$。

取两个块的单位迹 $\sigma_A=2(a,b)$、$\sigma_B=2(c,d)$，以及
$$
 e=(b,-a),\quad f=(d,-c),\quad
 e^2=A+he,\quad f^2=B+kf,\quad \tau=(\sigma_A+\sigma_B)/2.
$$
实际交叉边完整写为
$$
 G_{ij}=P+Qe_i+Rf_j+Se_if_j.
$$
原四节点、零点 $E_w,P_w,N_w$、完整物理多项式及原 rank 条件始终保留。

权恒等式是
$$
 h^2=\frac14-4A,\quad k^2=\frac14-4B,\quad
 h^2-k^2=-4\Delta,\quad Ak^2-Bh^2=\frac\Delta4.          \tag{2}
$$
本篇不除 $h,k,T,U,S$，除非在明确条件商中先给出其原逆。

## 2. 全部四 mean 的准确线性消元

沿用前篇真实四系数 $E_A^0,E_A^1,E_B^0,E_B^1$。它们与四个活动 mean 生成同一个普通理想。例如
$$
 E_A^0=2(aE_1+bE_2),\quad E_A^1=2(E_1-E_2),
$$
另一块同理。

定义两个常数行和两个校正一次行：
$$
 C_A=3E_A^0-E_B^0,\qquad C_B=3E_B^0-E_A^0,
$$
$$
 L_A=E_A^1-\frac h{4A}C_A,\qquad
 L_B=E_B^1-\frac k{4B}C_B.                            \tag{3}
$$
这只是旧单位上的可逆行变换。完整 mean 展开直接给
$$
\begin{aligned}
 C_A&=16\{T(3\alpha-\beta)-\alpha(P+hQ)\}+AB S^2,\\
 C_B&=16\{T(3\beta-\alpha)-\beta(P+kR)\}+AB S^2.
\end{aligned}                                                       \tag{4}
$$
同时，两个一次行精确等价于
$$
 \begin{pmatrix}4T&-BS\\-AS&4T\end{pmatrix}
 \binom Q R
 =
 \binom{-8hTU/A+(Bh/2)S^2-4k\beta S}
       { 8kTU/B+(Ak/2)S^2-4h\alpha S}
 -2\binom{L_A}{L_B}.                                  \tag{5}
$$
没有删去常数行，也没有从几个节点值替代原全部 mean。矩阵行列式就是
$$
 \mathscr K=16T^2-AB S^2.                              \tag{6}
$$

为追踪所有误差，令
$$
 c_1=kS-\frac{4hT}{A},\qquad
 c_2=\frac{4kT}{B}-hS.
$$
将(5)只作正乘的伴随变换，逐项整理得到两条普通身份：
$$
\begin{aligned}
 16TUc_1
 &=\mathscr K\left(Q-\frac{2hU}{A}+\frac{kS}{2}\right)
   +8T L_A+2BS L_B,\\
 16TUc_2
 &=\mathscr K\left(R+\frac{2kU}{B}+\frac{hS}{2}\right)
   +2AS L_A+8T L_B.
\end{aligned}                                                       \tag{7}
$$
由(2)，$hc_1+kc_2=T\Delta/(AB)$，所以完整原乘子为
$$
\boxed{\begin{aligned}
 \frac{16\Delta}{AB}T^2U
 ={}&\mathscr K\left(hQ+kR+hkS+\frac{U\Delta}{2AB}\right)\\
 &+(8hT+2AkS)L_A+(2BhS+8kT)L_B.
\end{aligned}}                                                     \tag{8}
$$
(7)、(8)没有反演 $\mathscr K$ 或其任何根。

## 3. 头零商的准确 CRT 与平衡面厚度

进入完整原商再加 $\mathscr K=0$，记所得环为 $\mathcal B$。由(8)，
$$
 T^2U=0\quad\hbox{于 }\mathcal B.                       \tag{9}
$$
由(1)，理想 $(T^2)$ 与 $(U)$ 互素：
$$
 1=\frac{T^2}{4\alpha\beta}
    -U\,\frac U{4\alpha\beta}.
$$
它们的乘积为零，因此普通 CRT 精确给
$$
 \mathcal B\simeq\mathcal B/(T^2)\ \times\ \mathcal B/(U).
                                                               \tag{10}
$$
不是只分约化点。

第一分量中，(6)给 $S^2=0$，故
$$
 (T,S)^3=0.                                             \tag{11}
$$
其约掉 $(T,S)$ 的商正是此前完整平衡图 $T=S=0$。第二分量 $U=0$ 尚不能用平衡图替代；下面直接用真实节点迹排除它。

## 4. U=0、K=0 分量的全部 mean 恢复

本节仅在 $U=\mathscr K=0$ 的完整条件商中。置
$$
 g=\alpha=\beta\in\mathcal A^\times,\quad T=2g,\quad
 S^2=\frac{64g^2}{AB}.                                  \tag{12}
$$
所以这里 $S$ 是条件单位，显示逆为 $AB S/(64g^2)$。该逆只用于本条件分量，不外推一般图。

仍先保原 mean 误差。记
$$
 \delta=hQ-kR=-\frac{E_A^0-E_B^0}{4g},
 \qquad
 M=2P+hQ+kR-16g=-\frac{E_A^0+E_B^0}{8g}.
$$
令 $d_0=h^2-k^2=-4\Delta$，定义
$$
 Z=\frac{hR-kQ}{d_0}.
$$
未取 mean 商的准确线性差为
$$
 Q-kZ=\frac{h\delta}{d_0},\quad
 R-hZ=\frac{k\delta}{d_0},
$$
$$
 P-(8g-hkZ)=\frac M2+
      \left(\frac12-\frac{h^2}{d_0}\right)\delta.         \tag{13}
$$
只有 $g,\Delta$ 作分母。

为完整付款 $Z+S/2$，定义
$$
 C_1=8gk-BhS,\qquad C_2=8gh-AkS.
$$
由(5)、(13)直接得
$$
\begin{aligned}
 C_1(Z+S/2)&=-2L_A-\frac{8gh-BkS}{d_0}\delta,\\
 C_2(Z+S/2)&=-2L_B-\frac{8gk-AhS}{d_0}\delta.
\end{aligned}
$$
又 $hC_1-kC_2=\Delta S/4$，从而
$$
 \frac{\Delta S}{4}(Z+S/2)
 =-2hL_A+2kL_B-\left(8g-\frac{hkS}{4}\right)\delta.
                                                               \tag{14}
$$
左端系数已由(12)支付。因此全部四 mean 精确恢复
$$
 \boxed{Q=-kS/2,\quad R=-hS/2,\quad P=8g+hkS/2.}        \tag{15}
$$
从(13)、(14)到(15)的每个误差均为原四 mean 的普通组合；没有倒 $h,k,C_1,C_2$。

## 5. 同一个实际 Gram 的完整 trace

将同一实际 Gram 除以旧单位 $g$。置
$$
 z=\frac S{16g},\qquad
 v=8+4hkz,\qquad \rho=\frac1A+\frac1B,\qquad
 V=\rho-4v.
$$
注意 $v,V$ 都不是零点邻值，也未先支付为单位。由(12)，
$$
 z^2=\frac1{4AB},\qquad
 v^2-16v=z^2-4\rho.                                   \tag{16}
$$
真实归一 Gram 的六边恰为
$$
 \bar G_{12}=1/A,\quad \bar G_{34}=1/B,\quad
 (\bar G_{13},\bar G_{14},\bar G_{23},\bar G_{24})
 =(v+z,v-z,v-z,v+z).                                  \tag{17}
$$
这并不要求 $v+z$ 或 $v-z$ 非零。所有可能交叉零边完整保留。

从(16)直接相乘还有字面关系
$$
 \boxed{V(\rho+4v-64)=\frac{\Delta^2}{A^2B^2}.}          \tag{18}
$$
因而 $V$ 在本分量有普通旧单位证书。不以 Gram 行列式或某个未知特征值作为分母。

以下实际 trace 全由(17)计算。设
$$
 \bar{\mathsf D}=\bar G\operatorname{diag}(a,b,c,d),\
 \bar d=\bar{\mathsf D}1,\quad
 \eta_A=\frac{2h}{A}-4kz,\quad
 \eta_B=\frac{2k}{B}-4hz.
$$
则
$$
 \bar d_A=v+\eta_A e,\quad
 \bar d_B=v+\eta_B f,\quad \bar F=\frac{\tau\bar d}{2}=\frac v2.
$$
用(2)、(16)逐项得到
$$
 A\eta_A^2=B\eta_B^2=V,\quad
 \eta_A\eta_B=-2zV,\quad
 h\eta_A+k\eta_B=V/2.                                 \tag{19}
$$
令 $\varepsilon=\bar d-v1$，于是
$$
 \tau\varepsilon^2=V,\qquad \tau\varepsilon^3=V^2/4.
                                                               \tag{20}
$$
同一个真实算子还满足
$$
 (\bar{\mathsf D}\varepsilon)_A=4\eta_A(h-2e),\qquad
 (\bar{\mathsf D}\varepsilon)_B=4\eta_B(k-2f),
$$
故
$$
 \tau(\varepsilon\bar{\mathsf D}\varepsilon)=-8V,\qquad
 \tau(\bar d\bar{\mathsf D}\bar d)=v^3+2vV-8V.           \tag{21}
$$
两个块内边所含的全部四三角给
$$
 \operatorname{tr}(\bar{\mathsf D}^3)=6(v^2-z^2).        \tag{22}
$$
例如第一条块内边的两三角之和是
$ab(c+d)(v^2-z^2)/A=(v^2-z^2)/2$，
另一块相同，再乘六。没有略掉交叉循环项。

### 5.1 完整 N trace

原形式始终是
$$
 N(X)=\frac12\tau((d-F)X^2)-(\tau X)\tau(dX)
       +F(\tau X)^2+\frac14\tau(X\mathsf DX).
$$
对全部实际行的普遍未取商身份为
$$
 \tau N_i
 =\tau(d^3)-3F\tau(d^2)+4F^3
   +\frac14\operatorname{tr}(\mathsf D^3)
   +\frac12\tau((d-F)E).                              \tag{23}
$$
最后一项就是四原 mean 的显示乘子；不能在一般原环默删。

在(15)的准确 mean 恢复中，(20)–(23)给
$$
 \frac{\tau N_i}{g^3}
 =\frac32vV+\frac{V^2}{4}+\frac32(v^2-z^2)
 =\boxed{\frac{\rho^2-2\rho v-8v^2+96v-24\rho}{4}}.    \tag{24}
$$
第一等号用 $\bar d=v1+\varepsilon$，第二等号只用(16)。

### 5.2 完整 P trace

原三次是
$$
 \mathcal P(X)=\frac12\tau X^3-\frac32(\tau X)\tau X^2+(\tau X)^3.
$$
记
$$
 C_{\rm edge}=\sum_{i<j}a_i a_j\bar G_{ij}^3.
$$
由于 $ac+bd=1/8+hk/2$、$ad+bc=1/8-hk/2$，完整(17)给
$$
 C_{\rm edge}
 =\rho^2+v^3-6v^2+(v-10)z^2.                         \tag{25}
$$
每个原 mean 给
$\bar e_i=2(\bar{\mathsf D}\bar d)_i+2\bar d_i^2-2v\bar d_i$。
若尚未取 mean 商，右端必须再加 $\bar E_i$。所以
$$
 \frac{\tau P_i}{g^3}
 =C_{\rm edge}-2v^3-9vV+24V-\frac{V^2}{2}
$$
在 mean 商中成立，其未取商误差为
$-\frac32\tau(\bar d\,\bar E)$。
由(16)、(25)最终恰为
$$
 \boxed{\frac{\tau P_i}{g^3}
  =\frac{\rho^2}{2}-\rho v-16\rho-4v^2+64v.}           \tag{26}
$$
这里原 $P_i,N_i$ 都是同一实际行的完整值，不是独立选择的三次根或平方根。

## 6. U=0 分量的普通旧单位矛盾

(24)、(26)相减得到新的完整 trace：
$$
 \boxed{\tau(P_i-2N_i)=-4g^3V\quad\bmod I_{\rm mean}.}  \tag{27}
$$
原节点与原零点的未取商身份为
$$
 \tau(P_i-2N_i)=\tau C_i-2\tau H_i-2P_w-mE_w,          \tag{28}
$$
其中 $C_i=P_i+U_i^3,H_i=N_i+mU_i^2,m=\tau U$。
因此(27)的右端属于完整原理想。

把(18)正乘进去，得到一个不含新头逆的旧单位返回。令
$$
 B_{\rm tr}=gAB(A+B)+A^2B^2(hkS-32g).
$$
则在当前 $U=\mathscr K=0$ 条件商中，
$$
 \boxed{4g^4\Delta^2
       =-B_{\rm tr}\,\tau(P_i-2N_i)
          \quad\bmod I_{\rm mean}.}                  \tag{29}
$$
左侧由原 $g,\Delta$ 支付为单位。于是整个 $U=0$ CRT 分量为空，包括其所有非约化厚度。

为明确“模 mean”在这里是普通来源而非点集论证：先用(13)、(14)把实际 $(P,Q,R)$ 减去(15)，再对每个 trace 依次作三个有限多项式差商；分母只有 $g,A,B,\Delta$ 和(12)有明确原逆的 $S$。余下 $S^2-64g^2/(AB)$ 的误差只作首一二次普通短除，返回 $\mathscr K$。原 $U$ 的差商也直接普通回填。式(23)与(26)列出的 mean 误差一同保留。这样(29)清有限旧分母后是
$I_{\rm original}+(U,\mathscr K)$ 中的字面旧单位正乘目标，没有使用根理想或未检查的 Gram 逆。

## 7. 已成平衡面返回与全部三阶厚度

平衡面 $T=S=0$ 的四原首次执行已实际完整结束，身份为
run 46304679925 / job 141477200812。其实际输入范围是完整平衡图：
全部四多项式先形成，泛参数 ordinary 返回后全部 QQ 常数域均 closed，
实际 pure-$t$ 分母的原重数也通过普通乘法 DAG 保留。该结果支付的是
$I_{\rm original}+(T,S)$ 的单位理想；没有把平衡面里的 $h,k,Z$ 逆外推为一般单位。

现由第6节，$\mathcal B/(U)=0$。因此 $U$ 在 $\mathcal B$ 是单位，(9)给 $T^2=0$，再由(6)给 $S^2=0$。所以(11)适用于整个 $\mathcal B$。

把完整平衡面原证书普通回填到 $\mathcal B$，可写
$$
 1=T A_1+S A_2.
$$
取三次，由 $(T,S)^3=0$ 逐项得到 $1=0$。这明确保留了平衡面的全部厚度，而不是只排其几何点。若沿(10)做 CRT，结论相同；无需额外计算。

故
$$
 \boxed{I_{\rm original}+(\mathscr K)=(1),\qquad
 \mathscr K\in(\mathcal A/I_{\rm original})^\times.}    \tag{30}
$$
本篇的纯推导没有重执行平衡面或任何旧目标，也没有对它另设核验门。

## 8. K 单位后的全部 mean 精确余模型

现在才可以在整个原图反演 $\mathscr K$。定义
$$
\begin{aligned}
 Q_*&=\frac{2hU}{A}-\frac{kS}{2}
       +\frac{16TU}{\mathscr K}
          \left(kS-\frac{4hT}{A}\right),\\
 R_*&=-\frac{2kU}{B}-\frac{hS}{2}
       +\frac{16TU}{\mathscr K}
          \left(\frac{4kT}{B}-hS\right),\\
 P_*&=\frac{T(3\alpha-\beta)}{\alpha}
        +\frac{AB S^2}{16\alpha}-hQ_* .
\end{aligned}                                                       \tag{31}
$$
(7)精确给出
$$
 Q-Q_*=-\frac{8T L_A+2BS L_B}{\mathscr K},\qquad
 R-R_*=-\frac{2AS L_A+8T L_B}{\mathscr K},
$$
$$
 C_A=-16\alpha\{(P-P_*)+h(Q-Q_*)\}.                    \tag{32}
$$
没有删除任何原行。

令 $\Lambda=Bh^2+Ak^2$，定义完整纯参数四次
$$
\boxed{\begin{aligned}
 \mathscr J={}&AB\,\mathscr K^2
 +32\alpha\beta\Lambda(16T^2+AB S^2)
 -512AB\alpha\beta hkTS.
\end{aligned}}                                                     \tag{33}
$$
直接从(4)有未取商恒等式
$$
 \alpha C_B-\beta C_A=16\alpha\beta(hQ-kR)-U\mathscr K.
$$
代入(31)，得到准确剩余常数行
$$
 (C_B)_*=-\frac{U\mathscr J}{AB\alpha\mathscr K}.        \tag{34}
$$
而
$$
 C_B-(C_B)_*=-16\beta\{(P-P_*)+k(R-R_*)\}.
$$
于是全部四个原 mean 的理想恰为
$$
 \boxed{
 I_{\rm mean}
 =(P-P_*,\,Q-Q_*,\,R-R_*,\,U\mathscr J)
 }
                                                               \tag{35}
$$
在当前已付单位环中成立；正反方向都由(3)、(32)、(34)显示。

$\mathscr J$ 关于 $S$ 的最高系数为 $A^3B^3$，是原旧单位。
因此在另加 $U$ 单位的开图，可以使用首一四次
$\mathscr J/(A^3B^3)$；但整个 $U=0$ 分量必须保留，不能从(35)擅自除去它。
此处 $U=0$ 并未被第6节整图排除；第6节仅排它与 $\mathscr K=0$ 的交集。

一般 $h,k,S$、任一交叉边、未知节点头仍不作分母。后续必须把(31)送回同一完整 $P,N$、四组 $C_i,H_i$、零点三式和原物理条件。式(35)只准确压缩全部 mean，不把该参数商称为完整物理图或已证明为空。
