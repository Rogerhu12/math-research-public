# R1422　原三挠平移张量的第 $p$ 分布、横向响应及两份原输入的属二 Cartier 行

设 $p=6k-1>37,\ m=3k-1,\ E:V^2=U^3+v^2,\ v^2=-108,\ Q=(0,v)$，在几何底域 $K=\overline{\mathbf F}_p$ 工作。取 $\omega=dU/(2V),\,D=d/\omega,\ a=(V-v)/U,\ b=(V+v)/U,\ z=b/a,\ f=F_Q=z^k$。令 $d$ 为 R1305.1 原 Fourier–Padé 原点重数，$q=1+3d,\ L=p-1-q$。R1392.3–5 的实际输入为
$$
 D^Lf=c=-(2v/\delta)^q[Y^d]H_p(Y)\ne0,\quad D^{L+1}f=0,\qquad
 \mathcal K=(b_P-b_T)^p f(P+T)\in H\otimes H,\quad H=L(p[O]+p[Q]).
$$
$H$ 有两条长度 $p$ 的 $D$ 链，$\ker D=\langle1,b^p\rangle$，$\mathcal K^\#:H^*\to H$ 的像是 $\ker D^{p-q}$。$\Psi$ 为原 Dixon 函数，$D\Psi=\delta$，只在 $O$ 有阶 $p$ 的首一极（参数首项 $-U/V$），且 $\Psi$ 奇，$\Psi(Q)=0$。下文一切相对 Cartier 沿所示椭圆变量取；外部参数和标量保持不动。

## 1. 同一极界内的第 $p$ 分布

在 $O$ 取奇参数 $t=U^{-1/2}$，选支使 $t\sim -U/V$，此时 $\omega/dt$ 的常项为一。$\Psi-t^{-p}$ 正则：其导数为全纯的 $\delta\omega$，而去掉首项后，可能的负阶严格小于 $p$，一旦存在就给导数一处极。于是 $u=(\Psi-t^{-p})/\delta$ 为奇参数，$du=\omega$，首项 $t$，且 $\Psi=u^{-p}+O(1)$。平移到 $Q$ 使用相同参数。记 $T_s$ 为 $u(T_s)=s$ 的形式点，定义 $d_i g(P)=[s^i]g(P+T_s)$。不变微分给加法律 $F(u,s)$ 的两偏导均为一，两轴限制是 $u,s$，所以
$$
 F(u,s)=u+s+u^ps^p B(u^p,s^p).
$$
在一般点按 $s$ 求导给 $d_i=D^i/i!$ 对 $0\le i<p$ 成立；所有 $d_i$ 和 $D$ 交换。在标记参数 $u$ 内，$d_p=\partial_u^{[p]}+u^pB(u^p,0)\partial_u$，这里方括号为 Hasse 导数。$1\le j\le p$ 时 $\binom{-j}p=-1$ 于 $K$（在 $(1+X)^{p-j}/(1+X^p)$ 读 $X^p$）。$d_p(u^{-j})$ 的过界部分故仅为 $-u^{-j-p}$。正则输入仍正则，在两标记之外也如此。

置 $\Psi_D(P)=\Psi(P)+\Psi(P-Q)=2\Psi(P)+b_P^p$（最后一式为原三挠加法，弦斜率 $b_P$）。两极各自的首部为 $u^{-p}$，其它项正则。因此真正的线性算子
$$
 \mathfrak A=d_p+\Psi_D:H\longrightarrow H,\qquad [D,\mathfrak A]=2\delta
$$
恰在允许的两个极处消掉上面的全部过界项。

在 $\mathcal K(P+T_s,T-T_s)$ 取 $s^p$。由于 $u$ 奇且 $D_P\mathcal K=D_T\mathcal K$，混合项 $d_{i,P}d_{p-i,T}\mathcal K$ 对 $0<i<p$ 都为零（转为第 $p$ 阶导数）。余项为 $(d_{p,P}-d_{p,T})\mathcal K$。另一方面 $P+T$ 固定，第 $p$ 槽是 $((Db_P)^p+(Db_T)^p)f(P+T)$。直接有 $Db=2U-b^2$，以及
$$
 \frac{U_P+U_T-b_P b_T}{b_P-b_T}=\frac{V_P+V_T}{U_P-U_T}.
$$
后一式交乘，利用 $U^2-b^2U+2vb=0,\ V=bU-v$ 即得。加上 $\Psi_D(P)-\Psi_D(T)$ 后，原 Dixon 加法 $\Psi(P-T)=\Psi(P)-\Psi(T)+((V_P+V_T)/(U_P-U_T))^p$ 给
$$
 (\mathfrak A_P-\mathfrak A_T)\mathcal K=2\mathcal K\,\Psi(P-T).        \tag{1422.1}
$$
这同时证明整个右边在 $H\otimes H$，包含对角及两标记的延拓。

