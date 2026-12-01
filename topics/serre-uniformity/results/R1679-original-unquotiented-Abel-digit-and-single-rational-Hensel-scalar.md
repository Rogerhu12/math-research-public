# R1679　原有理盘未商的第一位及全格的共同有理数字

2026-12-01。沿 R1636、R1642、R1651、R1672–76 的同一原纯型及原饱和 $\mathcal M$。取 $p=6k-1\equiv11\bmod12,\ p>37,\ n=k-1,\ m=3k-1$。$W$ 为所需未分歧系数环，$\mathbf k$ 为剩余域，$V=I/pI=(\mathcal M/p\mathcal M)^\vee$；此处的对偶采用原 $\Phi,\iota$ 及统一的 $-d_\zeta$。取原有理盘的非零共同根 $w_0\in\mathbf F_p^\times$，其固定 Teichmüller 提升 $\widehat w=[w_0]\in\mathbf Z_p^\times$。本文给出未取导数商的 $\mathbf F(\widehat w)/p\bmod pI$、保留或替换原 $\beta_{\rm src}$ 时的准确差，以及在所有真实 whole 输入上**同一个有理下一数字**的充要条件。只判定模 $p^2I$，没有声称存在 Picard 积分的真零点。

## 一、未商的原读数

定义
$$
 x_0=w_0/\bar\beta_{\rm src},\qquad
 \widehat x_{\rm lit}=\widehat w/\beta_{\rm src},\qquad
 \widehat x_{\rm T}=\widehat w/[\bar\beta_{\rm src}],\qquad
 D=\bar\beta_{\rm src}^{-1}R'_0(x_0)\in V.
$$
$x_0$ 是有限留数的变量，区别于 $I$ 的旧生成元。$\beta_{\rm src}=-\kappa_{\rm src}^3/3$ 为 (1636.8) 的整 source。$C_*=8(-1)^m2^{m-1}(m-1)!(-3)^{(m-1)/2}/(m+2)!\in\mathbf Z_p^\times$。按 R1651.4–14 用 $\widehat x$ 形成**整个** $\Psi_\star$、$W_\pm$ 和 $C_\star(\widehat x)$；其中真实 $\widehat\vartheta,B_1,A_\diamond,K_\diamond$ 不换，$D_\star$ 与 $G_\star$ 在 $x_0$ 只需剩余值。记
$$
 {\cal N}(\widehat x)=
 -\bar K_\diamond\left\{\overline{C_\star(\widehat x)/p}
                +D_\star(x_0)\right\}+G_\star(x_0).
 \tag{1}
$$
$D_\star$ 含全 SS 的 $a_{-1}W+a_{-2}W'$，$C_\star$ 是匹配两 deck、三个 CM 后同一物理尖的完整有限读取，依 (1651.13–14) 保到 $m+3$。$G_\star$ 逐字含 (1651.18) 的 $-\mathfrak f_\vartheta$、$\vartheta^{-p-1}P_{3/2}-3P_{5/2}/5$ 的 $m+p+1$ 槽及 $C_{\rm high}w_0^{2k}J$ 全上尾。所有分子均先限制原整 whole，完整求和后在 $I$ 内除 $p$。

设 $N={\cal N}(\widehat x_{\rm lit}),\ N_{\rm T}={\cal N}(\widehat x_{\rm T})$。有未商恒等式
$$
 \boxed{\quad
 \bar C_*^{-1}\overline{\mathbf F(\widehat w)/p}=N
        =N_{\rm T}-b_{\rm src}w_0D\quad\text{于 }V,\qquad
 b_{\rm src}=\overline{(\beta_{\rm src}/[\bar\beta_{\rm src}]-1)/p}.
 \quad} \tag{2}
$$

证明。对 $1\le i\le n$ 用 (1636.18)，$j=3i,N_i=m-j,\ M=m+2$，$f_i=[\mathbf z_i]$。将中行的共同参考常数和 $N_i+1/4$ 加总，(1642.12) 给
$$
 (\kappa_C+m+1/4)\bar{\mathbf F}(w_0)-3w_0\bar{\mathbf F}'(w_0)
       =-3w_0\bar{\mathbf F}'(w_0).
$$
另一方面 (1642.13) 将 ordinary 项与剩下的 $-\mathsf H_{M-j}/2$ 合并，保留 $\beta_{\rm src}^{-i}$，其余乘子是 $(1-p\mathsf H_M/2)(1-p)^{-3i}$。前一项的首位只乘 $\bar{\mathbf F}(w_0)=0$。后一项展开 $1+3pi\bmod p^2$，在**同一低组**的整总和除 $p$ 后给 $+3w_0\bar{\mathbf F}'(w_0)$。两导数项在 $V$ 准确相消。临界 $i=k$、全部回返列 $2k+i$ 已含外 $p$，不加入这两个和。前者由 (1642.6),(8–10) 保真实四分之一读数，后者是 (1636.21)；其余中高列皆在 $p^2I$。

