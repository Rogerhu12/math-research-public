# R150：严格总和二互补分量的真实三高P自由四元、完整三生成呈示与三个高N/P二次相容

性质：完整纯数学后继。
数学程序、导入、AST、试算、FIRST 和执行均为零。

## 1. 同一原图与本篇新增内容

固定严格总和二、唯一2+2四邻原图的一个 Ui=2m 互补分量。
标签 i,b 同块，c,d 同块。
本篇不把这一范围迁到一般四权或 unit311。

沿用以下完整原来源：

- 4226 整b列五P-jet，
  blob bc6af20740ec45f6c14c4e91a0513867e2368406；
- 五条低P/H行，
  blob dfcb0d5f4403f4c5ab958037d991aceb284f83a0；
- 全四Hankel的普通原输入，
  blob c91ca35ca78b8ed813e4d307d8029a907fd1ffb7；
- 曲线自生二次、四次查询及整b列恢复，
  blob 7b69832277389159954bfac91576accd43bd484a。

全四Hankel唯一4231的实际普通1已完整返回。
本篇使用其经实际K和两primitive图运输的共同单位身份，
没有重新运行、扩展或修改该目标。

上一稿给整b列的普通替换，使它不含最高两个i查询 c1、X。
本篇使用这个新事实，重新读取实际原高P与高H：

1. 真P8、P9、P10由一个旧单位二次头形成完整三条二次关系；
2. 其中两条给全底环真正自由4元，第三条给完整3生成模呈示；
3. 其3×3呈示行列式有原三P的伴随普通来源，且在最小保留系数环中非零；
4. P15、P12的两真首一三次仍保作额外来源，P14的导数头不取逆；
5. 三个高H与四个高P作普通组合，得到三个总次数至多2的真实相容；
6. 其中一行与P14给不含c1的至多四次式，
   再用原首一P15留下至多二次的实际余式。

所有剩余曲线、低P/H、四mean、同一实际尺度与旧支撑仍保。
本篇不声称T、RT非零，不声称原图空或所有位置已经有限。

## 2. 尚未取 Ev 商的权与真正b列

记

$$
r=2u-1,\qquad E_v=v^2-(u-1)^2-2,
$$

$$
a_i=\frac{2u+3}{8u},\quad
a_b=\frac{2u-3}{8u},\quad
a_c=\frac{2v+3}{8v},\quad
a_d=\frac{2v-3}{8v}.
\tag{1}
$$

同一归一邻值为

$$
U_i=2,\quad U_b=-2/r,\quad
U_c=2(u-v)/r,\quad U_d=2(u+v)/r.
$$

tau用这些原恢复权定义。
仍有未取Ev商的准确式

$$
\tau U=1,\quad
\tau U^2=2+2E_v/r^2,\quad
\tau U^3=4+6E_v/r^2.
\tag{2}
$$

u、v、r、四权和原真实幅度、点差、kappa，
均只沿同图旧付款使用。

上一稿在整个分量上给

$$
\widetilde Z_b=U_b(A_b-\mathcal C_b B),\qquad B=K_w^{-1}e_0,
$$

$$
Z_b^*-\widetilde Z_b=-\frac{\Xi_b}{\ell_b}B,\qquad
\ell_b=\frac{3(2u-3)}{2r^2},
$$

$$
\Xi_b=2\mathcal D_*c_1
-\ell_b(\overline B_5+U_b\mathcal C_b).
\tag{3}
$$

Ab、Cb和整列Zb-tilde不含c1、X。
这里只除旧ell_b；D*以及它的全部零头和平方nil层都保留。

记新b反向多项式的五个系数为tilde Bj。
B1至B4不变，而

$$
\widetilde B_5-B_5^*=\Xi_b/\ell_b.
\tag{4}
$$

因此原修正前五jet在新列上满足

$$
F_1=\cdots=F_4=0,\qquad F_5=\Xi_b,
$$

$$
F_j=P_j+\frac{3E_v}{r^2}\tau V_j.
\tag{5}
$$

这里Pj始终是同一个实际P多项式的系数。
不能误写新列上的F5也字面为零。
保Xi_b正好保原第五P-jet，且不重复计原P2。

## 3. 两个最高查询与同一点的全部多项式

令

$$
Y=c_1,\qquad
W_i=K_w^{-1}(X,Y,c_2,c_3,\rho,1)^t,\qquad Z_i=2W_i.
\tag{6}
$$

c,d两列仍为原真实列；
b使用(3)的整列，同时保其全部剩余真实曲线式。

反向行写为

$$
\widehat q(z)
=U+V_1z+V_2z^2+V_3z^3+V_4z^4+V_5z^5.
$$

存在与X,Y无关的向量V4-circle、V5-circle，使

$$
V_4=V_4^\circ+2Ye_i,\qquad
V_5=V_5^\circ+2Xe_i,
$$

$$
(V_4^\circ)_i=(V_5^\circ)_i=0.
\tag{7}
$$

V1、V2、V3也不含X,Y。
它们的第i项分别为2rho、2c3、2c2。

定义

$$
q^\circ(z)=U+V_1z+V_2z^2+V_3z^3+V_4^\circ z^4+V_5^\circ z^5.
$$

于是

$$
\boxed{\widehat q=q^\circ+2z^4(Y+Xz)e_i.}
\tag{8}
$$

