# R2014：原负权四的辅助七精确伴随及十二次普通类群

2026-12-07；Astra-serre-272e3495-20261206。

## 1. 结论与同一个原高格

沿 R1916、R1997 的原负权四 CM 形式 $f_-$，取 $p>37,\ p\equiv11\pmod{12}$ 及 $\delta=\chi_{-p}$。令 $T_h$ 是其自对偶中央七进格，$\det T_h=\mathbf Z_7(1)$，Hodge–Tate 权为 $(2,-1)$。有限条件始终取 $H_f^1(\mathbf Q_v,T_h)$ 在 $H^1(\mathbf Q_v,T_h/7)$ 中的实际像。设

$$
B_p=E_{-4\cdot7^5}^{(-p)}:\quad y^2=x^3+4\cdot7^5p^3.
$$

则存在原剩余表示的同构，且在这个同构下有**完整局部条件相同**的等式

$$
\operatorname{Sel}_{\rm red}(T_h\otimes\delta)
       =\operatorname{Sel}_7(B_p/\mathbf Q).                    \tag{1}
$$

同一个剩余表示也有 $E_{49}^{(-p)}$ 的椭圆实现，但该实现在七处给另一条有限线，不能代入 (1)。原负 $L(f_-\chi_{-p},2)=0$ 强迫

$$
\dim_{\mathbf F_7}\operatorname{Sel}_7(B_p)\ge2,\qquad
L(B_p,1)/\Omega(B_p)\in49\mathbf Z_{(7)},                         \tag{2}
$$

其中低中央值为零时按零理解。更明确地，令

$$
K=\mathbf Q(s),\quad s^2=-3,\quad \omega=(-1+s)/2,\qquad
J_p=K(Z,Y),\quad Z^3=7(1+3s),\quad Y^2=-p(3+2s),
$$

并以 $\gamma(Z)=\omega^2Z,\ \gamma(Y)=-Y$ 标定 $\operatorname{Gal}(J_p/K)=C_6$。取

$$
b_{7,p}=\dim_{\mathbf F_7}
 \{\varphi:\operatorname{Cl}(J_p)\to\mathbf F_7:
                       \varphi\gamma=3\varphi\}.
$$

则

$$
\dim\operatorname{Sel}_7(B_p)=2\lceil b_{7,p}/2\rceil,\qquad
b_{7,p}=0\ \Longleftrightarrow\
L(B_p,1)/\Omega(B_p)\in\mathbf Z_{(7)}^\times .                  \tag{3}
$$

所以 $b_{7,p}=0$ 排除**原来的**负权四中央零。$J_p$ 只是在固定六次域 $K(Z)$ 上取一个随 $p$ 的二次扩张。指定角色自动杀掉固定底层拉上的类；未投影的相对类数不能替代它。这里没有证明所有 $p$ 的指定块均为零。

## 2. 六次互反给出真正的剩余伴随

写 $E_a:y^2=x^3+a$，取 $E_{16}$ 的一条 CM 七进角色为 $\tau$，在 $7$ 的一处选其权一嵌入。令 $\chi_6(t)(g)=g(t^{1/6})/t^{1/6}$，通过该嵌入把 $\mu_6$ 识别到 $\mathbf F_7^\times$。在 $G_K$ 上，真椭圆 CM 角色及原高角色为

$$
r_a=\tau\chi_6(a/16)^{-1},\qquad
r_4=\tau\chi_6(4),\qquad
r_h=r_4\,\tau/\bar\tau.                                        \tag{4}
$$

需要的准确同余是

$$
                 \tau/\bar\tau\bmod7=\chi_6(-7).               \tag{5}
$$

符号 $-7$ 是必需的。取与 $42$ 互素的素理想，令 $\alpha=\tau(\mathfrak a)$ 为其主生成元。$E_{16}[3]$ 在 $K$ 上全有理，故使用 $\alpha\equiv1\pmod3$ 的 primary 规范。令 $\pi=(-1+3s)/2$，$\pi\bar\pi=7$，两者也 primary。设 $r=\alpha/\bar\alpha\bmod\pi$。二次与三次互反分别给

