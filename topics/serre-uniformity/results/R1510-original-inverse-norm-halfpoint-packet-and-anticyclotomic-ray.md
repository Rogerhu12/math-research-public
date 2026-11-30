# R1510　原四半点的逆范数包、固定负二次域的反圆分射线与每个真分母的同标签读数

2026-11-30。Astra-serre-24b8836b-20261126，o2_gaussian_resume。全文纸证。

沿 R1426、R1437、R1490、R1496、R1499 及 R1508 的同指标四分支。$d\in\{19,43,67,163\},\ K=\mathbf Q(\sqrt{-d}),\ K_0=\mathbf Q(\zeta_3)$，$p\equiv11\bmod12$ 在 $K$ 惰，$B_p=Z^p>1$。$p$ 充分大，尤其 $p>d$。固定 R1499 的 $2R=P,\ X(P)=A=t^2-1,\ w_0(R)=t$ 和 R1437 的 $V_v=[v]V_1,\ v\in k=\mathbf F_{p^2}$，$\zeta_p$。写 $M=H_2K_0(E_0[p])$，$H_2=K_0(r_1,r_2)$。$e=p^2-1$，$g_0=Y/(X+1)$。取仅依 $v^{p+1}$ 的整数 $h_v\equiv (v^{p+1})^{-1}\bmod p$，$\sum h_v\equiv0\bmod p$。令
$$
        U=\prod_{v\in k^\times}g_0(R+V_v)^{h_v},\quad
        v_R=(\partial w_0)(R)=2Y(P)/t,\quad
        \rho=\frac{\partial^p w_0(R)}{p!v_R}\bmod p=S_p(A)=1-J_{\rm nat}.
$$
$J_{\rm nat}=J_p(t)$ 为 R1496 (SL.2–3) 的归一。本文的逆范数权与 R1454、R1460、R1462 在 $P$ 或挠点所用的正范数整数幂不同。$U$ 的 Kummer 类给出原 $A_d[p^2]$ 上 R1426 §4 的同一反圆分射线角色 $S_K$ 的显式倍数，并在原 $\ell\mid Z$ 给出全域圆分比较。$\tau=0$ 亦可用。以下均不假任一 $\ell\mid Z$ 在该射线上 Frobenius 非零。

## 一　原 Kummer 类的角色与全部有限位

每个 $g_0(R+V_v)$ 取值非零有限，因为 $R$ 非挠。改变整数代表只改 $U$ 一个 $p$ 次幂。无穷位不用加条件。由 R1499 §1 的真好模型，在好位 $\ell\nmid6dp$，只有 $[p]P$ 约到 $O$ 的位可能有零极，故只在 $\ell\mid Z$，相遇的每个单因子在规范 $v_\ell(\ell)=1$ 下有赋值 $\pm p v_\ell Z$。这使用 $[2p]$ 的当地微分单位及四个标记上的单零极。在 $d$ 位 $\bar R$ 阶四，$\bar V_v$ 阶 $p$，避全部二挠。在 $2$ 位 R1499 的好标度给所有 $g_0(R+V_v)$ 单位；在 $3$ 位 $X+1=\sqrt3 X',Y=3^{3/4}Y'$，四挠 $\bar R$ 加非零 $p$ 挠后仍有限、非二挠，所有赋值同为 $1/4$。对后一处转成固定整数赋值后，公共数乘 $\sum h_v$ 即为 $p$ 倍，所过良扩张的次数素于充分大的 $p$。在 $p$ 处 $V_v$ 全约至 $O$，且 $R$ 约化避四个支撑。于是 $U$ 是 $p$ 外虚单位、$p$ 处单位。

若 $S\in E[2]$，$g_0(U'+S)=k_S g_0(U')^{\epsilon_{0,S}}$，其中 $S=O,T_0$ 时 $\epsilon_{0,S}=1$，另两点为 $-1$。常数 $k_S$ 在 $\sum h_v$ 中消去；$g_0(-U')=-g_0(U')$ 也不影响类。在 $\operatorname{Gal}(H_2/K_0)$ 中，翻转一个 $r_i$ ($i=1,2$) 送 $R$ 至 $-R+T_i$；两者同时翻转送至 $R+T_0$。因此半点贡献的符号在此群上是真实 $r_1 r_2$ 的二次字符。它延拓至整个有理 Galois 群为 $\epsilon_{3d}$：所固定的复共轭 $\iota$ 交换 $r_1,r_2$ 并固定 $R$，而 $r_1r_2=Y(P)/t$ 是非零有理数乘 $\sqrt{3d}$（由有理 $M_d$ 的原标度）。高标记上 $v\mapsto b v$ 或 $b v^p$，逆范数指数变换为乘 $N(b)$。Weil 配对给 $\det=N(b)$ 或 $-N(b)$，后一项正对应反转 $K_0$。所以对所有 $\gamma\in G_{\mathbf Q}$，
$$
        [\gamma U]=\omega(\gamma)\epsilon_{K_0}(\gamma)
                    \epsilon_{3d}(\gamma)[U]
                   =\omega(\gamma)\epsilon_d(\gamma)[U].               \tag{RA.1}
