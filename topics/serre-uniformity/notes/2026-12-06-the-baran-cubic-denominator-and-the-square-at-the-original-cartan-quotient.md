# 同一 Cartan 商域的 Baran 三次分母与平方条件

本稿处理真非 CM 原像，$p>37$、$p\equiv1\bmod4$、$J=t^3$，且原二次商 $K=K_3$ 等于原非分裂三级正规化子商，原九级项目像也在 $N_{\rm ns}^+(9)$。Baran 的有理模参数为 $y=m/n$，$(m,n)=1$。$y=\infty$ 只有固定的一个有理 $J$，可直接单独处理。令 $L=m+n>0$（同换两号可行；$L=0$ 给 $J=1728$）。下文当齐次次数清楚时沿用同一个字母表示多项式及其齐次式。置
$$
\begin{split}
G(y)&=y^3-3y+1,\\
P(y)&=(y^3+3y^2-6y+4)(y^3+3y^2+3y+4)(5y^3-3y^2-3y+2),\\
Q(y)&=y^4+y^3-3y^2+4y-2,\\
S(y)&=y^6+3y^5+9y^4-4y^3-6y^2+4,\\
R(y)&=7y^6+12y^5-36y^4-10y^3+84y^2-72y+19.
\end{split}
$$
Baran 的 $t=-3P/G^3$。直接乘开给
$$
 P+4G^3=9(y+1)Q^2,\qquad
 P^2-4PG^3+16G^6=3S^2R .
$$
由 $K_3=\mathbf Q(\sqrt{-3(t^2+12t+144)})$，写 $K=\mathbf Q(\sqrt{-d})$，$d>0$ 平方自由，则 $dR_h(m,n)$ 是整数平方。两式保留原商号与原分母的信息。

## 一、既约分母和两个加权三次方程

$G_h=m^3-3mn^2+n^3=L^3-3L^2n+3n^3$ 恒奇，若 $a=\mathbf1_{3\mid L}$ 则 $v_3(G_h)=a$。任一 $q\ne3$ 整除 $G_h$ 时 $q\nmid n$。$P$ 的三个因子模 $G$ 分别为 $3(y^2-y+1),3(y+1)^2,-3(y^2-4y+1)$，与 $G$ 共同零点仅可能在特征 $3$：第一余式与 $G$ 同零给 $y^3=-1$、$3y=0$，第二直接代入 $-1$ 得 $3$，第三给 $y^3=15y-4$ 及 $3(4y-1)=0$，代回在奇特征 $q\ne3$ 不合，特征二已由奇性排除。$a=1$ 时在 $y=-1+3k$ 三因子模九分别为 $3,3,6$，故 $v_3P_h=3$；$a=0$ 时 $3\nmid G_h$。于是
$$
 \mathrm {den}(t)=\bigl|G_h/3^a\bigr|^3 .
$$
原 Tate 分母指数被 $p$ 整除（R2），故 $G_h=\sigma3^a b^p$，其中 $b\ge1$，$\sigma\in\{1,-1\}$。$r=\operatorname{sf}(\mathrm{den}(J))$ 的平方类为 $|G_h|/3^a$。R1927、R2004 对同一商的等式是 $r\,|t-12|/3$ 为有理平方。由 $t-12=-27L Q_h^2/G_h^3$ 得 $L=3^aw^2$，$w\ge1$ 且 $(w,n)=1$。这一步使用实际分母 $r$。$\sigma=-\operatorname{sgn}(J-1728)$，并且
$$
 \begin{array}{ll}
 w^6-3w^4n+3n^3=\sigma b^p, & 3\nmid L,\\
 9w^6-9w^4n+n^3=\sigma b^p, & 3\mid L .
 \end{array}
$$

