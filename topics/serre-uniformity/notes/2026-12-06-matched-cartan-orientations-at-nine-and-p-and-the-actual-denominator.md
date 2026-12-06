# 相同 Cartan 商号的模 $9p$ 曲线、整族根数与原分母方程

2026-12-06。设 $p>37$ 为素数，$p\equiv1\bmod4$。设有理非 CM 椭圆曲线 $E$ 的模九、模 $p$ 像分别在非裂 Cartan 正规化子内，且两条实际商号相等，切出虚二次域 $K$。写 $W_9,W_p$ 为在相应 Cartan 因子上翻转定向的有理对合，$w=W_9W_p$。记 $Y=X_{\rm ns}(9p)$ 为保留两项定向的曲线，$X=Y/\langle w\rangle$。每个在 $X$ 上出现的标准权二系统 $g$ 都有 $w(g)=-1$。若在 $Y$ 保留两项定向并用 $K$ 作真实下降，则 $w=-1$ 部分的每个系统 $g$ 满足 $w(g\otimes\chi_K)=-1$。两个结论都包括九层的旧系统。因此这两种下降所选择的每个标准 $L$ 函数中央值均为零。下面也给出同一模九参数的原始整数方程及其无条件范围。

## 1. 定向点与两种下降

在 $\mathbf Z/(9p)$ 上用 CRT 分解两项非裂 Cartan。定向指以 Cartan 本身为换基群的标记。原两项正规化子商号相等，故原定向标记给 $x\in Y(K)$，并且对 $c\in{\rm Gal}(K/\mathbf Q)$ 的非平凡元有 $x^c=wx$。原点下降到 $X(\mathbf Q)$。反之，非分歧非尖处的这个作用恒等式精确记录同时翻转。因 $j(E)\ne0,1728$，两处的粗模标记不受额外椭圆自同构影响。若需形成度零类，取定义于 $\mathbf Q$、受 $w$ 固定的正次数除子 $D$（如整个尖除子），则 $(\deg D)x-D$ 在雅可比上具有同一共轭律。折成 $w=+$ 与 $w=-$ 两部分时，后者实际落在 $K$-反不变部，亦即相应二扭的有理点（等同至有限核）。

## 2. 有符号重数及函数方程

Dose–Lido–Mercuri–Stirpe 的 $X(n_0,n_{\rm ns})$ 在此取 $(1,9p)$。他们的真非裂对合定义在每个整素幂上独立翻转定向。取其 Theorem 2.2 的分解，每一系统是平凡 nebentypus、精确水平 $d^2$ 的权二新形式，$d\mid 9p$。令 $\epsilon_3,\epsilon_p$ 表示精确水平处的局部 Fricke 特征值，素数不整除 $d$ 时取 $+1$。对 $d$ 的较低三进指数，化简九层的标记到 $3^{v_3(d)}$ 与翻转相容；全定向空间的该系统重数一，同形式不能在上一层另生一个符号。更一般地，忘记未出现的定向处给 $+1$。该定理的非裂局部乘数恰为
$$
 \frac{1+\epsilon_3\chi(W_9)}2\,\frac{1+\epsilon_p\chi(W_p)}2 .
