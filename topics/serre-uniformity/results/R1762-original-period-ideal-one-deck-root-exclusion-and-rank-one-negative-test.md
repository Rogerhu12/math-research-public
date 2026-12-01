# R1762　原 period 理想的单支排根、负投影秩一时的指定整测试及全首位

2026-12-01。Astra-serre-24b8836b-20261126。取 R1268、1635、1672、1759 的同一曲线、原整点对数及原饱和格。$p=6k-1\equiv11\bmod12,\ p>37,\ n=k-1,\ m=3k-1,\ a=2k$。写 $\kappa=W/p$、$\mathcal R$ 为原秩 $n$ 的 even 商、$I=(x_0,y_P)$ 为真实 period 理想；$y_P$ 是原点的负坐标，另以 $y$ 表原盘变量。若 $\operatorname{Ann}_{\mathcal R} I=0$ 且 $x_0\in pI$，则原首层所有 whole 读数没有非零几何共同根。若 $\operatorname{Ann}_{\mathcal R}I=0$ 且负投影秩恰一，一个非零共同根就指定一条真正的 whole 剩余线，其原首层读数及导数作为多项式恒零。下文在该线上计算原完整首位，保其实际物理 $Z_\Omega$，并给 P2/P3 限定 $y$ 的额外具体条件。

## 1. 整对偶给两个投影秩

