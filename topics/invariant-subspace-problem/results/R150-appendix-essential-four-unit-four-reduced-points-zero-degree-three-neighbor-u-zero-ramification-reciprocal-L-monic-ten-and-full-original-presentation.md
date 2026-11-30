# R150：以原 L 倒数得到全局首一十次——四真 theta 值、完整27系数及六 mean 的同一普通呈示

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

## 1. 新结论及准确范围

继续原三邻 K4、u0、孤立零点分歧的真实五列图。位置仍是整个 E8、整个 omega 二次及两行 eta 商，三个邻位置仍为同一三次的全部有序根。不得选一个位置嵌入或只取一个尺度根。

前稿已经证明：真 P15 多项式 $\Phi_{15}(\theta)$ 次数至多10，且在形式值 $\theta_0=-\ell_B/\ell_A$ 的评价是一个原单位。本篇利用原来已经付款的整个
$\mathcal L=\ell_A\theta+\ell_B$，取其倒数坐标，得到**整个底环上的字面首一十次式**，无需逐个 Artin 分量选择一个最高非零系数。

全部四个真 theta 值、完整16个 P 系数、11个 H 系数，以及原六 mean 的普通呈示，都进入同一个 y 环境。所有旧单位保其完整像，旧 theta 的高次零头及幂零只转移到新式的低次系数；没有被删除。

本篇不排空此图，不启动 FIRST，不声称余商自由10维。数学程序、导入、试跑及因式/秩/gcd执行均0次。它是独立后继，不改写已经交付的整 Artin 准备稿，也不续3988或3971旧输入。

## 2. 完整已刊来源和底环

依赖：

- [完整三 polar、权和 theta 原回填](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-full-polar-theta-parameter-and-original-twenty-seven-return.md)，blob b4954d04e2df89114e9d7e68d28e647fc5cbd0a8；
- [完整27物理系数及共同三次尺度](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-full-twenty-seven-physical-coefficients-and-common-cubic-scale.md)；
- [四个无 D 尺度的真 theta 原系数](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-four-scale-free-theta-original-coefficients.md)，blob ebfddbdb441d2e12c5363a3c73184b809783af1e；
- [完整27的十一条 D 尺度二次替换](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-full-twenty-seven-quadratic-D-scale-original-replacement.md)，blob 5a75b1e0d8665e3a18057af6402b94e1efb5510e；
- [P15系数单位及完整960核心界](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-ramification-primitive-P15-and-entire-theta-core-length-960.md)，blob 65ae0498531865415e6e7a5345fde93b064006dd。

以 $\mathcal B$ 表示上述真实位置、eta及全部有序三根的底环，再施原纯位置匹配及其已付单位像。它不是任意自由位置环。前稿的完整首一三次、随后首一二次恢复给
$$
\dim_{\mathbb Q}\mathcal B\le16\cdot6=96.
\tag{1}
$$
三根差只按原支撑单位局部化；局部化及后续商未必自由，但不增加有限 Artin QQ 长度。特别不反 $t_i-1$，原位置的无穷远仍保留。

下文写
$$
a=\ell_A,\quad b=\ell_B,\quad c=\ell_C,\qquad a+b+c=0.
\tag{2}
$$
a、b、c是 E* 匹配系数，不是三个 trace 权；它们和 eta 都为原单位。在尚未施匹配商前，保
$$
E_\ell=a+b+c,\qquad E_\eta=ak_A+bk_B+ck_C-\eta .
\tag{3}
$$
其原来源是实际 E* 系数 $H_0/H_4$、
$(H_5-\eta H_4)/H_4$ 及既刊有限恢复误差。这里 $H_j$ 为 E* 极式系数，不能与原十一 H 方程混名。

## 3. 只用原 L 单位的双向坐标变化

记
$$
\mathcal J=a\theta^2+2c\theta+b,\qquad
\mathcal L=a\theta+b,\qquad
\theta_0=-b/a.
$$
原 $\mathcal L$、a 均已付，故定义
$$
\boxed{
y=\frac a{\mathcal L}
=\frac1{\theta-\theta_0},\qquad
\theta=\theta_0+\frac1y.
}
\tag{4}
$$
y的逆就是 $\mathcal L/a$，没有添加一个未知开图。以
$$
\Xi=y(\theta-\theta_0)-1
\tag{5}
$$
记未取商的图关系，(4)的两边通过 $\Xi=0$ 准确互逆。