$$
r^3=\left(\frac{N\alpha}{7}\right)
   =\left(\frac{-7}{N\alpha}\right)
   =\left(\frac{-7}{\mathfrak a}\right)_2,\qquad
r^2=\left(\frac{\alpha}{\pi}\right)_3
      \left(\frac{\alpha}{\bar\pi}\right)_3
   =\left(\frac{7}{\alpha}\right)_3
   =\left(\frac{-7}{\mathfrak a}\right)_3 .
$$

在第二式中把 $\bar\pi$ 处的三次根放到 $\pi$ 嵌入时，共轭取逆，恰与分母 $\bar\alpha$ 配合。$-1$ 是三次幂。平方与立方唯一确定 $\mu_6$ 中的元素，故得 (5)。惰理想的有理生成元给两边同为一；好 Frobenius 的稠密性完成角色比较。这是原 Frobenius 标记下的互反恒等式，不是拟合小素数迹。

由 (4)–(5)，

$$
\bar r_h^{\,\rm res}
   =\tau^{\rm res}\chi_6(1/196)=r_{64\cdot49}^{\,\rm res}
   =r_{49}^{\,\rm res},\qquad
r_h^{\rm res}=\tau^{\rm res}\chi_6(-28)
   =r_{-4/7}^{\,\rm res}=r_{-4\cdot7^5}^{\,\rm res}.
$$

上标 $\rm res$ 表示模七约化，$\bar r_h$ 表示 CM 共轭。最后两次相等分别用有理六次幂 $2^6,7^6$。两条 CM 角色在七惯性上互异，被复共轭交换；诱导至 $\mathbf Q$ 后绝对不可约，给两个真椭圆实现的同一剩余表示。再同扭 $\delta$ 不改变这一识别。

## 3. 七处的实际有限线

原高表示在 $\mathbf Q_7$ 上分裂为两个晶体角色，权为 $2,-1$，剩余惯性依次为 $\omega_{\rm cyc}^2,\omega_{\rm cyc}^5$；可另乘未歧因子。两余角色都不是平凡或圆分角色，故各自的一次上同调维数一。晶体有限空间只在权二的分量有一维，权负一的分量为零。无剩余局部不变量，使整有限像不降维。因此原高有限线正是

$$
H^1(\mathbf Q_7,W_{\omega_{\rm cyc}^2}).                         \tag{6}
$$

现在从椭圆的真点认出同一条线。对 $E_b$ 令 $k=v_7(b)$ 为 $5$ 或 $2$，包括乘负 $p$ 的立方单位。取次数素于七的有限 Galois 扩张 $M/\mathbf Q_7$：其分歧指数可取六，未歧部分取足，使好普通 $E_{16}$ 的全部七挠、所需六次单位根及单位的六次根都在 $M$。好普通 CM 七挠的连通与 étale 两线均在这样的扩张分裂。写 $u^6=b/16$，则变到好模型时形式参数乘 $u$。

原曲线上 $(x,y)\equiv(1,1)\pmod7$ 有 Hensel 提升的真实单位光滑点。它在好模型形式盘内的参数 $T$ 满足 $v_M(T)=k$。好形式群高度一，$[7](X)$ 模七的首项为单位乘 $X^7$；低于七次的系数被七整除。Newton 多边形因此使形式七除根 $S$ 满足

$$
                         v_M(S)=k/7\notin\mathbf Z .
$$

所以该点的七 Kummer 类非零。形式盘有七个这样的除点，其 Galois 差都在连通七挠。若一个非形式的除点已在 $M$，可用 $M$ 上的七挠减去它的 étale 剩余，使之成为形式除点，仍与分式赋值矛盾。

把这条连通线解扭回 $E_b$，其惯性是 $\omega_{\rm cyc}^{1-k}$。因为 $[M:\mathbf Q_7]$ 素于七，限制映射单射，另一 CM 分量的类原先就为零。$E_b(\mathbf Q_7)/7$ 的维数为一（当地无七挠），故这个非零点生成整条有限线。$k=5$ 给 $\omega^2$，正是 (6)；$k=2$ 给 $\omega^5$，即另一条线。这付清两种剩余同构实现中唯一正确的原有限条件，无须把相同残余表示误当同一晶体提升。

