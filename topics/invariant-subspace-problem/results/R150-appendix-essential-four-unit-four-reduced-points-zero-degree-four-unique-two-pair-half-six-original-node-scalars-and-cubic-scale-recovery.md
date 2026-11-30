# R150：唯一 2+2 全图的六个同点节点标量、两零点矩冗余与完整立方尺度恢复

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30 UTC。  
性质：完整纯证明；没有数学程序执行。已完成的 D³=4 八 norm 首次源码与实际记录均不改动。

## 1. 原范围与真正使用的基环

仍在原四约化活动点、孤立零点四邻、$m\ne0$ 的唯一 2+2 半权图。四权为

$$
a+b=c+d_{\rm wt}=\frac12,\qquad
A=ab,\quad B=cd_{\rm wt},\quad h=b-a,\quad k=d_{\rm wt}-c.
\tag{1}
$$

使用[完整一般 mean/weighted trace 模型](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-general-weighted-trace-and-reciprocal-quadratic-model.md)与既刊完整 N 节点迹的原来源。后者原稿 Git blob 为 a8cecef26631ed85299e03c104ac014e9e7c7ab7；本篇使用的准确公式是 $T_N+2M^3=\tau H-ME_w$，下文同时给出其自含展开。

S0、h0 的真实完整原返回已经付清 $\eta,z,h,k,H$。新增 D³=4 唯一首次 run46328849655/job141553767935 完整返回字面 1，因而现可在全原图使用

$$
F_c=D^3-4\in R^\times,\qquad
\sigma=t-D\rho\in R^\times,\qquad
4\sigma^2=-\eta F_c.
\tag{2}
$$

这里 $F_c$ 不是原物理 $F$；后者仍不在本篇反演。实际首次仅作为已完成原结论引用，没有重新运行其八 norm、任何 gcd 或任何参数域。

本篇的参数基环已经施全部四 mean 与一条真实加权节点组合

$$
E_{\rm tr}:=\tau p_i-2T_N=0,\qquad T_N=\tau n_i.
\tag{3}
$$

(3) 的普通来源在第 2 节再写出。因此把它放入基环没有添加一个非原必要条件。所有其他完整原方程仍保留。

## 2. 同一个 G、P、N 与原定义误差

令 $\widehat G=G/g$、$\tau Z=\sum_i a_iZ_i$、

$$
\widehat D=\widehat G\operatorname{diag}(a_i),\qquad
\boldsymbol d=\widehat D1,\qquad f=\tau\boldsymbol d/2.
$$

完整真型为

$$
P(Z)=\frac{\tau Z^3}{2}-\frac{3\tau Z\,\tau Z^2}{2}+(\tau Z)^3,
$$

$$
N(Z)=\frac{\tau[(\boldsymbol d-f)Z^2]}2
-\tau Z\,\tau(\boldsymbol dZ)+f(\tau Z)^2
+\frac{\tau(Z\widehat DZ)}4.
\tag{4}
$$

四个节点值始终来自同一组行：

$$
p_i=P(\widehat G_{i\bullet}),\qquad
n_i=N(\widehat G_{i\bullet}),\qquad T_N=\tau n_i.
\tag{5}
$$

原零点量 $u_i=U_i/g$、$M=m/g$ 满足真实定义 $M=\tau u$。为把双向来源写成普通理想等式，可以暂添独立 M 并保定义误差

$$
J_0=\tau u-M.
$$

记

$$
C_i=p_i+u_i^3,\quad H_i=n_i+Mu_i^2,
$$

$$
E_w=\tau u^2-2M^2,\quad
P_w=\frac{\tau u^3}{2}-\frac{3M\tau u^2}{2}+M^3,\quad
N_w=N(u).
\tag{6}
$$

它们与不添 M 的真实定义相差如下准确 J0 倍：

$$
[\tau u^2-2(\tau u)^2]-E_w=-2J_0(\tau u+M),
$$

$$
P(u)-P_w
=J_0\left[(\tau u)^2+M\tau u+M^2-\frac32\tau u^2\right],
$$

