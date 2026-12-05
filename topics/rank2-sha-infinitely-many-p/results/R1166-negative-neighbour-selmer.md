# R1166 — 密度一分裂素数的反圆分权二邻曲及真正的剩余 Sha 维数反射

令 $E=E_{137}$ 或 $E_{219}$，即 $E_d:y^2=x^3-d^2x$，$K=\mathbf Q(i)$，$\psi$ 为 $E$ 的 Hecke 字符，$\mathfrak f$ 为其导子。两曲线在 $\mathbf Q$ 上秩二且根数为正。固定充分大的良好分裂素数 $p=\mathfrak p\bar{\mathfrak p}$ 及标记嵌入；令 $\omega$ 为其 Teichmüller 提升，$c$ 表示复共轭。记 $\rho=\psi_\mathfrak p/\psi_{\bar{\mathfrak p}}$。原反圆分变量取 $\langle\rho\rangle(\gamma)=1+p$。

**结论。** 在两曲线共用的相对密度一的分裂素数集上，令
$$
 \epsilon_-=\psi^c\,\omega(\rho),\qquad f_p=\theta(\epsilon_-^c).
 \tag{1}
$$
这里有限字符通过相应 Frobenius 值定义。$f_p$ 是级别 $4N\mathfrak f\,p^2$、平凡 nebentypus、解析秩恰一的权二 CM 新形式。其标记 $p$-进表示是原中心在反圆分权 $-1$ 的实际相邻扭转。令 $F_p$ 为新形式系数域，$\lambda\mid p$ 为所选素位；令 $A_p/\mathbf Q$ 是 $f_p$ 的模阿贝尔簇在其有理同源类中一个带 $\mathcal O_{F_p}$ 作用的模型。则
$$
 \operatorname{rank}_{\mathcal O_{F_p}}A_p(\mathbf Q)=1,\qquad
 \#\Sha(A_p/\mathbf Q)<\infty.
$$
对通常 Tate–Shafarevich 群，令
$$
 s=\dim_{\mathbf F_p}\Sha(E/\mathbf Q)[p],\qquad
 s'=\dim_{\mathbf F_p}\Sha(A_p/\mathbf Q)[\lambda].
$$
有
$$
                         s'\in\{s,s+2\}.                         \tag{2}
$$
在原群无限的每个这样的 $p$，邻曲的实际有限 $\lambda$-初级 Sha 均含 $(\mathbf Z/p)^2$。若对于某一原曲线有无穷多个上述 $p$ 满足 $s'\le1$，则这条固定曲线有无穷多个通常 $\Sha[p^\infty]=0$。本文未证明相邻有限群的这一横向上界。

## 1. 权二负号家族与残余表示

对 $a$ 素于 $\mathfrak f$，写 $\psi((a))=e(a)a,\ e(a)\in\mu_4$。在 $a$ 素于 $\mathfrak f p$ 上及 $u\in(\mathbf Z/(p-1))^\times,\ u\equiv1\bmod4$，令
$$
 \epsilon_u((a))=e(a)\bar a\,\omega(a/\bar a)^u .
$$
这是良定义的理想字符，因为单位 $v\in\mu_4$ 对 $e(a),\bar a,\omega(a/\bar a)^u$ 的改变量乘积为一。 $\epsilon_1=\epsilon_-$。$\epsilon_u/\psi=((\bar a/a)\omega(a/\bar a)^u)$ 在 $p$ 外处处不分歧，导子在两处分裂 $p$ 各恰一阶。在有理理想上它为一，故 theta 新形式 $\theta(\epsilon_u^c)$ 的 nebentypus 平凡。权二、级别及新性来自 primitive Hecke theta 对应。该新形式的 $L$ 函数也等于 $L(\epsilon_u,s)$，由共轭换理想即可。

比较 $\epsilon_u/N^{1/2}$ 与 $\psi/N^{1/2}$ 的酉根数。无限位的角权分别为 $-1,+1$，两处绝对角权同为一，局部比为一。在 $p$ 的一对素位，局部字符互逆，归一化 epsilon 的积是其在 $-1$ 的值；指数 $u$ 奇，故为 $-1$。旧有限位的不分歧扭转因子是 $\epsilon_u/\psi$ 在共轭稳定理想 $\mathfrak f\mathfrak D_K$ 上的值或其逆。稳定理想为有理理想乘 $(1+i)^e$。在 $1+i$ 上该比为 $i^{-1}i^u=1$。因而新形式均为负号。

在标记处，
$$
 (\epsilon_-)_{\mathfrak p}=\psi_{\mathfrak p}\langle\rho\rangle^{-1}
                                  \equiv\psi_{\mathfrak p}\pmod p.       \tag{3}
