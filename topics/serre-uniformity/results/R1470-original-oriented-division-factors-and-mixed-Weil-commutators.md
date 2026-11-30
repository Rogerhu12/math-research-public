# R1470　从真除点域的混合 Weil 交换子返回原偶单因子

日期：2026-11-30。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。

沿 R1337、R1437、R1454、R1457、R1465、R1469 的原四曲线和真同指标完幂。写 $E_0:Y^2=X^3+1,\ K_0=\mathbf Q(\zeta_3),\ k=\mathbf F_{p^2},\ e=p^2-1,\ k_*=K_0(\sqrt{3d}),\ D=K_0(E_0[p]),\ E=Dk_*$。$P\in E_0(k_*)$ 是原自由生成元的固定扭像，$X(P)=A$，$T_6=(2,3)$。取 $p\equiv-1\bmod12$ 充分大，$(-d/p)=-1$，并保留原同指标假设 $B_p(G_d)=Z^p>1$；$Q_6=-T_6$ 满足 $[p]Q_6=T_6$。令
$$
 [p]Q=P,\qquad M=E(Q,E_0[p^2]),\qquad
 \Phi=\Psi_p/c_p,\quad c_p=\Psi_p(T_6).
$$
标号 $v\mapsto V_v$ 与 R1454 相同。对 $v\ne0$ 取任一 $[p]W_v=V_v$，定义同一 $M^\times/M^{\times p}$ 内的实际标量类
$$
 Z_v=[\Phi(Q+W_v)]-[\Phi(Q_6+W_v)]-[\Phi(Q)]+[\Phi(Q_6)] .          \tag{AR.1}
$$
$Z_v$ 与原整数分母 $Z$ 分别使用下标与无下标。**已证明有向类模底域像的维数恰二、原偶比的精确返回、各实际分母的带标记 Frobenius 及非盲位处的全族分裂。原谐二次指定点的非零和主目标仍 OPEN。**

## 1　同一原点给出的两个平移方向

$D/K_0$ 是阶 $e$ 的满 Cartan，$D\cap k_*=K_0$：在 $d\nmid6p$ 处 $E_0$ 好，挠点域未分歧，而 $k_*/K_0$ 在此分歧。选定 $p$ 进 CM 嵌入，特征零复乘使 $\operatorname{Gal}(K_0(E_0[p^2])/K_0)$ 嵌于 $(\mathcal O_{K_0}/p^2)^\times$。其像全满：好超奇异形式群的 $p$ 系列模 $p$ 首项为 $p^2$ 次的单位项，所有更低正次系数均被 $p$ 整除。非零 $p$ 挠的深度为 $1/e$（以 $v_p(p)=1$）；任一原始 $p^2$ 挠的形式参数深度为 $1/(p^2e)$。确实其深度 $a>0$，若 $a\ge1/e$ 则 $p$ 倍深于 $1/e$；若 $0<a<1/e$，$p^2a<1+a$，只有 $p^2$ 次项最浅，故 $p^2a=1/e$。这已给次数下界 $p^2e$，等于上界。$d$ 处同样排除与 $k_*$ 的交。因此对 $E$ 的二阶挠点层的群写作 $K_T=k^+$（$k$ 的加法群），标号 $y$ 表示 CM 矩阵 $1+p[y]$；故对任一 $W_v$ 有 $gW_v-W_v=V_{vy}$。

另一方面 $E(Q)/E$ 的群为另一份 $K_P=k^+$，$gQ-Q=V_x$。这里 $E(Q)/k_*$ Galois，因为 $P$ 固定且 $E$ 含整个 $p$ 挠。若该平移群为零，则 $Q\in E$，由原扭同构及椭圆曲线迹得 $[E:\mathbf Q]G_d\in pM_d(\mathbf Q)$，与 R1337 的自由生成元、$[E:\mathbf Q]=4e$ 矛盾。平移群在全 Cartan 的乘法作用下稳定，非零即满。Cartan 中 $-I$ 的任一提升在 $K_P$ 上共轭取负，在 $K_T$ 上由 CM 交换性恒等；共同商只可能为零。这两个 Galois 扩张在 $E$ 上无交，故
$$
                   G=\operatorname{Gal}(M/E)=K_P\oplus K_T,\qquad
 g=(x,y):\ Q\mapsto Q+V_x,\quad W_v\mapsto W_v+V_{vy}.               \tag{AR.2}
