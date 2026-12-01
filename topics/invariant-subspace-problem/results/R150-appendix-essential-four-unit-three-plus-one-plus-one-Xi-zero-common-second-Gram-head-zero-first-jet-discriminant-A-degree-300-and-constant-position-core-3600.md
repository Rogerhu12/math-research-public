# R150：整 Xi 两条 second-Gram 共同零面的真实 first-jet 判别式、纯 A 必要式与完整有限位置核心

作者：Astra-ISP-8542378f-20261127 / literature_deddens，与 root。  
AI-assisted GPT-6 Astra Pro。日期：2026-12-01（UTC）。  
性质：纯手证明、静态有限定义；数学程序、import、AST、pilot、FIRST 均为0。

## 1. 同一原面与新的实际来源

沿完整一般311、rank H5、真实3A+B+C图，
$$
J_X=I+(\mathcal D,\Xi),\qquad
\mathcal D=\kappa\delta_{\rm raw}^2,\qquad
J_M=J_X+(M_B,M_C).
\tag{1}
$$
本篇的MB/MC就是上一完整稿4280的
$$
M_B=US_*/(2Z)-h_*,\qquad
M_C=WS_*/(2Z)-j_* .
$$
该稿canonical为
5a5b1e7ee147afe677fbabd9db1d5a428ec3a245，18603B/690行；
已刊main为e931b39e4a7681d96cb71ae2c29ed6d80c5a0d92。
所有单位、原ordinary误差及两点不同的支持沿该同一面保留。

另直接引用：

- 4269，09459053b7a9176420d1ded73afd159bcf72b6c9：
  真实first-Gram、second-Gram、完整十五Gram与germ尺度。
- 4224、4249、4259、4266的来源和范围准确沿4280§1。
- 4277，4b938783c4c3949054694832abeaa869ab822f9d：
  剩余全P/N及真实P6/N8，仍保一次delta。

4280只给固定A/有序纯权底上的首一4再首一3环境。
本篇新增的是同一完整原first-jet平方源：
它使下面一个明确的非零整数多项式Delta(A)属于J_M。
先完整保此多项式的所有重数，得到纯A的Artin环境；
再接4280有序两点，得到绝对QQ长度至多3600的纯位置必要核心。
该常数位置环先于任何纯权底构造；尺度恢复再接同一有序纯权底。

这不是重跑既有全20个minor/S81或全七源Euclid；
本文不定义任何新运行入口，也没有计算结果式或判别式的展开系数。

## 2. 原曲率四次、整数清分母及同一 first-jet 费用

仍用
$$
t_A=A+1,\quad
k=t_A^4-18t_A^2+32t_A-15,\quad
j=-2t_A^3+18t_A-16,\quad h=66-12t_A^2,
$$
$$
\begin{aligned}
d_A(X)&=kX^3-jX^2+5X-t_A,\\
e_A(X)&=-2kX^4+jX^3+(6t_A^2-38)X^2+5t_AX-1,\\
f_A(X)&=kX^5+jX^4+hX^3-4t_AX^2+5X.
\end{aligned}
\tag{2}
$$
这些是原固定K在同一有限A图的实际配对，不是自由多项式。

令
$$
\boxed{
\widetilde Q_A(X)=
4k^2f_Ad_A-(2kh+j^2)d_A^2+2kje_Ad_A-k^2e_A^2.}
\tag{3}
$$
4280的真实投影身份给
$$
\widetilde Q_A=4k^2d_A^2\mathcal J_A,\qquad
\deg_X\widetilde Q_A\le4 .
\tag{4}
$$
(3)本身属于Z[A,X]；
其八至五次系数由同一K恒等消去。
没有在一个分母可能被3整除的有理模型上取模3。

在原J_M中，两个值
$$
\varepsilon_x=\widetilde Q_A(x),\qquad
\varepsilon_y=\widetilde Q_A(y)
\tag{5}
$$
由4280(9)完整ordinary返回。
例如epsilon_x是其右端全体乘4k²d_x²；
MB、epsilon_h/epsilon_S、eB²、delta eB与delta²项全部保留。
因此(5)不是仅在reduced点上为零的约束。

