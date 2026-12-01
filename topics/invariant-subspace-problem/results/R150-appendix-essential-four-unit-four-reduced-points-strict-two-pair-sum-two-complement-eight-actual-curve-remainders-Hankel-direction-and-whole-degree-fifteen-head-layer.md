# R150：严格总和二互补分量的八条真实曲线余式、无范数的最后查询恢复与完整十五次头零层

性质：完整纯数学推导。
没有数学程序、导入、AST、试算、FIRST、矩阵执行或旧尾重放。

## 1. 同一原图、父来源与本篇结论

本篇仍在严格总和二、唯一2+2四邻原图的一个
Ui=2m互补分量中。
i,b同块，c,d同块。
不迁到一般四权、三邻或unit311。

使用以下完整原来源：

- 4213的同一实际尺度、全P/H与四mean，
  blob adcded4238736cb23fde50559befcd435be4def8；
- 4216的四互补分量CRT及权/邻值恢复，
  已刊blob4452575f3baf410fbf44bd6fd1652479b514a6d7；
- 4226的整b列五P-jet恢复、两个曲线自项及全分量mean首一二次，
  已刊blob bc6af20740ec45f6c14c4e91a0513867e2368406；
- 随后的五条真实低P/H一次行稿，
  blob dfcb0d5f4403f4c5ab958037d991aceb284f83a0。

原P2已经用于恢复b列的第二个系数。
这里不再把P2计成独立的rho二次。

本篇新增的结论是：

1. 把i的四条真实曲线关系，普通双向改写成八条归一Hankel关系。
2. 它们在同一mean首一二次中的八个一次头，
   普通生成固定查询方向的全部四个Hankel三阶子式。
3. 对真实固定K，得到一个首一化后次数恰为15的固定位置多项式。
   在其开图中，最后查询X和i位置、幅度均有完整普通恢复。
4. 八个头同时为零的整个层，以及任意给定的联合幂零厚层，
   保留这个十五次多项式的相应完整幂。
   原无穷远图也在证明中，没有只查有限w。

这里没有证明四个Hankel子式在整个P1上互素。
也没有付款这个十五次多项式，或宣称整个原位置图有限、为空。
其开图与保留层始终同时保留。

## 2. 同一首一二次、真实i列及系数环

在父稿的实际标记无穷远帧中，
令v(t)=(1,t,...,t5)^t，并写

$$
W(X)=K_w^{-1}(X,c_1,c_2,c_3,\rho,1)^t=A+XB,
$$

$$
A=K_w^{-1}(0,c_1,c_2,c_3,\rho,1)^t,\qquad
B=K_w^{-1}e_0,\qquad Z_i=2W.
\tag{1}
$$

Kw始终是原固定K在实际Sym5帧中的矩阵。
它不是自由对称Gram矩阵。
b恢复列Zb*、c,d两真实列都与X无关。

记

$$
k(t)=K_w(e_5,v(t))=\sum_{j=0}^3k_jt^j.
\tag{2}
$$

Kw55=Kw54=0来自整条实际曲线的自配对及一阶配对恒等式。
本篇不反k3，保其全部零头。

由(1)，尚未取任何曲线或mean商已经有

$$
\sum_{j=0}^3k_jW_j=1,\qquad
\sum_{j=0}^3k_jA_j=1,\qquad
\sum_{j=0}^3k_jB_j=0.
\tag{3}
$$

父稿用三个真实rest mean构造

$$
Q_X=X^2+\mathfrak aX+\mathfrak b
=\frac{E_k(G^\flat)}{4\alpha s g_k^2}
-\sum_{j\ne i}\frac{a_jE_j(G^\flat)}
{2\alpha s^2g_kg_j},
\tag{4}
$$

其中alpha=ai，s=1−2alpha=2ab，
gb=(Zb*)0、gc=Gamma_c、gd=Gamma_d。
固定rest标签k可取c。
所有这些分母均由同图真实旧单位及其恢复像支付。

(4)包括两个真实曲线自项和完整mean差的费用。
它不使用某一个单mean头或Djet的逆。

以下先在不含X的系数环B上工作。
原权、低查询、rest位置、实际帧、chi与旧系数分母仍在B中。
初始B[X]/(QX)确为自由二元。
依赖X的实际支撑，例如W0的旧单位像，
只在实际物理呈示中运输；
不把它的二次范数预先倒进B。