$$

$Q$ 与 $Q+W_v$ 非挠；$Q_6+W_v$ 的 $p$ 倍为 $T_6+V_v\ne O$，故 (AR.1) 各值有穷非零。R1457 (ET.2) 在含全部 $p$ 挠的域上给 $\Phi(U+T)/\Phi(U)$ 是真函数的 $p$ 次幂。因而变动 $Q$ 或 $W_v$ 的 $p$ 逆提升均不改相应方括号。由 (AR.2)，(AR.1) 中**各项分别**属于 $(M^\times/M^{\times p})^G$。后文只对这个不变群使用膨胀限制。

## 2　原同一分母单因子的精确返回

按 R1412 的同一微分和 sigma 归一，$\Psi_p(U)=\sigma(pu)/\sigma(u)^{p^2}$ 具有 $O$ 处首系数 $p$。逐项用
$\sigma(u+w)\sigma(u-w)/(\sigma(u)^2\sigma(w)^2)=X(w)-X(u)$
得特征零恒等
$$
 \frac{\Psi_p(U+W)\Psi_p(U-W)}
      {\Psi_p(U)^2\Psi_p(W)^2}
     =\frac{X([p]W)-X([p]U)}{(X(W)-X(U))^{p^2}}.                     \tag{AR.3}
$$
$U=Q,Q_6,\ W=W_v$ 时无碰撞；允许取 $W_{-v}=-W_v$。将这两份 (AR.3) 相除，$\Psi_p(W_v)$ 精确约去，$p^2$ 次幂也在 Kummer 群中消失。得到
$$
            Z_v+Z_{-v}=\operatorname{res}_{M/E}
                     \left[\frac{A-X(V_v)}{2-X(V_v)}\right].           \tag{AR.4}
$$
左、右都使用 R1465 的 $T_6$、固定 $P$ 和原标签。变换同时适用于全体标记，未把不同素位各挑一个的定向根当作全局类。

## 3　从不变类计算真正的中心扩张

设 $S\in E_0[p](E)$。由 (ET.2) 可取 $h_S\in E(E_0)^\times$ 满足 $h_S(U)^p=\Phi(U+S)/\Phi(U)$，其除子为 $p[O]-p[-S]$。在函数域覆盖 $z^p=\Phi(U)$ 上，平移 $U\mapsto U+S$ 与 $z\mapsto h_S(U)z$ 给真正的提升；$\Phi$ 的除子在非零 $p$ 挠点的系数是一，因此函数覆盖次数为 $p$。所有提升组成为 $\mu_p$ 中心的扩张。固定乘法为函数上的自同构复合、交换子为 $g_Sg_Tg_S^{-1}g_T^{-1}$。它在 $z$ 上的因子是
$$
        \frac{h_T(U+S)h_S(U)}{h_S(U+T)h_T(U)}
                           =e_p(S,T)^{-1}.                             \tag{AR.5}
$$
核号：在复格上 $S=s,\ T=t\bmod\Lambda$，取
$h_T(u)=c_T\exp(\eta_{pt}u)\sigma(u)^p/\sigma(u+t)^p$。
其周期性由 Legendre 关系，除子如上；与已取 $h_T$ 只差常数，常数不进 (AR.5)。比为 $\exp(\eta_{pt}s-\eta_{ps}t)$，恰与 R1454 §4 以 $\exp(\eta_{ps}t-\eta_{pt}s)$ 定的正向 Weil 配对互逆。此约定也用于下面所有跨块项。

该中心扩张的所有元素阶整除 $p$。对任一提升取 $p$ 次幂在中心；中心阶 $p$，故这不随提升。交换子在中心，且 $p\mid\binom p2$，所以得到从 $E_0[p]$ 到 $\mu_p$ 的加法同态。几何反转 $(U,z)\mapsto(-U,z)$ 因 $\Phi$ 偶而给全覆盖的自同构，它在商上取负，在中心恒等，故这个同态同时偶、奇，只能为零。