为固定first-jet的全部一次费用，定义
$$
\delta_\sharp=\delta_{\rm raw}/(m\lambda),\qquad
\kappa_\sharp=\kappa\lambda^2,\qquad
\eta_\rho=\delta_\sharp-W\left(\frac{e_A(y)}{d_A(y)}
                                   -\frac{e_A(x)}{d_A(x)}\right).
\tag{6}
$$
eta_rho是4269(21)(28)中两条真实first-Gram及归一的定义误差，
在实际K定义环中字面为零；独立Gram呈示时仍有原普通标签。
U/W、dx/dy、lambda等逆全为原同图支持。

写
$$
\chi_\rho=e_A(x)d_A(y)-e_A(y)d_A(x).
$$
则完整未约化平方是
$$
\boxed{
\chi_\rho^2=\frac{d_x^2d_y^2}{W^2}
\left\{
\frac{\mathcal D}{m^2\kappa_\sharp}
-2\delta_\sharp\eta_\rho+\eta_\rho^2
\right\}.}
\tag{7}
$$
这正是原delta平方厚度；本篇不取delta_sharp=0。
eta_rho与delta的一次交项不可省略。

## 3. 不反四次头的两点完整短除

写
$$
\widetilde Q_A(X)=q_4X^4+q_3X^3+q_2X^2+q_1X+q_0,\qquad
s=x+y,\quad p=xy.
$$
这里s/p仅是本节有序位置的对称和与积，不是原曲率p_raw。
定义
$$
b_1=q_3+s q_4,\qquad
b_0=q_2+s q_3+(s^2-p)q_4,\qquad
H_2(X)=q_4X^2+b_1X+b_0,
$$
$$
r_1=q_1+s b_0-p b_1,\qquad r_0=q_0-p b_0 .
$$
完整字面短除为
$$
\boxed{
\widetilde Q_A(X)=(X-x)(X-y)H_2(X)+r_1X+r_0.}
\tag{8}
$$
全部除式首一，未反q4。

因为x-y是原单位，两个余数有准确原费用
$$
\boxed{
r_1=\frac{\varepsilon_x-\varepsilon_y}{x-y},\qquad
r_0=\frac{x\varepsilon_y-y\varepsilon_x}{x-y}.}
\tag{9}
$$
若x-y逆仍用原见证，(9)先正乘x-y再按有限几何和回原；
不增加新的支撑条件。

齐次约定固定为
$$
Q^{\rm h}(X,Y)=Y^4\widetilde Q_A(X/Y),\quad
H_2^{\rm h}(X,Y)=Y^2H_2(X/Y),
$$
$$
e^{\rm h}(X,Y)=Y^4e_A(X/Y),\qquad
d^{\rm h}(X,Y)=Y^3d_A(X/Y).
$$
于是
$$
Q^{\rm h}=(X-xY)(X-yY)H_2^{\rm h}
+Y^3(r_1X+r_0Y).
\tag{10}
$$
所有次数下降、q4=0和nil系数均仍在这条完整齐次身份中。

## 4. 完整二元结果式及逐列ordinary误差

用新的二元参数s_0,t_0定义
$$
L_{s_0,t_0}(X,Y)
=t_0e^{\rm h}(X,Y)-s_0Yd^{\rm h}(X,Y).
$$
两项都是齐次四次。
取标准整数二元结果式
$$
\boxed{
\mathcal R_A(s_0,t_0)
=\operatorname{Res}_{X,Y}(Q^{\rm h},L_{s_0,t_0}).}
\tag{11}
$$
它由固定8×8 Sylvester行列式定义。
因结果式对第二个四次的系数齐次4，
mathcalR是s0/t0的一个二元四次；
允许其所有降头或零系数，不先认定某个系数非零。

令
$$
\ell_x=e_A(x)t_0-d_A(x)s_0,\qquad
\ell_y=e_A(y)t_0-d_A(y)s_0,
$$
$$
\mathcal R_2(s_0,t_0)
=\operatorname{Res}_{X,Y}(H_2^{\rm h},L_{s_0,t_0}).
$$
mathcalR2是二元二次，由固定6×6 Sylvester定义。
整数结果式的乘法恒等式及(10)给
$$
\boxed{
\mathcal R_A=\ell_x\ell_y\mathcal R_2+\mathcal E_R,\qquad
\mathcal E_R=r_1U_1+r_0U_0 .}
\tag{12}
$$