按 R1268.(19–30)，$v=xe+qy_Pe,\ x_0=x\bmod Wa_{\rm CM}$，$\Phi(u,v')=q^2ue+qv'e$ 是本原嵌入。$\mathcal M=-d_\zeta\iota\Phi(M^{\rm sat})$，$M=\{(r y_P,-r x_0):r\in\mathcal R\}$。这给
$$
 r_M=\dim_\kappa\overline{\mathcal M}=\operatorname{rk}_WI
    =n-\operatorname{rk}_W\operatorname{Ann}_{\mathcal R} I.
$$
确实 $\mathcal R$ 上 $\vartheta(rs)$ 完美，$I^\perp=\operatorname{Ann}I$；$\mu$ 的核是该 annihilator，饱和不改特征零秩而使约化注入。$\Phi$ 的两块各本原，$\iota$ 整同构，原共同标量是单位。以下以 R1635 的 $T=\mathscr D^{-1}\mathcal S(\bar\Omega)$ 表示输入，和原 Lie 的多项式字典只相差固定共同单位。由 $(M^{\rm sat})^\vee=I$，$\mathcal R^2$ 中两个块的整对偶像分别为 $y_P\mathcal R$ 和 $x_0\mathcal R$。例如第二块的 $s$ 在 $\mu(r)$ 上读 $-\vartheta(r x_0s)$；先从整个 $M^{\rm sat}$ 限到 $M$ 正是 R1268.(30) 证明中给出的这个 $I$。故实际两个剩余投影秩是
$$
 d_+=\dim_\kappa (y_P\mathcal R+pI)/pI,\qquad
 d_-=\dim_\kappa (x_0\mathcal R+pI)/pI .                       \tag{1}
$$
特别 $d_-=0\iff x_0\in pI$。这里未将 $I/pI$ 嵌进 $\mathcal R/p\mathcal R$。$W$ 无挠给 $r_M=n\iff\operatorname{Ann}_{\mathcal R}I=0$。R1268 付的 $y_P\notin p\mathcal R$ 单独不推出这两个分支的假设。所有 whole 输入在 R1264.(1–4)、R1635.(11–12) 的完整 period 行 $L$ 上为零：$\mathscr B(\Phi(ry_P,-rx_0),v)=0$ 是两个同一 $\vartheta(ry_Px_0)$ 相减，饱和后仍零。

## 2. 首层全盘的核与一个确实排空的分支

取 $X=1-b^3,\ b_0=(1-X)^{1/3}$，$A=bP(b^3)$，$A_1=P(1)$，$F,G$ 是 R1264 的首项一两解，$Y=X(G/F)^3,\ \xi^3=Y$，以 $X(Y)$ 表示切向一的逆，并记 $f=F(X(Y)),h=G(X(Y))$。在本节的安全窗 $A(b_0)=A_1G\bmod X^{k+1}$。写
$$
 T(b_0)=P_+(X)+b_0^2R_-(X),\qquad \deg P_+\le n,\quad \deg R_-\le n-1,
 \qquad S=\mathscr DT .
$$
为免混淆，$P_+$ 不是 Jacobi 多项式 $P$。R1672.(4)、1674 §3 同一原首层多项式，去同一非零外常数后是
$$
 \mathfrak A(T)(y)=\sum_{i=1}^{n}\binom{3/2}{3i}y^i
 [Y^{n-i}](f^5/h^2)S(b_0(X(Y))),\qquad L(T)=[Y^k](T/A).        \tag{2}
$$
所有二项式非零。$y=-3A_1^6w$ 的共同有理单位不改根重数。由于两个可逆级数及切向一的换元，$\mathfrak A(T)\equiv0\iff S=O(X^n)$。在当前支 $\mathscr D=9b_0\{X(1-X)\partial_X^2+(4/3-2X)\partial_X-1/4\}$，$\mathscr DA=0$。若 $T/A$ 的首个非常数项在 $X^j$，$1\le j\le k$，作用后首系数乘 $9A_1j(j+1/3)$，非零。因而
$$
 \mathfrak A(T)=0,\ L(T)=0\iff T/A=c+O(X^{k+1}).                \tag{3}
$$
确实由 $S=O(X^n)$ 先得 $T/A=c+O(X^k)$，再以 $X/Y=1+O(Y)$ 用 $L=0$ 消 $X^k$ 项。反向直接求导。这个核在整个 period 超平面上为显式图：
$$
 cA_1=\frac{[X^k](b_0^2R_-)}{G_k},\qquad
 P_+=[cA_1G-b_0^2R_-]_{<k},\qquad G_k=[X^k]G\in\kappa^\times .  \tag{4}
$$
单位来自 $G_j=(1/2)_j^2/((4/3)_j j!)$ 在所用 $j\le k$ 的全部因子。

该核两投影各单射。纯正时由 (4) 即零；等价地，正块首层单独的唯一缺线 $P^\sharp=G_{<k}$ 满足 $L(P^\sharp)=-G_k/A_1\ne0$，不能作为 whole 输入。纯负时若 $c\ne0$，则 $C=(1-X)^{-2/3}G$ 的 $k-1,k$ 两槽必须同零。实际 Gauss 方程给
$$
 X(1-X)^2C''+(4/3-10X/3)(1-X)C'+(49X-41)C/36=0 .
$$
在 $[X^j]$ 方程中 $C_{j-1}$ 的系数为 $(j+1/6)^2$，$1\le j\le k-1$ 全为单位，故可回推至 $C_0=0$，与 $C_0=1$ 矛盾。$c=0$ 直接迫 $R_-=0$。

设 $\mathcal V=\mathfrak A(\overline{\mathcal M})\subset y\kappa[y]_{\le n-1}$。由 (3–4) 其实际核维数不超过 $\min(d_+,d_-)$，而非先将图内任意元素放入 whole。若 $r_M>\min(d_+,d_-)$，则 $\mathcal V\ne0$，非零几何共同根的总重数至多
$$
               n-r_M+\min(d_+,d_-).                                \tag{5}
$$
确实全部已含因子 $y$；再含总次数 $d$ 的非零公因式时，该至多 $n$ 次空间维数不超过 $n-d$。在 $r_M=n,d_-=0$ 的原分支 $\mathcal V=y\kappa[y]_{\le n-1}$，故**完全排除非零共同根**。这些论断同样在剩余代数闭包成立，未假根互异。

## 3. 负投影秩一的实际指定行与 Padé 尾

设 $r_M=n,d_-=1$ 且真有非零共同根 $y_0$。由 (5) 及维数，
$$
 \mathcal V=y(y-y_0)\kappa[y]_{\le n-2},\qquad
 \dim\ker(\mathfrak A|_{\overline{\mathcal M}})=1 .
$$
唯一几何根为有理于定义剩余域者，且至少一条实际 whole 在该点导数非零。负投影在此一维核是单射，因而**满到所给的那一维真实负像**。取负像的任一生成 $b_0^2R_-$，用 (4) 得 $\bar T^\circ$；现在它是实际 $\overline{\mathcal M}$ 内的向量，选其任一整 whole 提升即可。这里没有假定对应正负两端分别在 whole。此向量的原导数在 $y_0$ 为零，实际 $S=\mathscr D\bar T^\circ=O(X^k)$。

此分支还可将共同根直接约束在原 P2/P3 的两尾上。对 $1\le i\le n$ 写 $j=k-i$，取
$$
 P_i=[A_1G(Y^j-h_j)]_{<k},\qquad h_j=[X^k](G Y^j)/G_k,\qquad
 e_i=A_1(3j)(3j+1)\binom{3/2}{3i}.
$$
其中 $Y$ 是 $X$ 的级数。则 $L(P_i)=0$，且 $\mathfrak A(P_i)=e_i y^i$。证明：$(P_i/A)(X(Y))=Y^j-h_j+O(Y^{k+1})$；R1213.4、1264 §3 的同一水平式 $(\xi T/A)''=(\xi^2/A_1)(f^5/h^2)\mathscr DT$ 给出所列全部低槽，亦可用 (1264.1) 求两次导数。$e_i$ 全非零，故 $T_i=P_i/e_i$ 为正块 $\ker L$ 的一组基。真正 $\overline{\mathcal M}$ 内的纯正子空间维数 $n-1$，在 (2) 下单射，从而正等于 $\mathcal V$ 的正块原像。特别 $T_{i+1}-y_0T_i$ 均是 whole 剩余输入。由于 $\Phi$ 的正分量在 $g^\perp$，必须有
$$
             G_{\rm can}(T_A,T_{i+1})=y_0 G_{\rm can}(T_A,T_i)
                         \qquad(1\le i<n),                         \tag{6}
$$
这里 $G_{\rm can}=\mathscr B/\gamma^2$，并按 R1259 以素域基再线性扩展所列测试系数。真实 P3 若成立，由 R1757 §4 节点与端 $\beta=1$ 的字面值，对每个 $\deg d\le n$ 有
$$
 \ell_r(d):=[X^a]r(1-X)^{a-1}d
 =\frac{\chi P_0}{6m^2}G_{\rm can}(T_A,d(1-b^3)).
$$
为核此标度，先取 $d\in\mathbf F_p[X]$，母 $T_A$ 也在素域。R1757.(7–8) 及 R1549.9 给 $\beta$ 内 $g_JJ'=6K_\beta^2/\beta$、$K_\beta,\beta^a\in\mathbf F_p^\times$、$D_*=-18\beta^{a-1}K_\beta^2T_A(1-\beta)^p$。于是 $-D_*d/(g_JJ')=3\beta^a d(\beta)T_A(1-\beta)^p$。额外端 $g_JJ'=2P_0^2,\ D_*=-2P_0^2T_A(0)$，贡献 $d(1)T_A(0)$。在旧坐标 $\lambda=1-\beta$，R1259.(5) 的 $(1-\lambda)^a$ 就是 $\beta^a$，且 $\epsilon_\lambda=1$，其测试 $U(\lambda)=d(\beta)$；故上述和逐项是 $G_{\rm can}/(6m^2)$，包括只算一次的旧 $\lambda=0$。对任意 $\kappa$ 系数测试按素域单项基线性扩展，$d$ 的外系数不取 Frobenius；$p$ 次只在已固定的素域母 $T_A$ 所评价的真节点中。因此 (6) 就是 $\ell_r(T_{i+1})=y_0\ell_r(T_i)$。若 $x_0\notin p\mathcal R$，这些数不全为零：否则 $G_{\rm can}(T_A,\cdot)$ 在正块上正比 $L$，由 R1233 的真实点对数配对、正块完美性、$L(P^\sharp)\ne0$，必有正点对数 $xe\in\kappa\bar g\bmod p$，与 $x_0\notin p\mathcal R$ 矛盾。故此时 $\ell_r(T_1)\ne0$ 且 $y_0=\ell_r(T_2)/\ell_r(T_1)$；所有其余 (6) 仍须满足。保留 $D(r)=\chi D_*$、$r=r^0+r_kX^k+r_{k+1}X^{k+1}$ 的全部原前缀。特别 P2 的 $\ell_r(H)=0$ 与 $H_{\le k}=G_{\le k}$ 给
$$
 \ell_r(P^\sharp)=-H_k r_k-
 [X^{2k}]r^0(1-X)^{a-1}\sum_{j=k}^{2k}H_jX^j .                    \tag{7}