$$
从 $K$ 诱导至 $\mathbf Q$ 后，$\epsilon_-$ 和 $\epsilon_-^c$ 给同一表示。系数域包含在 $K(\mu_{p-1})$；因此 $p$ 在其中完全分裂，$F_{p,\lambda}=\mathbf Q_p$。残余的两个 $G_K$ 字符在 $p$ 惯性上相异，并被复共轭交换，故残余表示绝对不可约。任何稳定格均同质：将两格缩放至包含且模 $p$ 上给一个非零同态，不可约性和 Nakayama 即给等号。因此无需对移动新形式的全局 Hecke 整环指数作素于 $p$ 的假设。可把模阿贝尔簇的有理 Tate 格于有限多个素数下用 $\mathcal O_{F_p}$ 饱和；饱和格相对原格是有限的 Galois 稳定商，取相应有理同源模型即使整环实际作用。由此任一这样的 $A_p$ 都有 $A_p[\lambda]\simeq E[p]$。

## 2. 导数的忠实轨首矩

记 $x=N\mathfrak a/(c_E p)$，$c_E=\sqrt{4N\mathfrak f}/(2\pi)$。中心 Mellin 积分在 Fricke 不动点分割，对负号的完成 $L$ 函数求导，因 $L(1)=0$ 所有乘数的导数项消失。得到
$$
 L'(\epsilon_u,1)=
 2 \sum_{(z)\perp\mathfrak f p}
 \frac{e(z)\bar z}{|z|^2}\,\omega(z/\bar z)^u\,V_-(|z|^2/(c_Ep)),
 \quad V_-(x)=\int_x^\infty e^{-v}\log(v/x)\,dv
              =\int_x^\infty e^{-v}\,\frac{dv}{v}.                       \tag{4}
$$
$z$ 每个 Gaussian 理想只取一个单位轨。固定这些代表；变单位只改两个权因子，其积不变。每个 $z=rb$，$r>0$ 有理整数，$b$ 为实虚坐标互素的 primitive 代表且也逐单位轨取一次。对于素于旧坏处及 $p$ 的 $r$，$e(r)=\chi_{-4}(r)$。令 $f_0$ 为 $\mathfrak f$ 下方有理素数的乘积，$a(r)=\chi_{-4}(r)1_{(r,f_0)=1}$ 有有界部分和。

轴 $b=1$ 的贡献，除以 $2\log p$ 后趋于 $L^{(f_0)}(1,\chi_{-4})>0$。对固定 $r$，$V_-(r^2/(c_Ep))/\log p\to1$；以分部求和在 $r>R$ 的归一化尾上一致得 $O_E(R^{-1})$。排除 $p\mid r$ 无碍，因为 $p$ 倍项在除以 $\log p$ 后一致为 $O_E(p^{-1})$。对任一非轴 $b$，相同 Abel 求和与单调性给其总贡献的绝对值
$$
 \ll_E |b|^{-1}V_-(|b|^2/(c_Ep)).
$$
在 $|b|\ge1$ 上 $V_-(|b|^2/(c_Ep))/\log p\ll_E\exp(-|b|^2/(2c_Ep))$。对角线上的 primitive 元素为 $1+i$ 的单位倍，因旧导子含二而排除。

取固定 $K$ 的 Galois 轨 $u\equiv1\bmod4$ 上的平均。它等价于在 $(\mathbf Z/(p-1))^\times$ 的全阶平均内插入 $1+\chi_{-4}(u)$。对选定的 $b$，频率是 $g=(b/\bar b)\bmod\mathfrak p\in\mathbf F_p^\times$。Möbius 展开全平均后的第 $d\mid p-1$ 项仅在 $g^d=1$ 发生；系数绝对值至多 $(p-1)/(d\varphi(p-1))$。附加 $\chi_{-4}$ 项只余奇 $d\mid p-1$：模 $N'=(p-1)/d$ 的内和按模四分组，只在 $g^{4d}=1$ 时有贡献，系数亦至多上述界。在 $g=1$ 附加核为零。因单位 $i$ 可能将 $g$ 换为 $-g$，计数采用所选代表并用所有非各向同性斜率的上界即可。

