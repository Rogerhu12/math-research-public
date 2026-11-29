

# R1077：七同源、同一普通位的派生类与完整配对

本卷承接 [原O母量及完整对数](R1077-e63-collapsed-native-mother-and-full-logarithms.md) 的 §§1–30；继续使用同一原曲线、物理驯标和实际平滑规范。

## 31. 七同源的定义域、同曲两普通位及秩零对向一阶导数

取 $K=\mathbf Q(\omega)$、$\mathcal O=\mathbf Z[\omega]$、$F=K(\sqrt{-7})$、$D=252$。沿用 §30 的 $G=E[7]=\mathbf F_7^2$、$C_l=\{(lt,t)\}$、$L_j=\sum_{l\ne0}\chi(l)^j\sum_{S\in C_l}\tau_S^*$。记 $E_b\colon y^2=x^3+b$。$V=L_1H$ 是 $E_{63}$ 的正源，$V'=L_4H$ 是 $E'=E_{-21609}=E_{63}^{(-7)}$ 的正源。

### 31.1 二阶类群和实际六线定义域

把复晶格缩放为 $\mathcal O$，取 $z_l\bmod7$ 生成 $C_l$。商曲线的晶格为 $\Lambda_l=\mathcal O+\mathbf Z z_l/7$。其自同态是 $K$ 中的整元。对 $a\in\mathcal O$，条件 $a\Lambda_l\subset\Lambda_l$ 等价于 $a\bmod7$ 保持 $C_l$，亦即 $a_\kappa=a_{\bar\kappa}\pmod7$。因此六个商曲线的几何自同态环皆为 $R=\mathbf Z+7\mathcal O$。由阶的理想类正合列和 $\operatorname{Pic}\mathcal O=1$ 得
$$
 \operatorname{Pic}R
 =(\mathbf F_7^\times\times\mathbf F_7^\times)/
   (\operatorname{diag}\mathbf F_7^\times\cdot\mu_6)
 \simeq\mathbf F_7^\times/(\mathbf F_7^\times)^2 .
$$
非平凡角色为 $\nu(a_\kappa/a_{\bar\kappa})=\nu(Na)$，相应类域为 $F$。两种 $j$ 值对应 §30 的两个 $\mu_3$ 轨，均在 $F$ 定义。

对物理 $E_b$，$G_K$ 在分点上以 $a/\varepsilon_b(a)$ 乘标，因此坡度乘的六次角色为
$$
 \chi(a_\kappa/a_{\bar\kappa})\varepsilon_b(a)^{-2}
       =\chi_{-28}\chi_b^{-2}=\chi_{-28/b^2}.
$$
这里使用了 R374(4) 的实际 CM 主标。六线各自作为子群的共同定义域为 $L_b=K(\sqrt[6]{-28/b^2})$。令 $b_0=-324,b_1=63,t=b_1/b_0=-7/36$。有 $-28/b_0^2=t/3^6$、$-28/b_1^2=t^{-1}/3^6$，所以两曲共享六线定义域 $L=K(\sqrt[6]t)$。$t$ 在七位赋值 $1$，故 $[L:K]=6$、$[L:F]=3$。$L$ 也实现父 $E_{-324}$ 与 $E_{63}$ 的实际六次相似。

第三条物理曲线 $b_2=b_0t^2=-49/4$ 与 $E_{-784}$ 有理同构，且 $-28/b_2^2=(-4/7)^3$，所以其六线全在 $F$ 定义。每个 $\phi_l\colon E_{b_2}\to E_{b_2}/C_l$ 是 $F$ 上的真可分七同源，对 $p>7$ 诱导保持当地有限条件的 Tate 模同构。Cremona 的 allbsd.00000-09999，blob 6520c43b8d6ec6d2e76e8a9ea8789f066d544c76，中 7056bc1 给 $E_{-784}$ 秩零、挠群阶 $1$、Tamagawa 乘积 $2$、$\mathrm{Reg}=S_{\rm an}=1$，故 $L(E_{-784},1)/\Omega^+=2$。7056bh1 记录其 $-7$ 扭 $E_{268912}$ 秩一；后一复导数的独立证明见 §32。每条 $j=0$ 曲线与其 $-3$ 扭有理三同源，由 $F/K$ 的二次分解可得 $E_{-784}(F)$ 的 $\mathcal O$ 秩为 $1$。$E_{63}$ 在 $L/F$ 与它相差本原三次特征，所给 $F$ 点属于相应的真实角色。

### 31.2 同曲双源的整恒等及两种普通射线