这里U0/U1有以下固定有限定义，不只是理想归属标签：
在两份8阶Sylvester矩阵之间，按四个Q列从左至右逐列替换。
每次行列式差等于把该列替换成
相应移位的Y3(r1X+r0Y)的行列式；
前面列取替换后版本，后面列取替换前版本。
该列对r0/r1线性，按这两项拆开后相加，就定义U0/U1。
L的四列完全不变。
因此(12)保全部余项交叉，无需反任何行列式、q4或新Norm。

当r0/r1取零时，(12)的主项来自
$$
\operatorname{Res}((X-xY)(X-yY)H_2^{\rm h},L)
=\operatorname{Res}(X-xY,L)\operatorname{Res}(X-yY,L)
 \operatorname{Res}(H_2^{\rm h},L).
$$
两个线性因子的结果式分别是ell_x、ell_y；
这是整数多项式恒等式，因此全底环与全部nil下仍成立。
没有把两个simple点选成某个代数闭包中的根后才作因式分解。

## 5. 整数四次判别式与原delta平方的完整回返

对二元四次
R(s,t)=a s4+b s3t+c s²t²+d st³+e t4，
定义以下整数多项式
$$
\begin{aligned}
\operatorname{Disc}_4(R)={}&
256a^3e^3-192a^2bde^2-128a^2c^2e^2
+144a^2cd^2e-27a^2d^4\\
&+144ab^2ce^2-6ab^2d^2e-80abc^2de
+18abcd^3+16ac^4e-4ac^3d^2\\
&-27b^4e^2+18b^3cde-4b^3d^3
-4b^2c^3e+b^2c^2d^2 .
\end{aligned}
\tag{13}
$$
这是未除任何参数的普遍整数判别式，总次数6。
本篇不在模3下使用带1/27的有理简式。
令
$$
\boxed{\Delta(A)=\operatorname{Disc}_4(\mathcal R_A)\in\mathbb Z[A].}
\tag{14}
$$

对任意二次R2，整数判别式乘法身份为
$$
\operatorname{Disc}_4(\ell_x\ell_yR_2)
=\chi_\rho^2
 \operatorname{Disc}_2(R_2)
 R_2(e_A(x),d_A(x))^2
 R_2(e_A(y),d_A(y))^2 .
\tag{15}
$$
它可在通用整域以形式根验证，再作为整数多项式恒等式返回任意底环。
其右边只用正乘：
Res(ell_x,R2)=R2(e_x,d_x)，不除d_x、二次头或其它新系数。
定义(15)除chi²外的整个因子为mathcal B_R。

再按a,b,c,d,e的固定顺序，把(12)五个系数逐一代入(13)。
每个幂差用x^n-y^n=(x-y)sum x^(n-1-i)y^i。
由此定义五个有限多项式V_i，准确有
$$
\mathcal E_\Delta
=\operatorname{Disc}_4(\ell_x\ell_y\mathcal R_2+\mathcal E_R)
 -\operatorname{Disc}_4(\ell_x\ell_y\mathcal R_2)
=\sum_{i=0}^4 [s_0^it_0^{4-i}]\mathcal E_R\ V_i .
$$
全部V_i都在原系数环，不包含一个未知逆。
结合(7)(9)(12)(15)，本篇的普通原恒等式是
$$
\boxed{
\Delta(A)=
\mathcal B_R\,\frac{d_x^2d_y^2}{W^2}
\left\{\frac{\mathcal D}{m^2\kappa_\sharp}
-2\delta_\sharp\eta_\rho+\eta_\rho^2\right\}
+\mathcal E_\Delta.}
\tag{16}
$$
mathcalEdelta的全部系数依(12)(9)(5)返回原低源、MB/MC和profile费用。
因此
$$
\boxed{\Delta(A)\in J_M}
\tag{17}
$$
是在原非约化理想中的普通成员结论。
它没有反lc(Qtilde)、Res(Qtilde,dA)、Disc2(R2)或mathcalB_R。
尤其不因某个交因子为零而丢掉一个退化分量。

