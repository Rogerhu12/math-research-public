# R1334　实际 Fourier–Padé 分母的两个有限 Cauchy 矩阵铅笔及唯一剩余范数

2026-11-29。**已证明。** 保留 R1333 的 $p=6k-1,\ N=k-1,\ m=3k-1$，$c=a^{p+1}$（$a^3=-v^2$）、$\rho^3=-v^2$。$G(0,w)=w\,\mathsf Q(x)$，$x=-w^3/v^2$，其中 $\mathsf Q$ 正是 R1137(T48–49) 指定分母。用以下三组整数在 $\mathbf F_p$ 的像，均按自然递增序：
$$
 I_0=\{3,6,\ldots,3k-3\},\quad
 I_1=\{1,4,\ldots,3k-2\},\quad
 I_2=\{2,5,\ldots,3k-1\}.
$$
$C_{ij}$ 行列分别由 $s\in I_i,t\in I_j$ 标记，元为 $1/(s+t)$。两标号之和在 $2,\ldots,p-1$，没有零分母。定义实际 $N$ 阶对称矩阵
$$
 B=C_{02}C_{22}^{-1}C_{20},\qquad
 A=C_{01}C_{11}^{-1}C_{10}.
$$
$C_{11},C_{22}$ 是方形 Cauchy 矩阵，行列式均为单位。本篇的 $B$ 为有限矩阵，另于 R1330 的原曲线判别多项式。

## 1. 原多项式整归一及精确两行

用 R1333.8 的 $D_m(0)$，置
$$
 K=\frac{(-1)^{N+1}c^{m-1}\rho^{m(m-1)+1}
                 \det C_{11}\det C_{22}}{D_m(0)}\ne0 .
$$
则有整个原分母的准确行列式
$$
 \boxed{\mathsf Q(x)=K\det(B-xA).}\tag{1334.1}
$$
确实 R1333 的 $D_0(w)$ 使用自然行、列 $1,\ldots,m$。其第 $r,i$ 元去除行 $\rho^r$、列 $\rho^i$ 及每行常数 $c/\rho^2$ 后，是 $1/(r+i)$ 乘以 $0,t,1$，依 $r+i\bmod3$ 是 $0,1,2$，其中 $t=-\rho w/c$。同时按三组重排两轴，不改行列式号，得
$$
\begin{pmatrix}
0&t C_{01}&C_{02}\\
t C_{10}&C_{11}&0\\
C_{20}&0&t C_{22}
\end{pmatrix}.
$$
在 $t\ne0$ 作两块 Schur 消元，行列式为
$(-1)^N t^{k-N}\det C_{11}\det C_{22}\det(B+t^3 A)$。因为 $k-N=1$，这是多项式恒等；最外行列尺度乘积为 $c^m\rho^{m(m-1)}$。又 $c^3=v^4$，故 $t^3=w^3/v^2=-x$。将 $g_0=D_0/D_m(0)$ 除 $w$ 即得 (1334.1)。$\rho$ 的最终指数是三的倍数，未选定任意立方相位来判断非零。

R1137(T49) 还给
$$
e=-2vK\det B,\qquad
10ve+\delta^2K_4=96v^2K\,\mathrm{tr}(\operatorname{adj}(B) A).
\tag{1334.2}
$$
右端导数使用 $\partial_x\det(B-xA)|_0=-\mathrm{tr}(\operatorname{adj}(B)A)$，对奇异 $B$ 也成立。因此 $d$ 精确等于 (1334.1) 在零的重数。未假设 $A$ 或 $B$ 一定可逆。

若要逐元读取，对 $j=1,2$ 置 $b_j(X)=\prod_{i\in I_j}(X-i)/(X+i)$。则相应矩阵 $C_{0j}C_{jj}^{-1}C_{j0}$ 的 $(s,t)$ 元为
$$
 \frac{1-b_j(s)b_j(t)}{s+t}.\tag{1334.3}
$$
作为 $s$ 的有理式，$1/(s+t)$ 与已减去的 Cauchy 插值差在各 $s\in I_j$ 为零；它的极仅在 $-t$ 和 $-I_j$，无穷趋零。清分母后由次数界可知差为 $c(t)b_j(s)/(s+t)$；在 $s=-t$ 取留数，$b_j(-t)=1/b_j(t)$，得 $c(t)=b_j(t)$。这里只在 $t\in I_0$ 应用，所有上述实节点互异。

## 2. 零谱的一维真实输入

