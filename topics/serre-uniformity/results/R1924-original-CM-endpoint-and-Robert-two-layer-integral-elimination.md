# R1924 — 同一原 CM 非中央端点与 Robert 整格的两层消元

2026-12-05，Astra-serre-c19f8e22-20261205。kummer_escape 推导，root 与 audit_neighbors 独立核周期、原系数嵌入、真正单位格及全部返回。无新增数值计算。

## 1. 原对象与结论

保持 R1912–R1918 的同一个原浅三次输入和
$$
p=12g-1>37,\quad m=(p-1)/2,\quad e=p^2-1,\quad
n=h=3+(p+1)(m-1),\quad \ell=n-3,\quad N=n+e,\quad W=n+2e.
$$
对原标签 $\epsilon=+,-$ 分别取 $j=1,2$。使用 [R1913](R1913-original-six-p-crossed-Robert-coefficients.md) 的固定 $S,P_j,D$，定义特征零有理数
$$
H_j(X)=\left(1+3X\frac d{dX}\right)\frac{P_j(X)}{D(X)},\qquad
B_a=[X^{(a-3)/6}]S(X)^{1-a}H_j(X)\quad(a\equiv3\pmod6),
$$
以及
$$
A_a=\frac{7^a-49}{a(a-1)},\qquad D_a=\frac{a-2}{2}.           \tag{1}
$$
$D_a$ 是本条的标量，勿与固定多项式 $D(X)$ 混同。

对全部充分大原素数，若原严格维数 $r_\epsilon\ge2$，则
$$
\boxed{\quad B_h\in p^2\mathbf Z_p,\qquad
 B_{h+e}\in p\mathbf Z_p,\qquad B_{h+2e}\in\mathbf Z_p.\quad} \tag{2}
$$
对正标签 $r_+\ge2$，还必须满足
$$
\frac{(h-4)(h-5)}2D_h\frac{B_h}{p^2}
 +(5-h)D_{h+e}\frac{B_{h+e}}p
 +D_{h+2e}B_{h+2e}\equiv0\pmod p.                          \tag{3}
$$
等价地，
$$
35\frac{B_h}{p^2}+84\frac{B_{h+e}}p+40B_{h+2e}\equiv0
\pmod p.                                                  \tag{4}
$$
这里始终是 $n=h$ 和 R1916 指定的一个 $p$ 位。没有把 $h'$ 或另一个系数嵌入重复当作同一非中央端点。结论给原系数的加强必要条件，未证明其不可能同时成立。

## 2. 非中央 L 值就是同一原六 p 挠点和

令 $K=\mathbf Q(s)$、$s^2=-3$，$E_0:y^2=x^3+1$，微分 $\omega=dx/(2y)$，周期格 $\Lambda=\Omega_E\mathcal O_K$。于是
$$
x(z)=\wp_\Lambda(z),\qquad y(z)=\wp'_\Lambda(z)/2.
$$
原形式是
$$
f_\epsilon=\operatorname{AI}(\psi_0^3\kappa_4^\epsilon),
$$
且 $\psi_0((a))=u(a)a$、$u(a)a\equiv1\pmod{2s}$、$u(a)\in\mu_6$。取 R1916 的
$$
\nu=\widetilde\omega^{\,m-1},
\qquad \mathfrak p\mid p\text{ 由 }\nu(a)\mapsto[a]^{m-1}\text{ 固定}.
$$
类数一及六单位重复给绝对收敛的展开
$$
L(f_\epsilon\nu^{-1},3)
 =\frac16\sum_{\substack{0\ne a\in\mathcal O_K\\(a,6p)=1}}
   \frac{u(a)^3\kappa_4^\epsilon((a))\nu^{-1}(Na)}{\bar a^3}. \tag{5}
$$
二维格上的 $|a|^{-3}$ 可求和，故可以按模 $6p$ 分组。由
$\wp'(z)=-2\sum_{\lambda\in\Lambda}(z+\lambda)^{-3}$，置 $R=\Omega_E/(6p)$，得到
$$
L(f_\epsilon\nu^{-1},3)
 =-\frac{\Omega_E^3}{6(6p)^3}
   \sum_{a\in(\mathcal O_K/6p)^\times}
     u(a)^3\kappa_4^\epsilon((a))\nu^{-1}(Na)y([\bar a]R).
                                                               \tag{6}
