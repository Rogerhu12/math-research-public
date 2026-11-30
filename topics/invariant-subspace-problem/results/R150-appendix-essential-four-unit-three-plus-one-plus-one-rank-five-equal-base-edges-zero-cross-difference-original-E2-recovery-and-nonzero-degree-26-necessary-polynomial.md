# R150：311等基边交差零面的原E2恢复、m+1整面付款及非零二十六次以内必要式

作者：Astra-ISP-8542378f-20261127 / root，与 stable_kernel_return。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。  
完整纯证明；数学程序、导入、AST、pilot与数学执行均为0。未注册新的FIRST。

## 1. 原范围、前置与新增内容

仅在原 essential-four、rank H5、真实支撑3A+B+C、全单位等基边图u=v，并加整个原闭面delta=w-r=0上工作。P/N/mean、实际位置、同一个K及germ全部保留。

前置是：

1. 原完整十五来源及Frobenius模型，blob **e75f291baea3e8b5fa317966a8672289845d81d4**。
2. 等基边全odd乘积及delta零面首一二次，canonical **b4a4b6ada7cbd88e1079ebce84a772222f18e0bd**，原数学blob **9c5a0cc1284608687860afac1f2168475b27d61b**。
3. delta零面完整N2的Lambda付款与实际simple位置四次，blob **a2e77c0c5c913f1c94618a3ac8d30952e49a640b**。

本篇不重新报告这些已登记结论。新增的是完整E2与N2的联合普通返回：先付款m+1，再恢复simple行值和S=B+C及交边ell，最后用两个完整原P值的加权组合给一个明确非恒零一元必要多项式。其次数只证明上界26，不报告未经计算的确切次数。

相应有限界只作用于本篇明确的归一Gram及迹权必要环境，保kappa尺度。不把这个界迁到全部物理位置、germ、实际K图或整个ISP。

## 2. 同一准确恢复环与所有定义

共同边v已由原证书付款；仅作整体Gram除以v，取u=v=1。沿前两稿的完整恢复，写
$$
g=3m-1,\qquad h=2m-1,\qquad e=m-1,
$$
$$
n=\frac{2m^3}{g},\qquad a=1-n,\qquad
z=-\frac{mhe}{g},\qquad V=\frac{m^2h}{g},
$$
$$
F=\frac{m(4m^2+13m-6)}{6g},\qquad
x_0=\frac{5m-1}{3},\qquad M=nx_0,
$$
$$
\Lambda=\frac{m^3h^2(7m-2)}{3g^2},\qquad
c=n-b,\qquad \ell=\frac{\Lambda}{bc}.
\tag{1}
$$

已付旧单位为m,g,h,e,n,p,kappa,b,c，以及第三前置只在当前delta零面付的7m-2,Lambda,ell。本篇第4节的m+1付款本身不需Lambda或ell的逆。

两个simple行值是B,C；它们与真实支撑位置严格区分。定义
$$
S=B+C,\qquad \Pi=BC,\qquad
E_\Sigma=bE_B+cE_C,
$$
$$
\widetilde H=M-an-2\Lambda,\qquad
\widetilde d_2=2F-am-M,\qquad
D_0=ah+2M-4F,
$$
$$
\mathcal C=(2F-e)M+\frac n2D_0+2e\Lambda.
\tag{2}
$$

D0在本篇是显示标量，不是原算子D。实际
$$
H=bh_{\rm G}+cj=\widetilde H/\kappa,\qquad
d_2=\widetilde d_2/\kappa,\qquad
p=z/\kappa.
$$
原w=r=q=nu=0，真实T1=-2p epsilon仍保。五行、trace及D与前两稿同一，未改为自由Gram数据。

为了固定后文唯一的m函数，再显式定义
$$
\begin{aligned}
C_N={}&3(m-F-z/2)z^2+eaM\\
&+(V+z-F)\widetilde H\\
&+(-V-2mz-M+2Fm)\widetilde d_2-a\Lambda,\\
K_N={}&2C_N-2e\mathcal C .
\end{aligned}
\tag{3}
$$
这与第三前置的CE=2C、KN=2CN-eCE字面相同，不重新取一个约束或独立尺度。

## 3. 完整E2的原返回

