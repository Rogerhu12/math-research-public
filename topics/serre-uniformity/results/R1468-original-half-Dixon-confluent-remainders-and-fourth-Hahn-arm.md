# R1468　原双标记半 Dixon 余式、Hahn 整臂及三参数平移的有限末项

日期：2026-11-30。会话：Astra-serre-24b8836b-20261126；o1_theta_resume。

**已证明以下原对象恒等式及其全部边界。** 原 $e,K_4$ 的共同零尚未排除，Serre 主目标仍 OPEN。

取 $p=6k-1>37,\ N=k-1,\ n=2k-1,\ m=3k-1$；所有未说明的系数在 $\mathbf F_p$ 中。原 $\Gamma=(2v)^{2k},\ v^2=-108,\ D=d/\omega,\ D\Psi=\delta$ 沿 R1061。R1194 (1194.19)、(HA.1–3) 已付原 Hahn 向量、短平方范数、两个半和在标记点的尺度；R1301.2 已付 $q_N(0),q_N'(0)$ 到两个原 jet 的尺度。以下建立两个具有不同节点重数的多项式余式。它们是同一对称三参数有限和的两条直线限制，第一线还在 $O$ 检测原 $U^m$ 的最小缺口，第二线给第四槽的整段平方值。最后付任意两参数反向平移的完整端项。

## 1. 两条线的真实有限矩阵

对 $b=N$ 或 $b=n$，置 $s=2n-b$（分别为 $m,n$）。对整数 $0\le i\le N$ 置 $\theta_i=i(b-i)$，并定义
$$
 \chi_b(u)=\prod_{i=0}^N(u-\theta_i),\qquad
 H_s(u)=\frac{\prod_{j=1}^s(u+j(b+j))}{(s!)^2},\qquad
 Z_b(u)=\operatorname{rem}_{\chi_b}H_s(u).
$$
定义下二对角 $(N+1)$ 阶矩阵 $J_b$，主对角 $\theta_i$，下邻项 $(J_b)_{i,i-1}=i^2$。$e_0,J_be_0,\ldots,J_b^Ne_0$ 的相继新格是 $(i!)^2$，故极小多项式是 $\chi_b$。$b=N$ 时每个不同的 $i,N-i$ 给同一本征值上的一个长度二块，$N$ 偶时中央为单块；除此无碰撞，因为 $\theta_i-\theta_j=(i-j)(b-i-j)$ 且整数范围小于 $p$。$b=n$ 的本段各点全互异。

对 $0\le t\le s$ 以同一 $b$ 定义 $H_t$，全矩阵元为
$$
 (H_t(J_b))_{ij}=\binom ij\binom{t+j}j\binom{b+t-i}{b-j}\quad(i\ge j),
 \qquad (H_t(J_b))_{ij}=0\quad(i<j).
 \tag{1}
$$
取二项式越界为零。$t=0$ 是单位阵。由 $(t+1)^2H_{t+1}=(u+(t+1)(b+t+1))H_t$，行 $i$ 两项的系数是 $(t+i+1)(b+t-i+1)$ 和 $i^2$。在两项都存在时，除以右侧所求二项式积后，其和为
$$
 \frac{t+1}{t+j+1}\{(t+i+1)(t+1-i+j)+i(i-j)\}=(t+1)^2.
$$
在 $i=j$ 后项为零，在 $i=j+t+1$ 前项为零，代不含分母的相邻二项式式子即得同值；更远两项都零。最大阶乘参数 $b+s=2n<p$。由下二对角回代，$(u-J_b)^{-1}_{Ni}=(N!/i!)^2/\prod_{j=i}^N(u-\theta_j)$。对任意次数至多 $N$ 的多项式 $Z$，$e_N^\top\{Z(u)-Z(J_b)\}(u-J_b)^{-1}e_0=0$，因差商在 $J_b$ 中次数 $<N$。故
$$
 \frac{Z_b(u)}{\chi_b(u)}=\frac{e_N^\top (u-J_b)^{-1}H_s(J_b)e_0}{(N!)^2},
 \qquad
 Z_b(u)=\sum_{i=0}^N\binom{2n-i}b \frac{\prod_{j<i}(u-\theta_j)}{(i!)^2}. \tag{2}
$$
这是真正整角有理式，反除 $u-\theta_i$ 只在有理函数域进行。