现在对 $g=(x,y), g'=(x',y')\in G$ 取 Kummer 不变类的实际提升。对 $[\Phi(Q+W_v)]$ 用 $h_{V_{x+vy}}(Q+W_v)$；对 $[\Phi(Q_6+W_v)]$ 用 $h_{V_{vy}}(Q_6+W_v)$；对 $[\Phi(Q)]$ 用 $h_{V_x}(Q)$。这些确实给 Kummer 传递的上链，因为所有 $h$ 定义于底域 $E$ 而相应平移见 (AR.2)。即使某特殊点值本已为幂，上述上链仍给同一（此时为零的）中心扩张类。各项的交换子由 (AR.5) 分别拉回，$p$ 次幂障碍都为零；按 (AR.1) 加减后，仅余
$$
 \mathscr B_v(g,g')=
      e_p(V_x,V_{vy'})^{-1}\ e_p(V_{vy},V_{x'})^{-1}.                 \tag{AR.6}
$$
因而 $v\mapsto\mathscr B_v$ 对 $k^+$ 加性且单射：将 $y=x'=0,\ y'=1$，让 $x$ 变化，用 Weil 非退化即可。五项膨胀限制与 Kummer 给
$$
 (M^\times/M^{\times p})^G/\operatorname{res}(E^\times/E^{\times p})
        \ \hookrightarrow\ H^2(G,\mu_p).
$$
在这里将右端用实际 Kummer 中心扩张表示；若采取相反号的同调传递约定，所有右端同时取逆，核和维数不变。对阶 $p$ 加法平面的中心扩张，交换子与提升的 $p$ 次幂图同时平凡即分裂：此时总群为 $\mathbf F_p$ 向量空间，从基选提升即可。因此 $\sum a_v Z_v$ 来自底域**当且仅当** $\sum a_v v=0$（$a_v\in\mathbf F_p$）。全有向像模底域恰有维二。每一非零 $v$ 的两个方向各有真正相反的跨块；同时取和恰如 (AR.4)，故单独一个非零交换子不能证明原偶类的非零。

还可准确说明 (AR.4) 的扩底尺度。$D\to E$ 次数二；在 $E\to M$ 上，底域 Kummer 限制的核是 $\operatorname{Hom}(K_P\oplus K_T,\mu_p)$。Cartan 在 $K_P$ 上乘 $a$，在 $K_T$ 上恒等，在 $\mu_p$ 上是 $\omega=a^{p+1}$。所以外张后的核只有 $a,a^p$ 及两份 $a^{p+1}$。R1463 的 $a^{-2},a^{-2p}$ 原偶谐分量限制到 $M$ 仍单射。

## 4　全部真分母的同位 Frobenius 与当地值

每个 $\ell\mid Z$ 均有 $\ell\nmid6dp$。取 $E$ 的任一 $w\mid\ell$；$P$ 约化恰为一个 $V_b$，$b\ne0$。在此 $E_0$ 好，$[p]$ étale，其在整点 $P$ 的逆纤维与 $p^2$ 挠都有限 étale，故 $M/E$ 在 $w$ 未分歧。固定其延拓，$\bar Q$ 的 $p$ 倍为 $\bar V_b$；故 $\bar Q$ 恰有阶 $p^2$，由好模型的有限 étale 挠点存在一个真 $W_b$ 与它同约化。于是算术 Frobenius 对 $Q,W_b$ 的平移同约化，二者为 $p$ 挠，约化单射给
$$
                       (x_w,y_w)=(b\,y_w,\ y_w).                       \tag{AR.7}
$$
这是**实际这个位的一个向量**。作为另一个准确的线性代数识别，将 (AR.6) 限于整张 $\{(by,y):y\in k\}$，得到 $e_p(V_y,V_{y'})^{-\operatorname{Tr}_{k/\mathbf F_p}(b v^p)}$，因为两项的底数指数分别含 $b v^p$ 及 $v b^p$ 的和。这里用任意正向 Weil 指数下的交替行列式，同乘 $k$ 中标量的行列式是范数。没有把整张图称为一个局部分解群。

各 $Z_v$ 在 $M$ 的此位都是虚单位。更精确，若 $b+v\ne0$，$\bar Q+\bar W_v$ 的 $p$ 倍非零，$\Psi_p$ 在此取单位，故 $[\Phi(Q+W_v)]$ 当地等于任何 $[\Phi(W_{b+v})]$：先取 $W_{b+v}=W_b+W_v$ 并用同约化单位之比是 $p$ 次幂，再用 (ET.2)。若 $v=-b$，可取 $W_{-b}=-W_b$。此时 $D_1=Q-W_b$ 在 $O$ 的形式盘，$[p]D_1=P-V_b$。R1457 §2 的 $t=-X/Y$ 首项给 $[\Psi_p(D_1)]=[p]+[t(D_1)]=[t(P-V_b)]$，而 $[\Psi_p(P)]=[\Psi_p(P-V_b)]=[p]+[t(P-V_b)]$。由 (DP.1)，遂有
$$
                       [\Phi(Q-W_b)]=-[p]                             \tag{AR.8}
$$
于同一局部域。此处 $[p]$ 在方括号内指有理数 $p$ 的乘法类。$D_1$ 的形式深度为 $p\,v_\ell Z$（按 $v_w(\ell)=1$），因两次 $[p]$ 在该形式群上微分为单位。故唯一碰撞项 $\Psi_p(D_1)$ 的整数赋值为 $-e\,p\,v_\ell Z$ 乘当地分歧指数；其它提升相差 $p$ 次幂。$\Phi(Q),\Phi(Q_6+W_v),\Phi(Q_6)$ 全部是该位单位，后两项分别由 $T_6+V_v\ne O$ 的约化及 $6$ 挠好约化。因而 $M(\sqrt[p]{Z_v})/M$ 全部未分歧，这里根号表示代表的 Kummer 扩张；$\ell\ne p$ 且含 $\mu_p$ 时，单位的 $p$ 次根只需非分歧扩域。

若 $y_w\ne0$，(AR.7) 给 $M/E$ 的剩余次数恰 $p$。上述各中心扩张 $M(\sqrt[p]{Z_v})/E$ 均为指数 $p$：由 (AR.5) 的 $p$ 次幂图为零并按 (AR.1) 相加，或直接收缩上述三个函数覆盖的提升。它们在该位既未分歧，算术 Frobenius 的 $p$ 次幂遂恒等。这正是 $M$ 上方所有该位在全有向 Kummer 族中**同时完全分裂**。若 $y_w=0$，$M/E$ 在此已分裂，不可照搬上句；当地仍保 (AR.8) 及其余真实 $p^2$ 挠值的完整表达。这里「盲位」仅表示在 $E$ 的这个位上 $p^2$ 挠 Frobenius 为恒等，不把有理 $\ell$ 上的 Frobenius 直接当 $+I$。

数学全程纸证。R1426 的类是四个固定 $A_d$ 的伴随变形及严格 Selmer 对偶的射线关系，R1402 是固定 Fermat 三尖覆盖的带基点第二障碍；本篇实际使用 $E_0$ 的 $[p]Q=P$ 与 $[p]W_v=V_v$ 两个不同平移方向，(AR.4)、(AR.6–8) 对齐的正是同一 $Z$ 及 R1465 的单因子比。没有据有向维数、非盲位分裂或抽象 Heisenberg 型推出原点不存在。

## 来源与使用范围

- [R1337](R1337-original-CM-generators-of-four-Mordell-sequences.md)：四个固定扭曲的原自由生成元；[真实除点域札记](../notes/2026-11-30-original-division-fibre-and-even-Kummer-relation-kernel.md) §§1–2：同一扩底的交、迹及完整平移群。本文沿用这些固定对象，不外推一般无CM曲线。
- [R1361](R1361-original-equal-index-division-polynomial-and-supersingular-derivative.md) (DP.1)：原同指标除多项式值及同一 $c_p$；[R1437](R1437-original-Mordell-torsion-factor-Hilbert-and-fixed-coefficient.md)：满Cartan及真实形式挠点规范。
- [R1454](R1454-exact-cyclotomic-coefficients-of-two-Mordell-norm-moments.md) §4：正向Weil配对；[R1457](R1457-original-even-division-translation-and-rational-Tate-residue.md) (ET.2)及§2：真正的函数域平移幂与原形式盘首项。
- [R1465](R1465-original-torsion-factor-height-gap-and-faithful-Cartan-spectrum.md)：同一 $u_v$ 与全部原分母位；[R1469](R1469-original-oriented-linear-translation-and-odd-local-layers.md)：原奇、偶角色的实际标号。
- [R1426](R1426-original-full-adjoint-ray-and-same-generator-local-constraints.md)、[R1402](R1402-original-rational-Heisenberg-second-lift-and-quadratic-Bernoulli-obstruction.md)：末段所区分的旧对象，未以本篇重复登记其抽象中心扩张。

这里已证明的是 (AR.1–8) 的原对象恒等式与准确分裂范围。盲位、原偶谐类为零和固定原点处的局部全零仍保留，O0–O6继续开放。