## 3. 八条真实曲线关系及其正向普通来源

对任意六维列Z定义

$$
L_\nu(Z)=\sum_{\ell=0}^3k_\ell Z_{\nu+\ell}
\quad(\nu=1,2).
$$

对nu=1,2与j=0,1,2,3，定义

$$
R_{\nu j}(X)=W_{\nu+j}-W_jL_\nu(W).
\tag{5}
$$

由(3)，字面

$$
R_{\nu j}
=\sum_{\ell=0}^3k_\ell
\bigl(W_{\nu+j}W_\ell-W_{\nu+\ell}W_j\bigr).
\tag{6}
$$

故每条R都是同一3×4 Hankel矩阵的二阶子式的实际线性组合。

为明确它们并非附加给自由列的新条件，
保父稿四条原曲线式

$$
C_j=W_0W_j-W_1W_{j-1}\quad(j=2,3,4,5).
\tag{7}
$$

在原实际W0旧单位支撑上，令y=W1/W0，并记

$$
\Delta_0=\Delta_1=0,\qquad
\Delta_j=W_j-W_0y^j
=\sum_{\ell=2}^{j}y^{j-\ell}\frac{C_\ell}{W_0}.
\tag{8}
$$

定义

$$
E_\nu=\sum_{\ell=0}^3k_\ell
(\Delta_{\nu+\ell}-y^\nu\Delta_\ell).
$$

从(3)直接得到

$$
L_\nu(W)=y^\nu+E_\nu,
$$

$$
\boxed{
R_{\nu j}=\Delta_{\nu+j}-y^\nu\Delta_j-W_jE_\nu.
}
\tag{9}
$$

所以全部八R由原四C普通返回。
(8)的逆只是真实W0的旧单位及其有限定义误差。
没有对W0(X)在二次环境中的范数取逆，
也没有只保一个共轭根。

## 4. 八R的无范数反向恢复

八R还直接恢复同一个真实位置和幅度。
这一方向甚至不需要先倒W0。

令

$$
x_*:=L_1(W),\qquad
\varepsilon_j=W_j-W_0x_*^j.
$$

由R1,0至R1,3，

$$
\varepsilon_0=0,\qquad
\varepsilon_j=\sum_{q=0}^{j-1}
x_*^{j-1-q}R_{1q}\quad(1\le j\le4).
\tag{10}
$$

置

$$
\vartheta=\sum_{j=1}^3k_j\varepsilon_j,\qquad
\kappa_*=k(x_*).
$$

把(10)代入(3)，得到字面单位运输式

$$
\boxed{1=W_0\kappa_*+\vartheta.}
\tag{11}
$$

因vartheta在八R理想中，
W0与kappa*在该商中均由实际表达式互付逆。
没有某个未知头、自由范数或选根付款。

令V=L2(W)−x*2。由R20，

$$
W_0V=\varepsilon_2-R_{20}.
$$

结合(11)，完整普通式为

$$
\boxed{V=\kappa_*(\varepsilon_2-R_{20})+\vartheta V.}
\tag{12}
$$

最后第五坐标的差为

$$
\boxed{
\varepsilon_5=R_{23}+x_*^2\varepsilon_3+W_3V.
}
\tag{13}
$$

(10)–(13)给全部六坐标的有限原乘子。
所以在八R商中，

$$
W=W_0v(x_*),\qquad
W_0k(x_*)=1,\qquad
Z_i=2W_0v(x_*).
\tag{14}
$$

i的真实归一幅度就是2W0。
位置是L1(W)，而不是新增自由根。

四C也可不使用任何逆直接由R返回：

$$
C_j=W_0R_{1,j-1}-W_{j-1}R_{10}
\quad(j=2,3,4),
$$

$$
C_5=W_0R_{23}-W_1R_{22}+L_2(W)C_3.
\tag{15}
$$

因此在原实际旧支撑上，

$$
(C_2,C_3,C_4,C_5)
=(R_{10},\ldots,R_{13},R_{20},\ldots,R_{23}).
\tag{16}
$$

(11)还说明，八R本身已提供所需W0旧单位像的普通运输。
这不是在一个零代数中只用0=1作为原证据。

## 5. 同一QX中的八个完整余式

在(5)中代W=A+XB。
定义与X无关的系数

