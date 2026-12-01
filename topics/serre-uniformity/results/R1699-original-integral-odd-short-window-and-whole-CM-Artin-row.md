# R1699　原两列 CM 总读数的整奇 Fourier 短窗及同一本位 Artin 向量

2026-12-01，全文纸证。沿用 R1693 的全部实际标记、字面 Hasse 提升和 CM 核，并用 R1692 的负列规范。本篇给出原三 CM 总读数的一个整左逆：正列只用原 $q_6$ 的奇槽至 $9m+4$，负列至 $9m-4$。由它直接组成原 $I/pI$ 两行的同一本位向量；不先减任选的全纯参考，也不逐项除 $p$。最后的指定本位向量是否离开全局单位线仍须证明。

## 1. 原两列和同一个尖

记
$$
 p=6k-1\equiv11\pmod {12},\quad m=3k-1,\quad n=k-1,\quad
 \mathsf K=2p^2+2,\quad O=W/p^2W .
 \tag{1}
$$
可先作有限未分歧忠实平坦扩张，使全部既定 tame 常数均在 $W$；没有重选 Weil 或 CM 根。原 Fermat 坐标满足
$$
 B=b^3,\quad X=1-B=s^3,\quad
 \mathcal A=b\widehat P(B),\quad
 D(B)=(BX)^{4k-1}\widehat P(B)^{2p-1}.
 \tag{2}
$$
$\widehat P$ 是 R1693 的字面整多项式，度为 $n$，首系数为单位，且
$\widehat P(1-B)=-\widehat P(B)$ 是整等式。固定 $R=q_6$，$e=\eta^2$ 及 $d_T$ 均取原 Tate 框。R1607 §2 的实际半平移是
$$
 R\longmapsto-R,\qquad b\longleftrightarrow s,\qquad
 e\longmapsto i e.
 \tag{3}
$$
因为 $4\mid\mathsf K$，$e^{\mathsf K}$ 不变，而 $D$ 反号。以下的奇投影 $\mathsf O F=(F(R)-F(-R))/2$ 使用的就是 (3)。

对一个实际输入，R1693 给整全域多项式
$$
 C_+\in O[B]_{\le m},\qquad C_-\in O[B]_{\le m-1}
$$
和精确两列
$$
 F_+=e^{\mathsf K}sD\,C_+(B),\qquad
 F_-=e^{\mathsf K}sb^2D\,C_-(B).
 \tag{4}
$$
这里 $F_++F_-=H_1^{2p}\Theta_{\rm phys}(\Omega)$，不是把任意有界多项式认作 $\mathcal M$ 的输入。特别，三 CM、全部 SS 的允许极及真实三个无穷点都已经在 R1693 的清分母式内保留。

在 R1687.(24) 的深、分离分支，取两个真实 whole 模 $p^2$ 输入，整体乘单位规范为
$$
 \Theta_+=\Theta_{\rm phys}(\mathscr I g)/u_g,\qquad
 \Theta_-=\Theta_{\rm phys}(\mathscr I w)/
                 a_{\ell_0}(\Theta_{\rm phys}(\mathscr I w)).
 \tag{5}
$$
因此 $a_1\Theta_+=1$，$a_{\ell_0}\Theta_-=1$。两个整个输入的 $N,D,G_\star,C_\pm$ 同时按 (5) 运输。其高权列分别为 $F_{\mathsf K}$ 和 $F^{\rm ray}/\mathbf b_{\ell_0}$。原 $t=l,t=l+1,l=1,v_p(c_h)=1$ 等浅分支不据此删除第三端。

## 2. 奇投影的全多项式恒等式

令 $t=s/b$，所以
$$
 B=(1+t^3)^{-1},\qquad X=t^3(1+t^3)^{-1}.
$$
对任意 $C\in O[B]_{\le d}$ 定义
$$
 V_d(z)=(1+z)^dC((1+z)^{-1}),\qquad
 V_d^{\rm rev}(z)=z^dV_d(z^{-1}).
 \tag{6}
