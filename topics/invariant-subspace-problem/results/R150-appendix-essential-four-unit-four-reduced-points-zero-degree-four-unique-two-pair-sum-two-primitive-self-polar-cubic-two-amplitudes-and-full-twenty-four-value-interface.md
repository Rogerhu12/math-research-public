# R150：唯一 2+2 总和二整面的原自极三次、双幅度恢复与全部二十七系数的二十四值接口

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。  
性质：完整纯证明；数学程序、导入、AST、预试及执行均为零。

## 1. 原范围和与前稿的关系

本篇继续同一个 essential-four、rank H4、四约化活动点与孤立零点、四邻皆非零、m 非零、唯一 2+2 半权图，只加准确的原闭面
$$
U_A+U_B+U_C+U_D=4m_{\rm phys}.
\tag{1}
$$
权、全部实际 K 配对、不同支撑、原均值和尺度都按原定义保留。

先引：

1. [全部原五点梯度字典](R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md)，blob **87572107bdd84efa7ee8f70be8fd2535d4c61a30**；
2. 总和二整面七值稿，blob **4c00165d90364e2dd2f443de877fddaa2ed9e43b**；
3. 《总和二整面的真实五个 P jet、三个 H jet 与普通位置接口》，canonical blob **1eadcaa465b01b0b32bbebb42551baf1e2070593**（初稿 4f0c43e71b415144b65831de958ac4db2d00f26a），以下称五加三稿。

五加三稿已经给出同一个实际零点的八个原低系数、全部定义差以及有限双向转换。本篇不重复其恒等式作为新结论；新增的是利用固定 K 的完整自极三次，消除其余十个 P 系数和七个 H 系数中的两个共同幅度，并完整恢复同一实际 gamma_w 的平方。

在下列完整覆盖图中，各自所得二十四个无新幅度的值与一条真实平方匹配，连同已保的同一三次尺度和原定义，准确替换全部二十七个原 P/H 系数。它不是空性结论，不声称位置有限，也不将实际物理图当成自由六维代数。

## 2. 全部实际记号及未取定义商的尺度

沿用实际活动向量 $\mathsf u_i$、零点向量 $\mathsf w$、原 K 与迹 $\tau$。设
$$
G^{\rm phys}_{ij}=K(\mathsf u_i,\mathsf u_j),\quad
U_i=K(\mathsf u_i,\mathsf w),\quad
g=\frac{A G^{\rm phys}_{AB}-B G^{\rm phys}_{CD}}2.
$$
g 是当前原图旧单位。取
$$
G=G^{\rm phys}/g,\quad u=U/g,\quad
J_0=\tau u-M,\quad v=u/(2M),\quad
q_M=M^3+T_N/2.
\tag{2}
$$
M、TN 依前稿的完整原来源付款；若 M 作为独立变量，实际 $m_{\rm phys}/g=M+J_0$，始终保这个差。

同一归一 Gram 定义完整 P、N：
$$
P(X)=\frac12\tau X^3-\frac32\tau X\,\tau X^2+(\tau X)^3,
$$
$$
N_G(X)=\frac12\tau[(d-f)X^2]
-\tau X\,\tau(dX)+f(\tau X)^2+\frac14\tau(XDX),
$$
$$
D=G\operatorname{diag}(a_i),\quad d=D1,\quad f=\tau d/2.
\tag{3}
$$

在零点局部图选实际代表 $\mathsf e(T)=\gamma_w v_w(T)$，$\mathsf e(0)=\mathsf w$。$\gamma_w$ 是同一个实际旧尺度，不作新的规范化。定义
$$
\rho_i(T)=\frac{K(\mathsf u_i,\mathsf e(T))}{U_i},\qquad
\mathcal V(T)=(v_i\rho_i(T))_i,\qquad
\widehat R(T)=K(\mathsf w,\mathsf e(T))/g.
\tag{4}
$$
Ui 皆为当前四邻原单位。前稿的恢复值 $v_i^*$ 给
$$
\mathcal V^*(T)=(v_i^*\rho_i(T))_i.
$$
这些都是同一实际四个五次极式，不是自由选择的五次多项式。