$$
r_{\nu j}
=A_{\nu+j}-A_jL_\nu(A)+\mathfrak b B_jL_\nu(B),
$$

$$
h_{\nu j}
=B_{\nu+j}-A_jL_\nu(B)-B_jL_\nu(A)
+\mathfrak aB_jL_\nu(B),
$$

$$
d_{\nu j}=B_jL_\nu(B).
\tag{17}
$$

有未取商字面式

$$
\boxed{
R_{\nu j}=r_{\nu j}+Xh_{\nu j}-Q_Xd_{\nu j}.
}
\tag{18}
$$

实际来源是一整条r+Xh。
本篇绝不把它拆成r=h=0。

父稿五条低P/H行记为

$$
L_j=a_j^\circ+Xb_j^\circ\quad(j=0,\ldots,4).
\tag{19}
$$

连同(18)的八条完整余式，
共有十三条同一点的一次行。
在自由二元基(1,X)中，每条c+Xh及其X倍给两列

$$
\binom c h,\qquad
\binom{-\mathfrak b h}{c-\mathfrak a h}.
\tag{20}
$$

全部二十六列保留。
它们给十三条实际行所生成的完整理想模，
不以系数分别为零或只取部分子式替代。

原剩余P/H、四mean、b曲线及所有支撑仍同时保留。
没有执行这张矩阵，也没有宣称其满秩或字面1成员。

## 6. 全部Hankel三阶子式普通属于八个头

对六维列Z写

$$
\mathscr H(Z)=
\begin{pmatrix}
Z_0&Z_1&Z_2&Z_3\\
Z_1&Z_2&Z_3&Z_4\\
Z_2&Z_3&Z_4&Z_5
\end{pmatrix}.
\tag{21}
$$

令

$$
u_0=(1,L_1(A),L_2(A))^t,\qquad
u_1=(0,L_1(B),L_2(B))^t,
$$

$$
r_A=(A_0,A_1,A_2,A_3),\qquad
r_B=(B_0,B_1,B_2,B_3).
$$

则由(17)逐项得到

$$
\boxed{
\mathscr H(B)
=\mathscr P+\mathscr E,\qquad
\mathscr P=u_0r_B+u_1(r_A-\mathfrak a r_B),
}
$$

$$
\mathscr E=
\begin{pmatrix}
0&0&0&0\\
h_{10}&h_{11}&h_{12}&h_{13}\\
h_{20}&h_{21}&h_{22}&h_{23}
\end{pmatrix}.
\tag{22}
$$

这是系数环中的字面身份，
不需要曲线商、QX商、域、秩点论证或任何新逆。

P的每列均为u0、u1的线性组合。
三列行列式展开后每项有重复列，所以任意交换底环上
P的全部三阶子式字面为零。

为给出完整普通乘子，固定I=(i0<i1<i2)。
记Hj、Pj为(22)相应矩阵的第j列，且

$$
D_{I,\nu,t}
=\det(H_{i_0},\ldots,H_{i_{t-1}},
e_\nu,P_{i_{t+1}},\ldots,P_{i_2})
\quad(0\le t\le2,\ \nu=1,2).
$$

这里三维标准列e1、e2指第二、第三行。
按从左到右逐列替换，

$$
\boxed{
\det\mathscr H(B)_I
=\sum_{t=0}^2\sum_{\nu=1}^2
h_{\nu,i_t}D_{I,\nu,t}.
}
\tag{23}
$$

每个乘子都是明确二阶行列式，
并且允许含其它h，故全部非约化厚度已保。
四个三阶子式都普通属于

$$
\mathfrak h=(h_{10},\ldots,h_{13},h_{20},\ldots,h_{23}).
\tag{24}
$$

这不是说这些头本身属于原物理理想。
它们是实际曲线行在同一QX中的系数。
其共同零层是另外保留的完整层。

## 7. 原固定K的逆第五幂曲线

本节只使用原固定矩阵

$$
K_0=\begin{pmatrix}
0&0&0&0&5&-1\\
0&0&0&-32&5&-1\\
0&0&54&-4&5&0\\
0&-32&-4&-8&0&0\\
5&5&5&0&0&0\\
-1&-1&0&0&0&0
\end{pmatrix},
\qquad \det K_0=-25600.
\tag{25}
$$

没有从别图的物理I3(G)付款迁用任何结论。

令

