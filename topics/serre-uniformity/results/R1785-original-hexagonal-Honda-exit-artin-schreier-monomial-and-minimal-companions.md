# R1785　六角两种坏素的实际 Honda 首退在范数域上都是一个 Artin–Schreier 单项，并迫同水平非 CM 伴随新型

取 $K=\mathbf Q(\sqrt{-3})$，$A=A_D:y^2=x^3+D$，$D$ 有符号且无立方，$p>37,\ p\equiv2\bmod3$，$r=v_p(D)\in\{1,2\}$。给定非 CM $F/\mathbf Q$ 的标记 $F[p]\simeq A[p]$。沿 R1772、R1778，$M$ 为相容的最高整层，$s=\min_{\ell:v_\ell j(F)<0}v_p(-v_\ell j(F))$（空集取无穷），$\nu=\lfloor v_p(j(F))/3\rfloor$。有 $1\le M\le\min(s,\nu)$。设
$$ d=(p+1)/3,\quad h_+=1+rd,\quad h_-=(3-r)d-1,\quad h_-+h_+=p+1 .
                                                                    \tag{1785.1}$$
以下不假设 $p\nmid g_D$。本文构造在 $p$ 好、精确共用一个水平 $N_*$、权各为 $h_\pm+1$ 的两个有理 CM 新型 $f_\pm$。若 $s>M$，在 $f_-$ 的同权、同水平、平凡特征的新部中必有另一张**非 CM** 特征零新型，在某个 $p$ 上素位与 $f_-$ 的剩余表示同构。若再有 $M<\nu$，$f_+$ 的相应新部也必有非 CM 同余新型。若第一项检测无此新型，则 $M=s$（从而整数 $j$ 的非 CM 见证不可能）；若第二项检测无此新型，则 $M=\min(s,\nu)$。$r=1,M=\nu$ 时，原首退的上跳比待零化的较浅 Artin–Hasse 槽大。§3 的单项比较正是为此支而设。

## 1　确定两个好字符及共同水平

令 $q=p^2,\ e=q-1$，$\psi_1$ 为 $A_1:y^2=x^3+1$ 的切向 Hecke 字符，$\gamma_1,\gamma_D$ 为两个原 CM 曲线的切向剩余字符。设 $\vartheta(g)=g(D^{1/6})/D^{1/6}$ 于 $G_K$，则 $\gamma_D=\gamma_1\bar\vartheta^{-1}$。取固定嵌入使 $\mu_6\to\mathbf F_{p^2}^\times$ 与其 Teich 逆都按此切向。R1772.(3) 用 $v_p(D^{1/6})=r/6$ 和同一个好 $p$ 点，给
$$ \vartheta|_I=[\gamma_1]^{re/6}|_I,\qquad
 \epsilon=\vartheta^{-1}[\gamma_1]^{re/6}\in\mu_6 .
$$
所以 $\epsilon$ 在 $p$ 未歧，是 $K$ 的有限 Hecke 角色，且 $\epsilon^c=\epsilon^{-1}$。定义两个原始化的代数角色和新型
$$ \phi_+=(\psi_1^{h_+}\epsilon)_{\rm prim},\qquad
    \phi_-=(\psi_1^{h_-}\epsilon^{-1})_{\rm prim},\qquad
    f_\pm=\theta(\phi_\pm).                                          \tag{2}$$
二者在 $p$ 的有限导子均平凡。$\psi_1$ 在各有限单位群上的角色都取值 $\mu_6$；因 $6\mid p+1$，两者在每个有限单位群上逐元素互为逆，包括 $2,3$ 的全部深度。因此有同一精确有限导子 $\mathfrak f_*$，$N_*=3N_{K/\mathbf Q}\mathfrak f_*$。这允许在小素处发生原始化。对互素的正有理主元 $n$，$\psi_D((n))/\psi_1((n))=1$，因为两条有理椭圆曲线的 Deuring 角色在 $(n)$ 都等于 $\epsilon_K(n)n$；其比正是 $\vartheta^{-1}$。$\gamma_1((n))$ 为有理剩余标量，而 $(p-1)\mid re/6$，故 $\epsilon((n))=1$。两个 $h$ 均奇，(2) 给平凡 nebentypus。系数有理来自两个共轭 $K$ 值的迹及惰素的零迹。

