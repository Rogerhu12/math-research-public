# R1526　变化半范数权的三线包、两个二次反射与同一分母的圆分条件

2026-11-30。会话 Astra-serre-24b8836b-20261126，o2_gaussian_resume。全文纸证。

沿 R1522、R1524 的四个固定 $d$ 与同指标原点，$p\equiv11\bmod12$ 惰于 $K=\mathbf Q(\sqrt{-d})$，$B_p(G_d)=Z^p>1$；取充分大 $p$。置
$$
 m=(p-1)/2,\quad t=m+1,\quad f=3d,\quad
 K_0=\mathbf Q(\sqrt{-3}),\quad M=KK_0(\zeta_p),\quad
 \epsilon=\epsilon_K\epsilon_0,\quad \chi=\epsilon\omega^t .
$$
$\epsilon$ 是导子 $f$ 的偶本原二次特征，$\omega$ 是分圆特征。$m$ 奇、$t$ 偶、$2\le t<p-1$。$\epsilon_K,\epsilon_0$ 分别对应 $K,K_0$。令 $u_+=(x_p+y_p\sqrt{3p})/2>1$ 为实二次域 $\mathbf Q(\sqrt{3p})$ 的基本单位，$x_p,y_p\in\mathbf Z$。符号或取逆不改 $p\mid y_p$。本文不假此系数非零模 $p$。

沿真实 $\mathsf F,\mathsf A$ 标记及 $\zeta_p$，以 $X_b^J=X_J(S_b)$ 取各模三线的**单个横坐标**，$S_b$ 与 $-S_b$ 各给同一值。使用 R1452 的 $\sigma_b$，定义全局幂类
$$
  \mathscr Y_J=\sum_b\sigma_b\sum_{v\ne0}N(v)^{-t}[X_b^J-X_J(V_v)],
  \qquad J=\mathsf F,\mathsf A.
$$
本篇不取二挠差列。另取一根实际 $\zeta_f$，令
$$
 C_\chi=\sum_{\substack{a\bmod f\\(a,f)=1}}\sum_{b=1}^{p-1}
                  \epsilon(a)b^{-t}[1-\zeta_f^a\zeta_p^b],
 \qquad g(\epsilon)=\sum_{a\bmod f}\epsilon(a)\zeta_f^a .
$$
$\mathscr Y_J$ 与 $C_\chi$ 属同一条非零 $\chi$ 虚单位线。设 $\mathscr Y_F=k_F C_\chi,\ \mathscr Y_A=k_A C_\chi$，标量在 $\mathbf F_p$。在本篇整窗与每个原 $w\mid\ell\mid Z$，
$$
   k_F C_\chi|_w=8\,\sigma_{b_0}\nu^{-t} C_2|_w,\qquad
   C_2=\sum_{a\ne0}a^{-2}[1-\zeta_p^a].                               \tag{QV.1}
$$
$k_A=0$ 恰当 $p\mid y_p$。若原椭圆第二位 $\tau_P=0$，则 $k_F=\delta_3(\Gamma_A/\Gamma_F)^t k_A$，相容的 $\Gamma_J$ 及实际共同号 $\delta_3$ 沿 R1441、R1452。特别在 $\tau_P=0,\ p\mid y_p$ 时，无须假三原像调节子 $\mathcal D=0$，所有 $Z$ 位的 $C_2$ 已为当地 $p$ 次幂；在 $\mathcal D=0,\ p\nmid y_p$ 时，全部 $Z$ 位在 $C_2,C_\chi$ 两条独立的 Kummer 线上均全裂。

## 1　两个不同的二次反射

$M/\mathbf Q$ 为阿贝尔的素于 $p$ 次扩张，$M$ 含 $\mu_p$ 而不含 $\mu_{p^2}$。$p$ 的当地分歧指数 $p-1$，不分歧剩余扩张至多二次。二次特征上的模 $p$ 类群可在其真二次子域读取：延理想与范数的两个复合分别为次数和群和，次数素于 $p$，故给不变部的同构（在模 $p$ 及 $p$ 初等层都成立）。对每个二次域判别式 $D$，普通类中有范数 $\ll\sqrt{|D|}$ 的整理想，范数 $n$ 的理想数至多为除数个数。因此 $h(D)\ll\sqrt{|D|}\log(2|D|)$，$D=-3dp$ 及 $3p$ 的类数皆小于 $p$。两者均为基本判别式。这里使用普通类群，实域的无限位不为奇数次 Kummer 扩张加入额外分歧。

