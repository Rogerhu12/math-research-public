# R1681　原 good CM 形式族的平方 Frobenius 下降与有理盘首位的无参数必要条件

2026-12-01。取原 $p=6k-1\equiv11\bmod12,\ p>37$，$W=W(\overline{\mathbf F}_p)$（计算可在原有限未分歧底上完成），$\sigma$ 为 Witt Frobenius。R1636.(6–8) 在实际 $\kappa_H=1$ 的 standard Honda 框中固定物理源的整 fine 坐标 $v_{\rm src}$、源参数 $u_H$、零截面和实际积分。下证 $v_{\rm src}(u_H)$ 的所有系数逐个落在 $W(\mathbf F_{p^2})$；特别锁住 R1679 未商式的 $b_{\rm src}$ 的域。本文不使用未付的 source/target 有向六标记相等。

## 一、原源的 $\sigma^2$ 下降

这里只比较同一个 source 与它的第二次算术 Frobenius，无需将 target $B_1$ 认作 $\sigma\kappa_{\rm src}$。R1374 §§1–2、R1636.(6–8) 的物理 good source 坐标 $v=v_{\rm src}$ 满足 $a_{\rm src}=(1-v^3)^{1/3}$，取常项一的根；在该 fine 图的短模型是
$$
 {\cal E}_v:\ y^2=x^3+3a_{\rm src}v\,x+1-2a_{\rm src}^3
       \quad\text{于 }\mathbf Z_p[[v]] .
$$
忘去质异于 $p$ 的 level 只在这里取该实际族的形式群。标记的 étale 提升唯一；不将 source 的有向六基与 target 的六基认同。旧 $b$-平面在此处的加性方程必须先运回这个 good 图。

复核标准 Honda 的平方 Frobenius。HS.(2) 取 $\kappa_H=1,\ v_1=u_H,\ v_i=0$ 对 $i>2$。于 $u_H=0$ 它的对数是 $\ell(T)=\sum_{j\ge0}p^{-j}T^{p^{2j}}$，故 $\ell(T^{p^2})=p(\ell(T)-T)$。$Y=\ell^{-1}(pT)\in pT\mathbf Z_p[[T]]$：在这个完整理想迭代 $Y=pT-\sum_{j\ge1}Y^{p^{2j}}/p^j$，每项保持该理想且差的 $p$ 阶至少增加 $p^{2j}-1-j\ge1$。由整形式群和式 $[p]T=\mathcal F_{0,1}(Y,T^{p^2})$，其闭残纤维实际有 $[p]_{H_0}=\mathrm{Fr}_{H_0}^2$。另一方面 $E_0:y^2=x^3-1$ 的迹为零，因为 $x\mapsto x^3$ 置换 $\mathbf F_p$，对 $x$ 的二次角色和为零；Frobenius 特征方程给 $\mathrm{Fr}_{E_0}^2=[-p]$。

令 $\iota:\widehat E_0\to H_0$ 是 R1636 使用的那一个闭纤维标记；$\sigma$ 是未分歧系数 Frobenius。上述两模型均在 $\mathbf F_p$。Frobenius 自然性给 $\iota^{\sigma^2}\circ[-p]=[p]\circ\iota$，从而 $\iota^{\sigma^2}=[-1]\circ\iota$；预合成有限忠实平坦的 $[p]$ 可消去，也可在单参数幂级数上以其非零 $p^2$ 首项直接验单射。对 $\mathbf Z_p[[v]]$ 这套物理族，分别以 $\iota$、$-\iota$ 标记的 $p$-可除群形变通过该族自身的 $[-1]$ 同构。故通用 marked deformation 的分类基映射相同；并没有把 $[-1]$ 当固定有向六基的自同构。标准通用族 $\mathcal F_{u,1}$ 的系数在 $\mathbf Z_p[[u]]$，物理形式群亦由上式定义于 $\mathbf Z_p[[v]]$，于是对所给分类映射 $u=u(v)$ 逐系数施 $\sigma^2$，所得正是 $-\iota$ 的分类映射。由唯一性 $u(v)^{\sigma^2}=u(v)$。其复合逆同样 $\sigma^2$ 不变。R1636.(7) 保真实零截面且一次系数为单位，故
$$
 \kappa_{\rm src},\,\beta_{\rm src}\in W(\mathbf F_{p^2})^\times,
       \qquad b_{\rm src}\in\mathbf F_{p^2}. \tag{1}