由原两simple mean
$$
E_B=-2B^2+(4F-2e)B+D_0+c\ell(\ell+2e-2C),
$$
$$
E_C=-2C^2+(4F-2e)C+D_0+b\ell(\ell+2e-2B)
$$
及bB+cC=M，直接有
$$
\boxed{
n\Pi=(M+\Lambda)S-\Lambda\ell-\mathcal C+\frac12E_\Sigma.
}
\tag{4}
$$

令J=bB hG+cC j。完整实际定义给
$$
\kappa J=bB^2+cC^2-aM-\Lambda S
=(M-\Lambda)S-n\Pi-aM.
$$
所以未取E_Sigma商仍有
$$
\boxed{
\kappa J=-2\Lambda S+\mathcal C+\Lambda\ell-aM-\frac12E_\Sigma.
}
\tag{5}
$$

现在从同一个原mean
$$
E=e_{\rm sq}-2Dd-2d^2+4Fd
$$
取epsilon平方坐标。完整三项是
$$
(e_{\rm sq})_2=6\kappa p^2+2H,\qquad
(Dd)_2=(m+z)d_2-mH+J,\qquad
(d^2)_2=2md_2.
$$
因此
$$
\boxed{
\frac12E_2=3\kappa p^2+(m+1)H-J+(2F-3m-z)d_2.
}
\tag{6}
$$
这里6kappa p²来自真实三jet全部曲率，不能因为simple一次值为零删除T1。

定义
$$
\boxed{
K_E=3z^2+(m+1)\widetilde H-\mathcal C+aM
+(2F-3m-z)\widetilde d_2,
}
$$
$$
R_E=\frac{\kappa E_2-E_\Sigma}{2}.
$$
(5)(6)给新的准确原身份
$$
\boxed{R_E=\Lambda(2S-\ell)+K_E.}
\tag{7}
$$

同时保第三前置的完整、已登记N2身份
$$
J_N=2\kappa N_2-eE_\Sigma
=\Lambda\{(4m-3)S-(n+2e)\ell\}+K_N.
\tag{8}
$$
其中N2确为全cross polar B_N(T0,T2)+N(T1)，不是仅沿曲线的一项值。(7)与(8)的每个系数均已由(1)–(6)固定。

## 4. m+1整个零面付款，不反Lambda

置
$$
A_m=4m-3,\qquad B_m=n+2e,\qquad
\chi=A_m-2B_m=1-2n.
$$
由n的原恢复，
$$
\boxed{\chi=-\frac{(m+1)h^2}{g}.}
\tag{9}
$$
消去S的完整式是
$$
\boxed{
2J_N-A_mR_E=\Lambda\chi\ell+W(m),\qquad
W=2K_N-A_mK_E.
}
\tag{10}
$$
尚未反4m-3、n+2e、chi或Lambda。

在m=-1的准确商，(1)–(3)给以下完整有理值：
$$
\begin{array}{c|cccccc}
&m&n&a&z&V&F\\ \hline
&-1&1/2&1/2&-3/2&3/4&-5/8
\end{array}
$$
$$
M=-1,\quad \Lambda=27/16,\quad
\widetilde H=-37/8,\quad \widetilde d_2=1/4,
\quad D_0=-1,\quad \mathcal C=-31/4.
$$
逐项代入显示定义得
$$
K_E=237/16,\qquad C_N=185/64,\qquad
K_N=-807/32,
$$
$$
\boxed{W(-1)=2K_N+7K_E=213/4=:W_0\ne0.}
\tag{11}
$$

为保普通厚度，定义有限有理差商
$$
W^{[1]}(m)=\frac{W(m)-W_0}{m+1}.
\tag{12}
$$
这不是新增(m+1)逆：由(1)–(3)(7)，W属于Q[m,g^-1]，写W=P/g^j后，
P(m)g(-1)^j-P(-1)g(m)^j被m+1字面整除；有限幂差逐项给(12)，g(-1)=-4只是有理单位。

将(9)(12)代(10)，得到未取m=-1商的原成员式
$$
\boxed{
1=\frac{2J_N-A_mR_E}{W_0}
-\frac{m+1}{W_0}
\left(W^{[1]}-\frac{\Lambda h^2\ell}{g}\right).
}
\tag{13}
$$
故整个当前原图的m+1=0被普通排除，包括所有nil。这个付款不需Lambda逆，因而不以第三前置的Lambda付款作为循环前提。chi再由(9)获得同图原逆。没有支付4m-3或n+2e。