以下普通差商将一直使用。对任意次数至多 d 的 $F(\theta)$，写
$$
F(\theta)=\sum_{j=0}^d A_j(\theta-\theta_0)^j,\qquad
F^{\vee,d}(y)=\sum_{j=0}^d A_jy^{d-j}
=y^dF(\theta_0+y^{-1}).
$$
这是有限二项展开，不是添参数偏导。逐项差幂给
$$
\boxed{
y^dF(\theta)-F^{\vee,d}(y)=\Xi\,\mathcal D_F,
\quad
\mathcal D_F=
\sum_{j=1}^d A_jy^{d-j}
 \sum_{h=0}^{j-1}[y(\theta-\theta_0)]^h.
}
\tag{6}
$$
全部幂非负，既不除 $\Xi$ 也不丢其厚度。

若 u 是一个已付的多项式原单位、$u^{\vee,e}=y^eu(\theta_0+y^{-1})$，其新像的普通付款直接为
$$
\boxed{
1=y^{-e}u^{-1}u^{\vee,e}
+y^{-e}u^{-1}\Xi\,\mathcal D_u.
}
\tag{7}
$$
若原 u 只在原理想商中有单位证书，将该原证书代入(7)即可；原误差没有消失。对有理原式先保实际分子、实际分母，再分别施(6)、(7)。因此绝不把某个未知参数范数当作新的单位。

## 4. 邻值、差、权的完整 y 像

定义
$$
A=a-by,\quad B=a+cy,
$$
$$
J_y=a^2+2a(c-b)y-3bc\,y^2,\qquad
H_y=a(a+2b)+2bc\,y.
\tag{8}
$$
字面代换给
$$
\theta=\frac A{ay},\quad\theta-1=\frac B{ay},
\quad\mathcal J=\frac{J_y}{ay^2},
\quad\mathcal L=\frac ay.
\tag{9}
$$
所以 y、A、B、$J_y$ 全为原单位的准确像。下列各式均在(2)的匹配商中成立；取商前按(3)、(6)保普通误差。

三个真实邻值是
$$
\boxed{
v_A=\frac{AB}{J_y},\qquad
v_B=-\frac{byB}{J_y},\qquad
v_C=\frac{cyA}{J_y}.
}
\tag{10}
$$
其差完整为
$$
v_B-v_C=\frac{a^2y}{J_y},\quad
v_A-v_C=\frac{aA}{J_y},\quad
v_A-v_B=\frac{aB}{J_y}.
\tag{11}
$$
同点三值仍全保，没有另选三根。

旧三个 $R_i$ 及 $v_i-1$ 的准确像是
$$
R_A=\frac{H_y}{ay},\quad
R_B=\frac{a+2cy}{y},\quad
R_C=\frac{a-2by}{y},
$$
$$
v_A-1=\frac{yH_y}{J_y},\quad
v_B-1=-\frac{A(a+2cy)}{J_y},\quad
v_C-1=-\frac{B(a-2by)}{J_y}.
\tag{12}
$$
因此 $H_y,a+2cy,a-2by$ 均是旧**整个**单位的像；不反它们的任何系数。

取
$$
\widehat q_A=a(a+2cy)(a-2by),\quad
\widehat q_B=H_y(a-2by),\quad
\widehat q_C=-H_y(a+2cy).
\tag{13}
$$
若旧 $q_A=R_BR_C,q_B=R_AR_C,q_C=-R_AR_B$，则
$$
q_i=\frac{\widehat q_i}{ay^2},\qquad
\sum_i\widehat q_i=a^3.
$$
因而三个原加权邻值及真实权有完整低式
$$
\boxed{
\pi_i:=a_iv_i=\frac{\widehat q_i}{2a^3},
\qquad a_i=\frac{\pi_i}{v_i},\qquad
\sum_i\pi_i=\frac12.
}
\tag{14}
$$
最后的逆仅为旧 $v_i$ 的逆。原全部权仍由同一个原三矩/F_i恢复，不把(14)的一矩恒等式冒作其它两矩的替代。

## 5. n、d、R、D 尺度与全部主要旧单位像