保前稿明确的有限差
$$
\mathcal D_P=P(\mathcal V)-P(\mathcal V^*),\qquad
\mathcal D_N=N_G(\mathcal V)-N_G(\mathcal V^*).
\tag{5}
$$
具体由该稿(22)–(23)的三线性/半极化公式回
$J_0,\mathcal T,P_w,q_M,H_i$ 及所有真实 rho/Gram 定义差。这里不把它们省掉。

若
$$
\mathcal P_{\rm phys}=P(q(T))+R(T)^3,\quad
\mathcal H_{\rm phys}=N_{G^{\rm phys}}(q(T))
+m_{\rm phys}R(T)^2
$$
为原十六/十一系数，完整身份是
$$
4P(\mathcal V^*)+\frac{\widehat R^3}{2M^3}
=\frac{\gamma_w^3}{2g^3M^3}\mathcal P_{\rm phys}
-4\mathcal D_P,
$$
$$
N_G(\mathcal V^*)+\frac{M+J_0}{4M^2}\widehat R^2
=\frac{\gamma_w^2}{4g^3M^2}\mathcal H_{\rm phys}
-\mathcal D_N.
\tag{6}
$$

## 3. 固定 K 的实际自极三次，及完整射影覆盖

### 3.1 有限零点图

写 $v(s)=(1,s,\ldots,s^5)^{\mathsf T}$，$\mathsf w=\gamma_w v(s)$，$v_w(T)=v(s+T)$。原固定核准确为
$$
K(v(s),v(t))=-(t-s)^2Q(s,t),
$$
$$
Q(s,t)=(s+1)t^3-(3s^2+3s+5)t^2
+(s^3-3s^2+22s)t+s^3-5s^2.
\tag{7}
$$
因此
$$
\widehat R(T)=\frac{\gamma_w^2}{g}\,T^2r(T),\qquad
r(T)=-Q(s,s+T)=\sum_{j=0}^3 a_jT^j,
$$
$$
\boxed{
a_0=s^2(s-2)(s+6),\quad
a_1=2s^3+6s^2-12s,\quad
a_2=5,\quad a_3=-(s+1).}
\tag{8}
$$
特别 a2 是旧有理单位。a0、a1、a3 都不反演。s=0、2、−6、−1 及全部厚度均保留。

### 3.2 反向零点图

写
$$
v_\infty(s)=(s^5,s^4,s^3,s^2,s,1)^{\mathsf T},\quad
\mathsf w=\gamma_w v_\infty(s),\quad
v_w(T)=v_\infty(s+T).
$$
同一个原 K 直接给
$$
\widehat R(T)=\frac{\gamma_w^2}{g}\,T^2r_\infty(T),
$$
$$
\boxed{
a_0=s^2(1-2s)(1+6s),\quad
a_1=s+6s^2-24s^3,\quad
a_2=-1-7s^2,\quad a_3=5s-1.}
\tag{9}
$$
这里不能把 a2 在整个反向图中称作常数−1；−1只是精确 s=0 处的值。

为核(9)，原极式关于 query t 的最高三个系数是
$5s-1,\ -32s^2+5s-1,\ 54s^3-4s^2+5s$。
移到 t=s+T 后，T4系数为−1−7s²，T3系数为
$s+6s^2-24s^3$，T2系数为
$s^2+4s^3-12s^4$。没有另选 K 或曲线。

### 3.3 没有丢掉反向 a2 零面

以下计算在有限图和反向 $D(a_2)$ 图进行。在整个反向图有字面
$$
\boxed{1=-a_2-7s^2.}
\tag{10}
$$
因此 $D(s)\cup D(a_2)$ 覆盖该图，连同全部 nil。反向 a2 的整零面上，s 有普通逆 $-7s$；它准确回到有限零点图，那里 a2=5。

也有核对用的整个反向头理想身份
$$
25a_2+7(5s+1)a_3=-32.
$$
本篇不需要在反向图倒 a3，也不选 a2 的某个根。

