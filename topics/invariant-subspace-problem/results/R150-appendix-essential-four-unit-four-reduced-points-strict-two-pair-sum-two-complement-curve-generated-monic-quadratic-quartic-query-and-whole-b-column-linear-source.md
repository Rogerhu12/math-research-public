# R150：严格总和二互补分量的曲线自生首一二次、四次查询恢复与整b列下一线性来源

性质：完整纯数学后继。
本篇没有数学程序、导入、AST、试算、FIRST或重放。

## 1. 原范围与已经真实完成的付款

仍固定严格总和二、唯一2+2四邻原图的一个Ui=2m互补分量。
i,b同块，c,d同块。
不迁到一般四权或unit311。

使用：

- 4226整b列五P-jet与完整原相容，
  blob bc6af20740ec45f6c14c4e91a0513867e2368406；
- 五条真实低P/H一次行，
  blob dfcb0d5f4403f4c5ab958037d991aceb284f83a0；
- 八真实曲线及完整Hankel/primitive运输，
  blob 394885727af71e494b5ccecceabfcc59b6c58561；
- 全四Hankel FIRST的固定原输入，
  blob c91ca35ca78b8ed813e4d307d8029a907fd1ffb7。

最后一项唯一运行4231已经真实完整返回：

run46623813759，job142560176752，attempt1；
数学耗时0.615125483秒，exit0，72精确检查。
全四源、全四固定扫描、全四除尽、字面1及两个primitive图的
完整普通1都已返回。
完整实际结果由root另行登记，本篇不重作运行或回执稿。

本篇只使用其已经返回的同图付款：
在每个实际primitive帧中，对

$$
B=K_w^{-1}e_0,\qquad
\mathscr H(B)_{rj}=B_{r+j}
\quad(0\le r\le2,\ 0\le j\le3),
$$

存在已经明确运输的四个实际乘子zeta_I，使

$$
\boxed{
1=\sum_{I=012,013,023,123}
\zeta_I\det\mathscr H(B)_I.
}
\tag{1}
$$

(1)来自原固定K、两个全primitive图及真实Sym2/3/5。
它不是借其它物理Gram的I3单位，也不是付款某个单子式。

本篇的新结论是：
仅用真实曲线方程即可构造首一二次并恢复最后查询。
所以此前用于这一恢复的原mean首一二次
仍完整保留为额外原相容。

同一构造用于整b列后，
给出一条不反Djet的c1一次原来源，
并能在整个分量上把b列替成不含c1的真实恢复列。

## 2. 同一归一列和八个真实曲线式

在实际标记无穷远帧中，写

$$
W(Y)=A+YB,\qquad
A=K_w^{-1}(0,c_1,c_2,c_3,\rho,1)^t,\qquad
B=K_w^{-1}e_0.
\tag{2}
$$

Y在本节暂作唯一查询变量；
应用于i时Y=X，实际Zi=2W。

记

$$
k(t)=K_w(e_5,v(t))=\sum_{j=0}^3k_jt^j,
\qquad
L_\nu(Z)=\sum_{\ell=0}^3k_\ell Z_{\nu+\ell}.
$$

有未取商字面式

$$
\sum_{j=0}^3k_jA_j=1,\qquad
\sum_{j=0}^3k_jB_j=0,\qquad
\sum_{j=0}^3k_jW_j=1.
\tag{3}
$$

保全部八条

$$
R_{\nu j}(Y)=W_{\nu+j}-W_jL_\nu(W),
\qquad \nu=1,2,\quad j=0,1,2,3.
\tag{4}
$$

它们与四条真实曲线

$$
C_j=W_0W_j-W_1W_{j-1}\quad(j=2,3,4,5)
$$

在实际旧支撑上普通双向。
正向的完整有限差商和反向节点恢复已由父稿给出，
本篇第10节继续保其未取商费用。

令r=(W0,W1,W2,W3)，u=(1,L1(W),L2(W))^t。
直接有

$$
\mathscr H(W)=u\,r+
\begin{pmatrix}
0&0&0&0\\
R_{10}&R_{11}&R_{12}&R_{13}\\
R_{20}&R_{21}&R_{22}&R_{23}
\end{pmatrix}.
\tag{5}
$$

(5)是在原变量环里的字面身份。
不需要先取任何R、mean或P的商。

## 3. 从全三阶单位到六个二阶头的单位

对J=(j<l)取下两行的二阶子式

$$
d_J(B)=B_{j+1}B_{l+2}-B_{l+1}B_{j+2}.
\tag{6}
$$

J遍历六个列对01、02、03、12、13、23，全部保留。

对I=(i0<i1<i2)，沿第一行展开