它是对称张量，秩恰为
$$
           2\big(p-q+1-\mathbf1_{q\ {\rm odd}}\big).                 \tag{1422.2}
$$
证明在 $H,H^*$ 分别选两条完整 Jordan 链，把 $D,D^t$ 认作 $S^2$ 上的乘 $x$，$S=K[x]/(x^p)$。$\mathcal K^\#$ 是 $S$ 线性且像 $x^q S^2$，故可写 $x^q C(x)$，$C(0)$ 可逆（取像模 $x^{q+1}$）。由交换子，$\mathfrak A=-2\delta\,\partial_x+B(x)$，其转置为 $+2\delta\,\partial_x+B_1(x)$：因为扣掉导数项后与乘 $x$ 交换。于是 $\mathfrak A\mathcal K^\#-\mathcal K^\#\mathfrak A^t$ 在 $x^i$ 两坐标上的最低允许幂是 $x^{q+i-1}$，系数矩阵为 $-2\delta(q+2i) C(0)$。$i>p-q$ 时整列零；$0\le i\le p-q$ 与目标 $q-1,\ldots,p-1$ 是同样多的层。各层对角块均可逆，除非 $q$ 奇，此时只 $i=(p-q)/2$ 块为零。先消前面各可逆层，再以其后所有可逆层消此块以下的项，恰损两维。式 (1422.1) 的因子二为单位，得式 (1422.2)。

## 2. 两份原 $F_Q$ 的全张量与真实行空间

置 $h(S)=f(S+Q)=(1-z(S))^{-k}=(-(V(S)-v)/(2v))^k$，只有 $O$ 处阶 $m+1$ 的极。取
$$
 \mathcal K_2(P,T)=(b_P-b_T)^p f(P+T)f(P-T+Q).
$$
$b$ 的极为 $O+Q$，次数二，非平凡 deck 为 $T\mapsto Q-T$（一般 $b$ 纤维的两点和为 $Q$，或直接用弦加法）。写 $\Delta^-_A:P-T=A,\ \Delta^+_A:P+T=A$，则 $b_P-b_T$ 的零为 $\Delta^-_O+\Delta^+_Q$，各一重；其极为两轴各 $O+Q$。一般纤维确定两零图，无竖直或水平零，其余极也由 $b$ 的极给全。因 $\operatorname{div} f=(m+1)([-Q]-[Q])$，整个 $\mathcal K_2$ 的四个零图 $\Delta^-_O,\Delta^+_Q,\Delta^-_Q,\Delta^+_{-Q}$ 的重数依次为 $m,m,m+1,m+1$；各轴允许的极均为 $p(O+Q)$。光滑曲面上这些整个素除子已控制有理截面，故 $\mathcal K_2\in H\otimes H$。

记 $y=b_T$，$r_1=b_P,\ r_2=a_P-b_P=-2v/U_P,\ r_3=-a_P$。它们即 $b(P),b(P-Q),b(P+Q)$，后两式可直接代入三挠加法：例如 $U(P+Q)=a_P^2-U_P$ 且 $V(P+Q)=-v-a_P U(P+Q)$，负平移交换 $a,b$ 相应给 $b(P-Q)=-2v/U_P$。因此前两条零图组成 $y-r_1$ 的纤维，后两条组成 $y-r_2$ 的纤维。作 $T$ 的函数除去它们后为常数。在 $T=-Q$ 有 $b_T=0,\ z(P-Q)=1-1/z(P)=2v/(U_P b_P)$；在具体比值代入得全等式
$$
  \mathcal K_2=C(V_P+v)^k(y-r_1)^m(y-r_2)^{m+1},\qquad
  C=(-1)^m(2v)^{-k}.                                                  \tag{1422.3}
$$
事实上左边此时为 $(2v)^{2k} b_P^{4k-1} U_P^{-2k}$，而右边除 $C$ 后为 $(-1)^m(2v)^{3k} b_P^{4k-1} U_P^{-2k}$。

