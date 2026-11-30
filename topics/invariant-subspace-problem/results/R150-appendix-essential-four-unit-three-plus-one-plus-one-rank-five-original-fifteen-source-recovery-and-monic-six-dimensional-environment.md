# R150：rank H=5 全单位3+1+1的原十五源恢复与首一六维必要环境

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**完整纯证明；零数学程序、零导入、零试算。** 本篇在原外均值 essential-four、rank H=5、准确支撑 $3A+B+C$ 的全单位图上，保留同一个原 $L$、固定 $K$、三重点的全部三个 jet 和两个真实不同 simple 点。新增结论是：只用原 top 权 $\kappa$ 的逆，可以作一组完整可逆坐标恢复；原 $P_{A,0}$ 和完整加权 mean 分别成为首一三次、首一二次。由此得到自由秩六的必要环境，并把其余十三个原来源完整保留为六坐标余式。

这个六维结论指相对于所列参数基环的源环境。它没有排空 $3+1+1$，没有断言原物理解存在，也没有把固定 $K$ 的真实位置关系改成自由 Gram。

## 1. 既有来源、准确分支与原权

本篇使用：

1. [原外均值长度五代数与 rank 缺陷](R150-appendix-essential-four-outer-mean-length-five-algebra-and-rank-defects.md)，尤其 §§3–6；原 blob 为 **6af85e76cc0e46b0f30dc0cfd26fb3bcc0e681fc**。
2. [单五重原 mean 的维数无关来源](R150-appendix-essential-four-local-five-unit-rank-five-actual-mean-and-diagonal-curvature-units.md)，只用 §2 的完整有限代数 mean/P 身份；原 blob 为 **53ecb076db0d9b6236e986f535869310803f691d**。
3. [原完整低梯度与二阶形式](R150-appendix-four-jet-complete-low-gradients-and-projected-quadric.md)。
4. [固定原 $K$ 及曲线 jet 核](R150-appendix-classification-of-isotropic-length-three-curve-jets.md)，blob **303ee02c675847995792a0c174d2312b88bd181c**。

已刊的 [rank-one mean-divisor $3+1+1$ 分类](R150-appendix-rank-one-third-cumulant-three-plus-one-plus-one-mean-divisor-classification.md)处理另一个 rank 条件；[rank H4 的 isolated-zero 加 unit $3+1$](R150-appendix-essential-four-unit-three-plus-one-isolated-zero-rank-four-branch-is-empty.md)也处理另一个原代数。本篇不使用这两个分支的特有单位。此前全单位 $3+2$ 的 $u,p,t,\Gamma,\chi,J_0$ 等付款均不在本篇的假设中。

令 $\mathscr R$ 为本准确原支撑图的系数环。三个支撑点 $A,B,C$ 两两不同，原代数是
$$
\mathcal A=\mathscr R[\epsilon]/(\epsilon^3)
\times\mathscr R\times\mathscr R.
\tag{1}
$$
由原 rank H5 归约，同一个 $L$ 在三块皆为单位。置
$$
X=u_{\rm curve}/L,\qquad
\tau(Z)=\nu(L^3Z),\qquad \tau1=1.
$$
原五个 jet 列独立，$\tau$ 的乘法配对非退化。三重点的 top 权及两个 simple 权因而为原单位。

若原局部参数为 $\epsilon_{\rm old}$，令
$$
\kappa=\tau(\epsilon_{\rm old}^2),\qquad
\epsilon=\epsilon_{\rm old}
-\frac{\tau(\epsilon_{\rm old})}{\kappa}\epsilon_{\rm old}^2.
$$
这是首项为一的有限可逆三角换元，没有选平方根。它准确给
$$
\boxed{\tau(Z)=aZ_0+\kappa Z_2+bY_B+cY_C,\quad
a+b+c=1,\quad \kappa,b,c\in\mathscr R^\times.}
\tag{2}
$$
这里 $Z=(Z_0+Z_1\epsilon+Z_2\epsilon^2;Y_B;Y_C)$。$a$ 可以为零；本篇不除 $a$、$1-2b$、$1-2c$ 或任何 Gram 头。

## 2. 同一个固定物理 $K$ 的五行

按实际 divided jets $A_0,A_1,A_2,B,C$ 排列，由整个原身份 $K(X(z),X(z))=0$ 得
$$
G=
\begin{pmatrix}
0&0&p&u&v\\
0&-2p&q&w&r\\
p&q&s&h&j\\
u&w&h&0&\ell\\
v&r&j&\ell&0
\end{pmatrix}.
\tag{3}
$$
所有字母都是原实际 Gram 系数。尤其 $q$ 在这里仅是 $G_{A_1A_2}$。两个 simple 点没有被合并为一个双点。

