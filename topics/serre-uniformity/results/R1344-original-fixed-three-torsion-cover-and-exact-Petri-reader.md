# R1344　原固定三挠覆盖的四个椭圆因子与准确 Raynaud–Petri 读取

2026-11-29。**已证明。** 保持原 $p=6N+5>37$、$m=(p-1)/2=3N+2$、$s^2=-3$、$s^p=-s$。本文给 R1061 的同一三挠线一个明确亏格四覆盖，确定实际两个角色的微分及乘法，并把原 $S_n$ 准确读为两条固定椭圆曲线之间的 Cartier 系数。所有箭头均在原三挠点上；本文不证明该系数非零，不从 superspecial 推出 Raynaud theta 光滑，也不证明原 $e=0$ 分支的 $K_4$ 为单位。

## 1. 原三挠线的真实三次覆盖

沿 R1061 §§1–4，令
$$
 C_0:V^2=R^6-108,\qquad
 E:V^2=U^3-108,\qquad q(R,V)=(R^2,V),
$$
$$
 Q=(0,-6s),\qquad h=q^*\frac{dU}{2V}=\frac{R\,dR}{V}.
 \tag{1344.1}
$$
原线为 $\mathcal L=\mathcal O_{C_0}(Q_z-Q_w)=q^*\mathcal O_E(Q-O)$。其具体三次 Kummer 覆盖使用 R1061 的
$$
 t_C=(V+R^3)/54,\qquad
 \eta^3=\frac{1-3s t_C}{1+3s t_C}.
 \tag{1344.2}
$$
原有序微分仍是 $u=\eta h$、$\nu=\eta^{-1}h$，不另选角色。

取
$$
 E_4:Y^2=X^3+4,\qquad
 \phi(X,Y)=
 \left(\frac{X^3+16}{X^2},
       \frac{Y(X^3-32)}{X^3}\right).
 \tag{1344.3}
$$
代入给目标方程，且
$\phi^*(dU/(2V))=dX/(2Y)$。
这是核为 $O,(0,2),(0,-2)$ 的三次同源；也可直接由该核的两条弦线相加得到 (1344.3)。因 $p>3$，它有限 étale。

原 base change $C_0\times_EE_4$ 的光滑完备化有明确函数域
$$
 \boxed{D:\quad Y^2=X^3+4,\qquad Z^2=X^3+16,}
$$
$$
 \boxed{\pi:D\longrightarrow C_0,\quad
 R=Z/X,\qquad V=Y(X^3-32)/X^3.}
 \tag{1344.4}
$$
两个平方类 $X^3+4$、$X^3+16$ 的有限零点简单且不相交，所以其合成对 $k(X)$ 次数四、连通。作为 $V_4$ 覆盖，它在六个有限零点和无穷点分歧，七处惯性均为二阶。因此
$2g(D)-2=-8+14=6$，即 $g(D)=4$。另一方面 (1344.4) 是上述 étale 三次同源的 base change，故 $\pi$ 是原 $C_0$ 的无分歧三次覆盖。

必须进一步核原 Kummer 刚化。由 $V^2=R^6-108$，
$$
 \frac{1-3s t_C}{1+3s t_C}
   =-\frac{V+6s}{R^3}.
$$
在 $D$ 上
$$
 (Y+2s)^3=X^3(V+6s).
$$
所以
$$
 \boxed{\eta=-\frac{Y+2s}{Z},\qquad
 \eta^{-1}=-\frac{Y-2s}{Z}.}
 \tag{1344.5}
$$
这正满足 (1344.2)，保留了其负号。反向可用
$$
 Z=-\frac{4s}{\eta-\eta^{-1}},\qquad
 Y=\frac{2s(\eta+\eta^{-1})}{\eta-\eta^{-1}},\qquad X=Z/R
$$
恢复同一函数域。故此处不是仅取一条与原线同阶的抽象三挠覆盖。

## 2. 四个实际椭圆因子及所有 Cartier 核

$D$ 的三个二次商分别为
$$
 E_4:Y^2=X^3+4,\quad E_{16}:Z^2=X^3+16,\quad
 C':W^2=(X^3+4)(X^3+16),\qquad W=YZ.
 \tag{1344.6}
