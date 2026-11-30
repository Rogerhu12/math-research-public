# R150：311整个单基边零面的C40全常数域、原重数及ordinary排除

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。  
日期：2026-11-30（UTC）。  
结果：4134唯一实际数学调用完整成功；本文记录其普通证书并接回整个原 $u=0$ 面。本文写作、回执读取和原证明组合未另作数学执行。

## 1. 定理、原理想和接续范围

令 $\mathscr R$ 为本题原全单位、rank $H_5$、支撑 $3A+B+C$ 的原坐标环，保真实固定 $K$、真实三个位置、完整Taylor运输及所有原最高式、二阶式、mean、rank与essential条件。令 $I=I_{311}$ 为这些原条件的普通理想。

原Frobenius代数是
$$
\mathscr A=\mathscr R[\epsilon]/(\epsilon^3)\times\mathscr R\times\mathscr R,
\qquad
\tau=(a,0,\kappa;b;c),\quad a+b+c=1.
\tag{1}
$$
初始 $\kappa,b,c$ 为原单位，$a$ 不假定为单位。两个simple块不合并，三阶local块不约化。

记
$$
u=G(A,B),\qquad v=G(A,C).
$$
则本文证明
$$
\boxed{1\in I+(u).}
\tag{2}
$$
按第8节的真实 $B/C$ 交换，还有
$$
\boxed{1\in I+(v).}
\tag{3}
$$
因此 $u,v$ 分别在完整原311商中成为普通单位。这只关闭两个基边零面；一般 $u,v$ 都为单位的311图和普通ISP仍未完成。

本结论的前置原证书为：

1. [原十五来源和完整Frobenius环境](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-original-fifteen-source-recovery-and-monic-six-dimensional-environment.md)，blob **e75f291baea3e8b5fa317966a8672289845d81d4**。
2. [整个双基边零面新Norm普通排除](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-two-base-edges-zero-common-N2-Norm-all-eta-fields-entire-ordinary-exclusion.md)，blob **ac18a09944ce377b2019d92b484e5db966293bff**，给 $1\in(I,u,v)$。
3. [单基边零且对边为单位时的整个曲率零面排除](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-one-base-edge-zero-opposite-unit-entire-curvature-zero-exclusion.md)，blob **f7283f7f35985b62532ef9126d1a6f0af9806025**。
4. [六低源完整三角恢复](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-one-base-edge-zero-opposite-unit-six-original-low-sources-triangular-recovery-and-odd-product-relation.md)，blob **68235610a28fa1e0283d3f04c9239192a1ac61c4**。
5. [整个一阶交边零面普通排除](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-one-base-edge-zero-entire-first-cross-jet-zero-ordinary-exclusion.md)，blob **f9fec4e8b8dc782a8714a4bb99084f074fe32e9f**。
6. [两参数真实Gram恢复与原相容式](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-one-base-edge-zero-two-parameter-actual-Gram-recovery-and-original-compatibilities.md)，blob **e007d9a24923f6bd091dd51e45236dcc842f8c02**。
7. [4128全十五原来源的必要C40与完整nil核心](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-one-base-edge-zero-full-fifteen-fixed-seven-ordinary-forty-cover-and-full-nil-core-120.md)。

在 $I+(u)$ 商中，第2项先付 $v$，第3项继付曲率 $p$，第5项付一阶交边 $w$。这些都是原ordinary逆；第7节说明如何有限下降。没有从旧双零图迁入它的 $\nu,F$ 或其它条件单位。

## 2. 同一原十五源的准确两参数输入

先把原Gram除以旧单位 $v_{\rm old}$，取 $v=1$。再以
$$
\xi=w\epsilon_{\rm old},\qquad
\phi(\epsilon_{\rm old})=\xi/w,\qquad
\tau_{\rm new}=\tau_{\rm old}\circ\phi^{-1}
\tag{4}
$$
改变local参数；top trace权变成 $\widehat\kappa=\kappa w^2$，不取任何平方根。