五个真实行元素为
$$
\begin{aligned}
T_0&=(p\epsilon^2;\ u;\ v),\\
T_1&=(-2p\epsilon+q\epsilon^2;\ w;\ r),\\
T_2&=(p+q\epsilon+s\epsilon^2;\ h;\ j),\\
T_B&=(u+w\epsilon+h\epsilon^2;\ 0;\ell),\\
T_C&=(v+r\epsilon+j\epsilon^2;\ell;\ 0).
\end{aligned}
\tag{4}
$$
定义完整原算子
$$
\mathsf DZ=
aZ_0T_0+\kappa(Z_0T_2+Z_1T_1+Z_2T_0)
+bY_BT_B+cY_CT_C.
\tag{5}
$$
它关于 $\tau$ 配对对称。在坐标基
$(1_A,\epsilon,\epsilon^2,1_B,1_C)$ 中，配对矩阵及算子矩阵分别为
$$
W_\tau=
\begin{pmatrix}
a&0&\kappa&0&0\\
0&\kappa&0&0&0\\
\kappa&0&0&0&0\\
0&0&0&b&0\\
0&0&0&0&c
\end{pmatrix},\qquad \mathsf D=GW_\tau,
$$
$$
\boxed{
\mathsf D=
\begin{pmatrix}
\kappa p&0&0&bu&cv\\
\kappa q&-2\kappa p&0&bw&cr\\
ap+\kappa s&\kappa q&\kappa p&bh&cj\\
au+\kappa h&\kappa w&\kappa u&0&c\ell\\
av+\kappa j&\kappa r&\kappa v&b\ell&0
\end{pmatrix}.}
\tag{6}
$$
以下全部推导均在这张真实矩阵上进行；原位置、原尺度及固定 $K$ 的其余关系继续作为原关系保留。

## 3. 完整 mean 与十五个同源条件

记
$$
d=\mathsf D1=(m+\nu\epsilon+d_2\epsilon^2;\ B_0;\ C_0),
\qquad F=\frac12\tau d.
$$
这里 $B_0,C_0$ 表示 $d$ 在两个 simple 块的值，不是新的支撑点。由 (5) 精确有
$$
\begin{aligned}
m&=\kappa p+bu+cv,&
\nu&=\kappa q+bw+cr,\\
d_2&=ap+\kappa s+bh+cj,&
B_0&=au+\kappa h+c\ell,\\
C_0&=av+\kappa j+b\ell,&
2F&=am+\kappa d_2+bB_0+cC_0.
\end{aligned}
\tag{7}
$$
完整行平方元素及原 mean 元素是
$$
e=aT_0^2+2\kappa T_0T_2+\kappa T_1^2
+bT_B^2+cT_C^2,
\qquad
\boxed{E=e-2\mathsf Dd-2d^2+4Fd.}
\tag{8}
$$
原六 mean 经真实五列左逆和非退化 $\tau$ 配对给 $E=0$。具体而言，原维数无关来源为
$$
\frac13K^{-1}\nabla_y\mathcal Q_3
=\tau\!\left[X\left(Q-\frac14E\right)\right],
\quad
Q=F^2-\frac12\tau d^2+\frac18\tau e.
$$
其左逆先给 $Q-E/4=0$；再用未取商身份 $\tau E=8Q$，普通得到 $Q=0$ 和 $E=0$。这一步使用整个原 mean 向量。

完整原形式为
$$
P(Z)=\frac12\tau Z^3-\frac32(\tau Z)(\tau Z^2)+(\tau Z)^3,
$$
$$
N(Z)=\frac12\tau[(d-F)Z^2]
-(\tau Z)\tau(dZ)+F(\tau Z)^2+\frac14\tau(Z\mathsf DZ).
\tag{9}
$$
令 $B_N(X,Y)=N(X+Y)-N(X)-N(Y)$，故
$$
B_N(X,Y)=
\tau[(d-F)XY]-(\tau X)\tau(dY)-(\tau Y)\tau(dX)
+2F(\tau X)(\tau Y)+\frac12\tau(X\mathsf DY).
\tag{10}
$$
以下十五个量全来自同一原图：
$$
\begin{gathered}
P_0=P(T_0),\quad
P_1=[z]P(T_0+zT_1+z^2T_2),\quad
P_2=[z^2]P(T_0+zT_1+z^2T_2),\\
P_B=P(T_B),\qquad P_C=P(T_C),\\
N_0=N(T_0),\quad N_1=B_N(T_0,T_1),\quad
\boxed{N_2=B_N(T_0,T_2)+N(T_1)},\\
N_B=N(T_B),\qquad N_C=N(T_C),\\
E_0,\ E_1,\ E_2,\ E_B,\ E_C.
\end{gathered}
\tag{11}
$$
$E_0,E_1,E_2$ 是 $A$ 块的三个系数，$E_B,E_C$ 是两个 simple 值。$N_2$ 中的 $N(T_1)$ 保留完整。原全部十六最高、十一二阶和其余物理约束仍在；(11) 只是本篇所用的十五个原来源。