$$
\det\mathscr H(B)_I
=\sum_{t=0}^2(-1)^tB_{i_t}\,
d_{I\setminus\{i_t\}}(B).
$$

定义实际系数

$$
v_J=
\sum_{\substack{I,t\\I\setminus\{i_t\}=J}}
(-1)^t\zeta_IB_{i_t}.
$$

于是由(1)得到普通单位身份

$$
\boxed{1=\sum_Jv_Jd_J(B).}
\tag{7}
$$

vJ只依原位置帧和B，不依A、Y或任何mean。
它使用全部实际zeta，不反任一dJ。

(7)在全部头零、非约化底环和两个primitive原图中成立。
实际逆付款完全来自4231的完整返回及已给有限运输。

## 4. 真曲线自生的首一二次

把同六个二阶子式放回真实列：

$$
D_J(Y)=W_{j+1}W_{l+2}-W_{l+1}W_{j+2}.
$$

展开为

$$
D_J(Y)=D_J(A)+Y\,m_J(A,B)+Y^2d_J(B),
$$

$$
m_J(A,B)
=A_{j+1}B_{l+2}+B_{j+1}A_{l+2}
-A_{l+1}B_{j+2}-B_{l+1}A_{j+2}.
\tag{8}
$$

令

$$
\mathfrak a_c=\sum_Jv_Jm_J(A,B),\qquad
\mathfrak b_c=\sum_Jv_JD_J(A).
$$

由(7)，得到字面首一二次

$$
\boxed{
Q_c(Y):=\sum_Jv_JD_J(Y)
=Y^2+\mathfrak a_cY+\mathfrak b_c.
}
\tag{9}
$$

a_c对A次数至多1，b_c对A次数至多2。
这里首一头来自(7)的实际普通1，
不是从域上非零或一个未知参数范数付款。

更重要的是，Qc仅来自真实曲线。
由(5)逐项展开每个DJ，

$$
\begin{aligned}
D_J(Y)={}&
L_1(W)(W_jR_{2l}-W_lR_{2j})\\
&+L_2(W)(R_{1j}W_l-R_{1l}W_j)\\
&+R_{1j}R_{2l}-R_{1l}R_{2j}.
\end{aligned}
\tag{10}
$$

末行的两平方交叉项完整保留。
因此

$$
\boxed{Q_c(Y)\in(R_{10},\ldots,R_{23})}
\tag{11}
$$

有(7)(10)直接给出的有限普通乘子。
该来源不含任何mean，也没有W0范数逆。

## 5. 曲线余式的一次头及完整最后查询恢复

对同一个Qc按完整式作首一短除：

$$
R_{\nu j}
=r_{\nu j}^c+Yh_{\nu j}^c-Q_c d_{\nu j},
$$

$$
r_{\nu j}^c
=A_{\nu+j}-A_jL_\nu(A)+\mathfrak b_cB_jL_\nu(B),
$$

$$
h_{\nu j}^c
=B_{\nu+j}-A_jL_\nu(B)-B_jL_\nu(A)
+\mathfrak a_cB_jL_\nu(B),
$$

$$
d_{\nu j}=B_jL_\nu(B).
\tag{12}
$$

这是整条余式，不把r与h拆成原零条件。

令

$$
u_0=(1,L_1(A),L_2(A))^t,\quad
u_1=(0,L_1(B),L_2(B))^t,
$$

$$
r_A=(A_0,A_1,A_2,A_3),\quad
r_B=(B_0,B_1,B_2,B_3).
$$

则

$$
\mathscr H(B)
=u_0r_B+u_1(r_A-\mathfrak a_cr_B)+E(h^c),
\tag{13}
$$

其中E首行0、后两行分别为h1j^c、h2j^c。

前两项的每个三阶子式在任意交换环字面为零。
按父稿已固定的逐列替换，
对每个I有明确二阶行列式乘子D^c_I,nu,t，使

$$
\det\mathscr H(B)_I
=\sum_{t=0}^2\sum_{\nu=1}^2
h_{\nu,i_t}^cD^c_{I,\nu,t}.
$$

用(1)的同一实际zeta定义

$$
\sigma_{\nu j}^c
=\sum_{\substack{I,t\\i_t=j}}\zeta_ID^c_{I,\nu,t}.
$$

从而

$$
\boxed{1=\sum_{\nu,j}\sigma_{\nu j}^ch_{\nu j}^c.}
\tag{14}
$$

置

$$
\mathcal C(A)=\sum_{\nu,j}\sigma_{\nu j}^cr_{\nu j}^c,
\qquad
T_c=\sum_{\nu,j}\sigma_{\nu j}^cd_{\nu j}.
$$

