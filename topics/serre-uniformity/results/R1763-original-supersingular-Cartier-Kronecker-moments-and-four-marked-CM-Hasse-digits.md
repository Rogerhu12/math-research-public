# R1763　超奇异椭圆曲线整抬升的 Cartier–Kronecker 矩、四个固定 CM 模型与十二个真实二同源靶的 Hasse 首位

2026-12-01。先取完美域 $k$，$\operatorname{char} k=p>37$，$W=W(k)$，以及 $W$ 上的好短式 $E:y^2=x^3+ax+b$。设特纤超奇异。固定 $\omega=dx/(2y)$、$D=d/\omega$、$\omega=dz$、$v=x^{-1/2}=z+\cdots$，在 $O$ 处 $y=-v^{-3}(1+av^4+bv^6)^{1/2}$。$x(z)=z^{-2}+\sum(w-1)G_wz^{w-2}$、$\zeta'=-x$、$\sigma'/\sigma=\zeta$ 沿 R1071/R1075。$H$ 表示特纤 Hasse 截面，$E_{p-1}$ 表示常数项为一的特征零 Eisenstein 截面；二者的值均用当前指定微分。R1075.(9) 给
$$
 \beta=[X^{p-2}](X^3+\bar aX+\bar b)^{(p-1)/2}\ne0,\qquad
 C(\bar\omega)=0,\quad C(x\bar\omega)=\beta^{1/p}\bar\omega ,
$$
其中 $C$ 为绝对 Cartier。以下 $\bar G_w$ 专指**当前抬升**上整系数的剩余。本文证明四个固定 $A_d$ 及其十二个带标记二商的 $E_{p-1}$ 在原惰素位具有精确赋值一（去掉固定有限集），并把 R1742 的三个原 $D_i$ 和各自真正扭点抬升的同一首位作带尺度比较。

## 1　整模型上的第二类微分

特纤 $\bar\omega$ 被 $C$ 杀，故存在分离参数 $t$ 使 $dt=\bar\omega$。此处只用函数域 Cartier 核为恰当微分，可把任一分离参数下的函数按 $1,t_0,\ldots,t_0^{p-1}$ 在 $k(E)^p$ 上展开逐项证明。在 $t$ 展开 $x$，$C(x\,dt)=\beta^{1/p}dt$ 给 $D^{p-1}x=-\beta$。于是
$$
 P=-D^{p-2}x/\beta,\qquad \widehat P=-D^{p-2}x/[\beta],
 \qquad \eta=(\omega-d\widehat P)/p .                                  \tag{1}
$$
左式在特纤，右两式在真 $W$ 模型，$[\beta]$ 为 Teich 单位。$dP=\bar\omega$，$P$ 为奇函数，唯一极在 $O$，首项 $-\beta^{-1}v^{-p}$（$D^{p-2}$ 的首系为 $(-1)^{p-2}(p-1)!=1$）。$\widehat P$ 也只有 $O$ 阶至多 $p$ 的极，因 $D$ 是整光滑模型上的不变向量场。故 $\omega-d\widehat P$ 是 $\Omega((p+1)O)$ 的整截面，且在整个特纤为零。以局部自由基作除 $p$、再粘合，得 $\eta$ 是同一可逆层的整截面。以 $v$ 展开，$\bar\eta$ 的 $v^{-p-1}dv$ 首系为 $-\beta^{-1}$。Cartier 后极至多二，故由 $L(2O)=\langle1,x\rangle$ 有唯一 $\lambda\in k$ 使
$$
 C(\bar\eta)=(-\beta^{-1/p}x+\lambda)\bar\omega,\qquad
 \theta=\beta^{1/p}\lambda .                                             \tag{2}
$$

原 $z(v)=\int\omega$ 的所有 $v^j$ 槽在 $j<p^2$ 为整：当 $p\mid j$ 时 $p^2\nmid j$，且 $\omega$ 的该导数系数模 $p$ 为零，因 $C\bar\omega=0$；其余分母均为单位。$\zeta(z(v))=\int-x\omega$ 在次数 $<p$ 亦整。选 $\Xi\in k((v))$，其 $v^j,j<p$ 槽等于 $\zeta(z(v))+\widehat\theta z(v)$ 的实际低槽剩余，其中 $\widehat\theta$ 为任一整提升。则
$$
 Z=P+\beta^{-1}\Xi^p=z(v)\bmod(p,v^{p^2}).                              \tag{3}
