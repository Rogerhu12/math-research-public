# R150：完整三邻仿射 D 列的三 mean 普通二次恢复与真实边积付款

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

**结论。** 在三邻、$m\ne0$、活动图为完整 $K_4$ 的仿射 D 列原商上，全部三个实际 mean 经普通同源消元后强迫
$$
2\chi^2+1=0,\qquad 17R-9+5\chi=0.
$$
中间可约因子由真实三条 D 边的乘积直接支付为单位，故没有删除该因子的零面或丢弃代数厚度。本篇完成真实二次参数恢复，尚未排除这个二次原模型；全部原 $N/P$ 节点仍保留。全篇为纯证明，没有数学程序执行。

## 1. 同一原商与已付恢复

依赖[仿射 D 列整个负半权面的普通排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-affine-nonneighbor-negative-half-face-is-empty.md)及其已刊完整原字典。保留原活动权、全部活动边、原 $m$、三个 $v_i$、三个 $v_i-1$、邻值差的原单位来源。归一化为
$$
G_{iD}=1-\frac{2n}{3}v_i,\qquad
n=1-d,\quad R=1-2d,\quad \mathcal H=1+2d.
$$
前篇已经普通支付 $d,n,R,\mathcal H,z,u$ 都为单位，并得到
$$
f=-\frac{nR^2}{6d},\quad \ell=-\frac{R^2}{4},\quad
z=\frac{3du}{4n^2},\quad
F=\frac{n(4d-1)}{6d},
$$
$$
s=\mathsf A1=k+lv+he,\qquad
k=\frac{R(5d-2)}{6d},\quad l=-\frac{nR}{3},\quad e=v^2-v.
\tag{1}
$$
$h$ 尚未作分母；$4d-1$ 也没有被宣布为单位。

同一三点评价代数仍为
$$
F_3(X)=X^3-(u+1)X^2+(u+2zn)X-z.
\tag{2}
$$
其双线性 Gram 是
$$
H_n=\begin{pmatrix}n&1/2&0\\1/2&1/2&0\\0&0&-zR/2\end{pmatrix},
\qquad
H_n^{-1}=
\begin{pmatrix}2/R&-2/R&0\\-2/R&4n/R&0\\0&0&-2/(zR)\end{pmatrix}.
\tag{3}
$$
始终有 $\tau_\triangle v=\tau_\triangle v^2=\tau_\triangle v^3=1/2$、
$\tau_\triangle e=\tau_\triangle ve=0$、
$\tau_\triangle e^2=-zR/2$。

## 2. 从真第一列恢复全部实际 Gram，而不是选择自由矩阵

定义
$$
t=zh,\qquad p=R+4nt,\qquad
\omega=nu,\qquad \chi=p/R,
$$
$$
J=-\frac{np}{3d},\qquad w=h+J.
\tag{4}
$$
则同一实际内部矩阵在基 $(1,v,e)$ 中为
$$
\boxed{
\mathsf A=
\begin{pmatrix}
k&k-R-2t&zJ\\
l&p-k&z(h-2nw)\\
h&w&-p
\end{pmatrix}.}
\tag{5}
$$
为显式核回原零对角，令 $B_{\rm ker}=\mathsf A H_n^{-1}$。其对称条目为
$$
\begin{aligned}
b_{00}&=(R+\chi)/n,\\
b_{01}&=-R(d+2)/(3d)-2\chi,\\
b_{02}&=2n\chi/(3d),\\
b_{11}&=4n\chi+4nR/(3d),\\
b_{12}&=2h-4n^2\chi/(3d),\\
b_{22}&=2\chi/z.
\end{aligned}
\tag{6}
$$
置 $\mathcal U=u^2-u-2zn$，由 (2) 有
$$
ve=z-2znv+ue,\qquad
e^2=z(u-1)+z(1-2nu)v+\mathcal Ue.
\tag{7}
$$
将 (6) 代入，直接得到
$$
b_{00}+2zb_{12}+z(u-1)b_{22}=0,
$$
$$
2b_{01}+b_{11}-4znb_{12}+z(1-2nu)b_{22}=0,
$$
$$
2b_{02}+b_{11}+2ub_{12}+\mathcal U b_{22}=0.
\tag{8}
$$
这三式正是
$(1,v,e)B_{\rm ker}(1,v,e)^{\mathsf T}=0$
在同一原评价代数中的全部三个系数。

