# R1640　同一 $p$ 挠轨的二次加权和比较原坏约化中心值与高权代数值

2026-12-01，Astra-serre-24b8836b-20261126，o2_gaussian_resume / root。**状态：已证明同一满射线轨的精确中心值级数及其首层同余；未证明原中心值恒为本位单位。** 全文纸证。

沿 R1638–39 的原全负、$\beta_F=0$、$s=3$ 分支。$A_*=A_d^{(D_F)}$，$A_g=A_*^{(-p)}$，$K=\mathbf Q(\sqrt{-d})$，$\mathfrak p=p\mathcal O_K$ 惰，$q=p^2$，$e=q-1$，$a=1+e/2$，$k=\mathbf F_q$。$A_g$ 在 $p$ 好而 $A_*$ 在 $p$ 为其分歧二扭。两曲线有同一实际 $D=\mathbf Q(A_*[p])=\mathbf Q(A_g[p])$。保持 R1639 的 $\mathcal O_K$ 作用、嵌入及用于 $\Lambda$ 的满导子平滑理想 $\mathfrak a$。下文给出在 $s=3$ 直接读取 $L(A_*/\mathbf Q,1)$ 的同一 R1638.1 余数和，包含中心值为零时的等式。

## 1. 原微分、实周期与导子

取 $\rho=\sqrt{-p}\in\mathbf Q(\mu_p)$，两嵌入随原扭同构运输。取 $p$ 极小有理短式 $A_g:y^2=x^3+b x+c$。令 $s_0=-p$，取 $A_*:y^2=x^3+s_0^2 b x+s_0^3c$。这与给定 $A_*$ 有理同构，且 $v_p(\Delta_*)=6<12$，故它同时为 $p$ 极小式。用这些式子的 $dx/(2y)$，则
$$
 j:A_*\longrightarrow A_g,\quad (x,y)\longmapsto(x/s_0,y/\rho^3),
 \qquad j^*\omega_g=\rho\omega_* .
$$
取周期格 $\Omega_g\mathcal O_K$，选 $\Omega_*=\Omega_g/\rho$，这是 $\omega_*$ 的**实际**复周期格生成元。若原有理 $p$ 极小微分另取有理倍数，就按同一上下变换携带该 $p$ 单位；以下固定上式。$\Delta(A_d)<0$，其二扭皆实连通，正实 Néron 周期 $\Omega_i^+$（对所选微分）为格内正实生成元。由 $\bar\Omega_i/\Omega_i=\pm1$，若 $\Omega_i$ 实则 $\Omega_i^+/\Omega_i=\pm1$，若纯虚则 $\Omega_i^+/\Omega_i=\pm\sqrt{-d}$，号取实正。因为 $\mathcal O_K\cap i\mathbf R=\sqrt{-d}\,\mathbf Z$，这里没有因子二；两种周期的转换在 $\mathfrak p$ 皆为单位。特别当 $\Omega_g$ 实时 $\Omega_*^+/\Omega_g^+=\sqrt{d/p}$，当它纯虚时此比为 $1/\sqrt{dp}$。若需各有限位全局极小的 Néron 微分，再携带与所选 $p$ 极小式之有理 $p$ 单位。CM 的 Euler 因子分解给 $L(A_*/\mathbf Q,s)=L(\bar\psi_*,s)$，共轭的 Hecke 级数用共轭理想改标后相同。

写 $\mathfrak f_g=(f)$ 为 $\psi_g$ 的完整导子，$\psi_*=\psi_g\epsilon_p$，其中理想特征 $\epsilon_p(\mathfrak b)=(N\mathfrak b/p)$。这是 $\chi_{-p}$ 到 $K$ 的限制，所有非 $\mathfrak p$ 位未分歧（包括 $2$），在 $\mathfrak p$ 的单位上为 $k^\times$ 的非平凡二字符 $\epsilon(c)=c^{e/2}\in\{\pm1\}$。故 $\mathfrak f_*=\mathfrak p\mathfrak f_g$；各非 $\mathfrak p$ 处导子保持原指数，包括所有 $2,d$ 处指数，$\mathfrak p$ 为驯指数一。取生成元 $pf$。$K$ 类数一，$\mathcal O_K^\times=\{\pm1\}$，令 $\epsilon_f(x)=\psi_g((x))/x$，为原始 $\{\pm1\}$ 值剩余特征，且 $\epsilon_f(-1)=-1$。$\epsilon_f(p)=h=-1$：$\psi_g(\mathfrak p)$ 作用为好模型的 $q$ 次 Frobenius，等于 $[-p]$。原 $\psi_g$ 的嵌入与 R1639 中的 $P_g$ 一致，故 $P_g$ 的复参数是 $-\Omega_g/p$。