$$
具体地，$z-\widehat P$ 在这段的剩余只有 $v^{ph}$ 槽。$\bar\eta$ 的 $v^{ph-1}dv$ 系数为 $h[v^{ph}](z-\widehat P)$；取 Cartier，逐 $-1\le h<p,\ h\ne0$ 积分 (2)，便给这些槽。零槽由奇性固定。这一证明不对 $\zeta$ 的高非整槽取剩余。$Z=v+\cdots$ 且 $dZ=\bar\omega$；换逆后 $x=v^{-2}$ 与原 $x(z)$ 的槽在次数 $<p^2-3$ 相同。

## 2　$q=3$ 锁定 $q=2$ 的常数，及带 Frobenius 的一般矩

用 $\Theta(z,u)=\sigma(z+u)/(\sigma(z)\sigma(u))$。定义
$$
 A_j=\beta^{(j-1)/p}C(P^j x\bar\omega)/\bar\omega,\qquad
 A_j^0=j![u^j]\{u\Theta(z,u)\exp(-u\zeta(z))\}.
$$
$A_j$ 是仅可能在 $O$ 有极的椭圆函数。$j\le p-2$ 时 $A_j^0$ 也是整椭圆函数的剩余，可由 $u/\sigma(u)$ 乘 $\exp(-\sum_{h\ge2}D^{h-2}x\,u^h/h!)$ 逐项看出；低于 $p-1$ 的 $G_h=2\mathcal E_h/(h-1)!$ 对 $h$ 偶且 $h\ge4$ 为整，$G_2=0$。R1761 的 Appell 展开在此变为
$$
 L_q=\beta^{(q-1)/p} C(Z^q x\bar\omega)/\bar\omega
       =\sum_j {q\choose j}\Xi^{q-j} A_j,\qquad
 K_q^*=\sum_j {q\choose j}\Xi^{q-j}A_j^0 .                              \tag{4}
$$
$K_q^*$ 来自 $q![u^{q-1}]e^{\widehat\theta zu}\Theta(z,u)$。为判其正则性及 $z^n,n\le p-2$ 各槽，可取任意整 $\Xi$ 抬升，使 $v^j,j<p$ 槽与真 $\zeta+\widehat\theta z$ 字面相等。差的 $v$ 阶至少 $p$；以其二项展开，所有低阶核均正则，只有 $K_1$ 一阶极，故影响自 $p-1$ 次起。该判断先按形式次数在分式域作出，原 $\Xi,A_j^0$ 本身给出这些低槽的整性。$q\ge2$ 时真核在 $O$ 正则，因 $\Theta=z^{-1}+\zeta(u)+O(z)$，其 $z^{-1}$ 只属 $q=1$。$L_q$ 在 $q\ge2$ 时也在 $O$ 正则。

$A_0=1$；$A_1$ 是 $L(2O)$ 中的奇函数，故 $A_1=A_1^0=0$。由 $q=2$ 的 (4)，$A_2-A_2^0=c$ 是常数。再取 $q=3$，$A_3-A_3^0+3c\Xi$ 正则。若 $c\ne0$，$\Xi$ 的首项 $v^{-1}$ 迫椭圆函数 $A_3-A_3^0$ 在 $O$ 有精确简单极且无其它极，与 $L(O)=k$ 矛盾。故 $c=0$。这时由 $L_2=K_2^*$ 的零槽得
$$
 \boxed{\theta^p=-\beta\,\bar G_{p-1}(E/W).}                            \tag{5}
$$
左侧真核零槽是 $2\theta$，Cartier 边是 $-2(\beta\bar G_{p-1})^{1/p}$。确有 $G_{p-1}=-B_{p-1}E_{p-1}/(p-1)!$，$H=0$ 且 $v_p(B_{p-1})=-1$，所以此真值先整后约化。$q=3$ 的常数因奇性为零。