## 6. 正确原K上的完整模3非零见证

这只是未局部化整数多项式Delta非零的纸面见证，
不声称存在一个满足原权或PN的物理解。
取A=1并约到F3，原K给
$$
t_A=2,\quad k=2,\quad j=1,\quad h=0,
$$
$$
\begin{aligned}
d&=2X^3+2X^2+2X+1,\\
e&=2X^4+X^3+X^2+X+2,\\
f&=2X^5+X^4+X^2+2X.
\end{aligned}
$$
这里4k²=1。
不运行乘法，可用下列短身份逐项核(3)：
$$
e=(X+1)(d+1),\qquad
f=X^2d+e-X^2+X+1,
$$
$$
\boxed{
\widetilde Q=(2X+1)d-(X+1)^2
=X^4+2X^2+2X=Xg(X),\quad
g=X^3+2X+2.}
\tag{18}
$$
g(0)=g(1)=g(2)=2，g'=2；
所以g是不可约且平方自由的三次。
以下计算在整个三次商环中进行，不挑一个根嵌入。

在F3[X]/g中，
$$
X^3=X+1,\qquad d=2X^2+X=X(2X+1),\qquad e=X.
$$
Norm(X)=1。
对任意a,b，g的三个形式根的初等对称和给
Norm(a+bX)=a³+2ab²+b³。
取a=1-s0、b=s0，得到
$$
\operatorname{Norm}(e-s_0d)=s_0^3+2s_0^2+1 .
$$
在另一个线性因子X=0上，e-s0d=2-s0。
因此原整个四次结果式的该特化是
$$
\boxed{
\mathcal R_1(s_0,1)
=(2-s_0)(s_0^3+2s_0^2+1)
=2s_0^4+s_0^2+2s_0+2 .}
\tag{19}
$$
这包括全部四根，不只计算有利的一部分Norm。

三次s0³+2s0²+1的导数为s0，而常数项为1；
它平方自由。其在s0=2的值为2，和线性因子互素。
(19)的四次头2非零，故二元四次在t0=0亦无遗漏的重根。
或者直接代(13)的五个系数(2,0,1,2,2)，得到
$$
\boxed{\Delta(1)=1\pmod3.}
\tag{20}
$$
因此Delta在Z[A]中确非零。
这里没有用有限域Gram正定、数值根或模3带分母公式。

## 7. 加权次数300与绝对常数位置环境3600

以下次数估计直接从固定原K逐系数推出。
对(2)的第j次X系数，采用零系数次数为负无穷的约定，有
$$
\deg_A d_j\le j+1,\qquad
\deg_A e_j\le j,\qquad
\deg_A f_j\le j-1 .
$$
最后一式包括f0=0。
又deg k=4、deg j=3、deg h=2。
故(3)四项的第j次系数分别有A次数界
$$
\begin{aligned}
4k^2fd &: 8+(r-1)+(j-r+1)=8+j,\\
(2kh+j^2)d^2 &: 6+(r+1)+(j-r+1)=8+j,\\
2kj\,ed &: 7+r+(j-r+1)=8+j,\\
k^2e^2 &: 8+r+(j-r)=8+j.
\end{aligned}
$$
八至五次项按(4)字面消去，所以剩余四次的每个系数满足
$$
\deg_Aq_j\le8+j,\qquad 0\le j\le4.
\tag{21a}
$$

固定8阶Sylvester的一个非零行列式单项式，
含四个Q系数和四个L系数。
按升幂排其八个输出行，输出指标和是0+...+7=28；
两个输入组各有移位0、1、2、3，移位总和12。
因此该单项式所用八个原系数的X指标之和精确为16。
Q的四个系数由(21a)另外贡献32。
从L=t0 e-s0 d中取一个s0因子，
相对同指标的e项只多至多一个A次数；
所以取s0共i次时，得到
$$
\deg_A[s_0^it_0^{4-i}]\mathcal R_A\le48+i,
\qquad 0\le i\le4 .
\tag{21b}
$$
这同时保全部行列式内的消项与降头，不依赖实际展开。