令
$$
E_y=2bcAB,\quad N_y=a(b-c)+3bc\,y,
$$
$$
D_y=yE_y-J_yN_y,\qquad R_y=2J_yN_y-yE_y.
\tag{15}
$$
旧 $\mathscr E,\mathscr N,\mathscr D,\mathscr R$ 分别满足
$$
\mathscr E=\frac{E_y}{ay^2},\quad
\mathscr N=\frac{N_y}{y},\quad
\mathscr D=\frac{D_y}{ay^3},\quad
\mathscr R=\frac{R_y}{ay^3}.
$$
故原参数准确恢复为
$$
\boxed{
n=\frac{J_yN_y}{yE_y},\quad
d=\frac{D_y}{yE_y},\quad
R=\frac{R_y}{yE_y},\quad
z=-\frac{bc\,y^2A^2B^2}{J_y^3}.
}
\tag{16}
$$
$d=1-n,R=2n-1$ 均是字面身份。原 $n,d,R,z$ 已付，所以 $N_y,D_y,R_y$ 的整个像都必须保为单位；未知最高系数仍未付款。

同一纯位置的三个边仍是
$h_{ij}=K(\bar v(t_i),\bar v(t_j))/(\kappa_i\kappa_j)$。
令
$$
T_y=\sum_{i<j}\widehat q_i\widehat q_jh_{ij}.
$$
则
$$
\mathscr T=\frac{T_y}{a^2y^4},\qquad
\boxed{\Lambda_\triangle=\frac{T_y}{2a^6},\quad
g_D=\frac{J_y\eta}{a^3}.}
\tag{17}
$$
$\Lambda_\triangle$ 由真 Nw 支付，故 $T_y$ 全为旧单位像，不是其参数范数。

完整真 Nw 的一次恢复给
$$
\boxed{
\delta_{\rm sc}
=-\frac{yE_yN_yT_y}{a^3D_yR_y\eta}.
}
\tag{18}
$$
(18)取商前的差仍是原
$(E_{\rm mom}-4N_w)/(zdRg_D)$
以及(15)–(17)恢复差的有限普通组合，不能把 Nw 未取商设零。

主要 theta 相关支持可统一保为
$$
\mathscr S_y=
yABJ_y\,H_y(a+2cy)(a-2by)\,N_yD_yR_yT_y.
\tag{19}
$$
每一个因子都有(9)、(12)、(16)、(17)给出的准确原单位来源。纯位置的 $a,b,c,\eta,\kappa_i,t_i,t_i-t_j$、所有实际 K4 边及此前已付位置单位仍在底环保留。所有其它既刊原单位，也必须以同一个真实 Gram/尺度恢复后用(6)、(7)保其像；(19)不是准许删掉其它原范围的截断清单。

具体地，完整实际形状矩阵仍是
$$
M_{ij}=v_iv_jh_{ij},\quad
M_{iD}=\delta_{\rm sc}v_ik_i,\quad M_{DD}=0,
\tag{20}
$$
其中 $k_i=[t^5]f_i$。三邻边的逆只用原 $h_{ij},v_i,v_j$，D边的逆只用原 $\delta_{\rm sc},v_i,k_i$。并保
$$
\Gamma_D=\delta_{\rm sc}g_D,\quad
m=\frac1{2\lambda_{\rm sc}\Gamma_D},\quad
\gamma=\lambda_{\rm sc}^2\gamma_w^2\Gamma_D.
\tag{21}
$$
这些不是独立重选尺度；$\gamma_D'=\lambda_{\rm sc}\gamma_w\delta_{\rm sc}$。全部定义差仍按原稿返回。

## 6. 原 P15 的系数单位给全局首一十次

沿四值稿，
$$
\Phi_{15}
=2\mathcal L^4C_{15}
-3\mathcal J\mathcal L^2A_5B_{10}
+\mathcal J^2A_5^3,\qquad \deg_\theta\Phi_{15}\le10.
$$
前稿逐项证明
$$
\boxed{
K_\theta=\Phi_{15}(\theta_0)
=-576\,b^5c^5\eta^3/a^5
}
\tag{22}
$$
于真实匹配商中是旧单位。形式 $\theta_0$ 只用于系数评价，不是原 $\mathcal L$ 单位图里另加一个物理解。

于是定义
$$
\boxed{
q_y(y)=K_\theta^{-1}y^{10}
                \Phi_{15}(\theta_0+y^{-1}).
}
\tag{23}
$$
它是 $\mathcal B[y]$ 中字面首一十次式。原因仅为 $y^{10}$ 的系数就是(22)，没有假定旧 theta 的最高系数非零。