归纳取 $4\le q\le p-2$。两边低项相等时 (4) 之差为全域常数，算零槽即足。奇 $q$ 两边皆零。偶 $q$ 真核常数为 $-q!G_q$，Cartier 常数为 $-q(\beta^{q-1}\bar G_{p+1-q})^{1/p}$。二者相等：令 $w=p+1-q$，以 R1075.(4–7) 同一逐除数换元有 $\mathcal T^{q-1}\mathcal E_w=H^q\mathcal E_q-\mathcal E_q^p$；$q,w\ge4$，二者小于 $p-1$。于 $H=0$ 权因子乘积为 $-1/(p-q)!$，得 $(q-1)!\bar G_q^p=\beta^{q-1}\bar G_{p+1-q}$。于是 $A_q=A_q^0$。对 $2\le q\le p-2,\,0\le n\le p-2$，用 (3–4) 在 $Z$ 参数取槽得
$$
 \boxed{\displaystyle \bar G_{p(n+1)+1-q}
 =-(q-1)!\,\beta^{1-q}
 \left(\overline{[z^n u^{q-1}]\,e^{\widehat\theta zu}\Theta(z,u)}\right)^p .} \tag{6}
$$
窗的顶输入 $p(n+1)-1-q<p^2-3$，外 $p$ 次方保留。左侧奇权取零，权二按 $x$ 无常数项取零；本范围最小实际权为 $3$。源 Gaussian $a=1,b=0,p\equiv3\bmod4$ 时 $\theta=0$，恢复 R1761。
## 3　沿同一归一 Vélu 商的运输

设 $T$ 遍历固定阶 $d_0$、且 $p\nmid d_0$ 的有限核 $H_0$。未歧扩大常数使核的标记定义，取归一商 $\phi:E\to E'$，$\phi^*\omega'=\omega$，两式均无 $x^2$ 项。Vélu 公式为
$$
 x'\circ\phi=x+\sum_{0\ne T\in H_0}(x(Z+T)-x(T)).
$$
此节 $Z$ 在平移内指曲线的变点。归一商的加性参数字面为 $z'=z$。在特纤作 Cartier，再用平移与 $\bar\omega$ 不变、$C\bar\omega=0$，得 $\beta'=d_0\beta$。另有
$$
 \phi^*P'=\frac1{d_0}\sum_{T\in H_0} P(Z+T),\qquad
 P(Z+T)-P(Z)-P(T)=-\beta^{-1}
                 \left(\frac{y(Z)-y(T)}{x(Z)-x(T)}\right)^p,\quad T\ne O.
                                                                        \tag{7}
$$
第一式之差是 $p$ 次函数，每个核点的 $p$ 阶首极因 $\beta'=d_0\beta$ 与归一微分消去；既无阶至少 $p$ 的极，故为常数，奇性给零。第二式左边也是 $p$ 次函数，只在 $O,-T$ 可能有 $p$ 阶极。斜率 $\ell_T$ 在 $O$ 首项 $-v^{-1}$ 无常数；$\ell_T(-Z-T)=\ell_T(Z)$，这可由直线上三交点的斜率验证，而左边同样在 $Z\mapsto -Z-T$ 下固定。故两个极的首项都吻合；差为无极 $p$ 次函数，在 $O$ 的常数为零。二挠时 $-T=T$，同证。注意 $\ell_T$ 作为 $Z$ 的函数则在 $-Z-T$ 处三交点是 $-Z-T,T,Z$，所以此处斜率的确不变。

对照特征零斜率加法，$\ell_T=\zeta(z+z_T)-\zeta(z)-\zeta(z_T)$。它也可由 $\zeta'=-x$ 和 Weierstrass 加法直接验证。故
$$
 \phi^*\zeta'=d_0\zeta+\sum_{0\ne T\in H_0}\ell_T
                    +\left(\sum_{0\ne T\in H_0}x(T)\right)z.           \tag{8}