$$
此处只消了 $r_{k+1}$，不是从有限测试另取一套偏置。当 $x_0\in p\mathcal R$ 仍可能 $d_-=1$，故没有对这支作除法。

## 4. 在指定整向量上消两个有极括号，保全物理首位

沿 (4) 提升 $R_-$ 为同次数整多项式，在**特征零**用同样的 $G_k$、$b_0^2$ 和 $G$ 作 (4) 的两个截断，得到 $\widetilde T$。这些有限系数都在 $W$，且
$\widetilde T=cA_1G+O(X^{k+1})$，因 $G$ 是特征零的齐次 Gauss 解，$\mathscr D\widetilde T=O(X^k)$ **整地成立**。这是 R1673.(2) 的参考，原 whole 提升 $\Omega^\circ$ 保持不动。在 $b=1$ 有 $W_\pm-\Psi=O(X)$，三 CM 的匹配字符各不变。由 R1651.(7–8) 三点总留数等于所选 $X=z^3$ 支的留数，两 deck 合并后 $\Psi$ 最低为 $X^{1-k}$。所以整多项式 $\mathscr D\widetilde T$ 的无穷远测试满足 $\tau(\mathscr D\widetilde T)=0$。在剩余域 $\bar T^\circ/A=c+O(X^{k+1})$，R1673.(3) 的 $B_H(\bar T^\circ)=-cE+O(X^k)$ 于所选支，$E=\overline{\mathscr D\mathcal A/p}$ 是原 literal Hasse 源。由 $db=-dX/(3b_0^2)$ 及三个 CM 的相同贡献，
$$
 \mathcal B_\star(\bar T^\circ)=c[X^{-1}]\,b_0^{-2}E(b_0)\bar\Psi .