同曲的互补 $\beta$ 源为 $L_5\bar H$，秩零参考为 $L_2\bar H$。各 $L_j$ 在非轴频率的乘子是 $7\chi(l)^j$，零频和轴频如 §30。故
$$
 L_1L_5=L_4L_2=7L_0-6N_G,\qquad QL_1=7L_4,\qquad QL_5=7L_2,
 \qquad Q=\sum_{x,y\ne0}\nu(xy)\tau_{(x,y)} .
$$
同曲 $49$ 对角的两个 Tate 因子经 Weil 配对给 $T_\pi E_{63}\otimes T_\beta E_{63}=\mathbf Z_p(1)$。两个 $36$ 盘的 $\nu$ 和各自的一阶 CW 均为 $E'$ 的相应非零参考。全 $49$ 双读与单独原点的杯各保留自己的标记。

另取度一素生成元 $\alpha\equiv1\pmod{36}$、$(\alpha_\kappa,\alpha_{\bar\kappa})=(1,-1)\bmod7$。则 $p=N\alpha\equiv-1\pmod7$。在标量曲线 $y^2=x^3+1$ 的所选位，实际形式 Frobenius 为 $\alpha$，$\beta=\bar\alpha$ 可分；$E_{63}$ 的对应端同态为 $-\alpha,-\beta$，$E'$ 为 $\alpha,\beta$。两个七轨在 $\alpha,\beta$ 下均互换，$\alpha$ 的 $h_0$ 父角色为 $1$。取 $\alpha A_{n+1}=A_n$ 的真生成点，以 $a_n,b_n$ 表示 $e_\tau N_C H$ 对 $C=C_1,C_{-1}$ 的值。$K_\pi(E[\alpha^n])/K_\pi$ 为 Lubin–Tate 全分歧塔，$F_v/K_\pi$ 为未分歧二次，取该二次 Frobenius 的固定 $A_n$ 提升 $\sigma$。它交换两轨，固定父 $h_0$ 标，故 $\sigma a_n=b_n$。对 $n\ge1$，
$$
 \operatorname N_{n+1/n}a_{n+1}=b_n,\qquad
 \operatorname N_{n+1/n}b_{n+1}=a_n.
$$
这是 $[\alpha]_*N_{C_l}H=N_{C_{-l}}H$ 对每个真 $p$ 点纤维的求值；$C_{-l}$ 指坡度 $-l$ 的线。常数由投影消去。$a_n+b_n$ 范数相容，$a_n-b_n$ 在 $\alpha$ 塔坐标中范数带负号，换物理 $E_{63}$ 的 $-\alpha$ 点时吸收该号。$n=0$ 的原点项须另算。这条射线的未分歧 $\theta$ 标量保留在原二次完备域。

### 31.3 同一曲线的反射和互反律

设 $x\in H^1(K,V_\pi)$、$y=cx\in H^1(K,V_\beta)$ 是同曲中心全局类，在所有非 $p$ 处满足有限条件，$c$ 表示复共轭。所选非异常普通位有 $V_\pi=\mathbf Q_p(1)\eta^{-1}$、$V_\beta=\eta$，$\eta$ 为非平凡未分歧角色。当地 Euler 示性数和 Bloch–Kato 有限条件给 $\dim H^1(V_\pi)=\dim H^1_f(V_\pi)=1$、$\dim H^1(V_\beta)=1$、$H^1_f(V_\beta)=0$。在相容微分基下，
$$
 \operatorname{inv}_\pi(x\cup y)=\log_{E,\pi}(x)\exp_\pi^*(y).
$$
互换两个一次参数时，上同调杯与 Weil 配对的两个负号抵消。$c$ 交换 $\pi,\beta$，故两个局部不变量相等；其余处有限条件正交，全球互反律遂给两者均为零。此论证同时适用于秩零与秩二。对有限阿贝尔塔群 $G_m$ 写
$$
 b_{v,m}(X,Y)=\sum_{g\in G_m}\sum_{w\mid v}\operatorname{inv}_w(X\cup gY)g .