$$
它们都是整多项式，且
$C(B)=B^dV_d((1-B)/B)$。由 (3–4) 直接得
$$
 \begin{aligned}
 \mathsf O F_+
   &=P_+(R)S_+(t),&
 P_+&=\frac{e^{\mathsf K}D\,b}{2(1+t^3)^m},&
 S_+&=tV_m(t^3)+V_m^{\rm rev}(t^3),\\
 \mathsf O F_-
   &=P_-(R)S_-(t),&
 P_-&=\frac{e^{\mathsf K}D\,t b^3}{2(1+t^3)^{m-1}},&
 S_-&=V_{m-1}(t^3)+tV_{m-1}^{\rm rev}(t^3).
 \end{aligned}
 \tag{7}
$$
没有在两臂之间另乘一个未定六次单位。正臂的 $t$ 次数为 $1\bmod3$ 的部分恰为 $tV_m(t^3)$；负臂的 $0\bmod3$ 部分恰为 $V_{m-1}(t^3)$。两类次数互不相交，因此任一 $S_\pm$ 已唯一决定其 $C_\pm$。这一步在 $O$ 上成立，不只是剩余向量空间的维数比较。

## 3. 无阶乘分母的整短窗

R1607 的同一个尖有
$$
 b\sim r_\infty R^{-1},\quad s\sim-r_\infty R^{-1},\quad
 B=c^{-1}R^{-3}+\tfrac12+O(R^3),\quad
 r_\infty^3=c^{-1},\quad c^2=-6912 .
 \tag{8}
$$
由此令 $v=R^3,\ u=t+1$，得
$$
 u=\varphi(v)=\frac c3v+O(v^2).
 \tag{9}
$$
$c/3$ 是单位，故 $\varphi$ 在 $O[[v]]$ 有整复合逆 $\chi(u)$。所用的是整幂级数逆，不通过含有 $j!$ 的导数公式。

$e$ 在此尖的阶为 $1/2$。由 $\deg\widehat P=n$，
$$
 \operatorname{ord}_R D=-(2p-1)m,\qquad
 \operatorname{ord}_R(e^{\mathsf K}D)=3m+2.
$$
代入 (7) 得
$$
 P_+(R)=R\,\pi_+(v),\qquad
 P_-(R)=R^2\,\pi_-(v),\qquad
 \pi_\pm\in O[[v]]^\times .
 \tag{10}
$$
各常数沿 (8) 的真实根运输。$\deg S_+\le3m+1$，$\deg S_-\le3m-2$。所以知道 $\mathsf O F_+$ 至 $R^{9m+4}$，或 $\mathsf O F_-$ 至 $R^{9m-4}$，便分别知道
$$
 S_+(t)\bmod(t+1)^{3m+2},\qquad
 S_-(t)\bmod(t+1)^{3m-1}.
$$
由于右边的模数次数已超过其多项式度数，这就是完整多项式。全过程的具体步骤是：

1. 奇槽按给定值填写，全部偶槽填零；
2. 除去 $R$ 或 $R^2$ 及单位 $\pi_\pm(v)$；
3. 代 $v=\chi(t+1)$，保上述完整 Taylor 次数；
4. 按 (7) 取 $t$ 次数 $1$ 或 $0\bmod3$ 的部分；
5. 用 (6) 的整逆式返回 $C(B)$。

平移 $t\leftrightarrow t+1$ 只使用整数二项式系数，其逆也是整的。特别当中间次数超过 $p$ 时仍没有除 $p$ 的步骤。于是两图各有明确的 $O$-线性左逆
$$
 \begin{aligned}
 \mathfrak R_+:\ (a_NF_+)_{N\ {\rm odd}\le9m+4}&\longmapsto C_+,\\
 \mathfrak R_-:\ (a_NF_-)_{N\ {\rm odd}\le9m-4}&\longmapsto C_- .
 \end{aligned}
 \tag{11}