因此 (5) 的第一列为 (1)，$H_n\mathsf A$ 对称，且实际三个点的对角全部为零。反向唯一性直接来自三个非零活动权：三个对称无对角边由
$s_i=\sum_{j\ne i}a_jG_{ij}$ 唯一确定，该三元线性系统行列式为非零有理数乘 $ab_{\rm wt}c$。所以 (5) 确是原矩阵，不是另造一个满足部分矩关系的候选。

## 3. 完整 D 块与三个真实 mean 标签

全四点算子及其双线性形式为
$$
\mathsf D=
\begin{pmatrix}
\mathsf A&d(1,-2n/3,0)^{\mathsf T}\\
(2n/3,\mathcal H/6,0)&0
\end{pmatrix},\qquad
H_{\rm full}=H_n\oplus d.
\tag{9}
$$
这里左下行恰为
$\tau_\triangle((1-2nv/3)\,\cdot)$，保全部实际交叉项。真实 $d$ 向量为
$$
d_\triangle=k+d-\frac n3v+he,\qquad d_D=\frac{2n}{3}.
\tag{10}
$$
若 $\varepsilon_i=\tau(G_i^2)$，则原 mean 是
$$
E_i=\varepsilon_i-2(\mathsf Dd_{\rm vec})_i-2d_i^2+4Fd_i.
\tag{11}
$$
本节所有 $E$ 都是 (9)–(11) 的全四点来源。

记
$$
Q_2=F^2-\tfrac12\tau d_{\rm vec}^2+\tfrac18\operatorname{tr}\mathsf D^2
=\tfrac18\tau E,\quad
M_v=\tau_\triangle(vE),\quad M_e=\tau_\triangle(eE).
$$
此前原 $E_D=0$ 已保留。三个带原标签的量定义为
$$
q=24dQ_2,\qquad
m_{\rm src}=\frac{12dn}{R}(M_v-4uQ_2),
$$
$$
j=48n^2M_e-192n^2\mathcal UQ_2.
\tag{12}
$$
写 $E_\triangle=E_0+E_1v+E_2e$，则模原 $E_D$，
$$
8Q_2=nE_0+\tfrac12E_1,\qquad
M_v=\tfrac12(E_0+E_1),\qquad
M_e=-\tfrac12zRE_2.
\tag{13}
$$
所以 (12) 与三个完整原 mean 之间是已付单位上的可逆线性运输；不是只取其投影后遗忘其余 mean。

把 (5)、(9)–(11) 展开，得到
$$
\boxed{q=(4d+1-\omega)p^2+R^2p+\frac{dR^2}{2},}
\tag{14}
$$
$$
\boxed{
m_{\rm src}=(5d+1-\omega)p^2-R(4d-1)p
+dR(d+2-\omega),}
\tag{15}
$$
$$
\boxed{
\begin{aligned}
j={}&3R\mathcal H(p-R)(p+1)\\
&+4\omega[-3(1+4d)p^2+R(7d-4)p+R^2(d+2)]\\
&+4\omega^2(3p^2-R^2).
\end{aligned}}
\tag{16}
$$