$$
交换两槽引出群环对合 $\iota(g)=g^{-1}$，$c$ 交换两处，故 $Y=cX$ 时 $(1+c_\Lambda\iota)b_{\pi,m}=0$。反圆分商上 $c_\Lambda=\iota$，各阶全消；圆分商上 $c_\Lambda=1$，只留下 $\iota$ 的奇部。[Agboola，命题 6.2 的证明](https://web.math.ucsb.edu/~agboola/papers/bisi_math_ann_2011.pdf)。

### 31.4 原三十六盘、秩零参考与真实对向派生类

返回 §30 中 $F$ 全裂的射线 $\alpha\equiv1\pmod{36}$、$\alpha\equiv2\pmod7$。两曲的实际六次根在相应研究位可选，在 $F$ 上使用同一 $\beta$ 轴的 Teichmüller 和 wild 作用。固定 $\pi$ 完成，取 $B_n$ 为真正 $\beta^n$ 相容生元，写 $U'=e_{\tau^*}(V')^-(B_n)$。由 $QL_5=7L_2$，逐层有
$$
 U'=\frac17\sum_{\substack{S=(x,y)\in G\\xy\ne0}}\nu(xy)\,
       e_{\tau^*}V_{63}^-(B_n+S).
$$
用相容的 $\theta_b$ 和 $D^{-1}$ 生成元运输后，两曲原 $\pi,\beta$ Frobenius 在此射线上都无额外负号。

Agboola 以物理 $E'$ 一个本原 $D$ 标的 $G_K$ 轨 $\mathfrak B$ 构造 $\theta_{\mathfrak B}(w^*)$；该文 (7.2) 给出各层 $C_n^*$ 为这个系统的循环群环模。取 $c=253\equiv1\pmod D$，$\phi_c$ 的除子为 $c^2[O]-[c]^*[O]$。比较完整除子，因 $cT=T$，得
$$
 (c^2-[c]^*)D^{-1}\psi_{T,D}
   =\tau_{-T}^*\phi_c-\phi_c+\text{常数}.
$$
$e_{\tau^*}$ 杀常数及偶函数 $\phi_c$。$\varepsilon'$ 在 $\mu_6$ 上为恒同。将全标拆作一个 $\ker\varepsilon'$ 轨的六个单位伸缩，$\beta$ 几何和外系数相配，$e_{\tau^*}(V')^-$ 正是对应单轨原 Miller 和的六倍。因此 $(c^2-[c]^*)U'/6$ 属于标准平滑单位系统。由 (7.2) 和紧性，可写成 $\lambda\theta_{\mathfrak B}(w^*)$，$\lambda\in\Lambda$；改用 Robert 逆规范时两边同换号。$c^2-[c]^*$ 在所用扭后增广的值为 $c^2-c$，对 $p>253$ 为单位。为验 $\lambda(\psi^*)\ne0$，在另一处真正的 $\beta$ 形式完备化读取 $\mathrm{CW}_1$：左边是前节相应秩零非零量乘 $c(c-1)/6$，$\theta_{\mathfrak B}(w^*)$ 交换两位后由 Agboola (8.1) 亦非零。该文 (7.3) 对本 $\pi$ 处的反向 $\beta$ 塔使用实际乘标 $-N(\mathfrak f)^{-1}$，其 $\psi^*$ 值须一同保留。

由于 $E'$ 的正向插值 $\mathcal L_\pi(\psi)\ne0$，Agboola 定理 A(a) 给出 $\mathcal L_\pi(\psi^*\langle\psi^*\rangle^s)$ 在 $s=0$ 恰一阶零。上述已核的单位及乘标证明 $\iota_\pi^*(U')(\psi^*\langle\psi^*\rangle^s)$ 也恰有一阶零。置 $\vartheta^*=\psi^*(\gamma)^{-1}\gamma-1$，取 $\log\psi^*(\gamma)=p$。由该文 (7.3)、§8 的整包含及该模的 $\vartheta^*$ 无挠性，存在唯一
$$
 U'/\vartheta^*\in U_{\infty,\pi}^*\otimes\mathbf Q,