q-circle的第i分量次数至多3；
其它三个分量保持完整五次。
整q-circle都不含X,Y。

真实marked-infinity配对仍给

$$
k(t)=k_0+k_1t+k_2t^2+k_3t^3,
$$

$$
\widehat k(z)=z^2\bar k(z),\qquad
\bar k(z)=k_3+k_2z+k_1z^2+k_0z^3.
\tag{9}
$$

全部原源采用同一个

$$
\mathcal P(z)=P(\widehat q(z))+\chi z^6\bar k(z)^3,
\qquad
\mathcal H(z)=N_{G^\flat}(\widehat q(z))+\chi z^4\bar k(z)^2,
$$

$$
P_j=[z^j]\mathcal P,\qquad H_j=[z^j]\mathcal H.
\tag{10}
$$

这里chi仍是实际gamma_w6/m3；
没有分别为P、H或高jet选尺度。

## 4. 一个真正已付的三次头

使用完整原三次

$$
P(Q)=\frac12\tau Q^3-\frac32(\tau Q)(\tau Q^2)+(\tau Q)^3.
\tag{11}
$$

令alpha=ai、s=1−2alpha=2ab。
直接有

$$
P(e_i)=\frac{\alpha(1-\alpha)(1-2\alpha)}2,
$$

$$
\mathsf C:=8P(e_i)=4\alpha(1-\alpha)s.
$$

由(1)，

$$
1-\alpha=\frac{3r}{8u},\qquad
\boxed{\mathsf C=\frac{3r\,a_i a_b}{u}.}
\tag{12}
$$

所以C只用原u、r和两实际权付款。
它不含D*、某个查询头、判别式或未知参数范数。

(12)在(1)的明确投影式中尚未取Ev商就准确。
原权若独立，其有限权定义差在第12节回填，
不把投影C直接冒称原未商常数。

令

$$
A(z)=2DP_{q^\circ(z)}(e_i),\qquad
B(z)=2D^2P_{q^\circ(z)}(e_i,e_i).
$$

因DP对基点二次、D2P对基点一次，

$$
\deg_z A\le10,\qquad \deg_z B\le5.
$$

完整三次Taylor身份给

$$
\boxed{
P(\widehat q)
=P(q^\circ)+z^4(Y+Xz)A(z)
+z^8(Y+Xz)^2B(z)
+\mathsf C z^{12}(Y+Xz)^3.
}
\tag{13}
$$

没有把平方项或第三次差截去。
本式是任意交换QQ底环上的多项式身份。

## 5. 四个真实最高P系数的完整式

按原三次Taylor从高次端读取，得到

$$
\boxed{P_{15}=P(V_5)+\chi k_0^3,}
$$

$$
\boxed{P_{14}=DP_{V_5}(V_4)+3\chi k_0^2k_1,}
$$

$$
\boxed{
P_{13}=DP_{V_5}(V_3)
+\frac12D^2P_{V_5}(V_4,V_4)
+3\chi(k_0^2k_2+k_0k_1^2),
}
$$

$$
\boxed{
\begin{aligned}
P_{12}={}&DP_{V_5}(V_2)
+D^2P_{V_5}(V_4,V_3)+P(V_4)\\
&+\chi(3k_0^2k_3+6k_0k_1k_2+k_1^3).
\end{aligned}
}
\tag{14}
$$

特别P15不含Y。
其X三次头与P12的Y三次头都等于C。

P12的其余项对Y次数至多2、对X次数至多2。
这可直接由(14)看出：

- DP(V5)V2对X至多2且不含Y；
- D2P(V5)(V4,V3)对X、Y各至多1；
- P(V4)对Y为三次，完全不含X；
- 真实chi项不含X、Y。

这里的剩余头没有任何付款要求。

## 6. 三个实际二次、全底环自由4元与完整3生成呈示

令mathcal B为不含X,Y的保留系数环：
保u,v、rho,c3,c2、xc,xd、w、实际chi与gamma_w，
以及(1)–(9)中相应的系数定义。
只先反与X,Y无关且已由原图付款的系数分母。
依赖X,Y的原幅度、点差和其它支撑，
在下面的有限环境形成后继续保留其实际局部化及普通付款。
也可先将与X,Y无关的真实b剩余曲线等原关系取商。

先为后文保留两个实际三次的记号：

$$
f(X)=P_{15}/\mathsf C,\qquad
g(X,Y)=P_{12}/\mathsf C.
\tag{15}
$$

它们分别对X、Y首一三次，
但本篇不以较弱的九元塔作为最终查询环境。
下面只用原P8、P9、P10得到更小的完整呈示。

### 6.1 真三条高P的所有系数

写

$$
A(z)=\sum A_jz^j,\qquad B(z)=\sum B_jz^j,
$$

$$
D_j=[z^j]\{P(q^\circ)+\chi z^6\bar k^3\}.
$$

这些Aj、Bj、Dj都与X,Y无关。
这里Bj是(13)的标量Taylor系数，
不与第2节的原b行五jet混同。

由(2)及完整D2P公式，

$$
\mathsf B:=B_0
=2D^2P_U(e_i,e_i)
=6a_i(1-2a_i)
=12a_i a_b.
\tag{16a}
$$

所以B是旧单位，未取Ev商就成立。
它与旧P2的头数值相同；
本篇使用的却是新的真实P8，绝不再计一次旧P2。