为使 (8) 的来源完全可逐项展开，五个 $e$ 坐标为
$$
\begin{aligned}
e_0&=bu^2+cv^2,& e_1&=2(buw+cvr),\\
e_2&=6\kappa p^2+2buh+2cvj+bw^2+cr^2,\\
e_B&=au^2+\kappa(2uh+w^2)+c\ell^2,\\
e_C&=av^2+\kappa(2vj+r^2)+b\ell^2.
\end{aligned}
\tag{12}
$$
例如完整的三个后坐标为
$$
\begin{aligned}
E_2={}&e_2-2\{(ap+\kappa s)m+\kappa q\nu+\kappa p\,d_2
+bhB_0+cjC_0\}\\
&-2(2md_2+\nu^2)+4Fd_2,\\
E_B={}&e_B-2\{(au+\kappa h)m+\kappa w\nu+\kappa u\,d_2
+c\ell C_0\}-2B_0^2+4FB_0,\\
E_C={}&e_C-2\{(av+\kappa j)m+\kappa r\nu+\kappa v\,d_2
+b\ell B_0\}-2C_0^2+4FC_0.
\end{aligned}
\tag{13}
$$
没有省略实际的交块或内部 jet 项。

## 4. 仅除 $\kappa$ 的完整可逆坐标恢复

保留
$$
u,v,w,r,\ell,\nu,B_0,C_0
$$
作为八个基参数，用 $m,F$ 代替其余两个自由坐标。完整恢复是
$$
\boxed{
\begin{aligned}
p&=\frac{m-bu-cv}{\kappa},&
q&=\frac{\nu-bw-cr}{\kappa},\\
h&=\frac{B_0-au-c\ell}{\kappa},&
j&=\frac{C_0-av-b\ell}{\kappa},\\
d_2&=\frac{2F-am-bB_0-cC_0}{\kappa},&
s&=\frac{d_2-ap-bh-cj}{\kappa}.
\end{aligned}}
\tag{14}
$$
(7) 与 (14) 互为字面逆映射。其全部分母只是已付 $\kappa$ 的幂，所有等式在未加 $P/N/E$ 的原坐标环中已经成立。因此它不是由取某个根、删某个零面或解一个未付头得到的参数化。

原 $a=0$、$p=0$、$u=0$、$v=0$、$u=v$、$b+c=0$ 等面，以及 $m,F,\nu$ 的零面，都留在同一个坐标环内。

## 5. 原首位最高式成为首一三次

简记
$$
z=\kappa p=m-bu-cv,\qquad
S_2=bu^2+cv^2,\qquad S_3=bu^3+cv^3,
\qquad \mathcal V=m^2-\frac12S_2.
\tag{15}
$$
由 $T_0$ 的真实三块，有
$$
\tau T_0=m,\qquad \tau T_0^2=S_2,\qquad \tau T_0^3=S_3.
$$
所以未经取商的原身份是
$$
\boxed{q_m:=P_0=m^3-\frac32S_2m+\frac12S_3.}
\tag{16}
$$
它对 $m$ 首一，系数不含 $F$。没有反演 $z,u,v,S_2,S_3$ 或 $\mathcal V$。

同一个低源还给
$$
\boxed{
E_0=S_2-2zm-2buB_0-2cvC_0-2m^2+4Fm,}
\tag{17}
$$
$$
\boxed{
N_0=\frac12bu(u-2m)B_0+\frac12cv(v-2m)C_0
+(F-z)\mathcal V+\frac12bcuv\ell.}
\tag{18}
$$
为核对 (18) 的真实 $\mathsf D$ 项，
$$
\tau(T_0\mathsf DT_0)=2zS_2+2bcuv\ell,\qquad
\tau(dT_0)=zm+buB_0+cvC_0.
$$
代入完整 (9) 即得 (18)。特别两个 simple 点之间的 $\ell$ 项没有删除。

## 6. 完整加权 mean 成为首一二次