在重叠 $D(s)$ 中，真实坐标是 $v_\infty(s)=s^5v(1/s)$，所以实际 gamma 与局部参数必须同时按此单位关系运输。原二十七系数经对应 Sym15/Sym10 变换；不能把两图中 bare r 的系数直接相等。

(10)是有限普通覆盖。若需要将两个图中的某个原理想返回拼合，清各实际有限分母后用(10)的有限幂展开；没有把 a2 新增为原全图单位。精确无穷远及其非约化邻域均在 $D(a_2)$ 中。

## 4. 不倒三次头的两个固定普通系数行

在上述各图令
$$
r(T)=a_0+a_1T+a_2T^2+a_3T^3,\qquad a_2\in R^\times.
$$
这里有限图 a2=5；反向图的 a2 仅在本节声明的开图中使用。

记完整、未首一的平方和立方系数为
$$
h_j=[T^j]r^2\quad(0\le j\le6),\qquad
p_j=[T^j]r^3\quad(0\le j\le9).
$$
关键几项为
$$
h_4=a_2^2+2a_1a_3,\qquad h_5=2a_2a_3,
$$
$$
p_6=a_2^3+6a_1a_2a_3+3a_0a_3^2,\quad
p_7=3a_2^2a_3+3a_1a_3^2,\quad p_8=3a_2a_3^2.
$$
直接得到
$$
\boxed{a_2^2=h_4-\frac{a_1}{a_2}h_5,}
$$
$$
\boxed{
a_2^3=p_6-\frac{2a_1}{a_2}p_7
+\left(\frac{2a_1^2}{a_2^2}-\frac{a_0}{a_2}\right)p_8.}
\tag{11}
$$
所以定义有限行
$$
\ell_H(h)=\frac{h_4-(a_1/a_2)h_5}{a_2^2},\qquad
\ell_P(p)=
\frac{p_6-(2a_1/a_2)p_7+
(2a_1^2/a_2^2-a_0/a_2)p_8}{a_2^3},
$$
就有
$$
\ell_H((h_j)_j)=1,\qquad \ell_P((p_j)_j)=1.
\tag{12}
$$
两行都由已显示的有限多项式乘回，而不是“非零多项式必有单位系数”的错误推断。特别 a3=0 时全(11)仍准确，r 不被强行首一化。

## 5. 对原高系数作字面 T 幂短除

令五加三稿的
$$
\Phi(T)=4P(\mathcal V^*(T)),\qquad
\mathcal N(T)=N_G(\mathcal V^*(T)).
$$
不先施低 jet 商，定义字面普通短除
$$
\Phi(T)=\sum_{j=0}^5\Phi_jT^j+T^6\mathcal A(T),\qquad
\deg\mathcal A\le9,
$$
$$
\mathcal N(T)=\sum_{j=0}^3N_j^*T^j+T^4\mathcal B(T),\qquad
\deg\mathcal B\le6.
\tag{13}
$$
除式是 T6、T4，完全首一；没有任何头逆或余式省略。常项
$\Phi_0=0$、$N_0^*=\omega_*F_7/T_N$ 已由前稿完整保留。
其余八个低系数按前稿的五 P、三个 $\mathscr F_j$ 普通双向转换。

以下 $\mathcal A_j,\mathcal B_j$ 指(13)的实际系数。它们只依前稿的原 mean/权/位置数据；并未把实际零点幅度或 M 当新系数加入。

定义两个真实幅度
$$
\boxed{
\alpha_P=\frac{\gamma_w^6}{2g^3M^3},\qquad
\beta_H=\frac{\gamma_w^4}{4g^2M}.}
\tag{14}
$$
它们在原图上都是旧单位的实际乘积。