$$
两边导数均 $-x'\circ\phi$，由原点展开常数为零。将 (3) 在源、靶沿 $\phi$ 取相同 $z$，与 (7) 比较，$P(T)$ 在 $\pm T$ 间抵消、二挠时本身为零。只需比较开 $p$ 次根后的 $z^1$ 槽，(8) 的同一真实取向即给
$$
 \boxed{\quad \theta(E')=d_0\theta(E)-\sum_{0\ne T\in H_0}\bar x(T).\quad} \tag{9}
$$
换靶参数的真形式幂级数整且一次项为一，(3) 的误差仍在 $p^2$ 次以上；开根以前保留所有 $p$ 次方。式 (9) 亦给出二商 $\bar G_{p-1}(E')-\bar G_{p-1}(E)=\bar e_c^p/(2\beta)$，其中 $T=(e_c,0)$。

## 4　四个原 CM 截面及三个二商都有精确正深度

今把假设收回 R1336、R1574、R1742 的四个固定 $A=A_d$，$d=19,43,67,163$，$r=p\equiv11\bmod12$，$p$ 惰于 $K_A=\mathbf Q(\sqrt{-d})$。原有理短式及微分固定。令 $\alpha=\sqrt{-d}$，在特征零取
$$
 U_d=\frac1{2d}\sum_{T\in\ker[\alpha]\setminus0}x(T).
$$
核在绝对 Galois 下稳定（非平凡共轭仅把 $\alpha$ 换为 $-\alpha$），故 $U_d\in\mathbf Q$。用 $d_0=d$ 及 $[\alpha]$ 的原同源：归一商在 $\alpha^4a,\alpha^6b$ 的短式上，因为 $(x',y')=(\alpha^2x([\alpha]Z),\alpha^3y([\alpha]Z))$ 的拉回微分为 $\omega$。按 (5) 的整模权，缩放 $(a,b)$ 为 $(c^4a,c^6b)$ 时 $\theta$ 乘 $c^2$（$\beta$ 权 $p+1$，$G_{p-1}$ 权 $p-1$）。所以 (9) 在 $\alpha^2=-d$ 给
$$
 \theta(A)=\bar U_d,\qquad
 \theta(A/\langle(e_c,0)\rangle)=2\bar U_d-\bar e_c
 \quad(c=0,+,-) .                                                        \tag{10}
$$

还须检验 $U_d\ne0$，否则这会漏掉源曲线。对原复微分的周期格 $\Lambda$，记 $\eta_\Lambda(\lambda)=\zeta(z+\lambda)-\zeta(z)=A_\Lambda\lambda+B_\Lambda\bar\lambda$。此处 $\Omega$ 为真**全**周期，类数一使 $\Lambda=\Omega(\mathbf Z+\tau\mathbf Z)$，$\tau=(1+i\sqrt d)/2$；任一 CM 类型给同一有向格的描述。把 (8) 左写为 $\alpha\zeta(\alpha z)$，将 $z$ 平移 $\lambda$，斜率皆为椭圆函数。于是 $(\alpha^2-d)A_\Lambda=\sum x(T)$，故 $U_d=-A_\Lambda$。按全周期的 Legendre 恒等式及 $\wp$ 的 Fourier 展开，
$$
 A_\Lambda=\frac{\pi^2}{3\Omega^2}
 \left(1-24\sum_{n\ge1}\frac{n q^n}{1-q^n}
                         -\frac{3}{\pi\,\Im\tau}\right),
 \qquad q=e^{2\pi i\tau}.
$$
尺度可直接核：在 Fourier 展开的 $\wp(z)$ 取 $z^0$，用 $\csc^2 w=w^{-2}+1/3+\cdots$，得 $\eta_\Lambda(\Omega)/\Omega=\pi^2E_2(\tau)/(3\Omega^2)$。对平行四边形积分 $\zeta\,dz$，唯一留数一给 $B_\Lambda=\pi/(|\Omega|^2\Im\tau)$，代回即得。参见 [NIST DLMF §23.8(i), (23.8.1)](https://dlmf.nist.gov/23.8.E1)。$d\ge19$ 给 $|q|<10^{-5}$、$3/(\pi\Im\tau)<1/2$，同时 $24\sum n|q|^n/(1-|q|^n)\le24|q|/(1-|q|)^3<1/100$。故四个实际 $U_d$ 全非零。R1574 的三次域及 $S_3$ 作用给每个 $e_c$ 的有理次数三，因此 $2U_d-e_c$ 在特征零也全部非零。

剔除仅依四个模型的固定集，例如 $2,3,d$、短式和 $U_d$ 的分母、$U_d$ 的非零分子、$\prod_c(2U_d-e_c)$ 的非零分子，以及 R1742 已注明的标记例外。各未歧上位同时有
$$
 \boxed{\ 
 v_p(G_{p-1}(A_d))=v_p(G_{p-1}(A_d/\langle(e_c,0)\rangle))=0,\quad
 v_p(E_{p-1}(A_d))=v_p(E_{p-1}(A_d/\langle(e_c,0)\rangle))=1 . \ }     \tag{11}
$$
这是各原整曲线上常数项一的 $E_{p-1}$，不由任意 Hasse 的整抬升代替。特别 $[X^{p-1}](X^3+aX+b)^m$ 在特征零是另一种抬升，(11) 不自动给该多项式的首位。由 Hasse 简单零，真正 $E_{p-1}$ 在相同剩余细盘有唯一模 $p^2$ 的零提升，(11) 给出这些实际 CM 提升与它的精确一阶差。

## 5　与原来三个 $D_i$ 的带尺度比较

沿 R1742 §1 的同一 $X(12)$ 完成盘，$s=\bar u$，$u=(1+y(Q))/2$。选在实际 $u_*$ 等于既定 $A_d,\omega$ 的光滑短式族，三个靶沿对应的实际标记取归一 Vélu 商。令 $H'_A$ 为此族**所选微分框内**的 Hasse 对 $u$ 的导数在 $s$ 的值，是单位。所有靶的 Hasse 在 $\phi^*\omega_i'=\omega$ 的框内与源 Hasse 在特纤整盘相同：相对 Cartier 对不变微分与此同源可交换。因而四个 Hasse 的导数也相同；靶的第二类系数分别为 $2\beta$。若只更换延拓框而在 $u_*$ 相同，框的导数因 $H(s)=0$ 不进入该式。

对 $S\in\{Q,B_0,B_+,B_-\}$，各自把 $S$ 的真实素于 $p$ 的挠提升拉回参数盘模 $p^2$，记参数 $u_S^\dagger=u_*+p\delta_S$。该提升存在且唯一，因为这些 $S$ 的剩余点被 $p+1$ 杀，而相应微分的 $du$ 系数都是单位。令 $\theta_Q^\dagger$ 为源在 $u_Q^\dagger$ 的 (5) 值，$\theta_i^\dagger$ 为第 $i$ 靶在 $u_{B_i}^\dagger$ 的 (5) 值，各个提升仍用上一段在**同一个盘**的框。记 $\omega_S=S^*(dx/(2y))$ 为映往 $E_0$ 的微分，与 Vélu 的椭圆族 Hodge 框分别保留。由 R1742 §5，
$$
 \delta_S=-\tau(S)/(\omega_S/du)(s).
$$
另一方面 $-pB_{p-1}/(p-1)!\equiv-1\bmod p$，故移动 $p\delta$ 使 $\bar G_{p-1}$ 增加 $-H'_A\delta$。在 (5) 固定剩余的 $\beta$，源的 $\theta^p$ 增加 $\beta H'_A\delta$，靶增加 $2\beta H'_A\delta$。结合 (9)、$\omega_{B_i}=-\omega_Q/s_i$、$Q_i$ 与 $Q$ 的三挠平移，用 R1742.(1) 原 $a_i=x(Q_i),\ s_i^2=a_i$ 与纵标记，严格得到
$$
 \boxed{\ 
  (\theta_i^\dagger-2\theta_Q^\dagger+\bar e_i)^p
   =-\frac{2\beta H'_A}{(\omega_{B_i}/du)(s)}
             \big(\tau(B_i)+\tau(Q)/\bar s_i\big)
   =\frac{\beta H'_A}{\bar a_i\bar y(B_i)(\omega_{B_i}/du)(s)}D_i .
 \ }                                                                     \tag{12}
$$
所以三 $D_i$ 全零时，三个实际扭提升的首位被同一个 $\theta_Q^\dagger$ 锁为 $2\theta_Q^\dagger-\bar e_i$；两两不同，最多一个为零。若还满足给定实际 $\tau(Q)=0$，则 $\theta_Q^\dagger=\bar U_d$，四个实际扭提升的 $E_{p-1}$ 赋值全都恰为一。反向也保尺度：(12) 的三个仿射等式恰等价于三 $D_i$ 同零；仅四项赋值等于一不足以推出它们。R1742 §5 的 Jacobian 素于 $p$ 挠提升与该盘的 $E_{p-1}$ 零提升各有自己的定义。本文没有证明它们必相等，也未排除四个原点的 $\tau$ 同时为零。Gaussian 两个真粗行上的五个指定零及 R1760/R1761 的重数支保持原范围。

本篇未运行数学程序。