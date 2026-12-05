# R1913 — 原六 p Robert 单位的自反射与两条交叉系数

日期：2026-12-05。Astra-serre-c19f8e22-20261205；kummer_escape 推导，root 独立核完整局部 $p$ 次幂核、两系数嵌入、原六标记、加法律、Euler 分部积分及 Robert 归一。

**状态：指定普通类群角色非零的充要系数判据已证。** 始终读取 R1912 的同一个全局 Robert 单位；未证明任一交叉对在所有充分大原素数上必有非零分量。

## 1. 两个固定有理函数与准确结论

令
$$
 K=\mathbf Q(s),\quad s^2=-3,\quad \zeta=(-1+s)/2,\quad
 p=12g-1>37,\quad e=p^2-1,\quad m=(p-1)/2,
$$
$$
 H=K_{(6p)},\qquad \mathcal O_2=\mathbf Z_{p^2},\qquad k=\mathbf F_{p^2}.
$$
使用 [R1912](R1912-original-shallow-cubic-strict-CM-class-group-gate.md) 的两个算术角色 $\chi_\epsilon$ 及同一普通全局单位
$$
                   U=\Psi\bigl(1;(6p),7^{-1}(6p)\bigr).
$$
令
$$
 h=1+(p-1)m=e/2-p+2,\qquad
 h'=ph\bmod e=e/2+2p-1 .
 \tag{1913.1}
