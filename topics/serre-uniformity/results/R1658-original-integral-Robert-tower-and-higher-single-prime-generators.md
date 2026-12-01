# R1658　原 Robert 塔中同一 Mordell 点的高阶数、导数校准及严格类群生成元

2026-12-01，Astra-serre-24b8836b-20261126，o2_gaussian_resume。全文纸证。沿 R1656 的秩一原分支及整模型、满导子 $\mathfrak m=p\mathfrak f$、平滑 $\mathfrak a$、$E=A_*$、$V=E[p]$、$D=D_1$、$z=\lambda\delta_pW$、$z_p=\eta_p$。记 $D_n=K(E[p^n])$、$V_n=E[p^n]$、$C_n=\operatorname{Gal}(D_n/K)$、$e=p^2-1$；$C_1=C$。下文的 $b=b(\ell)$ 为 R1652 的**局部可除深度**，不是 R1656 的模 $p$ 有符号 Tate 商值。给每个 $\ell\in B$ 记 $j=v_p(\ell+1)$。我们把 R1656 从非零首槽扩到每个 $\bar W_\ell$ 的 $p$ 主分量非零的原位，即使它的首槽为零。

## 1. 不除以任何分歧 $p$ 次数的整张量投影

$r_n:E[p^{n+1}]\to E[p^n]$ 为乘 $p$，圆分侧的对应映射为取 $p$ 次幂。取原 $\xi,\Omega,S_f$，置 $P_n=\xi(\Omega/\psi((p))^n)$；好超奇的 $\psi((p))=-p$，故 $[-p]P_{n+1}=P_n$。以同一 $\Theta=\Theta_{E,\mathfrak a}$ 取
$$
 u_n=\prod_{\epsilon(y)=1}\Theta(P_n+[y]S_f)
     =N_{K(p^n\mathfrak f)/D_n}\Theta(P_n+S_f)\in\mathcal O_{D_n}^\times .
$$
原射线算术 Artin 为 $(x,y)\mapsto x\epsilon(y)$；核仍恰用 $x=1,\ \epsilon(y)=1$ 表示。$C_n=(\mathcal O_K/p^n)^\times$，可以用 Rubin Cor.5.20 或同一 CRT 配 $\epsilon(-1)=-1$ 直接得到。相邻核在 $P_{n+1}$ 上的 $p^2$ 个轨道值是 $P_{n+1}+E[p]$。Rubin Th.7.6 的精确分布给
$$
 N_{D_{n+1}/D_n}u_{n+1}=u_n:
