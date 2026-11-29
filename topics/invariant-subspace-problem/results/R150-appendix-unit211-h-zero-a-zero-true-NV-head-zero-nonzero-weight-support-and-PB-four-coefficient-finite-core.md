# unit211 的 a=h=0 真 NV 头零面：普通权支持、完整 PB 系数覆盖与有限同点八值核心

日期：2026-11-29（UTC）。会话：Astra-ISP-8542378f-20261127。

**状态：完整纯证明，没有数学程序执行。** 本篇继续已刊的完整原 $NV$ 头零面。新增内容是一个固定的、非零的必要纯权行列式，以及真实 $P_B$ 在同一 $t$ 仿射线上的四系数普通单位覆盖。二者共同证明当前规范化系数核心有限；所有头的下降、全部根与幂零厚度都保留。结论不是该头零面已经排空，也不把原物理临界概形的长度等同于下面的系数核心长度。

没有运行、重排或续算任何旧源；没有恢复旧 C37、H48、W71、同 Q 或多列冻结尾。

## 1. 原图、已有单位及本篇目标

引用：

- [完整 NV 真头、K 单位与同点四次环境](R150-appendix-unit211-h-zero-a-zero-v-nonzero-true-NV-head-zero-K-unit-and-complete-quartic-model.md)；
- [同一头零面上的 L 单位与完整四维普通证书](R150-appendix-unit211-h-zero-a-zero-true-NV-head-zero-L-unit-and-four-dimensional-ordinary-certificate.md)；
- [完整八值、十六原来源的整 v 零面排除](R150-appendix-unit211-h-zero-a-zero-entire-v-zero-complete-eight-value-sixteen-original-unit-exclusion.md)；
- [原 PB/NB/mean 联合头与真实二次模型](R150-appendix-unit211-h-zero-a-zero-original-NB-PB-mean-joint-head-unit-and-two-quadratic-model.md)。

始终在同一个真实 simple-$B$ 分歧、$a=h=0$ 图中使用
$$
\tau(y)=y_1+by_B+cy_C,\qquad b+c=1,
$$
$$
G=\begin{pmatrix}
0&0&p&q\\
0&A&r&s\\
p&r&0&t\\
q&s&t&0
\end{pmatrix}.
\tag{1}
$$
$A=A_1$。以旧单位 $p-q$ 同时规范所有 Gram 坐标，取 $p-q=1$，但不取 $t=1$。写
$$
B=bc,\quad d=c-b,\quad
u=bp+cq,\quad p=u+c,\quad q=u-b,\quad
T=B-u^2,\quad v=u+d.
\tag{2}
$$
原 $b,c,d,p,q,u,T$ 都是该图的已付单位，整 $v=0$ 也已由完整原来源排除，故本篇可以使用 $v$。原 $t,A,r$ 等仍按原单位像保留。

三矩的完整来源给
$$
\lambda=\frac{2k-3}{2(k-2)},\qquad
c=\frac{2k-3}{2k(k-2)^3},\qquad
w=ck(k-1)(k-3).
\tag{3}
$$
这里 $k$、$k-2$ 及三矩恢复用到的 $\lambda(k-2\lambda)$ 均已支付；式 (3) 没有舍弃一个新的权零面。

设 $C=ck$，并记
$$
\ell=1-2\lambda,\quad
\mathcal K=k+\ell,\quad
\mathcal L=\ell+C\mathcal K,\quad
\mathcal E=1-2C\mathcal K,
$$
$$
z_0=\lambda+C,\quad
\mathcal B=\mathcal Kz_0+w,\quad
\mathcal M=z_0\mathcal L+w(1+\ell+C).
\tag{4}
$$
本篇研究整个新面 $\mathcal H=0$。在这个面上的原商中，前两篇分别支付 $\mathcal K$ 与 $\mathcal L$；本篇只在相应原商内使用它们，不将这两个单位外推到整个 $v\ne0$ 图。

本篇的有限性只涉及规范化的 $(k,u,A,r,s,t)$ 系数核心及原定义所得的其它系数。原位置、$U_0$ 尺度、未列入本核心的完整物理最高/二阶多项式系数仍须另行施加；没有给它们的全部临界概形一个长度断言。

## 2. 完整原 NV 来源与八个剩余值