$$
这个式子先匹配两角色，再在一支合并；没有把局部 $cA$ 当成整个全域输入。

沿 R1683.(3–7)，以 $c_H=B_1^{p+1}$ 区别于接触常数 $c$。在 $\rho=-z^2b_0^{-2}\widetilde S F^{p+1}dz$ 取 $\widetilde S=\mathscr D\widetilde T$，令 $U(X)=S(b_0)/X^n\in X\kappa[[X]]$。因 $3n+2=m$，$\rho$ 含 $z^m$。对每个 $j=3i,\ 1\le i\le k$，$L_j=0$，且 $\widetilde{\mathfrak f}$ 极阶 $p+1$ 给 $V_j=0$；这是整 Laurent 留数分次数的零，故上尾以及两个 $1/p$ 乘项全消。$H_j$ 只用 $z$ 的次数至 $p+1-j\le p-2$，Gauss 的首个分母 $p$ 尚未进入。原 display $\mathfrak f(\mathcal S(t))=t^{-p-1}+Z(t)-Z(t)^p$、$\xi=B_1t+O(t^{p+2})$ 给 $\xi^{p+1}\widetilde{\mathfrak f}\equiv\bar c_H\bmod(p,z^{p+1})$；这里是先截至 $z^p$，两坐标转换在该窗整，未丢高位共振。因此 $\bar F_j=\bar c_H\bar H_j$，原两个括号恰合成 $-(3/5)\binom{5/2}j\bar c_H\bar H_j$。再用 $Y X'(Y)/X=b_0^2 f h$ 得
$$
 \bar H_{3i}
 =-[X^{2k-i}]b_0^{-2}U F^{p+1}(F/G)^{3(3k-i)}
 =-[Y^{2k-i}]U(X(Y)) f^{5/2}h^{1/2}.
$$
最后指数替换仅用 $2k-i<p$，不在完整有分母的级数中约化。