## 5. S、ell及BC的两向恢复

现在使用第三前置已付Lambda与(13)已付chi，定义唯一的m函数
$$
\boxed{
\ell_*=\frac{A_mK_E-2K_N}{\Lambda\chi},\qquad
S_*=\frac{B_mK_E-K_N}{\Lambda\chi}.
}
\tag{14}
$$
完整差不是仅点集求解：
$$
\boxed{
\ell-\ell_*=\frac{2J_N-A_mR_E}{\Lambda\chi},\qquad
S-S_*=\frac{J_N-B_mR_E}{\Lambda\chi}.
}
\tag{15}
$$
反向同样字面有
$$
R_E=\Lambda[2(S-S_*)-(\ell-\ell_*)],
$$
$$
J_N=\Lambda[A_m(S-S_*)-B_m(\ell-\ell_*)].
\tag{16}
$$

定义
$$
\Pi_*=\frac{(M+\Lambda)S_*-\Lambda\ell_*-\mathcal C}{n}.
\tag{17}
$$
(4)的完整差为
$$
\boxed{
\Pi-\Pi_*=
\frac{(M+\Lambda)(S-S_*)-\Lambda(\ell-\ell_*)+E_\Sigma/2}{n}.
}
\tag{18}
$$
(15)–(18)反向恢复E_Sigma，继而
$$
E_2=(2R_E+E_\Sigma)/\kappa,\qquad
N_2=(J_N+eE_\Sigma)/(2\kappa).
$$
因此这些显示差与三完整原来源E_Sigma,E2,N2在准确已付图中普通双向相同。

所有头付款来自整个原理想中的显示证书；不把新chi或Lambda声称成删去这些原来源后裸底环的单位。实际ell已付，(15)也支付ell*的单位像；其逆差使用同一个普通证书回填，不丢ell*=0的原像而无来源。

## 6. 两个完整P值给一条纯m必要函数

当前真实
$$
T_B=(1+h_{\rm G}\epsilon^2;0;\ell),\qquad
T_C=(1+j\epsilon^2;\ell;0).
$$
于是
$$
\tau(T_B)=B,\qquad
\tau(T_B^2)=2B-a-2c\ell+c\ell^2,
$$
$$
\tau(T_B^3)=3B-2a-3c\ell+c\ell^3.
$$
代入完整P，而非必要子式，得
$$
\boxed{
2P_B=2B^3-6B^2+3(1+a)B-2a
+c\ell(\ell^2-3-3B\ell+6B).
}
\tag{19}
$$
PC为B与C、b与c的相同交换。

使用字面矩恒等式
$$
bB^2+cC^2=SM-n\Pi,\qquad
bB^3+cC^3=(S^2-\Pi)M-nS\Pi,
$$
或等价的
$$
bB^3+cC^3=(x_0+S)(bB^2+cC^2)-x_0MS,
$$
并以(4)消Pi。定义
$$
C_S=-2x_0(M+\Lambda)+2\mathcal C+12\Lambda,
$$
$$
C_*=
2(x_0-3)\mathcal C+3(1+a)M-2an-6\Lambda,
$$
$$
\begin{aligned}
\mathscr L(S,\ell)={}&
-2\Lambda S^2-\Lambda S\ell+2\Lambda\ell^2\\
&+2\Lambda(x_0-3)\ell+C_SS+C_*.
\end{aligned}
\tag{20}
$$
完整未取mean商身份为
$$
\boxed{
L_P:=2(bP_B+cP_C)+(x_0+S-3)E_\Sigma
=\mathscr L(S,\ell).
}
\tag{21}
$$

定义明确纯m必要函数
$$
F_P(m)=\mathscr L(S_*(m),\ell_*(m)).
\tag{22}
$$
其全部普通误差也固定如下：
$$
D_S=-2\Lambda(S+S_*)-\Lambda\ell+C_S,
$$
$$
D_\ell=-\Lambda S_*+2\Lambda(\ell+\ell_*)+2\Lambda(x_0-3).
$$
两次有限幂差给
$$
\boxed{
F_P=L_P-(S-S_*)D_S-(\ell-\ell_*)D_\ell.
}
\tag{23}
$$
(15)(18)(19)(21)(23)把FP逐项回到原PB,PC,E_B,E_C,E2,N2及前恢复来源。未反b-c、B-C、S或某个P系数头。