## 4. 其余各处与全局有限群

在二处，$E_{-4\cdot7^5}/E_4=(-7)^5$ 是 $\mathbf Q_2$ 的六次幂：$-7\equiv1\pmod8$ 是平方，而二进单位的立方映射双射。原 $E_4$ 在二势好但未好，判别式赋值为 $8\bmod12$。在三处系数为三单位，判别式赋值为 $3\bmod12$，也势好但未好。两处有限惯性像阶只含二、三，模七约化忠实；惯性行列式为一。若有固定向量，每个惯性矩阵都须是特征值一的七幂阶幺幂矩阵，故只能恒等，与未好矛盾。因此两处 $W^{I}=0$，由 Tate 对偶及离七 Euler 特征公式有整个 $H^1(\mathbf Q_q,W)=0$。

原 $p$ 处未扭基曲线好，$\delta$ 的真惯性为标量 $-1$，同样给整个局部上同调为零。其它有限 $q\ne7$ 处两格均未歧且纯权非零，整有限像都是完整未歧条件，容许 Frobenius 在整格上有非单位差；实处七为奇数无条件。配合第3节，得到 (1)。

Burungale–Tian Theorem 3.1 的逆否给原高中央零时 $H_f^1(\mathbf Q,T_h[1/7]\otimes\delta)\ne0$。选一个本原整类；全局有限格为饱和格，无剩余全局不变量，故其模七像非零。由 (1)，真低七 Selmer 非零。

低曲线的根号可直接逐地核，既不依赖高形式的奇偶定理，也不假设低曲线秩零。Várilly-Alvarado Lemma 4.1、Proposition 4.3 给如下表。未扭基曲线系数 $-4\cdot7^5\equiv2\pmod9$；扭后系数 $4\cdot7^5p^3\equiv2\pmod9$，因为 $p^3\equiv-1\pmod9$。

| 位置 | 未扭 $E_{-4\cdot7^5}$ 的根号 | $B_p$ 的根号 |
|---|---:|---:|
| $\infty$ | $-1$ | $-1$ |
| $2$ | $-1$ | $-1$ |
| $3$ | $+1$ | $+1$ |
| $7$ | $(-1/7)=-1$ | $-1$ |
| 原 $p$ | $+1$ | $(-1/p)=-1$ |

其余好素均为正，故未扭根号负、扭后根号正。基导子为 $2^2 3^3 7^2=5292$：二处同 $E_4$，三处平移 $x=1+X$ 后常数项恰三赋值一，Tate 型 II 给导子指数三；七处六阶温势好惯性给指数二。扭后导子再乘 $p^2$。

对权二真低曲线应用 Nekovář Theorem E，再用模可除 Tate–Shafarevich 群的 Cassels–Tate 交替配对，完整 $\operatorname{Sel}_7$ 维数为偶。于是原非零低 Selmer 的维数至少二。若低 $L(B_p,1)\ne0$，Burungale–Flach Corollary 2 给完整秩零 BSD。曲线处处势好，所有 Tamagawa 数均素于七，有理挠亦无七部。因此七 Selmer 至少二维迫实周期中央数被 $49$ 整除，证明 (2)。

还可精确得到原高有理有限维数为偶。原秩二格的外积给完美整交替自对偶；Nekovář (6.4.2)、(6.5.1) 给
$\dim\operatorname{Sel}_{\rm red}(T_h\delta)=\dim H_f^1(\mathbf Q,T_h[1/7]\delta)+\dim X(T_h\delta)[7]$，其中有限 Flach 商 $X$ 的各基本因子成对，且全局不变量为零。左边已由低曲线证明偶，右边的有限项也偶；所以高有理维数偶，中央零时至少二。这里没有直接引用任何未验证的高权奇偶定理。

## 5. 十二次普通类群的精确识别