按(13)逐项取z8、z9、z10：

$$
\boxed{P_8=\mathsf B Y^2+A_4Y+A_3X+D_8,}
$$

$$
\boxed{P_9=2\mathsf B XY+B_1Y^2+A_5Y+A_4X+D_9,}
$$

$$
\boxed{
P_{10}=\mathsf B X^2+2B_1XY+B_2Y^2+A_6Y+A_5X+D_{10}.
}
\tag{16b}
$$

三次Taylor项从z12开始，故这里没有删任何三次项。
真实chi的全部项已经包含在Dj中。

令

$$
b_1=B_1/\mathsf B,\qquad b_2=B_2/\mathsf B.
$$

它们是明确系数，不是新单位。

定义

$$
\boxed{
F_Y=P_8/\mathsf B,
}
$$

$$
\boxed{
F_X=\{P_{10}-b_1P_9+(b_1^2-b_2)P_8\}/\mathsf B,
}
$$

$$
\boxed{
L=\{P_9-b_1P_8\}/(2\mathsf B).
}
\tag{16c}
$$

由(16b)，

$$
F_X=X^2-\mathfrak a_0-\mathfrak a_1X-\mathfrak a_2Y,
$$

$$
F_Y=Y^2-\mathfrak b_0-\mathfrak b_1X-\mathfrak b_2Y,
$$

$$
L=XY-\mathfrak c_0-\mathfrak c_1X-\mathfrak c_2Y.
\tag{16d}
$$

所有frak系数都在B中，且由(16b)(16c)明确给定。
例如

$$
(\mathfrak b_0,\mathfrak b_1,\mathfrak b_2)
=-(D_8,A_3,A_4)/\mathsf B,
$$

$$
(\mathfrak c_0,\mathfrak c_1,\mathfrak c_2)
=-(D_9-b_1D_8,\ A_4-b_1A_3,\ A_5-b_1A_4)/(2\mathsf B),
$$

$$
\begin{aligned}
(\mathfrak a_0,\mathfrak a_1,\mathfrak a_2)
=-\big(&D_{10}-b_1D_9+(b_1^2-b_2)D_8,\\
&A_5-b_1A_4+(b_1^2-b_2)A_3,\\
&A_6-b_1A_5+(b_1^2-b_2)A_4\big)/\mathsf B.
\end{aligned}
\tag{16e}
$$

不反B1、B2、D*或任何其它未知头。

完整反向式是

$$
P_8=\mathsf B F_Y,\qquad
P_9=2\mathsf B L+b_1P_8,
$$

$$
P_{10}=\mathsf B F_X+b_1P_9-(b_1^2-b_2)P_8.
\tag{16f}
$$

从而

$$
\boxed{(P_8,P_9,P_{10})=(F_X,F_Y,L)}
\tag{16g}
$$

是已付旧单位环中的普通理想相等。

### 6.2 初始全底环真正自由4元

先只取两式

$$
\mathcal A_4=\mathcal B[X,Y]/(F_X,F_Y).
\tag{17a}
$$

按总次数及任一固定单项式序，
FX、FY的首项是X2、Y2，
其它项都只有次数至多1。
两首项首一且互素。

任意单项式可按X2、Y2替换降低总次数。
唯一可能的共同首项歧义是X2Y2。
先替换X2再替换Y2，与反向替换所得都等于

$$
(\mathfrak a_0+\mathfrak a_1X+\mathfrak a_2Y)
(\mathfrak b_0+\mathfrak b_1X+\mathfrak b_2Y)
$$

的同一完整余式。
其高单项式继续按同规则降低次数。
因此逐项归纳保证唯一正规形，
且每步保FX、FY的实际商。

所以A4在任意交换QQ底环B上自由，
固定基为

$$
\boxed{\mathcal E=(1,X,Y,XY).}
\tag{17b}
$$

这不借域、约化、一般位置或未知norm。

完整乘法矩阵按列给像：

$$
M_X=
\begin{pmatrix}
0&\mathfrak a_0&0&\mathfrak a_2\mathfrak b_0\\
1&\mathfrak a_1&0&\mathfrak a_2\mathfrak b_1\\
0&\mathfrak a_2&0&\mathfrak a_0+\mathfrak a_2\mathfrak b_2\\
0&0&1&\mathfrak a_1
\end{pmatrix},
$$

$$
M_Y=
\begin{pmatrix}
0&0&\mathfrak b_0&\mathfrak b_1\mathfrak a_0\\
0&0&\mathfrak b_1&\mathfrak b_0+\mathfrak b_1\mathfrak a_1\\
1&0&\mathfrak b_2&\mathfrak b_1\mathfrak a_2\\
0&1&0&\mathfrak b_2
\end{pmatrix}.
\tag{17c}
$$

例如X2Y=a0Y+a1XY+a2Y2，给MX最后一列；
XY2同理给MY最后一列。
它们在原系数环字面满足相应两平方关系并彼此交换。
也可用这两个矩阵直接构造(17b)的反向独立性：
从基向量1作用1、MX、MY、MXMY依次得到四个标准基向量。

### 6.3 第三真实P给完整3生成模，不能误称自由3元

在A4中，L的完整理想由四列

$$
\ell,\ M_X\ell,\ M_Y\ell,\ M_XM_Y\ell,\qquad
\ell=(-\mathfrak c_0,-\mathfrak c_1,-\mathfrak c_2,1)^t
\tag{17d}
$$

