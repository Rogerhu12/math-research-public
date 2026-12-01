# R150：整 Xi 两条 second-Gram 共同零面的三条真实 mean、实际二阶矩定义与固定32维全源普通输入

作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root。  
AI-assisted GPT-6 Astra Pro。日期：2026-12-01（UTC）。  
性质：新输入的纯手证明和完整静态规格。数学程序、import、AST、pilot及本输入执行次数均为0。
本文不预告成员、排空或新的单位。

## 1. 唯一范围、原来源与不重复的输入

只在同一一般311、真实3A+B+C的原图
$$
J_M=I+(\mathcal D,\Xi,M_B,M_C),\qquad
\mathcal D=\kappa\delta_{\rm raw}^2
\tag{1}
$$
工作。两个M仍是4280的实际second-Gram头，不能替换为自由参数。

直接来源为：

- 4284，baa3f4767f752bcae098f9acc567a319274cee85，
  16554B/674换行，
  SHA256 3df6d5fa624b7306602b9d187b785d70d40742c177ac3cdad543951f4557f6a9：
  全actual even恢复、原N4平方、P/K²、R8²及完整普通费用；
- 4280，5a5b1e7ee147afe677fbabd9db1d5a428ec3a245：
  两个M的实际Gram来源和所有once-delta费用；
- 4266，50eea3e6063ea276eaeda99f5ddf0fa5c8ca678f：
  同图even/profile、H4只平方、全原节点和mean；
- 4269，09459053b7a9176420d1ded73afd159bcf72b6c9：
  实际Z阶段、全部物理尺度及末代Zsharp费用。

本输入首次把同一个P/K²环境中的三个真实mean全部形成，
另保实际二阶矩的定义差，再在完整32维环境内检验固定旧支持的32次幂。
这不是4215的QQ(t)[m]七源Euclid，不是4233两A/20minor/S81，
也不是原ell零、p零或任何已成功输入的重播。

已知旧输入的未返回部分不嵌入本源。
本篇也不把4282的3600位置环拿来重算判别式。
全部尚未用的原P/N/mean/位置方程保持原样；本输入只给一个新的充分排除测试。

## 2. 一般even原矩阵必须先保两条精确定义

沿4284，采用eta=epsilon²/kappa、tau(eta)=1，
不引入epsilon/sqrt(kappa)。归一记号为
$$
U=u/m,\quad W=v/m,\quad Z=\kappa p/m,\quad
\omega=V/m^2,\quad r=\omega/Z,\quad a+b+c=1.
$$
旧m/kappa/p/u/v/u-v/V/ell以及b/c都只沿同一whole-Dcal-zero范围使用。

本源的原六变量多项式环明确取
$$
\mathbb Q[g,b,c,U,W,\ell],
\quad a=1-b-c,\quad Z=1-bU-cW .
\tag{2}
$$
所以本源不在自由a/Z环中擅自声称D1首坐标是1。
(2)来自原质量和m=kappa p+bu+cv的精确定义。
若最外原呈示另立了这些变量，其差
$$
e_a^{\rm def}=a+b+c-1,\qquad
e_q^{\rm def}=Z+bU+cW-1
$$
必须先按原定义源返回，再用本节的有限多项式差商运输。
这个定义层不替代下文V的实际二阶矩定义。

令
$$
e=g-a,\quad S=2Ze,\quad h=eU,\quad j=eW,\quad T=bc\ell.
$$
在(eA,epsilon,eta,eB,eC)顺序中，完整even矩阵为
$$
D_M=
\begin{pmatrix}
Z&0&0&bU&cW\\
0&-2Z&0&0&0\\
aZ+S&0&Z&bh&cj\\
aU+h&0&U&0&c\ell\\
aW+j&0&W&b\ell&0
\end{pmatrix}.
\tag{3}
$$
epsilon对角的-2Z必须保在矩阵trace里。
对函数坐标X=(X0,X1,X2;XB;XC)，
tau X=aX0+X2+bXB+cXC。
本节所有函数乘积的epsilon一次坐标都为0，
所以不以一项没有来源的kappa=1替代一般代数乘法。