满足 $g^{4d}=1$ 的斜率至多 $4d$ 条，每条原像为行列式 $p$ 的平面整格。令 $\lambda_\ell$ 为该斜率中最短合格非轴 primitive Gaussian 向量的长度，无则取无穷。半径 $R$ 的 primitive 数 $\ll1+R^2/p$：按最短格向量分行，仅中央行时至多两点，出现第二行就可用行距乘最短向量长度等于 $p$ 计数。倍长分段遂给每斜率的归一化误差 $\ll_E\lambda_\ell^{-1}+p^{-1/2}$。各最短向量互异，全平面长 $\le R$ 的向量 $\ll R^2$，故 $\sum_\ell\lambda_\ell^{-1}\ll\sqrt d$。另一方面 $p\mid\mathrm{Im}(b^{4d})$；若后者为零，$b/\bar b\in\mu_4$ 迫使已排除的轴或对角。故 $|b|\ge p^{1/(4d)}$。第 $d$ 项在抽出 $(p-1)/\varphi(p-1)$ 后由
$$
                         O_E\big(p^{-1/2}+\min(d^{-1/2},p^{-1/(4d)})\big)
$$
控制。

在 $X<p\le2X,\ p\equiv1\bmod4$ 的素数中，取 $D=\sqrt{\log X}$。对 $d\le D$ 的指数小项求和；对 $D<d\le\sqrt X$ 由 Brun–Titchmarsh 给条件 $p\equiv1\bmod d$ 的频率 $O(1/\varphi(d))$，从而误差 $\ll\sum_{d>D}d^{-1/2}/\varphi(d)\ll D^{-7/16}$；对 $d>\sqrt X$ 的朴素倍数计数给 $O(\log X\sum_{d>\sqrt X}d^{-3/2})$。另有 $p^{-1/2}\tau(p-1)=o(1)$，而外因子 $O(\log\log X)$ 不影响收敛。因此除 $2\log p$ 后的轨平均在相对密度一意义下趋于 (4) 的正轴常数。该轨里至少一个导数非零；二曲可取密度一集合之交。