$$
这里的标记是原 standard Honda；任意带新外系数的再参数化不能拿来替代 (1636.6)。无须计算 $b_{\rm src}$ 即有 $b_{\rm src}^{p^2}=b_{\rm src}$，但没有从中推出 $b_{\rm src}^p=b_{\rm src}$。

## 二、原一次有理数字的无 $\kappa_{\rm src}$ 检验

取 R1679 的 $\widehat w=[w_0]\in\mathbf Z_p^\times$、$\widehat x_{\rm T}=[w_0]/[\bar\beta_{\rm src}]$ 与实际 $\mathcal M$，记 $D=\bar\beta_{\rm src}^{-1}R_0'(x_0)$。按同一 Teich 参数保全部核、实际 ordinary 和上尾，
$$
 N_{\rm T}=-\bar K_\diamond\{\overline{ C_\star(\widehat x_{\rm T})/p}+D_\star\}+G_\star \in I/pI .
$$
若原盘有同一个有理的下一数字 $c\in\mathbf F_p$，R1679 未商恒等式严格给 $N_{\rm T}=(b_{\rm src}w_0-c)D$。由 (1) $b_{\rm src}w_0-c\in\mathbf F_{p^2}$；故对 $V=I/pI$，
$$
                  N_{\rm T}^{p^2}-N_{\rm T}D^{p^2-1}=0
                \quad\text{于 }\operatorname{Sym}^{p^2}_{\mathbf k}V . \tag{2}
$$
因为此幂差是 $\prod_{a\in\mathbf F_{p^2}}(N_{\rm T}-aD)$（需要时先在 $\overline{\mathbf F}_p$ 作忠实扩标）。这是保留 Teich 首位和全部有限源、同时免去计算 $b_{\rm src}$ 的必要条件。用同样方法施于两条实际 whole 测试，可在每个 $D_i\ne0$ 的槽检验 $(N_{{\rm T},i}/D_i)^{p^2}=N_{{\rm T},i}/D_i$；若导数为零，其对应 $N_{{\rm T},i}$ 仍必须为零。通过 (2) 本身只给 $\mathbf F_{p^2}$ 中的公共比例，有理下一位仍须 $N_{\rm T}/D-b_{\rm src}w_0\in\mathbf F_p$。这不在可能非约化的 Hecke 代数中取消因子，也不把 $D_i$ 不同的两行分别拟合。未将 actual $\iota$ 本身、其 Hodge 微分线性因子、所有 $W$-标量或 $\Omega$ 逐项宣布在 $\mathbf F_{p^2}$。关于 $B_1$ 与 $\sigma\kappa_{\rm src}$ 的整关系须另付原标记，本文没有使用。

来源：R1374 §§1–2；原 Honda 源札记 HS.(2–4) 与原商靶札记 HT.(1–6)；R1636.(6–8),(23–24)，R1651.(15–20)，R1676 与 R1679。

## 独立核验

global_route 对冻结稿 e7a01b0353d63fe0520ead7cbf12e7fedbc3262e 全文独核 PASS。root 终核标准 Honda 对数的 pT 完备理想迭代、闭纤维 [p]=Fr² 与物理曲线 Fr²=[−p] 的号；自然性取消 [p] 只为得原标记的反不变，不把标记本身宣布定义于 Fp²。实际 [−1] 给两个 framed 形变等价，因此分类基及其复合逆 σ² 不变；没有使用有向六基自同构。另核 Sym(V) 中公共比例与 D=0 分支。带闭纤维同构的形变比较可用 [Katz, Serre–Tate local moduli, Theorem 1.2.1，印 p.143](https://web.math.princeton.edu/~nmk/old/serretatelocmod.pdf#page=6)；root 已读取作者站该定理原文的检索摘录，直接 PDF 获取超时，未声称读取全篇。全部纸证，无数学程序。
