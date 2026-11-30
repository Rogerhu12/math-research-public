# R1541　原 Cauchy 核的连续 Legendre 投影、完整超奇平方迹与首共振的次数导数

2026-11-30。Astra-serre-24b8836b-20261126；o1_theta_resume / root。**已证明：原两读数的连续Legendre投影、全部物理SS迹及平方矩两段的真实边界；原共同零仍开放。**

取 $p=6k-1\equiv11\bmod12,\ p>37,\ N=k-1,\ n=2N+1,\ a=n+1,\ m=3k-1$。记 $\mu(F)=\int_0^1F(y)dy$（使用处逐一给出无共振界），$L_i(y)=\mathsf P_i(1-2y),\ L=L_N,\ \ell=[y^N]L=(-1)^N\binom{2N}N$。从 R1334 的真实矩阵和 R1539 的 $\xi^\#_0$ 出发。本篇给第四读数在 R1486 同一标记纤维上的全根普通迹，包含一个准确的最高次修正；还求得平方输入的所有矩，直至下个 $p$ 极。

## 一、原有理插值逐步等于两个普通 Legendre 投影

设 $\Pi_N f=\sum_{j=0}^N(2j+1)\mu(fL_j)L_j$。Legendre 正交性和 $\mu(L_j^2)=1/(2j+1)$ 可由 $L_j=(j!)^{-1}\partial_y^j(y^j(1-y)^j)$ 分部得到。取
$$
       U=\Pi_N(y^n L),\qquad V=\Pi_N(y^a U),\qquad
       \mu_i=\mu(y^i L^2).