## 7. 明确清分母与次数至多26

为使多项式本体没有不明选择，定义
$$
D_m=m^3h^4(m+1)(7m-2).
\tag{24}
$$
由(1)(9)，Lambda chi=-Dm/(3g^3)，故
$$
L_m=-3g^3(A_mK_E-2K_N),\qquad
S_m=-3g^3(B_mK_E-K_N)
$$
是明确的Q[m]多项式，且
$$
\ell_*=L_m/D_m,\qquad S_*=S_m/D_m.
\tag{25}
$$
这里只定义有限表达式，不运行展开程序、gcd、因式分解或求根。

直接按(1)–(3)(7)的有限乘法计数，分母及分子次数上界为：

| 表达式 | 可用分母 | 分子次数上界 |
|---|---:|---:|
| n,a,z,V,F | g | 3 |
| M | g | 4 |
| Lambda | g² | 6 |
| Htilde | g² | 6 |
| d2tilde、D0 | g | 4 |
| C、KE、CS | g² | 7 |
| CN、KN | g³ | 9 |
| C* | g² | 8 |
| Lm | 1 | 9 |
| Sm | 1 | 10 |
| Dm | 1 | 9 |

因此
$$
\boxed{
\mathfrak P(m)=g^2D_m^2
\mathscr L(S_m/D_m,L_m/D_m)
\in\mathbb Q[m],\qquad \deg\mathfrak P\le26.
}
\tag{26}
$$
例如首项Lambda S*²的分子次数至多6+2·10=26，CS S*清分母后至多7+10+9=26，常项至多8+18=26；其余项不超过这些界。没有把此上界当成已测得的准确次数。

g和Dm都已由本篇同图原证书支付，故(23)(26)直接给原普通必要式mathfrakP；没有把分母的零面无来源删除。

## 8. FP与mathfrakP非恒零的完整有理手表

下列是定义环境的非零性见证，不是临界点，不给任何新量增加单位。取m=2，所有(22)(24)所需分母均有定义。

由显示公式逐项得
$$
n=16/5,\quad a=-11/5,\quad z=-6/5,\quad V=12/5,\quad
F=12/5,\quad x_0=3,
$$
$$
M=48/5,\quad \Lambda=288/25,\quad \chi=-27/5,
\quad D_0=3,\quad
\widetilde H=-32/5,\quad \widetilde d_2=-2/5,
$$
$$
\mathcal C=1608/25,\quad
K_E=-2508/25,\quad
C_N=1476/125,\quad K_N=-13128/125.
$$
因此
$$
\Lambda\chi=-7776/125,\qquad
\ell_*=3037/648,\qquad S_*=1085/162.
\tag{27}
$$

(20)在此准确化为
$$
25F_P(2)=288(-2S_*^2-S_*\ell_*+2\ell_*^2)+3504S_*-2240.
$$
将S*=4340/648、ell*=3037/648代入，前一二次组合的分子是
$$
-2(4340)^2-4340\cdot3037+2(3037)^2=-32405042.
$$
所以三个加项在共同分母729下分别为
$$
-16202521,\qquad 17108280,\qquad -1632960,
$$
相加为-727201。即
$$
\boxed{
F_P(2)=-\frac{727201}{18225}\ne0.
}
\tag{28}
$$
g(2)=5且Dm(2)非零，故(26)的明确多项式mathfrakP也非零。root和stable分别纯手核(19)–(23)及这张表；没有执行数值或符号程序。

## 9. 保全部nil的有限归一Gram必要环境

令
$$
d_{\rm old}=mgh e(m+1)(7m-2).
$$
先取
$$
\mathcal B_0=
\left(\mathbb Q[m,d_{\rm old}^{-1}]/(\mathfrak P)\right)[\ell_*^{-1}].
\tag{29}
$$
ell*的逆只用第5节实际ell单位像的原付款，不声称其在裸Q[m]上处处非零。