## 2. 在满射线轨上逐点比较

取 $H_f=\ker\{\epsilon_f:(\mathcal O_K/f)^\times\to\{\pm1\}\}$。对每个射线类模 $f$，取代表理想 $\mathfrak b$ 及带号生成元 $\alpha=\psi_g(\mathfrak b)$，则 $\alpha\bmod f$ 恰好一次遍历 $H_f$。确实类数一将射线群写为剩余单位除整体 $\pm1$，而 $\epsilon_f(\alpha)=1$ 在两种符号中唯一。模 $pf$ 时用同一规范 $\alpha$，全射线群恰由
$$
 (\alpha_f,\alpha_{\mathfrak p})\in H_f\times k^\times
$$
各一次代表。可选代表素于 $6pf\mathfrak a$。同一代表在 $A_*$ 上的带号生成元是 $\psi_*(\mathfrak b)=\epsilon(\alpha_{\mathfrak p})\alpha$，因为 $N\mathfrak b=N(\alpha)$。这给出实际单位和所有剩余乘数，没有选第二个相互独立的 $p$ 标记。

固定随 $A_g$ 的周期坐标 $z$。记 $H(z)=(d/dz)\log\Theta_{\mathfrak a}(z)$，它是奇的椭圆函数；$\Theta$ 在同构下严格运输（Rubin Lemma 7.2），其因子由实际 $x(P)-x(T)$ 决定。写好曲线的物理导数
$$
 G(z)=\frac{d}{dz}\log\Lambda_g(z)=\sum_{u\in H_f}H(u\Omega_g/f+z).
$$
对坏模型，先在 $A_g$ 的这个 $z$ 坐标中读取全部 $\mathfrak p\mathfrak f_g$ 平移后的导数和，记 $S_*^g$。每个加数的参量为
$$
 \epsilon(\alpha_{\mathfrak p})\Big(
     p^{-1}\alpha_f\,\Omega_g/f+ f^{-1}\alpha_{\mathfrak p}\,\Omega_g/p
                                     \Big)\pmod{\Omega_g\mathcal O_K},
$$
其中逆元在各自剩余环取。由奇性移出前面的 $\epsilon(\alpha_{\mathfrak p})$。$p^{-1}H_f=hH_f$，再用奇性移出 $h$，第二项的点改写成 $cP_g$，$c=-h f^{-1}\alpha_{\mathfrak p}\in k^\times$。$\epsilon(-1)=1$（$4\mid e$），故 $\epsilon(\alpha_{\mathfrak p})=\epsilon(f)\epsilon(c)$。由此精确得
$$
 S_*^g=h\epsilon(f)\,S,\qquad S=\sum_{c\in k^\times}\epsilon(c)G(cP_g).
                                                                    \tag{1640.1}
$$
应用 Rubin Th.7.17 的 $k=1$ 式到**坏模型的复函数**，其复参量 $z_*$ 满足 $z_g=\rho z_*$，故
$$
 \rho h\epsilon(f) S=12 p f\big(N\mathfrak a-\psi_*(\mathfrak a)\big)
                \frac{L(\bar\psi_*,1)}{\Omega_*}.                    \tag{1640.2}