$$
V(w)=K_0^{-1}\operatorname{coef}(t-w)^5,\qquad
A_w=w^4(w+5).
$$

原六坐标完整为

$$
V_0=-\frac{A_w-40w^2+16w+112}{128},\qquad
V_1=\frac{A_w-40w^2+16w-16}{128},
$$

$$
V_2=1-w,\qquad V_3=-\frac{A_w}{32},
$$

$$
V_4=\frac{-A_w-80w^3+432w-432}{40},
$$

$$
V_5=\frac{7w^5-5w^4-80w^3+432w-432}{8}.
\tag{26}
$$

可直接乘(25)的六行核回

$$
K_0V=(-w^5,5w^4,-10w^3,10w^2,-5w,1)^t.
\tag{27}
$$

例如V0+V1=−1，5V4−V5=−w5；
第三、第四行分别给−10w3、10w2。
没有计算程序或接口探测。

对原标记点的完整齐次坐标(omega0:omega1)，定义

$$
\widehat V(\omega_0,\omega_1)
=K_0^{-1}\operatorname{coef}
(\omega_1S-\omega_0T)^5.
\tag{28}
$$

六坐标都为齐次五次。
(26)是omega1=1的图，未删除无穷远点。

定义固定齐次十五次

$$
\widehat{\mathfrak F}(\omega_0,\omega_1)
=\det\mathscr H(\widehat V)_{\{0,1,2\}},
\qquad
\mathfrak F_0(w)=\widehat{\mathfrak F}(w,1).
\tag{29}
$$

这里固定使用同一个三阶子式，
不从若干数值点中挑选有利子式。

在原无穷远点，

$$
\widehat V(1,0)
=(-1/128,\,1/128,\,0,\,-1/32,\,-1/40,\,7/8)^t,
$$

$$
\boxed{\widehat{\mathfrak F}(1,0)=\frac3{327680}.}
\tag{30}
$$

因为V2=0，所用行列式正是
−V0 V3²−V1² V4，给(30)。

另外

$$
V(0)=(-7/8,-1/8,1,0,-54/5,-54)^t,
$$

$$
\mathfrak F_0(0)
=\frac{189}{20}+\frac{27}{160}-1
=\frac{1379}{160}.
\tag{31}
$$

所以F0次数恰为15，并有固定首一化

$$
\boxed{\Phi_{15}(w)=\frac{327680}{3}\mathfrak F_0(w).}
\tag{32}
$$

本篇不分解它，不选十五个根，不假定无重根。

## 8. 全primitive标记点与真实Sym5运输

使用齐次列

$$
v_d(S,T)=(T^d,ST^{d-1},\ldots,S^d)^t.
$$

定义Sd(M)使vd(M(S,T))=Sd(M)vd(S,T)。
全部Sd是固定整系数矩阵。

在omega1单位图，w=omega0/omega1，取

$$
M_0(w)=\begin{pmatrix}w&-1\\1&0\end{pmatrix}.
$$

在omega0单位图，s=omega1/omega0，取

$$
M_1(s)=\begin{pmatrix}1&0\\s&1\end{pmatrix}.
\tag{33}
$$

两矩阵行列式均为1，并把新无穷远点送到真实标记点。
全部活动点与标记点的原差已付，
故在这两实际帧中活动点全部有限。

具体若原活动点为Pj=(Xj:Yj)，
Mlambda逆Pj=(Xj':Yj')，
则Yj'是该点与标记点的相应实际差。
它为原旧单位，且

$$
S_5(M_\lambda)^{-1}\gamma_jv_5(P_j)
=\gamma_j(Y_j')^5v(x_j'),\qquad
x_j'=X_j'/Y_j'.
\tag{34}
$$

活动幅度按(34)随动；
标记点幅度也按所选primitive代表的五次比例随动。
公共m始终是原同一个m，
归一尺度m/gamma_w不是任意重新指定的尺度。

令

$$
K_\lambda=S_5(M_\lambda)^tK_0S_5(M_\lambda),
\qquad B_\lambda=K_\lambda^{-1}e_0.
$$

因为两个图中实际第五幂在该帧均变成−T5，

$$
S_5(M_0)^t\operatorname{coef}(t-w)^5=-e_0,
$$

$$
S_5(M_1)^t\operatorname{coef}(sS-T)^5=-e_0.
$$

故字面