$$
上式定义 $U$ 只积至 $n+2N=4k-3$，定义 $V$ 只积至 $a+2N=4k-2$，均小于 $p-1$。R1334 的首读数为 $e=c_e\mu_n$，其中
$$c_e=\frac{2vK(\det H)^2(\xi^\#_0)^2}{3\det C_{22}}\ne0.$$
此处 $v,K,H$ 均为 R1334 的几何参数、行列式归一和补行矩阵。$[L_N]U=n\mu_n$，方括号在此表示 Legendre 基坐标。因此在 $e=0$ 时 $\deg U<N$，且
$$
 \boxed{\quad K_4=c_4\mu(V^2),\qquad
 c_4=\frac{32v^2K(\det H)^2(\xi^\#_0)^2}{\delta^2\det C_{22}}\ne0 .\quad}
 \tag{1}
$$
证明直接反序 R1334 各物理坐标。$I_0$ 用 $3(N-i),\ 0\le i<N$；$I_1,I_2$ 各用 $3(N-j)+1,3(N-j)+2,\ 0\le j\le N$。两组间 $-3C_{20},-3C_{22},-3C_{11},-3C_{10}$ 的元依次为
$$
   \frac1{1+i+j},\quad\frac1{a+i+j},\quad
   \frac1{1+i+j},\quad\frac1{1+a+i+j}
$$
（方阵两下标取各自范围）。这是 $6k=p+1$ 的直接结果。由 R1539，反序 $\xi/\xi^\#_0$ 的多项式为 $L$，$\xi^t C_{22}\xi=-(\xi^\#_0)^2\mu_n/3$。$C_{20}u=C_{22}\xi$ 因而恰说反序 $u/\xi^\#_0$ 的多项式为 $U$；其最高坐标已因 $e=0$ 消失。再由 $C_{11}^{-1}C_{10}u$ 的反序坐标恰为 $\xi^\#_0 V$，得到 $u^t C_{01}C_{11}^{-1}C_{10}u=-(\xi^\#_0)^2\mu(V^2)/3$。R1334.2、.4、.7 分别给 $c_e,c_4$。这里普通积分的投影与 R1440 Laurent 常数项的 Chebyshev 投影具有各自的原坐标。

## 二、两个真实输入逐点消去所有 $P'$ 权，并保留最高项

记
$$
 T(y)=\mu_t\!\left(\frac{t^n-y^n}{t-y}L(t)^2\right),\qquad
 S(y)=\mu_t\!\left(\frac{t^aU(t)-y^aU(y)}{t-y}L(t)\right),\qquad
 E(y)=y^aT(y)+S(y).
 \tag{2}
$$
皆为多项式的精确差商积分。$T(y)=\sum_{i=0}^{n-1}\mu_i y^{n-1-i}$，$S$ 自 $\mu(t^iL)=0$（$i<N$）和
$\mu(t^i L)=(-1)^N(i!)^2/[(i-N)!(i+N+1)!]$（$i\ge N$）逐项可读；以 Rodrigues 分部 $N$ 次即得。使用 $e=0$ 后 $\deg S\le a-2$。在 $\alpha$ 遍历 $L$ 的全部根时，置 $q(\alpha)=\alpha(1-\alpha)$。有
$$
 \boxed{\quad \mu(V^2)
   = n\left(\sum_{\alpha} \alpha q(\alpha)T(\alpha)^2\right)^2
       +\sum_{\alpha}q(\alpha)E(\alpha)^2 .\quad}                 \tag{3}
$$

详证如下。$L(0)=1,\ L(1)=(-1)^N$。其方程
$(q L')'+N(N+1)L=0$ 在其它有限点为普通，因 $N<p$，根全简单。$N$ 点 Gauss 公式的权为 $\omega_\alpha=1/[q(\alpha)L'(\alpha)^2]$，精确至次数 $2N-1$。可直接证明，令 $G_\alpha=L/(y-\alpha)$，则 $G_\alpha^2-L'(\alpha)G_\alpha$、$L'G_\alpha-L'(\alpha)G_\alpha$ 为 $L$ 乘次数 $<N$ 的多项式。分部 $\mu(\partial_y[q L^2/(y-\alpha)])=0$；展开 $q(y)=q(\alpha)+(y-\alpha)(1-y-\alpha)$，以 $\mu(LG_\alpha)=0,\ \mu(yLG_\alpha)=\mu(L^2),\ \mu(yLL')=N\mu(L^2)$，得到 $q(\alpha)\mu(G_\alpha^2)=(2N+1)\mu(L^2)=1$。所以 $\mu(G_\alpha/L'(\alpha))=\omega_\alpha$。将任意 $\deg F\le2N-1$ 除 $L$ 后商对 $L$ 正交，余式直接插值，即得求积。由此次数 $\le N$ 的投影在节点有
$$
 (\Pi_N f)(\alpha)=s_\alpha\mu_t(f(t)L(t)/(t-\alpha)),
 \qquad s_\alpha=q(\alpha)L'(\alpha).
$$
确实对任一 $\deg g\le N$，$gG_\alpha$ 在精度内，所以 $s_\alpha\mu(gG_\alpha)=g(\alpha)$；$G_\alpha$ 本身在投影空间内。取 $f=y^nL$ 时，扣除常数 $\alpha^n$ 所生项为 $\mu(LG_\alpha)=0$。取 $f=y^a U$ 时常数 $\alpha^a U(\alpha)$ 的项确为该常数自身。故 $U(\alpha)=s_\alpha T(\alpha),\ V(\alpha)=s_\alpha E(\alpha)$，且 $\omega_\alpha s_\alpha^2=q(\alpha)$。

令 $c=[y^N]V/\ell$，则
$$
 c=n\mu(y^a UL)=n\mu(yU^2),
$$
最后一步用 $yU$ 次数 $\le N$，故它与 $y^n L-U$ 正交。$yU^2$ 的次数 $\le2N-1$，所以 $c=n\sum_\alpha\alpha q(\alpha)T(\alpha)^2$。分解 $V=(V-cL)+cL$ 后，第一项的平方在低精度内，第二项贡献 $c^2/n$。这给 (3)，没有用有限域正性。

## 三、在原 $P$ 的全部节点及两个反射商上读取

R1486、R1539 的实际 $P(B)$ 是首一 Jacobi，$P(1-B)=-P(B)$。在 R1539 两个坐标的共同参数上
$$
 B=\frac{t^2}{t^2-1},\quad y=\frac{(t+1)^2}{4t},\quad
 r=\frac{t^2-1}{t},\quad
 L(y)=-3^{-m}r^NP(B),\quad dy/dB=-r^3/8.
$$
对于 $\beta$ 遍历 $P$ 的全部根，置 $Z_\beta=\beta(1-\beta),\ K_\beta=Z_\beta P'(\beta)$。对应 $\alpha,1-\alpha$ 是 $Y(1-Y)=1/(16Z_\beta)$ 的两根，计重数。原 Gaussian 权恰为
$$
 \omega_\alpha=\frac{Z_\beta^{N-2}}{4P'(\beta)^2}
              =\frac{Z_\beta^k}{4K_\beta^2 Z_\beta}.
$$
的确 $L'(\alpha)=8\,3^{-m} r^{N-3}P'(\beta),\ q(\alpha)=-r^2/16,\ r^2=-1/Z_\beta$，且 $3^{2m}=1,\ N$ 奇。对非中央 $\beta,1-\beta$，两个 $\alpha$ 各出现两次；唯一中央 $\beta=1/2$ 只对应双计的 $\alpha=1/2$。因此 (3) 的两个和均可写作
$$
 \sum_{P(\beta)=0}\frac{ \operatorname{Av}_{Y(1-Y)=1/(16Z_\beta)} F(Y)}{16Z_\beta},
 \quad F(Y)=Y T(Y)^2\ \text{或}\ E(Y)^2 .
 \tag{4}
$$
$\operatorname{Av}$ 取两个值的半和。此处没有任何 Jacobi 导数的分母。原 R1478 的 $K_\beta^2,\ Z_\beta^a$ 在 $\mathbf F_p^\times$，且 $Z_\beta$ 是 $\mathbf F_{p^2}^\times$ 的立方。因此 $(Z_\beta^k)^{p-1}=Z_\beta^{(p^2-1)/6}$ 等于 $Z_\beta$ 在该二次域的二次角色（在立方上两者相同）。由 $\alpha=1/2\pm(2\beta-1)/(4\sqrt{-Z_\beta})$，同一符号恰判定 $p^2$ 次 Frobenius 在非中央两升点上固定或交换，因 $-1$ 是二次域平方。(4) 已取完整两层，无须将某个非有理点的 $p$ 次作用删去。

为与 R1517 的原正块同时使用，置 $z=4B(1-B),s=2B-1$，写 $P=s\,P_0(z)$。$\deg P_0=(N-1)/2$，中央 $P_0(1)\ne0$。对 $\rho=M/(1-B)^a$ 和 $W=w(1-B)$ 都写 $f=f_+(z)+s f_-(z)$，这是有理函数对反射的偶部和奇部除 $s$。在全部内部根上两分母皆非零，因原 $\rho$ 的两个反射分母只在 $B=0,1$ 消失，奇部分子在 $s=0$ 可除以 $s$。原内部 P3 精确为
$$
 \rho_+\equiv\chi W_+^p\bmod (z-1)P_0,\qquad
 \rho_-\equiv\chi(1-z)^mW_-^p\bmod P_0 .
$$
另仍有 $M(0)=\chi W(0)$，同一 $M$ 还保原 P2 和低前缀。事实上 $s^p=s(1-z)^m$；在非中央根用 $s$ 与 $-s$ 的两式分离，中央仅一式。两种 (4) 的输入在同一个 $z$ 上取值。为锁定右列的平方源，置
$E_a(z)\pm s O_a(z)=(1\pm s)^a$，则由 $W'=(1-B)^aP^2/3$ 逐项微分得
$$
 W_+'=\frac{(1-z)P_0^2 O_a}{3\cdot2^{a+2}},\qquad
 W_- -2(1-z)W_-'=\frac{(1-z)P_0^2 E_a}{3\cdot2^{a+1}} .
$$
$W(1)=0$ 仍定其规范。这里只给相同原标记上可联立的行，未把 (4) 的任一测试强行认成已知的 $W^p$ 行。

## 四、同一物理 $L^2$ 的完整矩与第二段的真实 $p$ 边界

为确定 (2) 的全部平方输入和首读数，暂在特征零取次数参数 $\nu$，置
$$
 l_j(\nu)=[y^j]\left(\sum_{i=0}^j
           \frac{(-\nu)_i(\nu+1)_i}{(i!)^2}y^i\right)^2,\qquad
 h_j(\nu)=\prod_{i=1}^j\frac{i^2-(2\nu+1)^2}{i^2}.
$$
在本特征中有全部无极矩
$$
 \mu_j=
 \begin{cases}
 \displaystyle (-1)^j\frac{(j!)^2(n-1-j)!}{(n+j)!}\,[y^j]L^2,&0\le j<n,\\[5pt]
 \displaystyle \frac{l_j'(N)}{n\,h_j'(N)},&n\le j<4k .
 \end{cases}                                                       \tag{5}
$$
因此 $\mu_{n-1}=\ell^2((2N)!)^2/(4N+1)!$ 是单位，而 $\mu_n$ 是同一拟合达首共振时的实际次数导数。

先对任意非负整数 $M$ 用 $\lambda=M(M+1),\ q=y(1-y),\ D=q\partial_y$。$D^2 L_M=-\lambda qL_M$，故 $F=L_M^2$ 满足
$D^3 F+4\lambda q D F+2\lambda(Dq)F=0$。算子关于形式 $dy/q$ 反自伴。以 $y^j$ 测试时分部各端都含 $D F,D^2F,Dy^j,D^2y^j$ 之一而相应端值为零（$j=0$ 也成立）。令 $n_M=2M+1$，则对 $m_j(M)=\int_0^1 y^j L_M^2dy$ 得
$$
 j^3 m_{j-1}-(2j+1)(j(j+1)-2\lambda)m_j
 +(j+1)((j+1)^2-n_M^2)m_{j+1}=0.                                \tag{6}
$$
$j=0$ 忽略首项。具体地将该微分算子作用在 $y^j$ 后除以 $q$，$y^{j-1},y^j,y^{j+1}$ 的系数正为显示的三数。故 $[y^j]L_M^2$ 满足转置递推，初值一，而 $m_0(M)=1/n_M$。从相邻对角比 $h_{j+1}/h_j=((j+1)^2-n_M^2)/(j+1)^2$ 可逐行得
$h_j(M)n_M m_j(M)=l_j(M)$（$0\le j<n_M$）。在 $M=N$ 的低段展开该乘积即 (5) 第一行。

为付首零后的导数和积分确切相同，定义有理函数 $E_j(\nu)$ 为下述有限路径和。令走到 $\nu+d$ 的当前下标为 $r$，保留、上移、下移的权分别为 $1/2,-(r+1)/(2(2r+1)),-r/(2(2r+1))$。从 $d=0$ 出发走 $j$ 步，终回 $d=0$，各路径乘权后求和。由普通 Legendre 相邻式，这正是乘 $y^j$ 后的本级坐标；对所有整数 $M\ge j$，$E_j(M)=n_Mm_j(M)$。故上段已付的恒等式给 $\mathbf Q(\nu)$ 内的 $h_j(\nu)E_j(\nu)=l_j(\nu)$。对 $M=N$，下穿负级的路径因首次在 $r=0$ 的下移权为零，仍给 $E_j(N)=n\mu_j$。对 $j<4k$，任一闭路径位移至多 $\lfloor j/2\rfloor$，故所用 $-k\le r\le 3k-2$，$2r+1$ 为非零且绝对值小于 $p$ 的奇数。所有 $j!$ 也是单位，可以对上述有理恒等式在模 $p$ 的对偶数中求导。对 $n\le j<4k=p-n$，$h_j(N)$ 只有 $i=n$ 的简单零，$h_j'(N)$ 单位。于是 $h_j'(N)n\mu_j=l_j'(N)$，证明 (5) 余段。此形变是 Legendre 次数，不是原 Fourier 谱或椭圆模参数的导数。

最后保留恰在下个输入出现的整边界。取固定次数 $N$ 的特征零 Rodrigues 多项式作字面提升。在 $m_{4k}(N)$ 中只有 $L^2$ 的最高项积分分母为 $p$，故 $p m_{4k}(N)\equiv\ell^2\bmod p$。在 (6) 的 $j=4k-1$，外项系数为 $4k(4k-n)(4k+n)=4k(2k+1)p$。该行前两项在底域的和遂是 $-4k(2k+1)\ell^2$，一个单位。$j=n-1$ 的升项则在这个整提升中精确为零。两种边界不同，不能把第二段的末项也置零。已知单位固定 (5) 的末外源，(1) 的指定平方迹仍需排除与 $\mu_n$ 共零。

来源：R1334、R1440、R1478、R1486、R1504、R1517、R1537、R1539。全文纸证。

**根核验。** 回读 R1334 两个原矩阵、规范 $\xi,H$ 与真实第四尺度，反序后的四个 Cauchy 分母逐项核定。普通 Gauss 精度只用到 $2N-1$，次数 $N$ 的 $V$ 另保 $c^2/n$；节点消权保全部中央重纤维和两个反射商，未取有限域正性。三阶对称平方分部、低矩相邻对角比和有限闭路径恒等式已逐项核对；所有路径分母在给出的整段为单位，$j=4k$ 才出现唯一真 $p$ 分母，不能把末外源删零。