由(6)、(8)或(9)，逐系数原高源为
$$
\mathcal E_P(T):=\mathcal A(T)+\alpha_P r(T)^3
=\frac{\gamma_w^3}{2g^3M^3}
\operatorname{quo}_{T^6}\mathcal P_{\rm phys}
-4\operatorname{quo}_{T^6}\mathcal D_P,
$$
$$
\boxed{
\begin{aligned}
\mathcal E_H(T):={}&\mathcal B(T)+\beta_Hr(T)^2\\
={}&\frac{\gamma_w^2}{4g^3M^2}
\operatorname{quo}_{T^4}\mathcal H_{\rm phys}
-\operatorname{quo}_{T^4}\mathcal D_N
-\frac{J_0\gamma_w^4}{4g^2M^2}r(T)^2.
\end{aligned}}
\tag{15}
$$
最后一项恰是实际均值 $M+J_0$ 与 M 的差，不能省略。这里(15)不要求先使低系数为零；普通 quotient 仅移去(13)显示的低项。

因此所有十个 $\mathcal E_{P,j}$ 和七个 $\mathcal E_{H,j}$ 都有完整原标签。反向同样由(13)、前稿低八式及(15)返回完整原 P/H 多项式。

## 6. 用原高系数线性恢复两个实际幅度

用(12)固定
$$
\boxed{\alpha_*=-\ell_P((\mathcal A_j)_j),\qquad
\beta_*=-\ell_H((\mathcal B_j)_j).}
\tag{16}
$$
显示式即
$$
\alpha_*=
-\frac{\mathcal A_6-(2a_1/a_2)\mathcal A_7+
(2a_1^2/a_2^2-a_0/a_2)\mathcal A_8}{a_2^3},
$$
$$
\beta_*=
-\frac{\mathcal B_4-(a_1/a_2)\mathcal B_5}{a_2^2}.
$$
它们使用原最高的12、13、14阶和原 H 的8、9阶同点系数；不是低 jet 任意拟合出来的幅度。

完整差为
$$
\boxed{
e_\alpha:=\alpha_P-\alpha_*=\ell_P(\mathcal E_P),\qquad
e_\beta:=\beta_H-\beta_*=\ell_H(\mathcal E_H).}
\tag{17}
$$
原单位付款遂准确为
$$
\alpha_*\,\alpha_P^{-1}=1-\alpha_P^{-1}e_\alpha,\qquad
\beta_*\,\beta_H^{-1}=1-\beta_H^{-1}e_\beta.
\tag{18}
$$
这只在完整相应原源商中支付 alpha*、beta*；不宣称它们在裸位置环处处可逆。被排除的零像有显示原ordinary1，之后才可在原模型中使用其逆。

定义全部投影余系数
$$
\mathcal R_{P,j}=\mathcal A_j+\alpha_*p_j,\quad 0\le j\le9,
$$
$$
\mathcal R_{H,j}=\mathcal B_j+\beta_*h_j,\quad 0\le j\le6.
\tag{19}
$$
它们与原差有字面双向式
$$
\mathcal R_{P,j}=\mathcal E_{P,j}-e_\alpha p_j,\qquad
\mathcal E_{P,j}=\mathcal R_{P,j}+e_\alpha p_j,
$$
$$
\mathcal R_{H,j}=\mathcal E_{H,j}-e_\beta h_j,\qquad
\mathcal E_{H,j}=\mathcal R_{H,j}+e_\beta h_j.
\tag{20}
$$
由定义和(12)，$\ell_P(\mathcal R_P)=\ell_H(\mathcal R_H)=0$ 是字面 syzygy。

由于这两个 syzygy 的 P6、H4 系数分别为已付 $a_2^{-3},a_2^{-2}$，准确可以保九条与六条：
$$
\mathcal J_P=\{0,1,2,3,4,5,7,8,9\},\qquad
\mathcal J_H=\{0,1,2,3,5,6\}.
\tag{21}
$$
被略去的两个值由
$$
\mathcal R_{P,6}=
\frac{2a_1}{a_2}\mathcal R_{P,7}
-\left(\frac{2a_1^2}{a_2^2}-\frac{a_0}{a_2}\right)\mathcal R_{P,8},
\qquad
\mathcal R_{H,4}=\frac{a_1}{a_2}\mathcal R_{H,5}
\tag{22}
$$
普通恢复。原最高15阶和H10阶仍分别是(21)中的P9、H6，没有在 a3=0 时删除它们。

