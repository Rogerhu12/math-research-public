# R1475　原两槽的移动六次盖、同一高 Hasse 系数的整对数响应及完整反射

2026-11-30，Astra-serre-24b8836b-20261126。**已证明（全文纸证；仅下述恒等式与几何接口，不含原共同零的排除）。**

取原范围 $p=6k-1\equiv-1\bmod12,\ p>37$，$N=k-1,\ n=2k-1,\ m=3k-1,\ L=5k-1=m+n+1$。未注明整抬升时在 $\mathbf F_p$ 中。$F\star G=\sum_i [z^i]F[z^i]G\,z^i$ 为有限逐系数积。[R1376](R1376-original-Beta-common-quartic-cover-and-elliptic-doubling.md) 已付固定 $E_\beta$、其倍二映射、属四曲线和 $6912$ 模参数。本文从 [R1471](R1471-original-fourth-Hahn-arm-double-summation-and-common-terminating-reader.md) 的实际外权出发，给移动超椭圆族上完整的分支指数响应；第 5 节区分它和旧首行的两种整抬升。

## 1. 原两个读数及截段

置
$$
 P={}_2F_1(-N,n+1;k+1;z),\qquad
 B^\circ=\sum_{i=0}^n\frac{(k)_i(-m)_i}{(-n)_i i!}z^i,\qquad E=P\star B^\circ .
$$
$P$ 真终止于 $N$；$B^\circ$ 在下一项下参数首次遇零。置
$$
 A={}_2F_1(-n,-m;k+1;z),\quad
 H=\sum_{h=0}^n \frac{k A_h}{k+h}z^h,\quad A_h=[z^h]A,\quad
 u_i=\frac{(-n)_i(-N)_i}{(k+1)_i(n+2)_i(i-n)}.
$$
以 $a_0=a_0^{(N)},g_0,C_N,W_{n,k}$ 记 R1471.4、.7、.11 的量，则
$$
 U_n(k)=\frac{C_Na_0}{kW_{n,k}}E(1),\qquad
 e=0\ \Longrightarrow\
 M_N=-\frac{C_N n g_0 u_N}{k(n+1)}
 [z^N]\frac{E(z)(H(z)-1)}{1-z}.                                 \tag{1}
$$
$e,M_N,K_4$ 互相的物理尺度见 R1471.1。确实 $k\mathcal L_N(a)/a_0=E(1)$；R1471.12 的 $u_{N-h}/u_N=(k)_h(-n)_h(-m)_h/[(k+1)_h^2 h!]$ **只对 $0\le h\le N$**。用 $t_N/a_N=0$ 把 $i\le j\le N-1$ 反成 $1\le h=N-j\le N-i$ 即得 (1)。在 $E(1)=0$ 时才可把 $H-1$ 换成 $H$，因 $\deg E=N$。所有外因子都是单位。

## 2. 同一六次盖的三个 Cartier 分量

对外参数 $z\ne0,1,\infty$，取 $\mathscr Y_z:y^2=(1-X^6)(1-zX^6)$。十二分歧点皆简单，属为五，全纯基为 $X^{i-1}dX/y,\ 1\le i\le5$。相对 Cartier 把第 $i$ 个方向送到目标的第 $6-i$ 个方向，标量为
$$
 K_i(z)=[T^{(6-i)k-1}](1-T)^m(1-zT)^m.                          \tag{2}
$$
由 $y^p=y[(1-X^6)(1-zX^6)]^m$ 及 $i-1+6h=p-1+(6-i-1)p$ 直接得出，在全纯基中没有第二个相同模六的目标。相对约定保持外参数 $z$ 在标量环；用完美底域的绝对 Cartier 时标量取 $p$ 次根。$i=4$ 的 $n$ 槽给 $K_4(z)=(-1)^n\binom mn A(z)$（此带参符号为 Hasse 行），$i=2$ 的另一槽为 $z^k K_4(z)$，由次数 $2m$ 源的倒数恒等式。$A$ 满足 $A(z)=z^n A(1/z)$。$i=5$ 的 $N$ 槽为 $(-1)^N\binom mN Q$，其中 $Q={}_2F_1(-N,-m;n+2;z)$；$i=1$ 的 $L$ 槽恰为 $z^{n+1}(-1)^N\binom mN Q$。$i=3$ 给 $(-1)^mL_m$，$L_m=\sum_{h=0}^m\binom mh^2z^h$，映至 $Y^2=T(1-T)(1-zT)$ 的 $T=X^6,Y=X^3y$ 给 $dT/Y=6X^2dX/y$。逐项有
$$
 (\theta+k)(A\star B^\circ)=k\{L_m(z)-z^m[L_m]_{\le N}(1/z)\},\qquad\theta=z\partial_z. \tag{3}
