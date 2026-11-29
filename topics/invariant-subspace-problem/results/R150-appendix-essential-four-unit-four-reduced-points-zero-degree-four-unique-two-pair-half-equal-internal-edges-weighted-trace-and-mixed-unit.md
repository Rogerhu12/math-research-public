# R150：唯一 2+2 半权等块内权边分量的完整加权 trace 与混合项单位

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29 UTC。

**结论。** 在一般唯一 $2+2$ 半权原图内，本篇进入完整分量 $\alpha=\beta$，不加入 $S=0$。全部四 mean 通过已付行列式给准确原 Gram；完整加权节点差在该图上化为
$$
 2(1-3\eta)\rho+16\eta v-16(1-\eta)^2.
$$
它有真实原 $C_i,H_i,E_w,P_w$ 的普通来源。

其 $S=0$ 整面可由第一块的两个完整节点、四点加权 trace 和一个显示的模5普通 Euclid 证书排除。由此仅在 $\alpha=\beta$ 分量支付 $S$ 为单位，进而 $\eta$ 与 $1-\eta$ 都是单位。$h,k,1-3\eta$ 及未知交叉边仍不反演。没有数学程序执行，亦不把这一条件分量推广为整个唯一 $2+2$ 图。

## 1. 原范围和完整 mean 恢复

引用[唯一 2+2 全 mean 行列式单位与四次余模型](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-full-mean-determinant-unit-and-quartic-remainder.md)，沿用
$$
 a+b=c+d=\frac12,\quad A=ab,\ B=cd,\ h=b-a,\ k=d-c,\quad \Delta=A-B.
$$
$A,B,\Delta$、两条块内边 $x,y$ 均为原单位。交叉边完整写成
$$
 G_{ij}=P+Qe_i+Rf_j+Se_if_j,\quad
 e=(b,-a),\ f=(d,-c),
$$
并记 $\alpha=Ax,\beta=By$。原四邻值 $U_i$、$m=\tau U$、全部原节点、物理多项式及 rank 条件保持。

现在仅加入
$$
 \alpha=\beta=g\in\mathcal A^\times.                    \tag{1}
$$
前篇已付
$$
 \mathscr K=64g^2-AB S^2\in\mathcal A^\times.
$$
其全部 mean 的精确恢复在(1)化为
$$
 \boxed{
 Q=-kS/2,\quad R=-hS/2,\quad
 P=4g+\frac{AB S^2}{16g}+\frac{hkS}{2}.}               \tag{2}
$$
反向四个 mean 全部严格为零。未取商时，前篇的伴随两行以及常数行 $C_A$ 给(2)的全部普通差；只用旧 $A,B,g,\mathscr K$，不除 $h,k,S$。

定义
$$
 z=\frac S{16g},\quad \eta=4ABz^2,\quad \delta=1-\eta,\quad
 v=4(1+\eta)+4hkz,\quad
 \rho=\frac1A+\frac1B,\quad \Pi=\frac1{AB}.
                                                               \tag{3}
$$
此处 $v$ 是交叉边的中心坐标，不是原零点邻值。归一 Gram $\bar G=G/g$ 的六边为
$$
 \bar G_{12}=1/A,\quad \bar G_{34}=1/B,\quad
 (\bar G_{13},\bar G_{14},\bar G_{23},\bar G_{24})
 =(v+z,v-z,v-z,v+z).                                  \tag{4}
$$
允许 $z=0$、$h=0$、$k=0$、$v\pm z=0$，本节未增分母。

权恒等式给普通参数关系
$$
 h^2=\frac14-4A,\quad k^2=\frac14-4B,
$$
$$
 \boxed{
 (v-4(1+\eta))^2
 =\eta\left(\frac\Pi4-4\rho+64\right).}                \tag{5}
$$
它仅是 $v-4(1+\eta)=4hkz$、$\eta=4ABz^2$ 的准确相乘，不选择平方根。另有
$$
 \mathscr K=64g^2(1-\eta).                             \tag{6}
$$

## 2. 完整真实 trace 的中间量

令
$$
 \bar{\mathsf D}=\bar G\operatorname{diag}(a,b,c,d),\quad
 \bar d=\bar{\mathsf D}1,\quad
 \ell=v+2\delta.
$$
直接从(4)得
$$
 \bar d_A=\ell+\xi_Ae,\quad
 \bar d_B=\ell+\xi_Bf,\quad
 \bar F=\frac{\tau\bar d}{2}=\frac\ell2,
$$
$$
 \xi_A=\frac{2h}{A}-4kz,\qquad
 \xi_B=\frac{2k}{B}-4hz.                              \tag{7}