写 $\bar\omega=\gamma_1^{p+1}$。在整个 $G_K$ 上 (2) 的两条切向剩余线为
$$ \bar\phi_+=\gamma_D\bar\omega^{(h_+-1)/2},\qquad
    \bar\phi_-=\gamma_D^p\bar\omega^{(h_--1+p-1)/2}.                 \tag{3}$$
第一式因 $re/6=(p-1)(h_+-1)/2$；第二式先用 $(p-1)(h_-+1)/2=(3-r)e/6$，再由额外的 $\bar\omega^{(p-1)/2}=\gamma_1^{e/2}$ 补足。故同一个原 $W=\operatorname{ad}^0_{\rm anti}A[p]$ 分别以同轴、交换轴给两整伴随反线性平面的模 $p$ 标记。对反射如 R1783.(2) 取半线性下降基；也可在整个 $G_{\mathbf Q}$ 先诱导 (3)，圆分标量扭对伴随完全消去。$p$ 惯性射影旋转的阶是 $(p+1)/\gcd(h_\pm,p+1)\ge(p+1)/3>4$；因 $\gcd(1+rd,3d)\mid3$，这里允许指数三。

## 2　真正局部类及两条有限线

设 $s>M$。R1783 §2 的首差构造逐项仍成立：异 $p$ 处原负位的 Tate 参数为 $p^{M+1}$ 倍数，其余潜好位有限 $p'$；R1778 §2 已含六角 $t=3,6$ 两种实际 Honda 下降，给 $p$ 处的 Cartan 投影零；$h(K)=1$，故全球的 Cartan 投影为边界。由最高层得到非零 $z\in H^1(\mathbf Q,W)$，在所有异 $p$ 位未歧，$M<\nu$ 时 $z_p=0$。$M=\nu<\infty$ 时，R1775 §§2–3、R1776 §1 独立于全局 Euler 单位的当地计算给它的准确点域。具体，取一个未歧常数扩张后，取 $\pi^e=-p$、$U=K_0(\pi)$，且 $v(p)=1$；其内用 $x^e=p$，实际 $Y=y/x$ 满足
$$
                Y^q-Y=c\pi^{-b},\qquad
         b=q-er/3-p=(p-1)h_-,\quad c\in\mathcal O_{K_0}^\times .
                                                                    \tag{4}
$$
这是 R1776.(1)、(7) 的**精确等式**：$R_x=b_0\pi_t^{1-t}x^{p-1}$，其中 $b_0$ 为未歧单位乘一纯 $\pi_t$ 幂、$\pi_t^t$ 为未歧单位乘 $p$，$x/\pi$ 也为未歧单位。只凭 $v(R_x)=-b/e$ 不能把任意右端写成 (4)。当地扩张为全歧初等 $q$ 次，群为同一个 $W$，每个非平凡一维商的上跳皆 $b$。模 $p^M$ 标记与当地计算标记之差是可提升的标量，故 $z$ 的限制给此原点域。$0<b<e,\ p\nmid b$。

在 $K_p=\mathbf Q_{p^2}$ 上，固定选定的原 $\chi=\gamma_D/\gamma_D^p$。CEGM 的切向嵌入 $\sigma_0$ 和 $\sigma_1=\sigma_0^p$ 下，$\chi|_I=\omega_0^{h_+}\omega_1^{-h_+}$。其在有理均匀元 $p$ 上为一：有限因子 $\epsilon$ 未歧且反圆分，在 $p$ 上的值等于自身的逆，故比值为一；好 $A_1$ 的均匀元比也为一。两幂分别使用各自 (2) 的整比值，$+$ 取正、$-$ 取反，在 $\chi$ 轴标记下有 $J_+=\{0\}, J_-=\{1\}$，相应平行差权为 $h_+,h_-$。有限未歧扭保持标号。数位分别是 $h_+-1,p-h_+$，都在 $[2,p-3]$，没有 $\mu(J)$ 调整。按 R1783 §3 的相同维数和饱和论证，CEGM Th.3.5.3 给出这两个**固定特征零**比值的实际有限线
$$ {\cal L}_-=\operatorname{ann}(u_0),\qquad
    {\cal L}_+=\operatorname{ann}(u_1),\qquad
    n'_0=(p-1)h_+,\quad n'_1=(p-1)h_-=b .                           \tag{5}$$