生成。
因为A4的所有理想乘子都是四基的B线性组合，
没有漏掉任何原L的乘法列。

定义明确B线性满射

$$
\pi(v_0,v_1,v_2,v_3)^t
=(v_0+\mathfrak c_0v_3,\ v_1+\mathfrak c_1v_3,\
v_2+\mathfrak c_2v_3)^t.
$$

ker pi就是B ell。
这一步只用ell最后系数为字面1，
并没有付款其它单子式。

令

$$
\boxed{
\mathscr C=
[\pi(M_X\ell),\ \pi(M_Y\ell),\ \pi(M_XM_Y\ell)].
}
\tag{17e}
$$

它是完整、固定的3×3矩阵，全部条目由(16e)(17c)明确给出。
于是有精确B模同构

$$
\boxed{
\mathcal B[X,Y]/(P_8,P_9,P_{10})
\simeq\mathcal B^3/\operatorname{im}\mathscr C.
}
\tag{17f}
$$

右边的三个生成元依次对应1、X、Y。
没有将它们宣称为自由基。

例如前两列可直接展开为

$$
\begin{pmatrix}
\mathfrak a_2\mathfrak b_0-\mathfrak c_1\mathfrak a_0
+\mathfrak c_0(\mathfrak a_1-\mathfrak c_2)\\
\mathfrak a_2\mathfrak b_1-\mathfrak c_0-\mathfrak c_1\mathfrak c_2\\
\mathfrak a_0+\mathfrak a_2\mathfrak b_2-\mathfrak c_1\mathfrak a_2
+\mathfrak c_2\mathfrak a_1-\mathfrak c_2^2
\end{pmatrix},
$$

$$
\begin{pmatrix}
\mathfrak b_1\mathfrak a_0-\mathfrak c_2\mathfrak b_0
+\mathfrak c_0(\mathfrak b_2-\mathfrak c_1)\\
\mathfrak b_0+\mathfrak b_1\mathfrak a_1-\mathfrak c_2\mathfrak b_1
+\mathfrak c_1\mathfrak b_2-\mathfrak c_1^2\\
\mathfrak b_1\mathfrak a_2-\mathfrak c_0-\mathfrak c_1\mathfrak c_2
\end{pmatrix}.
\tag{17g}
$$

第三列严格按(17e)形成，所有实际乘法都已由(17c)指定。
不用抽选一个可能不成立的三维自由商。

### 6.4 3×3行列式的完整普通原来源

令

$$
\Omega_P=\det\mathscr C,\qquad
w=\operatorname{adj}(\mathscr C)(1,0,0)^t.
$$

对j=X、Y、XY，
令vj分别为(17d)后三列，
tj为vj的第4坐标。
因pi(vj)=vj−tj ell的前三坐标，

$$
\pi(v_j)\longleftrightarrow (j-t_j)L
\pmod{(F_X,F_Y)}.
$$

所以伴随身份准确给

$$
\boxed{
\Omega_P-\sum_{j=X,Y,XY}w_j(j-t_j)L
\in(F_X,F_Y).
}
\tag{17h}
$$

成员乘子由(17c)的同一有限首一短除给出。
再用(16c)(16f)，得到

$$
\boxed{\Omega_P\in(P_8,P_9,P_{10})}
\tag{17i}
$$

的完整普通证书，分母只含旧B的正幂。

本篇不展开整个行列式；
第6.6–6.7节证明它在尚未取其它原关系商的最小系数环中非零。
OmegaP可能因其它原关系退化，整矩阵C始终保留。
不能用这一裸系数环非零代替全部同点相容。

### 6.5 精确有限范围

(17f)说明完整三P商在B上由1、X、Y三个元生成，
而不是自由3元。
它在任何B上都是有限模；
其它原关系商仍保，所有未知头零和nil厚度都在呈示中。

依赖X,Y的原支撑局部化不能在任意正维B上被冒称有限模。
若B是Artin环，则上述代数为Artin有限代数；
局部化只取相应直和分量，长度不增。
因此所有剩余原关系与原支持后的实际查询商满足

$$
\boxed{\operatorname{length}\le3\operatorname{length}(\mathcal B).}
\tag{17j}
$$

这里只计X、Y两个最高查询。
仍保的rho、c3、c2、xc、xd、w、权及实际公共尺度
没有被计入这个界。
没有据此宣布整个位置空间有限或原图为空。

### 6.6 OmegaP的真实非零最高层及准确范围

**以下非零性只属于尚未取其余真实曲线、mean和位置关系商的
最小保留系数环。**
这些额外原关系可能使OmegaP的类为零。
本节不把非零多项式当成相对那些关系的独立条件，
也不从它推出原图空。

全部q-circle不含chi：
原前五P-jet中的尺度项从z6开始，
所以B1*至B4*、Ab、Cb和b整列都不含chi。
因此(16b)中Aj、Bj不含chi，只有Dj对chi仿射。

记真正的三个尺度系数

$$
d_8=[z^2]\bar k^3
=3k_3^2k_1+3k_3k_2^2,
$$

$$
d_9=[z^3]\bar k^3
=k_2^3+6k_3k_2k_1+3k_3^2k_0,
$$

$$
d_{10}=[z^4]\bar k^3
=3k_3k_1^2+6k_3k_2k_0+3k_2^2k_1.
\tag{17k}
$$

