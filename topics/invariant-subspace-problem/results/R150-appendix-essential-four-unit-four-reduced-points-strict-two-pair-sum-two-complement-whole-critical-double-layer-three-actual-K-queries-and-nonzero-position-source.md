# R150：严格总和二互补分量的完整临界二重层、三个真实 K 查询式与非零保留位置必要式

性质：完整纯推导。本文没有数学程序、导入、AST、试算或 FIRST。

## 1. 原图与来源范围

固定严格总和二、唯一2+2四邻图的一个 Ui=2m 互补分量，
标签为 i,b,c,d。
原半权、真实列、同一 m、同一 K 和全部幅度沿4213、4216。

本篇直接承接4219：

- 4213原完整矩/幅度/P/H/mean：
  adcded4238736cb23fde50559befcd435be4def8；
- 4216互补CRT及真实P1/P2：
  4452575f3baf410fbf44bd6fd1652479b514a6d7 的已刊数学正文；
- 4219真实P3–P5、三mean共同首一二次与Nw：
  ca3968fb298c350ef870089f2fcc5f08dbbf859b，
  已刊 main 5dd6a8057da9973ca239095087a280910ec443d8。

本篇处理4219尚未覆盖的 Delta_rho=0 整层。
全层保 Djet²=0，不取 Djet=0。

新增必要式只使用原P1/P2/P3和固定K的三个实际查询。
随后把它们接回原Nw、全部P/H、四mean和曲线条件。
本篇未证明原临界层空，也未声称新式独立于所有已有位置或mean约束。

## 2. 保留基与全部真实查询

沿4216记

$$
r=2u-1,\qquad E_v=v^2-(u-1)^2-2,
$$

$$
a_i=\frac{2u+3}{8u},\quad a_b=\frac{2u-3}{8u},
\quad a_c=\frac{2v+3}{8v},\quad a_d=\frac{2v-3}{8v},
$$

$$
U=(2,-2/r,2(u-v)/r,2(u+v)/r).
\tag{1}
$$

U 表示原 Ui/m 的恢复值。
半权差、Ev、qt、独立t及原U定义差仍按父稿保留。

在实际 marked-infinity 帧中，

$$
v(T)=(1,T,\ldots,T^5)^t,\qquad
\kappa_\ell(T)=K(v(T),e_\ell),\qquad \kappa=\kappa_5.
\tag{2}
$$

K55=K54=0，所以 deg kappa≤3、deg kappa4≤4，
其余查询次数≤5。

对三个其余点定义

$$
\rho_j=\frac{\kappa_4(x_j)}{\kappa(x_j)},\quad
s_j=\frac{\kappa_3(x_j)}{\kappa(x_j)},\quad
t_j=\frac{\kappa_2(x_j)}{\kappa(x_j)}.
\tag{3}
$$

这里所有分母是原真实零邻边已经支付的 kappa_j。
s_j、t_j 是查询记号，不是公共尺度。

P1恢复同块点的查询

$$
\rho_b^*=
\frac{[v-3(u-1)]\rho_c+[v+3(u-1)]\rho_d}{2v}.
\tag{4}
$$

本篇的系数基只取 u,v,xc,xd,w 及这些表达式中出现的旧分母，
故(4)是基上的元素；尚未把 xb 的不同查询分别选根。
涉及 xb、xi 的其它实际支撑在后续原扩张中逐项保留，
不以它们的参数 norm 来局部化系数基。

## 3. P1 的普通费用及三个系数

记 alpha=ai、s=1−2alpha=2ab。
以 rho_b* 代入定义

$$
R_1=(0,U_b\rho_b^*,U_c\rho_c,U_d\rho_d),
$$

$$
A_1=\tau R_1,\qquad B_1=\tau[(U-1)R_1].
\tag{5}
$$

令

$$
\Lambda=\frac32a_bU_b^2(U_b-2)
=-\frac{3(2u-3)}{r^3}.
\tag{6}
$$