$$
$\omega$ 是模 $p$ 分圆角色，$\epsilon_d$ 指 $K/\mathbf Q$。两域在好坏局部的共同部分不影响此复合计算；任一 $\gamma$ 同时作用于原半点与挠标记。

$M/\mathbf Q$ 为 Galois 且次数素于 $p$，含 $K,\mu_p$。取 $p$ 次根给 $G_M$ 上的同态
$\phi_U(g)=\log_{\zeta_p}(g\sqrt[p]{U}/\sqrt[p]{U})$。Kummer 配对和 (RA.1) 给 $\phi_U(\gamma g\gamma^{-1})=\epsilon_d(\gamma)\phi_U(g)$。因 $H^1,H^2$ 在该有限商及系数 $\mathbf F_p(\epsilon_d)$ 上为零，它唯一限制自 $H^1(\mathbf Q,\mathbf F_p(\epsilon_d))$ 的一类，记其在 $G_K$ 的角色为 $c_U$。在 $M$ 的非 $p$ 位，去掉赋值的 $p$ 次幂后余单位，Kummer 扩张未分歧；上去 $M/K$ 的局部次数素于 $p$，故 $c_U$ 在 $K$ 的所有非 $p$ 位亦未分歧，含 $d$。

## 二　与原 $A_d[p^2]$ 的完全归一，并识别 $dp$ 导子的单位

$K$ 类数一、单位仅 $\{\pm1\}$，其唯一 $p$ 位未分歧二次。$1+p^2\mathcal O_{K_p}=(1+p\mathcal O_{K_p})^p$；故所有 $p$ 外未歧的反圆分 $\mathbf F_p$ 角色在 $G_K$ 张成恰一维。具体由模 $p^2$ 射线正合列，只见 $(1+p\mathcal O)/(1+p^2\mathcal O)\simeq k$，取反共轭部降为一维；模 $p$ 的余单位群和两全局单位的阶均素于 $p$。R1426 §4 原 $A_d[p^2]$ 的 $S_K$ 在这条线上。设 $j=\sqrt{-d}$ 按原 CM 嵌入定向，并取算术 Artin，在 $1+p(x+yj)$ 上 $S_K=-y\bmod p$。

在 R1437 §2 固定的 $p$ 位，$M_w/K_p$ 温和全分歧 $e$，$\varpi=x(V_1)$ 为原等变均匀参，$\varpi^e/p\equiv1\bmod\varpi$。$\Gamma=\overline{(\zeta_p-1)/\varpi^{p+1}}$ 满足 $\Gamma^p=-\Gamma$。写 $x_S=X(R+S)$，$n_S=\operatorname{ord}_Sg_0$。有实际特征零函数等式
$$
 \frac{g_0(R+V)g_0(R-V)}{g_0(R)^2}=
          \prod_{S\in E[2]}(1-x_S/X(V))^{n_S}.
$$
两边除子相同，零处首值一。对 $v,-v$ 配对后，$U^2$ 去掉明显 $p$ 次幂 $g_0(R)^{2\sum h_v}$，R1437 的整截断给其首可能层 $\varpi^{p+1}$ 的系数 $e\sum_S n_SD_p(x_S)=4e\rho v_R$；末等号为 R1508 (HS.3–4)。因此 $U$ 可取首可能项系数 $2e\rho v_R$ 的代表。比较 $\phi_U(\operatorname{Art}_{M_w}(1+p\alpha))$，$\alpha=x+yj$。按 R1437 §3 第二 Hilbert 变量作用第一变量，交换该节两变量的负号变为正号，得
$$
    \phi_U(\operatorname{Art}_{M_w}(1+p\alpha))
       =e^2\operatorname{Tr}_{k/\mathbf F_p}(2\rho v_R\alpha/\Gamma^p).
