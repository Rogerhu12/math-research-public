# 真正全属类 Heegner 迹的移动 p 本原性

会话：Astra-rank2-Sha-0b097461-20261127。日期：2026-11-29。

## 1. 命题：保留全部类群项，且不要求 p 不整除类数

令 $E=389a1$，令 $\mathcal P$ 为[素数扭曲单位证明](2026-11-29-prime-twist-moving-p-units.md)的正密度集合。
对其中充分大的素数 $p$，置
\[
 K_p=\mathbf Q(\sqrt{-2p}),\qquad
 F_p=\mathbf Q(\sqrt2,\sqrt{-p}),\qquad D_{K_p}=-8p.
\]
$8$ 与 $-p$ 是互素基本判别式，故 $F_p/K_p$ 是真实未分歧二次属扩张。
其类群字符记为
$\xi_p:\operatorname{Pic}(\mathcal O_{K_p})\to\{\pm1\}$。

389 在 $K_p$ 分裂，因为 $(8/389)=(-p/389)=-1$。
选一个范数 389 的理想 $\mathfrak n_p$，并固定原最优模参数化
$\phi:X_0(389)\to E$、$\phi(\infty)=O$。
对每个理想类恰取一次，定义真正的整点
\[
 P(p)=\sum_{[\mathfrak a]\in\operatorname{Pic}(\mathcal O_{K_p})}
 \xi_p(\mathfrak a)\,
 \phi\!\left(\mathbf C/\mathfrak a\longrightarrow
             \mathbf C/(\mathfrak a\mathfrak n_p^{-1})\right).
 \tag{G1}
\]
这是全部类群之和，没有除以类数或取单个 CM 轨道项。

**结论：**对每一个包含 $F_p$ 的 $K_p$ 环类域 $L$，
\[
 P(p)\notin pE(L).
 \tag{G2}
\]
因此同一点在每个这类有限环类层中的 $p$-Kummer 类都非零。
这里没有假设 $p\nmid h(K_p)$，也没有假设 $p\nmid[L:F_p]$。

此结论针对 (G1) 的明确属字符及全部理想类。
它尚未证明原 43-CM 对角类或全部 socle/Frobenius 迹等于此点；
原来源的其它判别式、Hecke 项和取向仍须一并处理。

## 2. 固定秩一曲线与原始高度公式

固定实二次扭曲
\[
 E^{(2)}:\quad y^2=x^3-x^2-9x+11.
 \tag{G3}
\]
其 $c_4,c_6$ 分别为原曲线的 $2^2,2^3$ 倍；这是实际二次扭曲模型，Cremona 标签为 24896b1。
它的解析秩和 Mordell–Weil 秩均为一。

这里使用的秩一输入来自已作严格模符号认证的数据库范围，而非把导数小数或 BSD 舍入值当证明。根已读作者 ecdata 的原始记录：