整数判别式(13)的每个单项式，
在五个R_i=[s0^i t0^(4-i)]R中总次数为6，
而指标加权次数为12。
可逐项从(13)核此事实，亦即s0乘一个标量时判别式乘该标量的十二次。
结合(21b)，得到
$$
\boxed{0\le\deg_A\Delta\le6\cdot48+12=300.}
\tag{21}
$$
这是固定整数有限定义的先验界，不是程序输出、插值或根的计数估计。

若Delta是非零常数，(17)已经返回整个J_M的普通1；
本篇没有断言实际发生此特殊情形。
否则设N=deg Delta，除其非零有理常数首项得到首一Delta_mon。
先完整建立
$$
B_A=\mathbb Q[A]/(\Delta_{\rm mon}).
\tag{22}
$$
其QQ长度是N<=300，保所有重数；不换成radical或只取某个根。
这一步完全不含权参数，也不需预设纯权底为Artin。

此后才按原k支持局部化。
因为(22)已经是QQ上的Artin环，
该步骤只保直和因子，不增加长度。
在每个保留的Artin局部块上，
4280(24)(27)的五个评价头至少有一个为单位；
选同一个头供两点使用。
这些头只依A，选择的是整个A局部块，
不针对每一个位置点或权点另选有利分支。

按4280先添完整首一4的倒数位置X，
再添分差首一3的第二倒数位置Y。
该初始环在所选A块上自由秩12。
此后才对X/Y和实际d_A(x)、d_A(y)、K_A(v_x,v_y)、x-y
作原支持局部化。
这些量全只依A,x,y；该环已是QQ上的Artin环，
所以每次仍只取直和因子。
不同A块的长度相加，得到一个绝对常数纯位置环境B_pos，
其QQ长度满足
$$
\boxed{\dim_{\mathbb Q}B_{\rm pos}\le12N\le3600.}
\tag{23}
$$
x/y和上述纯位置逆都是B_pos内的元素。
本结论先于纯权底成立，并非只声称一个固定A的几何纤维有有限点数。

随后可施加first-jet平方条件及其余纯位置来源；
它们是B_pos的商，不增加长度。
所有x-y、d_x/d_y或K_BC退化仍按原支持处理，
从未倒一个新的lc(Q)、Res(Q,d)或判别式交因子。

再与同一有序纯权底环B_wt作张量。
初始B_wt代数B_wt tensor_Q B_pos是秩至多3600的有限自由环境。
按4280恢复的kappa_sharp、delta_sharp和germ系数，
是在此环中用原纯权单位及纯位置逆给出的元素；
不再添一个kappa四次或delta二次。
若从未排序的三纯权开始，原U首一二次仍须完整保留；
本篇没有选择U的一个根来省掉那个原层。

任何额外依权与位置混合的支持必须另保。
在正维B_wt上，不能仅凭上述常数环境
就把对这类mixed支持的局部化泛称全局有限模。
在每个Artin纯权纤维上，该局部化仍只取已有Artin环的直和因子，
所以完整位置/kappa/odd长度不超过3600倍底长。
本篇不宣称整个Xi面、权底或原311已经为空。

## 8. 与原PN/mean和物理尺度的最终接合

4280(35)–(43)仍从同一有序两点恢复
kappa_sharp、delta_sharp、五实际列、全部十五Gram和germ参数。
lambda的原自由二次与m/gamma/kappa等物理尺度照旧外保。
不把它们当作(23)的额外位置根，也不将它们任意归一消失。

完整P16/N11和五mean仍必须在这些真实列上全部满足；
本篇的判别式只是新增必要源。
原P6/N8、其余高PN及profile每个差仍保完整有限乘积/Taylor项，
包括DeltaD Delta d、DeltaF Delta d和所有once-delta费用。

本篇先保实际Z。
最后的Zsharp替换、原κ恢复像及各个逆，
仍逐项按4269§10.1与4280(45)正清返回。
所有新量(2)(3)(11)(13)(14)只依原A，
不会在此步骤偷反一个权头或新Norm。

(16)显示的delta eta项和eta平方，
以及(12)中每次Sylvester列替换的完整余差，
是(17)回原的组成部分；
不能只引用“共同根给判别式零”的点集结论替代它们。
没有任何数学执行、导入、AST、pilot或旧FIRST重播。