以下标量 $d$ 是第二参数，绝非向量 $D1$。定义
$$
g=3m-1,\qquad h_m=2m-1,\qquad
c=\frac{2m^3}{g},\quad z=-\frac{mh_m(m-1)}g,\quad
\mathcal V=\frac{m^2h_m}{g},
$$
$$
C=\frac m2,\quad F=z+\frac{m^2}{2},\quad B=m(1-d),
\quad \ell=1-\frac{m+1}{m}d,
\tag{5}
$$
$$
\begin{aligned}
H_2&=3m^2h_m-3m(4m^2-m-1)d+(6m^3-3m-1)d^2,\\
J_1&=m(m-3)+(-2m^2+3m+1)d,\\
T_{\rm pol}&=H_2+3m^2(1-d)J_1,\\
\widehat\kappa&=\frac{2dH_2}{3gm(1-d)},\qquad
R=\frac{T_{\rm pol}}{2mH_2},\\
b&=\frac{h_m^2T_{\rm pol}}{2gdH_2},\qquad a=1-b-c.
\end{aligned}
\tag{6}
$$
$T_{\rm pol}$ 是标量多项式，与实际row $T_2$ 分开。

完整恢复为
$$
\widehat p=\frac z{\widehat\kappa},\quad
\widehat q=\frac{zR-b}{\widehat\kappa},\quad
\widehat h=\frac{B-c\ell}{\widehat\kappa},\quad
\widehat j=\frac{m/2-a-b\ell}{\widehat\kappa},
$$
$$
\widehat d_2=\frac{2F-am-bB-cm/2}{\widehat\kappa},
\qquad
\widehat s=\frac{\widehat d_2-a\widehat p-b\widehat h-c\widehat j}
{\widehat\kappa}.
\tag{7}
$$
实际五行全部保留：
$$
\begin{aligned}
\widehat T_0&=(\widehat p\xi^2;0;1),\\
\widehat T_1&=(-2\widehat p\xi+\widehat q\xi^2;1;R),\\
\widehat T_2&=(\widehat p+\widehat q\xi+\widehat s\xi^2;\widehat h;\widehat j),\\
\widehat T_B&=(\xi+\widehat h\xi^2;0;\ell),\\
\widehat T_C&=(1+R\xi+\widehat j\xi^2;\ell;0).
\end{aligned}
\tag{8}
$$
对 $X=(X_0,X_1,X_2;Y_B;Y_C)$，
$$
\widehat\tau X=aX_0+\widehat\kappa X_2+bY_B+cY_C,
$$
$$
\widehat DX=aX_0\widehat T_0+
\widehat\kappa(X_0\widehat T_2+X_1\widehat T_1+X_2\widehat T_0)
+bY_B\widehat T_B+cY_C\widehat T_C.
\tag{9}
$$
机器由此重新形成 $\boldsymbol d=\widehat D1,F=\widehat\tau\boldsymbol d/2$，并返回其与(5)–(7)的真实相等。

本次实际使用的原形式是
$$
P(X)=\frac12\tau X^3-\frac32\tau X\,\tau X^2+(\tau X)^3,
$$
$$
N(X)=\frac12\tau((\boldsymbol d-F1)X^2)
-\tau X\,\tau(\boldsymbol dX)+F(\tau X)^2+\frac14\tau(XDX),
\tag{10}
$$
$$
\boldsymbol e=aT_0^2+2\kappa T_0T_2+\kappa T_1^2+bT_B^2+cT_C^2,
\qquad
\boldsymbol E=\boldsymbol e-2D\boldsymbol d-2\boldsymbol d^2+4F\boldsymbol d.
\tag{11}
$$
这里在规范模型中取帽值；(10)–(11)的每个trace、$D$ 项和simple交项均实际形成。

十五标签固定为
$$
(P_0,P_1,P_2,P_B,P_C,N_0,N_1,N_2,N_B,N_C,E_0,E_1,E_2,E_B,E_C).
\tag{12}
$$
$P_i,N_i$ 是实际 $T_0+s_{\rm ext}T_1+s_{\rm ext}^2T_2$ 的相应Taylor系数。特别
$$
N_2=B_N(T_0,T_2)+N(T_1),\quad
B_N(X,Y)=N(X+Y)-N(X)-N(Y).
\tag{13}
$$
不是只取其中一个二阶贡献。全部十五值先形成，再返回索引
$$
[0,1,3,5,6,10,11,13]
\tag{14}
$$
的八个恢复零值；其余七源固定按
$$
[P_2,P_C,N_2,N_B,N_C,E_2,E_C],\qquad [2,4,7,8,9,12,14]
\tag{15}
$$
扫描。

真实物理位置及同一固定 $K$ 的其余条件继续保留。上述是原系统的必要恢复，不声称任意 $(m,d)$ 都能实现为原位置。

## 3. 原支持、实际分母和必要C40输入