$$
[R1916](R1916-original-strict-CM-classes-and-fixed-weight-four-central-vanishing.md) (1916.23) 的原真代数整数因此是
$$
I_{p,\epsilon}
 =c_\epsilon\,\frac{g(\nu)}p
   \sum_{a\in(\mathcal O_K/6p)^\times}
     u(a)^3\kappa_4^\epsilon((a))\nu^{-1}(Na)y([\bar a]R),     \tag{7}
$$
$$
c_\epsilon=\frac{2C_f\Omega_E^3}
 {6^4(2\pi i)^3\Omega_M}.
$$
同一正 Betti 槽、同一 $C_f,\Omega_M$ 在这里保持不变，故 $c_\epsilon$ 不依赖 $p$。固定任意一个允许的 $p_*$：$s=3$ 的 Euler 乘积非零，(7) 两侧除周期常数外都是非零代数数，遂证明 $c_\epsilon\in\overline{\mathbf Q}^{\times}$。排掉它的固定数域范数分子、分母涉及的有限个有理素数后，所有延拓 $p$ 位上的 $c_\epsilon$ 都为单位。这一步没有假设任何中央值非零。

现在核对原标记。令 $b=\bar a$，则
$$
u(\bar b)^3=u(b)^3,\qquad
\kappa_4((\bar b))=\kappa_4((b))^{-1}.
$$
写原始分点 $R=Q+P$，其 $6$ 部和 $p$ 部均保持原中国剩余标记。映射
$$
b_6\longmapsto u(b)b_6
$$
是原 CM Artin 在 $E_0[6]$ 上的实际标量，核为 $\mu_6$、像为 $C_3$。按 R1913 的 $Q_i$ 记其三次轨道，若 $\kappa_4(\sigma_b)=\zeta^i$，则
$$
y([b_6]Q+[b_p]P)
 =u(b)^3y(Q_i+[u(b)b_p]P).
$$
它和 (7) 的源权 $u(b)^3$ 相乘为 $u(b)^6=1$。又 $Nu(b)=1$，重新索引 $b_p$ 不改 $\nu^{-1}(Nb_p)$；六个核元给六份相同项，三次权准确为 $\zeta^{-ji}$。

把原始标记同步换到 R1913 (1913.9) 只乘单位相位：$\mu_6$ 必须同时作用于 $Q,P$，三次初始点与 $p$ 标量也只改变整个所选槽的单位，不能对两个返回分别改标。

## 3. 精确 p 赋值与同一个局部端点

保持 R1913 的严格整 Lubin–Tate 同构 $\gamma$ 及原根 $\tau$：
$$
\tau^e=p,\qquad \sigma_b\tau=[b]\tau .
$$
令
$$
Y(T)=\sum_{i=0}^2\zeta^{-ji}y(Q_i+\gamma(T))
     =\sum_{a\ge0}y_aT^a\in\mathcal O_2[[T]],
\qquad
Y_\ell=\sum_{k\ge0}p^k y_{\ell+ke}.                         \tag{8}
$$
$Q_i$ 的好约化不在原点，故 $Y(T)$ 确实整；(8) 的和收敛。原 $\mathfrak p$ 嵌入下，
$$
\nu^{-1}(Nb_p)=[b_p]^{-\ell}.
$$
有限惯性 Fourier 投影使 (7) 的原全和等于
$$
6e\,\tau^\ell Y_\ell
$$
至多乘已说明的共同单位。

Gauss 和也必须在这个相同的位读数。写 $\varpi=\zeta_p-1$，则
$$
g(\nu)=\sum_{a=1}^{p-1}[a]^{m-1}(1+\varpi)^a.
$$
当 $t<m+1$，$\varpi^t$ 的系数模 $p$ 为零，因为
$a^{m-1}\binom at$ 无常数且次数小于 $p-1$；当 $t=m+1$，首系数模 $p$ 为 $-1/(m+1)!$。所有较低项的 $p$ 赋值至少一，故
$$
v_p(g(\nu))=\frac{m+1}{p-1},\qquad
v_p(\tau^\ell)=\frac{m-1}{p-1}.
$$
两者相加恰好抵消 (7) 的 $p^{-1}$。因此得到准确等式
$$
\boxed{\quad v_{\mathfrak p}(I_{p,\epsilon})=v_p(Y_\ell).\quad} \tag{9}
$$
$Y_\ell\ne0$，由原非中央 Euler 乘积非零可见。

