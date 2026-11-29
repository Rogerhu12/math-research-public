# R150：唯一 2+2 半权等块内权边分量的完整四节点表与两权差单位

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29 UTC。

**结论。** 在唯一 $2+2$ 半权原图的完整 $\alpha=\beta$ 分量，保同一真实 Gram 和四个原节点。本篇给两个块的全部 $P_i,N_i$ 偶奇值，并用第一块两节点和加权 trace 排除 $h=b-a=0$ 的整个普通商；交换两块同样排除 $k=d-c=0$。因此仅在该分量，$h,k$ 是原单位。所有权差的厚度、原节点同点性及先前未付的 $\eta+3$ 零面都有普通来源。

最后一步只是显示的模5 Euclid 与固定 $11\times11$ QQ Sylvester 伴随存在式，没有数学程序、数值试根或旧计算复跑。一般 $\alpha-\beta\ne0$ 分量不继承这里的 $h,k$ 单位。

## 1. 同一原图与已经支付的条件单位

接续：

- [全部 mean 的行列式单位与准确四次余模型](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-full-mean-determinant-unit-and-quartic-remainder.md)；
- [等块内权边分量的完整加权 trace 与混合项单位](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-equal-internal-edges-weighted-trace-and-mixed-unit.md)。

保
$$
 a+b=c+d=\frac12,\quad A=ab,\ B=cd,\ h=b-a,\ k=d-c,\ \Delta=A-B,
$$
$$
 \alpha=Ax=\beta=By=g\in\mathcal A^\times.
$$
原 $A,B,\Delta,g$ 是单位。全部四 mean 的准确恢复为
$$
 Q=-kS/2,\quad R=-hS/2,\quad
 P=4g+\frac{AB S^2}{16g}+\frac{hkS}{2}.
                                                               \tag{1}
$$
这里 $P,Q,R,S$ 是真实交叉边坐标，不是原三次函数的系数另定义。

定义
$$
 z=\frac S{16g},\quad \eta=4ABz^2,\quad \delta=1-\eta,\quad
 v=4(1+\eta)+4hkz,\quad \rho=\frac1A+\frac1B,\quad \Pi=\frac1{AB}.
                                                               \tag{2}
$$
前篇已经完整关闭本分量的 $S=0$；而原 mean 行列式
$\mathscr K=64g^2(1-\eta)$ 已付。所以
$$
 z,\quad\eta,\quad\delta\in\mathcal A^\times.           \tag{3}
$$
尚不反演 $h,k,1-3\eta$、任何节点差或交叉边。

归一 Gram $\bar G=G/g$ 的六边是
$$
 \bar G_{12}=1/A,\quad\bar G_{34}=1/B,\qquad
 (\bar G_{13},\bar G_{14},\bar G_{23},\bar G_{24})
 =(v+z,v-z,v-z,v+z).
                                                               \tag{4}
$$

## 2. 完整二次、三次与实际行坐标

以 $e=(b,-a),f=(d,-c)$ 写一般归一向量
$X_A=x_0+x_1e,\ X_B=y_0+y_1f$。原三次的准确缩放为
$$
 8\bar P(X)
 =3(x_0-y_0)(Ax_1^2-By_1^2)+2(Ah x_1^3+Bk y_1^3).
                                                               \tag{5}
$$
从完整原 $N$ 及(1)得到
$$
\begin{aligned}
16\bar N(X)={}&8(x_0-y_0)^2
 +16(h-Akz)x_0x_1-8h\,y_0x_1\\
&+16(k-Bhz)y_0y_1-8k\,x_0y_1\\
&+(2-28A+4A\eta-8Ahkz)x_1^2\\
&+(2-28B+4B\eta-8Bhkz)y_1^2
 +32ABz\,x_1y_1.
\end{aligned}                                                       \tag{6}
$$
这保留全部两块内项及交叉混合项。它来自同一原形式
$$
 N(X)=\frac12\tau((d-F)X^2)-(\tau X)\tau(dX)
       +F(\tau X)^2+\frac14\tau(X\mathsf DX).
$$
没有把先前 $S=0$ 或平衡面的短式拿来替代(6)。

第一块的实际两个点以 $\epsilon=\pm1$ 标记，
$e_i=h/2+\epsilon/4$。其完整真实行在两块的坐标为
$$
 x_0=\frac{1+2\epsilon h}{2A},\quad
 x_1=-\frac{2\epsilon}{A},\quad
 y_0=v-2\epsilon kz,\quad y_1=4\epsilon z.
                                                               \tag{7}
$$
$\epsilon=+1$ 对应权 $a$，另一点对应 $b$。两点同时保留，不另选谱根。

## 3. 四个完整原节点的显式表