$$
这是完整 $p^2$ 格的左逆。不能把仅有剩余满秩的矩阵任意提升后称为 (11)。在上述构造里，每一步的单位及全部 $p$ 位都由同一个实际 $b,s,e,\widehat P$ 指定。

也可逐列定义它：令 $\epsilon_+=1,\epsilon_-=2$，将唯一的输入 $a_N=1$ 写为 $v^{(N-\epsilon_\pm)/3}$；若该指数不是非负整数则该列为零。乘 $\pi_\pm^{-1}$，代 $\chi(t+1)$ 并按上述截断、投影、(6) 返回，即得该列多项式。这是后面转置系数的有限定义。

## 4. 原三个 CM 的整伴随行

保持 R1693 的完整 $\widehat\Psi_{\hat y}$；尤其其末项 $i=k$、原 $p$ 位二项式权及实际整 $\hat y$ 都不删。令 $b_0=(1-X)^{1/3}$ 为原 CM 支。定义
$$
 \begin{aligned}
 \mathfrak j_+(C)&=\frac1{12d_T^{\mathsf K}}
       \operatorname{CT}_X
       \widehat\Psi_{\hat y}\,
       \frac{b_0^{-2}C(1-X)}{\mathcal A(b_0)^2},\\
 \mathfrak j_-(C)&=\frac1{12d_T^{\mathsf K}}
       \operatorname{CT}_X
       \widehat\Psi_{\hat y}\,
       \frac{C(1-X)}{\mathcal A(b_0)^2}.
 \end{aligned}
 \tag{12}
$$
$\mathcal A(b_0)$ 在 $X=0$ 为单位，所以这是整行，只用 $C(1-X)$ 至 $X^{k-1}$，但为保整性先由 (11) 恢复完整 $C$ 也合法。定义 $\rho_N^\pm\in O$ 为 (11) 的第 $N$ 列代入 (12)。于是有同一原输入的**字面**等式
$$
 \mathcal J_+=\sum_{N\ {\rm odd}\le9m+4}\rho_N^+a_NF_+,\qquad
 \mathcal J_-=\sum_{N\ {\rm odd}\le9m-4}\rho_N^-a_NF_- .
 \tag{13}
$$
所有 $\rho_N^\pm$ 都保到模 $p^2$；一般不能只留其约化再取任意举升。

由 R1693 的三 CM 留数核，$\mathcal J_++\mathcal J_-$ 就是
$-\sum_{\xi^3=1}\operatorname{Res}_{b=\xi}(\nu_+W_++\nu_-W_-)db$。
(12) 的正号来自 $X=1-b^3$ 的负号与外负号相消；三个 CM 的求和只消一次 $dB=3b^2db$ 的三，不再除三或六。因此 (13) 已带原完整 ram、frame 及同一 $12d_T^{\mathsf K}$。它并未把其它 SS 主部或无穷项分别宣布为零，而是用已付全留数恒等式收进此总行。

在 (5) 两输入上，记其首层导数为 $D_\pm$，完整下一位为 $N_\pm$。R1693 给
$$
 N_\pm=-\bar K_\diamond\,\overline{\mathcal J_\pm/p}+G_{\star,\pm}.
 \tag{14}
$$
这里的 $G_\star$ 含原高度二、GH、critical、高 Abel 尾及同一坐标首位，不以 (11) 的次数界截掉。只有在实际共同首根，(5) 两条 whole 输入使 $\mathcal J_\pm\in pO$；这是原限制 $\mathcal J|_{\mathcal M}\in pI$ 的取值，不能用 ambient $R/pR$ 代替。修改 whole 提升所加的 $p\mathcal M$ 在共同根给零；任意 $pP$ 不享有此结论。

## 5. 负列的实际惰素可在同一短窗取到