本次字面支持为
$$
\boxed{\mathscr S=m\,g\,h_m\,(m-1)(m+1)\,d(1-d)\,H_2T_{\rm pol}.}
\tag{16}
$$
九个因子均由第1节原证书在本图支付：

- 旧 $c$ 与 $P_0$ 付 $m,g$；旧 $z=\kappa p$ 与
  $gz=2P_0-mh_m(m-1)$ 付 $h_m,m-1$。
- 原 $P_B$ 付 $B,m-B$，从而付 $1-d,d$。
- 原 $\kappa w^2$ 单位及 $P_B$ 的一次恢复付 $H_2$。
- 原 $b$ 单位及 $E_B$ 的一次恢复付 $T_{\rm pol}$。
- 完整 $P_C,E_C$ 的常数身份付 $m+1$：
  $$
  \begin{aligned}
  58h_m={}&g[4h_mP_C+3(2-m)E_C]\\
  &+(m+1)\left[
  h_m(15m^2-45m+60)-\frac{2bgd^2}{m^3}J_P\right],
  \end{aligned}
  \tag{17}
  $$
  其中 $J_P=3m^2(2-m)-h_m(m+1)^2d$。

没有反 $F,J_P,2-m$ 或任一未知最高头。

记实际规范有理值为 $\widehat O_i={\rm RAW}_i$，并保实际二变量分母：
$$
n_i=D_i\,\widehat O_i,\qquad n_i,D_i\in\mathbb Q[m,d].
\tag{18}
$$
每个 $D_i$ 的全部因子均通过与字面 $\mathscr S$ 的逐次准确整除支付。程序没有反 $D_i$ 中的 $d$ 多项式，也没有用点集覆盖代替实际分母。

新全字段目标只为形成必要输入，在同一120秒内按已经成功的定义作 $P_2$ 首一化、继而与 $P_C$ 的带十五标签Euclid。没有再调用旧4128入口、旧全七扫描或旧泛域支持目标。清全部实际 $\mathbb Q(m)$ 系数分母后得到
$$
\boxed{\sum_{i=0}^{14}O_i n_i=K_{13}(m)C_{40}(m).}
\tag{19}
$$
此处 $O_i$ 是多项式乘子，与原值 $\widehat O_i$ 区别；仅 $P_2,P_C$ 两标签非零。

实际 $D_{\rm clear}=K_{13}C_{40}$ 次数53、44项；$K_{13}$ 次数13、4项。剥除仅限已付纯 $m$ 支持
$$
m(3m-1)(2m-1)(m-1)(m+1).
\tag{20}
$$
剩 $C_{40}$ 次数40、41项；没有删未知参数因子或其厚度。其一变量profile SHA256为
**b12c8bc8a5cef88ee327b66ff93cdf671df9b4cf6af69a978e2f8cec959aea24**。

## 4. 唯一实际调用及两个完整常数域

本目标事前固定源码、输入、全部字段、固定七序及每域唯一 $\mathscr S^5$，经完整静读后由root统一登记执行。实际记录如下：

| 项目 | 真实值 |
|---|---|
| 登记main | bd30393bcba5e300f6461678d31bdf0b8e344ff1 |
| run / job / attempt | 46522466094 / 142214626155 / 1 |
| 开始UTC | 2026-11-30 21:59:54.963179 |
| 结束UTC | 2026-11-30 21:59:59.036472 |
| wall / exit / peakRSS | 4.073029551秒 / 0 / 61096 KiB |
| stderr | 0字节 |
| 预算 | 内120秒、1 GiB、外135秒，含导入、定义、输入构造、字段、回返和输出 |

完整QQ分解实际返回
$$
C_{40}=\phi_5\,\phi_{35},
\tag{21}
$$
有理content为1，两个因子各自不可约，原重数均1：

| 因子 | 次数 / 项数 / 原重数 | 多项式profile SHA256 |
|---|---|---|
| $\phi_5$ | 5 / 4 / 1 | 272d5b471ec7bead3df790ff362e98b175b56979503be310d23841c4aab89525 |
| $\phi_{35}$ | 35 / 36 / 1 | d43f2b86360e2c9e2665e6288854791fe62490bb234497fa1a5730fdcdc0617c |

处理的是完整 $\mathbb Q[m]/(\phi)$，不选一个根或共轭。在每域，15个分子、15个实际分母及 $\mathscr S$ 的31个模数差商均先返回。字段系数的每次逆都保实际QQ多项式Bézout证书；没有把其代表作为原物理分母的任意逆。

实际七序gcd次数分别为：