若旧 $\Phi_{15}$ 的最高项消失，或只有幂零系数，该数据完整进入 $q_y$ 的常数及低次项。新 y=0 可能形成必要环境中的额外厚度，实际原图随后按旧 y 单位局部化；没有将这些低次项除去或当作可忽略的系数。

这一步对任意满足所述单位的底环都成立，不依赖底环 reduced，也不依赖 Artin分块。前稿的有限 Artin准备证明仍正确，本篇给出原 L 单位允许的另一个全局坐标呈示。

## 7. 未施 E* 匹配前也有字面首一式与普通标签

为避免把(22)的匹配误差藏进定义，写
$$
\Phi_{15}(\theta)
=\sum_{j=0}^{10}A_j(\theta-\theta_0)^j.
$$
前稿完整证明
$$
A_0=K_\theta+M_\ell E_\ell+M_\eta E_\eta.
\tag{24}
$$
其中
$$
J_0=\mathcal J(\theta_0),\quad A_0^*=A_5(\theta_0),\quad
J_*=-3bc/a,\quad A_*=-4bc\eta/a,
$$
$$
U_*=4bk_A+\frac{4b^2}{a}k_B
                 +\frac{8bc-4bE_\ell}{a}k_C,\quad
B_*=(A_0^*)^2+A_0^*A_*+A_*^2,
$$
$$
M_\ell=\frac ba(J_0+J_*)(A_0^*)^3+J_*^2U_*B_*,
\qquad M_\eta=-\frac{4bc}{a}J_*^2B_* .
\tag{25}
$$
(25)完整保 $E_\ell^2$ 等项，没有线性化删除。

在未匹配环直接定义
$$
q_y=y^{10}+\sum_{j=1}^{10}(A_j/K_\theta)y^{10-j}.
\tag{26}
$$
它仍字面首一，并由(6)、(24)得到
$$
\boxed{
K_\theta q_y
=y^{10}\Phi_{15}(\theta)
-\Xi\mathcal D_{\Phi_{15}}
-y^{10}(M_\ell E_\ell+M_\eta E_\eta).
}
\tag{27}
$$
反向只用旧 y、$K_\theta$ 单位。

再接真正原最高式
$$
\Phi_{15}
=\frac{8\mathcal J^2\mathcal L^6}{\lambda_{\rm sc}^3}
 \bigl([\widehat F_P]_{15}-\epsilon_0^3\bigr),
\tag{28}
$$
(27)就是首一 q 的完整普通原标签；$\epsilon_0^3$、原 E*、theta图关系及尺度均没有被遗失。

## 8. 四个实际 theta 值在同一个 y 环境的精确替换

对另外三个完整多项式，固定
$$
G_{14}=\Phi_{14}^{\vee,10},\qquad
G_{N0}=\Psi_{10}^{\vee,12},\qquad
G_{N1}=\Psi_9^{\vee,12}.
\tag{29}
$$
度数界10、12、12来自已刊完整原 P/N展开；实际降次和全部零头都保留。即使某项实际次数更低，也仍用这里固定的指数，不临时剥 y 幂。

每条有完整字面身份
$$
G_F=y^{d_F}F(\theta)-\Xi\mathcal D_F .
\tag{30}
$$
因此，在保 $E_\ell,E_\eta,\Xi,\epsilon_0$ 及既刊原恢复误差的层次，
$$
\boxed{
\langle\Phi_{15},\Phi_{14},\Psi_{10},\Psi_9\rangle
=
\langle q_y,G_{14},G_{N0},G_{N1}\rangle
}
\tag{31}
$$
于同一旧单位局部化图中成立；等式两边还应共同加入上述误差理想。

其回真正四个原系数的来源不是抽象四个必要式。具体地，令
$p_{15},p_{14}$ 为原 P 的最高两系数，$n_0,m_0$ 为三邻矩阵 N 的对应最高项，则
$$
\begin{aligned}
\Phi_{15}&=8\mathcal J^2\mathcal L^6p_{15},&
\Phi_{14}&=\tfrac83\mathcal J^2\mathcal L^6p_{14},\\
\Psi_{10}&=16\mathcal J^2\mathcal L^8n_0,&
\Psi_9&=16\mathcal J^2\mathcal L^8m_0 .
\end{aligned}
$$
原两 H 回返准确为
$$
2\lambda_{\rm sc}^3n_0=
[\widehat F_H]_{10}-2d\delta_{\rm sc}[\widehat F_P]_{15}
-(1+2\epsilon_m)\epsilon_0^2+2d\delta_{\rm sc}\epsilon_0^3,
$$
$$
4\lambda_{\rm sc}^3m_0=
[\widehat F_H]_9-\tfrac43d\delta_{\rm sc}[\widehat F_P]_{14}
-2(1+2\epsilon_m)\epsilon_0r_4
+4d\delta_{\rm sc}\epsilon_0^2r_4 .
\tag{32}
$$
故(31)仍保四个真原系数的单位对角三角双向来源，不反 D尺度的新头，亦不先施 $\epsilon_m=0$。