$$
注意两块常数项同为 $\ell$，但两块中心二阶矩一般不同。记
$$
 V=\frac{\rho(1+\eta)}2-4v,\quad
 H=\frac\rho2-2v-8\delta,\quad
 R_\Delta=\frac{\Delta^2}{A^2B^2}=\rho^2-4\Pi.
$$
用 $e^2=A+he$、$f^2=B+kf$ 完整展开给
$$
 A\xi_A^2-B\xi_B^2=-\frac{\Delta\delta}{AB},\quad
 \frac{A\xi_A^2+B\xi_B^2}{2}=V,
$$
$$
 h\xi_A+k\xi_B=H,\quad h\xi_A-k\xi_B=-\frac{\Delta}{2AB}.
                                                               \tag{8}
$$
因此对 $\varepsilon=\bar d-\ell1$，
$$
 \tau\varepsilon^2=V,\qquad
 M_3:=\tau\varepsilon^3=\frac{VH}{2}+\frac{R_\Delta\delta}{8}.
                                                               \tag{9}
$$

同一个算子给中心二次配对
$$
 J:=\tau(\varepsilon\bar{\mathsf D}\varepsilon)
 =8(4-\delta)v-(8-6\delta)\rho-32\delta^2.             \tag{10}
$$
为使(10)可独立追溯，其直接未整理式是
$$
 J=-4V+8ABz\,\xi_A\xi_B,
$$
$$
 \xi_A\xi_B=\frac{4hk(1+\eta)}{AB}
           -8z\left(\frac{h^2}{A}+\frac{k^2}{B}\right).
$$
将 $\eta=4ABz^2$、$4hkz=v-4(1+\eta)$ 代入，就得到(10)。没有除去任何 $\xi_A,\xi_B$。

全部真实三角给
$$
 \operatorname{tr}(\bar{\mathsf D}^3)=6(v^2-z^2).
                                                               \tag{11}
$$
边的三次加权和为
$$
 C_{\rm edge}:=\sum_{i<j}a_i a_j\bar G_{ij}^3
 =\rho^2-2\Pi+v^3-3(1+\eta)v^2+(v-1-\eta)z^2.
                                                               \tag{12}
$$
(12)保两个块内边，以及权
$ac+bd=1/8+hk/2$、$ad+bc=1/8-hk/2$ 的全部四条交叉边。

## 3. 完整 P/N 加权差与普通误差

原形式为
$$
 \mathcal P(X)=\frac12\tau X^3-\frac32(\tau X)\tau X^2+(\tau X)^3,
$$
$$
 N(X)=\frac12\tau((d-F)X^2)-(\tau X)\tau(dX)
      +F(\tau X)^2+\frac14\tau(X\mathsf DX).
$$
全部原节点取同一真实 Gram 行，记其值为 $P_i,N_i$。原 mean
$$
 E_i=\sum_j a_jG_{ij}^2-2(\mathsf Dd)_i-2d_i^2+4Fd_i
$$
始终完整保留。

普遍原 trace 身份是
$$
 \tau N_i=\tau(d^3)-3F\tau(d^2)+4F^3
 +\frac14\operatorname{tr}(\mathsf D^3)
 +\frac12\tau((d-F)E).
                                                               \tag{13}
$$
在(2)的准确 mean 恢复中，由(9)–(13)，
$$
 \frac{\tau N_i}{g^3}
 =\frac32\ell V+M_3+\frac32(v^2-z^2).                 \tag{14}
$$
对原三次，同一 mean 展开给
$$
 \frac{\tau P_i}{g^3}
 =C_{\rm edge}-2\ell^3-9\ell V-2M_3-3J.              \tag{15}
$$
其未取 mean 商的额外项为 $-\frac32\tau(\bar d\,\bar E)$，
而(14)的额外项为 $\frac12\tau((\bar d-\bar F)\bar E)$。
这里 $\bar E=E/g^2$。再将(2)的三个普通恢复误差按有限多项式差商回填，所有差都回到四个真实活动 mean。

用(9)–(12)整理(15)减两倍(14)。为明确最后一次消式的普通乘子，设
$$
 E_{\rm par}=(v-4(1+\eta))^2
   -\eta\left(\frac\Pi4-4\rho+64\right).
$$
若先只用 $\eta=4ABz^2$ 并保 $E_{\rm par}$，全部差正好是
$$
\begin{aligned}
 &C_{\rm edge}-2\ell^3-12\ell V-4M_3-3J-3(v^2-z^2)\\
 &\quad-\{2(1-3\eta)\rho+16\eta v-16\delta^2\}
 =-(v+\delta-7)E_{\rm par}.