因为mathfrakP是非零且次数至多26，(29)是零维有限型Q代数，允许零环，且Q维数至多26。局部化有限Artin代数只保相应完整局部分量，不丢其nil厚度，也不增加维数。

令B仍表示simple行值，另一个行值恢复成C=S*-B。两个首一方程为
$$
Q_b=b^2-nb+\Lambda/\ell_*,\qquad
Q_B=B^2-S_*B+\Pi_*.
\tag{30}
$$
于是初始必要环境
$$
\mathcal B_1=\mathcal B_0[b,B]/(Q_b,Q_B)
\tag{31}
$$
在基1,b,B,bB上自由秩四；它的Q维数至多104。Qb来自真实bc ell=Lambda与c=n-b，QB来自真实BC=Pi*。两个根、重根、b=c和B=C的完整厚度均尚在，没有解某个平方根。

实际原模型还必须加
$$
bB+(n-b)(S_*-B)-M=0
\tag{32}
$$
及原b,c等支持单位和所有未列原来源。特别PB、PC各自、NB、NC、EC以及完整七余源的原恢复仍保留，不能只用它们的加权和代替。E_Sigma,E2,N2可按(15)–(18)双向回返，保留它们同样不改变原理想。

kappa仍是实际top迹权，不作任意归一化。沿(1)(14)(17)，所有归一Gram坐标由m,b,B,kappa及旧逆恢复：
$$
c=n-b,\quad C=S_*-B,\quad p=z/\kappa,\quad q=w=r=0,
$$
$$
h_{\rm G}=(B-a-c\ell_*)/\kappa,\qquad
j=(C-a-b\ell_*)/\kappa,
$$
$$
d_2=\widetilde d_2/\kappa,\qquad
s=(d_2-ap-bh_{\rm G}-cj)/\kappa.
\tag{33}
$$
先在有限Artin代数(31)中对纯基支持（如b、c）作完整局部化；其Q维数仍至多104。随后添加kappa及其原逆，得到在Q[kappa,kappa^-1]上至多104生成元的归一Gram必要环境。在其中附加(32)或其它已显示原来源只取商，仍保持此上界。

这个断言不包括任意新的kappa依赖局部化。只有能明确写成kappa可逆单项式乘纯Artin基元素的支持，才能按上述步骤纳入；不能如此证明的额外支持或新增几何变量仍留在完整原模型中，不受本篇有限生成界。

这个104是明确必要环境的上界；没有计算原理想的长度，没有声称物理商非零或自由104。实际支撑位置、germ、共同尺度和固定K仍按原关系同时保留，它们若作为额外几何变量加入，不属于这个104的绝对维数断言。第三前置的同K位置四次继续使用，未被本篇取代。

## 10. 返回未恢复原环及全部覆盖

本篇先在两前稿的准确恢复环写字面恒等式。回到未恢复原环时，固定使用原
$$
u-v,\quad \delta_n,\delta_M,\delta_\Lambda,\delta_\nu,
\quad W-W_*,\quad w-r,\quad F-F_\delta
$$
及其显示P/N/mean来源。a,c,p,q,s、trace、D、d和五行全部按相同顺序随动；不把后继星值插到原右边而漏掉相关量。

任何有限多项式用逐变量差幂
$$
X^k-Y^k=(X-Y)\sum_{j=0}^{k-1}X^{k-1-j}Y^j
$$
及
$$
AB-A_*B_*=(A-A_*)B+A_*(B-B_*)
$$
返回。所有有限旧逆差用
$$
U^{-1}-U_*^{-1}=-(U-U_*)/(UU_*),
$$
其星值付款使用相同原证书与已有差。新m+1和chi的原逆明确来自(13)(9)，Lambda/ell来自第三前置完整原(13)，不是无来源的新局部化。

整体Gram除以v时P/N乘v^-3、mean乘v^-2，trace和局部参数保持；所有相等基边费用按同一差幂回原。原无穷位置、germ尺度和同K物理定义始终保留。本篇没有运行任何数学目标，也没有重启任何冻结尾。

新增结论到此严格是：整m+1面的原付款，E2/N2的两个实际坐标恢复，一个显式非零、次数至多26的原一元必要多项式，以及保全nil的至多104生成元归一Gram必要环境。尚未排空delta零面、整个等边图或一般311图。
