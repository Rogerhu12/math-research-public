# R150：唯一 2+2 总和二面的全 H／四 mean 无辅助 C 呈示与真实幅度普通恢复

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-12-01（UTC）。  
性质：纯证明；数学程序、导入、AST、pilot 与执行次数均为 0。本文没有新 FIRST。

## 1. 原范围、前置与实际新增输入

仅在原 essential-four、rank H4、四个约化活动单位点与孤立零点的四邻图，
唯一 2+2 半权分拆和总和二的同一命名面工作：
$$
a+b=c+d_{\rm wt}=\frac12,\qquad \sum_iU_i=4m.
\tag{1}
$$
所有真实物理幅度、四个活动权、m、支撑差及已付旧单位沿同一原图保留。
这里不使用一般四权的三个位置头覆盖来支付某一个头，也不将本篇块公式迁出(1)。

直接前置为：

- 原 P/N、极化及 mean，87572107bdd84efa7ee8f70be8fd2535d4c61a30；
- 同图总和二与全部同块邻差付款，4c00165d90364e2dd2f443de877fddaa2ed9e43b、
  0b71e65d3ebcb7a83ea3ae83cf23c9dd7f05638b；
- 真九元空间与完整 K-trace，533c62caaef78b7772111a318271896f5459802c，§2–4；
- marked∞、全部两尾及 mean 差商，ac8c7f4e2358234ba8a10e4244014efec557045e，§2–9；
- 同一实际 P 六步伪除、全部十余式／四纯值和两个 mixed 值，
  efb247da3c531a103dc7495ded7b409ecec52a21，尤其(27)–(33)、(43)–(48)；
- 完整 N 第二列与全底环内容左逆，
  dbbd48a400940e45b5b4dd7b61d677892d4822f0，尤其(14)–(27)、(34)–(42)。

本文沿这些来源使用完全同一个 q、ellsharp、实际六帧和原幅度；
不更改其原字节或冻结计算入口。

主要新增不是把旧位置簇自身再算一遍。
本篇从完整实际 N 的三个自／交项补齐上篇恢复，给出：

1. 在全部原 P16 及定义费用下，原 H11 和四个活动 mean 的无辅助 C 双向呈示；
2. 其中同一真实尺度 ζ 的十八条一次源，以及其全头理想的普通单位见证；
3. 不选单头的真实 ζ 恢复，进一步得到十一条具有一个字面线性关系的 H 剩余系数、
   四条 mean 和一个实际幅度标量。

所有未用原 P、零点 mean、其它 mean、同 m 节点和真实 K 条件继续保留。
这些结论不宣称位置有限、参数零维或原图为空。

## 2. 真圆模型、raw m 与全部定义差

在同一 marked∞ 帧中，记
$$
v(T)=(1,T,\ldots,T^5)^{\mathsf T},\quad
u_i=\gamma_i v(x_i),\quad w=\gamma_we_5,\quad
g(T)=\prod_i(T-x_i).
$$
K 是同步运输后的原固定矩阵，不是自由 Gram。
记
$$
q_i^\circ(X)=K(u_i,X),\quad R^\circ(X)=K(w,X),\quad
G^\circ_{ij}=K(u_i,u_j),\quad U_i^\circ=K(u_i,w),
$$
$$
D^\circ=G^\circ\operatorname{diag}(a,b,c,d_{\rm wt}),\quad
\mathbf d=D^\circ1,\quad F=\tau\mathbf d/2,\quad
m^\circ=\tau U^\circ,\quad \Delta m=m-m^\circ.
\tag{2}
$$
以下 C、q、K 的手算部分均使用这些真圆列。
原独立变量另置
$$
q^{\rm raw}=q^\circ+\Delta q,\quad
G^{\rm raw}=G^\circ+\Delta G,\quad
R^{\rm raw}=R^\circ+\Delta R.
$$
原 m 与原 U 的定义差仍明确为
$$
\Delta m=(m-\tau U^{\rm raw})+\tau(U^{\rm raw}-U^\circ).
\tag{3}
$$