$u_0,u_1$ 是在上述真正驯塔以相应剩余幂等分量取的 Artin–Hasse 单位，两者张满 $\chi$ 的测试空间，正反两条有限线相异。$r=1$ 时 $n'_0<b$；$r=2$ 时 $n'_0>b$。故只以上跳来推 $\operatorname{ann}(u_0)$ 对第一支不够。

## 3　把真实点方程送入同一 Artin 配对

取 $\pi$ 的相容 $p^m$ 次根塔。其范数域是 $k_0((u))$（$k_0$ 为 $K_0$ 剩余域），参数 $u$ 对应所选根系。可在 $\mathbf C_p^\flat$ 中取 $u=(\pi,\pi^{1/p},\ldots)$；这给 CEGM (3.1.3) 的同一 Galois 作用。该塔完备化的 tilt 是 $k_0((u))$ 的完备完美闭包，有限分离扩张的作用相同。使用 Scholze 的 $x\mapsto x^\sharp$，其乘法性、Galois 等变性和整环模 $p$ 的加法相容给
$$ v\big((a+b)^\sharp-a^\sharp-b^\sharp\big)
              \ \ge\ 1+\min(v(a),v(b)).                             \tag{6}$$
确当两数均整时是自然模 $p$ 环映射；一般除以二者中绝对值较大者并用乘法性。这也适用于 $\mathbf C_p^\flat$ 中的代数元素。[Scholze，*Perfectoid spaces*，Lem.3.4、Th.3.7](https://arxiv.org/pdf/1111.4914)；[CEGM，(3.1.1)–(3.1.4)、Lem.3.1.5](https://arxiv.org/pdf/1608.06059)。

在 $k_0((u))^{\rm sep}$ 解 $V^q-V=\bar c\,u^{-b}$。取 $Z=V^\sharp$，则 $v(Z)=-b/(eq)$。因 $[\bar c]-c\in p\mathcal O_{K_0}$，(6) 给 $v(Z^q-Z-c\pi^{-b})\ge1-b/e>0$。将 (4) 的多项式平移到 $Z+T$。$qZ^{q-1}-1$ 为单位，而 $2\le j<q$ 的系数 $\binom qj Z^{q-j}$ 的估值至少 $1-b/e>0$，末项首一。因此 Hensel 在 $T$ 的正深度盘内给唯一真正的根 $Y$。若 $gV=V+\lambda_g$、$\lambda_g\in\mathbf F_q$，由 (6) 还得到 $gZ-Z-[\lambda_g]$ 的估值至少 $1-b/(eq)>0$，故 $gY-Y$ 模极大理想等于 $\lambda_g$。这同时给相同的分点标记及全部一维商：在特征 $p$ 的一侧，对 $\alpha\in\mathbf F_q$，$y_\alpha=\alpha V+\alpha^p V^p$ 满足
$$ y_\alpha^p-y_\alpha=\alpha\bar c\,u^{-b}.                         \tag{7}$$
非零 $\alpha$ 的右端有负且素于 $p$ 的极阶 $b$，不是 $\wp(X)=X^p-X$ 的像。因此在范数域上这些类确张成整个二平面，塔上没有因限制而丢掉一个商。原标记在 $W$ 上允许一个共同的 $\mathbf F_p$ 线性换基；下文对全部 $\alpha$ 同时计算，无需把某个坐标的未歧单位选作一。

按 CEGM Lem.3.1.5、Th.3.2.2 和 Lem.3.5.1–2，特征零的实际 Artin–Hasse 单位测试对应范数域中的 $E_p(Au^m)$，$A$ 为相应剩余常数。式 (7) 与它的 Artin 配对为（取一致 Artin 方向下的迹-留数，号不影响零化子）
$$ \operatorname{Tr}_{k_0/\mathbf F_p}
      \operatorname{Res}\bigl(\alpha\bar c\,u^{-b}d\log E_p(Au^m)\bigr),
 \quad d\log E_p(Au^m)
     =m\sum_{j\ge0}(Au^m)^{p^j}\frac{du}{u}.                        \tag{8}$$
$m=n'_0$ 时，每项次数为 $mp^j$；因 $p\nmid b$、$m\ne b$，全无留数，**包括 $m<b$ 的情形**。$m=b$ 时只有 $j=0$ 留下，整个加性首系配对非零。这一结论也可由 (7) 非零、(5) 两测试张满及 $u_0$ 已零推出。

为不在未歧常数扩大时默除一个可能的 $p$ 因子，说明下降：设上方剩余域 $k'/k$；对任意 $A\in W(k')$ 定义整主单位 $E_m(A)$，其形式对数为 $\sum_{j\ge0}\sigma^j(A)X^{mp^j}/p^j$，再取 $X=\pi$。它整且按 $A$ 加法为乘法，因为写 $A=\sum p^n[a_n]$ 后为 $\prod E_p([a_n]X^m)^{p^n}$。未歧范数逐项给 $N E_m(A)=E_m(\operatorname{Tr}A)$。未歧整数环的迹满（有限域迹满，再提升），故所有下方单位轴都由上方同阶测试的范数生成；相同结论经剩余幂等元线性组合仍成立。上方全杀 $m=n'_0$ 便迫下方也杀。下方本位类非零由 (4) 已在上方测得。因此不需未歧扩张次数素于 $p$。