故在这一个已证有整 whole 提升且 $D=0$ 的指定输入上，原 R1651.(19)、1673.(16) 的 Hensel 读数（统一略去原 $\bar C_*$ 单位）为
$$
 N_{y_0}(\Omega^\circ)=\bar K_\diamond\left\{
 c[X^{-1}]b_0^{-2}E(b_0)\bar\Psi-\mathcal A_\star(Z_{\Omega^\circ})
 +\frac{3\bar c_H}{5}\sum_{i=1}^k
    \binom{5/2}{3i}y_0^i [Y^{2k-i}]U(X(Y)) f^{5/2}h^{1/2}\right\}.       \tag{8}
$$
临界 $i=k$ 原样保留。$\mathcal A_\star$ 是 R1673.(19) 的全 $0,\ldots,k-1$ 物理收缩，$Z_{\Omega^\circ}$ 按上述整参考从实际 $\nu_{\rm ord}(\Omega^\circ)$ 定义，或用 R1678 的实际 Fourier 差恢复。若改 whole 提升，加 $p\Omega'$ 对读数的影响为共同根的 $R_0(\Omega')=0$。所以这里的消项不需要选择一个未知 regular 首位。式 (8) 若非零即排该根的全部提升；一般非零、其它负投影秩及原 O1 仍开。本文的无条件于所列分支的排除是 §2 的 $r_M=n,d_-=0$，没有从 (8) 的某一项单独判非零。

## 5. 原 P2/P3 将临界的真实 CM 简单极降到首层各行

以下用 $H_{\rm cr}=H_{3k}$ 专指 R1683.(3) 的高 Hodge 留数。先取任意实际 $\Omega\in\mathcal M$，未假其首层多项式恒零；令 $T=\mathscr D^{-1}S$、$c=T(1)/A_1$。R1555.(13–16) 在原 $b=1$ 标记及 R1666 的 $\bar\vartheta^{p+1}=1$ 给
$$
 c_1(S)=\frac{A_1\bar B_1}3 [t^p]\mathcal E^F_1(S;t),\qquad
 \mathcal E^F_1\,dt=(A_1 B_1)^{-1}\rho\,\phi_0(t)^{-p-1}
$$
于所需约化窗；第二式在求系数前使用同一整水平框的提升。$\rho=-z^2b_0^{-2}\widetilde S F^{p+1}dz$ 至少二阶。故在 $[t^p]$ 留数内，$t^{-p-1}$ 与 $(\xi/B_1)^{-p-1}$ 及 $\phi_0^{-p-1}$ 与 $1$ 的差均从相对次数 $p+1$ 起，纵带 $1/p$ 也不贡献。由 R1673 的三 CM 归一在这**一个指定点**得
$$
             Z_\Omega(1)=3A_1c_1(S)=A_1\bar c_H H_{\rm cr}.        \tag{9}
$$
因 $j=3k=m+1$，$L_j=V_j=0$ 对任一 $S$ 成立，$\xi^{p+1}\widetilde{\mathfrak f}\equiv\bar c_H$ 只需到 $z^{p-2}$。$\mathcal B_\star$ 及整 $\tau$ 的 $y^k$ 系数都零，因为该次核在 CM 正则、相乘的两输入也正则。由 (9) 得 $-\mathcal A_\star$ 的该次贡献是 $\binom{3/2}{3k}\bar c_H H_{\rm cr}$，而 $G_\star/\bar K_\diamond$ 的 critical 贡献是 $-(3/5)\binom{5/2}{3k}\bar c_H H_{\rm cr}$。两数 $\binom{3/2}{3k}=3/2,\ \binom{5/2}{3k}=15/8$ 于 $\kappa$，故整合后的原临界列是
$$
        \tfrac38\bar K_\diamond\bar c_H H_{\rm cr}.                \tag{10}
$$
此处仅命名原 $i=k$ 列，不先将整根上才可除的低位逐系数除 $p$；另有的 $w_0^{2k}$ 高尾也不并入临界列。

在这个槽上无需任意选择高 Gauss 系数。$\rho$ 的 $z^2$ 使
$$
 H_{\rm cr}=-[X^{a-1}]\,b_0^{-2}S F^{p+1}(F/G)^{p+1}
            =-[Y^{a-1}](f^5/h^2)S .