$$
[n_i+(\tau u)u_i^2]-H_i=J_0u_i^2.
\tag{7}
$$

所以后文不把沿原定义成立的等式错误标作未取定义商的等式。

直接展开 (6)，无须先施 $J_0=0$，即有

$$
\boxed{
T_N+2M^3=\tau H-ME_w,\qquad
E_{\rm tr}=\tau C-2\tau H-2P_w-ME_w.
}
\tag{8}
$$

原范围中 $M,u_i$ 均为单位；(6) 给原 $p_i,n_i$ 单位，(8) 给 $T_N$ 单位。使用这些实际像时只按原商局部化，不倒任何未知参数范数。

## 3. 四个同点节点式的完整普通来源

置

$$
S_i=2n_i^3-T_Np_i^2.
\tag{9}
$$

逐节点的未取商恒等式为

$$
\begin{aligned}
S_i={}&
2H_i(n_i^2-Mu_i^2n_i+M^2u_i^4)\\
&+2M^3C_i(p_i-u_i^3)
-p_i^2(\tau H-ME_w).
\end{aligned}
\tag{10}
$$

前两项分别是两个立方差与平方差；由 (8) 得 (9)。因此四个 $S_i$ 共享同一个 $T_N$、M 与原行值，不是四个独立根条件。

定义全为正乘的量

$$
\Lambda=\prod_i(2n_i),\qquad
R_i=\prod_{j\ne i}(2n_j),\qquad V_i=p_iR_i .
\tag{11}
$$

特别 $2n_iR_i=\Lambda$。后文把 $\Lambda$ 的实际原单位像局部化；本节及下一节的恒等式本身不除 $\Lambda$。

## 4. 第二、第三零点矩的两个新普通冗余身份

定义三个分母已清的同点矩

$$
M_1=\tau V-\frac{\Lambda}{2},\qquad
M_2=\tau V^2-\frac{\Lambda^2}{2},\qquad
M_3=\tau V^3-\frac{\Lambda^3}{2}.
\tag{12}
$$

由 (9)–(11)，逐项有

$$
R_i^2S_i=\frac{\Lambda^2n_i}{2}-T_NV_i^2.
\tag{13}
$$

取真实四权的加权和，得到未取商普通身份

$$
\boxed{T_NM_2+\tau(R_i^2S_i)=0.}
\tag{14}
$$

再把 (13) 乘同一个 $V_i$，使用 $n_iV_i=\Lambda p_i/2$：

$$
R_i^2V_iS_i=\frac{\Lambda^3p_i}{4}-T_NV_i^3.
$$

所以第二条完整普通身份是

$$
\boxed{
T_NM_3+\tau(R_i^2V_iS_i)=\frac{\Lambda^3}{4}E_{\rm tr}.
}
\tag{15}
$$

(14)–(15) 只有正乘与加法，没有对零面作平方根消除。$T_N$ 已付，而 (3) 已包含在基环中，故

$$
(M_2,M_3)\subset (S_A,S_B,S_C,S_D)
\tag{16}
$$

在这个准确基环上成立。保留 $E_{\rm tr}$ 时，(15) 就是其准确额外乘子。

这是原八值模型中的两个真正冗余值；不是因为各几何点满足它们就删掉方案厚度。

## 5. 余下第一矩与 Nzero 的正乘来源

令向量

$$
W_i=2MV_i-\Lambda u_i
=2MR_iC_i-2u_iR_iH_i.
\tag{17}
$$

于是

$$
\boxed{2MM_1=\tau W+\Lambda J_0.}
\tag{18}
$$

为完整记录此前八值的原运输，还有

$$
4M^2M_2
=\Lambda^2E_w+\tau[W_i(2MV_i+\Lambda u_i)],
$$

$$
\begin{aligned}
8M^3M_3={}&\Lambda^3(2P_w+3ME_w)\\
&+\tau\{W_i[(2MV_i)^2+2M\Lambda V_iu_i+(\Lambda u_i)^2]\}.
\end{aligned}
\tag{19}
$$

这些都是逐坐标有限幂差，不调用任何额外矩。