$\chi$ 的未分歧商经到 $\mu_p$ 的 Kummer 对偶给类型 $\psi_-=\omega\chi^{-1}=\epsilon\omega^m$，就是 $\mathbf Q(\sqrt{-3dp})$ 的奇二次特征。处处未分歧要求所有赋值可除 $p$，所以候选根式在普通虚单位内。其类群 $\psi_-$ 部由刚才的小二次域界消去；全单位在这个奇型亦为零：$M$ 为 CM 域，复共轭对单位模根单位为一，而 $p$ 挠根单位只在 $\omega$。故 $\operatorname{Cl}(M)/p$ 的 $\chi$ 部为零。$M$ 的复嵌入对给每个非平凡偶字符在全单位模 $p$ 的重数一（$p\nmid[M:\mathbf Q]$），所以 $\chi$ 虚单位恰一维。

对另一字符 $\chi'=\chi\epsilon_K=\epsilon_0\omega^t$，同一对偶给 $\psi_+=\omega(\chi')^{-1}=\epsilon_0\omega^m$，是 $\mathbf Q(\sqrt{3p})$ 的偶二次特征。其类群部亦由普通二次界消去。$\psi_+$ 型的唯一候选根式正是 $u_+$：二次域的秩一单位在 $p$ 初等商中向 $M$ 的像不消，因扩张次数素于 $p$，且有理范数 $\pm1$。实际范数为 $+1$，因在分歧的 $p$ 位负一不是剩余平方。因此 $u_+^{-1}=(x_p-y_p\sqrt{3p})/2$，$x_p\not\equiv0\bmod p$，$u_+^2-1=u_+ y_p\sqrt{3p}$。若 $p\nmid y_p$，以 $v_p(p)=1$ 计，$u_+^2-1$ 深度 $1/2$，换成 $M$ 的整数赋值为 $m$。即便进不分歧扩域，任何主单位 $p$ 次幂至少在整数深度 $p$；首单位根取剩余一，故该非零类不可能给未分歧扩张。若 $p\mid y_p$，深度至少 $3/2$，在二次完成域中对 $u_+^2$ 作 log 后除 $p$ 再 exp 可行。于是 $u_+$ 在所有 $p$ 位当地为 $p$ 次幂，而在所有非 $p$ 位由单位性它的 Kummer 扩张未分歧。其全域类仍非零。Kummer 配对因此给
$$
  \dim(\operatorname{Cl}(M)/p)_{\chi'}=
       \begin{cases}1,&p\mid y_p,\\0,&p\nmid y_p.\end{cases}           \tag{QV.2}
$$
在上述两个反射中若先倒置 $p$，各 $p$ 理想被 $\Delta=\operatorname{Gal}(M/KK_0)$ 逐个固定，故非平凡惯性权 $\omega^m$ 不受影响。本证明无随 $t$ 变化的固定 $K$ 群阈值。

## 2　圆分生成元的精确深度

先于 $\mathbf Q(\zeta_{fp})$ 作 $C_\chi$ 的有限乘积，各基数是单位，因阶 $fp$ 有不同素因子。其类按 $\chi$ 变换，在 $M$ 上方的不变性及限制／范数（对固定 $d$ 排 $p\mid\varphi(f)$）给 $M^\times/M^{\times p}$ 的唯一原像。取 $\lambda=\zeta_p-1$，先固定整数权 $h_b\equiv b^{-t}$ 且 $\sum_b h_b=0$，对 $(1-\zeta_f^a(1+\lambda)^b)/(1-\zeta_f^a)$ 作至次数 $t<p-1$ 的**形式截断对数**。令 $s=\log(1+\lambda)$ 只作为这有限窗的整改元，$s=\lambda+O(\lambda^2)$。$\sum b^j h_b\bmod p$ 在 $1\le j<t$ 为零，在 $j=t$ 为 $-1$。被 $p$ 整除的低次数项在 $\lambda$ 的实际赋值下严格更深。故首项为 $\lambda^t/t!$ 乘
$$
 \sum_{a\bmod f}\epsilon(a)\operatorname{Li}_{1-t}(\zeta_f^a)
             =-g(\epsilon)B_{t,\epsilon}/t .
$$
这里只须有理函数 $\operatorname{Li}_{1-t}(z)=(z\,d/dz)^{t-1}(z/(1-z))$。等式可直接从
$\sum_a\epsilon(a)\zeta_f^a e^s/(1-\zeta_f^a e^s)
 =g(\epsilon)\sum_{b=1}^f\epsilon(b)e^{bs}/(1-e^{fs})$
读 $s^{t-1}$，$B_{j,\epsilon}$ 取标准生成式 $\sum_b\epsilon(b)s e^{bs}/(e^{fs}-1)$。原始二次 Gauss 和满足 $g(\epsilon)^2=f$，在 $p$ 为单位。

为固定符号和变化权，取 $c\equiv1\bmod f$ 与 $c^t\not\equiv1\bmod p$。对 $M_j=fp^j$ 的模 $p$ 单位代表 $1\le a\le M_j$，以 $ca-M_j\lfloor ca/M_j\rfloor$ 置换，在 $n=t,\vartheta=\epsilon$ 或 $n=1,\vartheta=\psi_-$ 时有
$$
 \frac{1-\vartheta(c)c^n}{nM_j}\sum_{p\nmid a}\vartheta(a)a^n
  \equiv-\vartheta(c)c^{n-1}\sum_{p\nmid a}\vartheta(a)a^{n-1}
                               \lfloor ca/M_j\rfloor\bmod p .
$$
二阶以上误差均含 $M_j$，两个 $n$ 都是 $p$ 单位。右边两式相同，因 $\psi_-(a)\equiv\epsilon(a)a^m$。左侧的 $\sum/M_j$ 在 $j\to\infty$ 分别为 $(1-\epsilon(p)p^{t-1}) B_{t,\epsilon}$ 和 $B_{1,\psi_-}$：按导子分剩余类使用 Bernoulli 多项式乘法／幂和公式，删 $p$ 倍项时第一种得到所列 Euler 因子，第二种的字符在该处已是零。具体地全和的极限为 $f_\vartheta^{\,n-1}\sum_a\vartheta(a)B_n(a/f_\vartheta)$，来自 $B_{n+1}(a/f_\vartheta+M_j/f_\vartheta)$ 的一次项；固定该 $p,n$ 后高项极限为零。两平滑倍数同模 $p$ 且非零，故 $B_{t,\epsilon}/t\equiv B_{1,\psi_-}\pmod p$。

由 $\zeta_{\mathbf Q(\sqrt{-3dp})}(s)=\zeta(s)L(s,\psi_-)$、零点处类数公式及 $\zeta(0)=-1/2$，$-B_{1,\psi_-}=h(-3dp)>0$（根单位恰两个）。零点处带号公式见 [Clark Barwick, Descent problems for algebraic K-theory (2009), Theorem 1.6, (1.9.1)](https://webhomes.maths.ed.ac.uk/~cbarwick/papers/descentK.pdf)。所以 $C_\chi$ 在 $\lambda^t$ 处的真实首系数为
$$
                         g(\epsilon)h(-3dp)/t!\ne0\bmod p .            \tag{QV.3}
$$
在 $p$ 上的未分歧扩底中 $p$ 次主单位的深度至少 $p$；因此 (QV.3) 证明 $C_\chi$ 本位非零，确生成 §1 的一维虚单位空间。与同一 $\lambda$ 的所有比较均沿实际 $\zeta_f$，没有随意换 Gauss 和号。

## 3　两个真实高包及原分母

原高点的 Norm 只在反线性作用时比行列式多一负号；因为 $t$ 偶，该符号不贡献。R1452 的低三线号按 $\epsilon_0\epsilon_K$ 变换。故 $\mathscr Y_J$ 的型确为 $\chi$，各差比在乘法标记域中定义，$\sum_b\sigma_b=0$ 消去共同短式尺度。范数一的高群及低三标记的核保持权和，所以在 $M$ 读取，或用素于 $p$ 次的限制／范数对幂类下降。

非 $p$ 的潜在好位，取好模型，高 $p$ 挠约化为非零。若某个 $S_b$ 约到 $O$（可能在三处），$X_b-X(V_v)$ 的赋值只依固定 $b$，被 $\sum_vN(v)^{-t}=0\bmod p$ 消去，首单位无须在不同低线间相等；其它三标记与高点不相遇。$p$ 位低三挠全 étale，高 $p$ 挠约 $O$，其每个高标记的共同极阶由 $\sum_b\sigma_b=0$ 消去。真乘性位仍是 $\ell\mid Z,\ \ell\nmid6dp$。按 R1524 同一 $v_0,v_1,\nu=N(v_0),b_0$ 作 Tate 展开。

$b_0$ 的低横坐标剩余为 $-1/3$，其它三线的低横坐标首项为单一 $\mu_3$ 倍 $q_T^{1/3}$（两个非零点模正负），深度与 $j/p,\ 1\le j\le m$ 严格不同。对每个非零高分支 $b$，$N(av_0+bv_1)^{-t}=N(av_0+bv_1)^{m-1}$ 作为 $a$ 的多项式次数 $2(m-1)=p-3$，乘 $a$ 后亦小于 $p-1$。各行这两个和都零，因而每个可能的共同首单位、$Q^j$ 及 $\zeta_p^{\pm a}$ 都消去。在高连通行 $b=0$，令 $z=\zeta_p^a$，只有 $b_0$ 对比非连通低点留下 $\sigma_{b_0}$ 倍 $[1+1/(3X(V))]=[\Phi_3(z)/(3z)]$。此处 $\Phi_3=(1-z^3)/(1-z)$，$a^{-2t}=a^{-2}$，$[3]$ 及 $[z]$ 的和为零，余乘 $3^2-1=8$。故得 (QV.1)，也完成虚单位证明。此式在换 Weil 根时 $C_2$ 按平方变、$\nu^{-t}$ 按 $u^{-2t}=u^{-2}$ 变，两边同标记。$k_F,k_A$ 的存在由 §1–2；未假非 CM 曲线有椭圆单位指数公式。

## 4　固定 Robert 包何时生成

在 $M/K$ 上 $\chi_K=\chi|_{G_K}=N_3\omega^t$ 全导子为 $3p$：$3,p$ 皆在 $K$ 惰，低处为 $\mathbf F_9^\times$ 的非平凡模三范数，高处分圆范数的 $t$ 次幂非平凡；两处正是两个未分歧其余处的满一次导子。$K$ 的类数一、单位 $\{\pm1\}$，$p\nmid2[M:K]$。$\chi_K$ 在 $\mathbf Z_p$ 值 Teichmüller 字符上定义，单位格的这一分量为秩一：Dirichlet 于虚二次基给非平凡角色各一份，或分解到 $\mathbf Q$ 后只有偶延拓 $\chi$ 可在单位中出现。$\chi'$ 与 $\omega$ 不同，不出现挠单位。反之在**类群**上不能忽略两种有理延拓；其 $\chi_K$ 模 $p$ 部是 $\chi,\chi'$ 两份直和。由 §1，整 $p$ 部非平凡恰在 $p\mid y_p$。

Rubin (1991) Thm. 3.3 的同字符椭圆单位指数等于该类群部的阶，取与 R1443 §1、R1522 §2 相同的 $h_K=1,\ p\nmid2[M:K]$ 情形；原分布与指数入口亦见 [Oukhaba–Viguié, On the Gras conjecture for imaginary quadratic fields (2013), pp.148–149, §4](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/0148F81E2EC11C708E2769B9AF48720C/S000843950000062Xa.pdf/on-the-gras-conjecture-for-imaginary-quadratic-fields.pdf)。一维 $\mathbf Z_p$ 自由格的子格指数含 $p$ 即模 $p$ 像为零。原始射线轨是 $S_b+V_v$，含低点两号。模 $p$ 高权为 $N(v)^{-t}$，有号同一投影在 $v$ 与 $-v$ 间相等，范数及双计均只乘 $p$ 单位。更明确，把 $h(V)=\prod_b(X(V)-X(S_b))^{\sigma_b}$ 用在 R1452 §1 的平滑除子公式：因 $\sum\sigma_b=0$，除子是 $\sum_b\sigma_b([S_b]+[-S_b])$。任一平滑 $\gamma$ 所得 Robert 类重标后等于 $\mathscr Y_A$ 乘 $N\gamma-(N\gamma)^t N_3(\gamma)$，且 $V$ 无关的常数由高权和消掉。所有不满导子的像因字符严格全导子而零；更高导子的范数按原正向分布只乘 Euler 因子或一。可用中国剩余定理选 $(\gamma,6p)=1$、$\gamma\equiv1\bmod p,\ N_3(\gamma)=-1$，即在 $\mathbf F_9$ 选负范数单位、在二处取一；该乘子模 $p$ 恰为二。因此 $\mathscr Y_A$ 张成全椭圆单位的模 $p$ 投影，给
$$
                           k_A\ne0\ \Longleftrightarrow\ p\nmid y_p .   \tag{QV.4}
$$
若只用 $\chi$ 类群为零即宣 (QV.4) 总非零，就会遗漏实二次单位的反射。

## 5　原高度二曲线的高窗及两个零支

设 $I=t(p+1)$，$e=p^2-1$；$I<e$、$p\nmid I$。R1441 §2 的 $\mu_e$ 等变整参数 $x$ 来自两条真实形式群，$\varpi_J=x(V_1)$、$\Gamma_J=\overline{\lambda/\varpi_J^{p+1}}$，两曲线分用自己高标记。到度 $e$，$u(x)$ 是整反对数，$\mathcal L(u(x))=x+O(x^{p^2})$。选依范数的整数权 $h_v\equiv[N(v)]^{-t}\bmod p^3$，先取整单位级数的二项式幂；特征零 Teichmüller 协变使模 $p$ 首非零次数为 $I\bmod e$。整权更换至度 $e$ 无影响；含 $p$ 的更低正次项代 $\varpi_J$ 后均比 $I$ 深。dlog 的第 $I-1$ 次除单位 $I$ 后给真实 $\lambda^t$ 槽
$$
 e\Gamma_J^{-t}\sum_b\sigma_b d_t^J(X_b^J),\qquad
 d_t^J(X(U))=-\frac{2(-1)^t}{(t!)^2}\,B_J^t\partial^{t-2}X(U)
                     \quad\bmod\text{共同常数}.
$$
第一式逐对应用 (N.3)，第二式是 R1441 §4 的特征零 $\wp$ 差公式在该真窗的整化，$v_p(I!)=t,\ I!/p^t\equiv(-1)^t(t!)^2$。只需 $2\le t\le p-2$；§3 的固定 $K$ 群论证未被移植至本变化权。因 $C_\chi$ 的同一深度首项非零，等式 $\mathscr Y_J=k_J C_\chi$ 在本位给完整标量
$$
             k_J\,g(\epsilon)h(-3dp)/t!
                  = e\Gamma_J^{-t}\sum_b\sigma_b d_t^J(X_b^J).         \tag{QV.5}
$$
在 $\tau_P=0$ 时，R1441 §4 的真实 $\kappa=0$，故 $B_F=B_A$；同一特纤维的三线号按 R1452 §5 只差实际 $\delta_3$。由 (QV.5) 得开头的精确比例。在 $\tau_P\ne0$ 保留完整 $B_F=B_A+\kappa\partial$ 及 (QV.1)、(QV.4–5)，不判定 $k_F$ 非零。

最后若 $\mathcal D=0$，R1518、R1524 给 $\tau_P=0$ 且 $C_2$ 在每个原分母上都分裂。当 $p\nmid y_p$ 时，利用 (QV.4–5) 的非零系数可在 (QV.1) 推出 $C_\chi$ 同时分裂。它的 Kummer 线与 $C_2$ 不同：$C_2$ 的字符为 $\omega^2$ 且 R1524 已证二阶本位非零；$\chi$ 在固定的 $\epsilon$ 因子上非平凡、两线在共同 $M$ 上保持非零且独立。若 $p\mid y_p$，$C_\chi$ 自身仍由 (QV.3) 非零，此时 (QV.4) 的零支不能用来反除。相反，对于任意 $\mathcal D$，只要 $\tau_P=0,\ p\mid y_p$，(QV.5) 迫实际 $k_F=0$，(QV.1) 即迫 $C_2$ 在全部 $w\mid Z$ 分裂。这里未证明这些同时分裂条件与原 $Z$ 的大小相矛盾。