$$
各商的 pullback、norm 给
$$
 J(D)\ \sim_{\,2\text{-power}}\ E_4\times E_{16}\times J(C').
 \tag{1344.7}
$$
这里的素于 $p$ 性不靠维数猜测。三个相应 involution 的和加恒等是到 $D/V_4=\mathbf P^1$ 的 trace，因而在 Jacobian 上为零；三个 pullback–norm 之和恰为 $[2]$，不同角色的交叉项为零。这给实际的二幂核同源。

令 $X=2x,\ W=8w$，则
$$
 C':\quad w^2=x^6+\frac52x^3+1.
$$
两条真正二次商由
$$
 S=x+x^{-1},\qquad T_\pm=\frac{w(x\pm1)}{x^2}
$$
给出：
$$
 \boxed{E_\pm:\quad
 T_\pm^2=(S\pm2)(S^3-3S+5/2).}
 \tag{1344.8}
$$
两个相应 involution 的乘积是 hyperelliptic involution，故同样
$J(C')\sim_{2\text{-power}}E_+\times E_-$。

两个短方程可以直接取得。对正号商先令
$x_0=(S+2)^{-1},y_0=T_+/(S+2)^2$，再令
$x_+=x_0/2+3,y_+=y_0/2$。对负号商先令
$x_0=(S-2)^{-1},y_0=T_-/(S-2)^2$，再令
$x_-=(9/2)x_0+3,y_-=(9/2)y_0$。于是
$$
 E_+:\ y_+^2=x_+^3-30x_++253/4,\qquad
 E_-:\ y_-^2=x_-^3-27/4.
 \tag{1344.9}
$$
特别地
$$
 j(E_+)= -12288000,\qquad j(E_-)=0.
 \tag{1344.10}
$$
例如正号 quartic 的二元不变量为
$I=90,\ J=-6831/4,\ 4I^3-J^2=-6561/16$，给出同一 $j$，无待定 twist 常数。

此处甚至不必把 $j$ 的 CM 分类作为 superspecial 的输入。$E_-$ 上
$P=(3,9/2)$ 为三挠点；商的标准坐标是
$$
 x'=x+\frac{54}{x-3}+\frac{81}{(x-3)^2},\qquad
 y'=y\frac{dx'}{dx},
$$
目标方程
$$
 y'^2=x'^3-270x'-6831/4
$$
正是 $E_+$ 的 $-3$ 二次 twist。因此 $E_+$ 与 $E_-$ 在代数闭域上素于 $p$ 三同源。

对于任意 $c\ne0$ 的 $y^2=x^3+c$，当 $p\equiv2\pmod3$ 时，
Cartier 在 $dx/y$ 上读 $(x^3+c)^m$ 的 $x^{p-1}$ 系数，因次数模三不合而为零。故 $E_4,E_{16},E_-$ 均 supersingular，$E_+$ 亦然。上述实际素于 $p$ 同源对 $p$-divisible group 为同构，或直接用 pullback 的四个 Hodge 直和，得到
$$
 \boxed{\mathscr C_D|_{H^0(D,\Omega_D^1)}=0,\qquad a(J(D))=4.}
 \tag{1344.11}
$$
这就是此固定亏格四 Jacobian 的 superspecial 性；它不含任何 theta 光滑性结论。

## 3. 原 deck 角色和全部微分尺度

在 $D$ 上取实际基
$$
 \omega_1=\frac{dX}{Y},\quad
 \omega_2=\frac{dX}{Z},\quad
 \omega_3=\frac{dX}{YZ},\quad
 \omega_4=\frac{X\,dX}{YZ}.
 \tag{1344.12}
$$
它们全纯且按 (1344.6) 的三个非平凡 $V_4$ 角色线性独立，故构成 $H^0(D,\Omega_D^1)$ 的全基。直接微分 (1344.4) 得
$$
 \pi^*(dR/V)=\omega_4/2,\qquad \pi^*h=\omega_1/2.
 \tag{1344.13}
$$

三次 deck 可以取 $E_4$ 上平移 $(0,2)$ 的 lift。其函数式为
$$
 X'=\frac{4(2-Y)}{X^2},\qquad
 Y'=2+\frac{16(2-Y)}{X^3},\qquad
 Z'=\frac{ZX'}X.
