# 爱森斯坦原正规化子、两条固定六层中央值及第三个真实邻点系数

设 $E/\mathbf Q$ 非 CM，有异常素数 $p>37$，商二次域在本稿中固定为 $K=\mathbf Q(\zeta_3)$。又设 $p\equiv11\bmod12$，$J=j(E)=t^3$ 为整数立方。写 $H$ 为原射影 $p$ 域，$C=\operatorname{Gal}(H/K)$，$N=p+1$，$M=N/3$。$E_0:y^2=x^3+1$，$\psi_0$ 为它的算术 CM Hecke 角色。$A=A_{J,p}$ 是 [R2020 的有理六层邻点曲线](2026-12-06-the-rational-level-six-cm-neighbors-and-an-all-curves-height-alternative.md)。

**结论。** 对充分大 $p$，$C$ 阶为 $N$；$A(H)\otimes\mathbf C$ 的**每个精确阶 $M$** 的旋转分量都为零。因此 R2020 的高度界给
$$
 h(J)\le p(p-1)\log p+O(p\log p).
$$
原 $J\ne0$ 不可能满足 $p\mid J$。模 $p$ 每个非堆栈超奇 $J_0\in\mathbf F_p$ 的整个闭盘 $J\equiv J_0\bmod p$ 内，至多有两个可能的原 $J$。同余 $J\equiv1728\bmod p$ 未由本稿全部排除。另两处结果都只取原 $K$、整立方、上述素数进程，不是全部原例。

## 1. 在同一真实旋转上消去变化的有限扭

令 $\delta=\chi_{J-1728}|_{G_K}$，以 $\lambda:C\to\mu_N$ 表示任一忠实射影旋转，以下均通过原 $G_K\to C$ 取值。因 $v_p(\Delta)\equiv-v_p(J)\equiv0\bmod3$，原 $p$ 势好之好化指数 $12/(12,v_p(\Delta))$ 整除四。R66 §2 的基本特征计算给指数大于一将迫指数三且好化指数为三或六，故实际惯性满非裂 Cartan，射影阶 $N$。以本地互反识别，$\lambda_p$ 在 $\mathbf F_{p^2}^\times/\mathbf F_p^\times$ 上忠实：局部高单位 pro-$p$，而项目像素于 $p$；外 Frobenius反演及 $a\mapsto a^p$ 使 $\lambda_p$ 杀范数所成的 $\mathbf F_p^\times$。该商阶为 $N$，故惯性满就给忠实。$\delta_p$ 来自有理二次号的范数基变，在该商上平凡或为唯一二次号。$M$ 可被四整除，所以将 $\lambda_p^3$ 再乘此二次号仍有精确阶 $M$；它对 $\mu_6$ 和有理单位都平凡。$K$ 类数一给唯一仅在 $p$ 分歧、在有理 idèle 上平凡、具有此单位分量的环类角色 $\chi$。实际群是 $\mathbf F_{p^2}^\times/(\mathbf F_p^\times\mu_6)$，阶 $M$。$\sqrt{-3}$ 的类在此群有阶二，所以 $\chi(\sqrt{-3}\bmod p)=-1$（这里指它的局部单位值）。取
$$
                  \eta=\delta\lambda^3/\chi .
$$
$\lambda$ 的反圆分性质及 transfer（外反射平方一）给其对有理 idèle 平凡，$\delta,\chi$ 也如此。

在奇素 $q\ne p$，原 $J$ 整，取好化后的特殊纤维。原 $p$ 表示与二挠惯性同由这条纤维的有限自同构作用（$q$ 奇，故二挠 étale）。限于 $K$ 处，其射影像在循环旋转内。可有的阶是 $1,2,3$：在 $q\ge5$ 是熟知的素外自同构群，在 $q=3$ 自同构群至多十二、除中心是 $S_3$。对于某元，阶二意味着提升为阶四自同构；若 $i^2=-1$，则 $\deg(i-1)=2$，故它在三个非零二挠上恰换位。阶三或中心自同构的二挠号为正。二挠号正是 $\chi_{J-1728}$，由曲线三根判别式平方类得出。因此在射影阶二时 $\delta,\lambda^3$ 同为 $-1$，其余皆为 $1$。此论含 $q=3$ 野惯性，只在 $G_K$ 的惯性作了比较。故 $\eta$ 在 $2$ 外处处未歧。二处射影惯性是特征二纤维自同构除中心 $A_4$ 的循环子群，所以 $\eta^2$ 在二也未歧。类数一迫 $\eta^2=1$。该反圆分二次号若非平凡，其域对 $\mathbf Q$ 为双二次（复共轭有阶二）。乘去 $K$ 自身的判别式号后，$\eta=\chi_d|_K$，$d\in\{1,-1,2,-2\}$。