$$
V(w)=-S_5(M_0)B_0,\qquad
\widehat V(1,s)=-S_5(M_1)B_1.
\tag{35}
$$

一般Catalecticant协变为

$$
\boxed{
\mathscr H(S_5(M)Z)
=S_2(M)\mathscr H(Z)S_3(M)^t.
}
\tag{36}
$$

其证明是vd的单项式身份：
H(v5)=v2 v3^t；
比较五次齐次多项式的六个系数，得到任意Z的(36)。
因此不借域上点稠密性，任意交换底环同样成立。

两图detS2=(detM)3=1。
第一图的实际三次矩阵为

$$
S_3(M_0)=
\begin{pmatrix}
0&0&0&1\\
0&0&-1&w\\
0&1&-2w&w^2\\
-1&3w&-3w^2&w^3
\end{pmatrix}.
\tag{37}
$$

其转置前3列的四个三阶子式，
只有行组{1,2,3}非零且等1。
由(35)(36)和完整Cauchy–Binet字面展开，

$$
\boxed{
\mathfrak F_0(w)
=-\det\mathscr H(B_0)_{\{1,2,3\}}.
}
\tag{38}
$$

第二图的实际三次矩阵为

$$
S_3(M_1)=
\begin{pmatrix}
1&3s&3s^2&s^3\\
0&1&2s&s^2\\
0&0&1&s\\
0&0&0&1
\end{pmatrix}.
\tag{39}
$$

其转置前3列按行组012、013、023、123的三阶子式为
1、s、s²、s³。
因此

$$
\boxed{
\mathfrak F_1(s):=\widehat{\mathfrak F}(1,s)
=-(\Delta_{012}+s\Delta_{013}+s^2\Delta_{023}+s^3\Delta_{123}),
}
\tag{40}
$$

其中Delta_I=det H(B1)_I。

(38)(40)保两个全primitive图、所有原重数和所有零头。
特别没有删除w=−1、k3=0或原无穷远层。

在两图重叠上，

$$
\mathfrak F_1(s)=s^{15}\mathfrak F_0(1/s).
\tag{41}
$$

(41)只用两图已付的坐标单位。
物理列、幅度、P/H系数和mean仍按同一真实帧一起运输。

## 9. 真正的X恢复开图与全部同点源

把(23)代入(38)或(40)。
在每个primitive图中，
得到明确有限的系数sigma_nu,j使

$$
\boxed{
\mathfrak F_\lambda=\sum_{\nu=1}^2\sum_{j=0}^3
\sigma_{\nu j}h_{\nu j}.
}
\tag{42}
$$

第一图只需(23)的I=123并取负号。
第二图按(40)的1,s,s²,s³逐项取负号。
这定义了每个sigma，没有隐含求解或未记录的矩阵逆。

置

$$
\mathcal C_X=\sum_{\nu,j}\sigma_{\nu j}r_{\nu j},
\qquad
\mathcal T_X=\sum_{\nu,j}\sigma_{\nu j}d_{\nu j}.
$$

由(18)(42)，未取商字面

$$
\boxed{
\mathcal R_X:=\mathfrak F_\lambda X+\mathcal C_X
=\sum_{\nu,j}\sigma_{\nu j}R_{\nu j}+Q_X\mathcal T_X.
}
\tag{43}
$$

故RX有全部真实曲线、原mean与定义差的普通标签。

在F_lambda单位的开图上，

$$
X_*=-\mathcal C_X/\mathfrak F_\lambda,\qquad
x_i^*=L_1(A+X_*B),\qquad
\Gamma_i^*=2(A+X_*B)_0.
\tag{44}
$$

(10)–(14)同时恢复真实曲线、kappa_i与幅度。
只需条件开图F_lambda的一个逆，
没有Djet逆、某个W0范数或任一单mean头逆。

更一般，任何一个h_nu,j的开图都由(18)直接恢复X。
F开图是由(42)明确覆盖的一个完整开图；
不宣称它穷尽所有可恢复位置。

为避免只在开图作形式代换，
对任一实际多项式P(X)=Σj0..d pj Xj有

$$
\begin{aligned}
&\mathfrak F_\lambda^dP(X)
-\sum_{j=0}^d p_j(-\mathcal C_X)^j
 \mathfrak F_\lambda^{d-j}\\