\end{aligned}                                                       \tag{16}
$$
式(5)是普通参数身份，所以得到
$$
 \boxed{\frac{\tau(P_i-2N_i)}{g^3}
       =2(1-3\eta)\rho+16\eta v-16(1-\eta)^2
       \quad\bmod I_{\rm mean}.}                    \tag{17}
$$

最后，原 $m=\tau U$ 与全部节点误差给字面关系
$$
 \tau(P_i-2N_i)=\tau C_i-2\tau H_i-2P_w-mE_w,
$$
$$
 C_i=P_i+U_i^3,\quad H_i=N_i+mU_i^2,\quad
 E_w=\tau U^2-2m^2.
                                                               \tag{18}
$$
因此(17)是同一点原条件的普通必要式。不能把四个 $U_i$ 分别取不同根满足各节点。

## 4. S=0 面的完整节点，先不除 h

现在才进入 $S=0$ 的完整商。由(3)，$\eta=z=0,v=4$，
(17)、(18)先给
$$
 \rho=8.                                                \tag{19}
$$
这一来源仅除旧 $g$ 和非零有理常数。完整 mean 已给
$$
 x=g/A,\quad y=g/B,\quad G_{13}=G_{14}=G_{23}=G_{24}=4g.
                                                               \tag{20}
$$

对第一块的实际节点 $i$，令其权为 $a_i$，同块另一权为 $a_j$。
从原完整形式直接得到
$$
 \boxed{
 \frac{P_i}{g^3}=\frac2{a_i^2}+\frac4{a_j^2},\qquad
 \frac{N_i}{g^3}=8+\frac2{a_j^2}-\frac1A.}             \tag{21}
$$
第二块以 $A\mapsto B$ 对应交换。这里所有 $a_i$ 均是旧原权单位。

为追踪(21)的 $N$ 来源，以第一节点为例，归一行是
$(0,A^{-1},4,4)$，同时
$$
 \bar d_j=a_j^{-1}+2,\quad \bar F=3,\quad
 \tau(\bar d\,\bar G_i)=A^{-1}+2a_i^{-1}+12,
$$
$$
 \frac14\tau(\bar G_i\bar{\mathsf D}\bar G_i)=4a_i^{-1}+8.
$$
而
$$
 \frac12\tau((\bar d-\bar F)\bar G_i^2)
       =\frac{1-a_j}{2A^2}+12.
$$
代入同一完整 $N$ 后整理为(21)，没有丢去另一块的循环项。原三次同样由该真实行的三矩得到。

将(21)按四权求和，尚未用(19)时有
$$
 \frac{\tau N_i}{g^3}
 =8+\frac14\left(\frac1{A^2}+\frac1{B^2}\right)-\frac{7\rho}{2}.
$$
由(19)，$1/B=8-1/A$，于是
$$
 \frac{\tau N_i}{g^3}
 =\frac{1-8A-8A^2}{2A^2}.                            \tag{22}
$$
实际 $\tau N$ 仍来自四个原行，不是自由指定的常数。

## 5. 两个真实节点的偶奇原式与 h 条件单位

定义同一权参数
$$
 \xi=4A,\quad r=2h,\quad r^2=1-4\xi,
$$
$$
 \mathsf N=2\xi^2-3\xi+1,\qquad
 \mathsf P=3-6\xi,\qquad
 \mathsf T=2-4\xi-\xi^2.
                                                               \tag{23}
$$
(21)、(22)准确给两个节点
$$
 \bar N_{\pm}=\frac{\mathsf N\pm r}{4A^2},\qquad
 \bar P_{\pm}=\frac{\mathsf P\pm r}{4A^2},\qquad
 \overline{\tau N}=\frac{\mathsf T}{4A^2}.
                                                               \tag{24}
$$
标签正负只是同一实际 $a,b$ 两点的交换；两个同时保留。

原节点消去 $m$ 的普遍普通来源为
$$
\begin{aligned}
 S_i:=2N_i^3-(\tau N)P_i^2
 ={}&2H_i(N_i^2-mU_i^2N_i+m^2U_i^4)\\
 &-(\tau H-mE_w)U_i^6-(\tau N)C_i(P_i-U_i^3).
\end{aligned}                                                       \tag{25}
$$
所以
$$
 C_\pm:=\frac{64A^6}{g^9}S_\pm
 =2(\mathsf N\pm r)^3-\mathsf T(\mathsf P\pm r)^2
 =E\pm r O
                                                               \tag{26}
$$
有两个真实原节点的普通标签。只用了旧 $A,g$ 逆。

令 $R=1-4\xi$。两个系数完整为
$$
 E=2\mathsf N^3+6\mathsf N R-\mathsf T(\mathsf P^2+R),\qquad
 O=6\mathsf N^2+2R-2\mathsf T\mathsf P.
                                                               \tag{27}