原恢复是
$$
A_*(t)=\frac{2Bd(C-vt)}{T},\qquad
z_*(t)=\lambda+C-2vt,\qquad z=r-s,
$$
$$
H_*(t)=udt-A_*(t)-\frac{T(1-2z_*(t)-2dt)}{2u},
$$
$$
r_*(t)=p z_*(t)+H_*(t),\qquad
s_*(t)=q z_*(t)+H_*(t).
\tag{5}
$$
它不是自由 Gram 替代。若
$$
M_1=w+ck-\lambda,\quad M_2=2w+ck^2-2\lambda^2,
$$
且 $F_N=N(g_0)-\lambda P_0$、$F_P=P_1-3wP_0$，则
$$
A-A_*=\frac{4F_N-\frac43F_P-2BdM_1}{T},
$$
$$
z-z_*=\frac{4F_N-\frac23F_P}{Bd}-M_1,
$$
$$
H-H_*=\frac{E_0}{2u}-(A-A_*)+\frac Tu(z-z_*).
\tag{6}
$$
任一原多项式与其 (5) 代入值之差，按这些变量依次作普通差商即可返回 (6)。

完整新头与常数分子为
$$
\mathcal H
=uT\mathcal K(bk-1)
+v(2kuT\mathcal K-T\mathcal L-ud\mathcal E),
\tag{7}
$$
$$
\mathcal J
=2BdC\mathcal E\,u
+\mathcal L(2C-\ell)T^2
+2\mathcal M u^2T
-2bC\mathcal B\,uT.
\tag{8}
$$
$u$ 次数均至多四。为保未取商标签，设
$$
F=2f,\qquad V=(1,w,0,k),\qquad
\mathcal D_V=\tau(\mathbf dV),
$$
$$
\Xi=4F\lambda+2FM_1-4\mathcal D_V,
$$
$$
\mathcal X=uT\Xi-2Bdu\mathcal E
-2T(B\mathcal L-bC\mathcal K u).
$$
前篇已从完整原 $N$ 逐项给出
$$
\boxed{\begin{aligned}
4uT\,N(V)={}&\mathcal J+2B\mathcal Ht
+T\mathcal L E_0
+u\mathcal E\left(4F_N-\frac43F_P\right)\\
&+\frac{2T}{Bd}(B\mathcal L-bC\mathcal K u)
  \left(4F_N-\frac23F_P\right)
+\mathcal X M_1-uTFM_2 .
\end{aligned}}
\tag{9}
$$
乘 $3Bd$ 后是未约化原环的普通多项式身份。故在当前 $\mathcal H=0$ 面，$N(V)=0$ 与 $\mathcal J=0$ 有完整双向来源。

消去 (6)、保三矩及 (9) 之后，尚有同一点的完整八值
$$
\boxed{
E_1,\ E_B,\ E_C,\ F_1,\ P_B,\ N_B,\
P_C-k^3P_0,\ N_C-\lambda k^2P_0.
}
\tag{10}
$$
这里 $E_1$ 始终是真双数交叉式，$F_1=N_1-2\lambda wP_0$。它们全在 (5) 的同一 $t$ 上取值；不选不同的 $t$，也不因某两值已提供必要支持而删掉其它六值。

## 3. 一个固定普通纯权行列式及全来源

置
$$
j=k-2,\qquad D_k=2k(k-2)^3.
$$
由 (3)，$\lambda,c,b,d,C,w$ 的分母都整除 $D_k$；$B,T$ 的分母整除 $D_k^2$。由 (4)、(7)、(8) 可直接逐项看出
$$
\boxed{
P(u,k)=D_k^5\mathcal H,\qquad
Q(u,k)=D_k^7\mathcal J
\quad\text{都属于 }\mathbb Z[k,u].
}
\tag{11}
$$
这里 $P,Q$ 只用于定义本节的固定两多项式，与原 $P(y),Q$ 等其它记号无混同。两者 $u$ 次数均至多四。

取普通系数矩阵
$$
\mathscr S(k)=
\operatorname{Coeff}_{1,u,\ldots,u^7}
\bigl(P,uP,u^2P,u^3P,\ Q,uQ,u^2Q,u^3Q\bigr),
$$
$$
\boxed{\mathscr R(k)=\det\mathscr S(k)\in\mathbb Z[k].}
\tag{12}
$$
容量固定为 $4+4$，包括全部零头与下降的实际次数，不先除未知首项。