给出直接核这些展开的完整矩运算，避免把内部 mean 搬成原 mean。乘 $v$ 的矩阵为
$$
V_{\rm mult}=\begin{pmatrix}0&0&z\\1&1&-2zn\\0&1&u\end{pmatrix},
$$
乘 $e$ 的矩阵是 $V_{\rm mult}^2-V_{\rm mult}$。若
$T=1-2nv/3$，则
$$
\tau_\triangle(v\varepsilon)
=\operatorname{tr}(V_{\rm mult}\mathsf A^2)+d\,\tau_\triangle(vT^2),
$$
$$
\tau_\triangle(e\varepsilon)
=\operatorname{tr}((V_{\rm mult}^2-V_{\rm mult})\mathsf A^2)
+d\,\tau_\triangle(eT^2),
$$
$$
\tau_\triangle(vT^2)=\mathcal H^2/18,\qquad
\tau_\triangle(eT^2)=-2n^2zR/9.
\tag{17}
$$
对任意 $a+bv+ce$，其平方三个所需矩为
$$
\tau_\triangle X^2=na^2+ab+\tfrac12b^2-\tfrac12zRc^2,
$$
$$
\tau_\triangle(vX^2)=\tfrac12(a+b)^2-zRbc-\tfrac12uzRc^2,
$$
$$
\tau_\triangle(eX^2)=-zRac-\tfrac12zRb^2-uzRbc-\tfrac12zR\mathcal Uc^2.
\tag{18}
$$
将 (10) 与实际 $\mathsf Dd_{\rm vec}$ 代入 (17)–(18)，分别给 (15)–(16)；(14) 直接由 $Q_2$ 的全矩阵式得到。所有 $dT$ 和 $d_D$ 的项均保留，(16) 的最后一行特别含 $12\omega^2p^2$。

## 4. 三个 mean 的准确普通因式，不漏误差

令
$$
L=\frac{m_{\rm src}-q}{dR}
=2d+\frac32+\frac{p^2}{R}-2p-\omega,
$$
$$
\Omega=\omega+L,\qquad
\mathcal B=n-R(\chi-1)^2,\qquad
\mathcal C=2\chi^2+1.
\tag{19}
$$
直接有
$$
\Omega=\frac32\mathcal H-\mathcal B.
\tag{20}
$$
由 (14)–(15) 得完整原组合
$$
\boxed{q-p^2L=\frac{R^2}{2}\mathcal C\mathcal B.}
\tag{21}
$$
不是先假设 $L=0$ 再忘掉原误差。

置
$$
A_*=-3(1+4d)p^2+R(7d-4)p+R^2(d+2),\quad
D_*=3p^2-R^2.
$$
因为 (16) 关于 $\omega$ 恰为二次式，精确消去 $L$ 后是
$$
j_*=j+4L(A_*+2\Omega D_*)-4L^2D_*.
\tag{22}
$$
定义
$$
\mathcal E=\mathcal B(3\chi^2-1)-3(3-R)\chi^2
+\frac{1+7R}{2}\chi-\frac{5-R}{2}.
$$
普通展开给
$$
\boxed{j_*=4R^2\mathcal B\mathcal E.}
\tag{23}
$$
(21)–(23) 的每项误差都是 $L$ 的实际多项式倍数。由于 $d,R$ 是旧单位，三个原 mean 理想准确等价于
$$
(L,\ \mathcal B\mathcal C,\ \mathcal B\mathcal E).
\tag{24}
$$
至此尚没有反演 $\mathcal B$ 或只保留某个因式。

## 5. 真实 D 边积恰好支付 B，而非删去其闭面

原完整 $K_4$ 已使
$$
W_D=\prod_{i=A,B,C}G_{iD}
=\prod_i(1-2nv_i/3)
$$
为普通单位。用同一个原点多项式 (2)，在已付 $n$ 逆上直接计算
$$
F_3\!\left(\frac{3}{2n}\right)
=\frac{9\mathcal H}{8n^3}-\frac{3u}{4n^2}.
$$
于是精确原身份是
$$
\boxed{
W_D=\frac{8n^3}{27}F_3\!\left(\frac{3}{2n}\right)
=\frac29\left(\frac32\mathcal H-\omega\right)
=\frac29(\mathcal B+L).}
\tag{25}
$$
特别
$$
1=\frac{2}{9W_D}\mathcal B+\frac{2}{9W_D}L.
\tag{26}
$$
这在原商中直接给 $\mathcal B^{-1}=2/(9W_D)$。这里用的是三个实际原边的共同乘积，不是由一个必要曲线的点集非零临时假设单位。