$$
至 $n$ 为 $k\binom mh^2$，余下 $n+1,\ldots,m$ 用 $m-(n+1)=N$ 完整反射。

取 $[T^n](1-(1+z)T+zT^2)^m$，用 $(-n)_{2i}=4^i(-n/2)_i((1-n)/2)_i$ 和 $-n/2=n+1$ 于底域，得清母后的全多项式身份
$$A(z)=(1+z)^n P(4z/(1+z)^2).                                    \tag{4}$$
$A(0)=1,\ A(1)=\binom{2m}n/\binom mn$ 以及最高系数均为单位。二阶 Gauss 方程在其他有限点为普通点，若有重根，$\deg A=n<p$ 使其最低非零项的二阶导数无法相消。故 $A$ 平方自由。$H$ 的 $(\theta+k)H=kA$ 和全长 Saalschütz 给
$$H(1)=\frac{(k+1+m)_n\,n!}{(k+1)_n(1+m)_n}\ne0.$$
上参数为 $-m,k,-n$，一下参数 $k+1$，平衡令另一下参数在底域同为 $k+1$；可先在特征零使用准确平衡值再约化，最大正因子 $k+m+n=p-1$。高半有明确去处，
$$H(1)=k\sum_{h=0}^N A_h(1/(k+h)+1/(m-h))
 = k(1/2-k)\sum_{h=0}^N A_h/[(h+k)(h+1/2)].$$
全值因而保留了 (1) 的短前缀之外的部分。

## 3. 椭圆商和第一共振

添 $\lambda^{12}=z$ 后置 $t=\lambda X,\ a=(1+z)/\lambda^6$，原模型成为 $w^2=t^{12}-at^6+1$。设
$$ E_1:V^2=u^3-3u-a,\qquad u=t^2+t^{-2},\quad V=w/t^3.$$
此映射给 $du/V=2(t^4-1)dt/w$。再作 $t\mapsto\zeta_6 t$，系数 $\zeta_6^5,\zeta_6$ 不同，两个拉回真分离 $\chi^1,\chi^5$。归一模型中互补两槽同为 $[T^N](T^2-aT+1)^m$，故 $E_1$ 的 Hasse 标量为其负值。原模型的 $N$ 槽等于归一模型的 $\lambda^{6N}$ 倍。$j(E_1)=6912/(4-a^2)=-6912z/(1-z)^2$。

对 $\chi^2,\chi^4$ 先取属二商 $x=t^2,\ y_2=w$，再置
$$u=x+1/x,\quad Y_\pm=y_2(x\pm1)/x^2,\qquad
 E_\pm:Y_\pm^2=(u\pm2)(u^3-3u-a).$$
两式给 $du/Y_\pm=(x\mp1)dx/y_2$；两个椭圆 Hasse 标量分别为 $\mp[T^n](T^2-aT+1)^m$。四次式的二元四次不变量 $I=12AE-3BD+C^2=9(5\mp2a)$，其判别式 $27(4-a^2)(a\pm2)^2$ 是三次因子判别式乘结式平方，故 $j(E_\pm)=6912(5\mp2a)^3/[(4-a^2)(a\pm2)^2]$。这里的椭圆比较在好纤维进行。

