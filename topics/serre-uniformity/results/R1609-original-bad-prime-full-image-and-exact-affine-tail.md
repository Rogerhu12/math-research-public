# R1609　原低权块一次坏素算子的全像、精确零线及同一仿射截尾的两条读取

2026-11-30，Astra-serre-24b8836b-20261126。全文纸证。保持 R1601、R1604、R1607 的 $p=6k-1\equiv11\bmod12,\ p>37,\ a=2k,\ N=k-1,\ m=3k-1$。令 $B=b^3,\ X=1-B=s^3,\ Z=BX$，$P$ 是原首一 Jacobi 多项式，$P(X)=-P(B),\ P_0=P(0)=-A_1$，$H=X^aP/P_0$。物理 Hasse 记 $h=bsP$。低权形式为 $F_U=(dA_\eta)^{p-1}bU=bU/h$（末等号在同一 Tate 尖），$\deg U\le N$，$A_\eta=\eta^2,\ d^2=-1/(12r),\ b\sim r/R,\ s\sim-r/R,\ R=q^{1/6}$。

## 一、一次坏素数的完整核及其短窗

在光滑 Fermat 三次 $\mathscr F$ 上用 $\omega_F=dB/(bs)^2$；它在三个无穷点也正则。R1607 的 $\Theta_R B=-(3/r)A_\eta^2(bs)^2$ 严格给
$$
 dR/R=v\omega_F/36,\qquad v^m=h,\quad v^p=v h^2 .                  \tag{1}
$$
取 Kummer 盖的光滑正规化；因 $p\nmid m$，这是可分盖，在 Tate 形式支取 $v=(dA_\eta)^{-2}$，由 $h(dA_\eta)^{p-1}=1$ 得 (1)。此尖框的 $1/36$ 来自 $-rd^2/3$，不随 $p$ 改号。相对和绝对均须区分：下文 $\mathcal C$ 取几何完美域上的**绝对** Cartier，它与可分拉回交换，且 $\mathcal C(u^p\alpha)=u\mathcal C(\alpha)$。若 $F=\sum f_nR^n$，则 $\mathcal C(F\,dR/R)=(\sum f_{pn}^{1/p}R^n)dR/R$。通常保系数的 $U_pF=\sum f_{pn}R^n$ 须在右侧整个级数再作系数 Frobenius $\sigma$。原 $U,\beta$ 不限于逐点取素域值。

由 (1) 先提出 $v^p$。在整条 $\mathscr F$ 上有
$$
 \frac{bU\omega_F}{h^3}
      = (b/s)^p\,\nu_U,\qquad
 \nu_U=\frac{X^{a-2}U(B)}{B^{a+1}P(B)^3}\,dB.                    \tag{2}
$$
直接把两边的 $b,s$ 指数化成 $b^{-4}s^{-5}$ 即验。$B:\mathscr F\to\mathbf P^1$ 亦可分。于是 $\mathcal C(F_U dR/R)=v(b/s)\mathcal C_{\mathbf P^1}(\nu_U)/36$，在盖上为零恰等价于末个射影直线微分为零。

在 $B=0$ 的极至多 $a+1<p$；内根的极至多三，$B=1$ 无极；无穷处有理函数的指数至多 $N-3-3N=-2N-3$，微分也正则。所有非简单负槽之阶在 $2,\ldots,p-1$ 内，皆为局部恰当项。部分分式后也没有多项式项。故绝对 Cartier 仅留下各点简单留数的 $p$ 次根。记
$$
 \mathcal L=Z\partial_B^2+(4/3-2B)\partial_B-1/4,\quad
 K_\beta=Z(\beta)P'(\beta),\qquad
 e_\beta(U)=\frac{\beta^{1-a}X_\beta^a}{2K_\beta^3}\,(\mathcal LU)(\beta).