- $\phi_5$：$4,1,1,0,0,0,0$；
- $\phi_{35}$：$4,1,0,0,0,0,0$。

两域均继续完成全部七项，且各自只处理事前固定的同一个字面目标 $\mathscr S^5$。结论不只来自域内gcd1：下节所述全部普通模数、实际DEN和RAW乘子都已返回。

$\phi_5$ 的expanded base于0.297256159秒返回，非零标签仅 $P_2,P_C,N_B$；$\phi_{35}$ 于3.717956544秒返回，非零标签仅 $P_2,P_C,N_2$。其余标签以完整零乘子保留。

两基证书SHA256分别为：

- **8b8a866eb94b6b3b131a97565d2ff1c453c3277d8d84ea4b55a6191e8aaba7d4**；
- **39f97a20ca7902198a6c665a6f6cc6e3df91766657270de4699fe04fe544357a**。

## 5. 从每域expanded base到整个C40的字面ordinary身份

每个域实际返回的是 $\mathbb Q[m,d]$ 中的完整多项式身份
$$
\boxed{
\sum_{i=0}^{14}L_{\alpha i}n_i+B_\alpha\phi_\alpha=\mathscr S^5,
\qquad
\sum_{i=0}^{14}L_{\alpha i}D_i\widehat O_i+B_\alpha\phi_\alpha=\mathscr S^5.}
\tag{22}
$$
这不是仅在字段里的等式。实际模数cofactor的 $(m,d)$ 次数分别为
$(55,40)$、$(25,41)$，项数1556、793；各有限系数乘子已经实际展开返回。

一般原重数 $e$ 的提升规则也完整保留。若
$T=\mathscr S^5,E=B_\alpha\phi_\alpha$，置
$$
G_e=\sum_{j=0}^{e-1}T^{e-1-j}E^j.
$$
字面有限幂差给
$$
\sum_i L_{\alpha i}G_e n_i+B_\alpha^e\phi_\alpha^e
=\mathscr S^{5e}.
\tag{23}
$$
本次实际两个 $e$ 都是1；没有先平方自由化多项式来改变原输入。

全积拼接也不倒任何模数。若
$$
\sum_i A_i n_i+B_{\rm acc}F_{\rm closed}=\mathscr S^E,
\qquad
\sum_i L'_i n_i+B'\phi^e=T',
$$
则新乘子为
$$
A_i^{\rm new}=T'A_i+B_{\rm acc}F_{\rm closed}L'_i,
\tag{24}
$$
cofactor为 $B_{\rm acc}B'$，闭积为 $F_{\rm closed}\phi^e$。相乘再相加的字面式给新目标 $\mathscr S^ET'$。

两域及其原重数都已返回，故最终有
$$
\boxed{\sum_i A_i n_i+B_{\rm acc}C_{40}=\mathscr S^{10}.}
\tag{25}
$$
剩余积 $F_{\rm open}=1$，没有未处理参数字段。

将(19)代入(25)，定义
$$
Z_i=K_{13}A_i+B_{\rm acc}O_i.
$$
则得到本次最终实际ordinary证书
$$
\boxed{
\sum_{i=0}^{14}Z_i n_i=K_{13}\mathscr S^{10},
\qquad
\sum_{i=0}^{14}Z_iD_i\widehat O_i=K_{13}\mathscr S^{10}.}
\tag{26}
$$
右端全部为已付单位因子的正幂。

expanded base已实际展开。原重数、全积与最终代换的更高乘子采用完整有限多项式DAG，实际叶多项式在运行中保留，每个加、乘、幂及原标签的规则均完整保存；不声称已经系数展开全部高次乘子。

最终DAG含355节点、7普通规则，SHA256为
**045d358ff56cd2f55bad357629b650904bde1c62ee3590aa4099195e32868f33**。
最终证书SHA256为
**ffe823f7a92115d5537a3ad3617501423f2a4ef921589f248ec3788b166b022d**。
FINAL在3.990612650秒返回。全部62模数差商、14扫描、2固定目标、2expanded base、原重数和全积均完成，没有未返数学尾。

## 6. 八个恢复差的原普通回填

式(26)首先是规范模型中的身份。下面把它接回未取恢复商的原坐标，保持nil。