## 7. 同一三次尺度迫一个新的幅度相容

原定义(14)给字面
$$
T_N\alpha_P^2+32\beta_H^3
=\frac{\gamma_w^{12}}{2g^6M^6}\,q_M.
\tag{23}
$$
因此定义无新幅度的纯相容值
$$
\boxed{\Gamma_*=T_N\alpha_*^2+32\beta_*^3.}
\tag{24}
$$
未取任何恢复商仍有完整原来源
$$
\begin{aligned}
\Gamma_*={}&
\frac{\gamma_w^{12}}{2g^6M^6}q_M
-T_N e_\alpha(\alpha_P+\alpha_*)\\
&-32e_\beta(\beta_H^2+\beta_H\beta_*+\beta_*^2).
\end{aligned}
\tag{25}
$$
所有平方、立方差的符号与同一个 M 都在式中。不能用两个各自选择的尺度代替(23)。

一个可记录的纯多项式必要后果是
$$
\Xi(T)=T_N\mathcal A(T)^2-32\mathcal B(T)^3,\qquad \deg\Xi\le18.
$$
准确普通恒等式为
$$
\begin{aligned}
\Xi={}&T_N\mathcal R_P(\mathcal A-\alpha_*r^3)\\
&-32\mathcal R_H(\mathcal B^2-\beta_*r^2\mathcal B+\beta_*^2r^4)
+\Gamma_*r^6.
\end{aligned}
\tag{26}
$$
这是(19)(24)的后果。本篇不反过来把裸 $\Xi=0$ 当作全部原相位或全部投影余系数。

## 8. 实际 gamma 的平方匹配与完全反向回返

为保同一个实际 gamma，不用任意缩放消掉(14)。令
$$
\zeta=\frac{\gamma_w^2}{gM},\qquad
\zeta_*=\frac{M\alpha_*}{2\beta_*},
$$
并保真实定义差
$$
\boxed{q_\gamma=\gamma_w^2-\frac{gM^2\alpha_*}{2\beta_*}.}
\tag{27}
$$
由(14)有 $\alpha_P=\zeta^3/2,\ \beta_H=M\zeta^2/4$，故
$$
\zeta=\frac{M\alpha_P}{2\beta_H},\qquad
q_\gamma=
\frac{gM^2}{2\beta_H\beta_*}
\{\beta_* e_\alpha-\alpha_*e_\beta\}.
\tag{28}
$$
这是 qgamma 的正向普通来源；beta* 的逆严格以(18)付款。

反向只用
$$
\zeta-\zeta_*=\frac{q_\gamma}{gM}
$$
与真实 qM、Gamma*，逐项得到
$$
\boxed{
\begin{aligned}
e_\alpha={}&
\frac{q_\gamma}{2gM}
(\zeta^2+\zeta\zeta_*+\zeta_*^2)
+\frac{\alpha_*^3}{16\beta_*^3}q_M
-\frac{\alpha_*}{32\beta_*^3}\Gamma_*,\\
e_\beta={}&
\frac{q_\gamma}{4g}(\zeta+\zeta_*)
+\frac{\alpha_*^2}{16\beta_*^2}q_M
-\frac1{32\beta_*^2}\Gamma_*.
\end{aligned}}
\tag{29}
$$
核对所需的唯一常数部分是
$$
M^3\alpha_*^2-16\beta_*^3
=q_M\alpha_*^2-\Gamma_*/2.
$$
没有开平方、开立方、选根或只比较非零数值。

由(17)、(25)、(28)及(29)，在原已付单位图中获得准确普通理想等式
$$
\boxed{
(q_M,e_\alpha,e_\beta)=(q_M,\Gamma_*,q_\gamma).}
\tag{30}
$$
所有有限单位分母可按(18)及旧原证书用幂差回填；这不是只在取根后的点集上相同。

## 9. 全二十七系数的准确新接口