直接乘原矩阵，得到
$$
d=D_M1=(1,0,d_2;B;C),
\quad d_2=g(1+Z)-a,
\quad B=gU+c\ell,\quad C=gW+b\ell,
$$
$$
f=\tau d/2=g+T.
\tag{4}
$$
程序首先完整形成(3)，再实际计算D1和tau(D1)/2，核(4)。
没有先固定一个自由F再变动Gram。

## 3. 全部原simple mean和weighted mean

令
$$
g_B=(U,0,h;0;\ell),\qquad
g_C=(W,0,j;\ell;0).
$$
三个实际原来源先定义为
$$
E_B=\tau(g_B^2)-2(D_Md)_B-2B^2+4fB,
$$
$$
E_C=\tau(g_C^2)-2(D_Md)_C-2C^2+4fC,
$$
$$
E_\Sigma=\operatorname{tr}(D_M^2)-4\tau(d^2)+8f^2.
\tag{5}
$$
这些是完整原mean，不是对两个node多项式任取的系数。
源将先在(2)的六变量多项式环中逐项构造(5)，再核下面的收项。

记
$$
\sigma=U+W,\quad \pi=UW,\quad q=bU+cW=1-Z,\quad n=b+c=1-a,
$$
$$
S_{2,\rm act}=bU^2+cW^2=\sigma q-\pi n.
\tag{6}
$$
定义
$$
K_g=2g-a-2g^2,\quad
V_g=2a+4g(f-1)-2gZ,\quad
J_g=4f-2g\sigma+(2a-1)\ell.
$$
完整(5)逐项给
$$
E_B=K_gU^2+V_gU+c\ell(J_g-2gU),
$$
$$
E_C=K_gW^2+V_gW+b\ell(J_g-2gW).
\tag{7}
$$
例如(D_Md)_B=gU+Ud2+c ell C；没有遗漏U d2或C的交项。

因此定义两条对称原mean行
$$
\begin{aligned}
E_L=E_B+E_C={}&
K_g(\sigma^2-2\pi)+V_g\sigma\\
&+\ell\{nJ_g+2gq-2gn\sigma\},
\end{aligned}
$$
$$
E_0^{\rm lin}=-WE_B-UE_C
=-\pi(K_g\sigma+2V_g)+\ell(2gn\pi-qJ_g).
\tag{8}
$$
这里使用cU+bW=n sigma-q、cW+bU=q，均是字面恒等。

原simple差U-W是旧单位，
所以完整反向为
$$
(U-W)E_B=UE_L+E_0^{\rm lin},\qquad
-(U-W)E_C=WE_L+E_0^{\rm lin}.
\tag{9}
$$
本输入没有因取对称值丢掉一个mean。

同一矩阵直接给
$$
\operatorname{tr}D_M^2
=6Z^2+2(2g-a)S_{2,\rm act}+2T\ell,
$$
$$
\tau d^2
=a+2d_2+g^2S_{2,\rm act}+2gT\sigma+Tn\ell .
\tag{10}
$$
所以第三条原行始终取
$$
\begin{aligned}
E_\Sigma={}&6Z^2+2(2g-a)S_{2,\rm act}+2T\ell\\
&-4\{a+2d_2+g^2S_{2,\rm act}+2gT\sigma+Tn\ell\}+8f^2.
\end{aligned}
\tag{11}
$$
源必须形成(10)(11)并核与(5)一致。
尤其此时不使用S2act=2(1-rZ)代换来缩短(11)。

## 4. 同一(r,Z)恢复像及实际二阶矩独立行

沿4284的原普通恢复，以下带0对象均为恢复像：
$$
g_0=3/r,\quad f_0=1-Z-r/4,\quad T_0=f_0-g_0,
$$
$$
a_0=\frac{3(4+4r-2rZ-r^2)}{4r^2},\qquad n_0=1-a_0,
$$
$$
\sigma_0=2+\frac{Z(5-r)}{T_0},\qquad
\pi_0=\sigma_0^2-2\sigma_0+2rZ-\frac{2rZ^2}{T_0}.
\tag{12}
$$
r、Z、T0均由4284逐层付款；不倒f0、n0、q或Ar。
本文下文的纯函数省略下标0，但actual-minus-recovered误差不省略。