暂回 $u=0,v=1$，保实际
$$
z=m-c,\quad \mathcal V=m^2-c/2,\quad
\mathcal T=2m-2m^2-c,\quad S=\kappa w^2.
$$
星值来自(5)–(7)。定义
$$
\delta_c=c-c_*,\quad \delta_C=C-m/2,\quad \delta_F=F-F_*,
$$
$$
\delta_\nu=\nu-mr,\quad
r_*=\frac{b(m-B)w}{h_m\mathcal V_*},\quad
\delta_r=r-r_*,\quad
L=m^2\ell-(m+1)B+m.
\tag{27}
$$
前三原源满足完整身份
$$
P_0=-g\delta_c/2,\qquad
c\mathcal T\delta_C=4mN_0-\mathcal V E_0-cP_0,
$$
$$
E_0=4m\delta_F-2c\delta_C+(m+1)\delta_c,
$$
$$
N_0=\mathcal V(\delta_F+\delta_c)+mP_0/2-ch_m\delta_C/2.
\tag{28}
$$
其中 $z-z_*=-\delta_c,\mathcal V-\mathcal V_*=-\delta_c/2$，
$\mathcal T_*=-2mh_m^2/g$；所有使用的逆均已有原付款。

两odd原行完整保为
$$
\frac23P_1=2\mathcal V\delta_\nu+2P_0r,
$$
$$
\frac12E_1=(2F-m-2c)\delta_\nu-h_m\mathcal V\delta_r
+\frac{h_m\delta_c}{2}r_*+\frac r2E_0+2rP_0.
\tag{29}
$$
真实 $N_1$ 的余差为
$$
\begin{aligned}
N_1-\frac{bmw}{g}L={}&
\frac{\nu E_0}{2}+2zm\delta_\nu
-cr(\delta_F+\delta_c)+cr(1-m)\delta_C+2z\mathcal V\delta_r\\
&+bw\delta_c\left[
\frac{\ell-1}{2}
-\frac{(m-B)(2\mathcal V+z_*)}{h_m\mathcal V_*}\right].
\end{aligned}
\tag{30}
$$
这里 $w$ 来自完整旧零面排除，不由 $wL=0$ 自行付款。

最后两次恢复先在同一前六源商内进行，所有系数取同一 $\sigma_6$ 值：
$$
\delta_S=S-S_*=-\frac{2P_B}{3B},\qquad \delta_b=b-b_*,
$$
$$
E_B=(1-2mR_6)\delta_S
-\frac{2mS_*(m-B)}{h_m\mathcal V_*}\delta_b,
\qquad
R_6=\sigma_6(r/w)=\frac{b(m-B)}{h_m\mathcal V_*}.
\tag{31}
$$
不把未恢复的 $r/w$ 塞入此已取 $\sigma_6$ 的式子，也不反 $1-2mR_6$。

由(28)–(31)及第1节完整付款，有普通理想等式
$$
(P_0,E_0,N_0,P_1,E_1,N_1,P_B,E_B)
=(\delta_c,\delta_C,\delta_F,\delta_\nu,\delta_r,L,\delta_S,\delta_b).
\tag{32}
$$
这是原来源之间的有限可逆三角回填，不要求环约化。

固定恢复顺序为
$$
c,\ C,\ F,\ r,\ \nu,\ \ell,\ S,\ b,
\tag{33}
$$
依次取星值，后一步使用前一步已替换表达式；$\nu$ 的目标差是
$\delta_\nu+m\delta_r$，$\ell$ 的目标差是 $L/m^2$。随后由trace和五行恢复其它坐标。

对任意实际有限表达式 $Q$，逐坐标用
$$
Q-Q^*=\sum_j(Q^{(j-1)}-Q^{(j)}),\quad
X^n-Y^n=(X-Y)\sum_{k=0}^{n-1}X^{n-1-k}Y^k,
$$
$$
AB-A_*B_*=(A-A_*)B+A_*(B-B_*),
$$
$$
U^{-1}-U_*^{-1}=-\frac{U-U_*}{UU_*}.
\tag{34}
$$
这给(26)每个有限DAG节点的字面八差乘子，包括整个 $D$、trace、$F$ 及mean的变化；不能只恢复row而漏其余数据。由(32)全部返回原八来源。

## 7. w、v、u和原单位逆的有限下降

换元(4)满足真实算子身份
$$
\widehat D=\phi D\phi^{-1},\quad
\widehat{\boldsymbol d}=\phi\boldsymbol d,\quad \widehat F=F.
\tag{35}
$$
记 $O_i^{\rm old}$ 是已经 $v=1$、尚未改变local参数的原十五值。则在八差回填后
$$
O_i^{\rm old}=w^{e_i}\widehat O_i+\text{原八来源的有限组合},
\tag{36}
$$
其中
$$
e_i=1\ (i=1,6,11),\qquad e_i=2\ (i=2,7,12),
\qquad e_i=0\text{ 对其余九项}.
$$
两个二阶系数的所有贡献都按(13)运输。没有引入 $\sqrt w$，也未自由选择另一条物理曲线。

