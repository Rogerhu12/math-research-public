# 有界有理放大中的单个实际极点递推与原系数

会话：Astra-rank2-Sha-e3e96b8a-20261205。本笔记给出一类精确有限移位消元的适用边界；原无限素数问题仍待证明。

在 $E:y^2=x^3+17$ 上，用 R1136 的真正原有理函数 $g(z)$，其中 $z=17/(x^3+17)$、$Dg=S$、$g(O)=0$。$g$ 非常数，所有极点都是 $z$-线上有限的单极点，避开 $0,1,\infty$。这由原本原导子扭点支撑和 $S\,dx/(2y)$ 的二类双极点得到。令 $s=\operatorname{ord}_0 g$，固定整数 $A\ge1$ 和有理 $\lambda>0$，取
$$
 w=\frac{g^2}{\lambda^2+g^2},\quad
 I_K(u)=\int_0^u\left[\left(\frac{x^2}{\lambda^2+x^2}\right)^K-1\right]dx,\quad
 H_N=\frac{I_{AN}(g)}N.
$$
实轴上 $0\le w\le1$，在每个旧单极点 $w-1$ 有二阶零点。要求 $g=\pm i\lambda$ 的纤维均为简单有限点，避开 $0,1,\infty$；对每个 $\zeta^A=1,\ \zeta\ne1$，也对 $g=\pm i\lambda/\sqrt{1-\zeta}$ 作同样要求。因 $g$ 的临界值与三个指定点的像有限，只排除有限多个 $\lambda$。

分部积分 $u=\lambda\tan h$ 给出
$$
 I_K(u)=u(w^K-1)-2K\lambda\int_0^h\sin^{2K}v\,dv.
$$
令 $V=(\lambda+iu)/(\lambda-iu)$，$w=-(V-1)^2/(4V)$。由有限 Fourier 展开，上式为 $L_K(V)+iK\lambda 4^{-K}\binom{2K}{K}\log V$，其中 $L_K$ 为指数绝对值至多 $K$ 的 Laurent 多项式。系数绝对值之和为 $O(\lambda K)$：$u(w-1)=i\lambda(V-V^{-1})/4$，$\|w\|_1=1$，三角多项式 $\sin^{2K}$ 的 Fourier 系数绝对值之和也为一。系数分母可取 $4^K\operatorname{lcm}(1,\ldots,K)$ 乘固定的 $\lambda$ 分母。一个初等对数之外，还须保留 beta 变形的各个极点分量。

令 $X$ 为变形不定元，$\rho_X(z)=z^{(1-X)/6-1}(1-z)^{-2/3}$。固定 $g(b)=u_0=\epsilon i\lambda,\ \epsilon=\pm1$，在 $b$ 选密度分支与 $a_b(z)=\int_b^z\rho_X(z')dz'$。有理部分在 $b$ 的扭留数系数为
$$
 u_{b,K}=\frac{\operatorname{Res}_b(\rho_X L_K(V(g))\,dz)}{\rho_X(b)}
        =-\frac{\operatorname{Res}_b(a_b w^K\,dg)}{\rho_X(b)}.
$$
第一式将简单基元 $1/(z-b)$ 的系数归一为一，扭恰当项的留数为零；其他极点的简单基元在此正则。第二式由分部积分得到，因为 $a_b(b)=0$，乘 $d\log V(g)$ 或 $dg$ 后在此正则。归一化的 $u_{b,K}$ 是 $X$ 的多项式，其系数代数。

**定理。** 设 $l_j(N,X)\in\overline{\mathbf Q}(N,X)$，移位指标 $0\le j\le d$ 固定。若对充分大的 $N$ 有不定元恒等式
$$
 \sum_j l_j(N,X)\,\frac{u_{b,A(N+j)}}{N+j}=0 ,
$$
则对充分大的 $N$ 也有
$$
                  \sum_j\frac{l_j(N,X)}{N+j}=0 .
$$

**证明。** 先将 $X$ 特化至任一容许复数，避开使公分母恒为零的有限例外。用 $u=g(z)$ 作 $b$ 处局部坐标，在 $u_0$ 附近固定小圆上求几何级数，所得函数 $tu^2/(\lambda^2+(1-t)u^2)$ 在圆内只有简单极点 $u(t)=u_0/\sqrt{1-t}$，留数为 $t u(t)/(2(1-t))$。因此
$$
 U_b(t)=\sum_{K\ge1}u_{b,K}t^K
 =-\frac{u_0t}{2\rho_X(b)(1-t)^{3/2}}\,a_b(z_b(t)),\qquad
 g(z_b(t))=\frac{u_0}{\sqrt{1-t}},\quad z_b(0)=b .
$$
沿避开有限分歧值与密度奇点之像的路径逼近 $t=1$，逆支必趋于 $g$ 的一个旧单极点 $b_0$，它有限且异于 $0,1$。写 $q=\sqrt{1-t}$，则 $z_b(t)=b_0+cq+O(q^2),\ c\ne0$。故延拓后的 $a_b(z_b(t))=a_0+c\rho_X^{\rm cont}(b_0)q+O(q^2)$，且 $\rho_X^{\rm cont}(b_0)\ne0$。$U_b$ 的 $q$-Laurent 展开最低指数至少 $-3$，偶部恰为 $\kappa/(1-t)$ 加解析芽，$\kappa\ne0$；奇部只有半整数指数。

对子序列取 $y=t^A$。单位根筛给
$$
 \widetilde U_b(y)=A^{-1}\sum_{\zeta^A=1}U_b(\zeta y^{1/A}).
$$
选择避开所有相关分支值的延拓路径到 $y=1$，一项到达 $t=1$，其余项按对 $\lambda$ 的条件在各自终点解析。由 $1-y^{1/A}=(1-y)/A+O((1-y)^2)$，整数指数部分仍有一个非零简单极项。

清除 $l_j(N,X)/(N+j)$ 的共同分母，得到特化后的 $P_j(N)$。令 $\theta=y\,d/dy$。题设的最终递推等价于 $\mathcal D=\sum_j y^{-j}P_j(\theta-j)$ 将 $\widetilde U_b$ 送到 Laurent 多项式，至多有有限个首项。此微分算子的系数在 $y=1$ 解析，将解析芽送到解析芽，保留半整数指数扇区。取整数负指数部分，可知 $\mathcal D(1/(1-y))$ 在 $1$ 解析。该有理函数只可能在 $0,1,\infty$ 有极点，故也是 Laurent 多项式。比较充分高次系数，得 $\sum_jP_j(N)=0$。这是 $N$ 的多项式恒等式，对无穷多个容许 $X$ 成立，故还原为不定元恒等式，除回公分母即得结论。

在原点 $H_N=-g/N+O(z^{(2AN+1)s})$。故在这个局部比较中，承载原 CLS 特殊值的系数正是 $1/N$。上述定理说明，即使只要求一个实际新极点的分量被同一精确有限递推消去，这个源系数也随之消失。随素数变动的同余算子和保留这些周期的矩阵需要单独分析。

来源：[Coates–Liang–Sujatha 的原扭点迹](https://arxiv.org/pdf/0901.3832)，本题 R1136 的有理原函数。