记4284的完整普通差为
epsilon_f=f-f0、epsilon_g=g-g0、
epsilon_a=a-a0、epsilon_sigma=sigma-sigma0、
epsilon_pi=pi-pi0。
它们的精确来源仍是4284(13)(16)(18)(19)，含N2、Xi、两M、
原P0/N0/E0、实际DeltaD/DeltaF和所有一次odd来源。

额外的实际二阶矩行定义为
$$
E_V=\sigma_0(1-Z)-\pi_0(1-a_0)-2(1-rZ).
\tag{13}
$$
由原V=m²-(bu²+cv²)/2的定义，字面
$$
\boxed{
E_V=-q\,\varepsilon_\sigma
 +(1-a)\varepsilon_\pi-\pi_0\varepsilon_a.}
\tag{14}
$$
若外层另立Vraw，其定义差
Vraw-m²+(bu²+cv²)/2的两倍除m²还须加在(14)右边。
本源采用V的原定义记号，所以这项为已绑定定义层，不是新的自由关系。

一般在裸(r,Z)环中，恢复像的sigma q-pi n未必等于2(1-rZ)。
因此(13)作为一个完整独立输入行保留；
它绝不被从(8)(11)先删掉。

## 5. 正清分母的全部整数定义

以下都是QQ[r,Z]中的固定多项式：
$$
F_n=4r-4rZ-r^2,\qquad t=F_n-12=4rT_0,
$$
$$
A_n=3(4+4r-2rZ-r^2),\qquad N_n=4r^2-A_n,
$$
$$
Q_n=4rZ(5-r),\quad S_n=2t+Q_n,
$$
$$
\Pi_n=Q_n^2+2Q_nt+2rZt^2-8r^2Z^2t,\qquad
D_n=S_n^2-4\Pi_n,
$$
$$
E_n=4r^2N_nS_n(1-Z)t-N_n^2\Pi_n-16r^4t^2(1-Z)^2,
$$
$$
L_n=4r^3tD_n .
\tag{15}
$$
因此
$$
a_0=A_n/(4r^2),\quad n_0=N_n/(4r^2),\quad
f_0=F_n/(4r),\quad T_0=t/(4r),
$$
$$
\sigma_0=S_n/t,\quad \pi_0=\Pi_n/t^2.
$$
令
$$
E_{\rm wt}=n_0\sigma_0q-n_0^2\pi_0-q^2,\qquad
D_{\rm wt}=\sigma_0^2-4\pi_0.
$$
准确有
$$
E_{\rm wt}=E_n/(16r^4t^2),\quad
D_{\rm wt}=D_n/t^2,\quad
\ell_0=T_0D_{\rm wt}/E_{\rm wt}=L_n/E_n.
\tag{16}
$$
这正是有序权恢复后bc(U-W)²与(U-W)²的值；
没有用未付的S2act替换Ewt。

把(12)(16)代入完整(8)(11)(13)，得到四个有理原行。
固定正乘
$$
D_{\rm clear}=8r^4t^3E_n^2.
\tag{17}
$$
程序使用只跟踪r、t、En正幂的有理表示，不factor、不反新参数头。
实际形成中的极阶上界为：

| 原行 | r极阶 | t极阶 | En极阶 |
|---|---:|---:|---:|
| EV | 2 | 2 | 0 |
| EL | 4 | 2 | 2 |
| E0lin | 3 | 3 | 2 |
| EΣ | 4 | 2 | 1 |

因此(17)逐行正清，结果都是整数多项式。
所有四行都从完整有理式形成，再核分子/分母恒等；
不以事先挑选的短余式替代原行。