&=\mathcal R_X
\sum_{j=1}^d p_j\mathfrak F_\lambda^{d-j}
\sum_{\ell=0}^{j-1}
(\mathfrak F_\lambda X)^{j-1-\ell}
(-\mathcal C_X)^\ell.
\end{aligned}
\tag{45}
$$

所有幂非负，全部有限普通乘子已给。

例如原QX给纯基普通后果

$$
\boxed{
\mathcal C_X^2-\mathfrak a\mathfrak F_\lambda\mathcal C_X
+\mathfrak b\mathfrak F_\lambda^2
=\mathfrak F_\lambda^2Q_X
-\mathcal R_X(\mathfrak F_\lambda X-\mathcal C_X
+\mathfrak a\mathfrak F_\lambda).
}
\tag{46}
$$

五个原低行给

$$
\boxed{
\mathfrak F_\lambda a_j^\circ-b_j^\circ\mathcal C_X
=\mathfrak F_\lambda L_j-b_j^\circ\mathcal R_X.
}
\tag{47}
$$

其它高P/H、四mean、双方曲线及所有实际支撑
均按(45)同时代换，并保原有理叶的真实分母。
在F开图这给完整双向呈示。

在F=0的层，本篇不以(45)的正乘后果替代原完整系统，
也不因为正乘可能失去效力而删除该层。

## 10. 完整共同头零层、无穷远与任意幂零厚度

令h为(24)的八头理想。
由(42)，F_lambda字面属于h。
因此对每一个给定N≥1，

$$
\mathfrak F_\lambda^N\in\mathfrak h^N.
\tag{48}
$$

完整乘子就是(42)的有限N次多项式展开。
不从约化点关系猜测一个幂次。

第二图有

$$
\mathfrak F_1(s)=\lambda_0+s\Psi(s),\qquad
\lambda_0=\frac3{327680}.
$$

定义实际有限多项式
Psi_N=(F1(s)^N−lambda0^N)/s。
则

$$
\boxed{
1=\lambda_0^{-N}\mathfrak F_1(s)^N
-s\,\lambda_0^{-N}\Psi_N(s).
}
\tag{49}
$$

在共同头N次厚层中，
(48)(49)普通支付s的逆。
所以该整个厚层都回到原有限w图；
这一步不只排除无穷远的约化点。

结合(41)，在该有限图保留

$$
\boxed{\Phi_{15}(w)^N=0.}
\tag{50}
$$

N=1时，整个共同头零层落在完整首一十五次常数代数上。
所有因子与原重数保留，未选一个根，也未取根式。

给定其余保留变量的系数环R，
初始R[w]/(Phi15^N)以1,...,w^(15N−1)为自由基。
若QX的系数已在该初始环中，随后添QX才给逐次首一的自由30N元环境。
一般情形先保QX实际系数分母的原支撑局部化，再添首一二次；
不据此在任意底基上宣称所得局部化仍自由或有限。

实际图还必须取全部原关系和真实支撑。
若其余保留基为Artin环，第一步长度为15N倍基长度，
实际支撑局部化不增加长度，首一QX使长度乘2，
随后所有原商也不增加长度。
故该厚层长度至多30N倍基长度，但不把最终物理商称作自由30N。

其余基中仍有权、低查询、rest位置和实际共同尺度。
这个相对界不是整个原位置问题有限性的结论。

## 11. 从模型恒等式返回未取商原标签

### 11.1 完整K、帧与i列定义差

若先独立保原Kw、实际i列和查询，
写Kphys=Kw+epsilonK，
zphys=(X,c1,c2,c3,rho,1)^t+epsilon_z，
且Kphys Wphys=zphys。
则完整式

$$
\boxed{
K_w(W_{\rm phys}-W)
=\epsilon_z-\epsilon_KW_{\rm phys}.
}
\tag{51}
$$

Kw逆只有固定detK0及真实detSym5的旧单位费用。
若帧本身先独立，
epsilonK还包含S5^tK0S5的完整有限定义差。

实际归一Wphys0=1/kappa_i，
因此Delta=Wphys−W给

$$
1=\kappa_iW_0+\kappa_i\Delta_0.
\tag{52}
$$

这是(8)正向使用W0逆的原付款。
没有把商中的规范W0或其范数当作原单位。

四条曲线的完整平方差为