二处能准确选出 $d$。若 $t$ 奇，R20 §6 的同 $J$ 模型在二好普通、迹 $-1$；原 $K$ 惰性使每个 Frobenius 提升模 $p$ 的迹必须零，矛盾。若 $t$ 偶，R1940 §2 的全分歧好化逐个保留 Frobenius 及其 $\mathbf F_2$ 迹。原 Frobenius 在正规化子外，所以这个真整数迹必为零。于是模三每个 Frobenius 提升的特征多项式是 $X^2-1$，均在非裂三 Cartan 外。R1940 §3 式 (4)–(5) 的局部计算只需这项迹零及二进立方根，故仍给
$$
                        t\equiv0\ \text{或}\ 20\bmod32 .
$$
为核原有限角而不只取该同余，令 $c=c_4/t$；对短式三同源的四条线，R1320/R1940 的三个分拆值为 $36y_i=c(t-12\zeta_3^i)$，$[c]=[J-1728]$。在 $K_2=\mathbf Q_2(\zeta_3)$，全部 $y_i$ 已定义，四根域由三个 $\sqrt{y_i}$ 生成：四个根总和零，其两两和是这些平方根，反之由三个和可解回四根。在二，若原 $p$ 射影惯性含阶二，其提至有限自同构的阶为四，降模三的特征多项式 $X^2+1$ 不可约，故该射影阶二仍非平凡。循环惯性的阶三已由 $\lambda^3$ 杀；若模三的射影像非平凡二阶，则必来自同一二分量。

若 $32\mid t$，$[c]=[-3]=1$ 于 $K_2$，$-12\zeta_3^i$ 为平方，$1-t/(12\zeta_3^i)\equiv1\bmod8$ 也是平方。因此射影三标记在 $K_2$ 全有理，$\lambda^3,\delta$ 的二惯性皆平凡，故 $d=1$。若 $t=4z,\ z\equiv5\bmod8$，则 $B=z^2+3z+9\equiv1\bmod8$，而 $\delta$ 的平方类 $(z-3)B$ 赋值奇。$[y_0]=[B]=1$，$[y_1]=[y_2]=[\delta](z-3\zeta_3)$（两单位因子之积为 $B$）。故二处原射影惯性的二号正是这个分歧二次号。再乘 $\delta$ 后，$\eta$ 在惯性上给单位类 $z-3\zeta_3$。因 $z-3\zeta_3\equiv-\zeta_3^2\bmod4$，它乘 $-1$ 后是平方乘以一个 $1\bmod4$ 的单位，后者只定义未歧或平凡二次扩张（以 $(1+\sqrt{1+4a})/2$ 的整二次方程判定）。所以 $d=-1$；有理 $-1$ 在未歧 $K_2$ 仍分歧，奇赋值的 $\pm2$ 无法给此惯性。总结为
$$
 \delta\lambda^3=\chi_d|_K\cdot\chi,\quad
 \delta\lambda^{-3}=\chi_d|_K\cdot\chi^{-1},\qquad
 d=\begin{cases}1&32\mid t,\\-1&t\equiv20\bmod32.\end{cases} \tag{1}
$$

## 2. 两个真实环类因子的根号

$J=t^3$ 使六层扭 $A$ 的系数中 $J^{2e}$ 为有理六次幂，故 $A$ 同构于 $y^2=x^3-1728$ 的 $J-1728$ 二扭。$-1728=(-27)2^6$，而 $E_{-27}$ 与 $E_0$ 有理三同源。因此 (1) 给出的两个 CM 因子均是 $\mathrm{AI}(\psi_d\chi^{\pm1})$，$\psi_d=\psi_0\cdot(\chi_d|_K)$。

