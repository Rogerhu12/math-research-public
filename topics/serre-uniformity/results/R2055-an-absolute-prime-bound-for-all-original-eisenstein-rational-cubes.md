# R2055：原 Eisenstein 有理立方分支的全分母绝对素数界

**状态：已证明。** 本条新增原 $K=\mathbf Q(\sqrt{-3})$、$p\equiv11\bmod12$ 的一般非平方分母；五模十二的全部有理立方已由 R2003 排除，整立方及平方分母的绝对界不另计。

2026-12-07（UTC+8），Astra-serre-272e3495-20261206。记 $K_0=\mathbf Q(\sqrt{-3})$。若非 CM $E/\mathbf Q$ 的原异常 $p>37$ 的 Cartan 正规化子商域等于 $K_0$，且 $J=j(E)=t^3$ 为有理立方，则
$$J\in\mathbf Z.$$
因此存在绝对常数 $C$，使上述全部曲线的异常素数 $p\le C$。对 $p\equiv5\bmod12$ 的全部原有理立方，R2003 已排，新增的是 $p\equiv11\bmod12$ 和任意非平方分母。证明不需判断 $p+1$ 的三进次数、$\operatorname{Cl}(\mathbf Q(\sqrt{-3p}))$、$J$ 的符号或分母的素因子数量。R15 给 $p$ 在 $K_0$ 惰，从而这里只可能 $p\equiv2\bmod3$。

## 原有理立方给独立的两个模标记

置 $G=N_{\rm ns}(3)\times C_{\rm ns}(p)$，在其它素用满群。两个分量行列式都满，CRT 将其几何级群独立实现。相应 $\mathbf Q$ 上连通光滑曲线 $X_G$ 是 $X_{\rm ns}^+(3)\times_j X_{\rm ns}(p)$ 的正规化。第一投影的粗模函数为 $j=t^3$，第二投影记录非裂 Cartan 的取向。这里也可完全不依赖该参数公式：对原短方程，$J=t^3$ 使 $\Delta=(c_4/t)^3$；模三四条循环子群的三种二加二分拆满足 $(y+4a/3)^3=-\Delta/27$，故有一个有理分拆。其稳定子正是射影非裂正规化子 $D_8$。这直接给原 $E$ 的 $X_{\rm ns}^+(3)(\mathbf Q)$ 标记；详细同一原方程推导见 [R2003 §2](R2003-fixed-five-adic-trace-excludes-the-entire-original-Eisenstein-cubic-five-mod-twelve-branch.md)，该段分拆恒等式不使用 $p\equiv5\bmod12$。给定的 $t\in\mathbf Q$ 与原 $G_{K_0}$ 在 $p$ 处落在 $C_{\rm ns}(p)$ 的同一个 $E$ 配合，在 $J\ne0,1728$ 的非分歧开集得到 $x\in X_G(K_0)$。非 CM 已排两个特殊值。两个层的三商没有相等假设；在 $K_0$ 上源三角本身平凡。

对 $\mathbf F_p^\times$ 的每个奇乘法角色 $\alpha$ 且 $\alpha^2\ne1$，用 [R2054 Part I §1](R2054-an-absolute-prime-bound-on-the-original-common-cubic-field-branch.md) 已证的定四元数环面全奇主系构造取权二新系统 $g$。这项谱构造只依赖 $p$ 和 $\alpha$，不要求原三次域相等；原点及商改为本条的独立两标记。它给
$$L(g,1)L(g\chi_{-3},1)\ne0.$$
其有限三端为 $S_4\to S_3$ 所膨胀的两维标准表示，有限 $p$ 端为 $V_\alpha=\operatorname{Ind}_B(\alpha,\alpha^{-1})$。Kato 的秩零定理给 $A_g(K_0)$ 有限。这里的商是 $X_G$ 的实际有理 Hecke 商：$N_{\rm ns}(3)$ 在 $S_3$ 中的像是一条反射，固定线一维；$C_{\rm ns}(p)/\mathbf F_p^\times$ 在 $\mathbf P^1(\mathbf F_p)$ 上单传递，故 $V_\alpha$ 的 Cartan 固定线亦一维。两处全一级核固定空间正是所列有限型，其余素取标准球形向量。模曲线的有理 Hecke 分解中 $\pi_f^G$ 因而为一维，$g$ 的 Galois 轨给与 $A_g$ 有理同源的真因子。也可先在全 $3p$ 水平取 $g$ 分量，再作两个有限群平均；满行列式使这个平均是 $\mathbf Q$ 上的模对应。固定空间的三端不必改选成一个未下降的非平凡角色：任一上幺幂的两条三次本征线都与该反射固定线配对非零，以根单位基归一后二者都是 $q$ 单位（$q>p+1$）。

## 每个原分母素在同一尖的全部线性条件

若 $q\mid\operatorname{den} J$，R2 给 $q\equiv\pm1\bmod p$ 及 $p\mid v_q(\operatorname{den}J)$；素数 $q$ 因此严格大于 $p+1$。又因 $J=t^3$，$3p\mid v_q(\operatorname{den}J)$。良约化的 $X_G$ 在 $q$ 上原 Tate 点趋于一个尖 $c$。在同一个未歧局部扩张中选全标记、$\zeta_{3p}$ 和参数 $T=q_E^{1/(3p)}$，有
$$H=v_q T=v_q(\operatorname{den} J)/(3p)\ge1.$$
这里尖宽为 $3p$，因 $p$ 端非恒等上幺幂不在非裂 Cartan，三端非恒等上幺幂的 $S_3$ 像是三循环，不在该反射。潜乘二次扭不动所用中性标记；Tate 参数的单位部分可在未歧扩张开 $3p$ 次根。尖定义域在一个素于 $q$ 的分圆域中。每个上述 Hecke 商中 $[x]-[c]$ 的像为挠，因为取一真有理尖除子 $D$、$s=\deg D>0$，则 $[sx-D]$ 的像在 $K_0$ 上为挠，而 $sc-D$ 由 Manin–Drinfeld 为挠。此像在未歧扩张的良约化形式核中，因此为零。特别该商的各微分在 $c$ 到 $x$ 上积分为零。