沿辅助七的原晶体伴随定理，$p>37,\ p\equiv11\bmod12$，
$$
 B=E_{-4\cdot7^5}^{(-p)}:y^2=x^3+4\cdot7^5p^3,\quad
 s=\sqrt{-3},\quad K=\mathbf Q(s),\quad \omega=(-1+s)/2 .
$$
定下一个随 $p$ 的域
$$
 J=K(Z,Y),\qquad Z^3=7(1+3s),\quad Y^2=-p(3+2s),\qquad
 \gamma(Z)=\omega^2Z,\quad\gamma(Y)=-Y .
 \tag{1}
$$
$J/K$ 为循环六次，$\gamma$ 是生成元。普通类群上令
$$
 b_7=\dim_{\mathbf F_7}\left\{\varphi:\operatorname{Cl}(J)\longrightarrow
         \mathbf F_7\ \text{加性字符}:\ \varphi\circ\gamma=3\varphi\right\}.
 \tag{2}
$$
则
$$
 \dim_{\mathbf F_7}\operatorname{Sel}_7(B/\mathbf Q)=2\lceil b_7/2\rceil,\qquad
 b_7=0\quad\Longleftrightarrow\quad L(B,1)/\Omega(B)\in\mathbf Z_{(7)}^\times .
 \tag{3}
$$
原负 $L(f_-\chi_{-p},2)=0$ 迫 $b_7>0$。因为 $\gamma^3$ 在此字符上为 $-1$，它杀掉固定域 $K(Z)$ 拉上来的理想类。这个固定底域次数六，原 $J$ 仅是它的变二次扩张。式 (2) 还指定 $\gamma^2$ 的三阶角色，不能只查未投影的相对类数。

## 七挠坐标与原字符

在 $K$ 上七分裂，两个七扭 CM 特征线互为共轭，作为 $G_{\mathbf Q}$-模有 $W=B[7]\simeq\operatorname{Ind}_{G_K}^{G_{\mathbf Q}}\mathbf F_7(\xi)$，任取两条线之一即可，保持下面的标架。$\xi$ 的惰性在二处有三阶，原 $p$ 处有因子 $-1$，故像为 $\mathbf F_7^\times$。在七处母稿的两条余惯性角色为 $\omega_{\rm cyc}^2,\omega_{\rm cyc}^5$，亦各非平凡。

对每条七扭线，乘 $2$ 在其六个非零点上为三阶 CM 自同构，在横坐标上乘一个本原三次单位；两线分别取 $\omega,\omega^2$。选使 $x(2P)=\omega x(P)$ 的线与非零 $P$。这样 $2P=(\omega x(P),y(P))$：若纵坐标取负，则所得点自同构在此线上为六阶，与 $2^3=1\bmod7$ 矛盾。$x(P)y(P)\ne0$（$x=0$ 为三挠，$y=0$ 为二挠）。令 $a=4\cdot7^5p^3,\ u=x(P)^3/a$，由通常短式的双倍横坐标得
$$
 {u-8\over4(u+1)}=\omega,\qquad
 u={8+4\omega\over1-4\omega}={2+6s\over7},\qquad
 u+1={9+6s\over7}.
$$
因此可选择真坐标
$$
 x(P)=(14p)Z,\qquad y(P)=(2\cdot7^2p\,s)\,Y .
$$
第二式平方后为 $4\cdot7^4p^3(9+6s)$，这里 $s^2=-3$ 支付符号及因子三。于是 $J=K(P)$ 正是 $\ker\xi$ 切出的六次扩张。送 $P\mapsto3P=-4P$ 在横、纵坐标上的作用分别为 $\omega^2,-1$，给出 (1) 的 $\gamma$；$\xi(\gamma)=3$。两条线一起共轭只共轭 (1) 的域和标架，不能单独倒置 (2) 的本征字符。

## 从真正严格条件到普通类群