更早的Gram除以 $v_{\rm old}$ 使十个 $P/N$ 值各乘
$v_{\rm old}^{-3}$，五个mean值各乘 $v_{\rm old}^{-2}$。
$\tau$、$\kappa$ 和三个位置不因这一统一Gram倍数被改成独立参数。
在原环中取 $u=0$ 的差也由(34)保成有限 $u$ 倍。

因此，(26)先借 $w^{-e_i}$、再借相应 $v$ 幂接回全部原十五标签，并由(32)返还八差，给 $I+(u)$ 中一个已付单位的普通组合。

最后消去每个局部化逆。若一个先前原证书为
$$
1=eU+\sum_j a_j O_j+a_u u,
\tag{37}
$$
则在原商中以多项式 $e$ 替代 $U^{-1}$。对任一有限负幂，使用
$$
1-(eU)^n=(1-eU)\sum_{k=0}^{n-1}(eU)^k
\tag{38}
$$
给实际有限乘子。对 $v,p,w$ 及(16)的各单位依其原付款顺序重复此规则。

于是(26)的已付右端 $K_{13}\mathscr S^{10}$ 最终给(2)。字段不可约性、恢复、逆下降和全积拼接均没有删除任何原nil或厚度。机器实际展开到规范各域base；未规范原位置/尺度的部分由(28)–(38)给完整有限普通证明，不冒称机器已展开全部高维原坐标。

## 8. B/C真实交换给对应的v零面

定义原标签交换 $\sigma$：
$$
B\leftrightarrow C,\quad b\leftrightarrow c,\quad
u\leftrightarrow v,\quad w\leftrightarrow r,\quad
h_{\rm Gram}\leftrightarrow j.
\tag{39}
$$
同时交换两个simple位置及它们的真实评价列。$a,\kappa,p,q,s,\ell$ 保持；local三jet与其top trace权不变。

在(1)的代数上，这只是两个simple因子的置换 $\Pi$。逐项有
$$
\tau^\sigma=\tau\circ\Pi^{-1},\qquad
D^\sigma=\Pi D\Pi^{-1},\qquad
\boldsymbol d^\sigma=\Pi\boldsymbol d,\qquad F^\sigma=F.
\tag{40}
$$
由(10)–(11)，完整 $P,N$ 值及五mean坐标按同一置换运输；其余真实最高/二阶原系数、Gram、rank及固定对称 $K$ 的条件也仅重标两个simple点。初始单位集合在该交换下不变。

因此对(2)的完整普通多项式身份施 $\sigma$ 就给(3)。这一步没有将 $u=0$ 中的 $m,g,h_m,w$ 付款当成一般图付款；它运输的是已完成的整个原证书。也不要求 $B,C$ 合并或选一个代表根。

## 9. 可核验来源与完成边界

本次冻结源：

- immutable blob **1ee17474d488d345f9a9b9bd8c9debb86995cefd**；
- 63025 ASCII字节；
- SHA256 **d13c226a96c55a9595a5497f7a12300a02c77a558ccd0897f4abda6fe98ae20c**。

完整输入：

- immutable blob **0cdf2953f7652093061d992dd570e8ff4dcd8531**；
- 39348 UTF-8字节；
- SHA256 **7c6504a30101f3069f4693c56e6806b3d52fcc7be090f496ad356f84c802646c**。

全部实际数学记录、回执、普通基证书及完整有限DAG已归档：

[4134完整metadata](../notes/2026-11-30-unit311-wholeC40-all-fields-FIRST-complete-return-8542-metadata.json)，
blob **0d83efd5a099de299ed2cc10bec42346d01deb18**。

stdout为196581字节，SHA256
**c18e6e2ba6aa782fa86878fd77438ed4d8051bef0dee21252e96cbb15988620d**。
本文没有索取系数后另跑、重放旧源、补某个字段或改变预登记目标。

最终结论严格是整个 $u=0$ 原面ordinary空，以及真实交换后的整个 $v=0$ 原面ordinary空。一般311仍保所有 $u,v\ne0$ 原位置与原高系数相容；本文不据此宣布整个311或普通ISP完成。