## 9. 真自由十元环境与四源的完整30列

设
$$
\mathcal T=\mathcal B[y]/(q_y).
\tag{33}
$$
因 q 在全 $\mathcal B$ 首一十次，$\mathcal T$ 准确自由十生成，基
$$
1,y,\ldots,y^9.
$$
这不是只在某个泛域取一组基。

对(29)各作首一长除法
$$
G_j=Q_jq_y+r_j,\qquad\deg r_j<10,\qquad j=14,N0,N1.
\tag{34}
$$
对每一个 $y^kr_j$，$0\le k\le9$，保同样的普通商：
$$
y^kr_j=Q_{j,k}q_y+\operatorname{rem}_{q_y}(y^kr_j).
\tag{35}
$$
三组共30个余列组成完整 $10\times30$ 矩阵 $\mathcal M_4$，并有精确呈示
$$
\boxed{
\mathcal B^{30}\xrightarrow{\mathcal M_4}
\mathcal B^{10}\longrightarrow
\mathcal T/(r_{14},r_{N0},r_{N1})\longrightarrow0.
}
\tag{36}
$$
原因是每个 $\mathcal T$ 乘子都可唯一按十基展开；所有三源的十基倍已全部列入。y再乘一个列时，唯一第十次幂用 q 的首一关系普通回返，未丢闭合关系。

(34)、(35)的 q 乘子继续经(27)回原；不能只保余数而删掉环境关系来源。对任一底环幂零、头零都如此。余商不一定自由，(36)不宣称秩或空性。

原实际环还要对(19)及其它真实旧单位像局部化，并施全部剩余原方程。该局部化使用这些元素本身的旧来源，不是把 $\det m_{\mathscr S_y}$ 当成底环的新单位。

## 10. 同一个 y 上完整重建真实矩阵、P与N

所有 $f_i(t),f_D(t),R_0(t)$ 仍取同一真实帧和同一三个实际位置。用(10)、(14)、(16)、(18)、(20)定义
$$
Q(t)=(v_Af_A(t),v_Bf_B(t),v_Cf_C(t),\delta_{\rm sc}f_D(t)),
$$
$$
D_M=M\operatorname{diag}(a_A,a_B,a_C,d),\quad
d_M=D_M1,\quad F_M=\tau d_M/2.
$$
完整原函数仍为
$$
P(Q)=\tfrac12\tau Q^3-\tfrac32\tau Q\,\tau Q^2+(\tau Q)^3,
$$
$$
N_M(Q)=\tfrac12\tau((d_M-F_M)Q^2)
-\tau Q\,\tau(d_MQ)+F_M(\tau Q)^2+\tfrac14\tau(QD_MQ).
\tag{37}
$$
所有 D 项及矩阵最后一项都保；没有以节点拟合全多项式。

原定义误差记为
$$
\epsilon_0=K(\bar v_0,\bar v_5),\quad
M_1=\sum_i a_iv_i-\tfrac12,\quad
\epsilon_m=M_1+d\delta_{\rm sc}\epsilon_0.
$$
完整27项在这个 y 环中准确就是
$$
\boxed{
\widehat F_P=\lambda_{\rm sc}^3P(Q)+R_0^3,\qquad
\widehat F_H=2\lambda_{\rm sc}^3N_M(Q)
                         +(1+2\epsilon_m)R_0^2,
}
\tag{38}
$$
取全部次数 $0,\ldots,15$ 及 $0,\ldots,10$。

在匹配商内(14)确给 $M_1=0$，但普通回原时仍保上述 $M_1$、$\epsilon_m$ 和所有原定义倍。(38)不能擅改成未取商无误差的 H式。