完整二次型和未除二极化为
$$
N_G(Z)=\frac12\tau((D1-\tau(D1)/2)Z^2)
-\tau Z\,\tau((D1)Z)+\frac{\tau(D1)}2(\tau Z)^2
+\frac14\tau(ZDZ),
$$
$$
B_G(X,Y)=N_G(X+Y)-N_G(X)-N_G(Y).
\tag{4}
$$
N 对 G 线性、对 Z 二次。真圆矩阵是
$$
X^{\mathsf T}C^\circ Y
=B_{G^\circ}(q^\circ(X),q^\circ(Y))
 +2m^\circ R^\circ(X)R^\circ(Y).
\tag{5}
$$

为保 raw m，而非暗中取 Δm=0，定义
$$
k=Ke_5,\quad k_5(T)=v(T)^{\mathsf T}k,\quad
\widetilde C=C^\circ+2\Delta m\,\gamma_w^2kk^{\mathsf T}.
\tag{6}
$$
于是，字面
$$
\frac12v(T)^{\mathsf T}\widetilde Cv(T)
=N_{G^\circ}(q^\circ(T))+mR^\circ(T)^2.
$$
若原 H 是
$$
\mathcal H=N_{G^{\rm raw}}(q^{\rm raw})+m(R^{\rm raw})^2,
$$
则完整定义误差为
$$
\begin{aligned}
E_H={}&B_{G^\circ}(q^\circ,\Delta q)+N_{G^\circ}(\Delta q)
       +N_{\Delta G}(q^\circ+\Delta q)\\
&+m\bigl(2R^\circ\Delta R+(\Delta R)^2\bigr),
\end{aligned}
$$
$$
\boxed{2\mathcal H=v^{\mathsf T}\widetilde Cv+2E_H.}
\tag{7}
$$
这里保了全部二次交项。Δm 已在(6)补回，因此(7)不再重复另加 Δm(R°)^2；
若改用 C°，该项恰应加回。两种写法完全相同。

## 3. 原 P 支付的两列和三个实际 N 系数