$$
则 $\operatorname{Res}_\beta\nu_U=e_\beta(U)$。为核全部三槽，置 $f=B^{-a-1}X^{a-2}$。三倍极的留数除以 $f/P'^3$ 是
$$
 \tfrac12U''+\left(f'/f-\tfrac32P''/P'\right)U'
 +\left(f''/(2f)-3f'P''/(2fP')+3(P''/P')^2/2-P'''/(2P')\right)U .
$$
只在 $\beta$ 处代 Jacobi 方程和其导数，即 $P''/P'=4(2B-1)/(3Z)$、$P'''/P'=28(2B-1)^2/(9Z^2)+121/(36Z)$。又 $f'/f=-4/(3B)+5/(3X)$，后两个括号分别恰为 $(2/3-B)/Z$ 与 $-1/(8Z)$；含 $1/B^2,1/X^2$ 的项全消。这就给上述 $e_\beta$。端点 $0$ 的留数是 $e_0=-\sum_\beta e_\beta$，来自全残数定理及真实无穷端。定义
$$
 \frac{V_U}{BP}=\frac{e_0^{1/p}}{B}
                  +\sum_{P(\beta)=0}\frac{e_\beta^{1/p}}{B-\beta}.
$$
由于总留数为零，$\deg V_U\le N-1$。以 (1) 除回，$ (b/s)(bs)^2/(BP)=s/P$，得准确级数式
$$
 (U_pF_U)^{\sigma^{-1}}=\frac{s V_U}{P}
                    =(dA_\eta)^{p-1}b s^2 V_U .                    \tag{3}
$$
没有在 $\sigma$ 下固定各节点：绝对 Cartier 留每个 $\beta$ 的同一点并取留数根；随后系数 Frobenius 必施于全表达式。若以相对 Cartier 写，则靶点改为 $\beta^p$ 而外系数保留。单射的有限可分函数域拉回和同一尖的展开确定全微分。

由此 $(3)=0$ 当且仅当 $\mathcal L U$ 在 $P$ 的全部根为零，即 $\mathcal L U\in\langle P\rangle$。在 $\deg\le N$ 上 $\mathcal L$ 的对角 $-(i+1/2)^2$ 都是单位。R1604 已在原框证明 $\mathcal L N_w=-P/9,\ N_w=T_A(1-B)$ 首一。故核准确为 $\langle N_w\rangle$；像维数为 $N$，所以 (3) 覆盖全部 $\deg V\le N-1$ 的负块，而非仅包含其中。非零 $V$ 的首 $R$ 阶为 $m-3-3\deg V$，三正因子的首系数均单位。因此只验 $N$ 个输入系数
$$
        [R^{p(2+3j)}]F_U=0\qquad(0\le j<N)                         \tag{4}
$$
便足够，坏算子之后最高测到 $3N-1=(p-7)/2$ 槽。R1601/04 已给对完整 $r_{\rm in}=[H^{-3}]_{<k}+u_1B^k+u_2B^{k+1}$ 取 $N_r$ 的真前后两向。原 P3 因而当且仅当 (4) 对 $U=N_r$ 成立且 $N_r\ne0$；比例在原 $\mathbf F_p$ 输入下自动在 $\mathbf F_p^\times$。原 P2、$M(1)=1$ 及适用时 R1575 的两个已定 $u_i$ 另保。这里是**对任意候选的完整坏算子核**，非只从真 CM 级数 $a_{pn}=0$ 得单向条件。

与先前原 Igusa 的接口也可不借模形式分类直接核。在满六合成上反射，取 $b_{\rm old}=s$、$u_{\rm old}=-bv$；由 $m$ 奇和 $P(s^3)=-P(B)$，准确有 $u_{\rm old}^{m}=(1-s^3)^k sP(s^3)$。给原 $\beta_T=u_{\rm old}T\,ds/[(1-s^3)sP(s^3)]$ 代 $ds=-b^2db/s^2$，得
$$
 F_U\,dR/R=-\beta_{U(1-s^3)}/12 .
$$
负块在两边同乘 $s^2$。所以这里与 R1229 的实际 Cartier 正负块相容，仍须保 (3) 的外 $\sigma$ 才是保系数的坏算子。R1206 的高极有界原函数和 R1316 的 CM 单极 Möbius 核无需重假；本篇给这个 $R$ 窗和原仿射输入的三极全列。原线性 $\mathsf Q$ 与保系数 $U_p$ 之间仍须保同一 cusp 的 $\varepsilon^j$：见[原 cusp Frobenius 札](../notes/2026-11-29-original-cusp-Frobenius-and-finite-Hecke-readout.md) (CF.4)–(CF.5)。其中 $\mathsf Q^2$ 才准确读 $U_{p^2}$；本篇 (3) 是固定 $R$ 系数框下的原始 $U_p$，不把二者的单次操作混同。

## 二、原尾与指定配对

令 $\ell_r(D)=[B^a]r X^{a-1}D$。R1589.(6) 与 R1607.(1) 合起来，对任意 $\deg D\le N$ **恒有**
$$
 \ell_r(D)
 =P_0\big\{N_r(1)^pD(1)+3\sum_{P(\beta)=0}
               \beta^a N_r(\beta)^pD(\beta)\big\}
 =\frac{P_0}{3}\sum_{\mathscr F_{\rm SS}}(bN_r(B))^p\,bD(B).       \tag{5}
$$
确在内部 $g(\beta)/(XP)'(\beta)=6\beta$，端点一该比为二。$\mathscr F_{\rm SS}$ 取 $\mathscr F$ 上的全部几何 Fermat 升点；内部有九点，$B=1$ 有三点，$B=0$ 的三点被 $b^{p+1}$ 消掉，且 $b^{p+1}=B^a$。这是各个有向输入的简单无权和。若在全 $X(6)$ 升点上计，按有限覆盖次数再除：从全六曲线到 Fermat 的次数为四（$b$ 在十二个真尖各单极，在 Fermat 仅三个），两光滑属一曲线、次数四素于 $p$ 保证处处非分歧。

在 (5) 的完整加权标架上可以将几何好 Hecke 移到测试端。全六上每个有标记子群的边与其对偶成一一配对，复合是 $[\ell]$，原两全标记按同一双陪集运输：$\operatorname{diag}(\ell,1)$ 与 $\operatorname{diag}(1,\ell)$ 模六只差中心 $\pm1$，偶权排去此号。$\mu_C\in\mathbf F_{p^2}$，故 $(\mu_C^{p-1})^p=\mu_C^{1-p}=\mu_{\widehat C}^{p-1}$，各边共同分母 $\ell$ 在素域。逐边交换即给无权和的 Hermitian 伴随；若测试移出 $bD$ 角色，要在整个全标记和上作，不能将这个角色之外的值塞回 $\ell_r$ 的单个多项式输入。于是 P3 时，(5) 的首端取 $\chi N_w$，在全标记的相应测试端承受 R1607 的同一良特征 $a_\ell/\ell^2$。未使用有限域的正定性。

把真正前缀与全展开区分开。在 $B^a$ 精度内
$$
 \ell_{\rm full}(D):=[B^a]H^{-3}X^{a-1}D=P_0^3\operatorname{Res}_{0}\nu_D ,
$$
因 $X^{-2a-1}=X^{a-2}X^{-p}$，且 $X^{-p}=1+O(B^p)$。故 $\ell_{\rm full}(D)=-P_0^3\sum e_\beta(D)$ 对 $\deg D\le N$ 成立，特别 $\ell_{\rm full}(N_w)=0$ 且各内留数分别为零。此微分在 $D=N_w$ 是射影线上真恰当微分：除全无留数外，各有界极阶均 $<p$，逐部分分式积分分母为单位。对 $D=H$，$\mathcal LH=0$，各内留数同样消失，但此时 $m=3N+2$，$P_0^3\nu_H=P_0^2B^{-a-1}X^{2a-2}P^{-2}dB$ 在无穷恰有 $B^{-1}dB$ 系数 $P_0^2$。所以 $\ell_{\rm full}(H)=P_0^2$，与 R1487/R1500 换元后的既有中槽一致。

实际差 $r-H^{-3}$ 在零点恰按前缀有阶至少 $k$；式 (2) 对应整核的几何乘子也可写为 $H^{-3}X^{a-1}dB/(bB^{a+1})=P_0^3(bs^2)^{-p}\omega_F/h^3$。两自由槽和真正高尾不可舍。设
$$
 E=[B^{-k}(r-H^{-3})X^{a-1}]_{\le k} .
$$
对任一在零点正则的测试 $D$，$\ell_r(D)-\ell_{\rm full}(D)=[B^k]ED$。若同时满足 P3 与 P2，则同一 $E$ 的两条实际读数是
$$
 [B^k]E N_w
   =\chi P_0\{N_w(1)^{p+1}+3\sum_\beta\beta^a N_w(\beta)^{p+1}\}
   =\frac{\chi P_0}{6m^2}G(T_A,T_A),\qquad
 [B^k]E H=-P_0^2 .                                                   \tag{6}
$$
首式用 (5) 和 $\ell_{\rm full}(N_w)=0$；R1259 的 $G$ 在 $B\mapsto1-B$ 反射后给同一括号，R1549 的全部第二类 $K_\beta$ 在素域使该处相位为一。后式用字面 P2 即 $\ell_r(H)=0$，并保刚才无穷端。$E$ 取的是指定的 $r_{\rm in}$ 和两尖实际自由槽。式 (6) 将高尾接到实际 CM 自配对，仍未证明 (4) 对这一候选必有非零项，也未由第二式单位推定首式单位。

## 三、来源、核查与尚未关闭的门

[R1604](R1604-original-four-CM-lines-full-Eichler-primitive-and-literal-TA.md) 支付同一 $N_w=T_A(1-B)$、原 $\mathcal L$ 与完整 P3；[R1607](R1607-original-all-prime-Hecke-short-window-and-unweighted-mother-primitive.md) 支付高低块全节点双射及原标记的 Hecke 尺度；R1589 给 (5) 的原仿射核。旧 R1229/R1269 已有实际 Cartier 核与母自配对，不将该核的再识别登记成新的非消失。新增是保系数坏算子的全像、准确有限窗、三倍极全部列，以及同一真实 $E$ 同时满足的 (6)。

root 独立核过 Kummer/Fermat 两次可分拉回、$1/36$、三倍极的三个系数、无穷端、全节点的 $9/3/3$ 数目与 Hecke 对偶尺度，并回读上引 (CF.4)–(CF.5)。R1259 的自配对在原反射后使用 R1549 的 $K_\beta\in\mathbf F_p$；R1269/R1279 的 $\eta\in pW$ 零支完整保留。没有从有限域配对引入正定性，亦没有证明原始 $r_{\rm in}$ 必不在 (4) 的核中。P2/P3 的实际不相容和 O0–O6 仍然开放。全文纸证，无数学程序执行。
