# R1698　原射线楔积的精确本位导子、五平滑判别式和两条 Hurwitz 对数坐标

2026-12-01，Astra-serre-24b8836b-20261126，o1_theta_resume。全程纸证。沿 R1689/92 的同一好素、正 CM 嵌入和真正的两端，保固定权四 Weston 有限例外。写 $K=\mathbf Q(\sqrt{-3})$，$k=\mathbf F_{p^2}$，扩系数剩余域为 $\kappa\supset k$，$O=W/p^2$，$p\equiv11\bmod12,\ p>37$。置
$$a=(p+1)/3,\quad \nu=3(p-1),\quad e=p^2-1=a\nu,\quad m=(p-1)/2.$$
$\lambda=\psi/\psi^c\bmod p^2$ 为原整射线角色，$\bar\lambda$ 与固定权四 $\lambda_0=\psi_0/\psi_0^c$ 的剩余相同。$F=K^{\ker\lambda},F_1=K^{\ker\bar\lambda}$。以下 $\bar c$ 是 R1692.(1–2) 的原剩余切向，$\mathcal A_\lambda,L_\circ$ 均保 R1692.(4–5) 的整规范。本文定出 $\bar c$ 在 $F_{1,v}$ 的导子指数 $a$，并把原核中的整全局单位线算为固定曲线 $y^2=x^3+1$ 的两个 Laurent 系数。最后给原 R1692.(7) 的有号楔积，不预设它在所给共同根非零。

## 1. 同一 tame 域、两个对数分量与晶体线

$K$ 类数一，$\lambda_0((\alpha))=(\alpha/\alpha^c)^3$，单位六次根在该值消去。$D_1=K((p))$ 的射线群是 $k^\times/\mu_6$，$\bar\lambda$ 在其中的核为实际有理标量 $\mathbf F_p^\times/\{\pm1\}$：它们在核内，像阶为 $e/\gcd(e,3(p-1))=a$，给出等量。对有理标量 $x\in\mathbf F_p^\times$，$\bar\omega(x)=x^2$，其核为 $\{\pm1\}$，所以 $D_1=K(\bar\lambda,\bar\omega)$，$[D_1:F_1]=m$。$F_1$ 是导子 $p$ 的环类域，唯一 $p$ 位在 $K_v$ 上全 tame 分歧 $a$ 次。局部的均匀元及其相位在下节固定。

$\sigma_0:k\hookrightarrow\kappa$ 取 $\lambda_0$ 分子使用的 CM 嵌入，$\sigma_1^p=\sigma_0$。用 Calegari–Emerton–Gee–Mavrides（CEGM）§2 的局部几何 Artin，$p$ 送几何 Frobenius。原全局算术理想字符和主元乘积公式给出该局部约定下单位 $x$ 的值 $(x/x^c)^3$，且 $p$ 值 $1$。因此 $\bar\lambda=\omega_0^3\omega_1^{-3}$，没有未歧扭。此处只作 CEGM 的轴判定，R1692.(5) 的算术主理想号 $L_\ell=-B_s[z_\ell]_v$ 全程保留。