$$
最后一式保证原 $R=Z/X$ 不动，目标 $V$ 也由同源不动。利用平移保持 $dX/Y$，严格有
$$
 \sigma^*\omega_2=-\frac12\omega_2+3\omega_3,\qquad
 \sigma^*\omega_3=-\frac14\omega_2-\frac12\omega_3.
 \tag{1344.14}
$$
令 $\zeta=(-1+s)/2$，则 $\omega_2+2s\omega_3$、$\omega_2-2s\omega_3$
的特征值分别为 $\zeta^2,\zeta$。结合已经固定的 (1344.5)，原有序两个 section 正好是
$$
 \boxed{
 \pi^*u=-\frac{\omega_2+2s\omega_3}{2},\qquad
 \pi^*\nu=-\frac{\omega_2-2s\omega_3}{2}.}
 \tag{1344.15}
$$
其中 $\pi^*$ 在此也表示原 Kummer section 在该覆盖上的平凡化。两者的乘法严格满足
$$
 (\omega_2+2s\omega_3)(\omega_2-2s\omega_3)=\omega_1^2,
 \qquad u\nu=h^2.
$$
这既保留角色的顺序，也保留原线乘法的刚化。

## 4. 一条明确的固定椭圆 primitive

在 $\mathbf F_p[T]$ 中定义
$$
 P(T)=\sum_{i=0}^{N}a_iT^i,\qquad a_0=1,\qquad
 \frac{a_i}{a_{i-1}}=-\frac{6i-1}{16(6i+2)}\quad(1\le i\le N).
 \tag{1344.16}
$$
所有分母为 $p$ 单位。这亦可写作前 $N$ 次的
$\,{}_2F_1(1,5/6;4/3;-T/16)$，但证明只用显示的有限递推。令
$$
 \boxed{F_2=\frac{XZ}{16}P(X^3).}
 \tag{1344.17}