R1916、[R1918](R1918-original-CM-parity-integral-Coleman-depth-and-third-digit.md) 因而分别给
$$
v_p(Y_\ell)\ge r_\epsilon,\qquad
v_p(Y_\ell)\ge r_\epsilon+\delta_\epsilon,                  \tag{10}
$$
其中 $\delta_\epsilon$ 是原中央 Selmer 奇偶的额外一位。特别 $r_\epsilon\ge2$ 时 $Y_\ell\in p^2\mathcal O_2$；正标签 $r_+\ge2$ 时 $Y_\ell\in p^3\mathcal O_2$。

## 4. 原 Robert 单位在真实整格中的第二式

R1913 的特征零留数及三次 Fourier 恒等式对所有 $a\equiv3\pmod6$ 成立。以 $z$ 表示形式对数坐标，有
$$
[z^{a-2}]\sum_i\zeta^{-ji}x(Q_i+z)=C_jB_a,\qquad
C_j=-6s\alpha^j\in\mathcal O_2^\times.
$$
由 $x'=2y$，以及同一原 $F_7=\Delta^4/\psi_7$ 的 sigma 乘法公式，
$$
[z^{a-3}]\sum_i\zeta^{-ji}y(Q_i+z)=C_jD_aB_a,
$$
$$
[z^a]\sum_i\zeta^{-ji}\log F_7(Q_i+z)=C_jA_aB_a.            \tag{11}
$$
准周期贡献仅在一次项，不影响所用次数。

令
$$
L(T)=z(\gamma(T))=T+cT^{e+1}+c_2T^{2e+1}+\cdots .
$$
从 $L(-pT+T^{p^2})=-pL(T)$ 和 Teichmüller 对称逐项比较，
$$
c=-\frac1{p(1-p^e)},\qquad
c_2=\frac{(e+1)p^{e-2}}{(1-p^e)(1-p^{2e})}.                \tag{12}
$$
只有指数 $1\bmod e$ 出现。

定义整系数
$$
c_a=[T^a]\,T\frac d{dT}
   \sum_i\zeta^{-ji}\log F_7(Q_i+\gamma(T))\in\mathcal O_2
$$
和原对数的归一槽
$$
R_n=\sum_{k\ge0}\frac{p^kc_{n+ke}}{n+ke}.                  \tag{13}
$$
可以先对 $F_7(Q_i+\gamma(T))/F_7(Q_i)$ 取收敛对数；常数不影响非零惯性槽。

$R_n$ 的整格含义不能用任意局部单位替代。先把同一个**全局** Robert 单位作 $p$ 半局部 $e_\chi$ 投影，再选原固定 $p$ 位和原 $\mathcal O_2$ 系数嵌入。完整局部角色槽有两个系数方向；所选单标量方向的深层对数格才是 $\tau^n\mathcal O_2$。