固定五个输入分子按下列次序：
$$
N_0=K^2,\quad N_1=D_{\rm clear}E_V,\quad
N_2=D_{\rm clear}E_L,\quad
N_3=D_{\rm clear}E_0^{\rm lin},\quad
N_4=D_{\rm clear}E_\Sigma .
\tag{18}
$$
K²不附加Dclear因子。
实际配对的分母为1,Dclear,Dclear,Dclear,Dclear；另保存每行未统一前的真实极阶。
正清只使用旧单位，不能被误读为裸未局部化理想的相等。

由(15)，total degree界为
deg t≤2、deg Sn≤3、deg Pi_n和Dn≤6、deg En≤10、deg Ln≤11。
逐项代(8)(11)给全部Ni total degree≤33。
这些是执行前的静态界，实际次数只待真实执行返回。

## 6. 每条原mean的完整有限回返

对actual D_M与原D之间的h/j误差，完全保4284(4)(6)。
对原odd epsilon交项，不令delta一次为零；mean中相应二次及混合项仍返回原Dcal及M源。

为逐项说明，若Dactual=D_M+DeltaD，dactual=d+Delta d，
Factual=f+Delta f，gi,actual=gi+Delta gi，则
$$
\begin{aligned}
E_i^{\rm actual}-E_i^M={}&
2\tau(g_i\Delta g_i)+\tau((\Delta g_i)^2)\\
&-2(D_M\Delta d+\Delta Dd+\Delta D\Delta d)_i\\
&-4d_i\Delta d_i-2(\Delta d_i)^2\\
&+4f\Delta d_i+4\Delta f\,d_i+4\Delta f\,\Delta d_i .
\end{aligned}
\tag{19}
$$
weighted差完整为
$$
\begin{aligned}
E_\Sigma^{\rm actual}-E_\Sigma^M={}&
2\operatorname{tr}(D_M\Delta D)+\operatorname{tr}(\Delta D^2)\\
&-8\tau(d\Delta d)-4\tau((\Delta d)^2)
+16f\Delta f+8(\Delta f)^2 .
\end{aligned}
\tag{20}
$$
原m归一的各幂保持同一原单位乘子。
(19)(20)也用于独立raw质量/trace/Gram定义差；
不冻结D或F后只改一条坐标。

从actual symmetric函数到(12)恢复像采用固定变量顺序
(a,g,f,sigma,pi)。
这里q=1-Z固定，T=f-g，
$$
E=(1-a)\sigma q-(1-a)^2\pi-q^2,\qquad
\ell=(f-g)(\sigma^2-4\pi)/E .
$$
对于F=EL、E0lin、EΣ，各自E²F都是该五变量的多项式，记为N_F。
令actual和recovered端点用下标act、rec表示。
普通差明确为
$$
\boxed{
F_{\rm act}-F_{\rm rec}
=\sum_j\varepsilon_j
\left\{
\frac{\Gamma_j(N_F)}{E_{\rm act}^2}
-\frac{N_{F,\rm rec}(E_{\rm act}+E_{\rm rec})\Gamma_j(E)}
 {E_{\rm act}^2E_{\rm rec}^2}
\right\}.}
\tag{21}
$$
Gamma_j是按上述固定顺序的有限多项式差商：
把一个变量的X^d-Y^d替换为
(X-Y)sum_{l=0}^{d-1}X^{d-1-l}Y^l，再逐变量望远镜相加。
因此(21)包含所有交项，不要求某个混合端点的E可逆。
只用两个actual/rec端点的旧单位。

(18)的原父行于是严格绑定为：

- N0：4284(25)–(30)的全部H4平方、2H4 RY、RY²；
- N1：(14)乘Dclear；
- N2：Dclear乘原EB+EC，减(19)(21)的完整费用；
- N3：Dclear乘原-W EB-U EC，减同一完整费用；
- N4：Dclear乘原weighted mean，减(20)(21)的完整费用。

这里没有用“ordinaryError属于某理想”的字符串替代新恢复单位。
实际父值、原源、有限差商和每个旧逆的来源都已由(14)(19)–(21)及4284固定。
机器将核本次的universal raw和六个pure父行恒等；
它不伪称重新执行了全部旧物理证书。

## 7. 六个原支持因子的普通见证