这一节只改进检测范围，不承担 (14) 的指定值非零。原关系 $qw=g-\eta e$、$\eta\in pW$ 及 $g$ 本原，说明 $w$ 本原。原 ordinary 首中心单射使 $C_-(w)\bmod p\ne0$。因此 (11) 的剩余单射给某个奇 $N\le9m-4$，使负列的 $a_N$ 为单位。

R1689 的线性化 Hecke 递推表明：如果所有不超过此界的惰性好素 $\ell$ 都有 $\mathbf b_\ell=0\bmod p$，则所有奇好 $N$ 在此界内都有 $\mathbf b_N=0\bmod p$；分裂素的切向本来为零，$3,p$ 倍槽亦为零。这与前段矛盾。故可选
$$
                   \ell_0\le9m-4,\qquad \mathbf b_{\ell_0}\in O^\times .
 \tag{15}
$$
该 $\ell_0$ 必惰且不整除 $6p$。若此前已经固定 R1692 的另一个 $\ell_0$，可继续用旧值，以下不要求重选。这里没有从某个 Hecke 行非零推原 $\mathcal J_\pm$ 或楔积非零。

## 6. 不经 companion 的同一本位总向量

用 R1692 的原反圆分两层 $F/F_1/K$、秩一 $O$ 模 $\mathcal A_\lambda$、$L_N$ 和 $L_\circ=L_{\ell_0}$。特别
$$
  a_NF_-=\frac{L_N}{L_\circ},\qquad
  a_NF_+=a_NF_{\mathsf K}
 \tag{16}
$$
对所有奇指标成立；两个原高权 Hasse 因子在此尖为 $1\bmod p^2$。所有外 $\rho_N^\pm$ 线性作用，不再另对它们作 Frobenius。$L_N$ 的全部算术 Frobenius、ideal 选择、odd return 和 Euler 权已在 R1689–92 的同源定义里。

写
$$
 J_{\rm CM}=\sum_{N\ {\rm odd}\le9m+4}\rho_N^+a_NF_{\mathsf K},\qquad
 L_{\rm CM}=\sum_{N\ {\rm odd}\le9m-4}\rho_N^-L_N.
 \tag{17}
$$
由 (13),(16)，$J_{\rm CM}=\mathcal J_+$，$L_{\rm CM}=\mathcal J_-L_\circ$。
在同一真实共同首根和深 whole 支，二者分别属于 $pO,p\mathcal A_\lambda$。取 $x_+,x_-\in\kappa$，并取任一整举 $\hat x_\pm,\widehat K_\diamond$。定义
$$
 \boxed{\quad
 L_{\hat y}(x_+,x_-)=
 \widehat K_\diamond
       \bigl(\hat x_+J_{\rm CM}L_\circ+\hat x_-L_{\rm CM}\bigr)
    -p\,\widehat{x_+G_{\star,+}+x_-G_{\star,-}}\,L_\circ
       \in p\mathcal A_\lambda .
 \quad}
 \tag{18}
$$
其精确值满足
$$
 \boxed{\qquad
 \frac{L_{\hat y}(x_+,x_-)}{pL_\circ}
       =-(x_+N_++x_-N_-)\quad\hbox{于 }\kappa .
 \qquad}
 \tag{19}
$$
证明是将 (14) 代入，所有相位都已随 (5) 的整个输入运输。因为 (17) 两总和本来带 $p$，改变 $\hat x_\pm$ 或 $\widehat K_\diamond$ 的 $p$ 位不影响 (18)；$G_\star$ 的举升也无关。反之，改变 (13) 的实际 $\rho_N^\pm$ 的首 $p$ 位一般会改变 (18)，不允许如此替换。

$L_{\hat y}$ 与 R1692.(7) 在同一 $\mathcal A_\lambda$ 中相等：二者均属于 $p\mathcal A_\lambda$，在由 $L_\circ$ 给出的模 $p$ 坐标上由 (19) 和 R1692.(8) 取同值，而 $p\mathcal A_\lambda$ 是一维 $\kappa$ 模。因此原 $\Theta_H$、$\tau$ 和 regular 校正是通过原全留数/全输入恒等式合并了，未被分别选择为零。新式只用实际两列的整短窗、完整 $G_\star$ 与同一个射线模。