由(12)(14)，

$$
\boxed{
Y+\mathcal C(A)
=\sum_{\nu,j}\sigma_{\nu j}^cR_{\nu j}+Q_cT_c.
}
\tag{15}
$$

再代(9)(10)，得到只含八R的完整普通身份

$$
\boxed{Y+\mathcal C(A)=\sum_{\nu,j}\Theta_{\nu j}(Y,A)R_{\nu j}.}
\tag{16}
$$

这里Theta就是(15)加Tc倍(7)(10)的实际有限乘子，
没有隐藏求解或未付头。

因此最后查询的恢复为

$$
\boxed{Y_*=-\mathcal C(A).}
\tag{17}
$$

这一恢复只用真实曲线方程；
原P/H、mean及其共同尺度一条也没有在(9)–(17)中消费。

## 6. 明确次数和整个曲线理想的双向呈示

vJ与zeta不含A。
(13)中秩二部分的每个坐标对A次数至多1。
逐列三阶差商的每个D^c乘子对A次数至多2。

故

$$
\deg_A\sigma^c\le2,\qquad
\deg_A r^c\le2,\qquad
\boxed{\deg_A\mathcal C\le4.}
\tag{18}
$$

A本来就是四个保留查询的仿射线性表达式，
所以(18)同样给这四个查询的总次数上界4。

这不限制实际w乘子次数，
也不把b的较低P恢复代入后的全部总次数误称为4。
原固定K、帧和zeta的实际系数分母仍保。

令

$$
\widehat W=A-\mathcal C(A)B,\qquad
R_{\nu j}^*=R_{\nu j}(Y_*).
$$

因原R是Y的二次多项式，有字面差式

$$
R_{\nu j}(Y)-R_{\nu j}^*
=(Y+\mathcal C)
\left[e_{\nu j}-d_{\nu j}(Y-\mathcal C)\right],
$$

$$
e_{\nu j}=B_{\nu+j}-A_jL_\nu(B)-B_jL_\nu(A).
\tag{19}
$$

结合(16)，得到普通理想相等

$$
\boxed{
(R_{\nu j}(Y))_{\nu,j}
=(Y+\mathcal C,\ R_{\nu j}^*)_{\nu,j}.
}
\tag{20}
$$

所有剩余R*必须继续保留。
本篇没有说任意四个查询A都落在曲线上。

在R*商中，父稿的完整递推仍给

$$
x_*=L_1(\widehat W),\qquad
\widehat W=\widehat W_0v(x_*),\qquad
1=\widehat W_0k(x_*)+\vartheta_*,
\tag{21}
$$

vartheta*有完整R*乘子。
故同一个位置、幅度和kappa同时恢复，
没有为X另选一根或为xi另选一点。

## 7. 原mean首一二次成为未消费的额外相容

应用于i时，Y=X，记Ci=mathcal C(Ai)。
原三个rest mean构造的首一二次仍是

$$
Q_m=X^2+\mathfrak a_mX+\mathfrak b_m.
$$

其全部原自项、mean平方差和旧分母照4226保留。
由(16)有新的纯保留基原来源

$$
\boxed{
\Psi_m=\mathcal C_i^2-\mathfrak a_m\mathcal C_i+\mathfrak b_m
=Q_m-(X+\mathcal C_i)(X-\mathcal C_i+\mathfrak a_m).
}
\tag{22}
$$

这里没有用Qm构造Ci；
(22)确是曲线恢复之后仍需满足的真实mean相容。

五条已刊真实低P/H行Lj=aj-circle+Xbj-circle给

$$
\boxed{
\Lambda_j=a_j^\circ-b_j^\circ\mathcal C_i
=L_j-b_j^\circ(X+\mathcal C_i).
}
\tag{23}
$$

全部其它P/H与四mean按同一点替换X=−Ci。
对任何有限多项式F，

$$
F(X)-F(-\mathcal C_i)
=(X+\mathcal C_i)
\sum_{j\ge1}f_j\sum_{\ell=0}^{j-1}
X^{j-1-\ell}(-\mathcal C_i)^\ell.
\tag{24}
$$

不添加未来源的偶/奇零条件。
四个mean全部保留，
不以单个Psi_m代替它们。
原实际公共chi也保持同一个值。

## 8. 同一几何恢复应用于整b列

沿4226记b的五个恢复系数B1*…B5*。
原Ub=−2/r是旧单位。

定义归一b列

$$
W_b=\frac{Z_b^*}{U_b}
=A_b+Y_bB,
$$