令

$$
a_\chi=[\chi]\mathfrak a_0
=-\{d_{10}-b_1d_9+(b_1^2-b_2)d_8\}/\mathsf B,
$$

$$
b_\chi=[\chi]\mathfrak b_0=-d_8/\mathsf B,\qquad
c_\chi=[\chi]\mathfrak c_0=-(d_9-b_1d_8)/(2\mathsf B).
\tag{17l}
$$

其余六个frak线性系数均不含chi。

由(17c)–(17g)，C的前两列对chi至多一次；
第三列的后两项也至多一次，
唯其第一项可二次，二次头是
a_chi b_chi−c_chi2。
前两列后两项的chi头组成

$$
\begin{pmatrix}
-c_\chi&b_\chi\\
a_\chi&-c_\chi
\end{pmatrix}.
$$

所以其完整行列式次数至多4，且准确地

$$
\boxed{
[\chi^4]\Omega_P
=-(c_\chi^2-a_\chi b_\chi)^2.
}
\tag{17m}
$$

负号也可用全四列乘L矩阵核对：
对(17d)施pi的三个行操作后，
第一列只有最后一项1。
沿它展开的符号为(−1)5=−1，
所以det乘L矩阵=−det C；
其最高尺度层是
(X2−a_chi chi,Y2−b_chi chi,XY−c_chi chi)
的完整乘法行列式，给同一个符号。

将(17l)代入，令

$$
\mathcal J=
d_9^2+2b_1d_8d_9+(4b_2-3b_1^2)d_8^2-4d_8d_{10}.
$$

则

$$
c_\chi^2-a_\chi b_\chi=\frac{\mathcal J}{4\mathsf B^2},
$$

$$
\boxed{
[\chi^4]\Omega_P=-\frac{\mathcal J^2}{16\mathsf B^4}.
}
\tag{17n}
$$

这里J并未付款。
尤其尺度最高头零对应整J2=0厚层，
不能把它换成J=0。

还可精确读出这一最高层中的c3次数。
对任意向量Q，

$$
D^2P_Q(e_i,e_i)=3a_i(1-2a_i)(Q_i-\tau Q).
$$

因此

$$
b_1=(V_1)_i-\tau V_1,
$$

$$
b_2=(V_2)_i-\tau V_2
=2(1-a_i)c_3-\sum_{j\ne i}a_j(V_2)_j.
\tag{17o}
$$

原阶梯证明保证rest V2不含c3：
b的第二系数只依rho，c,d列仍为保留的真实点。
b1也不含c3。
所以J对c3的头准确是8(1−ai)d8²，进而

$$
\boxed{
[\chi^4c_3^2]\Omega_P
=-\frac{4(1-a_i)^2d_8^4}{\mathsf B^4}.
}
\tag{17p}
$$

这里的系数记号是先取chi4层、再取c3²。
该层对c3次数恰为2，只要d8非零；
没有把OmegaP其它chi层的c3次数也限为2。

### 6.7 固定K给d8非零的全多项式证据

只为证明上一系数非零，取原固定K的有限marked图

$$
M_0(w)=\begin{pmatrix}w&-1\\1&0\end{pmatrix},
\qquad K_w=(\operatorname{Sym}^5M_0(w))^t
K_0\operatorname{Sym}^5M_0(w).
$$

这与原两primitive覆盖中的有限图一致。
固定K0的精确分解为

$$
K_0(v(s),v(t))=(t-s)^2Q(s,t),
$$

$$
\begin{aligned}
Q(s,t)={}&5(s^2+t^2)-22st-(s^3+t^3)
+3st(s+t)\\
&-st(s^2+t^2)+3s^2t^2.
\end{aligned}
\tag{17q}
$$

由同一个真实Sym5，

$$
k_w(t)=t^5K_0(v(w),v(w-1/t))
=t^3Q(w,w-1/t).
$$

因此直接展开该三次，而非使用数值试算，得到

$$
\boxed{
(k_0,k_1,k_2,k_3)
=(w+1,\ 5,\ -2w^3-6w^2+12w,\ w^4+4w^3-12w^2).
}
\tag{17r}
$$

具体地，四项依次来自
−Q_ttt/6、Q_tt/2、−Q_t、Q在t=w的值。
这也固定了全部符号。

故

$$
d_8=3k_3(5k_3+k_2^2)
$$

是degree10、最高项12w10的固定非零多项式。
没有倒它，没有挑一个w根，
也没有删除w=0、无穷远或其它d8零层。

(12)给1−ai=3r/(8u)是旧单位；
B=12ai ab也是旧单位。
所以(17p)在最小保留系数环中非零，
从而OmegaP确为非零的普通必要多项式。

即使先保Ev=0，这个非零判断仍成立：
置t=v−(u−1)，则t[v+(u−1)]=2，
权底环是相应Laurent一参数整环。
再添rho、c3、c2、xc、xd、w、chi、gamma_w，
并只局部化本篇实际系数所需的非零旧分母，
保持上述最高系数非零。
这些系数分母可选不含chi、c3：
五jet只用旧ell_b幂，Cb只用固定K/Hankel乘子和Ub，
c,d的真实kappa分母只依它们的原位置及w。

这里不先取b剩余曲线、其它原P/H或mean的商，
也不提前局部化一个尚未验证非零的恢复支撑像。
它们始终在完整系统中另保。
只有最小系数环里的非零多项式这一结论被证明。