CEGM 使用 $\pi^e=-p$、$\omega_f(g)=g(\pi)/\pi$。$r_0=r_1=3,J=\{0\}$，即把 $\lambda_0$ 的两个 CM 特征一同扭到权 $\{0,3\}$，比例仍是 $\lambda_0$。依 CEGM §§3.3–3.4，$\bar\lambda=\omega_0^{n_0}=\omega_1^{n_1}$，其中 $n_0=e-\nu=(p-3)p+2,\ n_1=\nu=2p+(p-3)$。两位均非 $p-1,p$，所以 $\mu(J)=J$，$(n'_0,\sigma'_0)=(\nu,\sigma_1)$，$(n'_1,\sigma'_1)=(e-\nu,\sigma_0)$。$k\otimes_{\mathbf F_p}\kappa$ 中以 $\varepsilon_i$ 记对应 $\sigma_i$ 的标准幂等元。Th.3.5.3 的晶体提升线由单位 $u_1$ 的零化子给出。此线确为 R1692 的 $H^1_f(W(\lambda_0))$ 的约化：固定原比值的晶体扩张经共同晶体扭后正是此允许提升型；该固定饱和有限格约化维一（R1692 §1），CEGM 给出的允许线也维一。由包含及维数相等得到等号。此步不以当前高权 $\lambda$ 自身替换固定晶体比值。[CEGM，§2、§§3.3–3.5，特别是 Th.3.5.3](https://arxiv.org/pdf/1608.06059)

下节取 $t^a=p$ 并固定实际 $\mu_a$ 作用。选 Teich 根 $\delta\in W(k)^\times$ 使 $\delta^a=-1$（$2a\mid e$），可选 CEGM 的 $\pi$ 使 $\pi^\nu=\delta t$。于是 $\pi^{n'_0}=\delta t,\ \pi^{n'_1}=\delta^{a-1}t^{a-1}$。$K_v(\pi^\nu)=F_{1,v}$；CEGM 的整基单位在该域，扩到 $K_v(\pi)$ 的限制或范数只在该两向量上产生共同的素于 $p$ 次数。若写 Artin–Hasse $E(x)$，则 $\log E([z](\delta t)^h)$ 模 $t^{a+1}$ 只有首项，$h=1,a-1$。确实第 $s\ge1$ 个额外项深度至少 $p^s-as\ge p-a\ge a+1$。在 $\varepsilon_i$ 行中上述 $\delta$ 分别给 $\sigma_1(\bar\delta)$、$\sigma_0(\bar\delta)^{a-1}$，皆为单位；下面所有坐标在实际 $t$ 而非 $\delta t$ 中。

$e_\lambda$ 表示取相应 tame 角色；模 $p$ 后在 $\varepsilon_0$ 分量 $\bar\lambda=\omega_0^{-\nu}$，在 $\varepsilon_1$ 分量 $\omega_1^\nu$。在 $\mathfrak p/p\mathfrak p=\bigoplus_{h=1}^a k\,t^h$ 中精确保留
$$ U_s=\varepsilon_1 t,\qquad U_d=\varepsilon_0 t^{a-1}.                 \tag{1} $$
$\bar c|_{F_{1,v}}(U_d)\ne0$ 由 R1692 的原非晶体性和上述零化子得到，$U^a$ 的全部 $\bar\lambda$ 分量为零，而 $U^{a+1}=(U^1)^p$，因为 $a<p-1$ 且对数在全主单位给同构。因此在 $F_{1,v}$ 上原加性字符的最小消失单位层恰为 $a$。R1692.(9) 的全局单位线是 $\bar c$ 的核，它在浅坐标的投影非零。

## 2. 同一原 $p$ 点的严格整 Lubin–Tate 坐标

取 $E_\circ:y^2=x^3+1$，$\omega=dx/(2y)$，$T=-x/y$，于 $\mathbf C$ 取与 $\omega$ 对应的完整 CM 格 $L$（$x=\wp_L$）。用固定复和 $p$ 进嵌入取 Robert 射线值所用原始 $P\in E_\circ[p]$。所有选择必须同步到局部单位的代表以及 $L_\circ$。$p\equiv2\bmod3$ 给 $a_p=0$（$\mathbf F_p$ 上立方置换，二次特征和零）。Frobenius 方程给特殊纤维 $\mathrm{Fr}_p^2=[-p]$，故 $f_E(T)=[-p]_{\widehat E}(T)$ 有首系 $-p$ 且模 $p$ 为字面 $T^{p^2}$。$E_\circ$ 在 $p$ 好且超奇，$P$ 就在形式群内。取同一 $K_v$ 均匀元 $-p$ 的标准级数 $f(z)=-pz+z^{p^2}$。Lubin–Tate Lemma 1、Theorem 1 给
$$\phi=[1]_{f_E,f}\in z+z^2W(k)[[z]],\qquad
 f_E\circ\phi=\phi\circ f,                                          \tag{2}$$
逆也整，并为两个原形式群的严格同构。这里 $\widehat E$ 的群律由同一 $f_E$ 的加性唯一性锁定。规范 $\omega$ 在 $T$ 的首系为一。若 $U=\phi^{-1}(T(P))$，则 $U\ne0$、$U^e=p$。每个 Teich $c\in\mu_e$ 的 $f$-模作用为 $cz$，因该线性式满足同一交换式及微分。$\phi(cU)$ 因而是原 $[c]P$ 的 $T$ 坐标。$t=U^\nu$ 是 $F_{1,v}$ 的上述均匀元：实际 $\mu_6\mathbf F_p^\times$ 的阶为 $\nu$，固定子域的次数为 $a$。尽管 $U$ 和 $\pi$ 的整个 $e$ 次标记未必相同，$\pi^\nu=\delta t$ 已在 (1) 的两个轴逐项处理。[Lubin–Tate，Lemma 1，Th.1–2，印 pp.381–384](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/lubin-tate.pdf#page=3)

令 $L_f(z)$ 为 $F_f$ 的归一形式对数。$L_f(f(z))=-pL_f(z)$ 在特征零按次比较，$2\le i<p^2$ 给 $((-p)^i+p)[z^i]L_f=0$，故 $L_f=z+O(z^{p^2})$。若 $\exp_E$ 表示用 $\omega$ 积分、以 $T$ 为输出的形式反函数，则 $\phi=\exp_E\circ L_f$，故
$$\phi(z)\equiv\exp_E(z)\pmod {z^{p^2}}\quad\text{在 }K_v[[z]].      \tag{3}$$
(2) 证明这些相等的有限系数字面整，甚至不需先约化。(3) 是截断恒等：评价 $P$ 时始终只用整 $\phi$，长尾由下一节的整轨道乘积控制。令 $x(T)\in T^{-2}W(k)[[T]]$ 为原坐标，则 $z^2x(\phi(z))$ 与 $z^2\wp_L(z)$ 的系数在次数 $< e$ 相同；把 $T^{-2}$ 的相对误差计入，精度恰为 $z^e$。对下文规范的 $z^{24}\Psi_5(x(\phi(z)))$ 同样为 $z^e$。这同时锁所有需要的 $\wp$ 系数可整约化。

## 3. 固定辅理想 $(5)$，原归一商判别式

$e_\lambda(\mathcal O^\times_{F_1}\otimes W)$ 中取
$$ v_\lambda=e_\lambda N_{D_1/F_1}\psi(P;L,\tfrac15L)              \tag{4}$$
（乘法群的投影按张量写）。唯一可能的 $p$-赋值在非平凡角色中被杀。Viguié §3.(3.1) 对任一允许辅理想 $\mathfrak a$ 在 $D_1$ 给 $\psi_{\mathfrak a}^{12p}=\varphi_{(p)}(1)^{N\mathfrak a-\sigma_{\mathfrak a}}$。R1692 §4 已付至少一真实平滑 $\mathfrak a_*$ 的范数投影 $v_*$ 本原。$(5)$ 是有理标量，在 $F_1$ 平凡。两式交叉并在特征零无挠投影中消去共同 $12p$ 得 $24v_*=(N\mathfrak a_*-\lambda(\sigma_{\mathfrak a_*}))v_\lambda$，该处 $\lambda$ 仅指 tame 提升。左边本原，右边的标量整，所以 (4) 本原。无须在剩余射线格除 $p$。[Viguié，§3，(3.1)](https://www.numdam.org/item/10.5802/jtnb.808.pdf#page=8)

具体五分函数为
$$\Psi_5(x)=32(x^3+1)^2(x^6+20x^3-8)-27x^3(x^3+4)^3.$$
由 $\Psi_5=\Psi_4\Psi_2^3-\Psi_3^3$ 可逐项核，最高项 $5x^{12}$。它正是 $5\prod_{T'\in(E_\circ[5]-0)/\pm}(x-x(T'))$。Robert (1) 给 $\psi(z;L,L/5)=5\delta_L/\Psi_5(\wp_L(z))$，$\delta_L^{12}=\Delta(L)^{25}/\Delta(L/5)=5^{-12}\Delta(L)^{24}$。故 $5\delta_L$ 的全局基常数与根单位在投影对数中消去，而 $\Psi_5$ 的倒数号保留。[Oukhaba–Viguié，§3，(1)–(5)](https://arxiv.org/pdf/1311.3565#page=3)

更精确，$C=\mathbf F_pP,\ L_C=L+\mathbf ZP$，保持标准化商同源 $h:E_\circ\to E_\circ/C$ 及 $h^*\omega'=\omega$。原 $j/\pm$ 各出现一次（Robert (3),(5) 对整数理想将点乘 $j$，对全组取逆也不改乘积）。$L_C$ 未必是 $\mathcal O_K$ 格，以下直接证明所需的格恒等式。齐次性允许同时缩放使 $L=\mathbf Z+\tau\mathbf Z,\ C=\langle1/p\rangle$；可用整定向换基实现任一原 $p$ 线。置 $q=e^{2\pi i\tau}$，用首系一的奇函数
$$ S(z)=\frac{\sin(\pi z)}{\pi}\prod_{n\ge1}
 \frac{(1-q^ne^{2\pi iz})(1-q^ne^{-2\pi iz})}{(1-q^n)^2}.$$
$-(\log S)''-\wp_L$ 是无极椭圆函数（由乘积的两个准周期直接微分），故为常数。零阶/奇性定出 $\sigma_L=e^{c z^2}S$，从而 $\Psi_5(\wp_L(z))=S(5z)/S(z)^{25}$，见 §4 的除子证明。$5$ 置换非零 $j\bmod p$，$S(z+1)=-S(z)$，所以 $\prod_{j=1}^{p-1}\Psi_5(\wp(j/p))=\pm(\prod_j S(j/p))^{-24}$。正弦全积给 $p/2^{p-1}$，每个 $q^n$ 的全积给 $(1-q^{pn})^2/(1-q^n)^{2p}$。故
$$ \biggl(\prod_{j=1}^{p-1}S(j/p)\biggr)^{12}
  =\frac{p^{12}\Delta(p\tau)}{(2\pi)^{12(p-1)}\Delta(\tau)^p}
  =\frac{\Delta(L_C)}{\Delta(L)^p},$$
其中 $\Delta(\tau)=q\prod(1-q^n)^{24}$，$\Delta(L_C)=p^{12}(2\pi)^{12}\Delta(p\tau)$ 对应原商的 $dz$。代 $ (5\delta_L)^{12}=\Delta(L)^{24}$，完整 $j\ne0$ 组等于取 $j/\pm$ 的平方，得到
$$
 (N_{D_1/F_1}\psi(P;L,L/5))^{24}
   =\left(\frac{\Delta(L_C)}{\Delta(L)}\right)^{24},\qquad
 \log v_\lambda=e_\lambda\log
    \frac{\Delta(E_\circ/C,\omega')}{\Delta(E_\circ,\omega)} .        \tag{5}
$$
$\log$ 可先作非平凡投影再取全单位对数，或对原数取 $\log p=0$ 的延拓。换另一相位的 $P$ 须同步换 (1) 的 $t$ 及所有测试。

## 4. 两个固定 Hurwitz 系数给全局单位线的斜率

置
$$R(z)=z^{24}\Psi_5(x(\phi(z)))/5\in1+zW(k)[[z]],\qquad
 \Sigma(t)=\prod_{c\in\mu_{p-1}/\{\pm1\}} R(cU).$$
这里先以不定元 $z$ 取乘积。$R$ 为偶级数，且 $\mu_6$ 保持它：原 $[\zeta]$ 给 $x\mapsto\zeta^{-2}x$，$\Psi_5$ 为 $x^3$ 多项式。因整个乘积还在 $\mu_{p-1}$ 下不变，它为 $1+tW(k)[[t]]$ 的评价，$t=z^\nu$。$N\Psi_5$ 的去规范幂为 $U^{-24m}=t^{-4}$，仅差 Teich 与基常数；该幂的对数在非平凡 tame 投影消去。因此
$$\log v_\lambda=-e_\lambda\log\Sigma(t)\pmod {t^{a+1}}.            \tag{6}$$
所有 $R(cU)$ 的深度可以低于单个指数函数的收敛界。这里先取整乘积，再在 $F_{1,v}$ 用 R1692.(10) 的 $\log$。次数超过 $a$ 的整乘积系数不会影响模 $t^{a+1}$，而 $\log(1+x)$ 本身的第 $l$ 项若有 $p^s\mid l$，$s\ge1$，则深度至少 $p^s-as\ge a+1$。这控制评价的全部高项，未将 $\exp_E(U)$ 当作收敛值。

取 $h=1$ 或 $a-1$，$j=\nu h<e$。在特征零正式展开，
$[t^h]\log\Sigma=m[z^j]\log R$，因为每个 $c^j=1$。该式在 $h\le a$ 处左端整，可先用特征零正式恒等再约化。由 (3) 只需 $\wp_L$ 的对应前段。标准 $\sigma_L$ 函数以 $\sigma_L(z)=z+\cdots$ 归一，$\Psi_5(\wp_L(z))=\sigma_L(5z)/\sigma_L(z)^{25}$：两边相同除子，准周期因子相消，首部均 $5z^{-24}$。由 $-(\log(\sigma_L/z))''=\wp_L-z^{-2}$ 得
$$
 -[t^h]\log\Sigma =
 m\,\frac{5^j-25}{j(j-1)}[z^{j-2}]\wp_L(z).
                                                                    \tag{7}
$$
浅 $j=\nu\equiv-3\bmod p$，深 $j=e-\nu\equiv2\bmod p$，均有 $5^j\equiv1$；$m(5^j-25)\equiv12$。令
$$G_s=[z^{3p-5}]\wp_L(z),\qquad G_d=[z^{p^2-3p}]\wp_L(z).$$
这些系数属于 $\mathbf Q\cap\mathbf Z_p$，有理性来自固定 $E_\circ,\omega$ 的有理形式群，整性见 (2–3)。因此 (7) 投影的外剩余系数无需额外 $\sigma$。在 (1) 的有序基中精确得到
$$\boxed{\ \log v_\lambda=\bar G_s U_s+6\bar G_d U_d,\qquad
                   \bar G_s\ne0.\ }                                \tag{8}$$
最后的不消失来自 §1 的真实 $\bar c(U_d)\ne0$、(4) 的本原性与 R1692.(9) 的局部本原像。深系数 $\bar G_d$ 保留可能为零的分支。若用 CEGM 的 $\pi$ 基，分别要除 (1) 后给的两个 Teich 相位；(8) 特指 (2) 的实际物理坐标。

可不用 $\sigma_L$ 重建 $G_s,G_d$ 本身：取 $v=x^{-1/2}=z+\cdots$，则 $z(v)=\int_0^v(1+s^6)^{-1/2}\,ds$，$\wp_L(z(v))=v^{-2}$。首系的符号由 $y\sim-z^{-3}$ 固定。换元正式留数给
$$ [z^{j-2}]\wp_L(z)=[v^j](1+v^6)^{-1/2}\bigl(v/z(v)\bigr)^{j-1}. \tag{9}$$
此式先按有理数算，再用已证整性约化；没有除 $j-2$，故覆盖深端的 $p\mid(j-2)$。

## 5. 原指定有号行

在 R1687.(24) 的深且可分两端支用同一实际有理共同根及原规范 $a_1(F_K)=1$、$L_\circ=L_{\ell_0}$ 和 $a_{\ell_0}(\Theta_2)=1$。取任意 $x_1,x_2\in\kappa$，将 R1692.(7) 的整向量 $\mathfrak L(x_1,x_2)$ 代入 R1692.(9)，连同两 $G_\star$、原 companion、共同坐标、全部端点和 GH 周期。等价地将 R1693 的完整 $\mathcal J_\pm$ 合计，取
$$
 \widehat K_\diamond(\widehat x_1\mathcal J_+ L_\circ+
        \widehat x_2\mathcal J_- L_\circ)
 -p\,\widehat{x_1G_{\star,+}+x_2G_{\star,-}}\,L_\circ .              \tag{10}
$$
这里 $\mathcal J_\pm$ 是 R1693 的完整整 CM 常数项，$\mathcal J_\pm=C_{\star,\pm}+pD_{\star,\pm}\pmod {p^2}$，含原 $12d_T^K$。只在共同根对完整和除 $p$，才得到 $C_{\star,\pm}/p+D_{\star,\pm}$；不能预先逐项除 $p$。两式均在 $p\mathcal A_\lambda$ 且有同一 $/p$ 模 $p$，因 R1692.(8) 和 R1693.(19) 给同一实际两行。原可整除性依靠整 whole 输入和共同根；一般支须先作 R1674 的实际线性合计。

解 $p[u]=\mathfrak L$ 后，取 $u'=N_{F/F_1}u\bmod p$ 在 (1) 中的对数坐标 $(u_s,u_d)$。以 $(u_{\circ,s},u_{\circ,d})$ 记 $L_\circ\bmod p$ 的同样读数。先按 R1692 §4 在真实野层的单位呈示解，再下范数，无 $1/[F:F_1]$。由 (8) 和 R1692.(11) 有
$$
 -(x_1N_++x_2N_-)=
 \frac{u_d-6\bar G_d u_s/\bar G_s}
      {u_{\circ,d}-6\bar G_d u_{\circ,s}/\bar G_s}.                 \tag{11}
$$
分母为单位，因为 $L_\circ$ 生成原商；任取局部代表所加的全局单位依 (8) 精确消去。取 $(-D_-,D_+)$ 即为原负楔积；两导数同时为零时分取两基向量。若至少一导数非零且楔积为零，仍须原同一 $\mathbf F_p$ 数字成立。本文支付给定导子的非晶体方向和被除全局线的两个坐标；指定 (10) 的本位读数是否满足 $u_d=6\bar G_d u_s/\bar G_s$ 尚未决定。$t_{\rm depth}=l,l+1$、$l=1$ 或 $v_p(c_h)=1$ 等旧支均保 R1674 的整组合，不能据本位轴独立而分别抽取两个 whole 端。

## 独立审校记录

O2独核§§1–4；global全文及CEGM、Lubin–Tate、Viguié/Robert原来源独核。root全文终审，亲读Lubin–Tate Lemma 1/Th.1–2（印381–384）、CEGM所用本位角色与允许线、Viguié§3.(3.1)及Oukhaba–Viguié§3定义。根审核全乘积的24次、实际half-norm、积分坐标精度及先范数后log的尾项，改明有理标量的平方和预除p的完整CM项。本文没有调用非CM格上的理想范数公式，也未把指数形式级数在原p点直接求值。无数学程序。