将 (26) 与 (21)、(23) 相乘，得到完整原普通来源
$$
\mathcal C=0,\qquad \mathcal E=0.
\tag{27}
$$
因此看似可余的 $\mathcal B=0$ 曲线在完整 K4 中早已被真实边积阻止，不需要另跑该曲线，也不留下未处理的 nil 厚度。

## 6. 无选根的唯一二次模型

定义
$$
\mathcal V=(4+6\chi)R-(3+2\chi),\qquad
\mathcal S=17R-9+5\chi.
$$
有两条普通恒等式
$$
4\mathcal E=-\mathcal V+
\mathcal C[-15+11R+12R\chi-3R\mathcal C],
\tag{28}
$$
$$
2\mathcal S=(4-6\chi)\mathcal V-6(1-3R)\mathcal C.
\tag{29}
$$
反向也有
$$
17\mathcal V=(4+6\chi)\mathcal S-15\mathcal C.
\tag{30}
$$
所以 (27) 精确等价于 $(\mathcal C,\mathcal S)$，不用把 $4+6\chi$ 先作未付分母。原商中得到
$$
\boxed{
2\chi^2+1=0,\qquad
R=\frac{9-5\chi}{17},\qquad
d=\frac{8+5\chi}{34},\qquad
n=\frac{26-5\chi}{34}.}
\tag{31}
$$
继而
$$
\omega=\frac{48-21\chi}{34},\qquad
u=\frac{17-4\chi}{9},\qquad
z=\frac{3du}{4n^2},
$$
$$
p=R\chi,\qquad
h=\frac{nR(\chi-1)}{3du}.
\tag{32}
$$
其他参数由 (1)、(4)–(6) 唯一返回。所有恢复分母是非零有理数及先前已付的 $d,n,R,u,z$，没有选择 $2\chi^2+1$ 的其中一个复根，也没有反演其导数来丢掉厚度。

这给的是整个原仿射商中的必要恢复。反向使用 (19)–(30) 也准确返回三条原 mean；但本篇不声称任意二次参数点自动满足全部原节点或全部物理多项式。

## 7. 下一原来源仍必须在此同点完整形成

对 (31)–(32) 的同一实际矩阵 (9)，完整原 $N_B/P$ 仍按
$$
N_B(X)=\tfrac12\tau((d_{\rm vec}-F1)X^2)
-(\tau X)\tau(d_{\rm vec}X)+F(\tau X)^2
+\tfrac14\tau(X\mathsf DX),
$$
$$
P(X)=\tfrac12\tau X^3-\tfrac32(\tau X)\tau X^2+(\tau X)^3
$$
计算。写实际节点系数为 $N_0+N_1v+N_2e$、$P_0+P_1v+P_2e$。同一个原 $m$ 的五个必要来源是
$$
N_0,\quad N_1-N_2,\quad
P_0-2zN_1,\quad
P_1-2(1-2zn)N_1,\quad
P_2-2(u+1)N_1.
\tag{33}
$$
(33) 的变化只有原 $v^3=z+(1-2zn)v+(u+1)e$ 的实际系数，不能继续套特殊 $d=-1/2$ 的 $1-3z$。

如果后续需要一次新的有限返回，它须在同一 $\mathbb Q[\chi]/(2\chi^2+1)$ 中先形成全部实际 mean 与 (33)，保完整 D 交叉项和所有旧单位，再对原标签普通乘回。二次模型的小维数不授权预先试一根或只算任意一个必要式。本篇没有执行，也不提前宣布该最终原商为空。
