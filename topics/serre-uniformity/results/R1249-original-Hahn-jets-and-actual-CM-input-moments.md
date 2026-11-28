# R1249：原 Hahn 两 jet 与实际 CM 输入的有限加权矩

日期：2026-11-28。**已证明。** 本篇只在两套原来源重合的 $p\equiv11\pmod{12}$、$p>37$ 范围。令 $p=6N+5$，故 $N$ 是奇数，也是 [R1229](R1229-original-CM-Cartier-primitive-and-Frobenius-trace.md) 的 $n$。置 $m=3N+2$、$\ell=2N+1$。原 $B=b^3$、$r=1-B$、$A(b)=bQ(B)$、$Q_0=\binom mN$，$T_A(B)=\sum_{i=0}^N t_iB^i$ 是 R1229.6 唯一实际输入，满足 $\mathscr DT_A=A$。这是 R1223 已识别的 CM Lie 核输入。下文在其原 $\mathbf F_p$ 系数上工作。

## 1. 同一 $Q_i$ 的有限伴随

令 $w_i=(2/3)_i/i!$、$C_N=(2/3)_N/N!$，$Q_i=[B^i]Q(B)$。R1229.2 的二项系数式中 $2N+3=4/3$，故
$$
\frac{Q_i}{Q_0}=\frac{(-N)_i^2}{(4/3)_i i!},\qquad
\frac{w_iQ_i}{Q_0}=\frac{(5/6)_i^2(2/3)_i}{(4/3)_i(i!)^2}=d_i.
$$
右端恰是 [R1236](R1236-original-marked-jet-separated-triangular-source.md) (1236.1) 的原 Hahn 系数。于是保留原 $C(x)=\sum_{i=0}^N d_i/(x+i)$，定义实际输入矩
$$
L_A(x)=\sum_{i=0}^N\frac{w_i t_i}{x+i}.
$$
R1229.5–6 的原行给 $t_{N+1}=0$ 的零延拓，并有
$$
Q_i/9=(i+1)(i+2/3)t_{i+1}-(i+1/2)^2t_i\qquad(0\le i\le N).
$$
将两端乘 $w_i/(x+i)$、求和并移位；上端 $t_{N+1}=0$，新下端 $i=0$ 的前项可由 $i^2$ 添回，因为先在有理函数域中运算。对 $i\ge1$，$w_{i-1}i(i-1/3)=w_i i^2$。所以同一个 $t_iw_i$ 的系数准确为
$$
\frac{i^2}{i+x-1}-\frac{(i+1/2)^2}{i+x}
=\frac{(x-1)^2}{i+x-1}-\frac{(x-1/2)^2}{i+x}.
$$
两个商的多项式部分都为 $i+1-x$。结论是在整个 $\mathbf F_p(x)$ 中的身份
$$
\boxed{\displaystyle C(x)=\frac9{Q_0}\{(x-1)^2L_A(x-1)-(x-1/2)^2L_A(x)\}.}
\tag{1249.1}
$$

## 2. 一个全素数单位及其准确系数形式

在 $x=1$，$L_A(x-1)$ 至多有简单极，故完整乘积 $(x-1)^2L_A(x-1)$ 正则且为零。$L_A(1)$ 正则。R1194 (HA.14)、R1236.2 给 $C(1)=6 C_N$，从而
$$
\boxed{\displaystyle L_A(1)=-\frac83Q_0 C_N\ne0.}
\tag{1249.2}
$$
因 $-\ell=2/3$，$w_i=(-1)^i\binom\ell i$。又 $\ell$ 奇，$\binom{\ell+1}{i+1}=(\ell+1)\binom\ell i/(i+1)$，故完全等价的原多项式系数是
$$
\boxed{\displaystyle [B^\ell](1-B)^{\ell+1}T_A(B)=-(\ell+1)L_A(1)=\frac83(\ell+1)Q_0 C_N\ne0.}
\tag{1249.3}
$$
R1205 的负返回余核泛函为 $\mathfrak c(S)=[B^\ell](1-B)^{\ell+1}Q(B)S(B)$。本式保留自己的具体被乘多项式 $T_A$，没有据此消去 $\mathfrak c$ 中的 $Q$。

## 3. 同一实际输入读取两个原 jet

在 $x=1/6$，(1249.1) 给
$$
C(1/6)=\frac{25L_A(-5/6)-4L_A(1/6)}{4Q_0}.
$$
两个 $L_A$ 都正则：$i-5/6=i+N$ 在 $0\le i\le N$ 非零，$6i+1$ 也非零。由原 $C(1/6)=6M(1)$ 及 $e=0\iff M(1)=0$，得到
$$
\boxed{\displaystyle e=0\quad\Longleftrightarrow\quad25L_A(-5/6)=4L_A(1/6).}
\tag{1249.4}
$$