由真实 (6) 直接配对对角和与成对项，得到
$$
\begin{aligned}
\mathcal T:=\operatorname{tr}(\mathsf D^2)
={}&6z^2+2aS_2+4\kappa(buh+cvj)\\
&+2\kappa(bw^2+cr^2)+2bc\ell^2\\
={}&6z^2-2aS_2+4(buB_0+cvC_0)\\
&+2\kappa(bw^2+cr^2)+2bc\{\ell^2-2\ell(u+v)\}.
\end{aligned}
\tag{19}
$$
关键是这两个准确表达式均不含 $s$；代 (14) 后也不含 $F$。不能只从形式 trace 忽略这一依赖，它在完整矩阵 (6) 中逐项消失。

对称 Frobenius 核给未取商身份
$$
\tau e=\operatorname{tr}(\mathsf D^2),\qquad
\tau(\mathsf Dd)=\tau d^2.
$$
第一式也可由 (12) 直接取 $a e_0+\kappa e_2+b e_B+c e_C$ 验证。并且
$$
\begin{aligned}
\tau d^2
&=am^2+\kappa(2md_2+\nu^2)+bB_0^2+cC_0^2\\
&=4mF-am^2-2m(bB_0+cC_0)
+\kappa\nu^2+bB_0^2+cC_0^2.
\end{aligned}
\tag{20}
$$
故完整 mean 的同一加权组合准确为
$$
\boxed{
q_F:=\frac{\tau E}{8}
=\frac{aE_0+\kappa E_2+bE_B+cE_C}{8}
=F^2-2mF+\mathcal R(m),}
\tag{21}
$$
其中
$$
\boxed{
\mathcal R(m)=\frac{\mathcal T}{8}+\frac a2m^2
+m(bB_0+cC_0)-\frac{\kappa}{2}\nu^2
-\frac12(bB_0^2+cC_0^2).}
\tag{22}
$$
由 $z=m-bu-cv$，$\mathcal R$ 对 $m$ 的次数至多二；它不含 $F$。式 (21) 的 $F^2$ 系数恰为一，只除有理数 $8$，没有反演任何新参数。

## 7. 全原三条 odd 线性行及其误差

这组三行保留了一批可用于后继的原来源。直接由 (9) 得
$$
\boxed{
\frac23P_1=
2\mathcal V\nu+bu(u-2m)w+cv(v-2m)r,}
\tag{23}
$$
而 (6)、(8) 给
$$
\boxed{
\frac12E_1=
(2F+2z-3m)\nu+b(u-B_0+m)w+c(v-C_0+m)r.}
\tag{24}
$$
对真实二阶一阶 jet，完整身份为
$$
\boxed{
\begin{aligned}
N_1-\frac{\nu E_0}{2}
={}&2zm\nu\\
&+bw\{(u-m)B_0-(F+z/2)u+\mathcal V\}\\
&+cr\{(v-m)C_0-(F+z/2)v+\mathcal V\}\\
&+\frac12bc\ell(vw+ur).
\end{aligned}}
\tag{25}
$$
这里的 $-\nu E_0/2$ 是原 ordinary 误差，不是忽略项。

确切核对如下。记 $S_{uw}=buw+cvr$、$B_1=buB_0+cvC_0$。原有限乘法先给
$$
\tau(T_0\mathsf DT_1)
=-zS_{uw}+\kappa qS_2+bc\ell(vw+ur).
$$
由 (10) 因而有
$$
\begin{aligned}
N_1={}&bw(u-m)B_0+cr(v-m)C_0
-(F+z/2)S_{uw}-\kappa q\mathcal V\\
&+\nu\{m(z+2F)-B_1\}
+\frac12bc\ell(vw+ur).
\end{aligned}
$$
最后只用 (17) 的准确重排
$$
B_1=(2F-z)m-\mathcal V-E_0/2
$$
及 $\nu-\kappa q=bw+cr$，即得 (25)。

(23)–(25) 都在 $(\nu,w,r)$ 中齐次线性；其系数只含其余基变量及 $m,F$。本篇没有倒这三行的行列式，没有从行数推出 $\nu=w=r=0$。所有共同头零面继续保留。

## 8. 原十五源的精确理想替换

在 (14) 的同一坐标环，记 $I_{15}$ 为 (11) 的十五个元素所生普通理想。由 (21) 和已付 $\kappa$，有字面返回
$$
\boxed{
\kappa E_2=8q_F-aE_0-bE_B-cE_C.}
\tag{26}
$$
因此不是仅必要点集，而是准确的理想等式
$$
\boxed{
\begin{aligned}
I_{15}=(q_m,q_F,\;&P_1,P_2,P_B,P_C,\\
&N_0,N_1,N_2,N_B,N_C,\\
&E_0,E_1,E_B,E_C).
\end{aligned}}
\tag{27}
$$
反向返回由 $q_m=P_0$ 和 $8q_F=aE_0+\kappa E_2+bE_B+cE_C$ 给出。