固定支持多项式是
$$
\boxed{S_{\rm old}=rZt\Pi_nD_nE_n.}
\tag{22}
$$
它不包含f0、n0、q、Ar、某个新resultant或某个消元pivot。

逐因子的实际来源是：

| 因子 | 同一原图上的支付 |
|---|---|
| r | omega/Z，原V、m、p、kappa |
| Z | kappa p/m |
| t | 4rT0，T0由T=bc ell及epsilon_f-epsilon_g |
| Pi_n | t²pi0，pi0由原UW及epsilon_pi |
| Dn | t²(sigma0²-4pi0)，原(U-W)²及完整恢复差 |
| En | 16r⁴t²Erec，原bc(U-W)²及完整恢复差 |

为明确后两项，记n=1-a、n0=1-a0，则
$$
D_{\rm rec}-D_{\rm act}
=-\varepsilon_\sigma(\sigma_0+\sigma)+4\varepsilon_\pi,
$$
$$
\begin{aligned}
E_{\rm rec}-E_{\rm act}
={}&\varepsilon_a\{q\sigma_0-(n_0+n)\pi_0\}
-nq\varepsilon_\sigma+n^2\varepsilon_\pi .
\end{aligned}
\tag{23}
$$
Eact=bc(U-W)²是字面；不把它改成含未付V关系的表达。

若1-eA Aactual=etaA且Aactual-Arec=epsilonA，
则1-eA Arec=etaA+eA epsilonA。
乘积及正幂采用有限几何和。
所以这些六因子各有绑定的普通见证，最后
$$
1-e_SS_{\rm old}=E_S\in J_M.
\tag{24}
$$
程序不计算一个未知纯参数因子的逆；
末端只引用(24)的已显示原单位运输。

## 8. 完整平方环境和不反新头的首一Z二次

固定4284两个多项式：
$$
P=32r^2Z^2+4r(r^2-12r+66)Z-3r^4+20r^3-28r^2+24r-96,
$$
$$
K=16r^2Z^2+2r(5r^2+28r-136)Z+r^4+8r^3-52r^2-16r+96 .
\tag{25}
$$
令
$$
A_r=2r^2+20r-101,\quad H_r=5r^2+28r-136,
$$
$$
B_r=-5r^4+4r^3+76r^2+56r-288,\quad
C_r=r^4+8r^3-52r^2-16r+96,
$$
$$
L=P-2K,\quad u=A_rH_r+2B_r-L,\quad v=4A_r^2-2u .
$$
4284给出
$$
R_8=B_r^2+A_rH_rB_r+4A_r^2C_r=uP+vK .
$$
故设R=R8²/81，完整ordinary父式为
$$
\boxed{
R=\frac{u^2P+2uvK}{81}P+\frac{v^2}{81}K^2.}
\tag{26}
$$
这包含P²和PK的交项；不把K的一次值付掉。

R首一16，且
$$
R(0)=c_0=44160^2/81\ne0.
$$
定义真正多项式
$$
e_r=-\frac{R-c_0}{rc_0},\qquad re_r=1-R/c_0.
\tag{27}
$$
除r只是分子已有r因子的准确移次，并非在底环反r。

写P=32r²Z²+P1 Z+P0，定义
$$
\widetilde P=Z^2+\frac{e_r^2}{32}(P_1Z+P_0).
$$
其系数按首一R逐项短除：
$$
\widetilde P=\overline P+RQ_{\rm bar},
\quad \overline P=Z^2+b(r)Z+c(r),\quad\deg b,\deg c<16.
$$
完整原返回为
$$
\boxed{
\overline P=\frac{e_r^2}{32}P+
R\left\{\frac{2-R/c_0}{c_0}Z^2-Q_{\rm bar}\right\}.}
\tag{28}
$$
反向乘32r²即可：
$$
P=32r^2\overline P+
R\left\{\frac{2-R/c_0}{c_0}P-32r^2B_{\rm bar}\right\},
$$
其中Bbar是(28)的大括号。
只有非零有理常数被除；原R/平方厚度未变。