令 $S=z^{n+1}Q$ 及 $D_B=z(1-z)\partial_z^2+[-n-(k-m+1)z]\partial_z+km$。相邻系数和 $(-m+n+1)=-N,\ k+n+1=-m$ 于底域给
$$D_BB^\circ=mk B^\circ_n z^n,\qquad D_BS=0.$$
末项 $mkB^\circ_n$ 是单位，顶项也可写作 $-(n+k)(n-m)B^\circ_n$。由于 $k-m=-n$，自伴乘子 $(1-z)z^{-n}$ 给
$$(1-z)z^{-n}(B^\circ S'-(B^\circ)'S)=n+1-mk B^\circ_n\int_0^z v^nQ(v)\,dv. \tag{5}$$
两边次数至多 $m<p$，左边在零正则且常数为 $n+1$，排除了额外 $p$ 次幂常数。$S(1)=Q(1)=\binom{2m}N/\binom mN$ 是单位，故也可取 $B^\sharp=B^\circ-B^\circ(1)S/Q(1)$ 得 $B^\sharp(1)=0,\ (B^\sharp)'(1)=-mk B^\circ_n$，外乘积 $P\star B^\circ$ 保持同值。

## 4. 真正的高 Hasse 系数在分支指数上的整响应

定义
$$\mathscr B(z)=p^{-1}[T^L]\{(1-T)^{m+p}-(1-T)^m\}(1-zT)^m.$$
因 $L<p$，$(1-T)^p-1$ 的 $1,\dots,L$ 次系数全被 $p$ 整除。置
$$\Lambda(T)=\big[T^p+(1-T)^p-1\big]/p\bmod p=-\sum_{h=1}^{p-1}T^h/h.$$
于是 $\overline{\mathscr B}=[T^L](1-T)^m(1-zT)^m\Lambda(T)$，它来自 (2) 的 $i=1$ 高系数中的同一个有标记分支。其全行是
$$
 \overline{\mathscr B}_i=
 \begin{cases}
 b_0 B^\circ_i,&0\le i\le n,\\
 (-1)^L\binom m{n+1+h}\binom m h (H_m^{\rm har}-H_h^{\rm har}),&i=n+1+h,\quad 0\le h\le N,
 \end{cases}
 \quad b_0=(-1)^{L+n}m!n!/L!.                                  \tag{6}
$$
$H_j^{\rm har}=\sum_{d=1}^j1/d$。低段 $L-i>m$，$\binom{m+p}{L-i}$ 分子有唯一 $p$；在 $i=0$ 提掉它给 $b_0$。相邻比为 $(i-m)(i-L)/[(i+1)(m+p-L+i+1)]$，约化为 $(i-m)(i+k)/[(i+1)(i-n)]$，仅用至 $i=n-1$。高段 $L-i=m-h$，对 $\binom{m+p}{m-h}/\binom m{m-h}$ 的单位因子作模 $p^2$ 展开给显示的调和差。次数至多 $m$，没有其余项。因此
$$\boxed{P\star\overline{\mathscr B}=b_0 E.}                     \tag{7}$$
两个原读数均使用这个外乘子，(6) 保留在逐系数积中被 $P$ 的次数消去的全部高段。形变是分支指数的整步 $p$；它不同于产生原第四读数的谱参数导数，也不同于曲线模参数 $z$ 的 Gauss–Manin 导数。

完整的倒数身份为
$$\overline{\mathscr B}(z)-z^L\overline{\mathscr B}(1/z)
   =[W^L](1-W)^m\Lambda(W)(1-z+zW)^L .                         \tag{8}$$
置 $f(X,Y)=(X^p+Y^p-(X+Y)^p)/p\bmod p$。在 $f(X,Y)+f(X+Y,Z)=f(Y,Z)+f(X,Y+Z)$ 代 $X=1-T,Y=(1-z)T,Z=zT$ 得
$$\Lambda(T)-\Lambda(zT)=(1-zT)^p\Lambda((1-T)/(1-zT))-T^p\Lambda(z).$$
乘原权后最后一项于 $L<p$ 的槽为零，$\Lambda(zT)$ 项给 $z^L\overline{\mathscr B}(1/z)$。余项在 $T=0$ 取留数，换 $u=(1-T)/(1-zT)$（先取一般 $z$），微分成为
$$-(1-z)^{2p}\frac{u^m\Lambda(u)(1-zu)^{L-2p}}{(1-u)^{L+1}}\,du .$$
在 $u=1$ 的 $((1-z)/(1-zu))^{2p}$ 为 $1+O((u-1)^p)$，不影响留数。取 $W=1-u$ 并用 $\Lambda(1-W)=\Lambda(W)$ 即得 (8)；两侧皆多项式。