Lambda是本分量旧单位，付款只用4216的 r、2u−3。
它与实际公共尺度无关。

若暂保真实 rho_b 不替换，两个跨块系数还含实际 Ev 差。
定义

$$
\begin{aligned}
L_E=\frac{3}{2vr^3}\{&
[(2v+3)(u+1-v)-6]\rho_c\\
&-[(3-2v)(u+1+v)-6]\rho_d\}.
\end{aligned}
$$

由完整多项式身份

$$
(u-v)^2(1-u-v)=u+3-3v+(u+1-v)E_v
$$

及其 v→−v 交换，得到完整第一jet

$$
\widehat P_1:=
P_1+\frac{3E_v}{r^2}\tau V_1-E_vL_E
=\Lambda(\rho_b-\rho_b^*).
\tag{7}
$$

这里第一项 Ev 费来自矩偏差，第二项来自实际跨块权系数；
它们的来源不同，均予保留。

所以所有后续把 rho_b 换成 rho_b* 的差，
都带(7)的实际普通乘子。
该步骤没有反 rho_b−rho_c。

定义两个其余向量

$$
R_2^\circ=(0,0,U_cs_c,U_ds_d),\qquad
R_3^\circ=(0,0,U_ct_c,U_dt_d),
$$

$$
L_j^\circ=\frac32
\sum_{\ell=c,d}a_\ell U_\ell(U_\ell-2)(R_j^\circ)_\ell
\quad(j=2,3).
\tag{8}
$$

沿4219的完整原P及其对称极化，置

$$
\mathcal A=12\alpha a_b,\qquad
\mathcal B=-6\alpha(A_1+B_1),
$$

$$
\mathcal C^\circ
=L_2^\circ+\frac12D^2P_U(R_1,R_1).
\tag{9}
$$

因 R2=R2circ+Ub sb eb，原P2的常数项为

$$
\mathcal C=\mathcal C^\circ+\Lambda s_b.
$$

故同点二次和判别式为

$$
\widehat P_2=\mathcal A\rho^2+\mathcal B\rho+\mathcal C,
\qquad
\Delta_\rho=\mathcal B^2-4\mathcal A\mathcal C.
\tag{10}
$$

这里 rho 是选中点 i 的 kappa4/kappa；
每个 Pjhat 都按4219保 3Ev tauVj/r² 和全部raw费用。

## 4. 整临界层的 T30 平方来源

只用旧单位 A，定义

$$
\rho_*=-\frac{\mathcal B}{2\mathcal A},\qquad
\mathcal D=\mathcal A(\rho-\rho_*),\qquad
V_1^*=R_1+2\rho_*e_i.
\tag{11}
$$

4219的字面普通身份为

$$
4\mathcal D^2=\Delta_\rho+4\mathcal A\widehat P_2.
\tag{12}
$$

完整第三jet写为

$$
\widehat P_3=2\mathcal D c_3+T_3(\rho),
$$

$$
T_3(\rho)=L_3+D^2P_U(R_1+2\rho e_i,R_2)
+P(R_1+2\rho e_i).
\tag{13}
$$

定义 T30=T3(rho*)，以及真正有限多项式差商

$$
\mathcal W_3
=2c_3+\frac1{\mathcal A}
\frac{T_3(\rho)-T_3(\rho_*)}{\rho-\rho_*}.
\tag{14}
$$

式中末比号表示多项式差商，不反 rho−rho* 或 D。
于是

$$
\widehat P_3=T_{30}+\mathcal D\mathcal W_3
$$

及

$$
\boxed{
T_{30}^2=
\widehat P_3(\widehat P_3-2\mathcal D\mathcal W_3)
+\mathcal W_3^2\left(\frac{\Delta_\rho}{4}
+\mathcal A\widehat P_2\right).
}
\tag{15}
$$

(15)是未取任何临界商的完整身份。
所以整个 Delta_rho=0 层有 T30² 原来源。

这里没有把 T30²=0 约化为 T30=0。
D²、T30² 及它们同其它源的交厚度均保留。