## 4　全局消费

在 $s>M$ 时，(5)–(8) 给出同一原首退 $z_p\in\mathcal L_-$，且 $z_p\in\mathcal L_+$ 当且仅当 $M<\nu$。在 $M=\nu$ 时，其负权本位像非零。对两个好 $f_\pm$ 分别使用 R1783 §4：$h_\pm+2<p$，$p\nmid N_*$，剩余模在 $\mathbf Q(\sqrt{(-1)^{(p-1)/2}p})$ 上仍绝对不可约。确好 $A_1$ 的 Cartan 行列式满；原 $\gamma_D$ 由椭圆 Weil 配对亦有满范数于 $G_K$（$K$ 与这一圆分二次域不同）。在平方行列式子群上惯性旋转至多损一半，原阶 $\ge(p+1)/3>4$；还可乘 Cartan 元令交换轴元的行列式为平方。标量扭与共轭 (3) 不改该不可约性。异 $p$ 惯性有限 $p'$（原 CM 导子及有限扭值均如 §1），所以离散未歧即为有限条件，且各新型都在 DFG 的最小问题内，允许 $\Sigma=\emptyset$。全局和本位的残余反线性不变量为零，故原 $z$ 的非零与上述本位读数也进入实际离散 Selmer 群。由 DFG (70–73) 得 $p\mid\eta_-^\emptyset$，在 $M<\nu$ 时亦有 $p\mid\eta_+^\emptyset$；非零余切迫另一张同权、同特征、同一精确导子的新型。若该型也为 CM，射影旋转的准确阶 $>4$ 锁定其二次域为 $K$；$p$ 好时标号的无穷型锁定同一实际剩余轴。两个同型 Hecke 字符的有限 $p$ 幂阶比，在异 $p$ 位因惯性有限 $p'$ 而未歧，在 $p$ 因同无穷型且有限部分未歧也未歧。$h(K)=1$ 迫二者相同。故这另一张新型必非 CM，得到开头的两项测试。若相应最小同余理想恰一次被 $p$ 除，R1784 的偶次全歧轨和原惰迹比值亦原样成立，此时 (3) 明给两标量 $\bar\omega^{(h_+-1)/2}$ 与 $\bar\omega^{(h_--1+p-1)/2}$（按从 $A$ 送 $f$ 的方向，负轴先交换）。未从两套确有同余的分支推出排除。