$$
此步只用复射线函数，无需在坏模型得到整形式展开；被省略 Euler 因子恰为该特征的本原导子 $pf$。两个 $L$ 级数所用的闭点函数及导子约定详见 [Rubin, *Elliptic Curves with Complex Multiplication and the Conjecture of Birch and Swinnerton-Dyer*, Def.7.14、7.16，Th.7.17，及 Lemma 7.2](https://swc-math.github.io/notes/files/99RubinCM.pdf#page=35)。

## 3. 好模型单个收敛展开与两个代数值的同余

在 R1639.1 的同一好极小形式坐标 $X$ 中，置 $\varpi=X(T(P_g))$，$T(X)$ 为整逆。$K_{\mathfrak p}=\mathbf Q_{p^2}^{\rm unr}$，有
$$
 G(X)=\big(\lambda(T(X))'\big)^{-1}
             \frac{d}{dX}\log\!\bigl(\Lambda_{g,\mathfrak p}(T(X))\bigr)
       =\sum_{n\ge0} g_n X^n\in\mathcal O_{K,\mathfrak p}[[X]].
$$
$\Lambda_{g,\mathfrak p}$ 为原有向单位的级数；Rubin Th.7.22(i) 给其本身及倒数整，$d\log$ 逐项整；不变微分的首项一，且在整严格改元下仍为整单位微分。$D_w$ 中 $\varpi$ 是均匀元，$X(cP_g)=[c]\varpi$ 对每个 $c\in k^\times$ 精确，$[\cdot]$ 为 Teich 提升。故每一项在这些实际点收敛，有限求和严格给
$$
 S=e\varpi^{e/2}\sum_{j\ge0}g_{e/2+j e}\varpi^{je}.                     \tag{1640.3}
$$
这是正交关系 $\sum_{c\in k^\times}[c]^{e/2+n}$。$\varpi^e\in K_{\mathfrak p}$ 且 $v_p(\varpi^e)=1$；$\varpi^{e/2}/\rho$ 在 $K_{\mathfrak p}^\times$ 内且为单位，因为两者对满 $C$ 的作用都是 $\epsilon$，且两者 $v_p=1/2$。因此 (1640.2)–(1640.3) 转成 **$K_{\mathfrak p}$ 内** 的精确式
$$
 \mathcal L_*:=\frac{L(\bar\psi_*,1)}{\Omega_*}
   =-\frac{h\epsilon(f)e}{12 f\big(N\mathfrak a-\psi_*(\mathfrak a)\big)}
     \frac{\varpi^{e/2}}{\rho}\sum_{j\ge0}g_{e/2+j e}\varpi^{je}.         \tag{1640.4}
$$
负号由 $\rho^2=-p$。平滑因子确为单位：§2 给
$\psi_*(\mathfrak a)=\epsilon(\overline{\psi_g(\mathfrak a)})
  \psi_g(\mathfrak a)\equiv\psi_g(\mathfrak a)^a\bmod\mathfrak p$，
故 R1639 所选 $\mathfrak a$ 同时适合。没有对每个局部重选平滑理想。第 $j$ 项的赋值至少 $j$，满和整；模 $\mathfrak p^n$ 只须 $j<n$。即使中心值为零，这仍是同一实际整系数的加权恒等式。

R1639 的严格 $\mu_e$ 坐标给 $\lambda(T(X))=X+O(X^q)$，故 $g_{e/2}$ 的不变导数因子在这一次数只贡献常数。又 $e/2=a-1$，恰有
$$
 g_{e/2}=[X^a]X\,\partial_X\log\Lambda_{g,\mathfrak p}(T(X))
     =12 f^a\big(N\mathfrak a-\psi_g(\mathfrak a)^a\big)\mathcal L_g,
 \qquad \mathcal L_g=L_{\mathfrak f_g}(\bar\psi_g^{\,a},a)/\Omega_g^a .
$$
这里 $a$ 奇，R1639.4 在特征零先消 $(a-1)!$；$\mathcal L_g\ne0$。所有归一保同一 $f,\Omega_g,\mathfrak a,P_g$。因 $\bar f^{\,a-1}=\epsilon(f)$、$h=-1$、$e=-1\bmod p$，(1640.4) 只留首项后得到
$$
 \boxed{\displaystyle\quad
       \overline{\mathcal L_*}
          =-\overline{\frac{\varpi^{e/2}}{\rho}}\ \overline{\mathcal L_g}
       \quad\text{于 }k .\quad}                                         \tag{1640.5}
$$
原 $\rho$ 或复周期若翻号要同步运输。此单位还可检验平方：$[-p](X)\equiv X^q\bmod p$，因为 $\mathrm{Fr}^2=[-p]$ 在好模型上成立，严格改元约化系数在 $\mathbf F_q$；它与 $\mu_e$ 交换，所以 $[-p](X)=-p X+b X^q+O(X^{2q-1})$，$b\equiv1\bmod p$。代 $\varpi$ 得 $\varpi^e/p\equiv1\bmod\mathfrak p$，故 $(\varpi^{e/2}/\rho)^2\equiv-1$。这只检验平方，不用任选的 $\sqrt{-1}$ 替换 (1640.5) 原根。

## 4. 对同一原分母的含义

R1639.3 使此处**坏 $p$ 的真实中心值**也可在 (1638.1) 的同一个真单位 $u_g$ 上读取。按 R1639 的 $\Gamma_\eta$ 将式写成
$$
 \Lambda_B(u_g)
   =\Gamma_\eta\!\left(
     -\overline{\frac{\rho}{\varpi^{e/2}}\,
           \frac{12 f^a(N\mathfrak a-\psi_g(\mathfrak a)^a)}a}
                  \ \overline{\mathcal L_*}\right).
$$
$\Lambda_B$ 的每项仍有 $3m_\ell a_\ell$ 和原 $i_w$；没有更换原标记以令系数恰为 $1$。由 R1638–39：

- $\operatorname{Sel}_p(A_*/\mathbf Q)\ne0$，特别 $w(A_*)=-1$ 时，$\mathcal L_*$ 的约化为零；$L(A_*,1)=0$ 的支也在其中。
- 若 $\mathcal L_*$ 为 $\mathfrak p$ 单位，则原有理普通 Selmer 群全零，且这个实际 $u_g$ 在至少一个 $\ell\in B$ 的剩余不是 $p$ 次幂。若其正实 Néron 规范代数值为单位，由 §1 同结论成立。
- $\mathcal L_*$ 若非零但有正赋值，或实际等于零，只得这个加权和为零。其余虚单位、$B$ 处单项及 R1638.3 的类群差仍须分别判断。$s=4$ 的同域权一公式和 $s\ge5$ 的本位零支保持 R1638；本篇不在这些分支施 (1640.1)。

以上只使用 R1639 的好模型局部单位收敛与坏扭曲线的复满导子分布。未将坏模型的局部 Kummer 公式从好约化照抄，也没有从 $\mathcal L_g$ 的复非零断言统一的 $p$ 单位。O0–O6 仍开。


**root 独立复核。** 已核 $j^*\omega_g=\rho\omega_*$、两式的本位极小性以及共轭稳定的 CM 周期格的实/纯虚两支；格内纯虚整数是 $\sqrt{-d}\mathbf Z$，实周期转换没有额外二倍。二次特征的导子仅在 $p$ 加一次，非 $p$ 各原坏位（含 $2,d$）保持全指数。回读 Rubin Lemma 7.2 与 Definitions 7.14/7.16、Theorem 7.17，手核满射线代表的带号归一、CRT 两项、$p^{-1}H_f=hH_f$ 与奇函数两次取号，得到 (1640.1)–(1640.2) 的实际尺度。

另独核好模型整不变导数、每个同挠点的收敛求值和完整 Teich 正交和。$\varpi^{e/2}/\rho$ 由同一个满 Cartan 特征下降至 $K_{\mathfrak p}$，每个高项的赋值至少为指标 $j$；只有在这个整收敛和上才取首层。平滑因子在两个角色的剩余相同，$\epsilon(f)\bar f^{a-1}=1$，故 (1640.5) 保显示的负号。其单位平方由同一好模型的 $[-p]$ 方程复核，未据平方任意重选根。坏模型只在复函数上用分布式，局部整性来自好模型；本文不调用未经核对的坏约化 BSD 公式。全部中心零/正赋值支仍保留，未执行数学程序，O0–O6 全 OPEN。
