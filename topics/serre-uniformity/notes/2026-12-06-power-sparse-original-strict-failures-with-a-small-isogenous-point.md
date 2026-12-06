# 有实际低点时，原严格槽失败素数的幂稀疏

设 $p\equiv11\bmod12$ 充分大，取 R1959、R1963、R1965 的实际曲线 $A_p:y^2=x^3-4p^3$ 及原参数 $d_{\rm str}$，另置 $B_p:y^2=x^3+108p^3$。记 $\widehat\phi:B_p\to A_p$ 为上篇的有理三同源，$X(T)$ 为 $x(T)$ 的既约正分子。给定常数 $C>0,\ \eta\ge0$。在 $P<p\le2P$ 中，满足以下两项的素数至多
$$
                \ll_{\eta,C,\varepsilon}P^{\eta/2+\varepsilon}
          \qquad(\text{任意 }\varepsilon>0):                         \tag{1}
$$

1. $d_{\rm str}>0$；
2. 有真实 $T\in\widehat\phi B_p(\mathbf Q)$，其 Néron $p$-分量非恒等，且 $X(T)\le C p^{4+\eta}$。

特别在 $p\equiv11\bmod24,\ 3\nmid h(\mathbf Q(\sqrt{-p}))$ 时，条件 2 中可用 $A_p(\mathbf Q)$ 的任何此类真实点，因为所有点均有真正的有理三同源预像。$\eta<2$ 给幂节省。$\eta=0$ 时实际上只有 $O_C((1+\log P)^{c_C})$ 个素数；若 $C\le1/4$，则由前稿的严格不等式一例也无。本计数无需测试新的固定素数窗口。

[同一生成元及四次幂分子证书](2026-12-06-the-original-generator-at-two-three-and-p-and-a-quartic-numerator-certificate.md)

## 1. 把坏素保留为一个真正的分母

在原充分大范围，R1965 给 $\mathrm{rank}\, A_p(\mathbf Q)=1,\ \Sha(A_p)[p]=0$，所以 R1959 的共同严格核公式使 $d_{\rm str}>0$ 等价于每一有理点在 $p$ 的有限 Kummer 像皆为零。取条件 2 中的 $T$。前稿 §§2–3 的 $p$ 处分量和有理同源证明不依赖 $p\bmod24$ 或类数：写
$$
 T=(p u/b^2,p^2 v/b^3),\quad (u,b)=1,\quad p\nmid ub,\quad u^3=pv^2+4b^6 .
$$
局部非恒等分量给 $v_p(x(T))=1$，所以 $(p u,b^2)=1,\ X(T)=pu$。$d_{\rm str}>0$ 蕴含 $p\mid v$。设 $s^2=-p$，有理三同源预像给 $\omega=(a+cs)/2\in\mathcal O_{\mathbf Q(s)}$，满足
$$
 4u=a^2+pc^2,\qquad16b^3=a(a^2-3pc^2),\qquad
 8v=c(3a^2-pc^2).                                                   \tag{2}
$$
故 $p\nmid a,\ a c\ne0,\ p\mid c$。写 $c=pm$，则 $0<|m|\ll_C P^{\eta/2}$。

每个 $q\ge5$ 若整除 $a,c$，则由 (2) 同时除 $u,b$，不可能。若 $q\mid a$，该 $q$ 也异于 $p$，从而 $q\nmid a^2-3pc^2$，其在 $a$ 的赋值为三倍。由此 $a=e h^3$，其中 $e=2^i3^j,\ 0\le i,j\le2,\ h\in\mathbf Z\setminus0$（符号由 $h$ 吸收）。$16b^3=a(a^2-3pc^2)$ 逐素给 $h\mid 2b$。除以 $h^3$ 后，得到真有理点
$$
 [U:V:Z]=[\,2e h^2:2b/h:2p\,],\qquad
             U^3-16V^3=3 e m^2 Z^3.                                \tag{3}
$$
整数 $U,V$ 的绝对值都 $\ll_{\eta,C}P^{1+\eta/3}$：首项由 $a^2\le4u$，后一项由 $|b/h|^3=e|a^2-3pc^2|/16\ll_e u$。因 $p\nmid 2eh^2$，本原整数三坐标中的末项在取正号后是 $p$ 或 $2p$。于是参数 $(e,|m|)$ 固定后，每个 (3) 上实际获得的有理点唯一确定其大素数 $p$。计数不要求选择 $T$ 的唯一性。

## 2. 一致控制各条对角三次曲线