若使用已刊 D二次替换，仍在同一个 y 环定义
$$
J_D=f_D\widehat F_H-2\mu_p\widehat F_P,\qquad
\mu_p=\sum_i a_iv_ik_i.
$$
它对真实 D尺度至多二次；已刊有限逆精确给
$$
\langle U,V,16P,11H\rangle
=\langle U,V,16P,[J_D]_2,\ldots,[J_D]_{12}\rangle.
\tag{39}
$$
式(6)将这整个普通身份运输到 y；原 U/V 的全部误差继续在两边，绝不因代换先删掉。可采用原27或替换后的27，两者都在(33)同一首一环境。

## 11. 全六 mean 在同一环的准确来源

令
$$
E_i^M=\sum_j a_jM_{ij}^2-2(D_Md_M)_i
                    -2(d_M)_i^2+4F_M(d_M)_i,
$$
$$
Q_2^M=F_M^2-\tfrac12\tau(d_M^2)+\tfrac18\operatorname{tr}(D_M^2).
\tag{40}
$$
求和含 D 点的权 d。未施非邻定义前，零点式须保
$$
\boxed{
\widetilde E_w=
M_2-2M_1-2M_1^2
-4d\delta_{\rm sc}\epsilon_0\,\tau_\triangle v
+d(1-2d)\delta_{\rm sc}^2\epsilon_0^2,
}
\tag{41}
$$
其中 $M_2=\tau_\triangle v^2-\tfrac12$。置 $\mathcal V_w=(v_A,v_B,v_C,\delta_{\rm sc}\epsilon_0)$，
(41)准确为
$\tau(\mathcal V_w^{\circ2})-2(\tau\mathcal V_w)^2$，
其中 $\circ2$ 表示逐坐标平方；不丢平方厚度。

真实尺度为
$$
E_i^{\rm phys}=\lambda_{\rm sc}^4\gamma_w^4E_i^M,\qquad
E_w^{\rm phys}=\lambda_{\rm sc}^2\gamma_w^4\widetilde E_w .
\tag{42}
$$
完整六分量 mean 向量按已刊五列字典为
$$
\mathcal B_{\rm mean}
=\sum_i a_i(4Q_2^M-E_i^M)u_i
-\frac2{\lambda_{\rm sc}^2}\widetilde E_w\,w .
\tag{43}
$$
它是原梯度的固定已付倍；未施定义时相应原定义误差按(41)保留。

真实五列的旧 Lagrange 左逆记作 $\varpi_i,\varpi_w$，取
$b_i=\varpi_i(\mathcal B_{\rm mean})$、$b_w=\varpi_w(\mathcal B_{\rm mean})$。
这里的左逆与(14)的加权邻值 $\pi_i$ 是不同对象。
由完整身份 $\tau E^M=8Q_2^M$，准确有
$$
Q_2^M=-\tfrac14\sum_i b_i,\quad
E_i^M=4Q_2^M-b_i/a_i,\quad
\widetilde E_w=-\lambda_{\rm sc}^2b_w/2 .
\tag{44}
$$
故原六分量与四活动 mean 加零点 mean 双向普通等价。这里没有假设五点 Gram 可逆，也没有添加一个外部均值。

(40)–(44)都用(10)、(14)、(18)同一 y 恢复。所有分母是实际尺度、支撑差及旧权的完整像；用(7)保回原。仅用四个节点值不能代替这一六向量来源。

## 12. 所有27/mean的普通清分母及同一余式

取字面的已付乘积
$$
\mathscr U_y=2abc\eta\,\mathscr S_y.
\tag{45}
$$
在纯位置底环上，$v_i,a_i,n,d,R,\delta_{\rm sc},Q$ 各显示分母均可用 $\mathscr U_y$ 清除；底环中的 a、b、c等逆已单独付款。

逐个原乘法给：M 的分母至多二幂，$D_M,d_M$ 至多三幂，$F_M$ 至多四幂；P(Q)至多六幂，N(Q)至多八幂，活动 mean 至多七幂，$Q_2^M$ 至多八幂，零点式至多四幂。mean 向量再乘真实活动列至多九幂。连同原活动尺度式和已刊消尺度的 $C_P,C_H$，十二幂是这些显示原值的共同安全清分母界。