固定完整环境
$$
\mathcal A=\mathbb Q[r,Z]/(R,\overline P)
\tag{29}
$$
是自由QQ空间，基严格为
$$
1,r,\ldots,r^{15},Z,rZ,\ldots,r^{15}Z.
\tag{30}
$$
其维数32。没有factor、选根、约化或先按新支持局部化。

## 9. 固定全160列与目标32的充分必要依据

对每个i=0,…,4和(30)每个基元m_j，
程序依固定i优先、Z块优先、r递增顺序形成全部160列，
逐列完整短除并核
$$
N_i m_j=C_{ij}+Q^R_{ij}R+Q^P_{ij}\overline P.
\tag{31}
$$
所有Cij保全32坐标，所有QR/QP保完整原多项式。
即使前列产生常数，也继续形成并验证其余原行和全部160列。

在任意QQ维数至多32的代数B中，
$$
B[S_{\rm old}^{-1}]=0
\quad\Longleftrightarrow\quad S_{\rm old}^{32}=0\text{ in }B .
\tag{32}
$$
这是乘法S的nilpotence指数至多dim B，不要求B约化。
零代数、全零输入行、降秩以及重复根都包含在此固定规则中。
取B=A/(N0,…,N4)即得固定目标的严格依据。

因此这次唯一目标预定为
$$
\boxed{S_{\rm old}^{32}\in(N_0,\ldots,N_4)\subset\mathcal A.}
\tag{33}
$$
不是以试算得到的rank或因式个数调整幂。
若目标非成员，保存全160列、完整变换和左非成员见证；
不改算法、行序、支持或幂重跑。

线性求解只清每列和目标的有理整数分母。
固定首非零pivot、全部160列顺序，以整数行消元并做整数content归一。
同时附完整32阶单位阵，逐行核所有变换对原160列及目标的作用。
成员时free coordinates固定0；非成员时给一个消去全部160列、
但不消目标的明确左向量。
任何pivot都是有理数，不是被偷反的参数多项式。

## 10. 实际S32的每条边与六父cofactor回返

先对全部32个基元形成并核
$$
S_{\rm old}m_j=T_j+A_jR+B_j\overline P.
$$
令R0=1、H0R=H0P=0。
固定执行32次完整乘法；每一步核
$$
S_{\rm old}R_{k-1}=R_k+J_k^R R+J_k^P\overline P,
$$
$$
H_k^R=S_{\rm old}H_{k-1}^R+J_k^R,\qquad
H_k^P=S_{\rm old}H_{k-1}^P+J_k^P .
\tag{34}
$$
所以字面S_old^k=Rk+HkR R+HkP Pbar。
左边始终是(22)的实际S；不能改成一个裸规范代表的32次幂。
大型系数用有限DAG保存，所有局部边都按原多项式完整回核。

若全列求解返回alpha_ij，程序进一步核原多项式身份
$$
R_{32}=\sum_i c_iN_i-Q_RR-Q_P\overline P,
\quad c_i=\sum_j\alpha_{ij}m_j .
\tag{35}
$$
不是只核32维向量相等。
结合(34)，再用(28)(26)替换环境父行，得到
$$
\boxed{
S_{\rm old}^{32}
=A_PP+A_KK^2+A_VE_V+A_LE_L+A_CE_0^{\rm lin}+A_\Sigma E_\Sigma .}
\tag{36}
$$
全部六个Ai位于QQ[r,Z]，用完整DAG给出；
四条mean/定义父行的系数含同一Dclear正乘。
无未知参数逆，也不删掉任何零cofactor所对应的原行形成与核验。

(36)按§6返回原J_M，再用(24)的固定有限式
$$
\boxed{
1=e_S^{32}S_{\rm old}^{32}
+E_S\sum_{j=0}^{31}(e_SS_{\rm old})^j}
\tag{37}
$$
才给整个J_M的普通1。
本篇当前尚无(33)的执行结果，所以不写1已成立。
若返回非成员，仅说明这五行在此完整环境下的固定目标非成员；
不推出原物理图存在解或新的几何维数。

### 10.1 新cofactor的统一正清幂