另一primitive图仍使用同样(13)–(17i)的实际K和全部原误差。
非零见证只需一个实际图上的上述全多项式身份，
但完整原必要式和源运输覆盖两个图。
本篇没有把有限图的某个最高头当作无穷远单位。

OmegaP可在某些位置层降次，或在额外原关系商中消失。
J2=0、d8=0及全部零头厚度仍由原free4、
C呈示与其余原方程完整保留。
必要时只能以这些完整原来源正乘，
不能以泛域的非零替代ordinary付款。

## 7. P14的真实导数头及其零层

置

$$
F(X)=P_{15},\qquad
B_{14}(X)=DP_{V_5}(V_4^\circ)+3\chi k_0^2k_1.
$$

由于V5=V5-circle+2Xei，

$$
F'(X)=2DP_{V_5}(e_i).
$$

于是(14)准确成为

$$
\boxed{P_{14}=F'(X)Y+B_{14}(X).}
\tag{18}
$$

F'只是原P14中Y的实际系数。
本篇没有把对原方程求导所得F'=0添加为源。

F'的X二次头为3C，是旧单位；
但F'(X)这个环元素尚未付款。
所以不能直接用(18)全局恢复Y。

整个F'=0、F'2=0、判别式零层和任意其它nil厚度
都在(16)(18)中保留。
没有只取三次的简单根或选择一个根代整商。

## 8. 两个真实star方向与原N

以四个真实恢复列的非对角K边构造零对角Gflat。
由(6)及b列不含X,Y，字面有

$$
G^\flat=G^\circ+2XH_0+2YH_1,
$$

$$
H_\nu=e_i(g^{(\nu)})^t+g^{(\nu)}e_i^t,\qquad
g_i^{(\nu)}=0,
$$

$$
g_j^{(0)}=(Z_j)_0,\qquad
g_j^{(1)}=(Z_j)_1\quad(j\ne i).
\tag{19}
$$

G-circle、两个H和全部gj均不含X,Y。
这是同一个实际K查询，不是另加一个自由Gram。

定义

$$
\mu_\nu=\sum_{j\ne i}a_jg_j^{(\nu)}.
$$

mu0、mu1都没有付款。

原N为

$$
\begin{aligned}
N_G(Q)={}&\frac12\tau(d_GQ^2)-\frac{F_G}{2}\tau Q^2
-(\tau Q)\tau(d_GQ)\\
&+F_G(\tau Q)^2+\frac14\tau(QD_GQ),
\end{aligned}
$$

$$
d_G=Ga,\quad D_G=G\operatorname{diag}(a),\quad F_G=\tau d_G/2.
\tag{20}
$$

它对G一次，对Q二次。
记未除2的交叉项

$$
B_{N,G}(A,B)=N_G(A+B)-N_G(A)-N_G(B).
\tag{21}
$$

对任意一个(19)的star，d_i=mu、dj=alpha gj、F=alpha mu。
直接代Q=ei入(20)，得

$$
N_H(e_i)
=\mu\left(\frac\alpha2-\frac{3\alpha^2}2+\alpha^3\right)
=\mu P(e_i).
\tag{22}
$$

(22)不需任何mean，也不需取Ev商。
尤其没有漏掉N的最后D交项；
在该特定ei取值它恰为零。

## 9. 全部三个高H及三个真实二次相容

同一个(10)的三个最高H系数为

$$
H_{10}=N_{G^\flat}(V_5)+\chi k_0^2,
$$

$$
H_9=B_{N,G^\flat}(V_5,V_4)+2\chi k_0k_1,
$$

$$
H_8=N_{G^\flat}(V_4)+B_{N,G^\flat}(V_5,V_3)
+\chi(k_1^2+2k_0k_2).
\tag{23}
$$

所有尺度均与(14)相同。

只为显示总次数，取X,Y的三次齐次部分。
由(7)(19)(22)，依次为

$$
(H_{10})_3=\mathsf C(\mu_0X^3+\mu_1YX^2),
$$

$$
(H_9)_3=2\mathsf C(\mu_0YX^2+\mu_1Y^2X),
$$

$$
(H_8)_3=\mathsf C(\mu_0Y^2X+\mu_1Y^3).
\tag{24}
$$

这三式只计算最高层；
实际新来源继续用完整(14)(23)，不丢低项或chi项。

定义

$$
\boxed{
Q_{10}=H_{10}-\mu_0P_{15}-\frac{\mu_1}{3}P_{14},
}
$$

$$
\boxed{
Q_9=H_9-\frac{2\mu_0}{3}P_{14}
-\frac{2\mu_1}{3}P_{13},
}
$$

$$
\boxed{
Q_8=H_8-\frac{\mu_0}{3}P_{13}-\mu_1P_{12}.
}
\tag{25}
$$

(14)的三次部分为
C乘X3、3YX2、3Y2X、Y3。
逐项与(24)相消，故

$$
\boxed{\deg_{X,Y}Q_{10},\deg_{X,Y}Q_9,\deg_{X,Y}Q_8\le2.}
\tag{26}
$$

(25)是原系数的普通线性组合。
它没有拆一条二次环境行的系数，
也没有把任何原导数单独当零源。

反向同样明确：

$$
H_{10}=Q_{10}+\mu_0P_{15}+\mu_1P_{14}/3,
$$

$$
H_9=Q_9+2\mu_0P_{14}/3+2\mu_1P_{13}/3,
$$

$$
H_8=Q_8+\mu_0P_{13}/3+\mu_1P_{12}.
\tag{27}
$$

所以保四个P12至P15时，
三H与三Q在同点的普通理想完全相等，
对任意nil底环成立。

## 10. 第一二次行的更低结构与不倒头的消去

Q10还对Y至多一次。
由(18)(19)(23)，准确写为

$$
Q_{10}=A_{10}(X)+Y E_{10}(X),
$$

$$
E_{10}(X)
=2N_{H_1}(V_5)-\frac{\mu_1}{3}F'(X),
$$

$$
\begin{aligned}
A_{10}(X)={}&N_{G^\circ}(V_5)+2X N_{H_0}(V_5)+\chi k_0^2\\
&-\mu_0F(X)-\frac{\mu_1}{3}B_{14}(X).
\end{aligned}
\tag{28}
$$

由(22)，E10的X二次头字面相消；
A10的X三次头也字面相消。
因此

$$
\deg_X E_{10}\le1,\qquad \deg_X A_{10}\le2.
\tag{29}
$$

这里没有把E10或其某个系数付为单位。

两条真实线性行(18)(28)给

$$
\boxed{
T(X):=E_{10}B_{14}-F'A_{10}
=E_{10}P_{14}-F'Q_{10}.
}
\tag{30}
$$

所有Y项字面消去；deg T≤4。
这是一条真实普通来源，不要求任一头可逆。

在已付首一f=F/C中作完整短除

$$
T=q_T f+R_T,\qquad \deg_XR_T\le2.
$$

于是

$$
\boxed{
R_T=E_{10}P_{14}-F'Q_{10}-(q_T/\mathsf C)P_{15}.
}
\tag{31}
$$

(31)只除旧C。
整个F'和E10共同零厚层仍由原完整P14、Q10保留；
R_T不能替代这两条行。

本篇没有主张T或RT非零，也没有为它们另行运行。
它们的作用是给同一有限环境的明确原低次输入。

## 11. 全部剩余来源在同一个自由4元及3生成呈示中

整个相容系统保：

- Xi_b及原Ev、半权、参数、实际尺度定义；
- 全部i与b真实曲线关系及旧支持；
- P6至P15；
- H0至H10；
- 四个真实mean。

P1至P4和P5已按(5)准确恢复。
原曲线的唯一X恢复仍同时保留，
不能先在裸B上删去其剩余Ri-star。

用(16c)的两平方首一来源作规范余式，
并保(17e)的完整第三P呈示；
再用(25)(27)替换H8至H10，
与原完整系统普通双向相等。

每次X2、Y2首一替换都记录完整商。
所以对任一原来源J有有限普通式

$$
J-\operatorname{NF}_4(J)=A_JF_X+B_JF_Y.
\tag{32}
$$

用(16c)(16f)，即可直接返回原P8、P9、P10标签。
原P12、P15继续作为完整额外来源，不再用于定义初始环境。
不借泛域判零、选根、取根式或一个norm逆。

对每个余下真实来源J，先在A4里形成完整四基余式，
再用pi给其三个坐标。
保C原三列，并给每个J加入

$$
\pi(\operatorname{NF}_4J),\quad
\pi(\operatorname{NF}_4(XJ)),\quad
\pi(\operatorname{NF}_4(YJ)).
\tag{32a}
$$

这是全部理想乘法列：
在L商里，XY=c0+c1X+c2Y，
所以第四列XYJ由这三列和原L理想普通返回。
因(17f)已经保C，不能漏掉投影前的L费用。

若有m条余源，得到固定3×(3+3m)完整模呈示。
这不等于要求一个实际余式的三个系数分别为零。
也不假设裸三维空间上的两个乘法矩阵先行交换；
它们只在保C的真实商中表示实际乘法。
本篇没有执行该矩阵，也没有声称它满秩。

原mean首一二次、曲线自生二次、
五个低P/H一次行和(31)
都是同一个实际商内的原后果。
不能把它们当不同点上可独立选择的解。

## 12. 全部未取商原费用

### 12.1 原P5和b列替换

(3)(4)给完整原列差，而不是只给集合上的恢复。
反向多项式之差为

$$
\widehat q_{\rm old}-\widehat q_{\rm new}
=-\frac{\Xi_b}{\ell_b}z^5e_b
$$

加原K、Ub、幅度及其余五jet的定义差。

对P使用完整三次差

$$
P(Q+\Delta)-P(Q)
=DP_Q(\Delta)+\frac12D^2P_Q(\Delta,\Delta)+P(\Delta).
\tag{33}
$$

所以替换后的每个高P均有原高P、Xi_b、
五低恢复与定义差的有限普通乘子。
即使Xi_b为nil，后两项也不能删除。

### 12.2 同K的两star与两个真实自项

对独立原K、查询和列，使用

$$
K_w(Z_{\rm phys}-Z_{\rm rec})
=\epsilon_z-\epsilon_KZ_{\rm phys}.
\tag{34}
$$

据此运输实际K逆与两primitive帧。
非对角边替换保全部二次差

$$
K(Z_j+\Delta_j,Z_l+\Delta_l)-K(Z_j,Z_l)
=K(\Delta_j,Z_l)+K(Z_j,\Delta_l)+K(\Delta_j,\Delta_l).
\tag{35}
$$

natural与flat的区别仍是两个真实自项：

$$
G^\natural-G^\flat
=4K(W_i,W_i)e_ie_i^t
+K(\widetilde Z_b,\widetilde Z_b)e_be_b^t.
\tag{36}
$$

i的因子4不能迁到b。
每个自项由其完整RNC恢复的线性加平方差返回原曲线。
两个自项同时放进完整DeltaG，不漏交叉平方项。

### 12.3 N与全部mean同时随动

由(20)(21)，对任意实际DeltaQ、DeltaG，

$$
N_{G+\Delta G}(Q+\Delta Q)-N_G(Q)
=B_{N,G}(Q,\Delta Q)+N_G(\Delta Q)
+N_{\Delta G}(Q+\Delta Q).
\tag{37}
$$

BN始终是(21)的未除2交叉项。
这给(23)(25)全部原H误差，包括自项和b替换。

四个mean的原式为

$$
E_j(G)=\sum_l a_lG_{jl}^2
-2(D_Gd_G)_j-2(d_G)_j^2+4F_G(d_G)_j.
$$

令Deltad=DeltaG a、DeltaD=DeltaGdiag(a)、
DeltaF=tauDeltad/2。
完整差是

$$
\begin{aligned}
\Delta E_j={}&
\sum_l a_l[2G_{jl}\Delta G_{jl}+(\Delta G_{jl})^2]\\
&-2(D_G\Delta d+\Delta Dd_G+\Delta D\Delta d)_j\\
&-4d_j\Delta d_j-2(\Delta d_j)^2\\
&+4F\Delta d_j+4\Delta Fd_j+4\Delta F\Delta d_j.
\end{aligned}
\tag{38}
$$

D、d、F全部随动，没有增加外部mean。
权尚独立时另按四权固定次序保有限差商。

### 12.4 头、旧单位、幅度和同一尺度

对(12)只使用投影后的明确旧C。
原实际权ai与(1)的差，
通过有限三次差商给Craw−C；
相应原逆证书以

$$
1-\iota\mathsf C_{\rm raw}
=(1-\iota\mathsf C)-\iota(\mathsf C_{\rm raw}-\mathsf C)
\tag{39}
$$

完整运输。
不能从规范像非零擅自反未知原头。

新二次头B的原误差也明确：
令alpha_raw为原第i权，tau_raw为原权迹，则

$$
\mathsf B_{\rm raw}
=2D^2P_{U_{\rm raw}}(e_i,e_i)
=6\alpha_{\rm raw}(1-2\alpha_{\rm raw})
\{(U_{\rm raw})_i-\tau_{\rm raw}U_{\rm raw}\}.
$$

与投影B=6alpha(1−2alpha)的完整差是

$$
\begin{aligned}
\mathsf B_{\rm raw}-\mathsf B
={}&6\alpha_{\rm raw}(1-2\alpha_{\rm raw})
\{(U_{\rm raw})_i-2-(\tau_{\rm raw}U_{\rm raw}-1)\}\\
&+6(\alpha_{\rm raw}-\alpha)
\{1-2(\alpha_{\rm raw}+\alpha)\}.
\end{aligned}
\tag{39a}
$$

所列三种差均由同一命名分量及原坐标/权矩恢复承担。
(39)也逐字适用于B和其旧逆。
所以FX、FY、L、C矩阵、伴随和所有后续短除
的B分母都有实际原正乘来源。
没有把第一矩尚独立时的B_raw误作投影常数。

所有有理叶按

$$
A/d-A^*/d^*
=\frac{d^*(A-A^*)-A^*(d-d^*)}{dd^*}
\tag{40}
$$

回填，并最后正乘实际旧分母。

原幅度、kappa、位置差及其恢复像，
用父稿的实际单位加定义差付款；
若规范像为零，则返回原1证书，
不能只在零代数中用0=1。

P/H始终用同一
s_act=m/gamma_w、chi=gamma_w6/m3。
原R、独立m和五幅度的完整定义差，
连P三次差与H的R平方差一并沿父稿返回。
没有在高P和高H之间另换一个公共尺度。

(13)–(31)的全式都先在明确投影模型中为字面多项式身份；
本节逐项说明其返回真实原系数的全部费用。
没有把命名面商中的身份称作未取商零误差。

## 13. 结论与开放边界

OmegaP的伴随普通来源与最小系数环非零最高层均已证明；
不据此宣称它在其它原关系商中仍非零或独立。

新的初始自由4元来自实际P8、P9、P10的正乘组合；
第三P给完整3生成呈示，全部原重数和nil厚度保留。
P15、P12的两真三次、P14的真实导数行仍是额外原相容。
三个高N/P二次相容来自(25)的全式，
与所有余源一起在(17f)(32a)的同一个完整模中使用。

新低次RT仍只是一条普通原后果，
本篇没有计算其非零性或支撑。
F'、E10、D*及它们的任意共同零厚层未被删除。

i和b所有真实曲线、旧支撑、
四mean、剩余低高P/H与原实际幅度仍保。
原P2没有重新计数；b5也没有再算一次独立自由度消去。

本篇给完整新的有限查询输入、必要基行列式及普通双向运输，
没有宣称原全部位置有限、某个单头单位或整个分量排空。