为统一各 $\alpha$，固定一个代数数到 $\overline{\mathbf Q}_q$ 的嵌入、同一个尖标架和同一非平凡加性角色。把 $\mathbf F_{p^2}=\mathbf F_p(\tau)$，$d=\tau^2$ 为一固定非平方，射影标架取 $1,x+\tau$。按 $Ae_y=s e_z$ 时乘 $\alpha(s^2/\det A)$ 的主系整模型，$C_p$ 不变向量归一后在 $x\in\mathbf F_p$ 的坐标为 $\alpha(x^2-d)^{-1}$。任何实际尖的同一基变换分解为一个上三角及 Cartan 元；Cartan 在该线上恒等，上三角只给非零加性频率 $a\in\mathbf F_p^\times$ 和可随 $\alpha$ 变化的单位标量，$a,d$ 对所有 $\alpha$ 相同。三端的反射固定线在该尖的首次 Whittaker 频率为单位。与规范 $g(z/(3p))$ 作比较，分裂对角固定线在 $p$ 的 Whittaker 正规化是 $\alpha$ 的 Gauss 和，乘共轭为 $\pm p$，故是 $q$ 单位；在三端只有素于 $q$ 的常数。由于 $q$ 不除两有限群阶，特征分量与所有平移在自然整格上可取整。详见[同尖的整微分正规化](../notes/2026-12-07-the-cyclotomic-whittaker-integer-at-an-original-diagonal-cubic-cusp.md)的 Gauss 比较与整格证明，本处 Cartan 角取平凡。若 $a_n$ 为所得 $T$ 展开系数，则 $a_n$ 全整，$a_1$ 与下式仅差 $q$ 单位。对 $n\ge2$ 有 $(n-1)H-v_q(n)>0$，所以零积分除 $T$ 后给出同一个剩余域中的真等式
$$\sum_{x\in\mathbf F_p}\alpha(x^2-d)^{-1}\zeta_p^{ax}=0\qquad(\alpha(-1)=-1,\ \alpha^2\ne1).$$

## 同一有限域的 Fourier 反证

在剩余特征 $q$ 中令 $F(v)=\sum_{x^2=d+v}\zeta_p^{ax}$，$v\in\mathbf F_p^\times$。$q>p+1$ 保持所有所用根单位的阶。奇角色正交说明 $F(v)-F(-v)=0$；若二次号 $\eta$ 为奇，起初还允许 $F(v)-F(-v)=c\eta(v)$。但
$$\sum_{v\in\mathbf F_p}(1-\eta(d+v))(1-\eta(d-v))=p-\eta(-1).$$
从中去掉 $v=0,\pm d$ 至多损失 $8$，故有 $v\ne0$ 使 $d+v,d-v$ 同为非平方。两纤维均空，迫 $c=0$。现在 $F(-d)=1$，而 $F(d)=0$ 或为 $z+z^{-1}$，其中 $z=\zeta_p^{ax}$，$x^2=2d$ 时 $x\ne0$。后者若等于 $1$ 就有 $z^6=1$，与 $z$ 真阶 $p$ 冲突。因此没有原分母素 $q$。有理立方 $J$ 若整，其有理立方根也整。[R2003](R2003-fixed-five-adic-trace-excludes-the-entire-original-Eisenstein-cubic-five-mod-twelve-branch.md) 和 [R2027](R2027-three-original-neighbor-coefficients-and-uniform-eisenstein-integral-cube-exclusion.md) 对这两个模十二分支给所称跨曲线界。

对于不同 Cartan 商域 $K$，本构造原点一般只在 $K$ 上；若 $(\operatorname{disc}K,3p)=1$，本族 $w(g)=+1$，而 $w(g\chi_K)=\chi_K(-(3p)^2)=-1$。这说明将该秩零论证搬到所有原商域时确会碰到不同的中央值。非立方的原 $K_0$ 异三商支也没有本稿所用的有理 $t$。

## 审核、查重与准确结论

源稿 f4c0263d69dc9032c9f3d14a114091a484a4f629，global 写；root 全文复核了原模三分拆、两个独立标记的同一 $K_0$ 点、实际一维 Hecke 固定空间、未歧 Tate 深度、同一剩余域中的所有奇角，以及唯一缺失二次角的空纤维补足。root 直接重读 R2003 全文与 R2027 全文，绝对界只调用后者原整立方的已证结论。谱构造及整格比较使用正式 R2054 Part I；其引用的 Waldspurger（Cai–Shu–Tian §2 式(2-1)）和 Kato 14.2、14.3 的实际假设已在 R2054 的审核段逐项支付。

所得绝对常数适用于整个所述固定原 Cartan 域、有理立方 $j$ 的分支，既不要求原分母是平方，也不限制分母支撑。没有推出全部原二次域或非立方 $j$ 的 Serre 一致性；全课题仍在进行。
