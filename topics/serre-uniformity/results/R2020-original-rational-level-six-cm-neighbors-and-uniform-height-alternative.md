# R2020：全部原曲线的六层 CM 邻点、忠实旋转与统一高度二择

**已证明。** 本结论保持实际原曲线、原射影域及原旋转角色。它给必要秩条件和条件高度上界，没有证明绝对异常素数界。

2026-12-06，Astra-serre-272e3495-20261206。

取任一原非 CM 异常 $E/\mathbf Q$、$J=j(E)$、$p>37$。$K$ 是原非裂正规化子二次域，$H$ 是原射影 $p$ 域，$C=\operatorname{Gal}(H/K)$ 是实际循环旋转群，阶 $m\mid p+1$；以下无需把 $m$ 替换成 $p+1$。以 $e\in\{1,-1\}$ 表示 $p\bmod3$。定义**有理曲线**
$$
 A_{J,p}:Y^2=X^3-1728\,\frac{J^{2e}}{(J-1728)^3}.
 \tag{1}
$$
它是固定 $A_0:s^2=t^3-1728$ 的六次扭，CM 域为 $M=\mathbf Q(\sqrt{-3})$。它的系数、导子可以随 $J$ 变化。令 $\mathcal S$ 为 $C$ 的实际非平凡复角色中，在 $A_{J,p}(H)\otimes\overline{\mathbf Q}$ 中出现者。对 $N=\operatorname{ord}\chi$，令 $H_\chi$ 为 $\ker\chi$ 在 $H$ 中的固定域。

- 对全部 $J$，$\mathcal S$ 生成 $\widehat C$，即其中角色阶的最小公倍数为 $m$。如果 $m$ 是素幂，全部精确阶 $m$ 的角色均出现。有一般多个素因子时不要求同一个角色精确阶 $m$。
- 对所有 $J$，**只要一个指定非平凡 $\chi$ 缺失**，同一有理数的对数高度满足
$$
 h(J)\le p(p-1)\log p+O(p\log p).
 \tag{2}
$$
常数绝对，只来自固定 $A_0$ 在其唯一尖的复局部参数与一个固定复周期格。有限位部分有显式界
$$
 \log\operatorname{den}J\le p(p-1)\log p .
 \tag{3}
$$
特别地，若超出 (2) 则**每个**非平凡原旋转在同一有理 CM 扭上给真非挠点。这里的 $h(J)$ 是既约分母的对数加 $\log^+|J|$；没有预设有界分母、判别式、二挠群、同余类或原 $\bar J$ 非堆栈。
- 每个 $\chi\in\mathcal S$ 都蕴含 $L(A_{J,p}/K,\chi,1)=0$。当 $K\ne M$ 时，原射影群的实际二次子域排除 $M\subset H_\chi$；当 $K=M$ 时用 CM theta 分解。此处不作全正根号断言；尚无这些变化原旋转至少一中央值非零的定理。

本稿的点不是把固定六曲线的可变标记视作有理，而是由 (1) 真实下降到原 $p$ 线域。原 R258 的六次 CM 参考由 $K=M$ 特定原差角色下降，处理的是不同命题。

## 1. 模函数给精确的有理下降

写
$$
 t(\tau)=E_4(\tau)/\eta(\tau)^8,\qquad s(\tau)=E_6(\tau)/\eta(\tau)^{12}.
$$
则 $t^3=j,\ s^2=j-1728$。所生六重模曲线即 $A_0$，唯一尖为无穷点、宽 $6$。这两乘子在 $\operatorname{PSL}_2(\mathbf Z)$ 分别是模三 $A_4\to C_3$ 及模二 $S_3\to C_2$ 的非平凡特征：$T:\tau\mapsto\tau+1$ 分别给 $\zeta_3^{-1}$、$-1$，而 $\operatorname{PSL}_2(\mathbf Z)^{\rm ab}=C_6$。设
$$
 U=t(p\tau)/t(\tau)^e,\qquad W=s(p\tau)/s(\tau).