写 $d_*= -2n=4/3$ 于底域，置
$$
 \mathcal U(A,B,C)=\sum_{i=0}^N\frac{(A)_i(B)_i(C)_i}{(d_*)_i(i!)^2},
 \qquad A+B+C=d_* .
$$
对 $u=\xi(-b-\xi)$ 有 $u-\theta_j=(\xi+j)(-b-\xi+j)$，而 $\binom{2n-i}b/\binom{2n}b=(-s)_i/(-2n)_i$。所以
$$
 \frac{Z_b(\xi(-b-\xi))}{\binom{2n}b}
       =\mathcal U(\xi,-b-\xi,-s).                                  \tag{3}
$$
特别交换三个上参数确实保持整和。交换后直线参数 $u$ 一般改变。

## 2. 合流线上的半 Dixon 与原 $O$ 端

置
$$
 \mathfrak D(\xi)=\sum_{j=0}^N
 \frac{(-n)_j(\xi)_j(-N-\xi)_j}{j!(1-n-\xi)_j(1-n+N+\xi)_j},
 \quad d(\xi)=(1-n-\xi)_N(1-n+N+\xi)_N,\quad
 \Omega=\frac{(2N)!N!}{(1/2)_N}.
$$
则有完整恒等
$$
 d(\xi)\mathfrak D(\xi)=\Omega Z_N(\xi(-N-\xi)).                    \tag{4}
$$
左边先整体清母，关于 $\xi,-N-\xi$ 对称，是 $u=\xi(-N-\xi)$ 的次数至多 $N$ 的多项式。现保留每个重节点的导数。写 $\xi=-r,\ -N-\xi=-l,\ r+l=N$。先将两上参数独立记为 $x,y$，保住对应的两下参数与 $d$；在 $y=-l$ 时整和真终止于 $l$。有限 Dixon 给
$$
 {}_3F_2(a,x,-l;1+a-x,1+a+l;1)
 =\frac{(1+a)_l(1+a/2-x)_l}{(1+a/2)_l(1+a-x)_l},
 \qquad a=-n .
$$
可先以普通 $a$ 作有限恒等再专化（DLMF 16.4.4）。在所取点分母 $1-n+r=-2N+r$ 的 $N$ 个因子到 $-l-1$ 为止，另一个与之对称，$1-n/2=1/2-N$ 的用到因子也非零。乘回 $d$ 后，值为 $\Omega b_r b_l,\ b_j=(1/2)_j/j!$：具体 $(1-n+l)_N=(-1)^N(N+r)!/r!$，$(1-n+r+l)_r=(-1)^rN!/l!$，$(1-n)_l=(-1)^l(2N)!/(N+r)!$，最后半整数之比为 $(1/2)_r(1/2)_l/(1/2)_N$。保持 $y=-l$ 求 $x$ 对数导数，包括前因子，给 $h_N^{\rm har}+2h_{2l}^{\rm har}-2h_l^{\rm har}$，其中 $h_j^{\rm har}=\sum_{i=1}^j1/i$。这是 $-\sum_{i=l}^{N-1}1/(1-n+r+i)-\sum_{i=0}^{l-1}1/(1-n/2+r+i)$。交换两参数再作差，沿原直线的对数导数为 $2(h_{2l}^{\rm har}-h_l^{\rm har}-h_{2r}^{\rm har}+h_r^{\rm har})$。

另一方面 $H_m(u)=g(-\xi)g(N+\xi),\ g(t)=\binom{m+t}{m}$ 为多项式。$g(j)=b_j$，且 $g'(j)/g(j)=h_{m+j}^{\rm har}-h_j^{\rm har}=h_m^{\rm har}+2h_{2j}^{\rm har}-2h_j^{\rm har}$，因 $m=-1/2$。因此差 $d\mathfrak D-\Omega H_m$ 在全部 $-r$ 的值和一导同时为零；$\chi_N(u)=(-1)^{N+1}\prod_{r=0}^N(\xi+r)^2$，故所得同余恰为关于 $u$ 的 (4)。中央若只有一个 $u$ 节点，变换的二次分歧已自动给 $\xi$ 的二阶因子。

原 $e=\delta A_N$，R1061.36 给
$$
 A_N=-\frac v3\,(-v^2)^N
 \frac{N!(4/3)_N}{(5/3)_N(7/6)_N}\,\mathfrak D(2/3).