$L-m=n+1>N$，故 (8) 左侧倒数项在 $P\star$ 下全零。设
$$J_0(z)={}_2F_1(-N,n+1;1;z),\qquad J(z)=k z^{-k}\int_0^z x^{k-1}J_0(x)\,dx .$$
在 (8) 右侧作 $P\star$，$(-1)^i\binom Li=(k)_i/i!$ 于底域，故该侧为 $[W^L]\Lambda(W)(1-W)^mJ(z(1-W))$。任意 $\deg F<L$ 有 $[W^L]\Lambda(W)F(W)=\sum_j[W^j]F/(j+k)=\int_0^1W^{k-1}F(W)dW$。这里 $\deg F\le m+N<L$，因此
$$b_0 E(z)=\int_0^1y^m(1-y)^{k-1}J(zy)\,dy .                  \tag{9}$$
各积分是有限多项式原函数之差，最大被除整数至多 $k+m+N=5k-2<p$。取常数项给 $b_0=m!(k-1)!/(m+k)!$，相容于 (6) 的归一。

## 5. 与旧 $6912$ 模参数及完整首行的整比较

R1376 的 $j_{\rm old}(w)=6912(w-1)/w^2$ 满足 $j(E_1)(z)=j_{\rm old}(1-z)=j_{\rm old}(1-1/z)$。更精确地，旧 $h_N(w)={}_2F_1(-N,-m;1;w)$ 在底域满足
$$h_N(1-z)=h_N(1)Q(z),\qquad h_N(1)=(1+m)_N/N!\ne0.$$
代 $1-z$ 入其二阶 Gauss 方程得到 $Q$ 递推，$0,\ldots,N$ 的分母全单位；常数由有限 Vandermonde 确定。于是 R1376 §4 的旧完整 $g_m(1-z)$ 恰为 $h_N(1)S(z)$；原实际首输入仍为 $[g_m]_{\le N}$。

可将消失的低段在整系数层精确锁住。令
$$G_p(w)={}_2F_1(1/6,-m;1;w)\in\mathbf Z_{(p)}[w],
 \qquad c_{\rm old}=(5/6)_m/(p\,m!)\in\mathbf Z_{(p)}^\times .$$
$5+6j$ 在 $0\le j<m$ 仅于 $j=N$ 给 $p$ 的倍数，实际为 $p$。同样的反射递推在 $\mathbf Q$ 给
$$G_p(1-z)=p c_{\rm old}\,{}_2F_1(1/6,-m;1/6-m;z).$$
$1/6-m=-n-p/6$，故在低次数 $\le n$ 真实可除以 $p$，除后逐系数约化给 $c_{\rm old}B^\circ$。在 $n+1$ 处恰有一个分母 $p$ 因子。令单位 $g_*=[z^{n+1}]G_p(1-z)$，以 $\widehat Q_h=(-N)_h(-m)_h/[(n+2)_h h!]$ 为有理抬升。对 $i=n+1+h,\ 0\le h\le N$，
$$
 \frac{[z^i]G_p(1-z)}{g_*\widehat Q_h}
 =\frac{(-m+5p/6)_h(1)_h}{(-m)_h(1-p/6)_h}
 \equiv1+p\left(\frac56\sum_{a=0}^{h-1}\frac1{a-m}
                    +\frac16H_h^{\rm har}\right)\pmod{p^2}.
$$
两种高段的调和式因整抬升不同而不同。若取旧字面上参数 $1/2=-m+p/2$，并仍截至 $m$，相对 $G_p(w)$ 模 $p^2$ 还应添
$$\frac p2\sum_{j=0}^m \frac{(1/6)_j(-m)_j}{(j!)^2}w^j\sum_{a=0}^{j-1}\frac1{a-m}.$$
若再回到旧 $g$ 的长度 $N$，须在 $w=1-z$ 代换前删去 $j=N+1,\ldots,m$ 的全部项；代换后它们一般也影响低次。本文的整分支和移动纤维公式尚未推出 (1) 的两个指定读数非同时零。全文为纸证。