完整原理想还含其余最高、二阶、真实位置、rank 和 essential 条件。本篇只替换其中显示的两个原来源，其余原条件均按同一可逆映射 (14) 运输。

## 9. 自由秩六、全部厚度与逐源 ordinary 除法

先把基参数写成普遍环
$$
\mathscr B=
\mathbb Q[\kappa^{\pm1},b^{\pm1},c^{\pm1},
u,v,w,r,\ell,\nu,B_0,C_0],\qquad a=1-b-c.
\tag{28}
$$
它只是记录有限源公式的系数环境。固定 $K$、位置和原尺度的其它约束随后一并加入，不能因为使用这个环境便宣称任意取值都能由实际曲线实现。

由 (16) 的首一性，
$\mathscr B[m]/(q_m)$ 自由秩三。再由 (21) 对 $F$ 的首一性，
$$
\boxed{
\mathscr C=
\mathscr B[m,F]/(q_m,q_F)
}
\tag{29}
$$
是 $\mathscr B$ 上自由秩六的代数，基为
$$
\boxed{1,\ m,\ m^2,\ F,\ mF,\ m^2F.}
\tag{30}
$$
两个首一式均不必 squarefree。重根、非约化纤维及全部原幂零厚度由 (29) 保留，没有选其中一个根。

对任意实际原源或有限多项式 $R(m,F)$，先按首一 $q_F$ 作 $F$ 除法，再对所得两个 $F$ 系数按首一 $q_m$ 作 $m$ 除法，得到准确有限 ordinary 身份
$$
\boxed{
R=A_Rq_F+B_Rq_m+
\sum_{j=0}^1\sum_{i=0}^2 r_{ij}m^iF^j,\qquad
r_{ij}\in\mathscr B.}
\tag{31}
$$
没有系数头反演；$A_R,B_R$ 是该字面长除法记录下来的有限多项式。自由性保证最后六坐标余式唯一。将 $q_F,q_m$ 以 (16)、(21) 回原来源，再用 (14)，就把 (31) 返回同一个未约化的原图。

也可完全不选根地写出乘法矩阵。令
$$
M=
\begin{pmatrix}
0&0&-S_3/2\\
1&0&3S_2/2\\
0&1&0
\end{pmatrix}.
$$
在 (30) 的顺序中，乘 $m$ 和乘 $F$ 分别为
$$
\boxed{
M_m=\begin{pmatrix}M&0\\0&M\end{pmatrix},\qquad
M_F=\begin{pmatrix}0&-\mathcal R(M)\\I_3&2M\end{pmatrix}.}
\tag{32}
$$
$\mathcal R(M)$ 由完整 (19)、(22) 代入定义；它对 $M$ 至多二次。两矩阵交换，并字面满足 (16)、(21)。这只是显示有限呈示，没有进行矩阵或多项式程序。

若要同时写入原位置、$L$ 和其它旧尺度，先把这些真实参数及其已付单位加入基环；首一性保证 (29) 在任何这样的基变换后仍自由秩六。再把 (27) 的十三个余源和全部其它原约束加入，实际条件商就是这个基变换后自由六模的商，故由同样六个元素生成；它一般不再自由。本篇没有据此给绝对有限长度、排空或存在断言。

## 10. 射影位置与下一接口的准确范围

上述推导只用原三块有限代数、同一个 $L$、真实局部参数和固定 $K$ 的五行。因此它适用于原支撑含无穷远点的情况：在原长度五归约允许的局部齐次代表和参数上直接使用 (1)–(14)，所有过渡都是原单位下的有限三角 jet 变换。没有把原无穷远支撑删除，也没有取某个特殊有限位置。

本篇已给出的新接口是：

- 一个仅用 $\kappa$ 逆的完整十 Gram 坐标恢复；
- 来自原 $P_0$ 与整个加权 mean 的首一三次、首一二次；
- 全十五源的 ordinary 理想替换、自由六维必要环境和逐源六坐标除法；
- 保留 $E_0$ 误差的三个原 odd 线性行。

任何后继要使用 $p,u,v,\ell,\mathcal V$、上述三行的任一头或其行列式，都仍须在本原图中另付来源。完整 $3+1+1$ 与原普通 ISP 继续开放。没有启动新的数学计算，也没有续算 $3+2$ 的已到时 Hermite 尾部。