$$
$E=(C_++C_-)/2$，$rO=(C_+-C_-)/2$；还没有反演 $r$。

在 $r=0$ 商，$\xi=1/4$，直接有
$$
 E(1/4)=-\frac{513}{256}\ne0.                         \tag{28}
$$
更强地，令普通差商
$$
 E_1(\xi)=\frac{E(\xi)-E(1/4)}{\xi-1/4}\in\mathbf Q[\xi].
$$
因 $\xi-1/4=-r^2/4$，未取节点商的身份是
$$
 E=-\frac{513}{256}-\frac{r^2}{4}E_1.
                                                               \tag{29}
$$
故在完整节点商中 $r$ 具有普通逆。这一步支付的是当前 $S=0$ 条件图里的 $h$，绝不外推本篇一般 $S\ne0$ 分量。

## 6. 两个低次原多项式与完整模5证书

定义
$$
 F_4=6\xi^4-21\xi^3+9\xi^2+\xi-1,
$$
$$
 H_6=8\xi^6-60\xi^4+82\xi^3-57\xi^2+21\xi-3.
                                                               \tag{30}
$$
逐项展开(27)有准确普通身份
$$
 O=4F_4,\qquad E-2\mathsf P F_4=2H_6.                 \tag{31}
$$
由(26)、(29)，两式都回到原节点理想，保 $r^2$ 的厚度，没有把 $rO=0$ 直接擅自约去未付 $r$。

以下是完整纸面 Euclid 证书，没有运行程序。模5设
$$
 f=\overline F_4=\xi^4+4\xi^3+4\xi^2+\xi+4,
$$
$$
 h_6=\overline H_6=3\xi^6+2\xi^3+3\xi^2+\xi+2,\qquad
 g_3=\xi^3+3\xi^2+\xi+1.
$$
逐项普通乘回：
$$
 h_6=(3\xi^2+3\xi+1)f+3g_3,
$$
$$
 f=(\xi+1)g_3+(4\xi+3),
$$
$$
 g_3=(4\xi^2+4\xi+1)(4\xi+3)+3.
                                                               \tag{32}
$$
末常数3在 $\mathbf F_5$ 非零，故两式模5互素。原最高系数6、8都是5-adic单位，完整次数4、6没有下降。

因此固定的 $10\times10$ QQ Sylvester 矩阵行列式非零；其普遍伴随给
$$
 A(\xi)F_4+B(\xi)H_6=1
 \quad(A,B\in\mathbf Q[\xi]).
                                                               \tag{33}
$$
这里用(32)证明该准确 QQ 常数非零，随后由普通伴随定义(33)；没有把模空性未经说明直接升级为 QQ 原图空，也没有声称机器展开了两个大乘子。

把(33)经(31)、(26)、(29)、(19)、(2)逐项回填，得到整个
$\alpha=\beta,\ S=0$ 原条件商的单位理想。所有分母都是已付原单位或本支有完整普通证书的 $r$，所以回填没有丢任何厚度。

## 7. 本分量新增 S 单位及后继准确两参数关系

由第6节，只在当前 $\alpha=\beta$ 分量，
$$
 \boxed{S\in\mathcal A^\times.}                       \tag{34}
$$
结合(3)、(6)，
$$
 \eta,\quad 1-\eta\in\mathcal A^\times.                \tag{35}
$$
没有支付 $h,k,1-3\eta$。

因此(17)可以只除已付 $8\eta$ 来恢复
$$
 v=\frac{8(1-\eta)^2-(1-3\eta)\rho}{8\eta}.
                                                               \tag{36}
$$
同一个原权恒等式(5)给
$$
 \Pi=\frac4\eta\{v-4(1+\eta)\}^2+16\rho-256.
                                                               \tag{37}
$$
这保 $\rho$、$1-3\eta$ 的所有零面。原 $A,B$ 仍是同一个二次
$$
 Z^2-\frac{\rho}{\Pi}Z+\frac1\Pi=0
$$
的两个实际根；$\Pi$ 及 $\rho^2-4\Pi=\Delta^2/(A^2B^2)$ 是旧单位，不选择嵌入、不把两个根独立另配。$h^2=1/4-4A$、$k^2=1/4-4B$ 及 $4hkz=v-4(1+\eta)$ 也继续完整保留，$h,k$ 并未因此成为单位。

(36)、(37)是新的同点必要恢复接口，尚未声明所有实际原权/Gram 的充分分类。剩下四个完整节点、零点 $N_w$、原物理五次及 rank 条件必须继续；本篇不以必要参数商的有限性或几何图形替代全原排除。

全部推导为普通有限恒等式和显示的纸面模5 Euclid，无 CAS、试算、因子搜索或旧源续算。