写 $s=\sqrt{-3}$。$\psi_1$ 的导子为 $(2s)$，对应 $f_1=\eta(6z)^4$，水平 $36$。$\psi_{-1}$ 导子 $(4s)$：二处有限三次温角与 $\chi_{-4}\circ N$ 的指数二二次角相乘（未歧 $K_2$ 在第一高单位上的范数剩余是满的迹），三处未改变分歧导子。两者固定根号均 $+1$。为给后者准确证书，$\eta(6z)^4$ 的指数皆 $1\bmod6$，所以其 $-1$ 二扭是 $f_{-1}(z)=-i\eta(6z+3/2)^4$。$\eta(z)^4$ 的权二乘子在 $S$ 处为 $-1$，在 $\operatorname{PSL}_2(\mathbf Z)$ 的任一阶二元也为 $-1$。矩阵 $\left(\begin{smallmatrix}3&-5\\2&-3\end{smallmatrix}\right)$ 对 $w=6z+3/2$ 给 $(3w-5)/(2w-3)=3/2-1/(24z)$，故 $f_{-1}|W_{144}=-f_{-1}$；$f_1|W_{36}=-f_1$ 由 $S$ 直接得。权二全根号是 Fricke 号的相反数。固定模型亦见 [Cremona 的模符号数据](https://johncremona.github.io/ecdata/) 36a1 与 144a1。

对任一本原 $p$ 环类字符 $\xi$，在 $p$ 外其未歧局部扭的乘积是 $\xi(\mathfrak f_{\psi_d}\mathfrak d_K)^{\pm1}=1$，因这两个理想之积是有理主理想。$p$ 处 $\psi_d$ 的酉未歧参数在 $p$ 为 $-1$：好超奇曲线 $\mathcal F^2=-p$。非平凡 $\xi$ 对 $\mathbf F_p^\times$ 平凡，其 $\mathbf F_{p^2}$ Gauss 和为 $p\xi(s)$ 或其逆号取向的同值。直接按迹分层，非零迹各层和相等，零迹非零元层和为 $(p-1)\xi(s)$，因总和零故每个非零迹层和为 $-\xi(s)$。$\xi(s)=-1$，故 $p$ 处新增根号为 $-\xi(s)=+1$。两个真正的中央值都有正号。

## 3. 原始环类余类的两个共轭轨

令 $U=(\mathcal O_K/p)^\times/\mathbf F_p^\times$，以 $\alpha\mapsto\bar\alpha/\alpha$ 作范数一参数。$p$ 环类群为 $U/\mu_3$，阶 $M$。固定本原特征，在 $(\mathbf Z/M)^\times$ 取幂给全部本原 $\xi$。若 $3\nmid M$，这些是一整个固定 $K$ 的系数共轭轨。若 $3\mid M$，须对 $k\equiv1,-1\bmod3$ 分别取平均；每份都是一个固定 $K$ 的轨。因为一个伸到 $\overline{\mathbf Q}$ 的此类自同构固定 $\psi_d$ 的 $K$ 值，便将整个 CM 新形式送至同轨成员。以下在每一份平均上成立
$$
            \operatorname{avg}_{\xi}L(\mathrm{AI}(\psi_d\xi),1)
                           \longrightarrow \pi/\sqrt3 . \tag{2}
$$

精确级固定为 $36p^2$ 或 $144p^2$。原始权二函数方程的正号 Mellin 两半相同，给系数核 $2\exp(-c_d\,\mathrm N\mathfrak a/p)/\mathrm N\mathfrak a$，$c_d=2\pi/6$ 或 $2\pi/12$。同 R1954 §3，对每个素于 $6p$ 的理想剥去正整数方向 $n$，剩唯一可见 primary 生成元 $\beta=a+b\zeta_3\equiv1\bmod 3$。沿有理标量，$\psi_d((n))=\chi_{-3}(n)n$；$\xi$ 平凡。非标量相位取模至多一。$F(u)=\sum_{(n,2p)=1}\chi_{-3}(n)e^{-un^2}/n$ 有一致界 $|F(u)|\ll e^{-u}$，见 R1954 §3 的有界部分和。唯一单位射线 $\beta=1$ 贡献 $2F(c_d/p)\to 2\sum_{2\nmid n}\chi_{-3}(n)/n=\pi/\sqrt3$。必须再控制非单位射线，不能以所有角色的平均替代。

写 $x=\bar\beta/\beta\bmod p$。$3\nmid M$ 时其像的阶 $o=\operatorname{ord}(x^3)$，全部本原字符的迹为 $\mu(o)/\varphi(o)$。$3\mid M$ 时分两轨，三部分的几何级数如 R1954 (2)：仅当 $x$ 在商 $U/\mu_3$ 的三初阶至多三时非零，绝对值为 $|\mu(o)|/\varphi(o)$，此时 $o=\operatorname{ord}(x^9)$、$3\nmid o$。统一写 $b_0=3$ 或 $9$；每个有贡献的 $o$ 平方自由，$b_0o\mid N$。若 $o\le2$，只有至多 $18$ 条模 $p$ 直线。若 $\bar\beta^{2b_0}=\beta^{2b_0}$ 在 $K$，则可见、范数素于 $6p$ 迫理想无分裂、惰性或三处分歧素因子，故 primary $\beta=1$。否则 $|\beta|\ge(p/2)^{1/(2b_0)}$，各线可见点数 $\ll1+H^2/p$ 给这段非单位总计 $O(p^{-1/18}+p^{-1/2})$。

对 $o>2$，按 R726 §§2–7 与 R1954 §3 的原计数，说明新的九重映射不改变界。$o$ 阶元素总共至多 $b_0\varphi(o)$ 条提升直线，故 $N_o(H)\ll\min(H^2,\varphi(o)(1+H^2/p))$。设 $L=\log p,Y_0=L^{1/4},X=e^{302\sqrt L},Y=e^{303\sqrt L},R=\operatorname{rad}(M)$，$J'=2^{\omega(R)}$。小球 $|\beta|\le Y_0$ 用 $2|\beta|^{b_0o}\ge p$ 得 $o\ge(L-\log2)/(9\log Y_0)$，$\varphi(o)\ge\sqrt{o/2}$，总贡献 $O(L^{-1/4}\sqrt{\log L})$。中间二进壳 $o>H^4$ 的贡献由全格点数为 $O(H^{-1})$。若 $o\le H^4,\log H\le 304\sqrt L$，R726 Lemma 726.3 中 $k=\lfloor(L-\log4)/(2\log H)\rfloor$ 的独立单项式仍在阶 $b_0o$ 的同一群；若乘法秩为 $r$，有 $\binom{k+r}r\le9H^4$，依该引理原不等式得 $r\ll_{304}\log H$。投影至 $r$ 个分裂素赋值坐标注入，以 $\sigma=1/8$ 的 Euler 乘积给 $N_o(H)\le H^{1/4}\exp(C_{304}(\log H)^{7/8})\ll_{304} H^{1/2}$。倒 Euler 函数乘积 $\sum_{o\mid R}1/\varphi(o)\ll(\log L)^8$，因此这些中间壳总计 $O(L^{-1/4}+C_{304}L^{-1/8}(\log L)^8)$。R726 (726.26–27) 剩余大阶 $o>X$ 及 $o\le X,|\beta|>Y$ 的两界分别为 $O(e^{-2\sqrt L/\log L}+J'e^{-L/2})$、$O(e^{-\sqrt L}+e^{302\sqrt L-L/2})$，变更每线常系数 $3\to9$、Gaussian 常数 $c_d$ 均只改大 $O$。各项趋零，得 (2)。