令 $Y_j=(2/3)_j^2(1/3)_j/((1/2)_j(1/6)_j j!)$，$Y(z)=\sum_0^NY_jz^j$，保持 R1234 的实际高半。R1236.5 在 $e=0$ 时直接给 $\mathcal I_{1/2}(MY)=-\sum_{j=0}^N Y_j C(j+1/2)/(6(j+1/3))$。代入 (1249.1)，得到同一 $T_A$ 的第二个准确线性泛函
$$
\boxed{\displaystyle
\mathcal I_{1/2}(MY)=-\frac3{2Q_0}\sum_{j=0}^N\frac{Y_j}{j+1/3}
\{(j-1/2)^2 L_A(j-1/2)-j^2L_A(j+1/2)\}.}
\tag{1249.5}
$$
这里 $j=0,N$ 均包含。$L_A(j\pm1/2)$ 分母的两倍为 $2i+2j\pm1$，在 $-1,\ldots,4N+1$ 之间且为奇数，因此无零。$j+1/3$ 也非零。由 [R1234](R1234-original-companion-dual-Cauchy-Green-and-high-half.md) (1234.7)，再乘 $3\delta^2\Gamma K C_N u_\ell/(32v_0^2u_N)$ 就是原 $K_4$，所有外因子为来自该篇的单位。这里 $K$ 是 HA.2 的原归一常数。

(1249.2) 在具体位置 $x=1$ 的非零性，与 (1249.4) 的两点差、(1249.5) 的带权读数各自保持准确位置。本文没有把这三个不同的线性泛函视为相同，也没有由它们推出 canonical CM Gram、自配对或原两 jet 的非同时消失。全篇为纸面证明。

## 4. 同一 Igusa 曲线的一个全局 Cartier 读数

令 $c_A$ 为 (1249.3) 的系数。R1229.3 的实际中心曲线 $u^m=r^{N+1}A(b)$、$p=2m+1$ 给 $u^p=u r^{2N+2}A^2$。于是原函数域中的亚纯微分准确为
$$
\frac{b T_A(B)}{u A(b)^2}\,db=u^{-p}\, b r^{2N+2}T_A(B)\,db.
$$
右端多项式 $b r^{2N+2}T_A$ 的 $b$ 次数至多 $9N+7<2p-1$，Cartier 可取的唯一幂是 $b^{p-1}$，其系数恰为 $c_A$，因为 $p-1=1+3(2N+1)$。底域系数在 $\mathbf F_p$，$b$ 是 separating 参数。使用同一 absolute Cartier 的 $\mathcal C(g^p\omega)=g\mathcal C(\omega)$ 得
$$
\boxed{\displaystyle
\mathcal C\!\left(\frac{bT_A(B)}{u A(b)^2}\,db\right)=c_A\frac{db}{u},\qquad c_A\in\mathbf F_p^\times.}
\tag{1249.6}
$$
这是实际曲线上的全局第二类输入。具体地，在 $A=0$ 的简单 SS 点，Kummer 分歧指数为 $m$、$\operatorname{ord}u=1$、$\operatorname{ord}db=m-1$，输入极阶至多 $m+2<p$。在 $r=0$ 的 CM 处，$\gcd(m,N+1)=1$，分歧指数为 $m$、$\operatorname{ord}u=N+1$，输入阶至少 $2N$。无穷远 $\deg(r^{N+1}A)=2m$，各几何分支不分歧、$\operatorname{ord}u=-2$，输入阶至少 $m-1$；其它处正则。相同的局部阶数使 $db/u$ 全纯。因 Cartier 把任一点的留数取 $p$ 次根，输出全纯又给原各点留数为零。本式的亚纯输入带有完整 $A^2$，没有将其认作原 CM 自 Gram。

该输出还是 R1215、R1216、R1219 的同一饱和中心方向。再次作用时 $db/u=u^{-p} b^2r^{2N+2}Q(B)^2\,db$，多项式次数至多 $2p-2$，所有 $b$ 幂均为 $2\bmod3$。唯一可取的 $p-1$ 幂却为 $1\bmod3$，故 $\mathcal C(db/u)=0$。从而 (1249.6) 的亚纯第二类输入到该中心、再到零，给一条准确长度二的 Cartier 链；输入允许 SS 极，不能视为全纯微分空间内部的二步 Jordan 链。