右边在 $T$ 的行空间恰为 $K[y]_{\le p}$，所以 $\operatorname{rank}\mathcal K_2=p+1$。为证明，三 $r_i$ 之和为零、积为 $2v$，满足 $X^3-\lambda X-2v=0,\ \lambda=a_P^2+b_P^2-a_P b_P$。固定一般 $\lambda$，其三个根两两不同，每个序对 $(r_i,r_j)$ 都来自 $P$：设置 $b=r_i,\ a=r_i+r_j$，则 $ab(b-a)=2v$，用 $U=ab,\ V=ab(a+b)/2$ 恢复点。故对余下的根 $r$ 有 $w_r=(y^2+ry+2v/r)^m$，行空间同时含 $(y-r_i)w_r,(y-r_j)w_r$，从而含 $w_r,yw_r$。在无限几何域上，一般 $r$ 的值张成 $w_r$ 的所有 Laurent 系数（对任何杀所有一般值的线性泛函逐系数比较）。具体地，$0\le s\le m$ 的 $[r^s]w_r$ 最高 $y$ 次是 $2m-s$；$0\le j\le m$ 的 $[r^{-m+j}]w_r$ 最高 $y$ 次是 $2j$。前者取 $s$ 份 $ry$、余取 $y^2$；后者取 $m-j$ 份 $2v/r$、余取 $y^2$。其它允许选择每加一对 $ry,2v/r$ 至少失三次 $y$。各所列首系数是单位。由低偶次 $2j$ 及再乘 $y$，所有 $0,\ldots,2m+1=p$ 首次都出现，故张满。反包含由 (1422.3) 直接得。$H$ 的反射不变量也恰为此空间，因为其函数域为 $K(y)$，允许的极界对应 $y=\infty$ 处阶至多 $p$；这里行空间维数为 $p+1$，全 $H$ 维数为 $2p$。

## 3. 一次完整 Cartier 后的两个精确导数高度

置 $s=p-1-2q\ge0$：R1401 的 $9(d+1)^2\le 2p+3$ 给 $q\le\sqrt{2p+3}-2$，而 $2\sqrt{2p+3}-4\le p-1$ 对 $p\ge3$ 成立。在两份 $f$ 上以 $X,Y$ 记分别作用的 $D$。两个实际变量 $D_P,D_T$ 的作用为 $X+Y,X-Y$，因为 $b_P^p-b_T^p$ 对二者均为常数。$s+p-1=2L$，故 $(X+Y)^s(X-Y)^{p-1}$ 只余 $X^LY^L$ 项，系数为 $2^s$：第二因子的所有系数模 $p$ 都是一，且 $s\le L\le p-1$。再多求一次全零，故
$$
  D_P^sD_T^{p-1}\mathcal K_2=2^s c^2(b_P^p-b_T^p),\qquad
  D_P^{s+1}D_T^{p-1}\mathcal K_2=0.                                  \tag{1422.4}
$$

取 $r=r_3$，定义六次式和两条带全外因子的行
$$
 H_r(y)=y(y^3-8v)(y^2+r y+2v/r),\quad
 A(P)=C(V_P+v)^k [y^{p-1}](y-r_2)H_r(y)^m,\quad
 B(P)=C(V_P+v)^k [y^{2p-1}](y-r_2)H_r(y)^m.
$$
$(Dy)^2=y(y^3-8v)$ 由 $Db=2U-b^2,\ U^2-b^2U+2vb=0$ 得出。所以在 $\mathcal K_2\omega_T$ 提出 $(Dy)^{-p}$ 后，相对 Cartier 的 $dy$ 系数正读这两槽，再除 $\omega_T'$ 得 $A(P)+B(P)y'$。输入多项式总次数为 $6m+1=3p-2$，无第三槽。原 R1305 中的 $D^{p-1}=-F^\sharp C_{\rm rel}(\,\cdot\,\omega)/\omega'$ 给 $D_T^{p-1}\mathcal K_2=-A(P)-B(P)b_T^p$，外部 $P,C,v$ 在此拉回不取 $p$ 次幂。于是 (1422.4) 精确给
$$
 D_P^s A=-2^sc^2 b_P^p,\qquad D_P^s B=2^s c^2,\qquad
 D_P^{s+1}A=D_P^{s+1}B=0.                                             \tag{1422.5}
$$
两条系数函数属于 $H$，线性无关。它们在真实属二族 $Z^2=H_r(y)$ 上是同一正则输入 $(y-r_2)dy/Z$ 的两个 Cartier 坐标，乘外因子 $C(V_P+v)^k$；这是因为 $1/Z=H_r^m/Z^p$。一般 $r$ 时六次式平方自由：二次式判别式 $r^2-8v/r$ 非恒零，常项非零；$y^3=8v$ 的任何固定根代入二次式只给 $r$ 的一个非恒零二次条件。对另一个有相同 $r$ 的升点，$r_1,r_2$ 互换，除以其各自的非零外因子后，得到 $(y-r_1)dy/Z$ 的两坐标。两输入在一般纤维为正则一形式的基，因为 $r_1\ne r_2$。该行空间满秩与 (1422.5) 所给 $s$ 均保留对实际 $d$ 的依赖；$q\le4$ 即原两 jet 非同时零仍 OPEN。全文为纸面证明。

审计：o1_theta_resume 给原分布、清极和两个实际张量；root 全文独立纸核，并回读 R1061.7–9、R1392 全文。原形式参数、两处完整过界极项、转置交换子号和恰一次失秩、四个零图、T=−Q 的全部常数、Laurent 系数的逐次首项及两次导数的 2^s 均核准。相对 Cartier 的外部 P/C/v 与目标 y′ 逐轴保持，两个 genus-two 输入为同一纤维的真实两升点；全文无数学程序执行。