## 5. T30 对同块点的真实线性查询

将 R2、L3 按同一个 xb 分开：

$$
R_2=R_2^\circ+U_b s_b e_b,\qquad
L_3=L_3^\circ+\Lambda t_b.
$$

定义保留基上的两个标量

$$
\mathcal M=U_bD^2P_U(V_1^*,e_b),
$$

$$
\mathcal N=L_3^\circ
+D^2P_U(V_1^*,R_2^\circ)+P(V_1^*).
\tag{16}
$$

则精确地

$$
\boxed{T_{30}=\Lambda t_b+\mathcal M s_b+\mathcal N.}
\tag{17}
$$

全部 A、B、Ccirc、Lambda、M、N 只依保留基和三个实际查询(3)(4)，
在这里不再依 xb 的未恢复 s_b、t_b。

现在形成三个真实固定K多项式：

$$
F_b(T)=\kappa_4(T)-\rho_b^*\kappa(T),
$$

$$
D_b(T)=
(\mathcal B^2-4\mathcal A\mathcal C^\circ)\kappa(T)
-4\mathcal A\Lambda\kappa_3(T),
$$

$$
H_b(T)=
\Lambda\kappa_2(T)+\mathcal M\kappa_3(T)+\mathcal N\kappa(T).
\tag{18}
$$

其次数分别≤4、≤5、≤5。
在同一真实 xb 上，

$$
F_b(x_b)=\kappa_b(\rho_b-\rho_b^*),
$$

$$
\boxed{
D_b(x_b)=\kappa_b\Delta_\rho,\qquad
H_b(x_b)=\kappa_bT_{30}.
}
\tag{19}
$$

所以在完整临界原理想中，

$$
F_b(x_b),\quad D_b(x_b),\quad H_b(x_b)^2
$$

均有普通来源。
第三项用 kappa_b² 正乘(15)，没有反 Hb 或 Db。

还可完全不用新头恢复

$$
s_b^\circ=
\frac{\mathcal B^2-4\mathcal A\mathcal C^\circ}{4\mathcal A\Lambda},
\qquad
t_b^\circ=-\frac{\mathcal M s_b^\circ+\mathcal N}{\Lambda}.
$$

字面有

$$
s_b-s_b^\circ=-\frac{\Delta_\rho}{4\mathcal A\Lambda},
\qquad
T_{30}=\Lambda(t_b-t_b^\circ)+\mathcal M(s_b-s_b^\circ).
$$

于是

$$
\begin{aligned}
T_{30}^2-\Lambda^2(t_b-t_b^\circ)^2
={}&\mathcal M(s_b-s_b^\circ)\\
&\cdot[2\Lambda(t_b-t_b^\circ)+\mathcal M(s_b-s_b^\circ)].
\end{aligned}
\tag{19a}
$$

整个临界原商因此保 (tb−tb°)²=0，
而不是擅自设 tb=tb°。
它与 D² 通过原P3耦合；两项平方零不能替代那条原关系。

原 rho_b 若独立保留，(19)的差先沿(7)有限回填；
原 K 查询和 kappa 定义的差也按第10节回填。
不能把三个自由多项式任意放到不同根上。

## 6. 三个多项式的内容与未付四次头

将有限多项式的系数补成六维列。
它们分别是

$$
K(e_4-\rho_b^*e_5),\quad
K[-4\mathcal A\Lambda e_3+
(\mathcal B^2-4\mathcal A\mathcal C^\circ)e_5],
$$

$$
K(\Lambda e_2+\mathcal M e_3+\mathcal N e_5).
\tag{20}
$$

因此原 K 逆第4、3、2行分别给普通内容值

$$
1,\qquad -4\mathcal A\Lambda,\qquad \Lambda.
\tag{21}
$$

三值都是已付单位；这不是某个最高系数的付款。

特别

$$
H=[T^4]F_b=K_{44}
\tag{22}
$$