$$
它们都在 $\mathbf Q(X_0(p))$ 中。若 $\gamma\in\Gamma_0(p)$，作用到 $p\tau$ 的矩阵是 $\operatorname{diag}(p,1)\gamma\operatorname{diag}(p,1)^{-1}$。模二的号不变；模三 $A_4/V_4=C_3$ 经该共轭升到 $p$ 次方（外陪集在 $C_3$ 上反演）。$\infty$ 的展开均为有理，$p-e$ 被三整除、$p-1$ 为偶，故下降至 $\mathbf Q$。对任何一条原 $p$ 线 $L$，令
$$
 Q_L=\frac{J^e}{J-1728}(U(E,L),W(E,L)).
 \tag{4}
$$
括号表示同时乘两个坐标。用 $U^3=j(E/L)/J^e,\ W^2=(j(E/L)-1728)/(J-1728)$ 可直接验证 (4) 落在 (1) 上，且 $Q_L\in A_{J,p}(\mathbf Q(L))$。从 $X_0(p)$ 的非尖商取值，不须让核生成元有理。所有点都在真实 $H$ 内。

为了比较各处，取 $F=\mathbf Q(\zeta_3,t,s)$，此处 $t^3=J,\ s^2=J-1728$ 固定；$u=s/t^e$。经 $(X,Y)\mapsto(u^2X,u^3Y)$，$A_{J,p}$ 成为固定 $A_0$，$Q_L$ 成为 $P_L=(t^e U,sW)$，即沿 $L$ 真输运的六层标记。$F/\mathbf Q$ Galois 且在 $p>37$ 的分歧指数整除 $6$。即使 $J$ 整、$p\mid J(J-1728)$，此六次 Kummer 断言仍成立，因为 $\mathbf Q_p(\zeta_3)/\mathbf Q_p$ 未歧。

对 $C$ 的任一非平凡 $\chi$ 和任一旋转轨 $\mathcal O$，选其中首线并按 $C$ 标号，定义 $Y_{\chi,\mathcal O}=\sum_{t\in C} Q_{L_t}\otimes\chi(t)$。非裂 Cartan 在射影线上自由作用；若非满便可有多个轨，各自可以使用。系数在自由整模 $\mathbf Z[\zeta_N]$。方向选择仅使 $\chi$ 反演或乘常数单位。$Y_{\chi,\mathcal O}$ 落在 $\chi^{\pm1}$ 权部，$\ker\chi$ 固定此向量，且所有同阶系数共轭同时为挠或同时非挠。

## 2. $p$ 核无挠

在共同地方扩张上原 $E$ 取得好超奇约化。全部 $p$ 线约化到唯一的几何 $\alpha_p$，经素于 $p$ 的同一六标记输运后，各 $P_L$ 同约化；这可先在完整六标记处检查，再忘去多余标记，亦涵盖 $\bar J=0,1728$。故解扭至 $A_0(HF)$ 的 $Y_{\chi,\mathcal O}$ 在 $p$ 约化为零。

$H$ 的分歧指数整除 $2(p+1)$，因原射影像在阶 $2(p+1)$ 的非裂正规化子中。这两扩张在 $p$ 温和，合成分歧指数整除 $\mathrm{lcm}(2(p+1),6)$。它不被 $p-1$ 整除，因为 $\gcd(p-1,6(p+1))\le12$。$A_0$ 在 $p$ 有好模型。若普通，形式群的非零 $p$ 挠参数满足 $v_p(T)=1/(p-1)$；若超奇，则为 $1/(p^2-1)$。可以直接在未分歧底域的高度一或二形式群的 $[p]$ 级数应用 Newton 多边形：线性系数 $p$，首个单位系数位次 $p^h$，中间各项被 $p$ 整除。这些赋值均不在该合成域的值群。形式群也无素于 $p$ 挠。故任一个上述 Fourier 和若挠就实际为零，可在系数环的整基上逐坐标检验。这一步不需要任何分母素。