令 $\omega=\operatorname{adj}(\mathscr S)e_0$，并分组
$$
A_{\mathscr R}(u,k)=\sum_{i=0}^3\omega_i u^i,\qquad
B_{\mathscr R}(u,k)=\sum_{i=0}^3\omega_{i+4}u^i .
$$
矩阵乘法直接给普通恒等式
$$
\boxed{
\mathscr R=A_{\mathscr R}D_k^5\mathcal H
+B_{\mathscr R}D_k^7\mathcal J .
}
\tag{13}
$$
这是原理想标签，不把行列式支持当成 annihilator 的相反包含。将 (9) 代回 (13)，便返回当前头条件 $\mathcal H$、完整 $N(V),E_0,F_N,F_P$ 与原矩；所有分母仅来自原单位，乘 $3Bd$ 即回普通原环。

逐项保守次数界是
$$
\deg_k P\le22,\qquad \deg_k Q\le28,\qquad
\boxed{\deg\mathscr R\le4\cdot22+4\cdot28=200.}
\tag{14}
$$
例如 $D_k$ 次数四，$B$ 的普通分子次数至多八，$\mathcal L$、$\mathcal E$ 在 $D_k^2$ 下分子次数至多八，$\mathcal B$ 在 $D_k^2$ 下分子次数至多九，$\mathcal M$ 在 $D_k^3$ 下分子次数至多十二。按 (7)、(8) 相加即得 (14)。这些只是上界，没有执行展开或测量实际次数。

## 4. 纯手算证明同一个固定 R 不是零多项式

这里只证明 (12) 所定义的必要多项式非零，不声称该特化是物理解，也不把模 $7$ 空性升级为整 QQ 空性。

在 $k=4$ 后模 $7$，$D_k=64=1$，且全部显示分母可约化。由 (3)、(4) 直接得
$$
b=3,\ c=5,\ d=2,\ B=1,\ \lambda=3,\ w=4,
$$
$$
\ell=2,\ C=6,\ \mathcal K=6,\ \mathcal L=3,\
\mathcal E=6,\ z_0=2,\ \mathcal B=2,\ \mathcal M=0.
$$
故 (11) 的两个实际四次恰为
$$
P_7=u^4+2u^3+2u+1,\qquad
Q_7=2u^4+2u^3+3u^2+2u+2.
\tag{15}
$$
令
$$
q=u(u+1)^2,\quad r=6u^2+2u+1,\quad l=3u+4.
$$
以下全部是 $\mathbb F_7[u]$ 中的显示乘法：
$$
Q_7-2P_7=5q,\qquad P_7=uq+r,
$$
$$
q=(6u+3)r+l,\qquad r=(2u+5)l+2.
\tag{16}
$$
所以 $P_7,Q_7$ 互素且实际次数都是四。若 $\mathscr S(4)$ 有核，便有次数小于四的 $A,B$ 满足 $AP_7+BQ_7=0$；互素性迫 $P_7\mid B$，因而 $B=A=0$。故
$$
\det\mathscr S(4)\ne0\pmod7,\qquad
\boxed{\mathscr R\ne0\text{ 于 }\mathbb Z[k].}
\tag{17}
$$
这里的 QQ 必要关系始终是 (13)，不是 (16)。没有 factor、gcd 或程序运行；$\mathscr R$ 的全部因子、原重数和任何首项支仍未分类。

## 5. 真实 t 仿射线不是经过三次锥顶的射线

仅说“光滑平面三次没有直线”还不足够：一个经过原点的仿射射线可能恒落在同一齐次三次锥中。这里必须先用真实原单位排除这一情况。

对固定 $(k,u)$，(5) 给
$$
r(t)=r_0+r_1t,\qquad
X(t)=p-r(t)-ct=(p-r_0)-(r_1+c)t.
\tag{18}
$$
在齐次坐标 $(r,X,t)$ 中，其常数列与方向列为
$$
\begin{pmatrix}r_0\\p-r_0\\0\end{pmatrix},\qquad
\begin{pmatrix}r_1\\-r_1-c\\1\end{pmatrix}.
$$
涉及第三行的两个二阶子式为 $r_0,p-r_0$，其和正是原单位 $p$。故这两列在全部基参数和全部增厚上有普通 rank-two 覆盖；没有反演 $r_0$ 或 $r_1$。特别其射影化确实是一条整直线，绝非三次锥顶的单射线。