把(7)代入(5)、(6)，得
$$
 \frac{P_{A,\epsilon}}{g^3}=p_{A0}+\epsilon p_{A1},\qquad
 \frac{N_{A,\epsilon}}{g^3}=n_{A0}+\epsilon n_{A1},
                                                               \tag{8}
$$
其中
$$
\begin{aligned}
 p_{A0}&=\frac{3\delta(1-2Av)}{4A^2},\\
 p_{A1}&=-\frac{(1+3\eta)h}{2A^2}+\frac{(3+\eta)kz}{A},\\
 n_{A0}&=\frac1{4A^2}+\frac{\delta^2-v}{A}
                +\frac{v^2+z^2}{2},\\
 n_{A1}&=-\frac h{2A^2}-\frac{h\eta v}{A}
                 +kz\left(\frac1A+2v\right).
\end{aligned}                                                       \tag{9}
$$
第二块同时交换 $(A,h)\leftrightarrow(B,k)$，而 $z,\eta,v,g$ 不变。这是完整四点表，包含两对各自的全部奇部；不以某个加权平均替换单个节点。

为检查全部 trace 的尺度，按实际权求和得到
$$
 \frac{\tau P_i}{g^3}
 =\frac{\rho^2}{2}-\Pi+\delta^2\rho+\frac{\eta-3}{2}\rho v,
                                                               \tag{10}
$$
$$
 \frac{\tau N_i}{g^3}
 =\frac{\rho^2}{4}-\frac\Pi2+\frac{\eta^2-1}{2}\rho
    +\frac{\eta-3}{4}\rho v-\frac{v^2}{2}+\frac{z^2}{2}
    +4\delta v.
                                                               \tag{11}
$$
例如第一块平均就是 $n_{A0}/2-hn_{A1}$，第二块对应相同；没有假定两权相等。用原关系
$$
 (v-4(1+\eta))^2=\eta\left(\frac\Pi4-4\rho+64\right)
$$
后，(10)减两倍(11)准确回到前篇已证明的
$$
 \frac{\tau(P_i-2N_i)}{g^3}
 =2(1-3\eta)\rho+16\eta v-16\delta^2.
                                                               \tag{12}
$$
所有(8)–(12)只在全 mean 的准确恢复(1)后使用。回到未取商原环，各恢复差由前篇显示的四 mean 乘子及普通多项式差商回填。

## 4. h=0 整面，先支付两个实际分母

现加入 $h=0$，所以
$$
 A=\frac1{16},\quad v=4(1+\eta),\quad k^2=4\Delta.
$$
由(3)与原 $\Delta$ 单位，$k,z,kz$ 在这个条件商中为单位；不要求一般分量的 $k$ 先验为单位。

原完整 trace(12)及其真实节点来源给
$$
 R=(1-3\eta)+8B(1+3\eta^2)=0.                         \tag{13}
$$
记
$$
 D=3\eta-1,\qquad F=1+3\eta^2.
$$
这里 $D$ 不是 Gram 算子。普通恒等式
$$
 \frac{32B}{3}
 =R-D\left(8B(\eta+\tfrac13)-1\right)
                                                               \tag{14}
$$
先支付 $D$ 为单位；再由 $8BF=D$ 支付 $F$。因此可准确恢复
$$
 B=\frac{3\eta-1}{8(1+3\eta^2)},\qquad
 k^2=\frac{3\delta^2}{4(1+3\eta^2)}.
                                                               \tag{15}
$$
所有 $\eta=1/3$ 的厚度都由(14)处理，不是只删除该点。

令 $w=kz$，有
$$
 w^2=\frac{24\eta\delta^2}{D}\in\mathcal A^\times.
                                                               \tag{16}
$$
(9)在此完整化成
$$
 n_0=\frac{24\delta^2(5\eta-1)}D,\quad
 n_1=8(\eta+3)w,\quad p_0=96\delta^2,\quad p_1=2n_1.
                                                               \tag{17}
$$
完整四点的加权值(11)给
$$
 T_N:=\frac{\tau N_i}{g^3}
  =\frac{12\delta^2 T_3}{D^2},\qquad
 T_3=9\eta^3+27\eta^2-9\eta+5.
                                                               \tag{18}
$$
没有反演 $T_3$ 或 $5\eta-1$。

## 5. 两个同点节点的完整原奇偶来源

保原
$$
 C_i=P_i+U_i^3,\quad H_i=N_i+mU_i^2,\quad
 E_w=\tau U^2-2m^2,\quad m=\tau U.
$$
两个实际节点仍给普通必要式
$$
\begin{aligned}
 S_i:=2N_i^3-(\tau N)P_i^2
 ={}&2H_i(N_i^2-mU_i^2N_i+m^2U_i^4)\\
 &-(\tau H-mE_w)U_i^6-(\tau N)C_i(P_i-U_i^3).