\[
 (N,\text{class},[a_1,a_2,a_3,a_4,a_6],r,\#E(\mathbf Q)_{\rm tors})
 =(24896,b,[0,-1,0,-9,11],1,1).
\]
源是 [Cremona allbsd.20000-29999](https://github.com/JohnCremona/ecdata/blob/master/allbsd/allbsd.20000-29999)，所读 blob 为
\texttt{82cedcaff918d366259eee9c65aea50411840f03}。
[作者审核的可靠性说明](https://www.lmfdb.org/knowledge/show/rcs.rigor.ec.q)明确给出导子不超过 500000、解析秩不超过 3 的严格性；本处只用秩一这一离散结论，不用记录中的近似高度、周期或 Sha 值。
故
\[
 L'(E^{(2)},1)\ne0,\qquad E^{(2)}(\mathbf Q)/{\rm tors}\simeq\mathbf Z.
 \tag{G4}
\]

CM 互反把 (G1) 放在 $E(F_p)$ 中，且
\[
 sP(p)=-P(p)
 \quad(s\text{ 为 }\operatorname{Gal}(F_p/K_p)\text{ 的非平凡元}).
 \tag{G5}
\]
在 Artin 诱导下
\[
 \operatorname{Ind}_{K_p}^{\mathbf Q}\xi_p
       =\chi_8\oplus\chi_{-p},
\]
所以包含全部有限 Euler 因子的真实 Rankin 函数是
\[
 L(E/K_p,\xi_p,s)
       =L(E^{(2)},s)L(E^{(-p)},s).
 \tag{G6}
\]
在中心求导时，(G4) 中固定曲线的中心值为零。

将 (G1) 直接代入 Cai–Shu–Tian Thm.1.1。
它的导子 $c=1$，单位指数 $u=1$，$\mu(389,D_{K_p})=0$；
因此在该文对 $K_p$ 的高度规范下，
\[
 \widehat h_{K_p}(P(p))
 =\frac{\deg\phi}{8\pi^2(f,f)_{\Gamma_0(389)}}
       \sqrt{8p}\,
       L'(E^{(2)},1)L(E^{(-p)},1).
 \tag{G7}
\]
式中没有类数因子。源定理的点正是逐个 $\operatorname{Pic}$ 元的全和，而非归一积分。

取参考素数 3，此时 $K_3=\mathbf Q(\sqrt{-6})$、$D=-24$，同样满足 Heegner 条件。
[前文的整数种子证明](2026-11-29-prime-twist-moving-p-units.md)给
$L(E^{(-3)},1)>0$，所以 $P(3)$ 非挠。
各 $K_p$ 都为二次数域，改用绝对 Néron–Tate 高度只乘同一个常数。
由 (G7) 得
\[
 \frac{\widehat h(P(p))}{\widehat h(P(3))}
 =\sqrt{\frac p3}\,
   \frac{L(E^{(-p)},1)}{L(E^{(-3)},1)}
 =C(p)^2 .
 \tag{G8}
\]

## 3. 返回同一个固定 Mordell–Weil 格

令 $j$ 为 $F_p$ 的复共轭。定义
\[
 P^+(p)=(1+j)P(p),\qquad P^-(p)=(1-j)P(p).
\]
$j$ 固定 $\sqrt2$、反转 $\sqrt{-p}$，而 (G5) 的 $s$ 同时反转两者。
所以 $P^+(p)$ 通过标准扭曲同构对应固定 $E^{(2)}(\mathbf Q)$ 中的点；
$P^-(p)$ 则对应 $E^{(-p)}(\mathbf Q)$ 中的点。
这只用实际 Galois 作用，不预设 Heegner 点的复共轭号。

前文已证明 $L(E^{(-p)},1)\ne0$。解析秩零的 Gross–Zagier–Kolyvagin 定理给
$E^{(-p)}(\mathbf Q)$ 秩零，故 $P^-(p)$ 是挠点。
于是 $P^+(p)=2P(p)-P^-(p)$，从而
\[
 \widehat h(P^+(p))=4\widehat h(P(p)).
\]
参考素数 3 同理。

固定 (G3) 的自由格原始生成元 $G$，写
\[
 P^+(p)=m(p)G\pmod{\rm tors},\qquad m(p)\in\mathbf Z,
\]
其中省略了已经固定的扭曲同构。
等式 (G8) 现在是同一固定格中的确切关系
\[
 m(p)^2=m(3)^2C(p)^2,\qquad m(3)\ne0.
 \tag{G9}
\]
前文给 $C(p)\in\mathbf Z_p^\times$。排除有限个整除 $m(3)$ 的素数，
就得到
\[
 p\nmid m(p),\qquad P^+(p)\notin pE^{(2)}(\mathbf Q).
 \tag{G10}
\]
这里只排除一个固定整数，不为每个 $p$ 另引一个不受控的指数。

## 4. 在所有真实环类层中防止新增 p 除点

对上述充分大 $p$，原 $E[p]$ 的 Galois 像是满
$\operatorname{GL}_2(\mathbf F_p)$。
任一非零向量稳定子的 core 是平凡群：所有非零向量的稳定子之交只含恒等矩阵。
故一个非零 $p$ 挠点的定义域之 Galois 闭包就是全部 $p$ 分点域，群不可解（$p\ge5$）。

而每个 $K_p$ 环类域 $L$ 对 $\mathbf Q$ 为广义二面体扩张，特别可解。
因此
\[
 E(L)[p]=0.
 \tag{G11}
\]
这同时适用于每个有限层，完全不依赖层次数是否被 $p$ 整除。

若反设 $P(p)=pQ$、$Q\in E(L)$，令 $Q^+=Q+jQ$。
则 $pQ^+=P^+(p)$。由 (G11)，$P^+(p)$ 在 $E(L)$ 中的 $p$ 除点唯一。
对 $\operatorname{Gal}(L/F_p)$ 应用唯一性，得 $Q^+\in E(F_p)$。
再由 $jP^+=P^+$、$sP^+=-P^+$ 和同一唯一性，得
$jQ^+=Q^+$、$sQ^+=-Q^+$。
所以 $Q^+$ 同样通过扭曲下降到固定 $E^{(2)}(\mathbf Q)$，与 (G10) 矛盾。
这证明 (G2)。

## 5. 原源比较的剩余任务

(G2) 提供一个跨 $p$ 的完整整类非零输入，并保留其在任意环类层中的 Kummer 非零性。
欲用于原[两 split Selmer 桥](2026-11-29-two-split-euler-system-residual-selmer.md)，仍须在同一 43/389 标记、同一三腿投影与真实全部 Hecke/Frobenius 项下建立比较。
某个单项 CM 轨道读数等于 (G1)，不意味着其余项已经消去。

原始高度来源为 Cai–Shu–Tian, *Explicit Gross–Zagier and Waldspurger formulae*, Thm.1.1 的椭圆曲线版本，[作者全文](https://arxiv.org/pdf/1408.1733)，尤其是式前的全部类群求和定义、$u$、$\mu$ 及 $\deg\phi$ 的位置。所有论证均在上述整点与固定 Mordell–Weil 格中进行，没有将不同曲线的 Sha 合并为主目标。