令 I0 包含总和二七值的原低恢复、完整 mean/trace、命名面、真实尺度/Gram/K定义，以及同一个 qM。前稿的八低值为
$$
\Phi_1,\ldots,\Phi_5,\quad
\mathscr F_1,\mathscr F_2,\mathscr F_3.
$$
它们保 L* 的整个零头，不因本篇幅度恢复而获得新的 L* 逆。

取二十四个不含 M 或 gamma_w 新幅度的值
$$
\boxed{
\Phi_1,\ldots,\Phi_5,\ 
\mathscr F_1,\mathscr F_2,\mathscr F_3,\ 
(\mathcal R_{P,j})_{j\in\mathcal J_P},\
(\mathcal R_{H,j})_{j\in\mathcal J_H},\
\Gamma_*.
}
\tag{31}
$$
数目为 $8+9+6+1=24$。全部用同一点的实际四个 rho_i、原权、归一 Gram 和原 mean 参数定义。(31)是各图中的同一构造；两图通过实际原二十七系数双向运输，不宣称两套裸有理坐标逐项相等。

前稿低 jet 双向式、本篇(13)(15)(20)(22)(30)共同给出：
$$
\boxed{
I_0+(\text{原全部16个P系数、11个H系数})
=I_0+(\text{(31)的24值},q_\gamma).
}
\tag{32}
$$
这是在本篇明确的射影图覆盖和原单位付款后的普通等式。两个常项分别已在 I0 中由 Pw/定义差和 F7 保存，未无故删去。每一步都有上述有限乘子、系数提取、幂差或短除，不使用根理想。

本篇新支付的 alpha*、beta* 是完整原系数的实际单位像；它们的零面由(17)(18)排除。其余旧 Ui、权、g、TN、同块差、实际位置和 K 匹配仍必须保留。不能只在一个自由 Gram 或任择 rho 环上把(31)称作原物理模型。

## 10. 初始六生成尺度环境的范围

在(31)及所有已付支持的参数基环上，可以先保
$$
M^3+T_N/2=0,\qquad
\gamma_w^2-\frac{gM^2\alpha_*}{2\beta_*}=0.
\tag{33}
$$
它们依次对 M 三次首一、对 gamma 二次首一。因此仅这个初始尺度环境在基环上自由秩六，可取基
$$
1,\ M,\ M^2,\ \gamma_w,\ M\gamma_w,\ M^2\gamma_w.
$$
因为 TN、g、alpha*、beta* 已由准确原来源支付，M 与 gamma 的像为单位；逆也可由两首一式作有限普通返回。

但是实际 $\mathsf w=\gamma_wv_w(0)$、四个活动向量、Ui=2gMv_i*、所有真实 K 边及尺度定义还必须同时加入。(33)的后继物理商不自动自由、不自动非零，也不因六个生成元而具有绝对长度六。没有从(33)选择一个尺度根或把 gamma 的符号与 M 的根任意匹配。

## 11. 全厚度、图变换与后继边界

反向图 a2 零面通过(10)返回有限图，绝不把它删掉；a3、曲率 a0、a1 的任意零面始终留在(11)–(32)内。所有恢复和理想等式均用普通乘子，因此与任何其它原厚面相交后仍成立。

若把纯参数恢复用于实际原 G，必须连同原 D、d、f、TN、DeltaN 和 v* 一起替换。N对 G 的线性差、P/N 的有限极化差及
$$
AB-A_*B_*=(A-A_*)B+A_*(B-B_*),\qquad
\frac A d-\frac{A_*}{d_*}
=\frac{d_*(A-A_*)-A_*(d-d_*)}{dd_*}
$$
逐项提供完整普通来源。右边 B 和实际 d 不被规范代表替代。

本篇的真正新增输入是完整二十四值和同一个实际平方匹配；五加三低式、七值恢复和原实际几何各有明确的来源范围。它没有排除总和二面或整个唯一2+2图，没有重启K0 PID、S960或任何冻结尾，也没有注册或执行新的数学目标。