$$
\begin{aligned}
C_j(W)={}&C_j(W_{\rm phys})
-W_{{\rm phys},0}\Delta_j-W_{{\rm phys},j}\Delta_0
+\Delta_0\Delta_j\\
&+W_{{\rm phys},1}\Delta_{j-1}
+W_{{\rm phys},j-1}\Delta_1-\Delta_1\Delta_{j-1}.
\end{aligned}
\tag{53}
$$

原实际列若直接定义在曲线上，第一项字面零；
若先保独立原坐标，第一项仍作为原定义标签保留。
再接(8)(9)得到八R的全部原来源。

相反，(10)–(14)保全部原点、幅度及kappa定义费。
所有b列差继续沿原五个P-jet的依序有限差商，
没有重建第二套独立的b列。

### 11.2 两个自项、原mean与QX

仍令

$$
G^\natural-G^\flat
=\epsilon_i e_ie_i^t+\epsilon_b e_be_b^t,
\quad
\epsilon_i=4K_w(W,W),\quad
\epsilon_b=K_w(Z_b^*,Z_b^*).
\tag{54}
$$

(14)的完整曲线差给

$$
K_w(W,W)
=2W_0K_w(v(x_*),\varepsilon)+K_w(\varepsilon,\varepsilon).
\tag{55}
$$

i项前因子4保持；
b项按完整Zb*列使用，不额外乘4。

对任意完整Gram差DeltaG，
令Deltad=DeltaG a、DeltaD=DeltaG diag(a)、
DeltaF=tau Deltad/2。
原mean的精确差为

$$
\begin{aligned}
E_j(G+\Delta G)-E_j(G)
={}&\sum_l a_l[2G_{jl}\Delta G_{jl}+(\Delta G_{jl})^2]\\
&-2(D_G\Delta d+\Delta Dd_G+\Delta D\Delta d)_j\\
&-4(d_G)_j\Delta d_j-2(\Delta d_j)^2\\
&+4F_G\Delta d_j+4\Delta F(d_G)_j+4\Delta F\Delta d_j.
\end{aligned}
\tag{56}
$$

因此(4)的QX普通返回原四mean，
包含epsilon_i epsilon_b及全部平方误差。
原权若尚独立，再按原四权固定顺序作有限多项式差商，
不把半权或Ev误差当作免费定义。

### 11.3 全P/H、实际公共尺度与逐式运输

父稿仍保

$$
s_{\rm act}=m/\gamma_w,\qquad
\chi=\gamma_w^6/m^3.
$$

全归一P/H是同一q、同一真实Gram和同一chi。
本篇不增加另一尺度，不增加外部mean，
也不删除独立m与原邻值恢复的费用。

各图中的五个已用P-jet仍有

$$
F_j=P_j+3E_v\tau V_j/r^2,
\qquad
\ell_b(B_j-B_j^*)
=F_j-[S_j(B_{<j})-S_j(B_{<j}^*)].
\tag{57}
$$

所有剩余P/H/mean都先经(57)、原K/帧及实际幅度差，
再应用本篇的(43)(45)。
两图的完整Sym15、Sym10系数变换及尺度，
同时作用于这些原多项式和全部误差。

对任何有理叶A/d及其恢复像A*/d*，始终用

$$
\frac A d-\frac{A^*}{d^*}
=\frac{d^*(A-A^*)-A^*(d-d^*)}{dd^*}.
\tag{58}
$$

最后正乘真实d、d*表达式；
不只乘它们在某一商中的规范代表。

所有新纯基恒等式，包括(42)(43)(46)(47)(48)，
先是模型中的字面有限多项式。
把其每个变量替回原定义，
按固定变量顺序的有限差商保(51)–(58)，
即可给同一原P/H/mean、曲线和支撑的ordinary乘子。

## 12. 准确保留的开放问题

本篇给实际曲线一次头的显式普通控制，
以及F开图上的X、xi和幅度恢复。
它同时给整个共同头零层的固定十五次位置必要式，
保任意给定联合幂零厚度和全部primitive标记点图。

仍保：

- F=0但某个头不为零的其它恢复开图；
- 八头共同零的完整十五次层及所有剩余原P/H/mean；
- b曲线、全部原支撑与同一实际共同尺度；
- 整个保留基上的真实位置相容问题。

本篇没有证明四个固定Hankel三阶子式生成全局单位理想，
没有把五个低P/H行的头拆成原零条件，
没有把相对30N界迁成原位置总长度，
没有重开任何已冻结计算入口。
