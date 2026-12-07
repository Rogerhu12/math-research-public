# 用非交换端同态计数分离同一超奇源的环类标签

令 $M=\mathbf Q(\sqrt{-3})$，$p>3$ 在 $M$ 惰，$E_0:y^2=x^3+1$ 取在 $\mathbf F_p$ 上的模型。对[真实相对角的单 Steinberg 型](2026-12-07-multiple-frequencies-of-the-single-steinberg-type-in-the-wild-cubic-relative-window.md)和[裸三分拆的有向尖点型](2026-12-07-the-oriented-cuspidal-type-when-the-bare-cubic-ramifies-at-three-and-p.md)，下述两种原 $K=M$ 的结论对每个固定 $\epsilon>0$ 成立。

1. 任意原分母，若去 $3p$ 的真环类导子 $f\le p^{1/3-\epsilon}$，则 $p$ 有只依赖 $\epsilon$ 的上界。
2. 如已知原 $J$ 为整数，同样的结论适用于 $f\le p^{1-\epsilon}$。

第一种角是原旋转三商与裸三商之差，$\theta_3\ne1,\theta_p=1$。第二种是裸 $M(\sqrt[3]J)/M$，$\theta_3,\theta_p$ 均非平。第二种在五模十二的小导子排除已由 R2040 给出。我们保留两篇来源的实际环面积分、尖参数、二维和三维原混合周期下界，只改变 Brandt 系数的独取证明。

## 一、候选与碰撞

设 $p\nmid a$；应用中 $a=3^{c-1}f$ 且 $c=1,2$。$R$ 为 $p$ 的定正幂，$R<p$，$a\le p^{O(1)}$。取素数
$$
 \mathcal P=\{R/2<r<3R/4:(r,3ap)=1,\ (-3/r)=-1\}.
$$
固定模三素数定理及 $\omega(a)=O(\log p)$ 给 $\#\mathcal P\gg R/\log R$。每个带固定复取向的 $\mathcal O_a$-CM 类可选择由 $E_0^{\rm CM}$ 出发的一条循环 $a$-同源；这是类数一的 $\mathcal O_M$ 顶点的下降，反向是逐层取唯一上升线。对每个这样的源及每个 $r\in\mathcal P$，列出其全部 $r$ 后继，按源单位的真实等价合并。各末点在特征零的乘子阶为 $\mathcal O_{ar}$，由惰 $r$ 的唯一上升线可认回源。固定 $r$ 的候选数 $h(\mathcal O_{ar})$ 介于 $h(\mathcal O_a)(r+1)/3$ 与 $h(\mathcal O_a)(r+1)$ 之间；单位指数三只可能发生在 $a=1$。故候选总数
$$
 T\asymp h(\mathcal O_a)R\,\#\mathcal P,
 \qquad h(\mathcal O_a)\gg_\nu a^{1-\nu}\quad(\nu>0)
$$
均由环类数公式得到。

一个候选由 $h_1:E_0^{\rm CM}\to F_1$ 表示，度为 $ar$。若它的特征 $p$ 约化与从任一 $\mathcal O_a$ 源出发、经阶 $n\le R$ 子群求商而得的 $F_2$ 几何同构，记后者合成同源为 $h_2$（度 $an$），并取该几何同构 $\varphi$。第二个核无须为循环群。则
$$
 \alpha=\widehat{\bar h_2}\,\varphi\,\bar h_1\in
 \mathcal O=\operatorname{End}_{\overline{\mathbf F}_p}(E_0),
 \qquad \operatorname{Nrd}\alpha=a^2rn.                         \tag{1}
$$
称候选为坏，如果有一次这种比较给 $\alpha\notin M$；也包括与自身的几何自同构作比较。如果 $\alpha\in M$，特征零拟同源 $h_2\alpha\widehat h_1/(\deg h_1\deg h_2)$ 在每一分母素的 Tate 格上由素于 $p$ 的好约化专化对应原同构，故是特征零同构。于是原 $r$ 导子强迫 $r\mid n$，由 $r>R/2$ 得 $n=r$，唯一上升线认回原 $\mathcal O_a$ 源。所有复同源同取一复乘法取向；附加三标及 $p$ 的剩余标签不会增加底曲线的比较。

## 二、非交换比较数

令 $\pi$ 为 $E_0/\mathbf F_p$ 的 Frobenius。$\pi^2=-p$ 且 $\pi u=\bar u\pi$ 对 $u\in\mathcal O_M$ 成立。在基 $1,\omega,\pi,\omega\pi$ 算迹，阶 $\mathcal O_M+\mathcal O_M\pi$ 的约化判别式为 $3p$。$\mathcal O$ 的约化判别式为 $p$，故前一阶的指数为三，特别是 $3\mathcal O\subset\mathcal O_M+\mathcal O_M\pi$。令 $\operatorname{cont}(\alpha)$ 为满足 $\alpha\in d\mathcal O$ 的最大正整数 $d$，并按 $t=\gcd(a,\operatorname{cont}(\alpha))$ 分类。若 $\alpha\notin M$，则存在 $x,y\in\mathcal O_M$ 使
$$
 3\alpha/t=x+y\pi,\qquad y\ne0,\qquad
       N(x)+pN(y)=9(a/t)^2rn.                                     \tag{2}
