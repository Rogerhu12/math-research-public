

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