每个 $q\mid b$ 均不整除 $6p$。$G\bmod q$ 有根，故 $q$ 在 $\mathbf Q(\zeta_9)^+$ 中裂，$q\equiv\pm1\bmod9$。原 Tate Frobenius 项目比为 $q$，在模 $3$ 及模 $p$ 非分裂正规化子中，$q\equiv1$ 给标量，$q\equiv-1$ 给两个分裂本征线的外陪集对合；其中模 $p$ 的 $\pm1$ 由 R2。因 $K=K_3$，两个号相同，$q\equiv\pm1\bmod9p$。从而 $b\equiv\pm1\bmod9p$ 且 $b^p\equiv\pm1\bmod p^2$。此外每个 $q\ge5$ 整除 $w$ 时 $q\nmid n$，$R(-1)=144$ 给 $d$ 模 $q$ 为单位平方，且 $J\equiv1728\bmod q$。

## 二、九级余支在三处必须惰

本节不需要 $p\equiv1\bmod4$ 或同商，只需要九级非分裂正规化子与其真三级商。若 $3\nmid L$，则 $R_h(m,n)\equiv L^6\equiv1\bmod3$。若 $3\mid L$，则 $n$ 为单位，由
$$
 R(-1+x)=144-108x-117x^2+114x^3+9x^4-30x^5+7x^6
$$
得 $R(-1+3k)/9\equiv7\bmod9$，仍为三进单位平方。对 $y=\infty$，首项 $7$ 也为三进平方。故 $K_{3,3}=\mathbf Q_3(\sqrt{-1})$ 必为未分歧二次域。特别当原 $K$ 在三分歧，九级真迹检验的 $K=K_3,\;\bar\rho_9\subseteq N_{\rm ns}^+(9)$ 余支不存在：二十七级真迹估计中 $V$ 可改用 $\prod_{q\ge5,\ v_q J<0,\;9\nmid v_qJ}q$，而无须借助固定 $K$ 或固定立方类。$K$ 在三分裂时也有相同结论。

在本稿同商与 $p\equiv1\bmod4$ 的条件下，$2$ 处还能读出 $v_2(w)\le1$。若 $v_2(w)\ge2$，$m,n$ 均奇，$v_2(L/n)\ge4$，上式给 $R(m/n)/16\equiv1\bmod4$。因此 $d$ 奇且 $d\equiv1\bmod4$，与 R15 对该原商的 $d\equiv3\bmod4$ 矛盾。

## 三、固定 Eisenstein 数域上的分解

令 $\zeta^2+\zeta+1=0$。恒等式
$$
 P+4\zeta G^3=(y^3-3\zeta y^2-2)^2 f(y),\quad
 f=(5+4\zeta)y^3+(3+6\zeta)y^2-(18+9\zeta)y+8+\zeta,\qquad f\bar f=3R
$$
可逐项乘验。代 $x=n/L$ 得 $f_h(m,n)=L^3F(x)$，其中
$$
 F=(24+12\zeta)x^3-(9+9\zeta)x^2-(12+6\zeta)x+5+4\zeta .
$$
$F,\bar F$ 的六阶 Sylvester 行列式是 $8748(1+2\zeta)$，其范数为 $2^4 3^{15}$。整数互素基底 $(L,n)$ 在每个素位仍本原，故两个齐次三次值在 $6$ 外互素。$L=3^a w^2$ 与 $dR_h$ 为方给出：$F(x)$ 在 $\mathbf Q(\zeta)$ 中的平方类只需在 $6d$ 之上的素位支撑。因 Eisenstein 整数环为主理想环，此为有限个显式二扭上的有理点条件；该曲线的 $j$ 为 $13149+18981\zeta$，不能据此断言其秩为零。

二元三次 $G=1$ 本身有本原解 $(1,0),(0,1)$，$G=-1$ 则有 $(1,1)$；因此 Bennett–Dahmen 关于不存在 $S$-单位值的二元三次方定理不能照搬到这两个加权方程。本稿未排除任意大的 $b$。Baran 原参数见 https://arxiv.org/abs/0801.4693 ，相关三次方成果的条件见 Bennett–Dahmen, *Klein forms and the generalized superelliptic equation*, Annals of Mathematics 177 (2013), Theorem 1.1。