$$
非零 Eisenstein 整数满足 $N(y)\le Y$ 者至多 $CY$ 个，对所有 $Y>0$ 成立（小于最短非零范数时得零）。因此 $y$ 有至多 $C(a/t)^2R^2/p$ 种。对每个 $1\le L=rn\le R^2$，$N(x)$ 已定。正整数 $m$ 的此范数表示数至多 $6\tau(m)$，$m=0$ 仅给 $x=0$；由 $a,R\le p^{O(1)}$，一致有 $p^{o(1)}$ 种 $x$。固定 $t$ 的非交换 $\alpha$ 总数遂至多
$$
                   (a/t)^2R^4p^{-1+o(1)} .                        \tag{3}
$$

对 $\ell^e\parallel a$，以 $\mathcal O_\ell=M_2(\mathbf Z_\ell)$ 的 Smith 指数 $s\le u$ 数 $\ker\alpha$ 内的循环阶 $\ell^e$ 子群。这里 $T_\ell E_0$ 给上述最大阶的整实现。若 $s<e$，只有 $u\ge e$ 时才有线；在 Smith 基中第二坐标必为单位，而第一坐标被 $\ell^{e-s}$ 整除，故恰有 $\ell^s$ 条。$s\ge e$ 时恰有 $\ell^e+\ell^{e-1}$ 条。故全局的循环 $a$ 核总数至多
$$
                  t\prod_{\ell\mid a}(1+1/\ell)\le t p^{o(1)}.     \tag{4}
$$
先取 $r\nmid \operatorname{cont}(\alpha)$。由 (1)，$\alpha\bmod r$ 秩一，只有一个可能的 $r$ 核。它与选定的 $a$ 核按互素相并，唯一给候选 $h_1$ 的循环核；按源单位合并只会减少数目。对每个 $\alpha$，$r$ 是 $N(\alpha)/a^2\le R^2$ 在 $(R/2,3R/4)$ 内的素因子，大 $R$ 时至多两个。将 (3)、(4) 相乘并对 $t\mid a$ 求和，利用 $\sum_{t\mid a}1/t=p^{o(1)}$，得本类坏候选至多
$$
                     a^2 R^4p^{-1+o(1)} .                         \tag{5}
$$

若 $r\mid\operatorname{cont}(\alpha)$，因 $r\nmid a$，(1) 迫 $r\mid n$，故 $n=r$。那么 $\beta=\alpha/r\notin M$ 的范数恰为 $a^2$，其核仍含 $\bar h_1$ 的 $a$ 核（$r$ 在该核上可逆）。对 $\beta$ 作 (2) 中 $L=1$ 的计数，再用 (4) 只数 $a$ 核，得到可能的源核至多 $a^2p^{-1+o(1)}$ 个。每个这样的源给所有 $r$ 与所有后继至多 $O(R^2)$ 个。这部分仍被 (5) 包住，并无须 $a<\sqrt p$。

## 三、真实 Hecke 行与两个窗口

取 $aR^2\le p^{1-\delta}$，$\delta>0$ 固定。(5) 与 $T$ 相比，坏候选占比至多 $p^{-\delta+o(1)}$。固定各个 $r$ 的候选数都与 $h(\mathcal O_a)R$ 成正比，故至少 $(1-o(1))\#\mathcal P\gg R/\log R$ 个不同的 $r$ 各有一个非坏末点。在该末点取实际整权坐标 $\delta_r$，即得
$$
 \langle\delta_r,T_n w\rangle=0\quad(1\le n\le R,\ (n,3p)=1,\ n\ne r),
 \qquad \langle\delta_r,T_rw\rangle\in\mathcal O_q^\times
       \quad(q>p+1).                                                \tag{6}
$$
第一节对 $\alpha\in M$ 的提升说明该 $j$ 的等项正是同一复目标及其唯一上升边。两篇来源的三标整向量与 $p$ 端权线给一个非零单位坐标。在 $a=1$ 有额外源单位时按真全局环类角色合并，六个相位因主 idèle $\zeta_3$ 取值一而相容。这里逐 $r$ 选出的 $\delta_r$ 同时适于所有分母素，原圆分范数及复积分论证遂可原样用 (6)。

全分母取 $R=\lfloor p^{1/3+\epsilon/4}\rfloor$。$a\le3p^{1/3-\epsilon}$ 给 $aR^2\le p^{1-\epsilon/3}$（充分大 $p$）。保留下来的 $k\gg R/\log R$ 条 (6) 给 $\log\operatorname{den}J\ll p^2\log p/(Rk)=o(p^{4/3})$。先三维后二维混合周期下界强迫 $\log^+|J|\gg p^2$，同一批独立行及圆分范数的首项比较在复尖盘给矛盾。对已整 $J$ 改取 $R=\lfloor p^{\epsilon/4}\rfloor$。$a\le3p^{1-\epsilon}$ 也给 (6) 的同一条件，二维周期下界直接给深复盘。取负对数损失门 $p^{1-\epsilon/8}$，被损频率 $O(p^{\epsilon/8}\log p)$ 仍少于 $k-O(\log p)$ 个独立行。由此得到两种范围。