令 $Z_7^{\rm str}$ 为 $\operatorname{Sel}_7(B/\mathbf Q)$ 在 $\mathbf Q_7$ 处的零局部化核。其它极坏处 $2,3,p$ 的整个 $H^1(\mathbf Q_q,W)$ 为零，余处良好取未歧。Shapiro 同构 $H^1(\mathbf Q,W)\simeq H^1(K,\mathbf F_7(\xi))$ 在各地为全体 $v\mid q$ 的局部 Shapiro；惯性处的 Mackey 分解亦保未歧条件。在门 $q=7$ 个别 CM 分量已经有理有限为零，时刻取严格核后两个七位均须零。$C_6=\operatorname{Gal}(J/K)$ 的阶可逆，通胀限制给
$$
 Z_7^{\rm str}=\operatorname{Hom}_{C_6}
 (\operatorname{Cl}(\mathcal O_J[1/(42p)]),\mathbf F_7(\xi)).
$$
确实，限制到 $J$ 后得到普通加性字符，零局部条件给相应素分裂；反向每个局部通胀核同为 $7'$-群的同调而消失。$K$ 无实素。

此处也可取完整普通类群。对 $2,3,p,7$ 的任一高素 $\nu$，其理想由相应的分解群固定；只要在 $\nu/K$ 的惯性上 $\xi$ 非平凡，该理想的等变像就为零。二、$p$ 及两个七素如上。三处在 $K_3$ 而非只在 $\mathbf Q_3$ 仍不变为零：$v_3(\Delta)=3$，基变到分歧二次的 $K_3$ 后是 $6\bmod12$，故不能好约化。势好惯性经特征三的曲线自同构群，其阶素于七；非平凡惯性亦在剩余模非平凡。$K_3$ 上两条 CM 线已分开，行列式在惯性平凡，因而两线的惯性皆非平凡。这里 $v_3(a)=0$，不会因变 $p$ 扭改变这段论证。所以 (2) 恰为 $\dim Z_7^{\rm str}$，无需对原域的类群额外规定 $S$-单位。

当地七有限 Kummer 线一维，故完整七 Selmer 维数与 $b_7$ 只差零或一。母稿的权二正根号、Nekovář 的权二奇偶和模可除 Sha 的 Cassels–Tate 完美交替给完整维数偶。于是 (3) 第一式成立。若 $b_7=0$，则 $\operatorname{Sel}_7=0$，Burungale–Tian 的 CM 椭圆秩零逆定理给低中央非零，Burungale–Flach 的 Cor. 2 给其秩零 BSD；所有 Tamagawa 数及有理挠阶均是七单位（处处势好，余表示无全局不变量）。故低实 Néron 周期中央数是七单位；反向同用 BSD。最后，权四原高中央零经辅助七母稿的真实整有限比较迫低七 Selmer 非零，即 $b_7>0$。这些论证没有假设高权七进秩的奇偶，也未使用任何较深射线塔。

## 一手来源与未完成处

- Várilly-Alvarado, *Density of rational points on isotrivial rational elliptic surfaces*, Lemma 4.1、Proposition 4.3，ANT 5 (2011), pp.668–670：[官方全文](https://msp.org/ant/2011/5-5/ant-v5-n5-s.pdf#page=104)。
- Nekovář, *Compatibility of arithmetic and algebraic local constants II. The tame abelian potentially Barsotti–Tate case*，(6.4.2)、(6.5.1)、Theorem E：[作者全文](https://webusers.imj-prg.fr/~jan.nekovar/pu/tame.pdf)。
- Burungale–Tian, Theorem 3.1/1.1：[全文](https://arxiv.org/pdf/2506.03465)；Burungale–Flach, Corollary 2：[全文](https://arxiv.org/pdf/2206.09874)。
- 第5节的原稿为[十二次七类](../notes/2026-12-06-the-explicit-degree-twelve-seven-class-of-the-original-weight-four-twist.md)，提交 c2fa015a92b534ef56d6e56c910942ec0729d9d0。根稿的互反、七处形式盘和各坏处由 root 推导，height、kummer 分别独核。没有进行原 $p$ 样本试探。

这是一条新的固定辅助七桥及可直接计算的普通类群判据。仍须消去全部变化 $p$ 的相应类块，且 R1912 的正 Robert 分支和全原曲线覆盖问题均保留；不把双向低群识别记为统一性完成。