令 $f(X)=\prod_{s\in I_0}(X-s)/\prod_{j\in I_2}(X+j)$，并取实际的规范留数 $\xi_j=\mathrm{Res}_{X=-j} f(X)dX$。$f$ 无多项式部分，故 $f(i)=\sum_j\xi_j/(i+j)$。由 $f$ 的零点，$\xi$ 生成 $\ker C_{02}$：$C_{02}$ 的秩 $N$ 来自任一 $N$ 列的方形 Cauchy 子式。取 $\theta^\mathsf t\xi=1$，置 $H$ 为上 $N$ 行是 $C_{02}$、末行是 $\theta^\mathsf t$ 的 $k$ 阶矩阵。$H$ 可逆，且 $H^{-1}e_k=\xi$。由 $\widetilde B=HC_{22}^{-1}H^\mathsf t$ 有
$$
\det B=\frac{(\det H)^2}{\det C_{22}}\,\xi^\mathsf t C_{22}\xi .
\tag{1334.4}
$$
这是因为 $\widetilde B$ 左上块为 $B$，其逆的末对角元为右端二次型。$\det H$ 与符合条件的末行选择无关，因两选择之差属于 $C_{02}$ 行空间。

若 $e=0$，(1334.2–4) 给 $\xi^\mathsf t C_{22}\xi=0$。存在唯一非零的 $u\in k^{I_0}$ 满足
$$
                  C_{20}u=C_{22}\xi.\tag{1334.5}
$$
确实 $C_{20}$ 的像是 $\xi$ 的普通行配对零空间，右端满足该相容条件且非零。$u$ 生成 $\ker B$，因为 $Bu=0$，而对任一核向量 $s$，$C_{22}^{-1}C_{20}s$ 必属 $\ker C_{02}$，且这两个纵向矩阵的合成单射。更准确地，
$$
\operatorname{adj}(B)=-\frac{(\det H)^2}{\det C_{22}}\;uu^\mathsf t .
\tag{1334.6}
$$
例如 $\widetilde B^{-1}e_k=(u,0)^\mathsf t$ 由 (1334.5) 得。左上块的每个余伴元素按 Jacobi 互补子式，是 $\det\widetilde B$ 乘相应的二阶逆子式，即 $(\widetilde B^{-1})_{kk}(\widetilde B^{-1})_{ij}-(\widetilde B^{-1})_{ik}(\widetilde B^{-1})_{kj}=-u_i u_j$。故担负第四原始输入的是
$$
 \boxed{\quad
 K_4=-\frac{96v^2 K(\det H)^2}{\delta^2\det C_{22}}\;u^\mathsf t A u
       \quad(e=0).\quad}\tag{1334.7}
$$
这个矩阵在有限域上未赋正定性。

## 3. 有限平方节点和全部插值数值

对 $j=0,1,2$ 写 $F_j(Y)=\prod_{i\in I_j}(Y-i^2)$。$1,\ldots,m$ 各是 $\mathbf F_p^\times/\{\pm1\}$ 的不同代表，故
$$
                  F_0(Y)F_1(Y)F_2(Y)=Y^m-1 .
$$
令 $Q_2(X)=\prod_{j\in I_2}(X-j)$、$P_0(X)=\prod_{i\in I_0}(X+i)$。核向量的显式二次权为
$$
 \omega_j=\xi_j f(j)
  =\frac{F_0(j^2)}{2j F_2'(j^2)},\qquad
 \xi^\mathsf t C_{22}\xi=\sum_{j\in I_2}\omega_j
   =\frac1{2m}\sum_{i=1}^m i\,F_0(i^2)^2F_1(i^2).
\tag{1334.8}
$$
前式由 $\xi_j=P_0(j)/Q_2'(j)$ 以及 $f(j)$ 的完整有序积直接相乘。在 $j^2$ 处微分三个平方因子的乘积，得 $F_2'(j^2)F_0(j^2)F_1(j^2)=m/j^2$，所以可将求和延至 $1,\ldots,m$，另外两组的项分别有已列零因子。

在 $e=0$ 条件下，(1334.5) 中 $u$ 的所有读数可不解线性系统。置
$$
 g(X)=\frac{Q_2(X)}{P_0(X)}\sum_{j\in I_2}\frac{\omega_j}{X-j}.
 \tag{1334.9}
$$
由于 $\sum\omega_j=0$，分子次数小于 $N$，且在 $j\in I_2$ 的极被 $Q_2$ 消去，有 $g(j)=Q_2'(j)\omega_j/P_0(j)=f(j)$。因此 $g(X)=\sum_{i\in I_0}u_i/(X+i)$，其中 $u_i$ 就是 (1334.5) 的指定向量。特别令 $z=(g(j))_{j\in I_1}$，则 $u^\mathsf t A u=z^\mathsf t C_{11}^{-1}z$。这是一条在两个互不相交节点组上的有限有理插值；可由 $C_{10}$ 的单射性得 $z\ne0$。其二次值是否在所有 $p$ 下为单位仍待证明。全文为纸面证明。