$$
在合流线上此点 $u_e=(2/3)(1/6)=1/9$。另一个是真实 $O$ 端：令 $S_i(\lambda)$ 满足模常数 $U^i=S_i(D^2)U$，$S_1=1,S_2=\lambda/6$。由 $D^2U^i=2i(2i+1)U^{i+1}+4v^2i(i-1)U^{i-2}$ 递推到 $i=m$。该段反除的 $i,2i+1$ 都为单位。令 $A_j^\circ=S_{3j+1}(0)=(-v^2)^j(2/3)_j/(7/6)_j$，$B_j=S'_{3j+2}(0), h_j=(-v^2)^j j!/(3/2)_j$。直接递推给
$$
 B_0=1/6,\quad
 B_j=\frac{A_j^\circ}{2(3j+1)(6j+3)}-\frac{6jv^2}{6j+3}B_{j-1}.
$$
将首项及每步 $6B_j/h_j$ 的增量相加，得到
$$
 S'_m(0)=\frac{h_N}{6}\mathfrak D(1/2),\qquad u_O=(1/2)(1/3)=1/6 .
 \tag{5}
$$
两标记的 $d(\xi)$ 均为单位（分母参数是 $1,3/2$ 或 $7/6,4/3$）。$S_m(0)=0$ 由三步合同类给出，且 $D^{p-1}U=\delta\ne0,\ D^p=0$。所以 (5) 为单位恰当 $U^m$ 的最高非零导数阶为 $p-3$，即 $O$ 缺口取最小值二；常数差不影响这个检验。此第二标记的来源是 $D^2$ 的 $O$ 链。

## 3. 简单节点线给原两槽

R1194 (HA.1–2) 的整奇 Hahn 多项式 $v_H(a)$ 及其原规范为
$$
 \frac{v_H(a)}a=K\sum_{j=0}^N
 \frac{(2/3)_j(1/3+a/3)_j(1/3-a/3)_j}{(4/3)_j(j!)^2},\qquad
 K=\frac{(-1)^{N+1}(4/3)_N(N!)^2}{3n!(2/3)_N}.
$$
由 (3)，
$$
 v_H(a)=\frac{Ka}{\binom{2n}n}Z_n((1-a^2)/9).
$$
在 $a=-1/2$ 给 $u=1/12$。此时 (3) 的三个上参数恰是上一节 $u_e$ 处的 $\{1/6,1/2,2/3\}$。对 $i=0,\ldots,n$，原 $q_i(0)=v_H(3i+2)$ 见 R1194.12。置 $c=n^2/4=1/9,\ C_*=K/\binom{2n}n,\ u_r=-r(n+r)=c-(2k-r)^2$。于是
$$
 e=\frac{\delta\Gamma C_*}{4v} Z_n(u_k),\qquad
 e=0\ \Longrightarrow\
 K_4=\frac{3\delta^2\Gamma C_*^2}
 {2v^2(3N)(3N+1)q_{N-1}(0)}
       \sum_{r=1}^{k-1}(3r-1)Z_n(u_r)^2 .                           \tag{6}
$$
确实以 $r=i+1$ 有 $3i+2=3r-1$；R1194.19 将 $\sum_{i<N}q_i(0)^2/(3i+2)$ 读为 $-(3N)(3N+1)q_{N-1}(0)q_N'(0)$。再用 R1301.2。假 $e=0$ 时 $q_{N-1}(0)$ 为单位，否则相邻两零沿原三对角会迫 $q_0(0)=0$。此处用的真正第四行是 (6) 的平方段，未用 (5) 或把形状导数认成谱导数。

两个因子的根分割全部半格。在 $\chi_n$ 的节点，$i(n-i)=c-(2k+i)^2,\ 0\le i\le N$，对应 $2k\le s'\le m$ 的 $c-s'^2$。原 $H_n$ 的根 $u_r$、$1\le r\le n$，给 $1\le s'\le n$。这些平方都不同，且恰为 $\mathbf F_p^\times$ 的所有平方。故
$$
 (n!)^2\chi_n(u) H_n(u)=(u-c)^m-(-1)^m.                            \tag{7}