$$
A_b=K_w^{-1}
(0,B_4^*/U_b,B_3^*/U_b,B_2^*/U_b,B_1^*/U_b,1)^t,
\qquad
Y_b=B_5^*/U_b.
\tag{25}
$$

查询方向B还是同一个Kw逆e0。
因此使用同一(1)和同一有限构造，
有完整普通曲线来源

$$
\boxed{
Y_b+\mathcal C_b=\mathcal E_b,\qquad
\mathcal C_b=\mathcal C(A_b),\qquad
\mathcal E_b\in(R_{\nu j}^{(b)}).
}
\tag{26}
$$

a,b等原权没有参与构造mathcal C。
它完全由相应归一曲线和固定K给出。

4226的真实阶梯结构说明B1*…B4*均不含c1。
所以Ab、Cb以及恢复值Yb*=−Cb均不含c1。
原来源Eb=Yb+Cb在代入实际Yb(c1)后仍含c1；
不将Eb本身误说成不含c1。

Cb对四个归一b查询的次数至多4。
它代入Bj*后的次数不在本篇另作未经核对的上界。

## 9. 新的c1一次原来源和整个b列的替换

令

$$
\mathcal D_*=D^2P_U(e_i,V_1^*),\qquad
\ell_b=\frac{3(2u-3)}{2r^2}.
$$

ell_b是同图旧单位。
D*始终未付款。

原第五个P-jet的完整恢复式中，
c1只通过V4的第i项2c1出现在D²P_U(V1,V4)内。
B1*…B4*不含c1，所有其它项也不含c1。
故有尚未取Ev商的准确仿射式

$$
\boxed{
B_5^*=\overline B_5-\frac{2\mathcal D_*}{\ell_b}c_1.
}
\tag{27}
$$

barB5表示对这条已恢复多项式的c1常项抽取。
这不是把物理图额外限制到c1=0。

(27)使用的是原修正F5，
即P5+3Ev tauV5/r²。
没有漏掉未商P5中的第i项Ev费用。

将(27)与(26)相合，得到整分量的新原一次式

$$
\boxed{
\Xi_b
:=2\mathcal D_*c_1
-\ell_b(\overline B_5+U_b\mathcal C_b)
=-\ell_bU_b\mathcal E_b.
}
\tag{28}
$$

右边有完整b真实曲线、原五P恢复及定义误差标签。
Xi_b的头为2D*，没有倒它。

若D*单位，(28)普通恢复c1。
若D*=0，则保剩余常项原式。
若D*²=0或其它厚层，则仍保(28)及原相应幂，
绝不以D*=0替代。

还可以在整个分量上直接把b列替为

$$
\widetilde Z_b
=U_b(A_b-\mathcal C_bB).
\tag{29}
$$

这条完整恢复列不含c1。
并且字面

$$
\boxed{
Z_b^*-\widetilde Z_b
=U_b(Y_b+\mathcal C_b)B
=-\frac{\Xi_b}{\ell_b}B.
}
\tag{30}
$$

(30)仅除旧ell_b，不除D*。
所以D*零层及其全部nil厚度也保同一个b列运输。

b的剩余曲线约束必须在(29)上继续保留；
不是由任意Ab自动生成一个真实b点。

结合两次(20)，原双方曲线可普通双向改写成：

- i的X+Ci及在其恢复列上的全部Ri*；
- b的Xi_b及在(29)上的全部Rb*；
- 原旧支撑、全部其余原P/H/四mean和共同尺度。

这里仍只有原图的关系，
没有增加新的自由点或未匹配幅度。

## 10. 归一、曲线、K与真实单位的全部未取商差

若归一关系暂未定义为字面，
置

$$
\epsilon_{\rm norm}=\sum_{j=0}^3k_jW_j-1.
$$

则八R的正向原来源应读作

$$
R_{\nu j}
=\sum_{\ell=0}^3k_\ell
(W_{\nu+j}W_\ell-W_{\nu+\ell}W_j)
-\epsilon_{\rm norm}W_{\nu+j}.
\tag{31}
$$

这列出归一误差，不能只在零商中删掉。

反向递推置x=L1(W)、epsilon_j=Wj−W0xj，
先由R1,0…3得到epsilon1…4。
令vartheta=Σj1..3 kj epsilon_j，则完整式为

$$
1=W_0k(x)+\vartheta-\epsilon_{\rm norm}.
$$

若V=L2−x²，

$$
V=k(x)(\epsilon_2-R_{20})
+(\vartheta-\epsilon_{\rm norm})V,
$$

$$
\epsilon_5=R_{23}+x^2\epsilon_3+W_3V.
\tag{32}
$$

所以(21)所有位置/幅度/kappa来源也保epsilon_norm。