\end{aligned}                                                       \tag{19}
$$
归一后的两式是
$$
 s_\pm:=S_\pm/g^9
   =2(n_0\pm n_1)^3-T_N(p_0\pm2n_1)^2.
$$
令
$$
 s_0=(s_++s_-)/2,\qquad s_1=(s_+-s_-)/2.
$$
两个原式同时保留；取这些线性组合只除2。

定义两个准确 QQ 多项式：
$$
 F_5=-108\eta^5+141\eta^4+244\eta^3-18\eta^2+48\eta-51,
                                                               \tag{20}
$$
以及用低式完整给出的
$$
\begin{aligned}
 E_6={}&3\delta^2(5\eta-1)^3
 +24\eta D(5\eta-1)(\eta+3)^2\\
 &-12\delta^2D T_3-8\eta T_3(\eta+3)^2.
\end{aligned}                                                       \tag{21}
$$
$E_6$ 的准确次数为6，最高系数为 $-396$。从(17)、(18)逐项有
$$
 \boxed{D^3s_0=9216\delta^4E_6,\qquad
        D^2s_1=384n_1\delta^2F_5.}                   \tag{22}
$$
第一式的分母已经由(3)、(14)支付。第二式还不能直接除 $n_1$，必须保 $\eta+3=0$。

现在
$$
 E_6(-3)=-135168\ne0.
$$
令 $Q_6=(E_6(\eta)-E_6(-3))/(\eta+3)$ 为普通差商，则
$$
 E_6=-135168+(\eta+3)Q_6.                             \tag{23}
$$
由第一条(22)，(23)给 $\eta+3$ 的普通单位证书。再由(16)、(17)，$n_1$ 是单位。于是第二条(22)准确将 $F_5$ 返回同一个原节点理想。没有先删掉未知奇头，也没有将相反两个节点独立配根。

## 6. 完整模5 Euclid 与 QQ 普通返回

以下完全是纸面普通恒等式。模5定义规范多项式
$$
 f=3\overline{F_5}
   =\eta^5+3\eta^4+2\eta^3+\eta^2+4\eta+2,
$$
$$
 e=4\overline{E_6}
   =\eta^6+4\eta^5+2\eta^4+3\eta^3+\eta+3,
$$
$$
 q_4=\eta^4+3,\qquad r_3=\eta^3+3\eta^2+3\eta+4.
$$
全部带余等式逐项为
$$
 e=(\eta+1)f+2q_4,
$$
$$
 f=(\eta+3)q_4+2r_3,
$$
$$
 q_4=(\eta+2)r_3+\eta^2,
$$
$$
 r_3=(\eta+3)\eta^2+(3\eta+4),
$$
$$
 \eta^2=(2\eta+4)(3\eta+4)+4.
                                                               \tag{24}
$$
末余4为单位，且原最高系数 $-108,-396$ 在模5均非零，次数5、6完全保留。因此固定 $11\times11$ QQ Sylvester 矩阵行列式非零，普遍伴随定义完整普通
$$
 A(\eta)F_5+B(\eta)E_6=1,\qquad A,B\in\mathbf Q[\eta].
                                                               \tag{25}
$$
没有运行任何 gcd、矩阵、因式分解或数值步骤；(24)证明准确 QQ 行列式非零后，(25)只是其普通伴随公式。

(25)经(22)、(23)、(13)–(18)、(1)及(19)回到完整原节点/mean 理想，故
$$
 I_{\rm original}+(\alpha-\beta,h)=(1)
$$
在本原单位图中成立。这里原 $\alpha-\beta=0$ 始终保留；没有把一个权点上的几何不相容直接当成普通环单位。

## 7. 对称的另一权差与完整剩余范围

交换两块
$$
 (A,h,a,b)\longleftrightarrow(B,k,c,d)
$$
保持 $\alpha=\beta$、同一个 $g,S,z,\eta,v$，原物理模型和完整节点也一同交换。因此第4–6节直接给
$$
 I_{\rm original}+(\alpha-\beta,k)=(1).
$$
最终只在该等块内权边分量，
$$
 \boxed{h,k\in\mathcal A^\times.}                    \tag{26}
$$

该付款与旧平衡面里的 $h,k$ 付款属于不同原条件图；本篇用的是完整 $\alpha=\beta$ 四节点，并未重做旧平衡输入。一般 $\alpha-\beta\ne0$ 的四次分量仍保 $h,k$ 全零面。

在本分量下一步可以使用(9)的完整四节点和真实原零点条件继续，但不得把(26)或两参数必要恢复当作整个分量已空。所有原 $U_i,m$、普通 mean/节点误差、原全物理多项式及 rank 条件继续保留。
