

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

## 33. 原 Robert 生成元、共同七标商与同一普通位的 Tate 杯

取 §30 的 $\pi\equiv1\pmod{252\mathcal O_K}$ 度一素生成元，$p=N\pi>253$，$\beta=\bar\pi$。固定 $v\mid\pi$，以下两个局部上同调都在 $K_v$ 取。记 $b_0=-324,b_1=63,b_3=111132,b_4=-21609$，$E_j\colon y^2=x^3+b_j$。$H,L_3H$ 属于 $E_0,E_3$ 的外系数共轭源，$L_1H,L_4H$ 属于 $E_1,E_4$ 的正源，此处下标 $j$ 是这个四曲指标。§30 中标点的公共标量模型仍为 $y^2=x^3+1$。归一 $\chi(\operatorname{red}_\kappa u)=u$，$\nu=(\cdot/7)$，$Q=\sum_{x,y\ne0}\nu(xy)\tau_{(x,y)}$。由前节三个严格的一阶复导数，在此用到的 $L'(E_0,1),L'(E_3,1)$ 都非零；$L(E_4,1)/\Omega_{E_4}^+=4$。$E_3,E_4$ 分别是 $E_0,E_1$ 的同一个 $-7$ 扭。

### 33.1 固定平滑因子的整生成性质

令 $f$ 为物理曲线的实际 Hecke 导子正生成元，$f=36$ 对 $E_0$，其余三曲均为 $252$。以下 Rubin 单轨只取本原 $f$ 标。取 $D=252$ 作 Miller 分母，$[T]-[O]$ 的归一张量是 $D^{-1}\psi_{T,D}=f^{-1}\psi_{T,f}$，由相同除子和 $O$ 的相同切向归一得。增加分母时并未增加标点。用 $c=253$，于是 $cT=T$，$\psi((c))=c$。Rubin 的 $\Theta_c=\Theta_{E,(c)}$ 除子为
$$
 12\big(c^2[O]-[c]^*[O]\big).
$$
比较完整除子得到
$$
 12(c^2-[c]^*)D^{-1}\psi_{T,D}
 =\Theta_c(P-T)-\Theta_c(P)+\text{乘法常数}.
$$
这里及以下在单位张量中用加法。$\Theta_c$ 对所有 $\mu_6$ 作用不变，这是 Rubin 的坐标公式及同构不变性。取真实 $\beta$ 塔生成点 $B_n$、$\beta B_{n+1}=B_n$，$e_{\tau^*}$ 为 $\beta$ 轴 Teichmüller 投影。在 $\iota_\pi$ 外嵌入下，$V_b^-=\sum_T\bar\varepsilon_b(T)D^{-1}\psi_{T,D}$ 的物理权为 $u^{-1}$。把全本原标拆成 $T=[u]T_0$，其中 $u\in\mu_6$、$\varepsilon_b(T_0)=1$。$-T_0$ 遍历实际一个 $G_K$ 轨 $\mathfrak B$，因为 CM 主标为 $a/\varepsilon_b(a)$。每一项的 $\bar\varepsilon_b(u)=u^{-1}$ 恰被 $\Theta_c(B_n-[u]T_0)=\Theta_c([u^{-1}]B_n-T_0)$ 在 $e_{\tau^*}$ 下引出的 $\iota_\beta(u^{-1})=u$ 抵消。平滑的常数及未平移项在此投影为零。故逐真正层有
$$
  12(c^2-[c]^*)\,e_{\tau^*}V_b^-(B_n)
   =6e_{\tau^*}\eta_n^{(c)}(\mathfrak B),\qquad
  \eta_n^{(c)}(\mathfrak B)=\sum_{T\in\mathfrak B}\Theta_c(T+B_n).
$$
正源、$\pi$ 轴由交换两个嵌入得同式。使用六次相似搬运 $\Theta$ 是 Rubin 引理 7.2(ii) 的真函子性。$\mathfrak B$ 取负已经一并记入公式。

Rubin 命题 11.6 的证明对所有辅助理想 $\mathfrak a$ 给
$$
 (\sigma_{\mathfrak a}-N\mathfrak a)e_\tau\eta^{(c)}
   =(\sigma_{(c)}-c^2)e_\tau\eta^{(\mathfrak a)}
$$
及相同的 $e_{\tau^*}$ 公式。$c^2-c$ 是 $p$ 单位，故 $\sigma_{(c)}-c^2$ 在原特征的局部 Iwasawa 环为单位。该命题说明单个 $\eta^{(c)}$ 在该特征整生成自由秩一的 $C_\infty$；与之比较的 Agboola (7.2) 的 $\theta_{\mathfrak B}(w^*)$ 也是生成元。归一后的 $e_{\tau^*}V_b^-$ 与它相差 $\Lambda^\times$，任意中心增广下所差仍为单位。选择生成点从 $w^*$ 改为 $-N(\mathfrak f)^{-1}w^*$ 时，须作用同一 Galois 乘标；这是 Agboola (7.3) 的乘标，其中心取值 $-N(\mathfrak f)^{-1}$ 非零。此证明可直接用于解析秩一曲线的一阶正向 CW 值为零的情形。

对于 $E_0$，写 $S_f=H$，其标为实际的 $E_1[36]$ 本原点。若用 §30 的 CRT 低坐标 $b=t\bmod36$，则 $B_b=(\varpi_1/36)[7^{-1}]b$，重标 $b\mapsto7b$ 的外标量为 $\eta(7)=1$，因为 $E_0/\mathbf Q$ 有平凡 Nebentypus，$\varepsilon_0|_{\mathbf A^\times_{\mathbf Q}}=\chi_K$，而 $7$ 在 $K$ 分裂。若 $b$ 已表示实际低点乘标，则直接使用 $B_b$。令 $N_d=\sum_{U\in E[d]}\tau_{-U}^*$，$d=\kappa,\bar\kappa$。在 $\beta$ 塔对 $E_0$ 取 $e_{\tau^*}$。由真实完整纤维和 $[d]_*H$ 的有权除子，模乘法常数有
$$
 N_dH=\eta(d)^{-1}[d]^*H.
$$
平移常数在 $e_{\tau^*}$ 中为零。取轴塔中在 $B_n$ 上作用为 $[d]$ 的元素，$[d]^*$ 在扭转中心的值为 $\iota_\beta(d)$。因此 $N_d$ 在同一中心的读数是 $g_d=\eta(d)^{-1}\iota_\beta(d)=\iota_\pi(\overline{\psi_0((d))})$，这里 $\varepsilon_0=\bar\eta$。两个读数是同一有理曲线在 $7$ 的两个共轭 Frobenius 根，乘积为 $7$。若确取低角色膨胀到全部本原 $252$ 标，其实际算子为 $P=(N_\kappa-1)(N_{\bar\kappa}-1)$，中心的两个 Euler 因子相乘给
$$
 (g_\kappa-1)(g_{\bar\kappa}-1)=8-a_7(E_0)=\#E_0(\mathbf F_7).
$$
每个因子在每个 $p>253$ 的嵌入均为单位，因为该正整数由 Hasse 界介于 $3$ 与 $13$。实际第一槽的 $L_0H$ 还保留原点的六份，§30 的群环恒等给 $L_0H=(6+P)H$，中心为 $6+\#E_0(\mathbf F_7)$，在 $9$ 与 $19$ 之间。因此两个 Euler 因子和整算子 $6+P$ 在该特征的局部 Iwasawa 环均为单位。$L_3H$ 则在两个七坐标取本原二次角色；$L_1H,L_4H$ 在两支取本原六次、三次角色，均已是实际 $f=252$ 的完整本原轨。