对独立原K和查询，仍用

$$
K_w(W_{\rm phys}-W)
=\epsilon_z-\epsilon_KW_{\rm phys}.
\tag{33}
$$

Kw逆、实际Sym5帧及其所有有限定义差均保。
源(1)的zeta和每个新系数
若先放在独立坐标环，也用同一固定次序的有限多项式差商回填。

b的归一还含原Ub及其恢复差。
对Zb/Ub与Zb*/Ub*逐项使用实际分母差式，
不把Ub的规范像冒称为原常数。
本篇(25)只是明确的投影表达式。

原幅度Gamma_i、Gamma_b、kappa_i、kappa_b及所有点差
的恢复像仍由原单位与这些差普通付款。
若某个恢复像规范为零，使用实际原1证书返回矛盾；
不能仅在零代数中写0=1。

## 11. 全Gram、N、四mean和实际幅度同时随动

恢复i的列记为

$$
\widetilde Z_i=2(A_i-\mathcal C_iB).
$$

原列与新列差为

$$
Z_i-\widetilde Z_i=2(X+\mathcal C_i)B
$$

加原K/归一/幅度定义差。
b列差由(30)给出，c,d仍为原实际列。

对每条真实K边，完整替换使用

$$
K(Z_j-\Delta_j,Z_l-\Delta_l)-K(Z_j,Z_l)
=-K(\Delta_j,Z_l)-K(Z_j,\Delta_l)+K(\Delta_j,\Delta_l).
\tag{34}
$$

不能只保线性差。

自然Gram的两个自项仍是

$$
4K(\widetilde W_i,\widetilde W_i),\qquad
K(\widetilde Z_b,\widetilde Z_b).
$$

完整曲线恢复把它们写成线性加平方曲线误差；
i前因子4、b无此前因子4的区别保留。

N对Gram一次、对输入行二次。
对实际q差Deltaq、Gram差DeltaG，

$$
N_{G+\Delta G}(q+\Delta q)-N_G(q)
=B_{N,G}(q,\Delta q)+N_G(\Delta q)
+N_{\Delta G}(q+\Delta q),
\tag{35}
$$

其中BN是未除2的交叉项。

四mean同时随D、d、F变动。
对完整DeltaG，
Deltad=DeltaG a、DeltaD=DeltaGdiag(a)、DeltaF=tauDeltad/2，
使用父证明已经列全的

$$
\begin{aligned}
\Delta E_j={}&
\sum_l a_l[2G_{jl}\Delta G_{jl}+(\Delta G_{jl})^2]\\
&-2(D_G\Delta d+\Delta Dd_G+\Delta D\Delta d)_j\\
&-4d_j\Delta d_j-2(\Delta d_j)^2\\
&+4F\Delta d_j+4\Delta Fd_j+4\Delta F\Delta d_j.
\end{aligned}
\tag{36}
$$

权、半权、Ev或实际m若尚独立，
再加它们按固定次序的有限差商。
没有添加外部均值。

P/H始终使用原同一个

$$
s_{\rm act}=m/\gamma_w,\qquad
\chi=\gamma_w^6/m^3.
$$

全P的三次差、H中原R²的完整平方差及独立m费用，
沿4213/4226原链同时回填。
本篇没有给恢复后的P与H分别选一个尺度。

所有有理叶使用

$$
A/d-A^*/d^*
=\frac{d^*(A-A^*)-A^*(d-d^*)}{dd^*},
\tag{37}
$$

并在最后正乘实际d、d*。
各原单位只是其真实恢复像的付款，
没有额外取参数范数逆。

## 12. 完整新相容与保留范围

本篇可以在整分量上作如下同点普通替换：

1. 用曲线自生Qc恢复i的最后查询X；
2. 保全部Ri*，而不认为任意低查询都是实际点；
3. 用同一曲线构造恢复b的最后归一查询；
4. 保Xi_b和全部Rb*，完整运输到不含c1的b列；
5. 保原全部高P/H、四mean、权、幅度、点差和同一公共尺度。

此前原mean首一二次完整留下，
并给(22)的实际保留基相容。
五个低P/H行留下(23)；
其它高源都按(24)保全部有限差商。

尤其(28)不是单D*头的付款。
D*=0、D*²=0及原临界层全部保留。
没有重新计数原P2，也没有借旧冻结计算尾。

四次查询恢复给两个真实列最后查询的普通替换。
b的最后查询此前已由P5恢复，不能重复计成又消去一个自由变量。
其余位置、权和尺度仍需满足完整剩余系统。
本篇不宣称原图空、位置总长度已有限，
或某个单minor/单mean头已经成为单位。