$$
乘完该轨道后平移点变成 $[-p y]S_f$，而 $\epsilon(-p)=\epsilon(-1)\epsilon(p)=1$，所以全部有向 $y$ 仅重排。[Rubin，Cor.5.20、Th.7.6、Def.8.1 与 Prop.8.2(iii)](https://swc-math.github.io/notes/files/99RubinCM.pdf#page=37)。

取 $\mathbf Z_p$-线性映射 $A:\mathbf Z_p(1)\to T_p E$，各级映射记 $A_n$。这些映射在 $G_{D_n}$ 上等变，因为源靶的第 $n$ 层在 $D_n$ 有理。选其模 $p$ 值如下。在 $C$ 上取平均后，$v_0\otimes A_1$ 给 $\operatorname{Hom}_C(S^\vee(1),V)$ 的任意指定元。其中 $v_0=e_\chi u_1$ 是原 $S$ 的非零生成元；平均会自动杀掉 $u_1$ 的其它角色。确实先固定一次原 $\iota$ 以把张量对比为 $S\otimes S^\vee$ 的平均，$A_1$ 对应一个 $\mathbf F_p$ 泛函 $a$。对每个 $h\in\operatorname{End}_C(S)=k$，$h$ 与该平均端同态之积的矩阵迹是 $a(hv_0)$。所有迹为零就迫 $a=0$，而源与平均目标各维二，故是同构。选 $A_1$ 使平均恰为原 $\iota$，再作任一 $\mathbf Z_p$-线性提升，所有层、所有素数共用这个 $A$。这里未将 $A$ 当作 $C_n$-等变的识别。

用 $\delta_n^\times$ 表乘法 Kummer 构造。定义
$$
 Z_n=\frac{1}{2e}\operatorname{Cor}_{K/\mathbf Q}
            \operatorname{Cor}_{D_n/K} (A_n)_*\delta_n^\times(u_n)
       \in H^1(\mathbf Q,V_n).
$$
因 $2e$ 是单位，分母有定义。第一级正是 $z$：先限制至 $D$ 就是所定的 $C$ 平均，随后对复共轭取正投影（$\iota$ 本已 $\Delta$ 等变）；剩余限制单射。更高层 $r_{n,*} Z_{n+1}=Z_n$。具体地先在 $D_{n+1}$ 对系数取 $r_n$，所留的是 $\operatorname{res}_{D_{n+1}/D_n} A_n$ 作用于 $\delta_n^\times(u_{n+1})$；然后先作这相邻两层的核限制，由映射的函子性以及 Kummer 与**范数**相容，恰成 $(A_n)_*\delta_n^\times(Nu_{n+1})$。不能把 $u_{n+1}$ 当成 $u_n$ 的限制并乘 $[D_{n+1}:D_n]=p^2$。也无须把 $|C_n|$ 取逆。

所有 $q\ne p$ 上，该单位在 $D_n$ 的 Kummer 类未分歧；$E/D_1$ 在这些位好（R1638 及 R1647），故在 $D_n$ 未分歧条件即有限条件。推 $A_n$ 不添惯性；Kummer 的核限制对应点的迹，保有限，无需反除 $[D_n:K]$。实位为零。在 $p$，$\delta_{n,E}W$ 生成整个有限线，因为 R1649 的 $W$ 在 $\mathbf Q_p$ 对 $p$ 原始，$E(\mathbf Q_p)[p]=0$ 且点群完备秩一。用全局类 $Z_n,\delta_{n,E}W$ 互反，其余位有限自正交，故 $Z_{n,p}$ 与有限线配为零。有限线自正交，遂 $Z_n$ 亦普通。R1649 的 $\Sha(E/\mathbf Q)[p^\infty]=0$ 给全普通群恰由 $\delta_{n,E}W$ 生成。因此有唯一的 $\lambda_\infty\in\mathbf Z_p^\times$，模 $p$ 为已选 $\lambda$，使得
$$
                            Z_n=\lambda_\infty\delta_{n,E}W
                      \quad\text{对所有 }n\ge1.                       \tag{1658.1}
$$
$\lambda_\infty$ 可以依赖 $A$ 的整提升；其对所有 $\ell$ 与层 $n$ 共用。

## 2. 在实际 $\ell$ 分裂的层上形成有理导数

固定 $\ell\in B$。令 $H/K$ 为 R1656 的 $M=p^j$ 次射线子域，$\langle\sigma\rangle=\operatorname{Gal}(H/K)$；$H$ 在 $\mathfrak l=(\ell)$ 全驯分歧、$D_n/K$ 在此无歧，故 $L_n=D_nH$ 到 $D_n$ 仍有同一 $M$ 次循环群。仅在 $1\le n\le j$ 构造以下导数，此时 $\mathrm{Fr}_{\mathfrak l}=[-\ell]$ 在 $D_n$ 的作用真为一。用同一 $\ell$ 挠生成元 $T$ 定
$$
 U_{n,\ell}=N_{K(p^n\mathfrak f\mathfrak l)/L_n}
                      \Theta(P_n+S_f+T).
$$
有向 CRT 乘积为对 $\epsilon(y)=1$ 和 $\gamma\in G_0=\ker(k_{\mathfrak l}^\times\to\operatorname{Gal}(H/K))$ 之全部 $\Theta(P_n+[y]S_f+[\gamma]T)$。取 $L_n/D_n$ 整范数时，原分布先给 $\Theta([\ell](P_n+S_f))/\Theta(P_n+S_f)$ 的 $K(p^n\mathfrak f)/D_n$ 范数；用函数的偶性及上述 $\mathrm{Fr}_{\mathfrak l}=1$ 才得一。对 $n+1\le j$，亦有 $N_{L_{n+1}/L_n}U_{n+1,\ell}=U_{n,\ell}$：按第1节乘 $p$ 挠轨道，并用 $-p\in\mathbf F_\ell^\times\subset G_0$。原 $\ell$ 超奇约化仍给 $\bar U_{n,\ell}=\bar u_n^{(\ell^2-1)/M}$。

取 $U_{n,\ell}=t_n/(\sigma t_n)$、$\alpha_{n,\ell}=N_{L_n/D_n}t_n\bmod D_n^{\times M}$。相邻范数相容：$N_{L_{n+1}/L_n}t_{n+1}/t_n$ 被 $\sigma$ 固定，所以两个 $\alpha$ 范数之间只差 $D_n$ 元的 $M$ 次幂。定义
$$
 K_{\ell,n}=\frac{1}{2e}\operatorname{Cor}_{K/\mathbf Q}
      J_*\operatorname{Cor}_{D_n/K}(A_n)_*\delta_n^\times(\alpha_{n,\ell}),
                    \qquad J=[\sqrt{-d}].
$$
$\alpha$ 在模 $p^n$ 意义有定义；$J$ 在 $K$ 上是实际整自同态。$cJc^{-1}=-J$，故回 $\mathbf Q$ 正好在乘 $J$ 前对 $K$ 上的类作反投影。和第1节相同的相邻核限制证明 $r_{n,*}K_{\ell,n+1}=K_{\ell,n}$。第一级等于 R1656 的导数：$C$ 的按 $1/e$ 平均给先前 $a v_0\mapsto a e_\chi\alpha_{1,\ell}$ 与 $\iota$ 的合成，取反投影及乘 $J$ 的次序也相同。$p,\ell$ 外的赋值都是 $M$ 的倍数，故和第1节一样，在 $D_n$ 上先有限、再以各核限制保留有限。这包括原 $2,3,d$ 及所有可变扭位。

在 $w\mid\ell$，$D_{n,w}=K_{\mathfrak l}$，在 $w'\mid w$ 用同一个局部均匀元定 $\zeta_{w,n}=\overline{\pi_{w'}/\sigma\pi_{w'}}^{M/p^n}$ 的提升。对 $\alpha$ 的赋值，精确有
$$
 v_w(\alpha_{n,\ell})=
       \log_{\zeta_{w,n}}\widetilde{\bar u_{n,w}^{(\ell^2-1)/p^n}}\pmod{p^n}.
$$
证明同 R1656 §3：比较 $t_n/\sigma t_n$ 之单位剩余再升 $M/p^n$ 次。$\ell$ 在 $H_{w'}/K_{\mathfrak l}$ 仍是范数，故 $\alpha_{n,\ell}$ 的整个当地幂类是该赋值次的 $\ell$；剩余单位是 $M$ 次幂，主单位可除以 $p^n$。每个 $C_n$ 共轭在 $w$ 的 Kummer 惯性就把其旧 $u_n$ 的算术 Frobenius 值乘 $\log_{\zeta_{w,n}}\theta$，其中 $\theta=\tau(\ell^{1/p^n})/\ell^{1/p^n}$。在求核限制时因 $\mathfrak l$ 在 $D_n/K$ 全裂，全部 $C_n$ 共轭的**和**与同一标量交换，恰给第1节 $Z_n$ 所用的共轭和，并未除去其中的 $p$ 因子。复共轭送 $\sigma$ 至 $\sigma^{-1}$，这使 $\log_{\zeta_{gw,n}}(g\theta)=\varepsilon_K(g)\log_{\zeta_{w,n}}(\theta)$；由 $J$ 的反号，导数在取有理核限制后恰作用在 $Z_n$ 的正投影上。结论是
$$
 K_{\ell,n,D_{n,w}}(\tau)=\log_{\zeta_{w,n}}(\theta)\,J s_{w,n},\quad
 K_{\ell,n,D_{n,w}}(\mathrm{Art}_w\ell)=0,\quad
 s_{w,n}=Z_n(\mathrm{Fr}_w)
       =-\lambda_\infty[(\ell+1)/p^n]\bar W_\ell .                    \tag{1658.2}
$$
末式在原好模型中取 $p^n$ 原像后施 $\Phi_\ell^2-1=[-\ell-1]$；$\lambda_\infty$ 取模 $p^n$ 的任一整提升。同样的 $\Phi_\ell$ 在 $E[p^n]$ 上平方为一，$p$ 奇给正负两个自由秩一特征格。可取一个正格生成元 $X_{w,j}$ 提升原剩余 Tate 商的 $X_w$，然后以实际乘 $p$ 相容地定出各 $X_{w,n}$。在最高层定 $\zeta_{w,j}=e_{p^j}(JX_{w,j},X_{w,j})$，它为原始根，决定实际 $\sigma$；低层的 (1658.2) 则自动有相同规范。这一提升仅在 $E$ 自己的正格内选择；$F_*[p^n]$ 没有用于这些识别。换任一允许的 $X_{w,j}$ 只改变单位尺度及相应生成元，阶数判据不变。

## 3. 本位的二倍阈值与一层未知残类的恢复

记 $s_{w,n}=2t_{\ell,n}X_{w,n}$。R1649 的循环 Sylow 阶为 $p^j$，故对所有 $n\le j$，
$$
               v_p(t_{\ell,n})\text{ 截到 }n=\min(b,n),\qquad
 b=\sup\{a:W\in p^a E(\mathbf Q_\ell)\}.
$$
$\bar W_\ell$ 的 $p$ 主分量非零时 $0\le b<j$，若该分量为零则 $b=\infty$。对 (1658.1) 与 (1658.2) 互反，除 $p,\ell$ 各位有限正交。在 $D_{n,w}$ 上的驯–未歧配对由 $4t_{\ell,n}^2/p^n$ 读取，只有固定杯积顺序的共同符号；$\mathbf Q_\ell$ 上的不变量须除以二。由于 $(Z_n)_p$ 生成自正交有限线，所以
$$
           K_{\ell,n,p}\text{ 有限}\quad\Longleftrightarrow\quad
                             2b\ge n .                                 \tag{1658.3}
$$
该本位判据也可直接以两条实际满导子 Kummer 类作当地配对。$H$ 在 $\mathfrak p=(p)$ 全裂，故在该盘以真单位 $U_{n,\ell}^{\sum i\sigma^i}$ 代 $\alpha_{n,\ell}$；当地核限制与配对的投影公式，把 $J A_n$ 作用的这个单位和 $\operatorname{res}_{D_{n,w}}(Z_n)_p$ 的配对取当地不变量后乘 $1/(2e)$。后者由第1节所有共轭 $u_n$ 的实际和获得。这是带系数映射的当地 Hilbert 配对，未以某个浅层乘法导数代替整 $p^n$ 配对。

若 $0<b<\infty$，取 $n=b+1\le j$。因 $2b\ge n$，有唯一 $c_{\ell,n}\in\mathbf Z/p^n$ 将 $K_{\ell,n}-c_{\ell,n}Z_n$ 在 $p$ 的**整个值**校成零。记所得类为 $Y_{\ell,n}\in\mathcal F_{n,\{\ell\}}$。它在 $\ell$ 的惯性由 (1658.2) 恰阶 $p$；$Z_n$ 在 $\ell$ 未分歧。严格单素群到该处的奇异商单射，因为全普通群由 $Z_n$ 生成而在 $p$ 严格的普通群为零；$\ell$ 好且 $\ell\ne p$，有限条件就是未分歧。因此 $Y_{\ell,n}$ 的全域阶恰为 $p$。

在 $V_1\hookrightarrow V_n$ 的真实包含下，$Y_{\ell,n}$ 有唯一全域原像 $Y_\ell\in H^1(\mathbf Q,V_1)$。确实 $V_{n-1}\hookrightarrow V_n$ 诱导 $H^1$ 单射（商 $V_1$ 没有有理不动点），而 $[p]Y_{\ell,n}=0$，故在 $V_n\to V_{n-1}$ 的像零；长正合列给存在性，唯一性用 $V_{n-1}(\mathbf Q)=0$。同理在 $p$，$E(\mathbf Q_p)[p]=0$ 使包含诱导单射，故仍严格。在任一其它应有限的地方，局部有理点 Kummer 商的条件等价于到 $H^1(\mathbf Q_q,E)$ 的像为零；两次包含到 $E$ 的箭头相同，所以反降保有限。$Y_\ell$ 非零且在 $\ell$ 的惯性非零，由 R1654 的真实单素维数，它生成 $\mathcal F_{1,\{\ell\}}$。将惯性缩为原 $3m_\ell a_\ell i_w$ 所得的唯一倍数，正是 R1656.9 的该零指标残项。这里通过**包含反降**，不是取 $V_n\to V_1$ 的商映射；后者在这些位可以给零。

结合 R1656，不论首层 $b_{\ell,z}$ 是否为零，凡 $\bar W_\ell$ 的 $p$ 主分量非零的实际 $\ell$，在原 $\eta-z$ 分解中的所需导数项均已构造。当 $B$ 全部如此，就得到整个原指定类的导数表示。若某 $\bar W_\ell$ 的 $p$ 主分量为零，则所有 $n\le j$ 的 (1658.2) 都失去惯性，(1658.3) 使该导数在全域普通线上；该位的原非零单素类仍保留在 R1654 的精确群中，本文的该素数导数不生成它。未从未知 Mordell 约化或未知类群判定原全支不存在。

另若 $0<b$ 且 $2b\le j$，改取 $n=2b$，同一校准给出惯性和全域阶均为 $p^b$ 的 $Y_{\ell,2b}$。R1654 的严格单素群在此层恰长 $b$，所以这是一个整生成元。对任何 $t\ge2b$，真包含 $V_{2b}\hookrightarrow V_t$ 保有限且保严格，在全域 $H^1$ 上单射；像仍阶 $p^b$，而 R1654 的该群长度仍为 $b$，故也生成。对 $1\le t<2b$，将它先乘 $p^{b-\min(t,b)}$，再按上述长正合列从 $V_t$ 唯一反降，得到阶 $p^{\min(t,b)}$ 的生成元。每个结论经 R1654 的实际理想范数及 $G_{t,\{\ell\}}$ 等变类群识别成立；未把系数包含和范数降层当成同一箭头。

## root 独立核验

主会话与 global_route 分别全文纸核，并亲回读 Rubin Cor.5.20(ii–v) 及完整分布/范数原文。首层校准的平均是二维迹配对的同构；$A_n$ 仅需在 $G_{D_n}$ 等变即可，正文没有将它提升成 $C_n$ 的整模同构。相邻层先降系数，再用 Kummer–Norm 相容及核限制传递性，确实得到原 $u_n$；若误把 $u_{n+1}$ 当作下层限制才会多出 $p^2$，该替换未发生。$[-p]$ 作用只重排真实有向导子轨，$\alpha$ 的相邻范数差准确为 $M$ 次幂。

在非 $p$ 位，$D_n$ 上的好约化先把经 $A_n$ 后的未歧类认作实际有限类，随后点迹所给核限制保有限；此处无需 $A_n$ 来自曲线同源，也无需逆含 $p$ 的域次数。在 $p$，原始 $W$ 生成全有限线，全局互反及有限线自正交才把 $Z_n$ 放入普通 Selmer。已付的秩一与 $\Sha[p^\infty]=0$ 再锁定全层的同一 $\lambda_\infty$。

每个原 $\ell$ 在允许层真全裂，完整共轭和与同一驯标量交换，给 (2)，没有省略核限制的 $p$ 部。高层正、负特征格仅在 $E[p^j]$ 内选，未假 $F_*[p^j]$ 同模。规范 Weil 读数的平方准确给阈值 $2b\ge n$。在 $n=b+1$，校的是整个 $p$ 位有限值，严格普通核为零使全域阶等于奇异值阶 $p$。反降先用 $H^1(V_{n-1})\to H^1(V_n)$ 单射将 $[p]Y=0$ 变成低层像零，再用另一长正合列取得 $V_1$ 的真实包含原像；与商映射降层严格区分。其它地方通过同一 $H^1(E)$ 箭头反降有限，$p$ 无挠保证严格反降。

最后的 $n=2b$ 及任意层生成元用 R1654 的确切循环长度逐层核验。$b=\infty$ 时该整塔的惯性仍全零，正文准确保留这些原非零单素类。全文无数学程序。