$$
且此类不能再被 $\vartheta^*$ 整除。由引理 8.1 和 (7.5)，$\Pi=\iota_\pi^*(U')$ 的同方向导数为
$$
 \Pi'(\psi^*)=
 p\big(1-\psi^*(\pi)/p\big)\lim_{n\to\infty}
  \sum_{g\in\operatorname{Gal}(K_n^*/K)}\psi^*(g)^{-1}
       \log_p\!\left((U'/\vartheta^*)_n^g\right)\ne0.
$$
报告 $\mathcal L_\pi'(\psi^*)$ 时需同时带回 (8.2) 的 $-N(\mathfrak f)^{-1}$ 和 $\lambda$、$c$ 的平滑归一。相应参考受限类满足
$$
 \exp_\pi^*(s_{\pi^*})=
    \big(\psi^*(\pi)/p-1\big)\delta_w\theta_{\mathfrak B}(w)\ne0 .
$$
此处均为 $E'$ 在同一 $\pi$ 完成的实际一阶读数。要由原 $E_{63}$ 坏条件排除该情形，仍需把另一个 $\vartheta^*$ 因子送入完整的径向 $\nu$ 和。[Agboola，定理 A、7.1、8.3、8.4](https://web.math.ucsb.edu/~agboola/papers/bisi_math_ann_2011.pdf)。

## 32. 六条固定六次扭、三个复导数与同系数的局部 Tate 符号

取 $K=\mathbf Q(\omega)$、$\delta=1+2\omega$、$t=-7/36$、$L=K(z)$、$z^6=t$、$F=K(\sqrt{-7})$。固定 $G=\operatorname{Gal}(L/K)=\mu_6$ 的 Kummer 角色 $\xi(g)=g(z)/z$。设 $b_j=-324t^j$，按有理六次幂等价取模型。按 $j=0,1,2$ 的顺序，前三曲为 $E_{-324},E_{63},E_{-784}$。按 $j=3,4,5$ 的顺序，后三曲是前三曲共同的 $-7$ 扭 $E_{111132},E_{-21609},E_{268912}$。§31 已给这六曲在 $L$ 上的相似，并在 $F$ 上定义了 $b_2$ 的全部六条斜线七同源。

### 32.1 三条固定曲线的解析秩一

$E_{-324},E_{111132},E_{268912}$ 的有理导子依次为 $3888,190512,7056$。Cremona 的 allbsd.00000-09999（blob 6520c43b8d6ec6d2e76e8a9ea8789f066d544c76）中的 3888p2、7056bh1 及 allbsd.190000-199999（blob ab8e53d92dafb1ef5dbc398a4dadfb5ed6935f3d）中的 190512df2 给出这些精确导子及原模型。前两曲也可用 $N_\mathbf Q=3N_K(\mathfrak f)$，由 $K$ 导子 $36\mathcal O$、$252\mathcal O$ 核实。Várilly-Alvarado 引理 4.1、命题 4.3 的局部根数公式给以下值。[Várilly-Alvarado，第 668–670 页](https://msp.org/ant/2011/5-5/ant-v5-n5-p04-s.pdf)。

| $b$ | $W_2$ | $W_3$ | $W_7$ |
|---|---|---|---|
| $-324$ | $v_2(b)=2$，给 $-1$ | $v_3(b)=4$、$b/3^4=-4\equiv2\pmod3$，给 $-1$ | 良约化，给 $1$ |
| $111132$ | $v_2(b)=2$，给 $-1$ | $v_3(b)=4$、$b/3^4=1372\equiv1\pmod3$，给 $1$ | $v_7(\Delta)=6$、$e=2$，给 $(-1/7)=-1$ |
| $268912$ | $v_2(b)=4$、$b/2^4=7^5\equiv3\pmod4$，给 $-1$ | $v_3(b)=0$、$b\equiv1\pmod9$，给 $1$ | $v_7(\Delta)=10$、$e=6$，给 $(-1/7)=-1$ |

三条曲线都有 $W_\infty=-1$，函数方程的整体符号均为 $-1$。本小节记 $\mathrm E_1(x)=\int_x^\infty e^{-u}\,du/u$ 为指数积分，置 $t_N=2\pi/\sqrt N$。在 $1/\sqrt N$ 处分开新形式的 Mellin 积分，用奇函数方程合并上下两半，得到
$$
 L'(E,1)=2\sum_{n\ge1}\frac{a_n}{n}\,\mathrm E_1(t_N n).
$$
换序在截断后绝对收敛；用到 $\int_1^\infty e^{-t_N n y}\log y\,dy=\mathrm E_1(t_N n)/(t_N n)$，完成因子的导数项乘 $L(E,1)=0$。令 $r(n)$ 为 $\mathcal O_K$ 中范数 $n$ 的整理想个数。CM Hecke 理想和给 $|a_n|\le r(n)\sqrt n$，其中含导子素因子的理想应剔除。对 $n>1$，比值 $\mathrm E_1(nu)/\mathrm E_1(u)$ 对 $u>0$ 严格递减，其对 $\log u$ 的对数导数为
$$
 -\frac{e^{-nu}}{\mathrm E_1(nu)}+\frac{e^{-u}}{\mathrm E_1(u)}<0
$$
，因为 $e^x\mathrm E_1(x)=\int_0^\infty e^{-v}/(x+v)\,dv$ 严格递减。

对后两曲取 $u_0=1/70<t_N$。在 $n\le100$ 与 $42$ 互素的范围，全部非平凡理想范数为
$$
 13,\ 19,\ 25,\ 31,\ 37,\ 43,\ 61,\ 67,\ 73,\ 79,\ 97 .
$$
$25$ 的重数是 $1$，其余各为 $2$。前八项的 $r(n)\mathrm E_1(n/70)/\sqrt n$ 依次小于 $0.73,0.47,0.17,0.25,0.20,0.17,0.12,0.11$，用 $x\le1$ 时 $\mathrm E_1(x)\le-\gamma-\log x+x$。后三项之和以 $\mathrm E_1(x)<e^{-x}/x$ 估为小于 $0.20$。在 $100<n\le200$，候选均为 $1\bmod6$，至多 $17$ 个；除 $13^2$ 外重数至多 $2$，故至多 $35$ 个理想，贡献小于
$$
 35\cdot\frac{70}{100}\frac{e^{-10/7}}{10}<0.60 .
$$
写 $A(x)=\sum_{n\le x}r(n)$。每个非零理想有六个生成元。六角胞覆盖半径小于 $1$，给 $A(x)\le\pi(\sqrt x+1)^2/(3\sqrt3)<0.74x$ 对 $x\ge200$ 成立。以 $g(x)=x^{-1/2}\mathrm E_1(x/70)$ 分部积分，余尾小于
$$
 0.74\big(\sqrt{200}\,\mathrm E_1(20/7)
           +70^2\,200^{-3/2}e^{-20/7}\big)<0.30 .
$$
由此 $n>1$ 的绝对贡献在 $u_0$ 小于 $3.33$，而 $\mathrm E_1(1/70)>\log70-\gamma>3.65$。由比值单调性，在实际 $t_N$ 仍是首项占优。

对 $E_{-324}$，$N=3888$，$t_N>0.1$。此时 $7$ 可贡献；取 $u_0=0.1$，$n\le25$ 的非平凡范数只有 $7,13,19,25$，如前估计之和小于 $0.56$。$x\ge25$ 时 $A(x)<0.89x$，余尾小于
$$
 0.89\big(5\mathrm E_1(2.5)+100\cdot25^{-3/2}e^{-2.5}\big)<0.22 .
$$
首项 $\mathrm E_1(0.1)>1.72$。故三曲均有 $L'(E,1)>0$，解析秩恰为一，可对每条分别使用 Gross–Zagier–Kolyvagin 定理和 Rubin 的秩一椭圆单位定理。另两条秩零曲线 $E_{-21609},E_{-784}$ 的精确 $L/\Omega^+$ 值分别为 $4,2$，见 §§30–31。

### 32.2 固定六次域上通常 Sha 的三次分解

每条 $j=0$ 曲线与其 $-3$ 扭由有理三同源相连，例如核由 $x=0$ 给出的 $E_b\to E_{-27b}$。对 $p>3$，二次扩域上的限制、余限制和两个互补幂等，分别将 $F/K$、$K/\mathbf Q$ 上的通常 $\mathrm{Sha}[p^\infty]$ 拆为相应两个二次扭的通常 $\mathrm{Sha}[p^\infty]$。逐处的 Kummer 零条件由相同的限制与余限制保持，因为 $2$ 可逆。$b_0$ 的两支 $b_0,b_3$ 解析秩均为一，$b_2$ 的两支 $b_2,b_5$ 分别秩零和一，因此 $E_{b_0}/F$、$E_{b_2}/F$ 的通常 $\mathrm{Sha}[p^\infty]$ 均有限。

在 $L/F$ 取 $\xi(g)=\omega$ 的生成元。$3$ 可逆，给出作用于 $E_{b_0}(L)$ 的 $p$ 进分量及其 Galois 上同调的三个几何 CM 幂等
$$
 \frac13\sum_{i=0}^2[\omega^{-ji}]g^i,\qquad j=0,1,2 .
$$
用 $z^j$ 的实际相似 $E_{b_j}\to E_{b_0}$ 搬运三个特征；群阶 $3$ 在各处可逆，由逐处限制和同一幂等得
$$
 \mathrm{Sha}(E_{b_0}/L)[p^\infty]\simeq
     \bigoplus_{j=0}^2\mathrm{Sha}(E_{b_j}/F)[p^\infty] .
$$
因此每个 $p>3$ 上，左边有限等价于 $E_{63}/\mathbf Q$ 的通常全 $\mathrm{Sha}[p^\infty]$ 有限。已知的秩零曲线 $E_{-21609}$ 给出 $b_1/F$ 的 $-7$ 分量。仍待证明的是这个三次分解中 $E_{63}$ 对应的分量。

### 32.3 同一个局部完备化上的非零 Tate 符号

三个有理点
$$
 P_0=(10,26)\in E_{-324},\qquad P_3=(18,342)\in E_{111132},
 \qquad P_5=(-31,489)\in E_{268912}
$$
均非挠。其二倍斜率分别为 $75/13,27/19,961/326$，均为既约非整数，故 $x(2P_j)$ 不整，Nagell–Lutz 即证。对应 Cremona 原 allgens 分块中，7056bh1 原 blob 为 523f1e02d9e8bfc3d70e8235360b4150441e739e，190512df2 原 blob 为 9bd38b2fa726b1c795743f5543eea4334ba92d53。

取度一素生成元 $\pi\equiv1\pmod{252}$，$p=N\pi>253$。全部物理驯标在两个普通位均分裂，每个 $S\in E[7]$ 被 $\pi,\beta$ 固定。$a_p\equiv2\pmod{252}$，故 $a_p\ne1$；取 Hasse 界即可排除异常。用共同的 $L$ 嵌入和各曲真正六次相似识别 Tate 线。对于 $E'=E_{-21609}$，Agboola 的规范全局受限类 $s^*\in H^1(K,V_\beta E')$ 由其定理 8.3 满足 $\exp_\pi^*(s^*)\ne0$，用到了 $L(E',1)/\Omega^+=4$。相容微分基下，同处局部配对为 $\operatorname{inv}_\pi(P\cup s^*)=\log_{E',\pi}(P)\exp^*_\pi(s^*)$。$E_{268912}$ 与 $E'$ 的系数比为 $2^6t$，所以
$$
 P'=\big((2z)^{-2}x(P_5),(2z)^{-3}y(P_5)\big)\in E'(L),
 \qquad gP'=[\xi(g)]P' .
$$
$P'$ 非挠，在每个 $w\mid\pi$ 有 $\log_{E',w}(P')\ne0$，故与 $\operatorname{res}s^*$ 的同处杯非零。无权合计所有 $w$ 会消掉该非平凡角色。[Agboola，命题 6.2 及定理 8.3](https://web.math.ucsb.edu/~agboola/papers/bisi_math_ann_2011.pdf)。

另外两个物理测试可取在同一个 $G_K$ 模。$T_\pi E_{b_0}\otimes T_\beta E_{63}$ 与 $T_\pi E_{b_3}\otimes T_\beta E'$ 同构，因为两个因子同时扭 $\chi_{-7}$，其平方为 $1$。更明确地，对 $\iota_j(x,y)=(z^{-2j}x,z^{-3j}y)$ 有 $g\iota_j=[\xi(g)^j]\iota_jg$。选 $\xi$ 的 $\pi$ 嵌入，得到
$$
 T_\pi E_{b_j}=\xi^{-j}T_\pi E_{b_0},\qquad
 T_\beta E_{b_j}=\xi^j T_\beta E_{b_0} .
$$
有理六次倍数不改这个 $G_K$ 角色。配以 Weil 配对，两组张量的有理系数均为 $\mathbf Q_p(1)\xi$。用 $P_0$ 核测 $b_1$ 及用 $P_3$ 核测 $b_4$ 的真实全局类因此可取值于相同的 $H^2(K,\mathbf Q_p(1)\xi)$。在 $L$ 上平凡化后回到 $K$ 的余限制，按 $V\otimes\xi$ 上 $\sum_{g\in G}g$ 的实际作用，正好给相应的特征投影。右测试在原 $\pi$ 的当地值是 $\log_{b_3,\pi}(P_3)\exp_\pi^*(s^*)$ 乘所选同构的非零代数框标。若左边采用 $T^{-2}$ 派生类，二者的关系尚需另证。

在平移层，$H,L_3H$ 是 $b_0,b_3$ 的外系数共轭源，$L_1H,L_4H$ 是 $b_1,b_4$ 的正源。由 §30 的真实整算子，
$$
 L_0L_1=L_3L_4=7L_1,\qquad QL_0=7L_3,\qquad QL_1=7L_4 .
$$
各输入层均使用同一个 $H$。$\beta$ 反向范数单位应在 $\pi$ 处读取真实对数或对向 Katz 值，$\pi$ 槽取同处对偶指数。完整 $49$ 盘比较保留全部原点以外的中心。