继续未付。
下一节完全使用正乘伪除，H=0 的整个面也在身份范围内。

## 7. 固定四列的全环伴随必要式

依固定顺序取

$$
F_1=D_b,\quad F_2=TD_b,\quad
F_3=T^2D_b,\quad F_4=H_b^2.
\tag{23}
$$

次数分别至多5、6、7、10。
对每一列采用同一七步普通伪除，从 k=10 到4。

初始 P=Fell、Q=0。
每一步令 a=[T^k]P，再用字面更新

$$
P_{\rm new}=HP-aT^{k-4}F_b,\qquad
Q_{\rm new}=HQ+aT^{k-4}.
\tag{24}
$$

这只是有限多项式定义，未执行程序。
在 H=0、某一步 a=0 或头降次时，式(24)仍逐字成立。

最终给出实际普通身份

$$
\boxed{H^7F_\ell=Q_\ell F_b+R_\ell,\qquad \deg R_\ell<4.}
\tag{25}
$$

所有四列先按(23)(24)固定，不搜索某个有利子集。

令 C 为四个 Rell 的升幂系数列矩阵，且

$$
w=\operatorname{adj}(C)e_0,\qquad
\mathscr R=\det C.
$$

由 C adj(C)=det(C)I，得到

$$
\mathscr R=\sum_{\ell=1}^4w_\ell R_\ell.
$$

代入四个(25)，有整个系数环上的恒等式

$$
\boxed{
\begin{aligned}
\mathscr R
={}&H^7(w_1+w_2T+w_3T^2)D_b
+H^7w_4H_b^2\\
&-F_b\sum_{\ell=1}^4w_\ell Q_\ell.
\end{aligned}}
\tag{26}
$$

这里的伴随方向是 adj(C)e0，没有转置混淆。

在同一个实际 xb 代入(26)，再用(19)(15)(7)，
便把 Rscript 普通返回原临界源。
没有 H 的逆、根选择、范数逆或约化。

若需要在未局部化的有理多项式环表述，
对每列(25)取其实际系数分母的正乘共同倍数 Dell，
将 Rell、Qell、H7Fell 同乘 Dell。
对应新行列式只是乘原已付单位 ΠDell，
仍有同样的普通伴随返回。

Dell可固定为所列系数在原表达式树中实际分母的乘积；
不要求因式分解、最小公分母或未知参数逆。
全部分母只来自(1)–(16)和已付 kappa_c、kappa_d、A。
H不在分母表里。

## 8. 非零性的完整纸算模7见证

以下仅证明 Rscript 不是保留基上的零元素。
不是原 P/H/mean 的解，也不把一次特化当作全图排除。

### 8.1 同一个实际固定 K 和真实变帧

使用父稿原 K：

$$
K=
\begin{pmatrix}
0&0&0&0&5&-1\\
0&0&0&-32&5&-1\\
0&0&54&-4&5&0\\
0&-32&-4&-8&0&0\\
5&5&5&0&0&0\\
-1&-1&0&0&0&0
\end{pmatrix},
\qquad \det K=-25600.
\tag{27}
$$

取实际原标记 w=3，使用

$$
M_3=\begin{pmatrix}3&-1\\1&0\end{pmatrix},
\qquad S=\operatorname{Sym}^5(M_3).
$$

约定 S v(T)=T5 v(3−1/T)。
右端清去五次齐次分母后是多项式，T=0 仍在完整覆盖中。
模7其六列依次为

$$
-e_5,\quad e_4+e_5,\quad
6e_3+2e_4+e_5,
$$

$$
e_2+2e_3+5e_4+4e_5,\quad
6e_1+e_2+e_3+4e_4+e_5,\quad
(1,3,2,6,4,5)^t.
\tag{28}
$$

逐列矩乘给

$$
K'=S^tKS=
\begin{pmatrix}
0&0&0&0&6&4\\
0&0&0&5&1&5\\
0&0&6&2&2&5\\
0&5&2&0&2&4\\
6&1&2&2&6&0\\
4&5&5&4&0&0
\end{pmatrix}
\quad\bmod7.
\tag{29}
$$