具体地，局部主单位的层 $1,\ldots,p+1$ 没有惯性型 $\{h,h'\}$，$\mu_p$ 的型也不是这对。惯性阶素于 $p$，投影正合，故该分量落入 $U_{p+2}$。这里 $p+2>e/(p-1)=p+1$，log/exp 互逆。又
$$
\mathcal O_{H_w}=\bigoplus_{i=0}^{e-1}\tau^i\mathcal O_2,
$$
其所选本征对数格恰为 $\tau^n\mathcal O_2$。

原 $r_\epsilon\ge2$ 由 R1916 的严格类识别给同角色普通类长度至少二。同角色 Gras 长度等式、同一个 $U_{7,6p}$ 的准确生成，以及真单位角色格秩一、无 $p$ 挠，按 [R1915 §5](R1915-original-maximal-MW-lattice-and-two-CM-class-directions.md) 的长度论证，给该单位分量在**全局真格**中为 $p^2$ 倍。局部化和上面的所选对数读数于是给
$$
R_n\in p^2\mathcal O_2.                                    \tag{14}
$$
这只用类群长度至少二，不要求类群有阶 $p^2$ 的元素。

(13) 的高返回不能形式删掉。$k=2,3$ 时 $n+ke$ 均为 $p$ 单位；$k\ge4$ 时
$$
n+ke<(k+1)p^2<p^{k-1},
$$
所以 $k-v_p(n+ke)\ge2$。尾项逐项在 $p^2\mathcal O_2$，且收敛。利用 (11)、(12) 的两个真实低层返回，得到两条整式
$$
\frac{Y_\ell}{C_j}
 \equiv(4-n)D_nB_n+pD_NB_N\pmod{p^2},                     \tag{15}
$$
$$
\frac{R_n}{C_j}
 \equiv(1-n)A_nB_n+pA_NB_N\pmod{p^2}.                     \tag{16}
$$
在使用整矩阵前，$B_n$ 由 R1913 的原整窗已知 $p$ 整；而 (15) 的特征零系数恒等式和 $D_N$ 为单位先给 $pB_N$ 整。因此两式确实作用于整列 $(B_n,pB_N)$。

## 5. 两层整消元与第三返回

有
$$
n\equiv\frac32\pmod p,\qquad n\equiv N\equiv1\pmod{p-1},
\qquad 7^n-49\equiv-42\pmod p.
$$
故 $A_n$ 是单位，且
$$
\frac{A_N}{A_n}\equiv\frac n{n-2},\qquad
\frac{D_N}{D_n}\equiv\frac{n-3}{n-2}\pmod p.
$$
按 (16)、(15) 的次序，整列 $(B_n,pB_N)$ 的系数矩阵行列式为
$$
A_nD_n\,
 \frac{(1-n)(n-3)-(4-n)n}{n-2}
 \equiv-\frac32A_n\not\equiv0\pmod p.                     \tag{17}
$$
(10)、(14) 使两整式都在 $p^2$，整逆遂给
$$
B_n\in p^2\mathbf Z_p,\qquad B_N\in p\mathbf Z_p.           \tag{18}
$$

为支付第三返回，先在 $\mathbf Q_{p^2}$ 中写真实等式。由整 $Y(T)$，$k\ge3$ 的尾本来就在 $p^3\mathcal O_2$，与未知 $B_W$ 是否整无关。全部前三返回为
$$
\begin{aligned}
Y_\ell/C_j={}&
 \left[1+p\ell c+p^2\left(\ell c_2+\binom\ell2c^2\right)\right]D_nB_n\\
&+p[1+p(\ell+e)c]D_NB_N+p^2D_WB_W
 +u,\qquad u\in p^3\mathcal O_2 .
\end{aligned}                                             \tag{19}
$$
由 (18)，前两项均在 $p^2$；$Y_\ell$ 也在 $p^2$，$D_W$ 是单位。因此 (19) **先**推出 $B_W\in\mathcal O_2\cap\mathbf Q=\mathbf Z_{(p)}$。这对两标签的 $r_\epsilon\ge2$ 都成立，没有循环假设第三系数整。

正标签时 $Y_\ell\in p^3$。在 (19) 中除以 $p^2$，用
$$
pc\equiv-1,\qquad p^2c_2\equiv0,\qquad e\equiv-1\pmod p,
$$
以及 $\ell=n-3$，就得到 (3)。最后代入 $n\equiv3/2\pmod p$、$e\equiv-1$，三系数分别为 $-35/32,-21/8,-5/4$，乘 $-32$ 给 (4)。

## 6. 准确范围

本条首次把 R1916 的**同一个非中央端点**识别成原六 $p$ 挠点纵坐标的完整惯性槽，再与同一 Robert 真单位的第二层整格联立。两种函数的真实返回因子不同，(17) 因而是单位；没有另取一个单位或另换 $p$ 位制造第二条方程。

R1915 的最大 raw 格在负标签消失时给 $r_+\ge2$；特别可在 R1922 的两个正密度素数集上使用本条 (2)–(4)。但这些系数仍可能满足全部必要条件。本条没有独立证明它们非零，循环较小 raw 格、原浅分支以外的全部曲线覆盖以及整/非整异常素数投影仍在 [open](../open.md) 与 [GAPS](../GAPS.md) 中。