真实原式为
$$
\boxed{
2P_B=3rX^2-r^3-3Brt^2-Bdt^3.
}
\tag{19}
$$
该平面三次在 $Bd$ 单位图光滑：若三个偏导同时为零，$6rX=0$；$r=0$ 与曲线方程先迫 $t=0$，另一个偏导又迫 $X=0$。在 $r\ne0$ 图则 $X=0$，继而 $r^2+Bt^2=0$、$t(2r+dt)=0$；$t=0$ 不可能，剩下
$$
r^2+Bt^2=(d^2/4+B)t^2=t^2/4
$$
亦不可能，因为 $d^2+4B=1$。光滑平面三次不能含一个线性分量：若为直线乘二次，两分量在射影平面相交，交点为奇点；重复分量也不光滑。

以下给更强的普通系数身份，所以有限性不依赖只在几何点上应用这段光滑性论证。

## 6. 完整 PB 的四系数普通单位覆盖

因 $p$ 是旧单位，置
$$
a=\frac{r_0}{p},\qquad z=r_1,\qquad \tau=\frac tp.
$$
本节 $a$ 只是显示的截距比，不是已经设为零的原权 $a_{\rm tr}$。则
$$
\frac rp=a+z\tau,\qquad
\frac Xp=1-a-(z+c)\tau .
$$
把真实 (19) 全部代入，写
$$
\frac{2P_B}{p^3}=C_0+C_1\tau+C_2\tau^2+C_3\tau^3.
$$
记
$$
Q_a=2a^2-6a+3,\qquad Y=z+ac.
$$
四个完整系数是
$$
\boxed{\begin{aligned}
C_0&=aQ_a,\\
C_1&=3zQ_a+6(a-1)(z+ac),\\
C_2&=6(a-1)z^2+6c(2a-1)z+3acd,\\
C_3&=2z^3+6cz^2+3cdz-Bd .
\end{aligned}}
\tag{20}
$$
没有只取三次头。

为给实际普通单位证书，定义
$$
Z_1=6\{(a-2)z+c(a-1)\},\quad
R_3=2z^2+6cz+3cd,
$$
$$
Q_2=6(a-1)(z-ac)+6c(2a-1).
$$
由 (20) 逐项有
$$
C_1=3z+aZ_1,\quad C_3=zR_3-Bd,
$$
$$
\boxed{C_2=3ac^2Q_a-3Ba+YQ_2.}
\tag{21}
$$
于是
$$
A_0=\frac{-C_3+(R_3/3)C_1}{Bd},\qquad
\alpha=-\frac{R_3Z_1}{3Bd}
$$
满足完整身份
$$
\boxed{1=A_0+a\alpha.}
\tag{22}
$$

再置
$$
D_a=6-2a,\qquad D_l=2(a-2).
$$
准确有
$$
aD_a=3-Q_a,\qquad (a-1)D_l=1+Q_a,
$$
$$
6Y=D_lC_1-Q_a(3D_lz+6Y).
\tag{23}
$$
以
$$
B_0=\frac{-D_aC_2+(D_aD_lQ_2/6)C_1}{9B},
$$
$$
\beta=\frac{
3B+3ac^2D_a-D_aQ_2(D_lz/2+Y)
}{9B},
$$
(21)、(23) 给
$$
\boxed{1=B_0+Q_a\beta.}
\tag{24}
$$
最后将 (24) 代入 (22) 中的 $a\alpha$，得到
$$
\boxed{
1=A_0+a\alpha B_0+C_0\alpha\beta.
}
\tag{25}
$$
右侧完全是 $C_0,C_1,C_2,C_3$ 的普通组合。分母只有非零有理数及原 $B,d,p$，和 (18) 的旧恢复分母；乘其公倍数即为原普通多项式单位目标。

因此
$$
\boxed{(C_0,C_1,C_2,C_3)=(1)}
\tag{26}
$$
在整个显示基环中成立，包括所有 $(k,u)$ 退化面和全部幂零增厚。

**式 (26) 不是把四个系数另添为原方程。** 原条件仍只有同一个 $P_B(t)=0$。它的作用是证明该多项式在每个完整常数纤维中都非零，并给全部可能下降的头一个普通开覆盖。单独的 $C_3$、$C_2$ 或 $C_1$ 均未被宣布为全图单位。

## 7. 真有限同点环境与长度界

若 (12) 的 $\mathscr R$ 是非零常数，(13) 已直接排除当前原头零面；本篇不声称已确定这一情形。以下取 $\deg\mathscr R>0$。