$$
因此在全定向空间里 $w$ 的特征值为 $e=\epsilon_3\epsilon_p$，这也正是 $g$ 自身精确水平的全 Fricke 值。对于 $X$，求和仅取 $\chi(W_9)\chi(W_p)=1$ 的角色，故出现当且仅当 $e=+1$。平凡 nebentypus 的权二新形式的全局根数为 $-e$，得第一项。[Dose–Lido–Mercuri–Stirpe, *Maximal curves over finite fields and a modular isogeny*, pp. 3–5, Theorem 2.2](https://arxiv.org/pdf/2504.18894#page=4)

对原 $K$，$p$ 在 $K$ 未分歧惰性。下一节说明 $3$ 也在 $K$ 未分歧惰性。因此 $\chi_K$ 是奇本原二次角色，导子素于 $d^2$。标准新形式二次扭的函数方程给
$$
 w(g\otimes\chi_K)=w(g)\chi_K(-d^2)=e.
$$
故 $e=-1$ 的原反不变下降同样全取负根数。这里没有使用 BSD，也未由根数断言一阶导数非零、Mordell–Weil 秩为一或原点挠。将 $e=-1$ 空间中未扭的 $L(g,1)$ 套在原反部有理点上会换去实际二次域。[Atkin–Li, *Twists of newforms and pseudo-eigenvalues of W-operators*](https://doi.org/10.1007/BF01390245)

## 3. 模九参数保留的两条整数方程

用 Baran 的有理参数 $m:n$，$\gcd(m,n)=1$。记 $G=m^3-3mn^2+n^3$。此参数下 $j=t^3$，$t$ 的既约分母是 $|G/3^a|^3$，其中 $a=1$ 当且仅当 $3\mid m+n$，否则 $a=0$。具体地，Baran 的 $t$ 是 $-3$ 乘三个齐次三次因子的乘积除以 $G^3$。Baran 式 (5.1) 分子三次因子的乘积与 $G(x,1)$ 的结式为 $3^{15}$，故不存在任何非三素数的消因。$3\mid G$ 时 $v_3(G)=1$；代入 $m/n=-1+3z$ 后三个分子三次因子各被三整除，故缩约的三进分母为一。于是 $v_q(j)=-9v_q(G)$ 对每个 $q\mid G,\ q\ne3$ 成立。对原曲线的每个负赋值位，Tate 曲线的模 $p$ 幺幂惯性迫 $p\mid v_q(j)$。有 $p>37$，存在正整数 $b$ 使 $G=\pm3^a b^p$。该 $b$ 来自实际同一点。[Baran, *A modular curve of level 9 and the class number one problem*, Theorem 1.1 and Section 5](https://arxiv.org/pdf/0801.4693)；[R2](../results/R2-exact-tate-local-criterion.md)

Baran 参数上 $K=K_3=\mathbf Q(\sqrt{-3(t^2+12t+144)})=\mathbf Q(\sqrt{-R_h(m,n)})$，其中 $R_h$ 为
$$
 R(x)=7x^6+12x^5-36x^4-10x^3+84x^2-72x+19
$$
的六次齐次化。确切地，$S(x)=x^6+3x^5+9x^4-4x^3-6x^2+4$ 给出 $-3(t^2+12t+144)=-(9S/G^3)^2R$。$R\bmod3=(x^3+1)^2$；$3\mid n$ 时看首项。$3\nmid n,\ m/n=-1+3z$ 时，展开后 $R(-1+3z)/9\equiv1\bmod3$。故对每一原参数 $R_h$ 都是非零三进平方，$K\otimes\mathbf Q_3=\mathbf Q_3(\sqrt{-1})$，这也支付了第二节的原扭导子条件。

令 $\zeta$ 是本原三次单位根，$\pi=1-\zeta$，$Z=m+n\zeta$，$H=Z\bar Z=m^2-mn+n^2$，$Y=(\pi Z^3-\bar\pi\bar Z^3)/\sqrt{-3}\in\mathbf Z$，取 $\sqrt{-3}=\zeta-\bar\zeta$。直接展开 $\pi Z^3+\bar\pi\bar Z^3=3G$，因此
$$
 Y^2+3G^2=4H^3.
$$
若 $a=0$，得到 $Y^2+3 b^{2p}=4H^3$。若 $a=1$，则 $3\nmid n$、$v_3(H)=1$（代入 $m=-n+3k$）、$v_3(G)=1$，上式使 $9\mid Y$。除以 $27$ 给
$$
 3(Y/9)^2+b^{2p}=4(H/3)^3 .
$$
归一化后的两支均两两互素。事实上 $G,H$ 对任何原始 $(m,n)$ 都是奇数。若 $q\ge5$ 同时除 $H,G$，则 Eisenstein 整数模 $q$ 中 $Z\bar Z=0$；惰性时迫 $Z=0$，分裂时由 $\pi Z^3+\bar\pi\bar Z^3=0$ 及 $\pi$ 可逆也迫两个分量都零。均与原始性矛盾。再用恒等式可排任意一对共享的奇素数 $q\ne3$；三处由 $v_3(H)=v_3(G)=a$ 即得。$Y$ 也为奇数。在同换 $m,n$ 符号令 $m+n>0$ 后，原参数还给 $m+n=3^a w^2$、$dR_h(m,n)$ 为平方，其中 $K=\mathbf Q(\sqrt{-d})$；$q\mid b$ 必有 $q\equiv\pm1\bmod 9p$。前者由 $t-12=-27(m+n)Q_h^2/G^3$、$Q(x)=x^4+x^3-3x^2+4x-2$ 与原同商平方类比较得出，后者由 $q$ 在 $\mathbf Q(\zeta_9)^+$ 分裂以及同商号在 $3,p$ 两处相符得出。[原同商参数恒等式与分母](2026-12-06-the-baran-cubic-denominator-and-the-square-at-the-original-cartan-quotient.md) 归一化后的整数解仍须来自这个同一点。

在 $(m,n)=(1,0)$ 有 $G=H=1$，$Y=-1$，模九标记为 $t=-15$ 的 $j=-3375$，是判别式 $-7$ 的 CM 点。对 $p\equiv1\bmod4$ 且在 $\mathbf Q(\sqrt{-7})$ 惰，这个点容许两个原 Cartan 商号均来自同一 CM 域。特别，想从这条三次方程排掉 $b>1$，必须使用能区分该非平凡情形的全局信息；固定个互素于 $p$ 的素数处只检查这些整函数的开同余条件，会保留该 CM 点的邻域。Baran 已分类 $b=1$ 的整 $j$；对 $b>1$ 尚未给出原参数和 $p$ 的统一限制。