这里还可给一个完全执行前的有限幂界。
每个Ni的total degree至多33，乘基元后Z度至多34。
interleaved除法每步工作r度小于16；
减qP乘Pbar时暂时r度至多30、Z度至多top-1。
所以该步的QR项总度至多top+13≤47，
qP总度至多15+top-2≤47。
不能以“原total degree保持不变”替代这一步的实际次数核算。

S乘基元的Z度至多27，同样给局部QR/QP总度至多40。
于是(34)的H32总度至多31乘26加40，即846。
(28)中Pbar_R总度至多18、Pbar_P至多30；
(26)中P的乘子至多12、K²的乘子至多8。
因此(36)六个最终cofactor DAG总度至多876，统一用900足够。

令原旧单位w=kappa p m。实际有
$$
r=V/w,\qquad Z=(\kappa p)^2/w.
\tag{38}
$$
所以w^900正清本次全部新cofactor。
(36)的左边可明确写成
$$
w^{900}S_{\rm old}^{32}
=w^{68}\{w^{26}S_{\rm old}\}^{32}.
\tag{39}
$$
全由已付旧单位组成。
旧六父行自己的乘子、逆和once-delta费用仍按§6及4284原完整身份复合；
本次不增加未知分母或凭标签付一个新逆。
这只补齐ordinary回返的统一有限幂，不改变任何源、列、目标或算法。

## 11. 完整源、独立输入、预算与真实退出

静态源：
8c380e723c5452537408476044a3fe288a90b918，
35771B/823换行，
SHA256 129ad4e3c54da0bb2d45102b7d5f6ea88bf7ce750e52a5687cedf5f0a73d3697。

独立精确JSON：
84fb34a183c1b738132021a05d215ad5ca19ee8e，
2246B/119换行，
SHA256 0a42fa14932ba2a49a7ec7b41d1408e0f3d53400d6b0ac28effd431dbe500d31。
JSON绑定源blob/SHA、全部P/K及Ar/Hr/Br/Cr整数系数数组、
三个旧proof身份、五行顺序、32基、160列顺序、六支持、目标32，
以及唯一临时证书路径。

固定一次完整预算由root预定为：

- 内层从首个可读monotonic时钟起绝对900秒，后续imports全部计入；
- 进程地址空间6GiB，即6442450944字节；
- 外层960秒，只接收/终止同一子进程，不作第二次数学；
- 一般even六变量构造、全行/全部核验、模型、160列、
  全32边、消元、普通父DAG、证书写出和hash都包含在内层900秒。

旧41f805474345dd4751baf1db9543392edfae31a1及027b6255438c39c6f319f33d32ad15419a425540
均为尚未登记、未执行的静态中间稿，不作为本次调用的身份。
最终源只新增CPython整数到JSON的编码设置：在import sys后，
若该接口存在即set_int_max_str_digits(0)。数学使用int/Fraction，未引入float系数；
该编码设置不改变五源、列序、S32或预算。

源先import time并立即记START，随后装signal/resource，
alarm只设为900减已用时间；不在完成imports后重置预算。
没有pip数学依赖；若workflow需要安装运输工具，必须用清楚的YAML块，
不得把多行shell变成一个有歧义的标量。

唯一真实调用只能由root在main登记全部不可变源/JSON/本证明，
实际pull/read两份README后发起。
launcher必须把已核JSON字节真实传给stdin；
不能再次出现只保存input但不传input的入口错误。

任何错误、超时或部分回执都如实保存最后已返回phase：
没有终端(36)及证书hash，就不宣称成员或原普通1。
不把source形成的局部检查当作尚未返回的后续目标。

最终计算证书只在RAM或临时目录保存。
公库只保存源、精确输入、证明、run/exit/time/RSS及hash等小回执；
不把展开计算载荷放入公开仓库。
源码的终端明确区分新pure父恒等的机器核验与旧物理父证书的静态复合，
不声称这一次重新运行了全部旧原图证书。

本稿完成时，所有内容仍仅为静态定义与纯手ordinary证明，
没有import、AST、pilot、参数试算、程序执行或旧FIRST重播。