这是实际 K 的同时变帧，不是自由配对矩阵。
M3行列式1，K及S在7处均可逆。

由(29)直接读取

$$
\kappa=4+5T+5T^2+4T^3,
$$

$$
\kappa_4=6+T+2T^2+2T^3+6T^4,
$$

$$
\kappa_3=5T+2T^2+2T^4+4T^5,
\quad
\kappa_2=6T^2+2T^3+2T^4+5T^5.
\tag{30}
$$

### 8.2 权、三个真实点及原 P2 的完整临界值

取

$$
u=1,\quad v=3,\quad
(x_b,x_c,x_d)=(1,0,3)\quad\bmod7.
$$

于是 Ev=0、r=1，并有

$$
(a_i,a_b,a_c,a_d)=(5,6,3,1),\qquad
U=(2,5,3,1).
\tag{31}
$$

两个半权均为4=1/2。
四权、u、v、r、2u−3、2u+3都非零。

实际查询表为

| 点 | kappa | rho=kappa4/kappa | s=kappa3/kappa | t=kappa2/kappa |
|---|---:|---:|---:|---:|
| b=1 | 4 | 6 | 5 | 2 |
| c=0 | 4 | 5 | 0 | 0 |
| d=3 | 4 | 0 | 3 | 2 |

三个点差均非零。
实际 Kbc、Kbd、Kcd 分别为3、1、2，亦非零。
(4)给 rho_b*=6，与表中的同一点值一致。

由(5)(6)(9)算得

$$
A_1=1,\quad B_1=5,\quad
\mathcal A=3,\quad\mathcal B=2,\quad
\Lambda=3,\quad \mathcal C^\circ=4.
$$

所以

$$
\Delta_\rho=5-s_b,\qquad
\widehat P_2=3\rho^2+2\rho+5
$$

在 b=1 时满足

$$
\Delta_\rho=0,\qquad \rho_*=2.
\tag{32}
$$

此二次的重根厚度仍用 D²=0保留；没有在证明中选其约化根。

为了核 T30 的实际来源，在此点

$$
V_1^*=(4,2,1,0),\quad
R_2=(0,4,0,3),\quad
\tau V_1^*=0.
$$

完整原三次和二阶极化给

$$
P(V_1^*)=0,\quad D^2P_U(V_1^*,R_2)=0,\quad L_3=3.
$$

所以

$$
T_{30}=3,\qquad \mathcal M=3,\quad\mathcal N=3.
\tag{33}
$$

这也可从
L3circ=4、D²P(V1*,R2circ)=6、
UbD²P(V1*,eb)=3 逐项复原。

### 8.3 四列、平方余式和非零行列式

将(30)–(33)代入(18)，得到

$$
F_b=6f,\qquad f=T^4+T^3+T+4,
$$

$$
D_b=5\kappa-\kappa_3,\qquad
H_b=3(\kappa_2+\kappa_3+\kappa).
\tag{34}
$$

在整个四维代数 F7[T]/(f) 中，

$$
D_b=4T^3+6T^2+6T+5,\qquad
H_b=5T^3+5T^2+2.
$$

不用选 f 的任何根，按

$$
T^4=6T^3+6T+3,\qquad
T^5=T^3+6T^2+4T+4,
$$

$$
T^6=5T^3+4T^2+3T+3
$$

逐项乘回，四列的升幂余向量为

$$
\begin{aligned}
D_b&:(5,6,6,4),\\
TD_b&:(5,1,6,2),\\
T^2D_b&:(6,3,1,4),\\
H_b^2&:(4,5,0,2).
\end{aligned}
\tag{35}
$$

因此相应矩阵为

$$
M=
\begin{pmatrix}
5&5&6&4\\
6&1&3&5\\
6&6&1&0\\
4&2&4&2
\end{pmatrix},
\qquad \det M=4\quad\bmod7.
\tag{36}
$$