对每个固定 $e,m\ne0$，(3) 为光滑几何整平面三次。以下证明其乘法高度 $\ll P^{1+\eta/3}$ 的有理点至多 $P^{o_{\eta,C}(1)}$，且对全部 $|m|\ll_C P^{\eta/2}$ 一致。取固定数域 $F=\mathbf Q(\sqrt[3]2,\zeta_3)$。在该域施 $Y=-\sqrt[3]{16}\,V$，所得曲线为 $U^3+Y^3=t Z^3,\ t=3em^2$。除去 $Z=0$ 的有限点，$U+Y\ne0$，用 $x=12tZ/(U+Y),\,y=36t(U-Y)/(U+Y)$ 与 $E_t:y^2=x^3-432t^2$ 双有理；同一 $t$ 上保点数。令 $t=z w^3$，$z>0$ 无三次幂因子，按 $(x/w^2,y/w^3)$ 换到 $E_z/F$。所有所得点的 Néron–Tate 高度 $\ll_{\eta,C}1+\log P$。确实再除以 $z^{2/3},z$ 就到固定 $E_1$，此处的每个有理函数及尺度的对数高度至多 $O_{\eta,C}(1+\log P)$，而在固定曲线上 $|2\widehat h-h(x)|$ 全局有固定上界。

对全部正的无三次幂因子 $z$ 有
$$
  \mathrm{rank}\,E_z(F)\ll 1+\omega(z),\qquad
  \widehat h(Q)\gg\log(2z)\quad\text{对每个非挠 }Q\in E_z(F).       \tag{4}
$$
第一式使用实际三同源和对偶的三 Kummer 映射。两核在含 $\mu_3$ 的 $F$ 都是常值阶三群（$-432z^2=-3(12z)^2$，其 $-27$ 倍是有理平方）。两 Selmer 群因而由 $F^\times/F^{\times3}$ 的虚单位控制：在所有 $q\nmid6z$ 处好约化、次数三为单位，同源有限条件未歧，故赋值为三倍。$S$-单位定理和固定 $F$ 的类群给每项维数至多 $O_F(1+\#\{w:w\mid6z\})\ll1+\omega(z)$，再用两同源复合为 $[3]$ 得秩界。

对第二式，非挠点 $x\ne0$。对每个 $q\mid z,\ q\nmid6$，$F$ 在 $q$ 未歧，取 $q$ 的绝对赋值以 $v_q(q)=1$ 归一。于 $F(z^{1/3})$ 中，上述 $E_1$ 的 $x$ 坐标为 $X'=x/z^{2/3}$；在 $q$ 上每个地方，$v_q(x)$ 为整数，而 $v_q(z)=1$ 或 $2$，故 $|v_q(X')|\ge1/3$。由乘积公式，绝对 Weil 高度的两倍是各处对数绝对值的绝对值加权和。这给
$$
 2h(X')\ge \tfrac13\sum_{q\mid z,\,q\nmid6}\log q
        \ge\tfrac16\log z-O(1).
$$
固定 $E_1$ 的高度比较即得 $\widehat h\gg\log z-O(1)$。所有有界 $z$ 由固定有限组 Mordell–Weil 格上的正最小高度处理。各 $E_z(F)$ 的挠点数也有统一界：它们全移入固定 $E_1$ 的扩张次数 $\le3[F:\mathbf Q]$ 的几何挠点，故由同一高度比较及 Northcott 有限性可得。

以 $\widehat h^{1/2}$ 为欧氏范数，用每个格点中心、半径为最小非零长度一半的两两不交开球装入较大的球。由 (4)，个数至多
$$
 O_F(1)\left(1+A_{\eta,C}\sqrt{\frac{\log(2P)}{\log(2z)}}\right)^{A(1+\omega(z))}.
$$
这对 $1\le z\ll P^{O_{\eta,C}(1)}$ 一致为 $P^{o(1)}$。写 $L=\log(2P),\ v=\log(2z)$。若 $v\le\sqrt L$，取对数给 $O(\sqrt L\log L)$。若 $v>\sqrt L$，用 $\omega(z)\ll v/\log(2v)$（由互异素数乘积至少为 $\omega(z)!$），所取对数为
$$
 \ll_{\eta,C} \frac{v(1+\log^+(L/v))}{\log(2v)}
 \ll_{\eta,C} \frac{L}{\log(2L)} .
$$
最后一步使用 $v\ll_{\eta,C}L$。这证明一致界。$e$ 只有九种，$|m|$ 至多 $O_C(P^{\eta/2})$ 种，应用 §1 的分母唯一性得 (1)。若 $\eta=0$，可能的 $e,m$ 皆为固定有限集；对各固定 Mordell–Weil 格只需在半径 $O(\sqrt{\log P})$ 的球中计点，得到所述多对数界。

(1) 控制的是同时满足两个所列条件的原素数。它不提供所有变化 $p$ 上的低点高度上界，亦不识别 R1967 正 Robert 标签与本稿对偶严格槽。