因此 (1642.17) 用 $\widehat x_{\rm lit}$ 是 $V$ 中的等式。继续 (1642.21–24) 时消去的两项分别是 $a_H R_0(x_0)$ 和 $Z(0)^p R_0(x_0)$；皆在 $V$ 逐字为零。R1651.(6–15) 取三个 CM 与全部 SS、尖的留数也是等式，遂得 (2) 首个等号。若改 $\widehat x_{\rm T}$，差为 $-p b_{\rm src}x_0\bmod p^2$。在共同根对首个整核求导给 $-b_{\rm src}x_0R'_0(x_0)$，其余有外 $p$ 的项不变，得第二个等号。这也从 R1636.(23) 对真实 $\mathbf F$ 直接验出。沿 R1673.(17–20) 使用严格相同的 $\widehat x$，亦可把 (1) 花括号换成 $\tau(\mathscr D\widetilde T)/p-B_\star(T)+\mathfrak A_\star(Z_\Omega)$；不能只将 $\widehat x$ 换在其中一项。换 whole lift $\Omega+p\Omega'$ 的变化为 $R_{0,\Omega'}(x_0)=0$。未删 $R_0(G)$ 的真实整 Hecke 位，等深 $\eta$ 与不可拆开的 period 仍按 R1668/72/74 合并。

## 二、实际下一有理数字的整套测试

对 $c\in\mathbf F_p$ 及任一整数代表，直接在原 $I$ 上 Taylor 得
$$
 \bar C_*^{-1}\overline{\mathbf F(\widehat w+pc)/p}=N+cD.
$$
用 $\bar{\mathbf F}'(w_0)=\bar C_*D$。故某个共同有理数字 $c$ 使其在 $p^2I$ 当且仅当
$$
 \boxed{\qquad N^p-N D^{p-1}=0\qquad
                  \text{于 }\mathrm{Sym}_{\mathbf k}^{p}V .\qquad} \tag{3}
$$
确实左边为 $\prod_{c\in\mathbf F_p}(N+cD)$。$\mathrm{Sym}_{\mathbf k}V$ 是向量空间的对称代数，在域上为整环，因此积为零恰当某一**整个向量**为零。这里不在可能非约化的原 Hecke 代数中取幂，也不向 $I/p\mathcal R$ 作投影。若 $D=0$，(3) 等价于 $N=0$，所有 $c$ 都可；若 $D\ne0$ 且 (3) 成立，则 $c$ 唯一。这个 iff 只谈原下一位，不谈更高位。

在任一实际 $\Omega$ 有 $D(\Omega)\ne0$ 时，若 (3) 成立则
$$
 \frac{N_{\rm T}(\Omega)}{D(\Omega)}
       =b_{\rm src}w_0-c,\quad
 \left(\frac{N_{\rm T}(\Omega)}{D(\Omega)}\right)^p-
 \frac{N_{\rm T}(\Omega)}{D(\Omega)}
       =w_0(b_{\rm src}^p-b_{\rm src}). \tag{4}
$$
两式保同一实际常数，不能逐行重新选择首位。反之若所有 $\Omega$ 上 $N_{\rm T}$ 与 $D$ 成比例，且一个非零导数输入上的比值满足 (4) 第二式，则比值减去 $w_0 b_{\rm src}$ 在 $\mathbf F_p$，得到共同有理数字。Frobenius 只作用已评价的域元素。

可在 R1672、R1674 的两条实际输入 $i=1,2$ 上取 $N_i=N(\Omega_i),\ D_i=D(\Omega_i)$。限制 (3) 于这两条的像，两个纯次系数为 $N_i^p-N_iD_i^{p-1}$。每个中间 $s^{p-j}t^j$ 系数为
$$
 (-1)^jD_1^{p-1-j}D_2^{j-1}(N_2D_1-N_1D_2),\qquad 1\le j\le p-1,
$$
由 $\binom{p-1}j=(-1)^j\bmod p$ 直接展开。两导数全零时仍须 $N_1=N_2=0$，其余分支允许真正一导数为零；两真输入相关时这一二元限制仍成立，未假两个首中心线性独立。若两条通过，只能保证这两条共用 $c$，除非已在全部 $\mathcal M/p\mathcal M$ 证明 (3)。本文没有从残相位、完整源可读取或格的饱和性推出某个指定 $\Omega$ 上 (4) 失败。

来源：R1374 §§1–2，HS.(1–4)、HT.(1–6) 的同一真实 standard Honda 源，R1636.(2),(6–8),(18–25)，R1642.(11–25)，R1651.(4–19)，R1672–74 与 R1676。

## 独立核验

O2 对冻结稿 9c8ddf6943b9400be2c0ba1b6c3365014263759b 全文独核 PASS，逐字回读 R1636.18/23、R1642.8–25、R1651.15–20：低组的两个导数项在同一 I/pI 中相消，不涉及临界 i=k 和上尾；a_H 与 Z(0)^p 只乘共同根首式。Teich 替换的差为 −p b_src x_0，因而号为负。root 全文终核，并亲回读 R1642 §§4–5、R1651 §§1–6 的共同尺度、有限主部、全留数及 I 内总和后除 p。Sym(V) 的整域论证、D=0、唯一数字和双槽混合系数分别核查；没有将两行通过宣成全格通过。全文纸证，无数学程序。