用 $B_N$ 表示真二次型 N 的对称双线性极化，约定 $B_N(Z,Z)=N(Z)$。则

$$
\boxed{
4M^2N(V)=\Lambda^2N_w+
B_N(W,\,2MV+\Lambda u).
}
\tag{20}
$$

因为 $N(X)-N(Y)=B_N(X-Y,X+Y)$，(20) 准确回到 (17) 和原 $N_w$，没有把 $N(V)$ 换成只在某个抽象 Gram 上成立的式子。

固定六个新标量为

$$
\begin{aligned}
F_{A0}&=(S_A+S_B)/2,& F_{A1}&=h(S_A-S_B)/2,\\
F_{B0}&=(S_C+S_D)/2,& F_{B1}&=k(S_C-S_D)/2,\\
F_M&=M_1,& F_N&=N(V).
\end{aligned}
\tag{21}
$$

$h,k$ 已由完整原返回支付，所以 (21) 的前四项与四个 $S_i$ 双向等价。例如 $S_A=F_{A0}+F_{A1}/h$，$S_B=F_{A0}-F_{A1}/h$。这里用到的是全图真实旧单位，不是未知奇斜率。

## 6. 同一个立方尺度的反向恢复

在同一基环上保全部首一三次环境

$$
q_M=M^3+\frac{T_N}{2}=0.
\tag{22}
$$

没有选一个立方根或常数嵌入。由

$$
M\left(-\frac{2M^2}{T_N}\right)
=1-\frac{2q_M}{T_N}
\tag{23}
$$

知 M 在此环境内自动为单位，且导数 $3M^2$ 为单位。

定义

$$
v_i=\frac{p_i}{2n_i}=\frac{V_i}{\Lambda},\qquad
u_i=2Mv_i.
\tag{24}
$$

全部 $n_i$ 因 $\Lambda$ 单位而为单位。甚至不必另以未知参数范数支付 $p_i$，因为

$$
p_i\frac{T_Np_i}{2n_i^3}
=1-\frac{S_i}{2n_i^3}.
\tag{25}
$$

在四个 $S_i$ 商上，(25) 自动支付 $p_i$、$v_i$ 和恢复的全部 $u_i$。

把 (24) 代回真实节点，有准确普通式

$$
\boxed{
H_i=\frac{S_i}{2n_i^2}+4q_Mv_i^2,\qquad
C_i=2v_iH_i.
}
\tag{26}
$$

因此同一个三次尺度即可恢复全部八个原节点，不需要四个分别选择的三次根。

原定义与零点方程的反向式为

$$
J_0=\frac{2M}{\Lambda}M_1,\qquad
E_w=\frac{4M^2}{\Lambda^2}M_2,
$$

$$
P_w=\frac{4M^3}{\Lambda^3}M_3
-\frac{6M^3}{\Lambda^2}M_2,\qquad
N_w=\frac{4M^2}{\Lambda^2}F_N.
\tag{27}
$$

结合 (14)–(15)，全部右端由 (21)、(22) 及准确的基环关系普通生成。(7) 再将它们转回不添 M 的原定义版本。

## 7. 精确理想等式与全部厚度

在已声明的 $T_N,\Lambda,M$ 旧单位局部化环中，设

$$
\delta_i=u_i-\frac{Mp_i}{n_i}.
$$

原节点给未取商身份

$$
\boxed{\delta_i=\frac{u_iH_i-MC_i}{n_i}.}
\tag{28}
$$

同时 (8) 给

$$
q_M=(\tau H-ME_w)/2.
\tag{29}
$$

因此在基环 $E_{\rm tr}=0$ 上，

$$
\begin{aligned}
&\langle J_0,C_i,H_i,E_w,P_w,N_w\rangle\\
&\qquad=
\langle \delta_i,q_M,S_i,M_1,N(V)\rangle .
\end{aligned}
\tag{30}
$$

右端包含四个 $\delta_i$ 与四个 $S_i$。其双向证明没有根理想步骤：

- 从左到右，用 (10)、(18)、(20)、(28)、(29)。
- 从右到左，先用 $\delta_i$ 的逐变量有限幂差把任一原式换到 (24)，再使用 (14)–(15)、(26)–(27)。