因此可固定同一字面旧单位正乘 $\mathscr U_y^{12}$，形成全部
$$
\mathscr P_j=\mathscr U_y^{12}[\widehat F_P]_j
\quad(0\le j\le15),\qquad
\mathscr H_j=\mathscr U_y^{12}[\widehat F_H]_j
\quad(0\le j\le10),
\tag{46}
$$
以及四个 $\mathscr U_y^{12}E_i^M$、零点
$\mathscr U_y^{12}\widetilde E_w$，或直接六个(43)分量。它们是同一 y 的多项式，系数仍保全部位置代数和真实尺度；没有清掉未知参数范数。

因(45)为原单位，(46)与原未乘式在准确局部化中生成相同理想。再对每个(46)及每个 mean 首一除 q：
$$
\mathscr Z=Q_{\mathscr Z}q_y+r_{\mathscr Z},\qquad
\deg_y r_{\mathscr Z}<10.
\tag{47}
$$
(47)保全部普通 q 乘子，接(27)就是完整原返回。原27及mean因此准确转为同一十基环境中的全部余式；没有挑一个子集后声称其余原方程自动成立。

十二幂只界定这些显示原值的分母。最后合并原乘子时仍须清其**实际**分母，包括既刊恢复中出现的其它旧单位像；不能据(45)–(47)预报所有原证书的终端分母也必是十二幂。

## 13. 原尺度、系数基变换和全部恢复误差

原真实向量仍是
$$
u_i=\lambda_{\rm sc}\gamma_w\frac{v_i}{\kappa_i}\bar v(t_i),
\quad
u_D=\lambda_{\rm sc}\gamma_w\delta_{\rm sc}\bar v_5,
\quad w=\gamma_w\bar v_0.
$$
因此 P、H 的实际外尺度分别是 $\gamma_w^6$、
$\lambda_{\rm sc}\gamma_w^6/2$，活动及零点 mean 的尺度为(42)。原 gamma、m、$\gamma_D'$ 必须同时按(21)匹配，不任取一个公共比例。

所有显示 t 系数再施同一原帧 Sym15/Sym10 的逆，分母仅已付 $\rho-s$ 的幂；mean 用真实五列的左逆。不能把这里的 t 系数直接当作旧齐次坐标的原系数。

普通回原依次保：
原三矩、$F_i$及邻值/权恢复差；
$E_\ell,E_\eta$和真实 E*匹配；
$\Xi$与(6)；
Nw恢复差及真实 gamma定义；
$\epsilon_0,\epsilon_m$；
最后原系数基变换。
每个多项式变化用有限差幂。若改动一个已经付款的分母，使用
$$
u^{-1}-v^{-1}=-(u-v)/(uv)
$$
并同时保两个完整原单位像的证书。这里不是给未知新分母补假设。

例如对原有理式 $F=P/Q$、固定次数界 d、e，用(6)直接有
$$
y^dP Q^{\vee,e}
-y^eP^{\vee,d}Q
=\Xi(\mathcal D_P Q^{\vee,e}
                 -P^{\vee,d}\mathcal D_Q).
\tag{48}
$$
这是清分母后的完整普通身份；(7)支付新分母像。所有重数及幂零都在(48)保留。

## 14. 有限核心与仍待施加的完整原条件

由(1)、(33)，首一环境准确满足
$$
\dim_{\mathbb Q}\mathcal T
=10\dim_{\mathbb Q}\mathcal B\le960.
\tag{49}
$$
即使 $\mathcal B$ 是非自由的实际三根商，等式仍由首一十基得到。对 $\mathscr S_y$ 等原单位局部化、再施四值/27/mean，只会使QQ长度下降；不得把未知范数反演回裸底环。

这是完整厚度的有限必要核心，不是原图已空。真实 D尺度已由原 Nw恢复；共同 $\lambda_{\rm sc}$ 仍须保同一实际 A 节点
$$
E_A^{\rm sc}=\lambda_{\rm sc}^3P(M_A)+v_A^3.
$$
原节点给 $P(M_A)$ 在原商为单位，故添全部尺度根的首一三次环境至多把(49)变成2880。若先未施该节点，则不能将自由 $\lambda_{\rm sc}$ 偷计入960。自由物理 $\gamma_w$ 及其定义匹配继续分开。

本篇已经给出四个真 theta 值的完整30列呈示，并把全部27/mean放入同一个 y 首一环境；没有执行矩阵、挑一组列、选择位置域、尝试某个gcd或设定新的 FIRST。下一步若使用这些完整原式，应据其确切范围另行登记。