$$
原第四和在这张半格上是 $-3\sum_{s'=k+1}^{2k-1}s' Z_n(c-s'^2)^2$。在 $i$ 节点，
$$
 Z_n(\theta_i)=\binom{n+i}i\binom{2n-i}{n-i}
 =\frac{(-1)^{n+i}\binom ni}{(n!)^3(n+1+i)},\qquad
 \chi'_n(\theta_i)=\frac{(-1)^{N-i}i!(n-i)!}{n-2i}.
$$
前式用 $(n+i)+(2n-i)=p-2$ 的 Wilson；后式分别乘 $j\ne i$ 的 $(i-j)(n-i-j)$。又 $(n-2i)/(n+1+i)=-2$，所以
$$
 \frac{Z_n(u)}{\chi_n(u)}
 =-\frac{2(-1)^k}{(n!)^4}\sum_{i=0}^N\frac{\binom ni^2}{u-i(n-i)}.
 \tag{8}
$$
用 $t$ 与 $n-t$ 配对，等价于
$$
 \sum_{i=0}^n\frac{\binom ni^2}{t-i}
  =(n!)^4\frac{(t+2k)Z_n(t(n-t))}{t^{\underline{n+1}}}.
$$
两侧各极的留数或 (8) 的成对展开均给同一尺度。

平方段还有保全部高次数的读法。把 $Z_n(u)^2=\sum_{j=0}^{2N} c_j\prod_{h<j}(u-h(n-h))$ 写在首一 Newton 基中，高格即使节点重复也按多项式基保留。置 $G_j(r)=(r)_j(-n-r)_j$。直接乘相邻比清分母给
$$
 \Delta_r[(r-1)(r+n-j)G_j(r)]=(j+1)(2r+n)G_j(r).
$$
于 $1,\ldots,k-1$ 求和，下边有 $r-1=0$，上边为 $(k-1)(k+n-j)G_j(k)$。当 $e=0$ 时 $\sum c_jG_j(k)=Z_n(u_k)^2=0$，故
$$
 \sum_{r=1}^{k-1}(2r+n) Z_n(u_r)^2
  =(k-1)(k+n+1)\sum_{j=0}^{2N}\frac{c_jG_j(k)}{j+1}.
$$
全部 $j+1<p$。这仍是同一第四读数。

## 4. 对称参数面的整平移

在 $A+B+C=d_*$ 上有不需反除奇点的多项式恒等
$$
\begin{aligned}
 &A(A+C)(B-1)\,\mathcal U(A+1,B-1,C)
   -A^2(B+C-1)\,\mathcal U(A,B,C)\\
 &\hspace{12mm}
 =\frac{(B-A-1)(A)_{N+1}(B)_N(C)_{N+1}}{(d_*)_N(N!)^2}.
\end{aligned}                                                       \tag{9}
$$
对一般参数以 $t_i$ 记 (3) 的第 $i$ 项，移位与原项之比为 $(A+i)(B-1)/(A(B+i-1))$。减去 $R=A(B+C-1)/((A+C)(B-1))$ 后所得差乘 $t_i$ 是 $\Delta_i(g_it_i)$，其中
$$
 g_i=\frac{(B-A-1)i^2(d_*+i-1)}{A(A+C)(B-1)(B+i-1)} .
$$
核算只需 $(A+i)(C+i)(B-1+i)-i^2(d_*+i-1)$ 的三次与二次项均消。首端 $g_0=0$，末端严格是 $g_{N+1}t_{N+1}$，相消全部公共因子即得 (9)。先在有理函数域核对，再清母给所有特化；坐落零因子时只读取完整 (9)。对三个参数作任意置换可用同式。尤其 $C=-n,A=r,B=-n-r$ 是 (6) 的实际整臂，沿其他两方向的移动也有显示的末端项。文中未由整圆分裂、邻节点单位或三个上参数的对称性推出 (6) 的短段非零。全文为纸证。

来源：[R1061](R1061-actual-genus-two-etale-cover-and-original-three-torsion-Petri-point.md) §14；[R1194](R1194-original-Dixon-Hahn-extension-and-exact-kernel-norm.md) §§4、6、9.10；[R1301](R1301-original-Fermat-full-spectrum-central-resonance-and-character-intertwiners.md)；[DLMF 16.4.4（终止 Dixon 的专化）](https://dlmf.nist.gov/16.4.E4)。