例如用第一主元5消去第一列后，余三阶矩阵为

$$
\begin{pmatrix}2&0&3\\0&5&5\\5&2&3\end{pmatrix},
$$

其行列式5，故 detM=5·5=4。

原七步伪除中的 H=6、H7=6。
所以实际 C=6M，并且

$$
\boxed{\mathscr R=\det C=6^4\det M=4\ne0\bmod7.}
\tag{37}
$$

所有出现在本必要式系数中的真实分母在此点均非零。
这是纸算的全四维表与固定伴随，不是运行一个特化程序或进行模数搜索。

### 8.4 从模7到完整有理保留基

在7处清上述实际旧分母。
Ev关于v首一，所以在

$$
\mathbb Z_{(7)}[u,v,x_c,x_d,w]/(E_v)
$$

中可用唯一的 v 次数≤1余式作系数检验。
若 char0 的 Rscript 在该保留基上字面为零，
其普通清分母余式也在7处为零，不能在(31)给出(37)。

因此 Rscript 是原有理保留基上的非零必要元素。
它可能含未付头H或其它因子；本篇没有分解、剥除或付款它们。
该非零证明不表示它与所有既有Jpos/Nw/mean源独立。

## 9. 保整个 D² 层并接回全部原 Nw/mean

上述必要式不代替原三条高jet。
完整临界呈示仍保：

$$
E_v=0,\quad F_b(x_b)=0,\quad D_b(x_b)=0,
$$

$$
\rho=\rho_*+\mathcal D/\mathcal A,\qquad
\mathcal D^2=0,
$$

$$
2\mathcal Dc_3+T_3(\rho)=0,\quad
2\mathcal Dc_2+T_4(c_3)=0,\quad
2\mathcal Dc_1+T_5(c_3,c_2)=0.
\tag{38}
$$

T4、T5全部取4219的同一真实式，不删其中的 Dnil 费用。

定义选中双列

$$
W(X)=K^{-1}(X,c_1,c_2,c_3,\rho,1)^t.
$$

继续保四条真实曲线
W0Wj−W1Wj−1=0、W0实际旧单位，
以及由同一个 W、三个真实点和实际幅度构造的 Gflat。

4219的三mean组合在未恢复 c1/c2/c3 时仍字面成立。
若 gj=Uj/kappa_j、alpha=ai、s=2ab，固定k=b，则

$$
\boxed{
Q_X=
\frac{E_k(G^\flat)}{4\alpha s g_k^2}
-\sum_{j\ne i}\frac{a_jE_j(G^\flat)}
{2\alpha s^2g_kg_j}
=X^2+\mathfrak aX+\mathfrak b.
}
\tag{39}
$$

这没有 D 的逆。
初始可先保整个 D²首一二次，再添 X 的首一二次；
c1/c2/c3和未恢复 xb仍属于保留底基。
不能因此把整个原临界物理商误称自由四元或已有限。

原Nw仍为同一个X的一次行

$$
N_{G^\flat}(U)=\ell_0+\ell_1X,
$$

$$
\ell_1=
\alpha\sum_{j\ne i}a_jg_jU_j^2
-\frac{2\alpha\mu E_v}{r^2},\qquad
\mu=\sum_{j\ne i}a_jg_j.
\tag{40}
$$

其无头逆相容继续保为

$$
\ell_0^2-\mathfrak a\ell_0\ell_1+\mathfrak b\ell_1^2
=(\ell_0+\ell_1X)[\ell_0-\ell_1(X+\mathfrak a)]
+\ell_1^2Q_X.
\tag{41}
$$

同时保其余完整P/H/四mean与真实公共三次尺度，
逐条只在同一 D²、QX 环内取余。
实际 A+XB 源不拆成两个零系数，ell1不预付。

因此(26)新增的是一个由原P3推出的非零保留基必要式；
(38)–(41)及完整原系统仍同时存在。

## 10. 未取商回填和反向范围