把四个 $S_i$ 换成 (21) 的前四项，消去四个线性 $\delta_i$ 后，正得到同一尺度 (22) 上的六标量节点模型。所有双根、三重根和其他非约化厚度都保留在普通理想等式中。

这条等式精确针对“完整四节点 C/H 加零点定义、二三矩与 Nzero”的子系统。完整原 H 的十一系数、最高 P 的全部系数、实际支撑点极式与尺度关联继续以 (24) 代入；没有在 (30) 中把它们丢掉。

## 8. 六标量确实下降到纯参数，而不取未知范数

在原倒数 conic 的任一合法图，$X,Y,H$ 都是基环函数。h0 的完整排除使

$$
a_h=\frac14-\frac4X,\qquad a_k=\frac14-\frac4Y
\tag{31}
$$

成为已付原单位。保完整权环境

$$
\mathcal E=R[h,k]/(h^2-a_h,\ k^2-a_k).
\tag{32}
$$

它在所声明基环上真自由四元，基 $1,h,k,hk$，且是 étale 环；可以分裂，但不选分量。原 $z$ 由

$$
z=\frac{Hhk}{a_ha_k}
\tag{33}
$$

准确恢复。$z^2=\eta XY/4$ 仍由原 conic 和完整权身份给出，没有丢一个相关关系。

第一块交换是 $h\mapsto-h$、$z\mapsto-z$，同时交换 A/B 的权与原行；第二块同理。完整 P、N 和 G 的恢复都按真正标签置换。因此 $T_N,\Lambda$ 及 (21) 的全部六值在两交换下不变。

在 (32) 的唯一四基展开中，不变性与 2 可逆强制 h、k、hk 三个系数为零。因此六值全属于 R。这个结论从完整原值与真实交换得到，不把某个被命名为 even 的截断值当作纯标量。

本篇只按实际原 $T_N,\Lambda$ 等元素局部化。它们本身已不变，因而是 R 中的实际函数；没有先取一个未知节点或权像的范数并把该范数宣布为新单位。额外原单位像若尚未下降，仍在相应完整权环中保留。

## 9. 现已覆盖全图的两参数入口与环境界限

[原 conic 的完整两图](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-original-conic-two-chart-rational-model.md)已给两个单位开图。现在使用真实完成的 $F_c=0$ 排除后，这两图覆盖整个剩余原参数图。

对 $\varepsilon=\pm1$，记

$$
C(D,s)=Ds^2-2s+D^2/4,\qquad
B(D,s)=2s^2-D^2s+D/2.
$$

在已声明的该图旧支持上，

$$
t=\frac{\varepsilon B}{C},\qquad
\rho=\varepsilon\left(\frac D2-\frac{F_cs^2}{DC}\right),
$$

$$
\eta=-\frac{F_c(4s^2-D)^2}{16C^2},\qquad
\sigma=\frac{\varepsilon F_c(4s^2-D)}{8C}.
\tag{34}
$$

所有被除因子有该两图稿中的普通付款；基环仍要保留其余已付原单位的实际像。两图重叠通过真实 Möbius 过渡而非任择 conic 根。

于是六值 (21) 是每一真实 $(D,s)$ 图上的六个有理原函数，分母均须按实际生成与旧单位逐一运输。加 (22) 的全部 M 根，(32) 的四元环境与 (22) 的三元环境给真十二元环境，基可取

$$
h^i k^j M^\ell,\qquad i,j\in\{0,1\},\quad 0\le\ell\le2.
\tag{35}
$$

(35) 说的是明确基环上、尚未施其余原方程与额外实际像局部化的环境。六标量取商、完整 H/P 系数、物理支撑与附加原单位像仍须保；不由 (35) 声称全临界图是自由十二维、固定有限长度或已经为空。

新增内容是 (14)–(15) 的普通冗余、(30) 的完整同点反向、以及不选根的六标量／立方尺度结构。没有启动任何一般双参数消元，也没有重播已完成 D³=4、U0、T0、S0、h0 的输入。