Shimura 的权二临界值代数性使同轨的中央零性在全部系数嵌入下相同（亦见 R1954 §4 的有理模符号证明）。两轨分别用 (2)，给全部精确 $M$ 的两因子都非零，包括 (1) 的 $\chi,\chi^{-1}$。R2020 的 $K=M_{\rm CM}$ 的 Kato 14.2/14.3 与同源分解于是消掉 $A(H)$ 的实际 $\lambda^3$ 分量。$\lambda$ 是任一忠实旋转，$(\mathbf Z/N)^\times\to(\mathbf Z/M)^\times$ 满，故所有精确阶 $M$ 分量均消失。R2020 已证单个旋转缺失的高度不等式即给开头所述界。


## 4. 原超奇邻点的整个闭盘

先取非堆栈超奇源的一个细标记剩余点。也允许 $J_0=0$，但在该情况取六层 $A_0:s^2=t^3-1728$ 上的剩余点 $(0,s_0)$，固定 $s_0^2=-1728$ 的一个根。局部环的系数取一个充分大的有限未歧整数环 $W$（也可用严格未歧完备环），含需要的剩余标记和 $\mu_{p+1}$。源与靶分别采用同一个固定细模问题及 $p$ 次同源的输运标记，靶的 Weil 配对连通分量可与源不同。两点在细模曲线上的局部环光滑。R2021 §1 根据 [Katz–Mazur，Theorems 6.6.1、13.4.6](https://math.bu.edu/people/jsweinst/AWS/Files/KatzMazurArithmeticModuli.pdf#page=211) 已对这些真实邻点写出兼容坐标 $X,Y$ 的单方程
$$
              (X-Y^p)(X^p-Y)+p\,u(X,Y)=0,\qquad
                u_0=u(0,0)\in W^\times .                  \tag{3}
$$
源靶至 $A_0$ 的映射在内部都 étale。确切地，完整素外六标记到交换子模曲线的有效椭圆稳子平凡，因 $\operatorname{PSL}_2(\mathbf Z)\to C_6$ 对两个椭圆稳子分别忠实，且剩余特征大于三。故在非堆栈超奇源可任选 $J$ 的一个 $W$ 上提升 $J_*$，写 $J=J_*+pz$；在所选 $J_0=0$ 源直接写六标记坐标 $t=pz$，$s$ 由 $s\equiv s_0$ 唯一解析决定。在两种情况下，保持 (3) 所选的兼容参数而只作代入，得到
$$
         X=p x(z),\qquad x(z)\in W\langle z\rangle,\quad
               \overline{x(z)}=a+bz,\quad b\ne0 .           \tag{4}
$$
这是分别以 $J-J_*$、$t$ 为源的光滑参数作幂级数换元；其常数在 $pW$、线性项是单位，二次及以上在除 $p$ 后仍被 $p$ 整除。$J_0=0$ 时 $t$ 是 $A_0$ 的光滑参数，因为 $2s_0\ne0$；粗 $J=t^3$ 不是这一坐标。

令 $\pi^N=-pu_0$，$R=W[\pi]\langle z\rangle$。把 (3) 代 $Y=\pi V,X=px(z)$，除以 $\pi^N$，系数在 $R$，模 $\pi$ 成 $V^N=1$。每个 $\alpha\in\mu_N$ 给完整 Tate 代数上的唯一 Hensel 解 $V_\alpha\equiv\alpha\bmod\pi$。原幂级数在该代入后收敛为有界 $V$ 的 restricted series。$Y_\alpha=\pi V_\alpha$ 是 (3) 的 $N$ 个不同解，恰为原全部 $p+1$ 条核线的同源邻点；有限平坦的相对秩是 $p+1$。令 $\sigma$ 在 $W[\pi]/W$ 上有 $\sigma(\pi)=b_\sigma\pi$，则在固定未歧源特化上
$$
                   \sigma(Y_\alpha)=Y_{b_\sigma\alpha}.
$$
对前述真正原点，两种未歧源特化都有效：在非堆栈 $p$ 位 $J(J-1728)$ 为单位，在 $p\mid t$ 时 $v_p(J)$ 为三倍且 $v_p(J-1728)=0$。R2021 §1 的极小判别式论证给同 $J$ 好超奇二扭，故素外标记可在未歧环上取。$b_\sigma$ 忠实，原惯性就是全 $C$。即使最初任取的忠实 $\lambda$ 有另一幂次，函数 $\alpha\mapsto\alpha^{-3}$ 对惯性仍有精确阶 $M$，而 §3 消失了这一阶的每个全局旋转。这里没有仅凭两个字符本原便将指定 $\lambda$ 的角度与某个局部参数暗同。

把靶细标记映入固定 $A_0$，以 $W$ 上 $Y=0$ 的靶提升 $P_*$ 作平移。写
$$
  \mathcal L(Y)=\log_{A_0}(P(Y)-P_*)=\int_0^Y\omega(y)\,dy,\qquad
  \omega(Y)=(w_0+w_1Y+w_2Y^2+\cdots)\,dY .
$$
下文在取系数时以 $\omega(Y)/dY$ 表示其系数级数。整不变微分沿靶 étale 参数拉回，故 $w_i\in W$ 且 $w_0$ 单位。$\mathcal L(\pi V_\alpha)$ 是 $R[1/p]$ 中的收敛级数。完整高尾亦有界：$A_0$ 在 $p\equiv2\bmod3$ 超奇。用任一原点整局参 $T$，$[p](T)\in pW[[T]]+(T^{p^2})$；由 $\log([p]T)=p\log T$ 逐次比较 $1<k<p^2$，$p(1-p^{k-1})[T^k]\log$ 是只含此前系数的 $p$ 倍，故这些系数全整。整换元 $T=T(Y)$ 且 $T(0)=0$ 传给 $\mathcal L$。更高系数一般下界为 $-v_p(k)$（由整微分积分），$k\ge p^2$ 时 $k/N-v_p(k)>3/N$，且趋向无穷。于是求三阶时无来自分母的高阶返回。

定义整个盘上的单个函数
$$
 F(z)=\frac{1}{N\pi^3}
       \sum_{\alpha\in\mu_N}\alpha^{-3}\mathcal L(Y_\alpha(z)).
                                                               \tag{5}
$$
计算 (5) 的整性及首个剩余多项式。设 $u(0,Y)=u_0+u_1Y+u_2Y^2+\cdots$，令
$$
 B(Y,z)=1+(u_1-x(z))Y/u_0+(u_2/u_0)Y^2 .
$$
由 (3) 除以 $\pi^N$，$Y_\alpha^N/\pi^N=B(Y_\alpha,z)+O(\pi^3)$；这里 $u(X,Y)-u(0,Y)$ 含因子 $p$，而 $(X-Y^p)X^p/p$ 赋值至少 $p-1$，两者都不贡献到该截断。取以 $\alpha$ 为首单位的 $N$ 次根得
$$
 Y_\alpha=S B(Y_\alpha,z)^{1/N}+O(\pi^4),
                      \qquad S=\pi\alpha .
$$
前三阶 Lagrange 反演中的分母只含 $2,3,N$，均为单位。因 $\sum\alpha^{i-3}=0$ 对 $i=1,2$ 成立，(5) 属于 $R$，且它的模 $\pi$ 值是
$$
 \overline{F}(z)=\frac13[Y^2]\bigl((\bar w_0+\bar w_1Y+\bar w_2Y^2)
          \overline{B}(Y,z)^3\bigr).                         \tag{6}
$$
具体为 $\bar w_0(\bar A^2+\bar B_2)+\bar w_1\bar A+\bar w_2/3$，
$A=(u_1-x(z))/u_0,\ B_2=u_2/u_0$。幂指数 $3/N$ 在剩余域是 $3$。由 (4)，$z^2$ 首系数为 $\bar w_0(b/\bar u_0)^2\ne0$，故 (6) 的次数严格为二。Tate 代数的 Weierstrass 预备或 Strassmann 定理遂给 (5) 在整个闭单位盘上至多两个几何零点，重数也在内。换到更大的完整系数域，该上界仍保持。

在任一有上述原曲线的源特化，§3 的阶 $M$ 消失使 (5) 真正取零。说明点与对数的接口：R2020 式 (4) 的有理邻点经源六标记 $(t,s)$ 的解扭落到这里 $A_0$ 的真实靶点。每个角色的整系数阶数投影若在 $A(H)\otimes\mathbf C$ 为零，则在整数系数张量中为挠。先按圆分整数的整基取和，$\sum\alpha^{-3}=0$ 可逐坐标减 $P_*$；在形式盘取真对数消掉挠，再用选定 $p$ 嵌入线性组合，即得 (5) 的零。于是每个非堆栈 $J_0$ 的全部有理源只可能给至多两个 $J$。

## 5. 同一原 $J$ 的三个堆栈标记

若 $J\ne0$ 且 $p\mid J$，因它是整数立方有 $p\mid t$。在同一未歧域选择 $s^2=J-1728$ 且 $\bar s=s_0$。三种原始六标记
$$
                  (t,s),\quad(\zeta_3t,s),\quad(\zeta_3^2t,s)
$$
都专化到 $A_0$ 上同一点 $(0,s_0)$。固定其上一个细标记剩余点，因细层到 $A_0$ 在此 étale，三者均由**同一**形式盘唯一抬起。每个抬起的点是在同 $J$ 的原曲线上选择素外标记（可过未歧域作同构或同一好二扭）；标记的 $p$ 邻点按 R2020 的 $U,W$ 真输运。改变 $t\mapsto\zeta_3t$ 仅把固定 $A_0$ 上的目标坐标乘相应 CM 三次单位，作为群自同构保留角色挠性；改取细标记也只重标同一全部 $p$ 线。故每者都须使 §4 的同一 $F$ 为零。在 $z=t/p$ 的盘中这给三个不同的几何零点，违反 (6)。消去的是真正 $p\mid J$ 的整个本支，而不是把一些 CM 参考点当反例。该证明没有断言非堆栈盘内余下的零点都是 CM，也没有得到所有 $J\equiv1728\bmod p$ 的零性。