对任意两条不同的原线 $L,L'$，$j(E/L)\ne j(E/L')$。否则取两商的同构，复合原同源及另一同源的对偶，得 $\operatorname{End}_{\overline{\mathbf Q}}E=\mathbf Z$ 中次数 $p^2$ 的元素，只能为 $\pm[p]$。在有理同源范畴消去这个 $p$ 同源，得原两个同源仅差同构及号，因而同核，矛盾。故 $Q_L-Q_{L'}$ 非零且亦在上述无挠形式群；其在自由 MW 格仍非零。于是 $C$ 在单轨所生成的自由格上忠实，即其非平凡特征支撑生成 $\widehat C$。这对整数 $J$ 同样成立。

## 3. 原分母处的首项

若 $q\mid\operatorname{den}J$，原 R2 给 $q\equiv\pm1\bmod p$ 且 $p\mid v_q(\operatorname{den}J)$。用同一 Tate 模型、同一原六层标记，选择含唯一 $\mu_p$ 线的 $C$ 轨 $\mathcal O_q$。固定椭圆 $A_0$ 只有一个尖，故所有这些点在 $q$ 约化到零。在宽六参数 $T=q_{\rm Tate}^{1/6}$ 中，非乘法核的 $p$ 个靶参数是 $\zeta_p^r T_0,\ r\in\mathbf F_p$，而乘法核参数赋值为 $p^2v_q(T_0)$，其中
$$
 h_q=v_q(T_0)=v_q(\operatorname{den}J)/(6p)\ge1/6.
$$
这些参数含相同的六次根单位归一：原 Tate 标记在非乘法邻线的参数的 $p$ 次幂上相同，$p$ 在模六可逆；因此校正 $p$ 个根只改变 $\zeta_p$ 的仿射标号。更显式地，对非乘法核用 $\gamma=ST^r$ 写 $p\gamma\tau=S((\tau+r)/p)$。真实 $t_L,s_L$ 相对 $t((\tau+r)/p),s((\tau+r)/p)$ 的根单位分别为 $\zeta_3^{er}$、$(-1)^r$。合成六尖参数乘 $\zeta_3^{er}(-1)^r\exp(2\pi i r/(6p))=\zeta_p^{ar}$，其中 $a=((2e+3)p+1)/6$ 为整数且 $6a\equiv1\bmod p$。这个 $q$ 展开恒等在特征零 Tate 环上成立，同时支付有限与无穷两处。固定微分 $dt/(2s)$ 在这个尖以 $-dT$ 起始。写 $t=T^{-2}f(T^6),\ s=T^{-3}g(T^6)$，$f,g\in\mathbf Z[1/6][[z]]$，二者常数一。于是 $dt/(2s)=(-f+3T^6 f')/g\,dT$ 仅含 $T^{6a}dT$。除一次外，积分项次数 $j\equiv1\bmod6$ 至少七；$jh_q-v_q(j)\ge7h_q$，因为 $j\ge q$ 时 $q^a-7\ge6a$ 对 $a\ge1$ 成立。在 $\mathcal O_q$ 上不在该轨的线不参加求和。

以 $\infty$ 代表 $\mu_p$，用 $a_\infty=0,\ a_r=\overline{\zeta_p^r}$。对一个缺失的 $\chi$，第二节的真零式取积分并约化给出 $\sum_{t\in\mathcal O_q}\overline{\chi(t)}a_{r(t)}=0$。这个在 $\mathcal O_q$ 上的单个函数是单射，因 $\{0\}\cup\mu_p$ 的元素在剩余域互异。$q\nmid |C|$，Fourier 反演给其非零频率生成 $\widehat C$，否则函数有一个非平凡平移周期。每个被检测的非平凡频率都给真实非挠点。此论可跨全部 $K,J,p$，完全无需模九同商假设。

## 4. 同一个代数整数的全部有限位

对任一缺失的原 $\chi$ 及所有同阶 $\chi^a$，沿各 $q$ 选择的上述轨均有真零。定义
$$
 S=\sum_{r\ {\rm finite},\,r\in\mathcal O_\infty}
          \chi(t(r))\zeta_p^r
       \in\mathbf Q(\zeta_N,\zeta_p),
$$
先在固定抽象射影直线上选一个坐标、一个非裂 Cartan 与其实际阶 $m$ 子群，$\mathcal O_\infty$ 是含该坐标的 $\infty$ 的轨；其余系数取零。$S\ne0$：$\Phi_p$ 在 $\mathbf Q(\zeta_N)$ 上不可约，只有全部 $p$ 个有限系数恒定才可为零；若轨不满有零系数也有非零，若满则非平凡 $\chi$ 在除去一个指标后不恒定。全部复嵌入满足 $|S^\tau|\le p$。用 $\operatorname{PGL}_2(\mathbf F_p)=B C_{\rm full}$（仿射群乘整个射影非裂 Cartan）可见各 $q$ 的坐标得到同一绝对范数：右边的全 Cartan 会把含目标乘法线的那个阶 $m$ 子群轨整体移过去，保持其旋转权至一个根单位；左边仿射变换只重排 $\zeta_p$ 嵌入及乘根单位。这里无需实际 Galois 像是整个 Cartan。固定一地 $\zeta_p$ 嵌入，前三节对每个 $\zeta_N$ 嵌入的首系数给 $v_q(S^\tau)\ge6h_q$。故
$$
 \frac{\varphi(N)}{p}\log\operatorname{den}J
 \ \le\ \log|\operatorname N S|
 \ \le\ (p-1)\varphi(N)\log p .
 \tag{5}
$$
这给 (3)。

## 5. 同一个整数的无穷位与绝对高度

用复基本域内的 $\tau$ 表示原 $J$，$Q=\exp(2\pi i\tau)$。在尖外的紧集 $|J|$ 有绝对上界；在尖附近 $\log^+|J|=-\log|Q|+O(1)$。令 $t_0=|Q|^{1/(6p)}$。若 $t_0\ge c/p^2$（$c>0$ 固定小常数），则 $\log^+|J|\ll p\log p$，已由 (5) 完成。以下假设 $t_0<c/p^2$。

固定 $A_0(\mathbf C)$ 上的微分及复周期格 $\Lambda$。在固定小圆盘的尖积分为 $c_1T+O(|T|^7)$，其中 $c_1\ne0$，常数绝对。选含复 Tate 乘法核的实际旋转轨。这里权属于圆分整数，不能直接把带权积分当作离散格中的一个周期。对所有 $b\in C$ 先取真正整数权
$$
 c_b(t)=\operatorname{Tr}_{\mathbf Q(\zeta_N)/\mathbf Q}\chi(bt).
$$
由于 $Y_{\chi^a,\mathcal O}=0$ 对全部 $a$，其对点的带权群和都为零。每个 $|c_b(t)|\le\varphi(N)$，故对应积分总和绝对值 $\ll p^2 t_0$。减小固定 $c$ 后它严格小于 $\Lambda$ 的最短非零长度；既是一个真周期，便是零。让 $b$ 变化并作有限 Fourier 反演，每份单独的 $\chi^a$ 带权积分总和现在也在 $\mathbf C$ 中精确为零。

非乘法核的参数恰为同一 $T_0$ 的相应 $\zeta_p^r$ 倍，$|T_0|=t_0$；乘法核贡献 $O(t_0^{p^2})$。把首项移出，得固定同一 $\zeta_p$ 嵌入下的全部 $\varphi(N)$ 个 $|S^\tau|\ll p t_0^6$。其余嵌入仍至多 $p$。因仿射坐标与全 Cartan 变换只重排嵌入及单位，故把此信息放入 (5) 的**同一个全局范数**，得到
$$
 \frac{\log\operatorname{den}J}{p}\le(p-1)\log p+6\log t_0+O(1).
$$
$-6p\log t_0=-\log|Q|$ 正是所需无穷位贡献。与前一情形合并得 (2)。

## 6. 真反圆分角色的解析接口

$\chi$ 对 $\mathbf A_{\mathbf Q}^\times$ 平凡：从 $G_\mathbf Q$ 至 $G_K$ 的转移在旋转上为与其逆的积，在反射上为平方一。$K$ 虚，故这是 Nekovář 定理所用的反圆分有限角色。$A_{J,p}$ 的有理 CM 新形式中心特征平凡。[Nekovář，Theorem A′、§0.12 及 Appendix B.6](https://webusers.imj-prg.fr/~jan.nekovar/pu/level.pdf#page=4) 在 $M\not\subseteq H_\chi$ 时适用，(A1′)–(A3′) 的辅助素存在于正密度集中。这个域条件对所有 $K\ne M$ 都自动满足。原行列式模平方是 $p$ 处有分歧的圆分二次号 $\omega_{p^*}$，与在 $p$ 未歧的 $\varepsilon_K$ 独立。实际二面体群的二次特征秩至多二，故其全部二次子域为 $K,\mathbf Q(\sqrt{p^*}),K\mathbf Q(\sqrt{p^*})$；后两者都在 $p$ 分歧，而 $M$ 未歧。其结论是若中央非零则该原 $\chi$ 的 MW 分量有限，直接给所述逆否。无需 $A_{J,p}$ 的导子与 $K$ 或 $\chi$ 的导子互素。

当 $K=M$ 时另设 $\psi$ 为该有理 CM 椭圆的 CM 代数 Hecke 角色，$V(A)=\operatorname{Ind}_M^{\mathbf Q}\psi$。则
$$
 V(A)\otimes D_\chi =
 \operatorname{Ind}_M^{\mathbf Q}(\psi\chi)\oplus
 \operatorname{Ind}_M^{\mathbf Q}(\psi\chi^{-1}).
$$
两项都来自平凡中心的古典权二 CM theta 新形式；两因子均非零中央值才可能使原乘积非零。用权二归一新形式的临界值 Galois 代数性，各自全部共轭亦非零。由 Kato 的秩零定理相应两个模阿贝尔簇及其共轭部分的有理 MW 为零。[Kato，Theorem 14.2、Corollary 14.3](https://www.numdam.org/article/AST_2004__295__117_0.pdf#page=120)。严格地，$\operatorname{Res}_{H_\chi/\mathbf Q} A$ 的有理 $D_\chi$ 共轭幂等因子，在 Tate 模上是上述两个 theta 系的全系数共轭的和，含正整数重数；半单性和 Faltings 同源定理遂使该因子至多是这些模阿贝尔簇的积（取合宜幂可清各重数）。非零的原点格投影与其有理 MW 零矛盾。当 $N=2$ 时 $D_\chi$ 分裂成两个一维二次特征；对任意 $K$ 也可直接对相应两条有理 CM 二次扭用 Kato 的同一秩零定理。在 $K=M$ 的张量等式中两个 CM 因子恰好相同，重数二不影响秩零推论。

这些结果把原例送进一个明确的有理 CM 扭和原实际旋转域，或给高度二择。尚需对这些**同一原** CM 秩/中央值给反向控制，或排除 (2) 内的原曲线。

## 7. 全部 $p\equiv1\bmod12$ 的原分母扭及整数的固定曲线

R15 定理 (1.2) 给 $J=A^3/B^p,\ p\nmid AB$，$A,B$ 互素、$B>0$。写 $s=-\operatorname{sgn}(J-1728)$。R1927 给 $\delta_2\varepsilon_K=\chi_{s\operatorname{sf}(B)}$，其中 $\delta_2=\chi_{J-1728}$；因 $\left.D_\chi\right|_K$ 不受 $\varepsilon_K$ 影响且 $D_\chi\otimes\varepsilon_K\simeq D_\chi$，在 $K$ 上可用六次扭参数 $J^2(s\operatorname{sf}(B))^3\equiv sB\bmod\mathbf Q^{\times6}$ 代替 (1) 的原参数。确切地，$K$ 的平方类关系使两曲线在 $K$ 上同构，诱导包等式在 $\mathbf Q$ 上保持；$A^6$ 平凡，$3-2p\equiv1\bmod6$。缩坐标 $2$ 后的 $y^2=x^3-27sB$ 经扭曲天然三同源与 $E_{sB}:y^2=x^3+sB$ 对应。对原整 $J$ 于是只需固定 $E_{+1},E_{-1}$，而同一原旋转域和秩投影均保持。

在整点支对全部旋转，函数方程符号均为 $-1$。先处理奇阶 $\chi$。它在 $p$ 外的旋转惯性上平凡：潜乘时原射影惯性平凡，潜好惯性阶只含 $2,3$ 而 $3\nmid p+1$。在 $K$ 分歧的素数上，分解群含反射，未歧的局部奇阶 $\chi$ 因反演而平凡；在 $K$ 惰性处，Frobenius 的平方在二面体群恒为一；分裂处两未歧相反扭的根号因子相消。$p$ 处 $E_s$ 好，故其与正交 $D_\chi$ 的局部符号为 $w(D_\chi)^2=\varepsilon_{K,p}(-1)=1$。于是全局符号是 $w(E_s)w(E_s^{K})$。令 $K=\mathbf Q(\sqrt{-D})$，$D>0$ 无平方因子。R15 原奇分歧条件给 $3\nmid D$。[Várilly-Alvarado, Lemma 4.1](https://msp.org/ant/2011/5-5/ant-v5-n5-p04-s.pdf#page=11) 的 $2,3$ 表给 $w(E_s)=+1$ 和 $w_3(E_s^K)=+1$（$s(-D)^3\equiv\pm1\bmod9$）。$q\mid D,\ q\ge5$ 处的符号为 $(-1/q)$，因好式经一分歧二扭有 $I_0^*$ 型。若 $D$ 奇，R15 给 $D\equiv3\bmod4$，$w_2(E_s^K)=-1$；奇处分歧积为 $-1$，再乘无穷 $-1$ 仍为 $-1$。若 $D=2D_0$ 偶，R1940 给 $J>1728,\ s=-1,\ p\equiv13\bmod24$；R15 给 $D_0\equiv1\bmod4$。$s(-D)^3$ 的二赋值三且奇部 $D_0^3\equiv1\bmod4$，故 $w_2=+1$，相同乘积也是 $-1$。

偶阶角色所多出的唯一旋转二号是 $\omega_{p^*}|_C$，$p\equiv1\bmod4$ 给 $p^*=p$。故只消核未歧外扭 $\omega_p$ 的符号变化。在 $q\ge5,\ q\ne p$ 椭圆好，张量的导子指数为 $2a(D_{\chi_{\rm odd},q})$ 偶；在三处 $\omega_p$ 平凡。在二处分裂时，两未歧相反角色的导子指数相加为偶；惰性或分歧时局部分裂成 $E_s,E_s^K$（惰性时两个未歧一维特征）。每个在 $\mathbf Q_2$ 上都是由未歧二次 $\mathbf Q_2(\sqrt{-3})$ 诱导的 CM 角色，因而导子指数为偶。$p$ 处仍取 $w(D_\chi)^2=1$，无穷外扭亦为偶。全部旋转遂同为负根号。此固定化给予实际原点群和本原角色，不将其中央零当作正号的额外消失。


## 版本与引用

源稿：[六层有理 CM 邻点](../notes/2026-12-06-the-rational-level-six-cm-neighbors-and-an-all-curves-height-alternative.md)，提交07d8500278842d2529f9fad0c0e7aed3f5888fc9。主系数为一，来自固定微分只含六倍次幂；不采用早稿的六倍系数。全整数的忠实性来自不同原p商非同构及同一个p形式群无挠。文献为 J. Nekovář, *Level raising and anticyclotomic Selmer groups for Hilbert modular forms of weight two* (2012), Theorem A′、§0.12、Appendix B.6；K. Kato, *p-adic Hodge theory and values of zeta functions of modular forms* (2004), Theorem 14.2、Corollary 14.3及§15的CM情形；A. Várilly-Alvarado, *Density of rational points on isotrivial rational elliptic surfaces* (2011), Lemma 4.1。精确原文链接已给于相应证明。