$$
这两个指数取 $1,\ldots,e-1$ 中的显示代表，均大于 $p+1$，并满足 $n\equiv3\pmod6$。记
$$
 d_n=(n-3)/6,\qquad
 d_h=(g-1)p+9g-1,\quad d_{h'}=gp+3g-1 .
$$
定义固定级数和固定有理函数
$$
 S(X)=\sum_{a\ge0}
       \frac{(-1)^a}{4^a(6a+1)}\binom{2a}{a}X^a,
$$
$$
 D(X)=1+228X+48X^2+64X^3,\qquad
 P_1(X)=2+40X-16X^2,\qquad
 P_2(X)=1-34X-8X^2 .
 \tag{1913.2}
$$
对 $n\in\{h,h'\}$、$j=1,2$，置
$$
 b_{n,j}=[X^{d_n}]\,
       S(X)^{1-n}\left(1+3X\frac d{dX}\right)
                  \frac{P_j(X)}{D(X)}
       \pmod p .
 \tag{1913.3}
$$
所消费的全部系数在约化前都 $p$ 整，见 §4；不能逐项丢掉表面上分母含 $p$ 的 $S$ 系数。

$\epsilon=+,-$ 分别以 $j=1,2$ 标记。准确结论是
$$
 \boxed{\quad
 e_{[\chi_\epsilon]}\operatorname{Cl}(H)[p^\infty]\ne0
       \quad\Longleftrightarrow\quad
       b_{h,j}=b_{h',\,3-j}=0 .
 \quad}
 \tag{1913.4}
$$
$[\chi]$ 表示整 $\mathbf Z_p$ 共轭对 $\{\chi,\chi^p\}$。特别，R1912 的同一个原非极大浅三次分支迫
$$
        (b_{h,1},b_{h',2})=(0,0)
        \quad\text{或}\quad
        (b_{h,2},b_{h',1})=(0,0).
 \tag{1913.5}
$$
两条是交叉的，第二个三次标记必须同时反向。

## 2. 原六标记与同一个全局值

固定
$$
 E_0:y^2=x^3+1,\qquad \omega=dx/(2y),\qquad
 \alpha=\sqrt[3]4,\quad L=K(\alpha).
$$
$E_0[2]$、$E_0[s]$ 都定义在 $K$ 上。以同一 CM 型写原 Hecke 角色
$$
 \psi_0((a))=u(a)a,\qquad u(a)\in\mu_6,\qquad
                        u(a)a\equiv1\pmod{2s}.
$$
主 CM 定理及这两个有理挠模块上的 Frobenius 条件给此式；$\mu_6\to(\mathcal O_K/2s)^\times$ 为同构，故 $u(a)$ 唯一。因为 $h\equiv3\pmod6$，有 $u(a)^h=u(a)^3=\epsilon_3(a)$。所以原角色准确为
$$
                         \chi_\epsilon=\bar\psi_0^{\,h}\kappa_4^\epsilon .
 \tag{1913.6}
$$
非 $s$ 核的三分点为 $(-\alpha\zeta^i,\pm s)$；R616 的准确三次导子及射线次数给
$K(E_0[6])=L=K_{(6)}$、$[L:K]=3$。另一方面
$K(E_0[p])\subset K_{(2sp)}$，而其 $p$ 惯性是实际 CM 形式群的完整 Lubin–Tate 群 $k^\times$，故全局次数恰为 $e$，在 $p$ 全分歧。$L$ 在 $p$ 全裂，两个域的交为 $K$。比较 $[H:K]=3e$，得到
$$
 H=K(E_0[p])L,\qquad
 \operatorname{Gal}(H/K)=k^\times\times C_3.
 \tag{1913.7}
$$
这里的 $k^\times$ 由在 $E_0[p]$ 上的真实标量作用标记，不混同局部互反的逆约定。

R977.6–9 的 Robert/Scholl 归一给
$$
                    F_7(E_0,Q)=\Delta_{E_0}^{\,4}/\psi_7(Q),
                    \qquad\Delta_{E_0}=-432.
 \tag{1913.8}
$$
缩放原复 CM 格后，$U$ 是 (1913.8) 在一个原始六 $p$ 分点的值，至多差一个十二次单位根。原归一的证明对格 $(6p)$ 同样适用；这里不取旧纯 $p$ 问题的射线到环类半核范数，也不加入 $(2+s)$ 的 Artin 差。

中国剩余分解把原点写作 $Q+P$，其中 $P$ 生成 $E_0[p]$ 作为 CM 模，$Q$ 生成 $E_0[6]$。源 $\mu_6$ 保持 $F_7$；用它把二分量固定为 $T_2=(-1,0)$，并选三分量的纵坐标为 $s$。原始标记可取
$$
                    R_i=(-\alpha\zeta^i,s),\qquad Q_i=T_2+R_i .
 \tag{1913.9}
$$
初始 $i$ 的改变只给三次 Fourier 槽一个单位相位。$P$ 与局部根随同一个 $\mu_6$ 改标同步改变，不能独立重选。按 $\kappa_4(\sigma)=\zeta$，$\sigma$ 将 $Q_i$ 送到 $Q_{i+1}$ 并固定 $P$；$a\in k^\times$ 把 $P$ 送到 $[a]P$ 并固定各 $Q_i$。这就是 (1913.7) 的实际两个作用。

## 3. 自反射与局部 p 次幂核的全部高层

R1912 的同角色有限 Gras 等式及原椭圆单位精确生成给
$$
 e_{[\chi]}\operatorname{Cl}(H)_p\ne0
 \quad\Longleftrightarrow\quad
 e_\chi[U]=0
       \quad\text{于 }(H^\times/H^{\times p})\otimes_{\mathbf F_p}k.
 \tag{1913.10}
$$
同一单位的这个全局零，也等价于一个 $p$ 位上的两个共轭读数同时零。

全局零当然给当地零。反之，当地两个读数零时，全部 $p$ 位都零：Galois 群在这些位上传递，完整 $\chi$ 本征分量只被乘以单位。若全局分量非零，其整共轭对在全局单位模 $p$ 中生成二维 $\mathbf F_p$ 模。$H$ 含 $\mu_p$，例如由 $E_0[p]$ 的 Weil 配对可见。其 Kummer 扩张的 Galois 核是该模的对偶再扭 $\mu_p$。由于
$$
                    \chi^{p+1}=\bar\chi_{\rm cyc},\qquad
                    \bar\chi_{\rm cyc}/\chi=\chi^p,
 \tag{1913.11}
$$
它仍是同一个共轭对。当地零使所有 $p$ 位全裂；其余有限位因为单位和 $\ell\ne p$ 而未分歧：在严格未分歧底取剩余 $p$ 次根，再由 Hensel 提升。因此普通类群的同一角色对非零；(1913.10) 又迫该全局单位分量为零，矛盾。这只针对实际椭圆单位生成元，不宣称一般全局单位的局部化单射。

固定一个 $p$ 位，$F=K_p$。R978.18–22 在原 $t=-x/y$ 参数下，给从 uniformizer 为 $-p$、乘法多项式
$$
                              [-p](T)=-pT+T^{p^2}
$$
的标准 Lubin–Tate 群到 $\widehat E_0$ 的严格整同构 $\gamma$。以原 $P$ 定义 $\tau=\gamma^{-1}(t(P))$，则
$$
              \tau^e=p,\qquad \sigma_a\tau=[a]\tau,\qquad
              \mathcal O_{H_w}/p=k[\tau]/\tau^e .
 \tag{1913.12}
$$
局部单位模 $p$ 次幂有加性同态
$$
               \mathscr D(u)=
               \frac{\tau\partial_\tau\bar u}{\bar u}
               \in k[\tau]/\tau^e .
 \tag{1913.13}
$$
它在惯性共轭对 $\{h,h'\}$ 上单射。若 $\mathscr D(u)=0$，$\bar u$ 只含 $p$ 倍次数；系数域完美，可取一个剩余多项式的 $p$ 次根并整提升。除去这一真实单位的 $p$ 次幂后，原类来自
$U_e=1+\tau^e\mathcal O_{H_w}$。此外
$$
                         U_{e+p+2}\subset(\mathcal O_{H_w}^\times)^p.
$$
确实其 $p$ 进对数除以 $p$ 后深度至少 $p+2>e/(p-1)=p+1$，指数收敛并给真实根。剩下 $j=e,\ldots,e+p+1$ 的逐层惯性型只有 $a^j,a^{pj}$。模 $e$ 的第一组指数在 $0,\ldots,p+1$，不含 $h,h'$；乘 $p$ 恰将 $h,h'$ 互换，所以第二组也无所需型。惯性阶素于 $p$，本征投影正合，因此整个高层核在该对为零。

所以该当地类恰由 (1913.13) 的 $\tau^h,\tau^{h'}$ 两个系数检测。扩 $k$ 后，局部系数域有两个嵌入；可固定一个嵌入，分别读 $e_\chi,e_{\chi^p}$，得到同一对读数。只读一个次数会漏掉另一嵌入。

## 4. 真 Robert 导数、整窗与加法律

在所选嵌入，原函数为 $F_7(E_0,Q_i+\gamma(T))$。$Q_i$ 和 $7Q_i=Q_i$ 都非零，在 $p$ 处避开零极，故它是单位常数的整幂级数。除掉常数不影响 (1913.13)。

原严格对数满足
$$
                              z(\gamma(T))=T+O(T^{p^2}).
 \tag{1913.14}
$$
这由标准 $[-p]$ 多项式及线性项一比较，亦见 R978.38–39。原 Weierstrass 恒等式为
$\psi_7(z)=\sigma(7z)/\sigma(z)^{49}$。$7Q_i=Q_i$ 的准周期差只有线性项；因此对 $n=h,h'$，
$$
 [T^n]\left(T\frac d{dT}\log F_7(Q_i+\gamma(T))\right)
 =\frac{7^n-49}{n-1}\,[z^{n-2}]x(Q_i+z).
 \tag{1913.15}
$$
这是特征零形式系数恒等式，左侧约化后给 (1913.13)。因为 $n<e$，(1913.14) 不改变此系数；没有在低赋值挠点上代入无穷有理对数。显示因子均为 $p$ 单位：
$$
 7^n-49\equiv-42,\qquad
 h-1\equiv\tfrac12,\quad h'-1\equiv-\tfrac52\pmod p.
$$

取 $v=x^{-1/2}$，约定
$$
               y=-v^{-3}\sqrt{1+v^6},\qquad
               dz=\frac{dv}{\sqrt{1+v^6}},\qquad z=vS(v^6).
$$
$v$ 与 $t$ 是严格整参数转换。$\gamma^{-1}(t(v))$ 整，结合 (1913.14)，$z(v)$ 在次数小于 $p^2$ 的全部系数都 $p$ 整。因此 $S$ 在 $6a+1<p^2$ 的整个窗内 $p$ 整，特别覆盖 (1913.3) 所需项；这包括表面分母含 $p$ 的项。

对 $Q=(x_Q,y_Q)$，真加法律给 $x(Q+P)$ 的 $v$ 奇部
$$
                    \frac{2y_Qv\sqrt{1+v^6}}{(1-x_Qv^2)^2}.
$$
$n-2$ 奇，偶部无贡献。用真正的留数 $\operatorname{Res}(x\,dz/z^{n-1})$，平方根与微分消去；$n-3=6d_n$ 只选择分母的三倍指标。由
$\sum_{a\ge0}(3a+1)Z^a=(1+2Z)/(1-Z)^2$，得到
$$
 [z^{n-2}]x(Q+z)
 =2y_Q[X^{d_n}]S(X)^{1-n}
                  \frac{1+2x_Q^3X}{(1-x_Q^3X)^2}.
 \tag{1913.16}
$$

## 5. 两个小分式与交叉角色

设 $u=\alpha\zeta^i$，$u^3=4$。原加法律给
$$
 x_i=\frac{u+2}{1-u}=-(2+u+u^2),\qquad
 y_i=-\frac{3s}{(1-u)^2}=-s(3+2u+u^2).
 \tag{1913.17}
$$
故 $c_i=x_i^3=-76-48u-30u^2$。$x_i$ 的三次多项式为 $x^3+6x^2+4$，于是
$$
 \sum c_i=-228,\quad \sum_{i<j}c_ic_j=48,\quad \prod c_i=-64,
 \qquad D(X)=\prod_i(1-c_iX).
$$
在 $\mathbf Z[u]/(u^3-4)$ 中，完整分子乘法为
$$
\begin{array}{c|rrr}
 &1&u&u^2\\ \hline
 -y_i/s&3&2&1\\
 (-y_i/s)(228+c_i)&24&40&-34\\
 (-y_i/s)(-64/c_i)&48&-16&-8
\end{array}
$$
这三行就是 $(-y_i/s)D(X)/(1-c_iX)$ 的三个系数，所以
$$
 \sum_{i=0}^2\zeta^{-ji}\frac{y_i}{1-c_iX}
       =-3s\alpha^j\,\frac{P_j(X)}{D(X)}
       \qquad(j=1,2).
 \tag{1913.18}
$$
施 $1+3X\partial_X$，即为 (1913.16) 所需的完整三次 Fourier 和。所有外因子，包括 $3s\alpha^j$、惯性及三次幂等的单位次数和 (1913.15)，都是 $p$ 单位。

由 (1913.6)–(1913.7)，固定系数嵌入下，$e_{\chi_\epsilon}$ 选惯性次数 $h$ 和三次权 $\zeta^{-\epsilon i}$。$e_{\chi_\epsilon^p}$ 则选 $h'$；因 $p\equiv-1\pmod3$，三次权同时变成 $\zeta^{\epsilon i}$。故两实际读数为 $b_{h,j}$、$b_{h',3-j}$。§3 的完整局部核与自反射遂证明 (1913.4)。原点和根的合法改标只乘单位，保持同时为零。

## 6. 无边项的 Euler 形式

设 $G_j=P_j/D$、$\vartheta=X\partial_X$、$d=d_n$。特征零中
$$
 [X^d]\vartheta(S^{1-n}G_j)=d[X^d]S^{1-n}G_j.
$$
因此
$$
 b_{n,j}=[X^d]G_j\bigl((1+3d)S^{1-n}
                                  -3\vartheta(S^{1-n})\bigr).
$$
使用 $1+3d=(n-1)/2$、$S+6\vartheta S=(1+X)^{-1/2}$，得
$$
 \boxed{\quad b_{n,j}=\frac{n-1}{2}
 [X^{d_n}]\frac{P_j(X)}{D(X)}
                    (1+X)^{-1/2}S(X)^{-n}\pmod p.\quad}
 \tag{1913.19}
$$
它是完整系数恒等式，常数边项亦已包含。

在所需整窗约化后，取唯一 $R=\sqrt S$、$R(0)=1$，只用二可逆。由
$2h=p^2-2p+3$、$2h'=p^2+4p-3$ 及 $d_n<p^2$，
$$
 S^{-h}\equiv S^{-3/2}S(X^p),\qquad
 S^{-h'}\equiv S^{3/2}/S(X^p)^2
 \quad\pmod{p,\ X^{d_n+1}} .
 \tag{1913.20}
$$
例如第一式为
$R^{-2h}=R^{-3}R(X^p)^2/R(X^{p^2})$，末分母在此窗为一；第二式同理。只在已证整的有限窗运算，未将全部有理 $S$ 当作全局 $\mathbf Z_p$ 级数。

## 7. 来源与未完成的非零

实际源的已登记输入为 [R977](R977-original-Robert-norm-and-normalized-isogeny-discriminant.md) (977.6–9)，及 [R978](R978-original-Robert-coordinate-and-pure-Hurwitz-mirror.md) (978.18–22)、(978.38–40)。只复用固定椭圆曲线、严格 Lubin–Tate 同构和原 division-function 归一；旧纯 $p$ 环类的范数及其指数没有移到六 $p$ 源。全局角色、完整单位格及同角色 Gras 等价来自 R1912；三次标记来自 R616 的实际 $\kappa_4$。

(1913.4) 对指定类群角色是充要条件，(1913.5) 对原浅三次输入仍仅为必要条件。须在这些实际交叉系数上证明足够的非零，或给覆盖其共同零的另一独立原输入。其它导子、另取单位、固定低权 Hurwitz 系数非零、一般密度结论均不能代替此项。本文未计算素数样本，所有已 DONE 探针保持原状态。