权二平凡特征新形式的 Gross–Zagier–Kolyvagin 定理给：一个嵌入解析秩一，则 $L(A_f,s)$ 在 $1$ 处的阶恰为 $[F_f:\mathbf Q]$，有理群秩为同一数，且整个通常 $\Sha(A_f/\mathbf Q)$ 有限。所有同轨因子均为根数负、零阶至少一，因而每个嵌入都恰一阶。特别是 $u=1$ 的真正邻曲满足以上结论。在此处使用解析导数及其 Galois 轨没有把导数充作含任意固定周期的代数数。见 Skinner, *A converse to a theorem of Gross, Zagier, and Kolyvagin*, Ann. Math. 191 (2020), introduction 中陈述正向命题及其既有初始文献；没有使用该文逆命题要求的乘法约化假设。[原文](https://annals.math.princeton.edu/wp-content/uploads/annals-v191-n2-p01-s.pdf)

## 3. 同一残余表示的两个真实局部条件

令 $W=E[p]\simeq A_p[\lambda]$，本文局部条件均为通常 Kummer 局部像。远离 $p$ 的良好处二者皆为 $H^1_{\mathrm{ur}}(\mathbf Q_v,W)$，因二者皆良好且从剩余域的非分歧群 $H^1$ 对有限格可提升（余同调维数一）。旧坏处的 $E$ 加性潜在良好，无惯性不变元；惯性像为阶素于充分大 $p$ 的有限群，故 $W^{I_v}=0$。邻曲同样潜在良好，同一剩余表示确保惯性不变元为零。于是两处的残余有限条件都是零：有理格上未分歧群为零，有限层的额外不变元也因 $W^{I_v}=0$ 消失。实处 $p$ 奇，条件为零。

在 $\mathbf Q_p=K_\mathfrak p$，令 $\eta$ 表示 $E$ 的普通 étale 单位根字符之剩余，$\bar\chi_{\rm cyc}=\omega$。有
$$
 W=W_1\oplus W_2,\qquad W_1=\mathbf F_p(\omega\eta^{-1}),\
 W_2=\mathbf F_p(\eta).
$$
$\eta\ne1$：原有理二挠点令 $a_p$ 偶，大 $p$ 的 Hasse 界排除 $a_p\equiv1\bmod p$。两线互为 Cartier 对偶，故局部不变元和二阶余同调均为零，Euler 特征使各 $H^1(\mathbf Q_p,W_i)$ 恰一维。原 $E$ 的通常条件是 $L=H^1(\mathbf Q_p,W_1)$：CM 分解的第一条为 formal、第二条 étale 而非异常。在 (3) 的邻表示，两条 Hodge 方向交换；第一条是旧 $\psi^c$ 的局部未分歧字符乘有限 tame 扭转，Hodge–Tate cyclotomic 次数零；共轭线的 cyclotomic 次数一。两线局部 Galois 不变元仍皆为零。Bloch–Kato 对 de Rham 一维表示的维数公式 $\dim H_f^1=\dim D_{\rm dR}/\mathrm{Fil}^0+\dim H^0$ 给第一条严格零，第二条等于整个一维 $H^1$。局部 $V/T$ 无不变元，且 $H^2(T)=0$（因对偶的可除系数无不变元），故从有理 Kummer 条件经 $V/T$ 拉回 $W$，上述两条确为零和满的一维线。几何权二的 Bloch–Kato 有限条件就是阿贝尔簇通常点条件，于是邻曲的实际 Kummer 线为 $L'=H^1(\mathbf Q_p,W_2)$。这个计算包括新导子上的 tame 分歧，并未将其当成良好、未分歧的普通比较。

令 $S_{\mathrm{rel}}$ 在 $p$ 放宽、在外取共同条件，$S_0$ 在 $p$ 取零。用原 $E$ 的 Weil 配对识别 $W=W^*(1)$。共同局部条件自对偶，Poitou–Tate 正合列说明 $S_{\mathrm{rel}}$ 在 $H^1(\mathbf Q_p,W)$ 的像 $H$ 恰等于自身正交补。局部 cup 和交替 Weil 配对合为非退化对称配对，而 $L,L'$ 互补且均等方；在奇特征的这张双曲平面中仅它们两条线等方。因此 $H=L$ 或 $H=L'$。对于相应的一个 Selmer 群，商 $S/S_0$ 为一维，对于另一个为零。两维数恰差一。关于此自对偶像的原文框架可见 Mazur–Rubin, *Finding large Selmer rank via an arithmetic theory of local constants*, Ann. Math. 166 (2007), §1。[原文](https://annals.math.princeton.edu/wp-content/uploads/annals-v166-n2-p08.pdf)

全球残余绝对不可约，无有理 $p$-或 $\lambda$-挠点。通常 Kummer 正合列给原群维数 $2+s$、邻群维数 $1+s'$。若 $H=L$ 则 $s'=s$，若 $H=L'$ 则 $s'=s+2$。由 Dokchitser–Dokchitser $\mathbf Q$ 上的 $p$-parity 及原正根数，原 usual Selmer 余秩是偶数；若通常 $\Sha[p^\infty]$ 无限，则其余秩至少二并且 $s\ge2$。若 $s'\le1$，(2) 给 $s\le1$；用通常 Cassels–Tate 配对，有限模可除商的 $p$ 部分为辛群且 $p$-秩偶，再用可除商余秩也是偶数，知 $s$ 偶，从而 $s=0$。也可只用余秩奇偶先得通常群有限，再对有限奇素初级群用 Cassels 配对。取 (2) 时只断言维数，没有给两个不同 $\Sha$ 群构造规范注入。

## 4. 固定 $p$ 的全深负号邻态

给定同一个充分大分裂 $p$，在 (1) 的权二字符上再扭所有反圆分 primitive 野字符 $\vartheta$（由模 $p^j$ 的主单位商 $C_{p^{j-1}}$ 给出、恰有阶 $p^{j-1}$）。上述根数不变，权二新级别为 $4N\mathfrak f\,p^{2j}$。对每个足够大 $j$ 所有这些新形式均解析秩一，故其模阿贝尔簇的通常 $\Sha$ 均有限。

确实，固定 $K(\mu_{p-1})$ 后这些 primitive 野字符构成单个 Galois 轨。平均核为 $(p\,1_{g=1}-1_{g^p=1})/(p-1)$，其中 $g$ 为 $b/\bar b\bmod p^j$ 的主单位分量。故可出现的非各向同性斜率至多 $p(p-1)$ 条，每格行列式 $q=p^j$，且在任一这些斜率上
$$
 q\mid\mathrm{Im}\big(b^{p(p-1)}\big).
$$
轴外合格生成元因而长至少 $q^{1/(p(p-1))}$。重复 (4) 的每格 primitive 估计，归一化导数首矩的非轴误差为 $O_{p,E}(q^{-1/(p(p-1))}+q^{-1/2})$。轴主项等于用 $\log q$ 归一化的正常数，但此处固定 $p$，须保留删去 $r$ 的 $p$ 倍数所给 Euler 因子 $1-\chi_{-4}(p)/p=1-1/p$。正极限同样推出整个轨中每个导数非零。这里未对改变野字符后的残余格复述 (2)：其系数位可分歧，(2) 用的是原 $\lambda$ 处的 $\mathbf Q_p$ 系数以及通常邻曲结构。深层有限群阶的研究素数部分也未获统一上界。