先取有限权环
$$
A_{\rm wt}=
\left(\mathbb Q[k]/(\mathscr R)\right)
[\text{原纯权单位}^{-1},\mathcal K^{-1},\mathcal L^{-1}].
\tag{27}
$$
它是完整 Artin 环；不取约化，不选一个复根。原单位及 $\mathcal K,\mathcal L$ 的逆只在已有原证明允许的头零图使用。定位一个有限 QQ 代数不会增加其 QQ 维数，故
$$
\dim_{\mathbb Q}A_{\rm wt}\le\deg\mathscr R.
$$

头的完整四次为
$$
\mathcal H=-2k\mathcal Ku^4+h_3u^3+h_2u^2+h_1u-Bd\mathcal L.
$$
既有原单位 $k\mathcal K$ 因而给真正首一
$$
q_u=-\frac{\mathcal H}{2k\mathcal K}.
\tag{28}
$$
在 $A_{\rm wt}[u]/(q_u)$ 中保留 $\mathcal J$ 的全部余式，再定位原 $u,T,v,p,q$ 等只依赖 $(k,u)$ 的实际单位像，记所得完整环为 $A_1$。于是
$$
\dim_{\mathbb Q}A_1\le4\deg\mathscr R.
\tag{29}
$$
(28) 的原来源就是本篇头条件，不是从一个泛域首项不为零的测试获得。

在 $A_1[t]$ 中，完整 $P_B(t)$ 由 (18)–(20) 给出，次数至多三。式 (25) 在每个局部 Artin 分量上保证其残域多项式不是零多项式。若残域次数为 $d\le3$，则该分量上的商
$$
A_1[t]/(P_B)
$$
是有限模，而且长度至多 $d$ 倍基环长度。给一个保厚度的直接证明：设局部极大理想 $\mathfrak m$ 满足 $\mathfrak m^e=0$；残域上的非零多项式经非零常数规范后首一，取它的首一系数提升 $g(t)$。在商中 $g(t)\in\mathfrak m B$，故 $g(t)^e=0$，这是一个首一方程，证明 $t$ 整。再按 $\mathfrak m$ 的幂过滤，各商层由
$$
(\mathfrak m^i/\mathfrak m^{i+1})
\otimes_{A_1/\mathfrak m}
(B/\mathfrak m B)
$$
满射给出，所以总长度不超过 $d\,\operatorname{length}(A_1)$。没有把高次的幂零系数删除。

加入 (10) 的其余七个完整原值，再定位原 $t,A,r,J_B,\Theta$ 等所有实际几何单位像，只会进一步取商或去掉 Artin 分量，不能增加 QQ 维数。因此当前规范化完整八值核心满足
$$
\boxed{
\dim_{\mathbb Q}B_{\mathcal H}
\le 12\deg\mathscr R\le2400.
}
\tag{30}
$$
这个界包括原重数和所有首项下降，而非只数点。它不把完整物理位置与尺度恢复的其它变量计入，也不是普通 ISP 或整个 unit211 临界概形的长度结论。

## 8. 原理想对应、后继范围与未付内容

当前头零面完整模型为：

1. 原三矩与其已付普通参数恢复 (3)；
2. 原头条件 $\mathcal H=0$；
3. $\mathcal J=0$，由完整 $NV$ 的 (9) 双向运输；
4. 同一 (5) 上的全部八值 (10)；
5. 原物理图全部单位的实际像。

反向由 (6) 恢复 $E_0,F_N,F_P$，由 (9) 恢复 $NV$，故这不是只包含几条必要投影的替代。新增 $\mathscr R=0$ 是 (13) 的冗余必要关系；新增首一 $q_u$ 只是原头的单位倍。有限环境中仍保 (8) 和全部八值，不能只保 $\mathscr R$ 或一个 resultant。

若后续组织一次新有限输入，必须先定义本次完整的 (11)–(13)，再保 $\mathscr R$ 的所有因子及原重数；每个完整常数域保同一 $u$ 与同一 $t$，按实际下降的多项式次数工作。式 (25) 负责全部头覆盖，不允许反演未知 $C_3$ 或其 norm，也不允许只取某个嵌入。终端须回到 (6)、(9)、(13) 的原来源和完整八值，清真实分母并保原单位目标。

本篇没有生成或运行这样的输入；没有计算 $\mathscr R$ 的系数、因式、最终原单位或残余纤维。已完成的新结论是非零必要纯权身份、真实 PB 的普通四系数单位覆盖，以及由此得到的完整有限同点核心。原 $\mathcal H=0$ 分支本身仍未被宣告为空。