[Rubin，§§7–8，命题 11.6](https://swc-math.github.io/aws/1999/99RubinCM.pdf)。[Agboola，定理 7.1](https://web.math.ucsb.edu/~agboola/papers/bisi_math_ann_2011.pdf)。

### 33.2 两个原塔的有限层 Kummer 与同处互反

在 $E_j$ 的一条轴取 $q=\pi$ 或 $\beta$、$q'=\bar q$，取 $[q]W_{n+1}=W_n$ 的真生成点。对驯中心 $S$ 保留其全部定义域，及 $q^n$ 分点域的全部 $v$ 上方素位。对于单位系 $U_n=e_{\tau_q}V(W_n+S)$，自 $n\ge1$ 起范数相容：$\pi,\beta$ 在本节的所有原导子上均为 $1$，因此 $[q]S=S$，$[q]_*V=V$ 模常数，完整的 $q$ 点纤维给相邻范数，常数为非平凡 $e_{\tau_q}$ 杀掉。$L_0H$ 是同一性状单位系的整线性组合。乘去固定单位分母并取主单位在 $p$ 进张量中的像。驯定义域在 $q$ 处未分歧，$q$ 塔在这里全分歧，故取范数时仍有完整的塔 Galois 群。

令 $\widetilde W_n=[(q')^{-n}]W_n$，其中 $q'$ 在 $E[q^n]$ 上是单位。则 $[p]\widetilde W_{n+1}=\widetilde W_n$。以 $\widetilde W_n^\vee$ 表示这个真正的 $T_p^{(q)}E_j/p^n$ 生成元的对偶。将 $U_n$ 的 $\mu_{p^n}$ Kummer 类乘 $\widetilde W_n^\vee$，从分点域余限制，再取逆极限，记为 $Z_q(U)$。过各层的相容来自范数、对偶基模 $p^n$ 相容和投影公式。Weil 配对给系数
$$
 \mathbf Z_p(1)\otimes (T_p^{(q)}E_j)^\vee
     \simeq T_p^{(q')}E_j .
$$
这也给全局类的同一构造；有多个 $p$ 上地方时，局部化为全部局部余限制之和。

在 $q=\beta$ 的槽，本处塔未分歧。取 $\eta\colon\widehat{\mathbf G}_m\to\widehat E_j$ 的 Igusa 同构，使它的 $p^n$ 扭点同构由上述对偶生成元和 Weil 配对给出，写 $\Omega_{j,v}=\eta'(0)$。有 $g\Omega_{j,v}=\psi_j^*(g)^{-1}\Omega_{j,v}$。对有限层的单位先去 Teichmüller 部分。由形式群 Kummer 与该同构的交换图，$\log_{E_j}\eta(u)=\Omega_{j,v}\log_pu$；在未分歧完备域的主单位上取局部迹，模 $p^n$ 的群作用恰用 $\psi_j^*(g)^{-1}$。故
$$
 \log_{E_j,v} Z_\beta(U)
 =\Omega_{j,v}\lim_n
   \sum_{\sigma\in\operatorname{Gal}(K(E_j[\beta^n])/K)}
          \psi_j^*(\sigma)^{-1}\log_p(U_n^\sigma).
$$
在带中心情形，把基域换为其驯定义域；在 $v$ 取固定嵌入并对各上方地方一并求和。求和里的 $\sigma$ 提升任取，模 $p^n$ 不影响式子。相邻有限和由范数和权的模 $p^n$ 相容给柯西性。局部 Kummer 交换图及带 $\Omega$ 的迹是 Agboola 命题 4.1 和 (5.19)。中心加权的各分解群陪集必须全取，故这里得到 (7.5) 的全群和；它与 Katz 读数的因子为 $1-\psi_j^*(\pi)/p$，在本普通位非零。

在 $q=\pi$ 的槽，以 $A_n$ 为真生成点。设 $x$ 来自当地的 $E_j$ 形式点，$(U,x)_{v,T}=\alpha_{v,T}(U,x)\,w$ 为 Agboola (5.6) 的 Kummer 配对。余限制与杯的投影公式、当地 Artin 互反和 Weil 配对给
$$
 \operatorname{inv}_v\bigl(x\cup Z_\pi(U)\bigr)=-\alpha_{v,T}(U,x).
$$
具体在 $n$ 层，以 $x_n(\mathrm{rec}(U_n))$ 在 $A_n$ 上的系数计算 $\alpha$；将 $[\,\pi\,]$ 链转换为 $[p]$ 链时，类坐标和生成点同时乘 $\beta^{-n}$，系数不变。负号取 Agboola 引理 5.6 和命题 6.1 的约定。Wiles 公式在任一真正的范数相容 $U$ 上给
$$
 \operatorname{inv}_v\bigl(x\cup Z_\pi(U)\bigr)
  =\log_{E_j,v}(x)
       \big(\psi_j^*(\pi)/p-1\big)\delta_{A}(U),\qquad
 \delta_A(U)=D\log\operatorname{Col}_{A}(U)(O).
$$
这里直接将范数系代入 (5.6) 的配对；对局部类的识别取投影公式。它无需从 Agboola 的单射 $\kappa^*$ 任意取逆。证明中所用的有限迹和符号也见该文 (5.17)–(5.20) 及命题 6.2 的证明。两个槽均在 $v$ 评价，对于以六次相似互认的形式群和微分各用其真标量。

[Agboola，§§4–7](https://web.math.ucsb.edu/~agboola/papers/bisi_math_ann_2011.pdf)。

### 33.3 共同的有限驯商及有系数的全迹

暂在实际点域定义两个族
$$
 M(S)=Z_\beta\big(e_{\tau^*}(L_0H)(B_n+S)\big),\qquad
 N(S)=Z_\pi\big(e_\tau(L_1H)(A_n+S)\big).
$$
两槽分别在 $E_0,E_1$ 的物理模型上。改变 $W_n$ 的生成元给相应 Tate 对偶基的反作用；因此上面的赋值是 $G_K$ 等变的。对 $u\in\mu_6$，用 $u^{-1}W_n$ 重写 $W_n+[u]S$。第一槽的物理权 $\bar u$ 与 $\iota_\beta(u^{-1})$ 相消，第二槽的物理权 $u$ 与 $\iota_\pi(u^{-1})$ 相消，故两族都沿 $\mu_6$ 轨不变。$K(S)/K(\mu_6 S)$ 的次数整除 $6$，$p>253$；限制及除以次数的余限制给各类在轨定义域上的规范下降。

两条物理曲线的有限 étale 商 $Y=E_j[7]/\mu_6$ 规范互认。任一六次相似的两种选择相差 $\mu_6$，在该商上给同一识别。$Y$ 由 $O$、两个轴轨和双本原部分 $Y^\times$ 组成；前三个是 $K$ 点，原几何纤维的重数依次为 $1,6,6$。非轴部按 $r=xy\in\mathbf F_7^\times$ 标，每个轨重 $6$。$G_K$ 在两个七坐标分开作用，物理 CM 乘标的两个本征值的乘积是 $\det E_j[7]=\chi_{\mathrm{cyc},7}$，故 $g(r)=\chi_{\mathrm{cyc},7}(g)r$。$\mathbf Q(\mu_7)$ 的唯一二次子域是 $\mathbf Q(\sqrt{-7})$，所以 $Y^\times=\operatorname{Spec}K(\mu_7)$。对每个 $t\in\mathbf F_7^\times$，在 $Y$ 上固定 $O$ 和两个轴轨，在 $Y^\times$ 上取自同构 $D_t\colon r\mapsto tr$。这是 $K$ 定义的，在几何标上正由 CRT 乘标 $(t,1)$ 实现。

将每个闭轨上 $M\cup D_t^*N$ 的余限制按其实际几何重数相加，记为 $\mathcal C_t$。以先前 $z^6=-7/36$、$\xi(g)=g(z)/z$ 及 $\iota_\pi$ 的约定，其系数是
$$
 T_\pi E_0\otimes T_\beta E_1\otimes\mathbf Q_p
        =\mathbf Q_p(1)\xi .
$$
两槽同时作二次扭后，$T_\pi E_3\otimes T_\beta E_4$ 给同一系数。固定 $\sqrt{-7}$ 的同一有向六次相似搬运两个模型；改变其符号同时改变两槽，Weil 杯保持。所选射线使 $v$ 在相关驯标域全裂。固定相容的系数线平凡化时，$\operatorname{inv}_v\operatorname{loc}_v\mathcal C_t$ 即 $49$ 个实际几何点的双读数和。

$\sum_t\nu(t)\mathcal C_t$ 是六个 $K$ 定义的对应迹的整线性组合。$O$ 和两轴项各因 $\sum_t\nu(t)=0$ 消去。双本原轨的正交公式给
$$
 \begin{aligned}
 \operatorname{inv}_v\operatorname{loc}_v\sum_t\nu(t)\mathcal C_t
   &=6\,\operatorname{inv}_v\!\left(
       \sum_r\nu(r)M(r,1)\ \cup\ \sum_r\nu(r)N(r,1)\right)\\
   &=\frac16\,\operatorname{inv}_v\!\left(
        Z_\beta(e_{\tau^*}QL_0H)\ \cup\ Z_\pi(e_\tau QL_1H)\right).
 \end{aligned}
$$
各个径向和经 $K(\mu_7)/K$ 的真实二次幂等落到 $\nu(\chi_{\mathrm{cyc},7})=\chi_{-7}=\xi^3$ 扭转的槽；两扭在杯的系数里抵消。$Q$ 在零频及非零轴频为零，在斜向频的乘子是 $7\nu(l)$。因此在包括全部频率的整群环中 $QL_0=7L_3$、$QL_1=7L_4$。上式等于
$$
 \frac{49}{6}\,
 \operatorname{inv}_v\bigl(
       Z_\beta(e_{\tau^*}L_3H)\ \cup\ Z_\pi(e_\tau L_4H)\bigr).
$$
右边第一槽由 §33.1、Agboola (7.3),(7.5) 及 Rubin 的秩一公式给出非零的同 $v$ 形式对数：$\mathcal L_v(\psi_3^*)=\Omega_{3,v}^{-1}\log_{E_3,v}(P)^2$ 模 $K^\times$，其中 $P$ 为无限阶点。第二槽的同 $v$ 对偶指数为非零，因为 $\delta_A(e_\tau L_4H)$ 是 $E_4$ 原源已证的非零一阶 CW，且 $\psi_4^*(\pi)/p-1\ne0$。两槽的局部线由同一相似识别，局部 Tate 对偶给此杯非零。故至少一个 $\mathcal C_t$ 在这个完成的真实有系数局部化非零。这里对秩一对数只主张在 $\mathbf Q_p$ 非零。

[Bertolini–Darmon–Prasanna，定理 1 及 Rubin 原秩一公式](https://sites.lsa.umich.edu/kartikp/wp-content/uploads/sites/1326/2024/07/BDP2.pdf)。[Agboola，命题 6.2、定理 7.1](https://web.math.ucsb.edu/~agboola/papers/bisi_math_ann_2011.pdf)。

原 $E_{63}$ 坏条件已给原点上原 Iwasawa 类的高阶消失。上式的非零位于 $Y^\times$ 的二次径向分量；尚须从同一坏条件比较 $T^{-2}$ 派生原类与该完整分量。

## 34. 两个十八点范数、反变扩张及原全局不提升障碍

令 $K=\mathbf Q(\sqrt{-3})$、$K'=\mathbf Q(\sqrt{-7})$、$F=KK'$，$\sigma$ 生成 $\operatorname{Gal}(F/K)$，$\epsilon=\chi_{-7}|_{G_K}$。记 $E=E_{63},E'=E^{(-7)}$，在 $\pi\equiv1\bmod252\mathcal O_K$ 的射线取 $v\mid\pi$，$p=N\pi>253$。以下 $T_*$ 是沿 $\beta=\bar\pi$ 塔、在 $\psi^*$ 处的扭后增广生成元 $\psi^*(\gamma)^{-1}\gamma-1$。各个塔单位的有限层、外嵌入和同 $v$ 的 Tate 槽按 §§30–33。$s$ 表示 $E/\mathbf Q$ 的有理 $p$-Selmer 维数。

### 34.1. 真正的三次范数

在 §33 的 $Y^\times=\operatorname{Spec}K(\mu_7)$ 上，保留同一物理 $E$ 的两个原源 $V^-=L_5\bar H$、$V^+=L_1H$。取 $M(S)=e_{\tau^*}V^-(B_n+S)$，$N(S)=e_\tau V^+(A_n+S)$，两塔相容。$M_o=M(O)$、$N_o=N(O)$。$M'_o,N'_o$ 表示 $E'$ 的相应原点范数系；由所选射线，$F$ 的两个 $v$ 完成都可按相同的相似和生成元读取。沿 $\operatorname{Gal}(K(\mu_7)/F)$ 取除以 $3$ 的真实余范数，得到定义在 $F$ 的两支共轭系
$$
 M_\pm=\frac1{18}\sum_{\nu(xy)=\pm1}M(x,y)
        =\frac{M_o\pm7M'_o}{36},\qquad
 N_\pm=\frac1{18}\sum_{\nu(xy)=\pm1}N(x,y)
        =\frac{N_o\pm7N'_o}{36}.
$$
确实各 $r=xy$ 轨的六项相同，$\sum_rM(r,1)=M_o/6$ 来自两原坐标轴的全范数，$\sum_r\nu(r)M(r,1)=7M'_o/6$ 由 $QL_5=7L_2$。$N$ 的两式同理由 $QL_1=7L_4$ 给出。这个有限标记等式对每一层成立，含原来的全部分点。

若原正支的全域单轴条件给 $M_o$ 在本 $\pi$ 半局部反向塔中可被 $T_*$ 整除，则两支 $M_\pm$ 在同处均可除以 $T_*$。对原全 Sha 坏条件，这一较弱的一阶结论也直接来自其全局原 Tate 特化为零：原有限系数截断向一变量完备化的首格给全局特化零，继而局部化。反向未分歧单位的 (7.3)、(7.5) 或 $H^1_{\rm Iw}$ 在一变量增广下的长正合列给相应的有理一阶整除。具体地，$H^1_{\rm Iw}/T_*H^1_{\rm Iw}$ 向扭后普通 $H^1$ 单射；在反向未分歧轴，规范单位子模的可能估值部分的逆极限为零，因为分解群的 $p$-次未分歧范数在估值上乘 $p$。可逐个有限初始陪集取直和。这里 Frobenius 的 $p$ 部分开：其单位标 $\beta$ 不可能为根单位，因为 $\beta$ 的复绝对值为 $\sqrt p$。$M'_o$ 在本处恰可除一次，见 §31。该局部模无 $T_*$ 挠，故上述除法在取三次范数之后可逐支实施。它只需要原单轴零阶特化作起点。

取 $B_v(U,N)=\operatorname{inv}_v(Z_\beta(U)\cup Z_\pi(N))$，按 §33 保持 Igusa 周期、完整未分歧陪集和 Wiles 因子。$\delta(N_o)=0$ 由 $E$ 的秩至少二，而 $\delta(N'_o)\ne0$。于是两处之和在同一 $K_v$ 中为
$$
 B_v(M_+/T_*,N_+)+B_v(M_-/T_*,N_-)
       =\frac{98}{36^2}\, B_v(M'_o/T_*,N'_o)\ne0.
$$
其中 $\log_v Z_\beta(M'_o/T_*)\ne0$ 是 §31 的精确对向一阶导数，$\exp_v^*Z_\pi(N'_o)\ne0$ 是该秩零曲线的正向读数。分别把这两个因子写作全域的 $T_*^{-1}$ 类并无依据。

### 34.2. 为什么反向半系的非零分量没有全局松弛类原像

取 $V=T_\pi E\otimes\mathbf Q_p$、$V'=V\epsilon$，$\Sigma$ 含 $p$ 上两处、坏处和无穷处。两曲在 $\ell\ne p$ 均潜在良约化。通过有限扩张取得良约化，Frobenius 的复绝对值为 $\sqrt{N\ell}$，因此两曲的 CM Tate 线和其 Tate 对偶均无当地不变量。有理局部 Euler 数及对偶性遂给 $H^1(K_\ell,V)=H^1(K_\ell,V')=0$。在 $\pi$ 处 $V$ 是形式 Tate 线，$H^1=H^1_f$ 一维；在 $\beta$ 处 $H^1$ 一维而 $H^1_f=0$。$V'$ 相同，因为两处的有限二次扭均平凡。

对 $V$，对偶侧的真实 Mordell–Weil 点在 $\beta$ 上的 $H^1_f(K_\beta,V^\vee(1))$ 非零，故张满该线。全局任一松弛类与它局部互反，除 $\beta$ 外各处有限条件正交，所以该类在 $\beta$ 的像为零。由此 $H^1(G_{K,\Sigma},V)=H^1_f(K,V)$ 维 $s$，其 $\pi$ 处的像是一维，$H^2$ 的维数为 $s-1$。最后一个维数来自 $H^0=0$ 和全局 Euler 数 $-1$。

$E'$ 的解析秩零给 $H^1_f(K,V')=H^1_f(K,(V')^\vee(1))=0$。在 Poitou–Tate 序列中，$H^1$ 的严格对偶核因而为零，非阿基米德各处 $H^2$ 亦为零，从而 $H^2(G_{K,\Sigma},V')=0$，Euler 数给 $H^1(G_{K,\Sigma},V')$ 一维。Agboola 的规范类 $s_\pi'$ 在 $\pi$ 处严格零，在 $\beta$ 处有非零对偶指数，这是交换两普通位的定理 8.3。它生成此一维全局松弛群。因此每个全局 $V'$ 松弛类在 $\pi$ 的局部化均为零。[Agboola，定理 8.3](https://web.math.ucsb.edu/~agboola/papers/bisi_math_ann_2011.pdf)。

应用 $F/K$ 的两个真实幂等，则 $H^1(G_{F,\Sigma_F},V)$ 在两个 $v$ 上方的局部化，在规范的 $\sigma$ 识别下只含对角分量。上节 $M_\pm/T_*$ 的反对角差为 $(7/18)M'_o/T_*$，具有非零当地对数。故这一对局部值没有单个全域松弛类原像。该结论精确标出局部半范数除法的障碍。

### 34.3. 由另一个虚二次域得到的实际一阶方向

$p$ 在 $K'$ 分裂，$K'$ 的单位有限，类数为一。类域论给 $K'$ 的反圆分 $\mathbf Z_p$ 扩张。其加性角色在两个 $p$ 地的主单位上取相反斜率，选择 Artin 的方向及整体非零尺度后可写为 $\log_pu$ 和 $-\log_pu$。例如对与 $p$ 互素的主理想 $(a)$ 取 $\log_p(\iota(a)/\iota(\bar a))$，单位 $\{\pm1\}$ 对其无影响。将该角色沿 $N_{F/K'}$ 拉回为 $\ell$。$F$ 的四个 $p$ 地对每个 $K'$ 嵌入各有两个，局部斜率随嵌入取 $+1,-1$，$\sigma\ell=-\ell$。用限制与次数二的膨胀限制，可等价看成
$$
 \ell\in H^1(G_{K,\Sigma},\mathbf Q_p\epsilon).
$$
$F$ 上的这个反变塔在 $K$ 上的群为 $\mathbf Z_p\rtimes\langle\sigma\rangle$，$\sigma$ 作用取逆。$p$ 奇，整个 $\mathbf Z_p$ 在换位子里，故原 $K$ 上阿贝尔 CM 射线塔不能提供这条新变量的 Robert 单位。

在 $F$ 上把该反变塔和原来的 $\pi,\beta$ 两塔合成。它们的无限交为零，因为 $F/K$ 在前者作用 $-1$、在后者作用 $+1$。在有理增广的形式邻域以 $X,Y$ 为原两变量、$W=\log[\gamma']/\log\chi'(\gamma')$ 为反变线性坐标（$\chi'(\gamma')$ 为所选 $1+p\mathbf Z_p$ 坐标）；$\sigma W=-W$。用系数变形 $g\mapsto(1+W\ell(g))$ 规定 Bockstein 的符号，则模 $W^2$ 后的边界是 $\ell$ 左杯。它交换两个 $\sigma$ 特征。正向 $H^1(K,V)\to H^2(K,V')$ 恒零，唯一可能存活的反向边界是
$$
 s_\pi'\longmapsto \ell\cup s_\pi'\ \in H^2(G_{K,\Sigma},V).
$$
取真松弛全局 Iwasawa 上同调复形在这三个变量的有理完备化。闭点上 $H^0=H^3=0$，上面已计各特征维数；有限阶二幂等在特征零下可分裂，在完备局部环中等变选择最小两项自由模型。其源有 $s$ 个正列和一个负列，靶有 $s-1$ 个正行。矩阵因此形如
$$
 \left[\,D_+(X,Y,W^2)\ \ \ W b_-(X,Y,W^2)\,\right].
$$
在 $W$ 的一次项，最后一列是 $s_\pi'$ 到上述杯积的矩阵。全 $F$ 复形的 Euler 秩为二，行列式的原生元位于二次外积。前节非零的对角双线性读数和此次反变杯积的关系仍待证明。尤其尚无该反变杯积非零或受原点 $T^{-2}$ 派生量控制的结论。

## 35. 两个 CM 域的权一尖点、实际三变量系数及四分支首阶式

取 $K=\mathbf Q(\delta)$、$\delta^2=-3$、$\delta=1+2\omega$、$\kappa=2-\delta$、$K'=\mathbf Q(\sqrt{-7})$、$F=KK'$。令 $E=E_{63}$、$E'=E^{(-7)}=E_{-21609}$；每个正整数下标表示曲线 $y^2=x^3+b$。固定 $p=N\pi>253$、$\pi\equiv1\bmod252\mathcal O_K$ 的度一射线，用同一嵌入 $\overline{\mathbf Q}\hookrightarrow\overline{\mathbf Q}_p$。这使 $p$ 在 $F$ 中全裂。下面的 $p$ 进对数取 $\log_p p=0$。

### 35.1. 同一权一尖形式的两种本原诱导

令 $A=\delta\kappa=5+4\omega$，$\bar A=-\delta\bar\kappa$。$\kappa,\bar\kappa$ 处的奇估值分别见证两者在 $K^\times/K^{\times2}$ 中独立，且 $A\bar A=21$。令 $M=K(\sqrt A,\sqrt{\bar A})$，$a$ 仅改变 $\sqrt A$ 的符号，$c$ 是交换两平方根的复共轭，则 $\operatorname{Gal}(M/\mathbf Q)=D_4$。取 $\sqrt{-7}=\sqrt A\sqrt{\bar A}/\delta$。$d=ac$ 固定 $\sqrt{-7}$，$d^2$ 改变两平方根的符号，故 $G(M/K')=\langle d\rangle$ 循环四阶。令 $\lambda$ 为 $K(\sqrt A)/K$ 的二次角色、$\iota(d)=i$。有
$$
 \rho=\operatorname{Ind}_{K}^{\mathbf Q}\lambda
       \simeq\operatorname{Ind}_{K'}^{\mathbf Q}\iota,\qquad
 \lambda\lambda^c=\chi_{-7}|_K,\quad
 \iota^2=\chi_K|_{K'},\quad\det\rho=\chi_{-7}.
$$
具体在基 $e_1,e_2=ce_1$ 中 $a=\operatorname{diag}(-1,1)$，$c$ 交换基，$d$ 为矩阵 $\bigl(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\bigr)$，$d$ 的两特征线为 $\langle e_1\pm i e_2\rangle$。这些数据也直接给 $\operatorname{End}\rho=1\oplus\chi_K\oplus\chi_{-7}\oplus\chi_{21}$。

$A\equiv1\bmod4$ 使二次扩张在 $2$ 上不分歧（使用整元 $(1+\sqrt A)/2$）；其余有限素只有 $\delta,\kappa$ 的奇估值，均为驯二次分歧。$\lambda$ 的导子恰是 $\delta\kappa$，因此 $\rho$ 的绝对 Artin 导子为 $3\cdot21=63$。在 $K'$ 诱导，这强制 $\iota$ 的导子范数为 $9$；$3$ 在 $K'$ 惰性，故此导子为 $(3)$。共同本原权一特征形式是
$$
 g_0=\theta_K(\lambda)=\theta_{K'}(\iota)=\eta(3z)\eta(21z).
$$
最后一式可直接用 eta 商判据：$3+21=63/3+63/21=24$，权为 $1$，角色 $(\frac{-63}{\,\cdot\,})=\chi_{-7}$，每个尖点的阶正。$\Gamma_0(63)$ 的指标 $96$，Sturm 界为 $8$。$2,5$ 在 $K$ 惰性，$3$ 的唯一素在 $\lambda$ 导子中，$a_4=-\chi_{-7}(2)=-1$。$7$ 只有 $\bar\kappa$ 项，$A\bmod\bar\kappa=-1$ 为非平方，故 $a_7=-1$；乘法性给 $a_6=a_8=0$。两式到 $q^8$ 均为 $q-q^4-q^7$。

### 35.2. 权二搭档、三处本原因子与实际反对角变形

令 $\psi=\psi_{63}$ 为 $E/K$ 的一型 Hecke 角色（对好素理想用算术 Frobenius 的 Tate 本征值），置 $f=\theta_K(\psi\lambda)$。原 $\psi$ 的导子为 $252\mathcal O_K$。在 $\delta$ 上 $\psi$ 的导子指数为 $4$，乘导子指数 $1$ 的二次角色后不变；在 $\kappa$ 上本原六次乘二次得非平凡三次，在 $\bar\kappa$ 上本原六次不变，$2$ 上无新分歧。因此 $f$ 水平为 $3\cdot252^2=190512$，Nebentypus 为 $\chi_{21}$，因 $\lambda|_{\mathbf A^\times_\mathbf Q}=\chi_K\det\rho$。在取算术 Frobenius 的系数规范中，张量诱导给
$$
 V_f\otimes\rho=\operatorname{Ind}_K^\mathbf Q(\psi)
       \oplus \operatorname{Ind}_K^\mathbf Q(\psi\chi_{-7})
       =V_pE\oplus V_pE'.
$$
这也适用于 KLZ 的 $M(f)^*\otimes M(g)^*$ 在 $j=0$ 的 Tate 规范，其中 $f$ 的未分歧商在算术 Frobenius 取 $U_p(f)$，且 $\rho$ 自对偶；整体同时取共轭不改变两个曲线分量。对 $\ell=2,3,7$，两曲在每个 CM 惯性分量均有非平凡驯或野角色，在 $3$ 处可先限制到 $K_\delta$，故上述直和的 $I_\ell$ 不变量为 $0$，三个本原 Euler 因子均为 $1$。同样 $a_{\ell^r}(f)=0$ 对 $r>0$ 和这三个素数成立（每个可能理想都含导子素）；故 KLZ 的非本原 Dirichlet 系数定义在这些位置亦无多余 Euler 项。沿两域的权变形仅变 $p$ 上角色，限制到这些惯性群的表示不变。

在 $K'$ 分支给 $\iota$ 乘实际单边普通角色 $\Theta_s$，$s=k-1$ 是权参数；另一个分支的有限角色为 $\iota^{-1}$。限制到 $G_F$，$\lambda,\iota,\iota^{-1}$ 均是 $G(M/F)=\langle d^2\rangle$ 的非平凡二次角色。因此两种乘积均为 $1$。两个二次子群只有一个双陪集，Mackey 给两次真正的系数同构
$$
 V_f\otimes\operatorname{Ind}_{K'}^\mathbf Q(\iota^{\pm1}\Theta_s)
  \simeq \operatorname{Ind}_{F}^\mathbf Q(\psi|_{G_F}\Theta_s|_{G_F}).
$$
在 KLZ 的 cyclotomic 变量同时乘 $\langle\chi_{\rm cyc}\rangle^{-s/2}$（取平凡有限角）。实际单边角色满足 $\Theta_s\Theta_s^c=\langle\chi_{\rm cyc}\rangle^s$，于是剩余变形为 $\Theta_s/\langle\chi_{\rm cyc}\rangle^{s/2}$，正是从 $K'$ 反圆分塔拉回 $F$ 的角色。用相反互反约定时需将本行两个可变角色同时反取。Lamplugh 的三变量 Selmer 上界另有 Hyp(A) 中对 $F/K$ 共轭不等的假设；本底角色从 $K$ 降下，不满足这项。这里使用了张量的诱导等式。

[Lamplugh，Hyp(A) 与定理 1.1](https://arxiv.org/pdf/1611.05702)。[Kings–Loeffler–Zerbes，§§7–8](https://arxiv.org/pdf/1503.02888)。

### 35.3. 四分支与全部 Fourier 首阶

$p$ 在 $F$ 中全裂，故 $\rho(\operatorname{Frob}_p)=\alpha I$，$\alpha=\pm1$。四条实际普通 CM 分支的共同 $p$ 稳定化是 $g_\alpha(z)=g_0(z)-\alpha g_0(pz)$。固定 $C=K$ 或 $K'$ 的一个 $p$ 位。记 $G_{\theta,C}(s)$ 为在这一 CM 型上随权变化且在 $s=0$ 有限角色为 $\theta$ 的 Hida theta 族；四个 $\theta$ 为 $\lambda,\lambda^c,\iota,\iota^{-1}$。两域类数均为 $1$。对与所选 $p$ 素互素的理想 $\mathfrak b=(b)$，用 $\theta(\mathfrak b)\langle b\rangle^s$，选定 $p$ 嵌入下 $b$ 为单位，变更生成元的根单位被 $\langle\cdot\rangle$ 消去。有限角色在非本原理想处延零。这给出族的全部 Fourier 系数，其整数权在 $s\equiv0\bmod(p-1)$ 与相应单边稳定化的经典 theta 级数相合。四个物理普通线为 $\langle e_1\rangle,\langle e_2\rangle,\langle e_1+i e_2\rangle,\langle e_1-i e_2\rangle$，取另外的实质相同 Tate 对偶规范仅交换各对中的标记。Betina–Dimitrov 对 Klein 型证明四条皆为不同分支，完成局部代数为四个权环沿剩余域的纤维积。

若 $p\nmid n$，将同范数的理想换为 $\bar{\mathfrak b}$，得到每对共轭分支的导数半和
$$
 \tfrac12\big(a_n'(G_{\theta,C})+a_n'(G_{\theta^c,C})\big)
       =\tfrac12\log_p(n)a_n(g_0).
$$
有 $\log b+\log\bar b=\log n$；含 $3,7$ 的理想将导子和角色同时共轭，故亦成立。对 $n$ 与 $p$ 互素、$r\ge1$，选 $\beta_C$ 生成另一个在给定嵌入为单位的 $p$ 素。每条分支都有
$$
 a_{p^rn}(G_{\theta,C}(s))
       =(\alpha\langle\beta_C\rangle^s)^r a_n(G_{\theta,C}(s)).
$$
$\beta_C$ 的 $p$ 进对数与生成元选择无关。相减两域平均得 $r\alpha^r\log_p(\beta_K/\beta_{K'})a_n(g_0)$。在未稳定化 $g_0$ 中 $a_{p^{r-1}}=r\alpha^{r-1}$，因此有完整的 $q$ 级数恒等
$$
 \tfrac12\big(G_{\lambda,K}'+G_{\lambda^c,K}'
       -G_{\iota,K'}'-G_{\iota^{-1},K'}'\big)
       =\alpha\log_p(\beta_K/\beta_{K'})g_0(pz).
$$
在 $F$ 中 $(\beta_K)$ 和 $(\beta_{K'})$ 各由两个不同素组成，两对子集恰相交一个素。故两者的商非根单位，但在所选 $p$ 嵌入为单位；有限 $p$ 进域上单位的对数之核是其根单位，故上式标量对这些 $p$ 全非零。此项是未稳定化 $g_0$ 的 $p$-old 广义特征方向。另一方面 $K'$ 两分支的比对所有与 $3$ 互素的指标都是扭 $\chi_K$，因为 $\iota^2=\chi_K|_{K'}$。$f$ 的 Fourier 系数被此扭固定，含 $3$ 的系数又全零，故逐 $n$ 有
$$
 a_n(f)\big(a_n(G_{\iota,K'}(s))-a_n(G_{\iota^{-1},K'}(s))\big)=0 .
$$
这是 $f$-主导的 Dirichlet 系数检验。共轭分支的局部普通线仍然不同。

[Betina–Dimitrov，导言的双 CM 四分支专例，§4.2 与命题 5.4](https://arxiv.org/pdf/1907.09422)。[同作者，§§2.2、2.6、3.1](https://www.numdam.org/item/10.5802/jtnb.1176.pdf)。

## 36. 权一双 CM 节点的真实重数二 Beilinson–Flach 特化

沿用 §35.1–35.3 的 $f,g_0,K,K',F,E,E'$ 和物理标记。令 $k=\overline{\mathbf Q}_p$，$A=k[[s]]$，$s=k_{\rm wt}-1$ 是四条分支的同一权坐标，下面的普通 Hecke 完成均在特征零。以 $X$ 表示另一个圆分变量，其原点为 KLZ 的 $\mathbf j=0$、平凡有限角色。

### 36.1. 四个实际投影与 Ohta 模的中央普通线

双 CM 节点的反圆分角色 $\lambda/\lambda^c=\chi_{-7}|_K$ 对应双二次域 $F/\mathbf Q$，$p$ 在其中全裂。Betina–Dimitrov 的 Klein 型专例给完成 Hecke 代数
$$
 T=\{(b_1,b_2,b_3,b_4)\in A^4:b_1(0)=b_2(0)=b_3(0)=b_4(0)\},
 \qquad \mathfrak m=sA^4 .
$$
$\rho\bmod p$ 绝对不可约，因为 $p>253$，且一反射的两个异特征线被另一反射交换。在 KLZ 的 $\mathbf Z_p(1)$ 系数规范，以 $\mathcal H$ 记 $g_\alpha$ 处的普通中间上同调。Ohta 的短正合列给
$$
 0\to T\to\mathcal H\to T^\vee=\operatorname{Hom}_A(T,A)\to0.
$$
这里采用 KLZ 定理 7.2.3(ii)–(v) 对应的实际角色。$\mathcal F^-$ 在算术 Frobenius 取 $U'_p$，不分歧，其 $A$-模是 $T^\vee$；$\mathcal F^+$ 的角色为 $\chi_{\rm cyc}^{1+\mathbf k'}\operatorname{unr}(\langle p^{-1}\rangle_N/U'_p)$。KLZ 的自伴完美 $A$-配对将 $\mathcal F^+$ 的无角色系数识别为 $\operatorname{Hom}_A(T^\vee,A)=T$，用到了 $T$ 在 $A$ 上有限自由。与 BMP 的普通 étale 模 (63) 比较要变换系数：KLZ 在 $Y_1(N)$ 用阶 $N$ 点而非 $\mu_N$ 嵌入，并用 $\mathbf Z_p(1)$；其定理证明给整体 Tate/diamond 扭 $\chi_{\rm cyc}^{1+\mathbf k'}\varepsilon_N$，其中 $\varepsilon_N$ 是模 $N$ 圆分作用后接 $d\mapsto\langle d^{-1}\rangle_N$。因此 BMP 未分歧子上的说法不直接移作 KLZ 的子。权一 $\mathbf k'=-1$ 时 $\chi_g(p)=1$ 且 $\alpha^{-1}=\alpha$，两当地角色在本点都取 $\alpha$。每个 KLZ 分支的 $\mathcal F^+$ 仍由其泛权的分歧 CM 线选定：对泛权诱导的两个 CM 特征，取在该分支沿权改变惯性的那个；在另一域的诱导基也用相同规则。下面的四线按这些几何线标号，同时反取对偶或改基时须同步交换标号。使用 BMP §7 的是其特征零局部代数及重数二的证明，$\mathcal F^\pm$ 的角色取自上述 KLZ 定理。由坐标乘积的和配对，
$$
 T^\vee=\{(h_1/s,h_2/s,h_3/s,h_4/s):h_j\in A,\ \sum_j h_j(0)=0\}.
$$
确实，在 $T$ 内逐项测试 $sA$，再测试常元 $(1,1,1,1)$ 即可。$\mathfrak mT^\vee=A^4$，故 $T^\vee/\mathfrak mT^\vee$ 是 $k^4$ 中的三维零和超平面。$\mathcal H_0=\mathcal H/\mathfrak m\mathcal H$ 的维数为 $3$ 或 $4$。Galois 作用满足 $\rho$ 的度二特征多项式，Boston–Lenstra–Ribet 对绝对不可约 $\rho$ 的定理给 $\mathcal H_0=\rho\otimes P$，其中 $P$ 为平凡重数空间。故总维数为 $4$，$\dim P=2$，左槽生成元的像 $v$ 非零，且张成残数总映射的核。这里是 Betina–Maksoud–Pozzi §7 的证明，所需的四叉代数已由 Klein 专例给定。

对每个分支取 $\mathcal H_j=(\mathcal H\otimes_{T,j}A)/\mathrm{tors}$。较高经典权的重数一及普通控制给泛秩二，泛表示是相应 theta 族的诱导表示，由各好素迹和密的经典点决定。该 DVR 稳定格模 $s$ 的半单化为绝对不可约 $\rho$，故其中心本身不可约。$\mathcal H\to\mathcal H_j$ 满射，所以中心上的投影形如 $1_\rho\otimes\ell_j$，$\ell_j\in P^\vee$ 非零，与物理 $\rho$ 的同构暂允许非零常数。$s\operatorname{pr}_j$ 将 $T^\vee$ 映满 $A$，从而 $\mathcal H_j\to A$ 也满。其核是该 CM 分支的饱和普通线，因为泛点上是 $\mathcal F^+$ 而商无挠。在显式诱导格中两当地角色分开，故此线在中心即 §35.3 的普通线。两个同一泛表示的稳定格若有绝对不可约剩余，则仅差齐次标量：相乘适当的 $s$ 幂使一个包含于另一个且模 $s$ 像非零，剩余不可约与 Nakayama 给相等。

因此四个实际残数行形如 $\nu_j\otimes\ell_j$，$\nu_j\in\rho^\vee$ 的核分别是四条不同的普通线；其总像为零和三平面。若 $v=e\otimes x$ 的张量秩为一，则至多一个 $\nu_j(e)=0$，其余至少三个 $\ell_j$ 均在 $x^\perp$。将唯一残数关系 $\sum_j\nu_j\otimes\ell_j=0$ 投到 $P^\vee/x^\perp$，知第四个 $\ell_j$ 也在 $x^\perp$，使总秩至多 $2$，矛盾。故 $v$ 给同构 $P^\vee\to\rho$。用此同构写 $\mathcal H_0=\operatorname{End}(\rho)$，$v$ 为恒等。在各分支固定唯一的相对标量，使 $v$ 的像分别为
$$
 u_1=e_1,\quad u_2=e_2,\quad u_3=e_1+i e_2,\quad u_4=e_1-i e_2 .
$$
四个中心投影就是 $Z\mapsto Zu_j$。取 $\det(e_1,e_2)=1$；存在同一个 $C\in k^\times$，使真实 $s\operatorname{pr}_j(T^\vee)$ 的残数为
$$
 \operatorname{res}_j(Z)=C c_j\det(u_j,Zu_j),\qquad
 (c_1,c_2,c_3,c_4)=(-2,2,1,1).
$$
每行必为所列行的倍数，且 $\sum_j\operatorname{res}_j=0$；唯一二次关系为 $-2e_1^2+2e_2^2+(e_1+i e_2)^2+(e_1-i e_2)^2=0$。$C$ 随 Ohta 同构及 $v$ 的共同选择变化。

[Betina–Dimitrov，导言及 §4.2](https://arxiv.org/pdf/1907.09422)。[Betina–Maksoud–Pozzi，定理 7.1 及推论 7.2、7.3 的证明](https://arxiv.org/pdf/2502.00876)。[Kings–Loeffler–Zerbes，定理 7.2.3](https://arxiv.org/pdf/1503.02888)。

### 36.2. 全圆分局部条件及两份通常 Selmer 类

取 $c>1$ 与 $6pN_fN_g$ 互素，$m=1$。KLZ 定义 8.1.1 先在全普通 Hecke 模构造 $\ {}_c\mathrm{BF}$；命题 8.1.7 将 $f$ 槽投到未分歧商后的局部类置于 $\mathcal F_f^-\otimes\mathcal F_g^+$。这两步先于权一重数一假设。特化 $f$ 至权二、$g$ 至 $\mathcal H_0$，保留 $X$，得到实际全域类
$$
 z\in H^1(\mathbf Q,(V_pE\oplus V_pE')\otimes P\otimes\Lambda_{\rm cyc}^{\#}),
$$
其中仅允许在 $2,3,7,p$ 分歧；$\#$ 指 KLZ 的通用逆圆分角色，系数已延至 $k$。全 $X$ 轴上四个分支像严格为 $z_1,z_2,z_1+i z_2,z_1-i z_2$，其中 $z_1,z_2$ 是前两真投影。设 $\sigma$ 为在同一 $\mathbf Q_p$ 将 $f$ 槽映到 $\mathcal F_f^-$ 的局部映射。固定 $f$ 的基使 $f^-$ 来自 $K$ 的第二角色，则 §35.2 给 $f^-\otimes e_1$ 位于 $E'$，$f^-\otimes e_2$ 位于 $E$。由 KLZ，$\sigma(z)$ 来自 $f^-\otimes kv\otimes\Lambda_{\rm cyc}^\#$。用所定框在同一完成辨认两未分歧线，有
$$
 \sigma(z_{1,E})=\sigma(z_{2,E'})=0,\qquad
 \sigma(z_{1,E'})=\sigma(z_{2,E})=C_{\rm cyc}
$$
为同一个完整圆分局部类。交换物理 $f$ 基时须同步交换标记。

$X=0$ 时，$E(\mathbf Q)$ 的无限阶点在 $p$ 的 Kummer 张量非零，因为当地对数的核仅为挠点。$H^1_f(\mathbf Q_p,V_pE)$ 维数为一。任一全域 $E$ 类与此点的总 Tate 符号为零，而在 $\ell\ne p$ 的点 Kummer 张量为零，因为 $E(\mathbf Q_\ell)^{\wedge p}\otimes\mathbf Q_p=0$。故该全域类在 $p$ 与整条有限线正交，亦在有限线。对普通 CM 分裂，$H^1_f$ 正是投到未分歧槽的核，因单位根 $u\ne1$。故 $C_{\rm cyc}(0)=0$，两份 $E'$ 的原点分量也在 $p$ 有限。在 $\ell\ne p$，$H^0(\mathbf Q_\ell,V_pE')=H^0(\mathbf Q_\ell,V_pE'^*(1))=0$，因当地 $p$ 初级挠有限；局部 Euler 特征数使 $H^1(\mathbf Q_\ell,V_pE')=0$。所以这两个 $E'$ 分量均属于通常 Selmer，而 $L(E',1)/\Omega^+=4$ 和秩零定理使该 Selmer 张量为零。原点的真实大类因而取值于 $H^1_f(\mathbf Q,V_pE)\otimes P$。本式尚不决定这两份 $E$ 类的非零性。

### 36.3. 权二主导的大对数带原 $E$ 的全因子

记 $L_p(E,\chi)$ 为普通 MSD 分布，采用
$$
 L_p(E,\chi)=G(\chi)u^{-r}L(E,\chi^{-1},1)/\Omega_E^{\chi(-1)}
$$
对原始 $p^r$ 非平凡角色的周期规范；在 $1$ 补 $(1-u^{-1})^2$。取 $\Omega^-$ 的传统复周期，或同时在规范常数中搬运它的相位。$E,E'$ 的共同单位根为 $u$，$f$ 根为 $\alpha_f=\alpha u,\beta_f=\alpha p/u$，$g$ 有重复根 $\alpha$，$\alpha^2=1$。将 $r_{\rm wt}=2,r'_{\rm wt}=1,s_{\rm crit}=1$ 代 KLZ 定理 2.7.4，任一原始 $p^r$ 非平凡角色的有限乘子为 $G(\chi)^2u^{-2r}$，平凡角色则取 $(1-u^{-1})^4$。在 $2,3,7$ 的原 Euler 比由 §35.2 为 $1$。因此在固定符号 $\epsilon$ 的全圆分角上，
$$
 L_p(f,g,1+\chi)=
 \frac{\Omega_E^\epsilon\Omega_{E'}^\epsilon}
 {-8i\pi_{\mathbf R}^2\langle f,f\rangle_{N_f}
   (1-u^{-2})(1-p/u^2)}
 L_p(E,\chi)L_p(E',\chi) .
$$
其中 $\pi_{\mathbf R}$ 为圆周率，复周期比按上述插值搬到研究 $p$ 的代数系数域；两个分母均非零，因为普通 $u$ 为 $p$ 进单位且 $u\ne\pm1$。周期比的代数性也可在同符号上用 Rohrlich 的同时非零圆分扭值和三份代数插值求商；有限圆分特征的测度唯一性给整轴恒等。KLZ 定理 7.7.2 在第二个形式为经典权一时仍给此 $f$-主导插值。权二 $\eta_f$ 与权一 $\omega_{\mathbf g}$ 的 Ohta 大配对由其定理 10.2.2 在全模给
$$
 \langle\mathcal L(\ {}_c\mathrm{BF}),\eta_f\otimes\omega_{\mathbf g}\rangle
 =\lambda_{N_f}(f)^{-1}(-1)^{1+\mathbf j}
   (c^2-c^{1+2\mathbf j}\varepsilon_f(c)^{-1}\varepsilon_g(c)^{-1})
       L_p(f,g,1+\mathbf j).
$$
此处 $\mathbf k=0,\mathbf k'=-1$；$\omega_{\mathbf g}$ 在 $\mathcal F_g^+$ 的真实 Ohta 读数由 KLZ 命题 10.1.1 为同构。比如取 $c=253$，其与 $6pN_fN_g$ 互素，$\varepsilon_f(c)\varepsilon_g(c)=1$，括号在原点为 $c^2-c\ne0$。故 $C_{\rm cyc}$ 的大对数保留整个 $L_p(E,X)$ 因子。$E'$ 的原秩零对偶指数单独不能决定任一混合分支的一阶局部读数。

[KLZ，定理 2.7.4、7.7.2、10.2.2 及命题 8.1.7](https://arxiv.org/pdf/1503.02888)。

在 $K'$ 分支与原额外反圆分方向的匹配由 §35.2 给出。该方向的派生全域类和原 $E$ 的 $T^{-2}$ Robert 类之间仍需证明比较；§36.1 中的 $g$-主导留数规定四个实际局部系数的相对常数。

## 37. 同一反圆分 Euler 类的两条普通实现与 $W$-除法

沿用 §35–36。令 $h=\chi_K$，用 $p$ 普通、残余绝对不可约的 CM 族通过 $f$，两条 $K'$ 族为 $\mathbf g_+,\mathbf g_-$，取有限角色 $\iota,\iota^{-1}$，相同单边普通型。保留通用圆分变量，并同时以其平方根去掉 $K'$ 单边变形的范数部分（有限角固定不变）。$\mathcal O$ 取包含所需有限角色、$i$ 及两曲物理标点相似的有限扩张整环，$k_0=\operatorname{Frac}\mathcal O$。以下结论在
$$
 R=(\mathcal O[[W,X]]_{(W,X)})^{\wedge}\simeq k_0[[W,X]]
$$
成立；在需要比较周期时可再扩系数。$W,X$ 是真正反圆分、圆分拓扑生成元减一。$\mathcal O[[W,X]]$ 先表示这两个塔，所写环是再作平坦的特征零局部化与完成。所有局部/全局上同调是从原整格的完美复形如此变系数。

### 37.1. 两处均有限的二维核严格为零

以 $\mathcal V$ 为 §35.2 的实际张量变形，在 $K'$ 上其 Shapiro 实现为 $V_pE|_{K'}\otimes \Theta_{\rm ac}\otimes\Lambda_{\rm cyc}^{\#}$；两种有限角色均给此式。实证为在 $G_F$ 上 $\lambda\iota^{\pm1}=1$，再比较诱导到 $G_{K'}$ 的两边。在 $K'$ 的两个 $p$ 位分别以 $\mathcal V_v^-$ 记相应未分歧曲线槽再张 $W,X$ 角色。记
$$
 \mathscr B_R=\ker\!\left[H^1(G_{K',S},\mathcal V)\to
          \bigoplus_{v\mid p}H^1(K'_v,\mathcal V_v^-)\right].
$$
上同调有限生成及所用系数的导出变换均由 Fukaya–Kato 的完美复形定理给出；亦见 KLZ 命题 11.2.1。由这里的定义和整格上定理，先局部化再完成不要求直接以离散 $k_0$ 连续上同调替换。

$W=0$ 的全局表示通过 Shapiro 为 $V_pE\oplus V_pE'$ 的完整圆分变形；两个地方的未分歧商的直和在同一 Shapiro 下也是两个有理曲线的未分歧商直和。Kato 定理 12.4(2) 使各曲的有理圆分全局 $H^1_{\rm Iw}$ 在每个有限角色块自由秩一。$2,3,7$ 处两曲惯性不变量为零，并在有限次数的潜在良约化扩张上变平凡，$p>253$ 与此有限惯性像的阶互素；圆分变形在这些地方不分歧。故允许这些素处分歧未增加额外全局类：$H^1(I_\ell,V)$ 的惯性余项来自最大 pro-$p$ 驯字符 $\mathbf Z_p(-1)$，有限惯性像在该驯商上共轭平凡，对 $V$ 无不变量。在 Kato 的局部对偶指数上，$p$ 幂导子圆分扭有无限多个非零中央值（Rohrlich），由其定理 12.5 的互反给全局 Kato 类的未分歧槽投影非零。于是全局秩一自由模到未分歧槽是单射：即使只知一个类的像非零，仍需核该像非挠；无挠性可用非零有限角色特化的无限性，因为非零有界 Iwasawa 元仅能杀有限多个该块的此类特化。也可由当地未分歧单位根 $u\ne1$ 与 KLZ 引理 8.1.5 证明中的扭子计算得到。这两个单射在向 $k_0[[X]]$ 的平坦变系数后仍是单射。故 $\mathscr B_{R/(W)}=0$。

系数短正合列 $0\to\mathcal V\xrightarrow{W}\mathcal V\to\mathcal V/W\to0$ 给
$$
 \ker[H^1_R\to H^1_{R/(W)}]=W H^1_R.
$$
其后确有 $H^2_R[W]$，此处只用核，并未声称满射。对任一 $v\mid p$，$\mathcal V_v^-/W$ 是非零未分歧线张通用逆圆分角色，$H^0(K'_v,\mathcal V_v^-/W)=0$：取圆分惯性生成元，其作用与 $1$ 之差是 $k_0[[X]]$ 上的非零因子。相同短正合列遂给 $H^1(K'_v,\mathcal V_v^-)[W]=0$。因此 $\mathscr B_R$ 内任一 $z$ 模 $W$ 为零，可全局写成 $Wy$；两处局部商无 $W$ 挠迫 $y$ 仍在 $\mathscr B_R$。归纳得
$$
 \mathscr B_R\subseteq\bigcap_{n\ge1}W^nH^1_R=0
$$
，末步为完备 Noether 环上有限生成模的 Krull 交定理。全证明只在此特征零节点，粗整系数环上可能的 $p$ 扭未被移除。

[Kato，定理 12.4、12.5 及 §15 的 CM 情形](https://www.numdam.org/article/AST_2004__295__117_0.pdf)。[KLZ，命题 11.2.1、8.1.7](https://arxiv.org/pdf/1503.02888)。

### 37.2. 经 Ohta 归一的两全域类

在 $K'$ 有 $\iota^{-1}=\iota h|_{K'}$，故两 $G_{\mathbf Q}$-诱导支相差真 $h$ 扭。每个 $f$ 的 $K$-CM 权都有 $\mathbf f\otimes h\simeq\mathbf f$。在 §35.1 诱导基，其 $f$ 槽自扭互换由矩阵 $\operatorname{diag}(1,-1)$，在所选 $f^-$ 上为 $-1$。两个 $g$ 的普通线由同一 CM 型，在 $p$ 处 $h=1$，故相互识别。沿实际各支，Ohta 的 $\omega_{\mathbf g}$ 对 $\mathcal F_g^+$（带 KLZ 命题 10.1.1 的 Tate/diamond 扭）的晶体线为同构，§36.1 的饱和性保证在节点仍为同构。将 $g$ 的分支同构乘唯一单位，使它保持此同构；在 $W=0$ 该单位对应 §36.1 的定标，使 $e_1-i e_2\mapsto e_1+i e_2$。因为基点 $\rho$ 的 $h$ 自扭为 $\operatorname{diag}(1,-1)$，合成的全张量同构 $J$ 在 $W=0$ 对 $E$ 为 $+1$、对 $E'$ 为 $-1$。所有标量变换同步作用于全类；选相反 $f$ 约定时下面需相反总号。

整个 $f$-主导 Hida 函数在 $\mathbf g_+,\mathbf g_-$ 两支相等。确切地，让 $f$ 沿上述 CM 族变化，在高 $f$ 权的密算术点，两个 $g$ 的本原 Fourier 系数在与 $3$ 互素处相差 $h(n)$；$h(n)a_n(\mathbf f)=a_n(\mathbf f)$，而含 $3$ 处 $a_n(\mathbf f)=0$。各 $p$ 本征值因 $h(p)=1$ 一致；两 Nebentypus 相同，主导形式及其 Petersson 归一均为同一个 $f$。按 KLZ 定理 2.7.4、7.7.2 的完整插值，包括任意 $p$ 幂 Dirichlet 特征，得全族相等。可用两族中 $p$ 刚稳定而权 $\ge2$ 的经典整数，$f$ 权大于 $g$，并在每对中取一临界整数及整圆分有限角；此类点逐变量稠密，先在圆分变量用有界测度唯一性，再在两权变量用整数权稠密性。KLZ 定理 10.2.2 的平滑和 Atkin–Lehner 系数亦相同。

现在将 $f$ 特化权二，作上述平方根圆分移位，使 $K'$ 上的 $W$ 为反圆分。记 $\mathcal Z_\pm$ 为原普通投影的两个真正 BF 类，归入同一表示后由刚才的互反与 $f^-$ 上的负号得 $\mathcal Z_++J\mathcal Z_-$ 的允许分歧的普通商大对数为零。KLZ 定理 8.2.3 的核为未分歧系数的 $H^0$，这里为零：沿族先移去 $g$ 的权和 Tate 因子后，原点的未分歧 Frobenius 为 $u\ne1$；故 $\mathrm{Frob}-1$ 已在此特征零局部环可逆。Ohta 两个读数在 $f$ 权二均为同一非零标量或同构。此结论也可先在算术权和有理圆分层上用大对数单射，再回到反圆分切片。KLZ 命题 8.1.7 已使另一实际 $p$ 位商为零。在 Shapiro 后两处均有限，故 §37.1 给全域恒等
$$
 \mathcal Z_++J\mathcal Z_-=0\qquad\text{于 }H^1_R.
$$
此式给一条真正的 $K'$ 反圆分 / 圆分全域 BF 来源。基点上来自 $E'$ 的非零普通对偶指数仍乘 §36.3 的 $L_p(E,X)$；本式没有取消这个因子。

[KLZ，定理 7.7.2、8.2.3、10.2.2](https://arxiv.org/pdf/1503.02888)。

## 38. 原反圆分 Beilinson–Flach 类的完整混合行列式截断

沿用 §§35–37。$E=E_{63}$，$E'=E_{-21609}$，$K=\mathbf Q(\sqrt{-3})$，$K'=\mathbf Q(\sqrt{-7})$，$F=KK'$。$p>253$ 取原普通全裂射线。$k_0$ 为足够大的有限 $p$ 进系数域，$W,X$ 分别为 $K'$ 的反圆分与有理圆分参数，原点在平凡有限角色。$s_E=\dim_{k_0}H^1_f(\mathbf Q,V_pE)$。取 §37.2 中的一支真实类 $z=\mathcal Z_+$，包括固定 $c=253$ 平滑。本文仅在特征零的解析芽和其完成 $R=k_0[[W,X]]$ 工作。

### 38.1. 只切一个 $p$ 位的实际复形

把 $z$ 经 Shapiro 写在 $F$ 上的 CM 线上，其全域角色是 $V_\pi E|_F\otimes\Theta'_{W}\otimes\Theta_X^{\#}$。在 $K$ 上则为这条线自 $F$ 诱导的秩二模。标 $p_4$ 为两个普通商同时出现的位（KLZ 命题 8.1.7 的 $--$ 槽），$p_3$ 为另一 $f^-$ 位。取复形 $C$ 为全局复形到 $p_4$ 全局部复形之映射的纤维，其他三 $p$ 位均自由。除 $p$ 外在 $2,3,7$ 用原开条件；其特征零局部复形在本芽无上同调，由 §37.1 的潜在良约化与有限惯性检验及 Nakayama。允许两线在 $F$ 的惯性可能减半时，也可整对检验：经 Shapiro 回到 $\mathbf Q$ 的直和 $E\oplus E'$，各原坏素皆无局部 $H^0,H^2$，故 $H^1$ 也为零。原点 $p_3,p_4$ 都是单位根未分歧线 $u\ne1$，当地 $H^0,H^2$ 为零，$H^1$ 一维。局部和全局完美复形及导出专化如 §37.1；KLZ 的全层 $--$ 零使 $z$ 唯一落入 $H^1(C)$。

原点开放全局 $H^1$ 是 $E,E'$ 两份的直和。$E$ 的任何全域类在 $p$ 有限，由全域互反与 $E(\mathbf Q)$ 的一个非挠点如 §36.2，所以该项维数为 $s_E$，其到未分歧商为零。$E'$ 的通常 Selmer 为零；Poitou–Tate 将开放全域 $H^1$ 同构到 $H^1(\mathbf Q_p,V_pE')/H^1_f$，为一维。$p_4$ 是两项普通商的一个对角/反对角组合，$E'$ 系数非零（两项由二次 Shapiro 的和差矩阵给出）。故 $H^1(C\otimes k_0)$ 维数恰 $s_E$。一条 $F$ 线有两个复位，开复形的 $h^1-h^2=2$；切掉一个 $\mathbf Q_p$ 局部线使差成 $1$。全局 $H^0$ 及 $H^3$ 为零（均无全局平凡角色，最后一项也可由对偶 Selmer 复形的 $H^0$ 检验）。故本芽完美复形经去单位主元可以写为
$$
 A:\mathscr R^{s_E}\longrightarrow\mathscr R^{s_E-1},\qquad A(0,0)=0,
$$
度数 $1,2$。这里 $\mathscr R$ 是收敛幂级数芽。可以先在整 Iwasawa 系数完美复形上取有限自由模型，在点不为零的有限多个分母缩盘后去主元。表示本身由两个真实塔给出有界幂级数；KLZ 的普通分支是有限于权空间的 Hecke 代数的真实 CM 商。特征零分支的二阶普通格可用普通同调至 CM 诱导模的泛同构在权 DVR 处饱和：解有限秩模的线性方程，在一元解析芽乘/除有限次均匀元剔除零点，剩余绝对不可约给专化同构。因而可以用解析芽代表 $z$，无须将任意形式级数在邻点求值。

在 $W=0$ 的一般圆分点，§37.1 给每个有理曲线投往其未分歧局部线为单射；Kato 的秩一和非零互反使两映射在分式域上同构。开 $H^1$ 于是秩二，而 $p_4$ 对角映射秩一；$C|_{W=0}$ 的 $H^1$ 泛秩一，$H^2$ 泛秩零。因此至少有一个最大子式 $\Delta$ 满足 $\Delta(0,X)\not\equiv0$。全芽亦有泛秩一的 $H^1$。

### 38.2. 辅助 $K$ 射线和有理圆分 Euler 界

取非零趋零的算术反圆分权 $w$，如高权 $1+(p-1)p^n$ 的单边 $K'$ 族去掉相应半范数圆分。归一只取原有限角，任意固定权的整体非零周期是该权系数域的标量。保 $X$。Lamplugh 定义 3.3、定理 3.4、3.7、命题 3.8 先在第一 CM 槽 $f=\theta_K(\psi_{63}\lambda)$ 上作 $K$ 的所有辅助射线升层，第二槽仍为全普通同调。他的 3.4 的普通分离只需第一槽；$f$ 的两个惯性角色模 $p$ 分别为圆分与平凡，满足此条件。所选第二 CM 支在这个固定 $w$ 处用实际同调到经典普通特化的映射，再认作诱导格；此操作与第一槽的所有退化映射交换。同一第二槽的固定格比较如有分母，只需乘一个依 $w$ 而定的 $p$ 幂，对所有辅助层一致。第一 CM 槽跨层按命题 3.8 和推论 3.9 的真相容比较选择。圆分半范数扭随第二权固定在所有层同步作。于是得到 $K$ 上 $V_w=\operatorname{Ind}_F^K(V_\pi E|_F\Theta'_w)$ 的原 $c$-平滑 Euler 系统，其首层正是 $z(w,X)$。真实范数多项式是定理 3.7、4.8 的 $\det(1-t\operatorname{Fr}_{\mathfrak l}^{-1}\mid V_w^*(1))$。定理 3.7 对在 $K/\mathbf Q$ 分裂的有理素的度一素理想成立；Rubin 证明中每一步在某个有限扩张里施 Chebotarev 指定共轭类，可同时取度一素理想，因为其补集在 $K$ 素理想中密度零，并移走之前已取的共轭素及固定 $6pN_fcN_g$。这提供证明实际用到的每一平方自由层。

在 $K_{\rm cyc}$ 上，$V_w$ 特征零不可约：$F K_{\rm cyc}$ 上两角色之比 $\Theta_w'^2$ 仍非平凡，且 $\operatorname{Gal}(F/K)$ 互换两线。$K'$ 反圆分与有理圆分经 $F$ 后独立，由复共轭的相反符号及次数 $2$ 与 $p$ 互素。存在 $\tau$ 在 $F/K$ 非平凡而固定 $K(E[p^\infty])$：后者的两 CM 坐标分别由两个 $p$ 位的良普通 CM 形式群惯性满射 $\mathbf Z_p^\times$，同时另一坐标不分歧；故其任何在两 $p$ 位不分歧的子扩张均平凡，而 $F/K$ 在 $p$ 全裂。Weil 配对使 $\tau$ 固定 $\mu_{p^\infty}$，亦固定 $K(1)$（$K$ 类数一）及 $K$ 的全部单位的 $p$ 幂根（单位为 $\mu_6$）。$\tau^2$ 在反圆分群的像既被 $\tau$ 固定又取逆，故平凡。于是 $V_w(\tau)$ 在两诱导坐标互换、平方为一，商 $V_w/(\tau-1)$ 为一维。Rubin 的 $\operatorname{Hyp}(K_{\rm cyc},V_w)$ 遂成立，另一个 $\operatorname{Hyp}(K_{\rm cyc}/K)$ 自动因 $K$ 虚二次。

所有辅助层仍有 $p_4$ 上的原 $--$ 零，由 KLZ 命题 8.1.7 在原普通模及各退化映射下传递。Kolyvagin 导数亦在 $p_4$ 为零：先在上层作群环导数，局部零逐项不变，再作模 $p^m$ 降层。降层时可用本地 restriction 单射，因为 $p_4$ 原剩余角色为 $\bar u$ 不平凡，且仅加入 $p$ 扩张。确实 $\bar u=1$ 会给 $a_p(E)\equiv1\pmod p$；Hasse 界给 $a_p(E)=1$，而物理 Frobenius 为原射线代表时 $a_p(E)\equiv2\pmod{252}$，矛盾。若以整体相反 KLZ 对偶写 Frobenius 为 $u^{-1}$，判别相同。反圆分和主圆分扭模 $p$ 平凡。对后加的有限辅助层取其最大 $p$ 部分，对偶产物的 prime-to-$p$ 部分可先取平凡幂等元。实际有限降层的修正如 Rubin IV.4，其 restriction 等于原上层群环导数（若有共同整数误差，仍在 $p_4$ 为零）。

Rubin 定理 II.3.4 在每个 $w$ 给
$$
 \operatorname{char}(X_{w,\mathrm{dual}})\mid p^{t(w)}\operatorname{ind}(z(w,X)).
$$
这里使用其证明中与 Lamplugh 定理 4.9 证明相同的加强：对偶 Selmer 条件在 $p_4$ 可取全局部，在另外三处严格。理由是在 Rubin VII.2 两组类的全局互反和中，导数类在 $p_4$ 恒零，故允许对偶类在那里任意；VII.3 命题 3.4(iii),(v) 的证明中，原限制核或模 $M$ 核在 $p$ 位直和内作误差界；允许 $p_4$ 任意仅删去其中该直和因子。其 (i),(ii) 为纯全域限制，其 (iv) 对任一所选有限上层 Selmer 不变量群以同一有限指数选择 $M_F$。VII.3 引理 3.6 对全域 $H^1$ 的取值证明亦适用于新子群，VII.7 的层层选择取该新群的对偶。所用泛挠性也可直接由 $\Delta(w,X)\not\equiv0$ 从 §38.1 得出。新的 $p_4$ 条件是整组一维直和的全/零，限制及余限制均相容。其证明的局部不变量误差在此为零或可并入 $p^{t(w)}$（在 $p_4$ 原线与 Tate 对偶均有非平凡剩余角色：后者有圆分惯性）。VII.1、7 的相同配对与归纳因而给该加强。对偶 Selmer 复形和 Poitou–Tate 将此特征理想在非 $p$ 素处认作 $H^2(C_w)$；这里各 $p$ 位原线及其对偶的局部不变量在主圆分塔上均为零，未分歧槽由 $\bar u\ne1$，形式槽若限制有限驯角则由 $\bar\chi_{\rm cyc}$ 或其对偶的 $\bar u$。有界圆分 Iwasawa 环先反转 $p$，所以允许 $t(w)$ 逐权不同。

具体地在有理有界圆分环的每个水平 DVR $D$，开 $H^1$ 中 $H^1(C_w)$ 是饱和子模：当地 $p_4$ 的 $H^1$ 自由（原剩余局部线及对偶都有无不变量），或在原点的一个共同闭邻域由完美性直接消去度 0、2。于是该 DVR 上任一 $H^1(C_w)$ 的线性泛函可延到开 $H^1$；局部化 Hom 与有限表出相容。其指数等于自由秩一 $H^1(C_w)_D$ 中 $z(w)$ 的指数。原有界圆分环 $\mathcal O_w[[X]][1/p]$ 的这些 DVR 检验包括所有靠近 $0$ 的代数根 $X=x$ 及其重数，不能只在 $k_w[[X]]$ 的原点检验。

[Rubin，II.3.4、IV.4、VII.1–3、7](https://swc-math.github.io/aws/1999/99RubinES.pdf)。[Lamplugh，定理 3.4、3.7、命题 3.8、推论 3.9、4.8–4.9 的证明](https://arxiv.org/pdf/1611.05702)。[KLZ，命题 8.1.7](https://arxiv.org/pdf/1503.02888)。

### 38.3. 各移动零点保重数后回到原点

令 $\mathbf d=(d_1,\ldots,d_{s_E})$ 为 §38.1 矩阵的带符号最大子式行，作为列置于 $\ker A$。在每个上段的水平 DVR 作 Smith 化简。最大子式的公因子恰为 $H^2(C_w)$ 的长度所给因子，除去此公因子后的列生成 $\ker A_w$。因此 §38.2 的整除给 $z(w)=a_w\mathbf d(w)$，其中有理函数 $a_w$ 在所取闭圆分盘每一代数点均无极。若某个 $z(w)$ 恒零则取 $a_w=0$；$\Delta(0,X)\not\equiv0$ 保所有充分近的 $w$ 泛秩正确。变到闭圆盘各局部环时，实际有界模块与该解析环的导出基变换相容，平坦性亦可直接在每个代数点以其一维解析 DVR 检验。

取 $d_i=\Delta$ 如 §38.1，在足够小的闭圆分盘 $\Delta(0,X)$ 仅在 $0$ 有 $h$ 阶零。再缩 $W$ 盘，由解析 Weierstrass，$\Delta$ 为单位乘一个 $X$ 的首一 $h$ 次多项式，且所有根留在这一个圆分盘中。以它除 $z_i$，得收敛的余式 $\sum_{j<h} c_j(W)X^j$。对上述趋零 $w$，每一个移动根皆已保重数，故余式恒零。各 $c_j$ 的零点在零点聚集，故恒零。于是 $a=z_i/\Delta$ 为解析芽，泛点上 $z=a\mathbf d$ 所以全芽也如此。特别
$$
 z\in\mathrm{im}\bigl(\det(C)^{-1}\to H^1(C)\bigr),\qquad
 z\text{ 的原系数复形坐标皆在 }(W,X)^{s_E-1}.
$$
第一式的符号约定是由 $\det\mathscr R^{s_E}\otimes\det(\mathscr R^{s_E-1})^{-1}$ 的基给上述带符号子式列。第二式仅是系数截断；一般不能把它换成 $(W,X)^{s_E-1}H^1(C)$。一切结论均在特征零原点完成上。通常全 $\Sha[p^\infty]$ 有正余秩时，$s_E\ge4$，这个原反圆分方向的实际 BF 类具有至少三阶系数截断。该结论未给其二阶项在无穷 $p$ 非零。

## 39. 全域反号 Bockstein、两个真普通位与反圆分阶

沿 §§37–38，$R$ 是实际双塔特征零解析芽或其完成。令 $Y=W/(2+W)$，$U=Y^2$，$\mathfrak a=(X,U)$。$g$ 表示 $\operatorname{Gal}(F/K)$ 的非平凡元。原 $K'$ 反圆分表示由有理范数半权移开，在 $g$ 下 $Y\mapsto-Y$，圆分 $X$ 固定。$s=s_E$；$E$ 是原 $63$，$E'$ 是同一 $-7$ 扭。

### 39.1. 原非平凡反圆分方向的首 Bockstein

记 $C_{\rm o}$ 为 $F$ 线上允许所有四个 $p$ 位的开复形。$g$ 的作用由原 $K$ 诱导与在 $F$ 上的 Shapiro 给出，是半线性的。上同调作用与其局部化用的是同一 $g$。在原点，$H^1(C_{\rm o})$ 的正/负部分是维数 $s,1$ 的 $E,E'$ 开放类。$H^2(C_{\rm o})$ 的正/负部分维数为 $s-1,0$，由两条有理曲线各自的全局 Euler 公式 $h^1-h^2=1$。$p_4$ 局部映射在负线上为非零同构，在正部分上为零，见 §38.1。因此对单切 $p_4$ 的 $C$，原点的 $H^1$ 自然映同构到开放正部分，$H^2$ 映同构到全部开放 $H^2$。这些映射用复形态射，未在 $p_4$ 单切上预设 $g$ 稳定。反圆分首阶 Bockstein 与 $C\to C_{\rm o}$ 自然；在开复形它把正部分送往负部分。故 $C$ 的纯 $Y$ 首 Bockstein 为零。其极小矩阵的所有条目遂在 $(X,Y^2)$，因为线性项正是原点 Bockstein。§38.3 给的行列式像遂满足
$$
 z \text{ 在单切极小复形的所有坐标属于 }\mathfrak a^{s-1}.
$$
在纯反圆分线为 $Y^{2s-2}$ 的系数整除。这仍只陈述原系数读数。

### 39.2. 保两个真位的行列式及第二反圆分系数

开复形可取 $g$ 等变极小模型。在有 $g$ 的完美复形中取有限自由模型及等变消去单位块，或逐次从最低非零模极大理想的上同调中取等变基：特征零使 $(1\pm g)/2$ 对任意基提升作平均给出半线性等变提升。可在解析芽上施行，或以有界 Galois 上链的 $\operatorname{Gal}(F/K)$ 等变导出作用选等变模型；二次群阶可逆使等变投影及同伦平均保持链态射。$p_3,p_4$ 互换，各当地极小模型只有度数一、秩一，因为 $u\ne1$ 且当地 Tate 对偶无不变量。先选一条真普通线的基，再以 $g$ 给另一条的基。经 $g$ 同时选取开模型后，微分和两处局部化的行可以写成
$$
 B=(B_+(X,U),Yb_-(X,U)),\qquad
 (r_+(X,Y),r_-(X,Y)),\quad (r_+(X,-Y),-r_-(X,-Y)).
$$
$B$ 有 $s-1$ 行，前 $s$ 列为 $E$，末列是 $E'$。第一个局部化行取在 $p_4$，任一链提升和其 $g$ 共轭给所需两行，同伦不会改变余下行列式理想。$r_+(0,0)=0$，$r_-(0,0)\ne0$。将两个局部化行作半和、半差，记为
$$
 (r_e(X,U),Yh_e(X,U)),\qquad (Yr_o(X,U),h_o(X,U)),
$$
其中 $r_e(0,0)=0$，$h_o(0,0)\ne0$。两行倍数中的 $2$ 体现真实二次 Shapiro 基。将第二行的单位 $h_o$ 用作主元，全开微分和两个局部化拼成的 $(s+1)$ 阶方阵的行列式等于一单位乘
$$
 \det \begin{pmatrix}
 B_+(X,U)-U b_-(X,U)h_o(X,U)^{-1}r_o(X,U)\\
 r_e(X,U)-U h_e(X,U)h_o(X,U)^{-1}r_o(X,U)
 \end{pmatrix}=\det Q(X,U).
$$
这是 $s$ 阶方阵，所有条目在 $(X,U)$ 中。若先用真 $p_4$ 行的 $r_-$ 作主元，则前 $s-1$ 行给 $C$ 的极小模型，余下一行是它到真 $p_3$ 的局部化。两种主元都是解析单位。§38.3 的余子式列公式按最后一行展开，给
$$
 \operatorname{loc}_{p_3} z= a(X,Y)\,e(X,Y)\det Q(X,Y^2)\in(X,Y^2)^s,
$$
其中 $a$ 是 §38.3 的解析行列式倍率，$e$ 是两局部基、行变换与主元引出的解析单位。$a$ 的单位性未假设。$f$ 主导互反所用的大对数在权二 $f$ 的这个角是正则泛函；$\omega_{\mathbf g}$ 在原 $g^+$ 普通线给 Ohta 同构，$\eta_f$ 为固定权二非零因子。平滑 $253$ 的真实因子在原点非零且 Atkin–Lehner 因子非零。因此真 $f$ 主导双变量 $L$ 芽也在 $(X,Y^2)^s$。特别坏 usual $\Sha[p^\infty]$ 使反圆分专化及该普通槽的阶至少 $8$。在 $W=0$ 保留 §36.3 的 $L_p(E,X)L_p(E',X)$ 两因子。

此式还给实际二阶混合补偿。将方阵按 $(X,U)$ 取首项，$U$ 系数在上面 $s-1$ 行是
$$
 \partial_U B_+(0)-b_-(0)h_o(0)^{-1}r_o(0),
$$
在最后一行是 $\partial_U r_e(0)-h_e(0)h_o(0)^{-1}r_o(0)$。$b_-(0)$ 是秩零全域松弛类向原 $H^2(E)$ 的第一反圆分 Bockstein，其定义域生成元不可脱离 $h_o(0)$ 单独归一。$r_o(0)$ 是原 $E$ 入同一对普通位后的第一奇读数。两者的秩一修正正是消去秩零全域类所得。只凭 §33 的一个局部非零杯尚不能计算此完整矩阵或 $a(0)$。

## 40. 从完整圆分主猜想确定混合行列式倍率为节点单位

沿§§35–39，保同一实际二变量解析芽。


先限 $H=0$，取 §39.2 的真两位方阵 $Q(X,Y^2)$。在 $W=0$，把 $p_3,p_4$ 两个未分歧普通线同时切掉。由 Shapiro，这个 Selmer 复形是 $V_pE$ 和 $V_pE'$ 在 $\mathbf Q$ 上的通常圆分普通 Selmer 复形的直和。两个 $p$ 位的半和、半差矩阵在特征零可逆；单切时不能作这种替换。原 $2,3,7$ 处无局部不变量及上同调，§37.1 已核。在 $p$ 的普通局部条件是到 $H^1(V^-)$ 的零核；惯性定义的普通条件与它之差为未分歧 $H^1$，因 $u-1$ 在此特征零芽为单位而消。经 Poitou–Tate，$H^2$ 是相应通常圆分 Selmer 的 Pontryagin 对偶在本芽的基变换；局部 $H^0$ 修正同样为零，反圆分方向此处已取 $0$。自对偶识别若采用 $\gamma\mapsto\gamma^{-1}$，这保持 $X=0$ 的阶。$Q(X,0)$ 的行列式非零，由 §37.1 的圆分单射或 Rubin 主猜想。对两有理 CM 曲线应用 Rubin 的普通圆分主猜想，有
$$
 \operatorname{ord}_{X=0}\det Q(X,0)
 =\operatorname{ord}_{X=0} L_p(E,X)L_p(E',X).
$$
例如 Pollack–Rubin 引言逐项回述这一已证普通定理及从两变量至 $\mathbf Q_\infty$ 的专化。此处在 $k_0[[X]]$，无需选择 Néron 周期的 $p$ 整单位倍数。

§36.3 将 KLZ 的 $f$-主导 Hida 函数在 $H=W=0$ 精确等于非零常数乘同一右侧，$253$ 平滑的原点因子非零。§39.2 又将它表示为 $a\cdot e\cdot r\cdot\det Q$，其中 $e$ 为单位、$r$ 为允许普通位局部自由秩一模上的大对数与实际 Ohta 读数所给解析函数。KLZ 大对数在这条未分歧族上是正则泛函，$\eta_f$ 在固定权二取值非零，$\omega_{\bf g}$ 普通同构，故 $r$ 没有极。等阶且双方非恒零，迫 $a(X,0),r(X,0)$ 的 $X$ 阶皆为零。因此 $a(0,0)r(0,0)\ne0$。在整个二维节点 $z$ 生成 §38.3 的行列式像，且 $(L^f_p)=(\det Q(X,Y^2))$ 为该特征零解析局部环的主理想等式。并未声称在整 Iwasawa 环内为单位。

[Rubin，Invent. Math. 103 (1991), 25–68](https://doi.org/10.1007/BF01239508)。[Pollack–Rubin，导言 pp. 1–2](https://www.math.uci.edu/~krubin/preprints/pollack-rubin.pdf)。[KLZ，定理 8.2.3、10.2.2](https://arxiv.org/pdf/1503.02888)。

## 41. 真第三方向与整个原平面上的Robert类

沿§§35–40，X、H、W依次为圆分、K反圆分、K′反圆分，T=V_πE，T′=Tχ_(−7)；在同一特征零解析芽工作。

### 41.1. 两个原 $K$ 射线与新的 $K'$ 方向共存

在 Lamplugh 定义 3.3 和推论 3.9 的第一 $K$ 射线保留其原单侧 $p$ 塔，不把 $f$ 权直接特化为权二，再保留原 $\mathbf Q$ 圆分塔及第二 $K'$ 单侧塔。第一塔的有限角是原 $\psi_{63}\lambda$ 的权二有限角，第二塔是 §35.1 的 $\iota$。移去两单侧角色各自的平方根范数角色，$\mathbf Q$ 圆分变量同步平移。这样得到上述 $X,H,W$ 的真实三维图。对 $K$ 的两个 CM 单边坐标，可在主单位的对数中写线性变换为 $(x_1,x_2)\mapsto((x_1+x_2)/2,(x_1-x_2)/2)$，在另一个 $K'$ 单边变量同样减去其范数之半。$p$ 为奇数，映射在相应因变量的两个实际 $\mathbf Z_p$ 格上可逆；若拓扑生成元选法不同，同一解析芽仍由相同的真实三个塔给出。在 $F$ 上所获 Galois 线为
$$
 T|_{G_F}\otimes\Theta_{H,K}^{\#}\otimes\Theta_{W,K'}^{\#}
                         \otimes\Theta_{X,\rm cyc}^{\#}.
$$
这是 §35.2 的诱导表示和两原范数扭的基变换。$W=0$ 时 $H,X$ 张成原 $K$ 两个射线变量。$H$ 在 $\operatorname{Gal}(F/K)$ 下固定。

对这个三变量的实际类 $\widetilde z$ 仍只切 $p_4$，在原点同一极小矩阵为 $s_E$ 列、$s_E-1$ 行。原有的全局 $H^1$ 和每个局部表示在加入 $H$ 后以真实完美复形表示。§38.1 的圆分检验给其某个带符号子式 $\Delta$ 满足 $\Delta(0,0,X)\not\equiv0$。以 $X$ 作同一解析 Weierstrass 除法，对充分小 $(H,W)$ 有定次数多项式与解析余式。先作 $W=w\ne0$ 的 §38.2 原第二槽古典特化，再取 $H=h$ 的实际 $K$ 反圆分角色。对每一固定 $h,w$ 仍有 $K$ 的辅助射线 Euler 类：对第一 CM 全群环扭 $\Theta_{h,K}$ 后投到有理圆分塔（Rubin VI.3 的实际扭转，范数多项式随之扭转）。$\tau$ 固定整个 $K(E[p^\infty])$，因而固定 $K$ 的两个原 $p$ 塔，故特征零不可约与秩一商如 §38.2。$h$ 与 $w$ 模 $p$ 皆为主单位，$p_4$ 导数的局部不变量检验不变。不同 $h,w$ 的 $p$ 分母允许各自不同。

对每个足够近的 $h$ 及非零算术 $w\to0$，§38.2 的有界有理圆分水平整除消去 $X$ 除法余式的所有系数。固定 $h$ 运用 $w$ 的解析唯一性，再对趋零算术 $h$ 运用一次。故在三维解析芽 $\widetilde z=\widetilde a\,\widetilde{\mathbf d}$，$\widetilde{\mathbf d}$ 是该单切复形的真实最大子式列。将变形取 $H=0$，带符号子式在同一个选择的极小基中原样特化（任意两套极小基只差单位基变换）。§40 的节点判据于是给 $\widetilde a$ 在原点为单位。§39 的反号型还在三变量中成立，只须把理想 $(X,Y^2)$ 换作 $(H,X,Y^2)$，因为 $g$ 固定 $H$。

### 41.2. 整个原平面上的全局 Robert 类

在线性系数的真正 $W=0$ 平面上，$K$ 上 Shapiro 的复形为 $T$ 和 $T'$ 各带同一原两变量的直和。写 $C_E^{\rm o},C_{E'}^{\rm o}$ 为两份开放复形，$D^-$ 为单个物理未分歧普通局部线的局部复形。同一个 $p_4$ 映射是 $\ell_E\oplus\ell_{E'}$，经一次固定基选择，两份系数均非零。原点处 $C_{E'}^{\rm o}\to D^-$ 在度一为同构、度二两侧均为零，见 §38.1；故其锥是完美复形且原点剩余为零。导出 Nakayama 给 $C_{E'}^{\rm o}\to D^-$ 在整个两变量原点局部环为准同构。因此
$$
 C|_{W=0}=\operatorname{Fib}[C_E^{\rm o}\oplus C_{E'}^{\rm o}\longrightarrow D^-]
              \xrightarrow{\operatorname{pr}_E} C_E^{\rm o}
$$
是准同构。为明示 $H^2$ 因子，在任一水平 DVR 上把 $C_E^{\rm o}$ 的 $s-1$ 行作 Smith 化简，非零对角元为 $d_1,\ldots,d_{s-1}$，原自由核的本原向量为 $e$。规范的行列式到 $H^1$ 之像生成元是 $(\prod_i d_i)e$；$\prod_i d_i$ 生成 $H^2$ 的特征理想，并未删掉。准同构 $C_{E' }^{\rm o}\to D^-$ 仅消去单位主元，在原矩阵的所有最大子式乘同一单位。故两个行列式基的比较比较的是相同子模 $R(\prod_i d_i)e$，无需且未声称 $e$ 是 Robert 生成元。在整个二维正则局部环上，行列式线自由秩一，映向无挠的 $H^1$ 在泛点单射、故单射，任何两个真实基的像相差环的单位。

这里秩零分量实际由 $-\ell_{E'}^{-1}\ell_E$ 决定，未在 $F$ 上分别声称半系可全局除法。最大子式的行列式像作导出基变换并以此准同构传递，得到 $\operatorname{pr}_E\widetilde z|_{W=0}$ 生成 $C_E^{\rm o}$ 的规范行列式像。

Johnson–Leung–Kings 定理 5.4、5.5 给 $252\mathcal O_K$ 原两射线上的原椭圆单位 $\zeta$ 为开放复形的行列式基。先选与 $T=V_\pi E$ 匹配的真实有限角色及连续 Tate 扭，然后施两原塔的 $H,X$ 换元。等价地，原 $\beta$ 单轴 $q=\beta$ 的 $e_{\tau^*}$ 单位经 $\mathbf Z_p(1)\otimes T_\beta^\vee=T_\pi$ 落到本文的 $T$；其外系数共轭与 $\pi$ 原轴互换给另一真正分量。原 E63 标是 $252\mathcal O_K$ 本原点。$c=253$ 平滑、物理单轨和及 Miller 归一与原 JLK 单位的比较见 §33.1 同一 $E_1=E_{63}$，公共标量因子在节点不为零。该单轨比较保全两个原塔：在 $(n,m)\ge(1,1)$ 上把 §33.1 的 $B_n$ 逐式换作 $B_n+A_m$，$\Theta_c(B_n+A_m-[u]T_0)=\Theta_c([u^{-1}]B_n+[u^{-1}]A_m-T_0)$。在真正 $e_{\tau^*}$ 角，$\pi$ 轴有限角为平凡，$\beta$ 轴有限角给 $\iota_\beta(u^{-1})$，仍逐项消去 $\bar\varepsilon(u)$。两轴同时的主单位扭在 $u$ 上平凡，故各层全本原轨系数仍为 $6$。$c$ 的主单位升格为两轴同时乘 $c$，$c^2-[c]^*$ 在原 Tate 中心取 $c^2-c$；$p>253$ 不杀它。所有比较先在 $n,m\ge1$ 的原范数逆系统作，未在未加其中一个 $p$ 导子的层把 Euler 因子写成一。坏素不变量在本芽的消失如 §38.1，故 JLK 的开复形与此处相同。于是对整个原两变量平面有
$$
 \operatorname{pr}_E\widetilde z(0,H,X)=u(H,X)\,Z_{\rm Robert}(H,X),
                   \qquad u(0,0)\in k_0^\times .
$$
所写单位是局部解析芽的单位，未计算为固定跨 $p$ 常数。对任一真实原单轴 $t$，先施原来的有限角投影及同处局部化。若所得一变量源在指定无 $t$ 挠模中已可除 $t^2$，则两侧除 $t^2$ 再取 $t=0$ 的读数恰差 $u(0,0)$；或用相同的二阶系数特化，先前已为零的两项消去 $u$ 的导数。这个两变量比较没有把纯 $W$ 的二阶读数与原 $t$ 二阶直接等同。

[Johnson–Leung–Kings，定理 5.4、5.5](https://epub.uni-regensburg.de/13800/1/MP52.pdf)。[Lamplugh，第三节与推论 3.9](https://arxiv.org/pdf/1611.05702)。

## 42. 原普通Rankin切片上的全双二次域Kronecker测度

**状态：本节全域测度及实际双分歧Gauss插值比较已证明；指定横向低阶矩的独立非零未证明。**

沿用 §§35–41 的 $E=E_{63}$、$K=\mathbf Q(\delta)$、$\delta^2=-3$、$K'=\mathbf Q(b)$、$b^2=-7$、$F=KK'$。取 $\delta=1+2\omega$，$\kappa=2-\delta$。令 $a$ 是 $\operatorname{Gal}(F/K')$ 的非平凡元。固定 $\pi\equiv1\bmod252\mathcal O_K$，$p=N\pi>253$，$\beta=\bar\pi$，所有考虑的 $p$ 在 $F$ 全裂。以下只用 $f$ 的权二切片 $H=0$。$W$ 表示 $K'$ 的反圆分变形，$X$ 是圆分变量。有限角保持在 §36.3 的偶角。

### 42.1. 正规全域试函数的标记和单位

取 $\nu=(1+b)/2$ 和 $d=(\delta+b)/2=\omega+\nu$。两二次基判别式 $-3,-7$ 互素，其张量基是 $F$ 的整基。因而
$$
\mathcal O_F=\mathcal O_K\oplus\mathcal O_Kd,\qquad
d^2-\delta d+1=0,\quad N_{F/K}d=1,\quad N_{F/K'}d=-1 .
$$
绝对判别式为 $441$。Minkowski 上界为 $(24/256)(4/\pi_{\mathbf R})^2\,21<4$；素数 $2$ 在 $K$ 惰性，$3$ 在 $K'$ 惰性，所以不可能有范数 $2,3$ 的素理想，类数为一。双二次域的三个二次子域为 $K,K',\mathbf Q(\sqrt{21})$，其根单位仅 $\mu_6$（次数 $4$ 的新圆分域若为双二次则含 $\mathbf Q(i)$）。实二次域无范数负一的单位，因为其范数方程模 $3$ 无解；最小大于一的正单位为 $(5+\sqrt{21})/2$，由迹 $t=3,4$ 时 $t^2-4$ 不属 $21\mathbf Q^{\times2}$，$t=5$ 可得。非实单位与其复共轭之比是根单位，模根单位与实单位的商嵌入 $\mu_6/\mu_6^2$。$d/\bar d=-1$，而 $d^2=-(5-\delta b)/2$ 是实基本单位或其倒数的负值。故 $\mathcal O_F^\times=\mu_6\times\langle d\rangle$。

物理中心 Hecke 特征初为 $(\psi_{63}\circ N_{F/K})/N_{F/\mathbf Q}$，于主理想的无穷代数式为 $\overline{N}_{F/K}^{-1}$，驯因子为 $\varepsilon_{63}^{-1}\circ N_{F/K}$。为采用 Colmez–Schneps 中 $k=0,j=1$ 的 $N_{F/K}^{-1}$ 规范，以下用同一 $a$ 共轭整个特征，所得驯因子为 $\eta=\varepsilon_{63}\circ N_{F/K}$。确实曲线定义在 $\mathbf Q$ 上，所以 $\varepsilon_{63}(\bar t)=\overline{\varepsilon_{63}(t)}$。我们的所有有限变形都由 $K'$ 和 $\mathbf Q$ 取范数拉回，将一切理想同时换为 $a$ 共轭不改变相应的 $L$ 级数。

实际驯导子为 $\mathfrak f_0=4\delta^4b\mathcal O_F$。在 $2$，$K'/\mathbf Q$ 分裂，两个 $K$ 的完成保留原导子 $4$。在 $\delta$，$F/K$ 局部未分歧二次，各高主单位商上的局部范数是有限域迹，满射；最后的非平凡导子层仍是 $\delta^4$。在 $\kappa,\bar\kappa$，$F/K$ 为驯分歧二次，单位范数在剩余域是平方。原六次角色变成本原三次角色，所以各自恰一阶。若 $\chi:\mathbf F_7^\times\to\mu_6$ 是 $\kappa$ 归约在 $\mu_6$ 上的逆映射，则 $z=x+dy$ 上的两七分量之积为
$$
\chi^2(x_\kappa+y_\kappa)\,\chi^{-2}(x_{\bar\kappa}-y_{\bar\kappa}).
$$
两非单位集上延零。两项分别来自 $d\equiv1,-1$，并保留 $\eta_2,\eta_\delta$ 全部因子。

在 Colmez–Schneps II (2) 的广义格和中取完整单位试函数，即在 $\mathfrak f_0$ 支撑各素局部单位上用 $\eta$，其余整数上用格指示函数。对 $d$ 权为一，因为 $N_{F/K}d=1$。加上来自 $K'$ 单边有限 $\theta$ 和圆分 $\chi_X$ 的全部 $p$ 坐标后仍为一：$N_{F/K'}d=-1$，两有限变形在 $-1$ 上皆平凡。故可用同一个 $V=\langle d\rangle$ 与分母 $[\mathcal O_F^\times:V]=6$。单位作用只在全乘积上使用。按该文 II 引理 1 只有一组有向基 $B=(1,d)$ 或其倒序。$\operatorname{Tr}(B\cdot)$ 在 $p$ 处可逆，判别式 $-7$。III 定理 23、公式 (31) 把每一真正驯剩余类写成两份一维 Kronecker 级数的乘积；公式 (32) 保留每次双平移的 Poincaré 相位。非平凡的驯标记或 (32) 的平移不得逐项删去。实际全域有界测度使用 IV 引理 29–30、V 的主定理，因而单位轨的补偿不随所选 $p$ 导子遗漏。

### 42.2. 全分歧 Gauss 插值与原 $f$-主导函数

先用去半范数前的两坐标。令 $\theta$ 为 $K'$ 普通单边射线的一有限角色，$\chi$ 为偶 $p$ 幂 Dirichlet 角色，$\epsilon=\epsilon_{g_\theta,p}$。使全域扭为
$$
\xi=(\theta\circ N_{F/K'})(\chi^{-1}\circ N_{F/\mathbf Q}).
$$
在 $K'$ 的两个 $p$ 位，$\theta$ 的单位输入为 $1,\epsilon$，故在每一个 $K$ 半边，$\xi$ 的两个单位输入是 $\chi^{-1},\epsilon\chi^{-1}$。有 $\xi^a=\xi$。§35.2 的 $\lambda\iota|_{G_F}=1$ 连同张量诱导给
$$
L(f,g_\theta,\chi^{-1},1)
  =L_F((\bar\psi_{63}\circ N_{F/K})N_{F/\mathbf Q}^{-1}\,\xi,0).
$$
在 $2,3,7$，所有 $\theta,\chi$ 都未分歧，§35.2 的不变量和非本原 Euler 比保持原样（均无附加因子）。对每个固定非平凡 $\theta$ 选 $\chi$ 的导子 $p^r$ 严格超过两处的导子，即 $\chi$ 和 $\chi\epsilon^{-1}$ 均本原于同一 $p^r$。对 $\theta=1$ 只需 $\chi$ 非平凡。Loeffler 命题 2.12 对非平凡 $\epsilon$ 给出实际当地因子
$$
(\alpha_f\alpha_g)^{-r}G(\chi)
(\alpha_f\beta_g)^{-r}G(\chi\epsilon^{-1})
=\beta^{-2r}G(\chi)G(\chi\epsilon^{-1}).
$$
这里 $G(\varphi)=\sum_{t\bmod p^r}\varphi(t)e^{2\pi i t/p^r}$，$\beta_g=\epsilon_{g,N}(p)/\alpha_g$，$\epsilon_{g,N}(p)=\chi_{-7}(p)=1$，$\alpha_f^2=\beta^2$。$\theta=1$ 时用同文命题 2.10。权 $2,1$ 与临界整数 $1$ 给出的剩余周期和 $\mathcal E(f)\mathcal E^*(f)$ 均固定。

以下逐项核另一侧的同一局部因子。对 $\Psi=((\bar\psi_{63}\circ N_{F/K})/N_{F/\mathbf Q})\xi$，其主理想式为 $\lambda_\infty(z)\eta(z)\xi_\pi(z)\xi_\beta(z)$，$\lambda_\infty(z)=N_{F/K}(z)^{-1}$。选 $\delta_0=\pi^r c$，使 $\mathcal C=(c)^{-1}$ 整且互素于 $p\mathfrak f_0$，$c\equiv1\bmod\mathfrak f_0$，$c\equiv\pi^{-r}\bmod\beta^r$。可取 $c=1/s$，用 CRT 选整 $s$ 对模 $\mathfrak f_0,\beta^r,\pi$ 的剩余为 $1,\pi^r,1$。因 $\pi\equiv1\bmod252$，$\delta_0$ 在所需的相反半边及驯部同余 $1$。Flórez §5.2.2 的显式局部根数规范（与 Colmez–Schneps IV 引理 29 的自对偶 Fourier 规范相同，换负号只评价偶角色于 $-1$）为
$$
\frac{\Psi(\mathcal C^{-1})\,\lambda_\infty(\delta_0)^{-1}}{p^{2r}}
\sum_{z\in(\mathcal O_F/\pi^r)^\times}
\xi_\pi(z)^{-1}\exp(2\pi i\,\mathrm{Tr}_{F/\mathbf Q}(z/\delta_0)).
$$
加性字符在两份 $\mathbf Q_p$ 上的尺度均为 $\beta^r/c$，因为 $\delta_0^{-1}=s/\pi^r$ 在其它地方整、且 $p^r/\delta_0=\beta^r/c$。$p$ 不整除 $\mathfrak D_F$。两次缩放共给 $\xi_\pi(\beta^r/c)$。以主理想式代入 $\Psi((c))$，所得完整乘子是
$$
\frac{\lambda_\infty(\pi^r)^{-1}}{p^{2r}}\,
\xi_\pi(\beta)^r\xi_\beta(\pi)^{-r}
G(\chi)G(\chi\epsilon^{-1}).
$$
由 $a\beta=\pi$ 和 $\xi^a=\xi$，两个实际相位完全抵消；首因子等于 $\beta^{-2r}$。若改变全域加性 Fourier 的共同符号，由偶性仍得同一个积。这个计算使用真正的两半边和两局部 Gauss 和。

也可直接从 Colmez–Schneps IV 引理 29 检验两种规范。该文的素理想角色以 uniformizer 的逆 idèle 定值。在 $v\mid\pi$ 的分歧单位角色上，将该引理的 Fourier 恒等式取于 $p^{-r}$：自对偶 Haar 的单位剩余类体积为 $p^{-r}$，故 $W_v(\Psi)=\Psi_v(p)^r G(\xi_v^{-1})/p^r$，共同的加性负号按上文处理。对主 idèle $\pi$ 用全域乘积关系及 $\eta(\pi)=1$，有 $\prod_{v\mid\pi}\Psi_v(\pi)=\pi^2\xi_\beta(\pi)^{-1}$。再把 $p=\pi\beta$ 代入，各 $v\mid\pi$ 的 $\beta$ 都是单位，故 $\prod_{v\mid\pi}\Psi_v(p)=\pi^2\xi_\pi(\beta)\xi_\beta(\pi)^{-1}$。这直接给上式，包括 $p^{-2r}$ 及两个相消的相位。

在归一中两侧的无穷及 $p$ 进基本周期都固定，因为 $k=0,j=1,n=2$。可不用辨认一个超越周期比：选 $\theta=1$ 且 $\chi_0$ 充分深使两个有理曲线的圆分中心均非零（Rohrlich），在该点定非零标量，再对比任意 $(\theta,\chi)$ 与 $(1,\chi_0)$ 的两个代数比。上述同一 Galois 诱导及局部计算显示这两个比相等。对固定有限 $\theta$，所有充分深的 $\chi$ 已给两有界函数的相等；对全部有限 $\theta$ 再作一次同样的唯一性。这里可用积分系数的完备离散赋值环上的 Weierstrass，或等价地对有限群环作 Fourier 反演。Colmez–Schneps 的系数在最大未分歧完备化的整数环，值群离散；逐个有限角色只作有限分歧扩张。$f$ 固定普通，Hida 的有界圆分/第二权函数仅有固定 $f$ 的 congruence 分母。于是相应的全二变量有界函数在固定倍数下相等。最后在两边同时施行 $p$ 为奇数时的平方根圆分坐标变换，得到 §§39–41 的原 $(W,X)$ 切片。其坏时 $\operatorname{ord}_{W}|_{X=0}\ge 2s_E$ 约束也作用于这一真正 $F$ 上的测度。

这一比较把全部驯标与未分歧相位固定。单个横向对数矩的非零性尚须另证。

[Colmez–Schneps, Compositio Math. 82 (1992), 143–187，II 引理 1、III 定理 23、IV 引理 29–30 与 V 主定理](https://www.numdam.org/item/CM_1992__82_2_143_0/)。[Loeffler, 命题 2.10、2.12](https://arxiv.org/pdf/1704.04049)。[Flórez, arXiv 版本 §5.2.2，有限 Gauss 和的定标](https://arxiv.org/pdf/2412.11332)。