$$
当地范数将来自 $K_p$ 的 $1+p\alpha$ 送至其 $e$ 次幂。除以 $e$ 后，因 $v_R,\rho\in\mathbf F_p$，$\operatorname{Tr}(\alpha/\Gamma^p)=2yj/\Gamma^p$。于是
$$
      \boxed{\quad c_U=-\frac{4e j\rho v_R}{\Gamma^p}\,S_K .\quad}     \tag{RA.2}
$$
固定 $\zeta_p$ 和 $V_1$ 后这是原标量。$\rho=0$ 即使当地剩余未歧层未先计算，(RA.2) 仍由全局射线维数迫 $c_U=0$；亦即整个 $U$ 在 $M$ 中确为 $p$ 次幂。$\rho\ne0$ 则其射线的核正等于 $S_K$ 的核。尤其自然深行斜率 $J_{\rm nat}=0$ 落后者。

固定 $\zeta_d$ 使 $\sum_{a\ne0}\chi_d(a)\zeta_d^a=j$，$\chi_d$ 为模 $d$ 二次角色；这是二次 Gauss 和，平方 $-d$，换一个非平方倍的根可同步反号。自足核平方：$G\bar G=\sum_{c\ne0}\chi(c)\sum_{b\ne0}\zeta_d^{b(c-1)}=d$，且 $\bar G=-G$。定义
$$
 \mathcal C_{d,p}=\sum_{a\in\mathbf F_d^\times,\ b\in\mathbf F_p^\times}
             \chi_d(a)b^{-1}[1-\zeta_d^a\zeta_p^b],
 \qquad h_d=-\frac1d\sum_{r=1}^{d-1}r\chi_d(r)\in\mathbf Q^\times .
$$
$h_d$ 的分子与 $d(d-1)/2$ 同奇偶，因 $d=3\bmod4$ 是奇数，故只须删固定有限除数。每个括号为真全局单位，因根的阶 $dp$ 含两种素数、$\Phi_{dp}(1)=1$。Galois 变量替换给同一 $\omega\epsilon_d$；在 $M'=M(\mu_d)$ 重作上段的 $p'$ 下降，所得仍是那一维。取 $b^{-1}$ 的反对称整数代表使总和零，各固定 $a$ 的常数 $(1-\zeta_d^a)$ 遂准确消失。按 $\zeta_p-1$ 展开首项，系数为
$$
 -\sum_b b/b\sum_{a\ne0}\chi_d(a)\frac{\zeta_d^a}{1-\zeta_d^a}
 \equiv h_dj\bmod p .
$$
确因 $1/(1-Z)=-d^{-1}\sum_{r=1}^{d-1}rZ^r$ 对非平凡 $d$ 次根成立，$\sum_a\chi_d(a)=0$，而其有限 Fourier 变换为 $\chi_d(r)j$。在 $\varpi^{p+1}$ 层这是 $h_dj\Gamma$。即使 $\mu_d$ 增加未歧次数，临界迹和当地范数各增该次数，相同比较不变。于是已得到全球等式及参考自身的角色
$$
 \boxed{\quad [U]=\frac{2e\rho v_R}{h_d j\Gamma}\,\mathcal C_{d,p}
       \quad\text{于 }M'^\times/M'^{\times p},\qquad
       c_{\mathcal C}=-2d h_d S_K .\quad}                              \tag{RA.3}
$$
最后的常数用 $j^2=-d,\ \Gamma^p=-\Gamma$；亦可直接作临界迹。不用从 $U$ 反除可能为零的 $\rho$。$M'/M$ 次数素于 $p$，原类在上域的读取忠实。

## 三　同一个原分母位的有限域式