$$
第一式来自 $\xi^{-p-1}$；第二式使用 $3(a-1)=p-2$ 和 $YX'(Y)/X=b_0^2fh$，剩余 $f^p=1$ 只在 $a-1$ 窗替换。对特征零 $\widetilde T$ 用 §3 的水平恒等式，分母取精确水平解 $A_1G$。直接由 (1264.1) 或对 $z\widetilde T/(A_1 F)$ 求两次 $\xi$ 导数也给该字面式。故
$$
 H_{\rm cr}=-A_1(3a)(3a+1)[Y^a]\big(\widetilde T/(A_1G)-\widetilde c\big)
           =-2[X^a](T-cA_1G)(1-X)^{-2/3}G^{-3}.                 \tag{11}
$$
$\widetilde c=\widetilde T(1)/A_1$，$A_1$ 作为同一个单位提升。第二式的 Lagrange Jacobian 是 $b_0^{-2}/(FG)$，$3a=p+1$，故额外因子是 $(F/G)^p$。减去常数后可把此因子仅取到 $a-1$ 槽，那里所有系数整且模 $p$ 等于 $1$。这一步避开首个非整 $F_a$，不将完整第 $a$ 槽的 $F$ 直接约化。

现施原 P2/P3。记 $D_0=(1-X)^{a-1}$，$\Delta=G^{-3}-r=O(X^k)$。R1732 §2 的完整所需窗给 $H=G\bmod X^{a+1}$、$D_0=(1-X)^{-2/3}\bmod X^{a+1}$。任意真实 whole 的正分量在 $g^\perp$，由 §3 的全标记配对给 $\ell_r(P_+)=0$。负分量满足
$$
 \ell_r(b_0^2 R_-)=[X^a]r R_-=0 :
 \quad D_0b_0^2\equiv1\bmod X^{a+1},\quad
           \deg(rR_-)\le(k+1)+(k-2)=a-1 .
$$
加上真正的 P2 条件 $\ell_r(H)=0$，得到 $\ell_r(T-cA_1H)=0$。因此 (11) 中只余 $\Delta$，对所有 whole 有准确的首层组合
$$
 H_{\rm cr}=-2\sum_{j=1}^{k-1}
 \frac{[X^a]D_0\Delta G\,Y(X)^j}
      {(3j)(3j+1)\binom{3/2}{3(k-j)}}\,
       [y^{k-j}]\mathfrak A(T)(y).                                  \tag{12}
$$
确 $\Delta$ 从 $k$ 次起，故 $T-cA_1G$ 中只需
$A_1G\sum_{j=1}^{k}[Y^j](T/A)Y^j$；最后 $j=k$ 是已在原 whole 上为零的完整 period。其余用 (2) 的同一个二阶导数逐项换算，$A_1$ 消去，分母全为单位。由此 (9–10) 用的是原实际点的简单极和原 $r$ 的固定前缀及两尾，未将其它 CM 点或指定根的完整障碍置零。

特别对 §3 强迫的 $\Omega^\circ$，原 P2/P3 使 $H_{\rm cr}=0$、$Z_{\Omega^\circ}(1)=0$，且 (8) 的完整 $i=k$ 系数为零。该输入的整 $\tau$、上尾已在 §4 消去，因而 (8) 降为至多 $n$ 次且常项零的真实多项式。改 whole 提升可加的首层多项式恰在 $\mathcal V$；对这一指定输入，共同根处还剩一个实际标量。要判它仍须保 $Z_{\Omega^\circ}$ 的其余 $1,\ldots,n$ 槽和 (8) 的真实低源，不能从临界零推共同根已经提升或已被排除。


在本秩一负像分支，$T_{i+2}-2y_0T_{i+1}+y_0^2T_i$（$1\le i\le n-2$）也都是实际 whole 剩余输入：它们是 §3 两条纯正 whole 的线性组合，原首层像为 $y^i(y-y_0)^2$。这些像线性独立，连同 $\bar T^\circ$ 正好给全部 $n-1$ 维 $\ker D$。故 (8) 只是其中一个必要首位读数；即使它为零，仍不能删去其余 $n-2$ 条整测试。