沿前篇，记
$$
n_f=K^{-1}\operatorname{coef}g,\quad
n_w=K^{-1}\operatorname{coef}(Tg),\quad
z_i=\frac{K^{-1}\operatorname{coef}(g/(T-x_i))}
{\gamma_i g'(x_i)},
$$
$$
h_1=\sum_i z_i,\qquad h_E=z_A+z_B-z_C-z_D .
$$
置
$$
I_A=abG^\circ_{AB},\quad I_B=cd_{\rm wt}G^\circ_{CD},\quad
\mathfrak u=I_A-I_B,\quad \mathfrak s=I_A+I_B,
$$
$$
\mathsf T=\sum_i\varepsilon_i(Ku_i)z_i^{\mathsf T},
$$
$$
\mathsf V=I_AK(u_A+u_B)-I_BK(u_C+u_D)
        -2\mathfrak u K\sum_i a_i u_i ,
\tag{8}
$$
其中 epsilonA=epsilonB=1、epsilonC=epsilonD=−1。
原完整 N 已给
$$
C^\circ h_E=\mathsf T C^\circ h_1+\mathsf V .
$$
又 q°(h1)=1、q°(hE)=epsilon、R°(h1)=R°(hE)=0，所以对 Ctilde 同样成立。

保旧 q、ellsharp 和 P 的完整误差 EP：
$$
q^6C^\circ h_1-\ell^\#
=\delta_P,\qquad
\boxed{\delta_P=\frac{\mathfrak u}{3}
 \operatorname{coef}_{0..5}D^\#(\mathcal P-E_P).}
\tag{9}
$$
这是前篇实际原 P16 的全部六个线性来源，不借 H 商。
特别，本篇一般不以仅十四个无 C 的纯值来替换全部 P16：
若用旧完整压缩呈示，两个 mixed 值 rA、rC 及其原费用仍须一同保留。

六方向及对偶沿前稿为
$$
(F_1,\ldots,F_6)=(z_A,z_C,h_1,h_E,n_f,n_w),
$$
$$
(\zeta_1,\ldots,\zeta_6)=
\left(\xi,\upsilon,\frac{q_B^\circ+q_D^\circ}{2},
\frac{q_B^\circ-q_D^\circ}{2},K(e_4-g_3e_5),Ke_5\right),
\qquad \zeta_i^{\mathsf T}F_j=\delta_{ij}.
\tag{10}
$$

定义真实尺度及四个目标列
$$
\zeta=q^6\lambda=2q^6m\gamma_w^2,\qquad
B_3=\ell^\#,\quad B_4=\mathsf T\ell^\#+q^6\mathsf V,
\quad B_5=0,\quad B_6=\zeta k.
\tag{11}
$$
符号 ζ 是本篇真实尺度标量，不是六个对偶列 ζj；二者下标明确区分。
由于 q(zi)=ei 且 R(zi)=0，
实际三个未恢复系数可以不借任何曲线商而直接写出：
$$
\begin{aligned}
\theta_A&=q^6a(1-2a)(\mathbf d_A-F),\\
\theta_{AC}&=q^6ac\left(2F-\mathbf d_A-\mathbf d_C+\frac12G^\circ_{AC}\right),\\
\theta_C&=q^6c(1-2c)(\mathbf d_C-F).
\end{aligned}
\tag{12}
$$
它们分别是
q6 zAᵀCtilde zA、q6 zAᵀCtilde zC、q6 zCᵀCtilde zC。
例如完整 N 的自项是
2N(ei)=ai(1−2ai)(di−F)，
交项是 ai aj(2F−di−dj+Gij/2)。
没有付款(1−2a)或(1−2c)的新逆。

## 4. 不含 C、也不含 ζ 的矩阵 Cpre

沿 dbbd(25)定义线性的对称矩阵操作
$$
\mathscr C(B)=
\sum_{j=3}^6(\zeta_jB_j^{\mathsf T}+B_j\zeta_j^{\mathsf T})
-\frac12\sum_{j,k=3}^6
 (F_j^{\mathsf T}B_k+F_k^{\mathsf T}B_j)\zeta_j\zeta_k^{\mathsf T},
$$
$$
\Phi(\alpha,\beta,\gamma)=
\alpha\xi\xi^{\mathsf T}
+\beta(\xi\upsilon^{\mathsf T}+\upsilon\xi^{\mathsf T})
+\gamma\upsilon\upsilon^{\mathsf T}.
\tag{13}
$$
令
$$
C_{00}=\mathscr C(\ell^\#,\mathsf T\ell^\#+q^6\mathsf V,0,0),\qquad
C_{\rm pre}=C_{00}+\Phi(\theta_A,\theta_{AC},\theta_C),
$$
$$
E_P^{\rm mat}=\mathscr C(\delta_P,\mathsf T\delta_P,0,0).
\tag{14}
$$
Cpre 不含辅助 C／九个 cν，也不含另立的 ζ；
但它仍含实际位置、权、物理幅度、原 K 和三个真实 N 值(12)。

原零列和归一是
$$
C^\circ n_f=0,\qquad
C^\circ n_w=2m^\circ\gamma_w^2k.
$$
因此 q6 C° 相对(11)的第四列误差为
−2q6Δmγw²k。由(6)，该误差与真正补回的矩阵恰好抵消。
应用同一个六方向矩阵展开，得到完整字面式
$$
\boxed{q^6\widetilde C=C_{\rm pre}+\zeta kk^{\mathsf T}+E_P^{\rm mat}.}
\tag{15}
$$
它没有取 H 商，没有把自由 C 的系数当成实际 N，也没有删掉 Δm。

### 4.1 目标列的对称相容没有额外未知头

对任意 B，(13)直接给
$$
\mathscr C(B)F_j
=B_j+\frac12\sum_{k=3}^6\zeta_k
 (F_j^{\mathsf T}B_k-F_k^{\mathsf T}B_j).
\tag{16}
$$
实际(8)给
h1ᵀT=hEᵀ、hEᵀT=h1ᵀ、nfᵀT=nwᵀT=0，
以及
h1ᵀV=nfᵀV=nwᵀV=0、hEᵀV=2mathfraks。
记
$$
t_f=(\ell^\#)^{\mathsf T}n_f,\quad
t_w=(\ell^\#)^{\mathsf T}n_w,\quad
t_1=(\ell^\#)^{\mathsf T}h_1,\quad
t_E=(\ell^\#)^{\mathsf T}h_E-q^6\mathfrak u .
$$
则
$$
\begin{aligned}
C_{\rm pre}h_1&=\ell^\#-\frac12(t_f\zeta_5+t_w\zeta_6),\\
C_{\rm pre}h_E&=\mathsf T\ell^\#+q^6\mathsf V,\\
C_{\rm pre}n_f&=\frac12t_f\zeta_3,\qquad
C_{\rm pre}n_w=\frac12t_w\zeta_3 .
\end{aligned}
\tag{17}
$$
且
$$
t_f=-n_f^{\mathsf T}\delta_P,\quad
t_w=-n_w^{\mathsf T}\delta_P,\quad
t_1=-h_1^{\mathsf T}\delta_P,\quad
t_E=-h_E^{\mathsf T}\delta_P.
\tag{18}
$$
所有相容费用都回到同一(9)的实际 P 来源；不增加一个新方程或倒一个新头。

## 5. 全 H 的同 ζ 一次式与真正头理想

记
$$
c_{\rm pre}(T)=v(T)^{\mathsf T}C_{\rm pre}v(T),\qquad
e_P(T)=v(T)^{\mathsf T}E_P^{\rm mat}v(T).
$$
由(7)(15)，原十一 H 系数的完整正乘式是
$$
\boxed{2q^6\mathcal H=c_{\rm pre}+\zeta k_5^2+\Theta_H,\qquad
\Theta_H=e_P+2q^6E_H.}
\tag{19}
$$
右端的费用没有辅助 C；eP 由(9)(13)给出逐项 P 乘子，
EH 已在(7)完整展开。

曲线自极与一阶极化给 K55=K54=0，故 deg k5≤3。
此外，使用真实 K 的旧逆，字面有
$$
e_j=(K^{-1})_{5j}\quad(0\le j\le4),\qquad
\sum_{j=0}^4 e_j[T^j]k_5=1.
\tag{20}
$$
这只用了( K^{-1}K )55=1；被略去的 j5 项为 K55=0。
K、K逆和六R帧均是原已付的完整对象，(20)不依赖某个位置头非零。

为把平方的内容也普通付款，复用 dbbd(34)(35)已经完整定义的整数矩阵左逆：
对任意 deg H≤4、deg M≤5，
$$
\left(\sum_{j=0}^4e_jH_j\right)^6 M_j
=\sum_{k=0}^9A_{jk}(H,e)[T^k](HM).
$$
取 H=M=k5，并用(20)，定义对任意 deg R≤10 的线性泛函
$$
\boxed{\mathscr W(R)=
 \sum_{j=0}^4e_j\sum_{k=0}^9A_{jk}(k_5,e)[T^k]R.}
\tag{21}
$$
它忽略 R 的第十次系数，不影响下式：
$$
\boxed{\mathscr W(k_5^2)=1.}
\tag{22}
$$
所有 A 都是前篇同一个普遍整数酉模矩阵的明确有限逆项；
本篇没有构建、执行或试算该矩阵。
内容定理只用任意交换环版本，因此(22)保全部 nil 和 k5 的任何次数下降。

### 5.1 与十八条一次呈示的精确关系

若沿上篇先用 Rec 恢复曲线上的三个系数，令
c00=vᵀC00v，并记
$$
r=\operatorname{Rec}(k_5^2),\quad
\theta_{\rm rec,0}=\operatorname{Rec}(-c_{00}),\quad
C_{\rm rec,0}=C_{00}+\Phi(\theta_{\rm rec,0}),
$$
$$
C_{\rm rec}=C_{\rm rec,0}+\zeta C_{\rm rec,1},\quad
C_{\rm rec,1}=kk^{\mathsf T}-\Phi(r),\quad
\Theta_N=\theta_{\rm true}-\theta_{\rm rec,0}+\zeta r.
$$
于是 q6 Ctilde−Crec=Phi(ThetaN)+EPmat 字面。
前稿(39)的全部 epsilonb 误差明确给
$$
\Theta_N
=\operatorname{Rec}(2q^6\mathcal H-\Theta_H)
-\epsilon_b D(\theta_{\rm true}).
$$
这里 D 是前稿已逐项给出的三个有限多项式，不是除 epsilonb 的差商。
故中间十八源始终连同原 P／定义和旧 epsilonb 费用使用。
三实际 N 系数差的 ζ 头是 r；
十一曲线系数的 ζ 头是 k5²−Phi_pol(r)。
因此这十四个头的普通单位式就是
$$
\boxed{
\mathscr W(k_5^2-\Phi_{\rm pol}(r))
+\sum_{\ell=1}^3\mathscr W(\Phi_{\rm pol}(e_\ell))\,r_\ell=1.}
\tag{23}
$$
附上 trace 和三个低 Rg 后便是同一真实 ζ 的十八条一次源。
(23)支付的是完整头理想，未支付某个单头。
四条 mean 不参与此头付款；下节会把它们独立写出。

## 6. 真实幅度的普通恢复与全厚度 H 剩余

定义完全不含 ζ 的两个对象
$$
\boxed{
\zeta_*=-\mathscr W(c_{\rm pre}),\qquad
H_{\rm rem}=c_{\rm pre}+\zeta_*k_5^2.}
\tag{24}
$$
则
$$
\mathscr W(H_{\rm rem})=0,\qquad
c_{\rm pre}+\zeta k_5^2
=H_{\rm rem}+(\zeta-\zeta_*)k_5^2.
\tag{25}
$$
由(19)(22)，两个正向普通公式为
$$
\boxed{
\zeta-\zeta_*=2q^6\mathscr W(\mathcal H)-\mathscr W(\Theta_H),}
$$
$$
\boxed{
H_{\rm rem}
=2q^6\{\mathcal H-k_5^2\mathscr W(\mathcal H)\}
-\{\Theta_H-k_5^2\mathscr W(\Theta_H)\}.}
\tag{26}
$$
反方向是
$$
\boxed{
2q^6\mathcal H
=H_{\rm rem}+(\zeta-\zeta_*)k_5^2+\Theta_H.}
\tag{27}
$$
所以在保同一 P16、全部定义费用和旧 q 付款的环上，
原 H11 与 Hrem 的十一系数及 ζ−ζ* 普通等价。
十一剩余系数有(25)的一条字面线性关系。
十一维自由系数模中 ker W 是 rank10 的 split projective 直和项；这不指某一实际 Hrem 系数生成的理想。
本篇不据此无证明选出一个全基自由十元基或删掉某个系数。

特别，幅度不能任意重新归一。
真正仍须保的标量是
$$
\boxed{2q^6m\gamma_w^2-\zeta_*=0,}
\tag{28}
$$
其中 m、γw 是原实际物理量。
若改以全部真圆 Ui 写 m，(3)准确给
$$
2q^6\gamma_w^2\tau U^\circ-\zeta_*
=(\zeta-\zeta_*)-2q^6\gamma_w^2
 \{(m-\tau U^{\rm raw})+\tau(U^{\rm raw}-U^\circ)\}.
\tag{29}
$$
因此原 m 定义、四 U 定义和同一点尺度均随动，未加一个独立“外部均值”。

ζ 本来由旧 q、m、γw 付款。若其实际见证是
1−eζ ζ=epsilonζ，则
$$
1-e_\zeta\zeta_*=\epsilon_\zeta+e_\zeta(\zeta-\zeta_*).
\tag{30}
$$
这只记录原图上的 ζ* 单位及全部费用；
不能把 ζ* 在一个删除了(28)或原 H 的裸参数环中当成单位。

## 7. 四个活动 mean 的四条纯矩阵行

继续使用原 Rg 差商，设 Ag=K^{-1}C，
$$
d_l(T)=\sum_{r>l}g_rT^{r-l-1},\qquad
\mathcal R_g(C;T)=
 \sum_{l,j}(A_g)_{lj}d_l(T)T^j
 -g(T)\sum_{j>l}(A_g)_{lj}T^{j-l-1}.
\tag{31}
$$
它对 C 线性，次数至多四。对于 norm 项 kkᵀ，
$$
K^{-1}kk^{\mathsf T}=e_5k^{\mathsf T},\qquad d_5=0,
$$
而第二和中该行不可能满足 j>5。因此两条均为字面：
$$
\boxed{\operatorname{tr}(K^{-1}kk^{\mathsf T})=0,\qquad
\mathcal R_g(kk^{\mathsf T})=0.}
\tag{32}
$$
这里没有借某个根或取原 H 商。

定义四条不含 ζ 的原 mean 替代行
$$
M_{\rm tr}=\operatorname{tr}(K^{-1}C_{\rm pre}),\qquad
M_j=[T^j]\mathcal R_g(C_{\rm pre}),\quad j=0,1,2.
\tag{33}
$$
由(15)(32)，
$$
\begin{aligned}
M_{\rm tr}
&=\frac{q^6}{2}\sum_i a_iE_i^\circ
 -\operatorname{tr}(K^{-1}E_P^{\rm mat}),\\
M_j&=\frac{q^6}{2}\sum_i a_iE_i^\circ
 [T^j]\frac{g(T)}{T-x_i}
 -[T^j]\mathcal R_g(E_P^{\rm mat}).
\end{aligned}
\tag{34}
$$
实际原来源可直接逐项核：
$$
B_{G^\circ}(e_i,g_i^\circ)=\frac{a_i}{2}E_i^\circ,
\qquad
\mathcal R_g(C^\circ;T)
=\frac12\sum_i a_iE_i^\circ\frac{g(T)}{T-x_i}.
\tag{35}
$$
前式使用 Gii=0，把完整极化四项依次合成
ai[ei/2−(Dd)i−di²+2Fdi]。
后式在每个 xi 的值为 aiEi g'(xi)/2；
两边至多三次，因为 C°nf=0、C°nw=2m°γw²k、K55=0，
由全部四根差的原 Vandermonde 逆得到字面式。
这不是选择一个根嵌入。

反向不丢第四个 mean。
原普遍最高项公式和(17)给
$$
\begin{aligned}
[T^4]\mathcal R_g(C_{\rm pre})&=-\tfrac12t_f(\zeta_3)_5,\\
[T^3]\mathcal R_g(C_{\rm pre})
&=M_{\rm tr}
 -\tfrac12t_f(\zeta_3)_4-\tfrac12t_w(\zeta_3)_5 .
\end{aligned}
\tag{36}
$$
所以在每个真实活动点有完整正乘返回
$$
\begin{aligned}
\frac{a_i g'(x_i)}2q^6E_i^\circ
={}&\sum_{j=0}^2M_jx_i^j+M_{\rm tr}x_i^3\\
&-\frac{t_f}{2}\{(\zeta_3)_4x_i^3+(\zeta_3)_5x_i^4\}
 -\frac{t_w}{2}(\zeta_3)_5x_i^3
 +\mathcal R_g(E_P^{\rm mat};x_i).
\end{aligned}
\tag{37}
$$
ai、g'(xi) 与 q 的逆费用全来自此前同图付款；
tf、tw 由(18)完整回到原 P。
没有把 Mtr 当作额外 mean，也没有遗漏一个原活动 mean。

## 8. 原 G／D／F 全随动与普通双向结论

为使(34)–(37)回原 raw mean，令
$$
\delta D=\Delta G\,\operatorname{diag}(a_i),\quad
\delta\mathbf d=\delta D\,1,\quad
\delta F=\tau(\delta\mathbf d)/2.
$$
原 Ei 的完整有限差是
$$
\begin{aligned}
E_i^{\rm raw}-E_i^\circ={}&
2\sum_j a_jG^\circ_{ij}\Delta G_{ij}
+\sum_j a_j(\Delta G_{ij})^2\\
&-2(D^\circ\delta\mathbf d)_i
 -2(\delta D\,\mathbf d)_i
 -2(\delta D\,\delta\mathbf d)_i\\
&-4\mathbf d_i\delta\mathbf d_i-2(\delta\mathbf d_i)^2\\
&+4F\delta\mathbf d_i+4\delta F\,\mathbf d_i
 +4\delta F\,\delta\mathbf d_i .
\end{aligned}
\tag{38}
$$
任何其它独立 trace、幅度或位置定义，按原相同变量的有限差商继续接回；
不固定 D 或 F 来变动 G。

旧 q 只有实际见证 1−qeq=epsilonq。
每次在(27)(37)需要回去除 q6，均用字面式
$$
1-(qe_q)^6=\epsilon_q\sum_{j=0}^5(qe_q)^j .
\tag{39}
$$
例如由(27)，原 H 的完整返回就是
$$
\mathcal H=\frac{e_q^6}{2}
 \{H_{\rm rem}+(\zeta-\zeta_*)k_5^2+\Theta_H\}
 +\epsilon_q\left(\sum_{j=0}^5(qe_q)^j\right)\mathcal H.
\tag{40}
$$
所有见证本身的父标签仍是旧实际单位源，不能把规范零代表当作原单位。

由(9)(19)(26)(27)(34)(37)–(40)，得到同一普通原理想的双向呈示：
在保全部原 P16、定义差、命名面及旧付款见证的条件下，
$$
\boxed{
\bigl(\operatorname{coef}_{0..10}\mathcal H,\
       E_A^{\rm raw},E_B^{\rm raw},E_C^{\rm raw},E_D^{\rm raw}\bigr)
\Longleftrightarrow
\bigl(\operatorname{coef}_{0..10}H_{\rm rem},\
      2q^6m\gamma_w^2-\zeta_*,\
      M_{\rm tr},M_0,M_1,M_2\bigr).}
\tag{41}
$$
右边共有十六个显示生成元，Hrem 的十一系数自带(25)的一条普通线性关系。
所有三个实际 N 自／交项都已在 Cpre 的(12)中保留，
所以这不是用只有曲线相容的十二条必要值替代完整 H。

原 P16 可一直原样保留。
若另外采用前稿 P 的压缩，必须使用其完整
十个伪余式、tf/tw/t1/tE 和两个 mixed 值，
并将(15)(17)及相同实际 C 定义回填；本篇不免费删除后两个值。

原其余 mean，特别零点 Ew、完整 m 定义及所有尚未使用的物理条件，不由(41)删除。
六个原 R 图与 marked∞ 变化依 ac8c 同步运输全部对象；
W 与恢复式可随图改变，但正反乘子始终回到同一原 H／P／mean，
无需把某个位置单头或三头覆盖提升成单位。
本文没有程序、矩阵试算、字段选择、数学执行或新 FIRST。