### 10.1 原 Ui/m、半权与 Ev

本篇的恢复(1)先沿4216的 fi、qt、独立t差及半权差运输。
每次替换同时改变 tau、D、d、F、P、N 和 mean。
原 m 与公共幅度不独立换成新的均值。

4219的完整公式

$$
\tau U=1,\quad
\tau U^2=2+2E_v/r^2,\quad
DP_U(V)=\frac32\tau[U(U-2)V]-3E_v\tau V/r^2
$$

给(10)(13)及(7)的矩偏差 Ev 项；
(7)的额外 −Ev LE 是同节明确给出的跨块权系数差。
不先取矩商再称原字面式。

### 10.2 rho_b、rho及三个 K 多项式

所有依 rho_b 的多项式沿固定差商先返回(7)。
例如

$$
F(\rho_b)-F(\rho_b^*)
=(\rho_b-\rho_b^*)\sum_{j\ge1}F_j
\sum_{k=0}^{j-1}\rho_b^{j-1-k}(\rho_b^*)^k.
\tag{42}
$$

所以 A/B/C、Delta、rho*、T3及(18)使用恢复值的差
都有同一个原P1标签，不产生新条件。

若 K、点、kappa各自保独立定义坐标，则(19)右侧另保其实际差；
多项式乘积用逐因子差，平方项完整保留。
把Hb²返回(15)时，Hb−kappa_bT30的平方差是

$$
H_b^2-(\kappa_bT_{30})^2
=(H_b-\kappa_bT_{30})(H_b+\kappa_bT_{30}),
\tag{43}
$$

不是只保一阶误差。

每次除A或Lambda均用已付原实际表达式；
它们的恢复像付款同时带(42)和原权定义差。
H、Db、Hb及任何参数norm从未作分母。

### 10.3 伴随回返和实际分母

(24)每一步都是未取商多项式身份；
(26)用实际 Qell、Rell、adjC，
而不是仅用某个域上的秩结论。

代入同一 xb 后，
先将Fb返(7)，Db返原Delta与定义差，
Hb²返(15)，再返Pjhat的Ev与raw P16系数。
这给 Rscript 的完整普通来源链。

所有有理替换按

$$
\frac A d-\frac{A^*}{d^*}
=\frac{d^*(A-A^*)-A^*(d-d^*)}{dd^*}
\tag{44}
$$

清实际分母。
没有把商中的规范分母代表当原实际单位。

### 10.4 真自项、全 H 和四 mean

选中双列的自项残差仍是

$$
\epsilon_{\rm self}=4K(W,W).
$$

四条曲线通过4219的递推给其完整线性加平方误差。
Gnatural=Gflat+epsilon_self ei eiᵀ 后，
所有 mean 继续使用父稿的全二次 Gram 差；
原N使用其对G一次及对q二次的完整极化差。

原R、gamma_i、gamma_w、m的定义费用全部按4213/4219返回。
(39)没有免费丢掉epsilon_self，
(40)没有固定D/F后只改变某条边。

反向时，从(38)保的实际定义与四曲线恢复同一四活动列；
再按(39)余式和完整P/H/mean返回原方程。
单独的 Rscript=0 只是必要式，没有反向等价声称。

## 11. 结论与边界

整个 Delta_rho=0 的二重层现在具有三个同点真实 K 查询式，
其中第三式保平方来源。
固定四列、七步正乘伪除和一次4×4伴随，
给保留基 u,v,xc,xd,w 上一个明确非零的普通必要元素。

未付四次头 H、所有降头、D²nil 和实际支撑都保留。
完整Nw一次行、mean首一二次、其余P/H、曲线和公共三次尺度继续同点联立。

本篇未完成原临界面排除或全位置有限化，
也未将这条必要式的非零见证当作原完整系统的解。
没有数学程序或冻结尾续算。

局部交叉核范围：stable已纯手核(35)–(37)的三个余式向量、
4×4行列式及H7倍率；该记录不扩大为其已核本篇前置K或原P来源。