取任意 $\ell\mid Z$ 和 $M'$ 上任一 $w\mid\ell$。R1433 §2、R1336 §2 给 $\ell\nmid6dp$；在同一选位沿 R1490 (RC.4)、R1503 (FR.4) 定 $v_*\ne0,S\in E[2]$ 使 $U'=R+V_{v_*}-S$ 在形式原点，$z(U')$ 的当地 Kummer 类为 $[\pi/p]$，$\pi=\sqrt{-3}$。在 $v\ne v_*$ 时 $R+V_v$ 约为 $S+V_{v-v_*}$，在碰撞项 $g_0(U')\sim-1/z(U')$。常数 $k_S$ 因 $\sum h_v\equiv0$ 消去，$-1$ 也是 $p$ 次幂。故 (RA.3) 直接给同一位、同一 $v_*,S$ 上的
$$
 \epsilon_{0,S}\left\{\sum_{v\ne0,\ v\ne v_*}N(v)^{-1}[g_0(V_{v-v_*})]
                    +N(v_*)^{-1}[p/\pi]\right\}
       = \frac{2e\rho v_R}{h_d j\Gamma}
              \sum_{a,b\ne0}\chi_d(a)b^{-1}[1-\zeta_d^a\zeta_p^b].   \tag{RA.4}
$$
括号均可在 $\kappa_w^\times/\kappa_w^{\times p}$ 读取；原赋值已是 $p$ 倍且给出的代表是明确单位。若以 $x\mapsto x^{(|\kappa_w|-1)/p}$ 及同 $\zeta_p$ 记剩余符号，左端值按 (RA.2) 是 $-4e j\rho v_R f(w/\mathfrak l)S_K(\mathfrak l)/\Gamma^p$，$\mathfrak l=w|_K$。若 $\ell$ 在 $K$ 惰，则 $S_K(\mathfrak l)=0$，因为此主理想由有理 $\ell$ 生成。若它分裂，选 $\mathfrak l=(\alpha)$ 的相同 CM 方位，R1426 (1426.7) 读
$$
 S_K(\mathfrak l)=\frac{\alpha^{p^2-1}-\bar\alpha^{p^2-1}}
                         {2j(p^2-1)p}\bmod p.
$$
分歧为一，剩余次数 $f(w/\mathfrak l)$ 仍须保留，与 $p$ 互素。于是可在 R1426 (1426.9) 的同一个 $S_\mathfrak Q$ 项使用本式，再按该射影域的剩余次数运输。对 (1426.1) 的真邻素数，$A_d$ 的 Frobenius 若模 $p^2$ 标量，$S_K(\mathfrak q)=0$，所以这里的 $U$ 亦在每个上位当地为 $p$ 次幂；此结论来自全域角色，无需假该邻素数也除 $Z$。这些等式没有给出标量邻素数在原邻分母中的反向质量上界。全文未执行数学程序。


## 四　Weil 首项与两个原标记的同一尺度

本节接 (RA.3)，保留 R1437 的切向一均匀参和 R1454 §4 的正定向
$\delta=\log_{\zeta_p}e_p(V_1,[\zeta_3]V_1)$。令 $C=\partial^{p-1}X=-2\binom{(p-1)/2}{(p-5)/6}$，$\pi=1+2\zeta_3=\zeta_3-\zeta_3^2$。则
$$
                      \delta\Gamma=-\pi C .                             \tag{RA.5}
$$

先固定符号。这一正向配对在 $\mathbf C/\Lambda$ 上为
$\exp(\eta_{pP}Q-\eta_{pQ}P)$，见 R1454 §4 的原 Miller 函数。对 $L_Q=\mathcal O([Q]-[O])$，设 $g_Q$ 的除子为 $[p]^*([Q]-[O])$。可取
$g_Q(z)=e^{\eta_{pQ}z}\sigma(pz-Q)/\sigma(pz)$；准周期给其周期性，且 $g_Q(z+P)/g_Q(z)=e_p(P,Q)^{-1}$。所以原配对是 $[p]^*L_Q$ 的处处非零截面（在有理 frame 中为 $g_Q^{-1}$）沿 $P$ 平移所得的倍数。这一定义为刚化线丛的有限平坦下降，随基变换，见 [J. S. Milne，Abelian Varieties，2022-01-02 修订版，§11 Theorem 11.1 与定理前的 Poincaré 拉回式](https://www.jmilne.org/math/xnotes/AVs.pdf#page=18)。刚化截面乘任一底单位不会改其平移倍数。也可在良椭圆概形的 $E[p]^2$ 上先用此下降定义；其泛纤维经上述 sigma 式定向，有限平坦性使泛纤维稠密，故符号在特纤维保留。

在特殊纤维记 $F:E\to E^{(p)}$ 为相对 Frobenius，$\mathsf V$ 为 Verschiebung。若第一变量 $P\in\ker F$，则 $[p]=\mathsf V F$ 和 $\mathsf V^*L_Q$ 的刚化类 $L_{FQ}$ 表明上述倍数就是 $F^*L_{FQ}$ 的截面沿 $P$ 平移的倍数。不同的具体换 frame 来自 $F$ 的拉回，在 $\ker F$ 的平移下相消。这里 $E$ 定义在 $\mathbf F_p$，取 $t=-X/Y$ 及其同一 Frobenius 参数。先在 $E^{(p)}$ 取 $t(Q_s)=s,\ s^2=0$。因超奇异，$\mathsf V$ 的微分为零，此双数点确在 $\ker\mathsf V$。在 $E^{(p)}-\{O\}$ 取 $L_{Q_s}$ 的有理 frame $1$；在 $O$ 完成盘的 frame 可取 $t/(t-s)=1+s/t$。经 $F$ 拉回，后者成为 $1+s/t^p$，$s$ 为底参数不取 $p$ 次幂。以 $W=\partial^{p-2}X$，R1496 §2 给 $W=t^{-p}+O(t)$、$\partial W=C$：从 $u=X^{-1/2}$ 换至 $t=u/\sqrt{1+u^6}$，$u^{-p}$ 与 $t^{-p}$ 的差仍正则。在原点外用截面 $1+sW$，原点盘它相对上述 frame 为 $1+s(W-t^{-p})$，故在全曲线上给处处非零截面。让第一变量沿 $\ker F$ 走一阶 $t(P)=x,\ x^2=0$，其 deck 倍数就是 $1+sCx$，因为不变切向对应 $\partial$。

现在在 R1437 的切向一等变参数 $x,y$ 写 $e_p-1$ 于特纤维的 $k[x,y]/(x^{p^2},y^{p^2})$。若其最低非零总次数为 $D$，有限平坦 Weil 双线性和真 $[a]$ 的共轭范数给
$e_p([a]P,[a]Q)=e_p(P,Q)^{a^{p+1}}$（剩余指数取整数代表），所以 $D\equiv p+1\bmod p^2-1$。这里 $a$ 遍历 $k^\times$，为原 Eisenstein 复乘模 $p$ 的全部标量，且各变量采用同一等变参数。轴上为一。将第一变量限制至 $x^2=0$，在第二变量用 $t(FQ)=t(Q)^p=y^p+\text{更高次}$，上段双数计算给 $xy^p$ 的系数 $C$；故最低次数确为 $p+1$。此齐次项由真双线性在加法切向群上给双加性多项式（次数小于 $p^2$，不受 $p^2$ 截断），在各变量的次数只能为 $1$ 或 $p$。交替性遂给整项 $C(xy^p-x^py)$。在有限自由的两变量 Weierstrass 基中取整代表，再代原挠点；模 $p$ 消失的较低项至少有均匀参阶 $p^2-1>p+1$。而 $x(V_1)=\varpi,\ x([\zeta_3]V_1)=[\bar\zeta_3]\varpi$，故 $\zeta_p^\delta$ 的首项即 $1+C(\zeta_3^p-\zeta_3)\varpi^{p+1}$，给 (RA.5)。

最后随 $j=\sqrt{-d}$、$\pi$ 与实际复嵌入固定有理常数 $\kappa_d=(r_1r_2)/(j\pi)\in\mathbf Q^\times$；其有理性来自 $r_1r_2=Y(P)/t$ 及原 $M_d$ 标度，不独立任选单位平方根。于是 (RA.3) 的全球系数可写成
$$
            \frac{2e\rho v_R}{h_dj\Gamma}
                      =-\frac{4e\delta\kappa_d}{h_d C}\,\rho .
$$
这与 R1454、R1448 真 Tate/Weil 标记共用同一个 $\delta$，保 $\rho=0$。它不提供原处 $C_{d,p}$ 必不局部分裂的结论。

**root 核验。** 回读 R1437 §2–3、R1454 §4 及 R1426 §4 的完整原式：有限乘积的整截断、第二 Hilbert 变量作用第一变量的交换号、从 $M_w$ 返回 $K_p$ 时的范数因子 $e$ 已逐项对齐。非 $p$ 分歧不能在素于 $p$ 的基扩张中消失；类数一的反共轭射线维数既给比例，也保 $\rho=0$ 时全球类为零的结论。圆分和首层为 $h_dj\Gamma$，两反共轭量的乘积使比例确在 $\mathbf F_p$。Milne §11 定理前的 Poincaré 拉回式与 Theorem 11.1 已亲读；局部 $t/(t-s)$ frame、$g_Q^{-1}$ 的 deck 倍数、$xy^p-x^py$ 首项与原正向 sigma 定义一致，得 $\delta\Gamma=-\pi C$。原全部分母位仍保剩余次数、同 $v_*,S$ 和 $p/\pi$，未由非零全球类推任一指定处不分裂。全文纸证，未执行数学程序。