$$
在 $E_{16}$ 上直接算：
$$
 dF_2=
 \frac{(16+5T/2)P+3T(T+16)P'}{16Z}\,dX,\qquad T=X^3.
$$
正次项由 (1344.16) 两两消去；最高项的系数含 $6N+5=p$，也为零，常数为 $16$。故
$$
 \boxed{dF_2=\omega_2.}
 \tag{1344.18}
$$
它是实际 $E_{16}$ 上的有理函数，拉到 $D$ 后仍是同一个 primitive。该函数的极在椭圆原点，次数为 $p$；不使用独立选择的形式原函数。

由 (1344.11)，另可取某个全有理 $F_3$ 满足 $dF_3=\omega_3$。这里只用 Cartier 的函数域 exactness 判据保证存在；下文的读数完全不依赖 $F_3$ 的选择，且不需要计算它。

## 5. 原 Raynaud–Petri 标量的精确读取

本节先严格采用 R1061 §4 的**绝对 Cartier**：
$$
 \beta(\alpha,\beta)=\mathscr C(F_\alpha\beta),\qquad
 dF_\alpha=\alpha,\qquad
 \mathscr C(c\alpha)=c^{1/p}\mathscr C(\alpha).
$$
特别 $s^{1/p}=-s$。这与 Tong 的局部 exact differential bundle 上的标准交替配对一致。

由 (1344.15) 可取
$F_u=-F_2/2-sF_3$。去掉 $d(F_2^2)$、$d(F_3^2)$、$d(F_2F_3)$ 后，
$$
 F_u\nu\equiv -sF_2\omega_3\pmod{d\,k(D)}.
$$
因此
$$
 \boxed{\beta_D(u,\nu)=s\,\mathscr C_D(F_2\omega_3).}
 \tag{1344.19}
$$
这里的正号来自 $\mathscr C(-s\,\cdot)=s\,\mathscr C(\cdot)$；不能只在普通双线性代数中删掉此 Frobenius。

现在 $F_2\omega_3$ 已完全下降到另一实际椭圆商 $E_4$：
$$
 F_2\omega_3=\frac{X P(X^3)}{16Y}\,dX
 =Y^{-p}\frac{X P(X^3)(X^3+4)^m}{16}\,dX .
$$
分子最高 $X$ 次为 $12N+7=2p-3$，全部次数为 $1\pmod3$。Cartier 仅有 $p-1$ 这一槽，故
$$
 \boxed{\mathscr C_D(F_2\omega_3)=c_p\,\omega_1,\qquad
 c_p=\frac1{16}[T^{2N+1}]P(T)(T+4)^m\in\mathbf F_p.}
 \tag{1344.20}
$$
没有额外输出槽，也没有未消的有限极或无穷极。给定的次数界同时证明结果全纯。

另一方面，R1061 (1061.5) 在同一有序输入上给
$$
 \beta_{C_0}(u,\nu)=\frac{S_n}{s}\,h.
$$
有限 étale pullback 与 Cartier 配对相容，结合 (1344.13)、(1344.19)–(1344.20)，准确得到
$$
 \boxed{\quad
 S_n=-6c_p
 =-\frac38[T^{2N+1}]P(T)(T+4)^m.
 \quad}
 \tag{1344.21}
$$
这是同一个原 $S_n$ 的数值身份；并非仅零性等价，也没有把新的单位改名吸收进去。

若改用线性的**相对 Cartier**，(1344.19) 的外部系数应保为 $-s$，输出在 $D^{(p)}$ 上。随后与本文所用绝对模型识别时，目标的 $s$ 取 $s^p=-s$，恢复 (1344.19)。同一篇计算不得同时采取“外部 $s$ 不变”和“目标 $s$ 不 twist”两种互相不容的约定。

## 6. 已支付的几何内容与下一接触阶

本文得到的是原三挠 cover 的精确方程、实际素于 $p$ 四因子分解、两个原角色的微分以及同一 Petri 乘积的全系数。相同形状的 genus-four cover 已在 R1315/R1322 出现；本文新增的是与 R1061 固定 $\mathcal L$、其 Kummer 函数和有序 section 的完整识别，以及 (1344.21) 的绝对尺度。

(1344.11) 只保证各 regular differential exact。它不保证
$\mathscr C(F_2\omega_3)$ 非零。即使 $c_p=0$，四个椭圆因子的 supersingular 性也没有矛盾。由 R1061，$c_p=0$ 正是原 $S_n=0$、目标 Raynaud–Petri 梯度消失的分支。

同样，原双参数 Fourier 曲线的临界 fibre 只有一个二重根，以及横向二阶系数为单位，并不限制其 Picard 方向的高接触。要从这条固定盖继续推出原 $e=0$ 时的 $K_4\ne0$，仍须把同一 Picard deformation 的下一实际 Cartier 乘积接入上面的两个 primitive，或给等价的完整局部交数证明。本文不以 $D$ 的 superspecial 性、Jacobian 的有理分解、一般模空间光滑性或新的辅助端点单位替代该步骤。

## 来源与核验范围

- R1061 §§1–5，特别 (1061.2)–(1061.5)：原 $C_0$、三挠线、Kummer 刚化和有序 Petri 规范；§§10–11 为已经登记的另一原函数，不在本文重作。
- R1322 §1：同一三次同源上的移动双覆盖及原两角色；本文在固定分支给出 (1344.4)–(1344.5) 的独立方程验证。
- Jilong Tong, *Diviseur thêta et formes différentielles*, Math. Z. **264** (2010), 521–569，§1.2.1、Proposition 1.2.1.1（印刷 pp.526–527，作者 PDF pp.6–7）：局部配对 $(df,dg)\mapsto\mathscr C(f\,dg)$。作者原文：<https://www.math.u-bordeaux.fr/~jtong/Recherche/Theta.pdf>。本文不调用其针对一般曲线、ordinary 曲线或 $p$ 挠点的光滑性定理。
- 全文纸面证明，未运行数学程序。O2 独核 (1344.16)–(1344.21) 的导数、$1/16$ 尺度、唯一 Cartier 槽和绝对半线性符号。