取 $(x_+,x_-)=(-D_-,D_+)$ 得指定楔积的负值。若两个导数均零，分别取 $(1,0),(0,1)$。本篇没有以某个导数作分母，也没有把这两个必要测试当作整个 $\mathcal M$ 的全部测试。R1685 的 $N,D$ 是同一 $\mathbf F_p$ 结构上的张量；(5) 这套未经固定基处理的各个数值只按其标量扩张理解。

## 7. 仍是原处除 $p$，随后才降野层

式(18)的 $/p$ 是在自由模 $\mathcal A_\lambda$ 内求得的唯一
$$
 \delta_{\hat y}=L_{\hat y}/p\bmod p.
$$
不能对 (17) 的单个 $L_N$ 或单个 Fourier 项除 $p$。尤其模 $p$ 的首层相消并不容许忽略 Teich 求和的 carry。

具体取法可完全沿 R1692.(4),(9)：在唯一 $p$ 位的局部主单位有限呈示内解 $p[u]=L_{\hat y}$，再取
$u'=N_{F/F_1}(u)\bmod p$。这是范数同构
$\mathcal A_\lambda/p\simeq
e_\lambda U^1_{F_1,v}/\operatorname{loc}e_\lambda\mathcal O_{F_1}^\times$
中的指定向量，不是先取范数再除野层次数。代表之间的差正是同一个全局单位线。令 $v_\lambda$ 为 R1692 的本原全局单位投影，$u_\circ'$ 为 $L_\circ$ 的同一局部代表，则
$$
 -(x_+N_++x_-N_-)
 =
 \frac{\det(\log v_\lambda,\log u')}
      {\det(\log v_\lambda,\log u_\circ')}.
 \tag{20}
$$
两个对数在同一有向 tame 平面计算，分母为单位。若 $a=(p+1)/3$，每个主单位的对数只需
$\sum_{j=1}^{a}(-1)^{j+1}(u-1)^j/j\bmod\mathfrak p^{a+1}$；
这是 R1692 已付的实际 tame 短窗，所有 $j$ 都是 $p$ 单位。

固定权四对偶的晶体有限向量 $\xi_f$ 与全局单位线线性无关。因此 (20) 的分子非零等价于这一个具体 $u'$ 在 $\xi_f$ 方向的系数非零。式(17–18)已经指定该向量，包括整个首 $p$ CM 权、所有高 $G_\star$ 和实际 whole 来源；它不是任意可换的局部单位。尚不能由 $\xi_f$ 自身的配对是单位推这里的系数是单位。后续需要计算 (18) 在 (20) 两坐标中的实际值，或给出该具体向量落在固定晶体轴而且本原的有源证明。

全文未运行数学程序。

## 独立审校

O1 全文独审，root 全文复核并重读 R1607 §2 的原尖、半平移与根常数。字面 $\widehat P(1-B)=-\widehat P(B)$ 来自 R1693 每项的奇次 $(1-2B)$，不是把模 $p$ 反射任意提升。root 独核 $e^{\mathsf K}D$ 阶 $3m+2$、两外因子阶 $1,2$、完整次数界与全部偶槽置零后的整左逆。虽中间 Taylor 次数越过 $p$，所用整数平移及单位复合逆不含阶乘除数；仅在真输入上需要左逆，未宣称每个奇槽向量可实现。

原三 CM 的一次三倍与正号、整个 $\rho$ 的首 $p$ 位、$3,p$ 倍槽、全部 $G_\star$ 及 $I$ 内总可除性均保留。式(18–19)直接逐符号回代，原 $\mathcal A_\lambda$ 的自由性使其确与 R1692 的向量相等；此等式不构成指定分子的非零证明。惰素检测改进只作检测使用，未据此替代共同根的测试。全文纸证，无数学程序。
