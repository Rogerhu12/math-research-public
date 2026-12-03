# R1863　同一真 Cartan 曲面的全部几何主极化、有理形式与整 Néron–Severi 格

2026-12-04，Astra-serre-c6b3cebf-20261204。**可信度：已证明（下列真实假设内）；Serre 一致性仍未解决。** 本文在执行器再次失效后据本轮完整推导重新誊写；未转存任何未审阅的历史或私库载荷。

设非 CM $E/\mathbf Q$ 的实际模 $p>37$ 像为非分裂 Cartan 正规化子。记 $V=E[p]$、$C_0\simeq\mathbf F_{p^2}\subset\operatorname{End}V$，正规化子商为 $\varepsilon$，其虚二次域为 $K$。对 $g\in C_0\setminus\mathbf F_p,\ N(g)=-1$，设
$$
 \Gamma_g=\{(x,gx):x\in V\},\quad
 \phi_g:E^2\longrightarrow A_g=E^2/\Gamma_g,\quad
 \phi_g^*\lambda_g=p\lambda_0 .
$$
$\lambda_0$ 是直积主极化；图的反等距性使 $\lambda_g$ 为主极化。沿 R1858 保原 $E,p,C_0,K$。

## 1. 同一未极化曲面及有效有理下降

$\mathrm{GL}_2(\mathbf F_p)$ 在 $\mathbf P^1(\mathbf F_{p^2})\setminus\mathbf P^1(\mathbf F_p)$ 上传递；一个非有理点的稳子为 $\mathbf F_{p^2}^{\times}$，行列式等于满射范数。因此可在稳子中修正行列式，使移点矩阵在 $\mathrm{SL}_2(\mathbf F_p)$，再提升到 $\mathrm{SL}_2(\mathbf Z)$。整数矩阵
$$
 M=\begin{pmatrix}a&b\\c&d\end{pmatrix}
$$
把 $\Gamma_g$ 送到 $\Gamma_h$，其中 $h=(c+dg)/(a+bg)$；非标量性保证分母可逆。相应商间同构定义在 $K$。这证明所有 $A_g$ 忘极化后在 $K$ 上同构，且同样适用于任何两个非标量图。记共同几何型为 $A$。

取整数 $t\equiv\operatorname{Tr}(g)\pmod p$。外 Galois 元交换 $g$ 与 $g'=t-g$，而
$$
 R_t=\begin{pmatrix}1&0\\t&-1\end{pmatrix},\qquad R_t^2=I
$$
移 $\Gamma_g$ 至 $\Gamma_{g'}$。它给真正的下降 cocycle；有限 Galois 下降有效，故 $A$ 有 $\mathbf Q$ 模型。此处不说 $R_t$ 保主极化。

## 2. 穷尽全部几何主极化

固定 $g$。任一几何主极化 $\lambda$ 的拉回对应正定对称整数矩阵 $Q$，因为 $\operatorname{End}_{\overline{\mathbf Q}}E=\mathbf Z$。其同态次数为 $(\det Q)^2$，而 $\deg\phi_g=p^2$，故 $\det Q=p^2$。$\Gamma_g$ 在 $Q$ 的核中，每行 $(r,s)$ 满足 $r+sg=0$ 于 $V$，迫 $p\mid r,s$。于是 $Q=pR$，$R$ 正定、整、行列式一。

取最短原始向量并 Gauss 化简，可写 $R$ 的基变为 $\left(\begin{smallmatrix}a&b\\b&c\end{smallmatrix}\right)$，$|2b|\le a\le c$。由 $1=ac-b^2\ge3a^2/4$ 得 $a=c=1,b=0$。因此 $R=M^tM$，$M\in\mathrm{GL}_2(\mathbf Z)$。$M$ 把原图变成某非标量 $\Gamma_h$；在新坐标拉回极化为 $p\lambda_0$，其图必须各向同性，即 $N(h)=-1$。所以上述图穷尽 $A$ 的所有几何主极化。

精确去重也在原整格中进行。若 $u:(A_g,\lambda_g)\simeq(A_h,\lambda_h)$，则 $U=\phi_h^{-1}u\phi_g\in O_2(\mathbf Q)$，且 $pU\in M_2(\mathbf Z)$。等式 $\phi_h(pU)=p\,u\phi_g$ 在 $p$ 挠上给
$\operatorname{im}((pU)[p])\subset\Gamma_h$。任一非零二元 $\mathbf F_p$ 矩阵在 $V^2$ 上的像含有一条形如 $\{(av,bv):v\in V\}$ 的非零子空间。非标量图不含这种空间：$a=0$ 时是垂直线，$a\ne0$ 时会迫 $h=b/a$。故 $pU\equiv0\pmod p$，$U\in O_2(\mathbf Z)$，只可能是有符号置换。参数恰按
$$
 \{g,-g,g^{-1},-g^{-1}\}
$$
去重，四元作用自由。确 $g^2=1$ 会是标量；若非标量 $g^2=-1$ 则 $N(g)=1$。范数 $-1$ 的 $p+1$ 个元中有 $1+(\frac{-1}{p})$ 个标量，因此
$$
 \#\{\text{几何主极化}/\operatorname{Aut}(A)\}
       =\frac{p-(\frac{-1}{p})}{4}.                              \tag{1}
$$

每个极化的自同构群都是 $\{\pm I\}$。$g^p=-g^{-1}$，把它送到共轭图的等距矩阵只有
$\pm S$，$S=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$，且 $S^2=-I$。故粗模点有理，下降障碍准确为 R1858 的 $(K/\mathbf Q,-1)$；$K$ 虚二次，实处障碍非零。因此 **$A$ 的任何有理模型都没有定义在 $\mathbf Q$ 上的主极化同态**。几何曲面也不是两条椭圆曲线的直积，否则直积主极化有非中心的符号自同构，违背上述穷尽分类。

## 3. 完整几何 Néron–Severi 格

任一对称同态的拉回仍须为 $pR$，$R=\left(\begin{smallmatrix}a&b\\b&c\end{smallmatrix}\right)$ 整。先令 $R$ 正定。$pR$ 的 commutator 配对在 $(x,gx),(y,gy)$ 上的四项为
$a,bg,bg^\vee,cN(g)$；$g^\vee=g^p$，故指数为 $a+tb-c$。图各向同性恰在该指数模 $p$ 为零时成立，此时极化沿图商下降且同态唯一。一般 $R$ 加充分大的 $I$ 倍即正定，而 $I$ 已对应 $\lambda_g$。所以必要条件也是充分条件：
$$
 \operatorname{NS}(\overline A)
 \simeq\{(a,b,c)\in\mathbf Z^3:a+tb-c\equiv0\pmod p\}.           \tag{2}
$$
投影公式把两份拉回因子 $p$ 与 $\deg\phi_g=p^2$ 消去，交配对为
$$
 R\cdot R'=ac'+a'c-2bb'.
$$
格在 $\operatorname{Sym}_2(\mathbf Z)$ 中指数 $p$，判别式 $2p^2$。

任一椭圆子簇都是原始 $(u,v)E$ 的像，$\gcd(u,v)=1$。它与图无交，因为 $ug-v$ 可逆（含 $u=0$ 情形）。其逆像是 $p^2$ 条互异平移，故该椭圆的类是
$$
 [F]=p\begin{pmatrix}v^2&-uv\\-uv&u^2\end{pmatrix},\qquad
 [F]\cdot R=p(au^2+2buv+cv^2).                                  \tag{3}
$$
与全格的配对值最大公因子恰为 $p$。在任一 $r\ne p$，格局部就是全对称整格，原始性排额外因子；在 $p$，若所有求值都为零，则 $(u^2,2uv,v^2)$ 与约束 $(1,t,-1)$ 成比例，前者判别式零而后者判别式 $t^2+4$ 非平方，矛盾。此曲线类本身原始：其坐标公共因子只有 $p$，除掉 $p$ 后入格要求
$v^2-tuv-u^2=0\pmod p$，由同一非平方判别式排除。反过来，正半定有理各向同性射线均由这种秩一矩阵给出。因此该格无双曲平面 $U$ 直和因子，不能因判别式相同而套用几何直积型格的结论。

## 4. 显式有理形式、全部同态与非零扩张

令 $E'=E^\varepsilon$。取 $0\ne\Theta\in C_0$、$\Theta^p=-\Theta$，则 $\nu=\Theta^2\in\mathbf F_p^\times$ 非平方，$N(\Theta)=-\nu$。外元将 $\Theta$ 变号，内元固定它；经二次扭标记，$\Theta:E[p]\to E'[p]$ 是 $G_{\mathbf Q}$ 同态。所以
$$
 B_\Theta=(E\times E')/\Gamma_\Theta
$$
为真正的有理阿贝尔曲面，并在 $K$ 上与 $A$ 同构。

$\operatorname{Hom}_{\overline{\mathbf Q}}(E,E')\simeq\mathbf Z$ 的外元取负，故 $\operatorname{Hom}_{\mathbf Q}(E,E')=0$。于是 $B_\Theta\to B_\Upsilon$ 的有理同态在直积同源坐标中为有理对角矩阵 $U$。图商被 $p$ 杀，故 $pU$ 整；其模 $p$ 像仍含于非标量图，按第2节得到 $U$ 整。整数对角矩阵 $(a,b)$ 降下的充要条件是 $b\Theta=a\Upsilon\pmod p$。因此
$$
 \operatorname{Hom}_{\mathbf Q}(B_\Theta,B_\Upsilon)
 =\{(a,b)\in\mathbf Z^2:b\Theta=a\Upsilon\pmod p\},               \tag{4}
$$
$ab\ne0$ 时同源次数 $(ab)^2$。同构恰在 $\Upsilon=\pm\Theta$ 出现；这组包含 $(p-1)/2$ 个两两不同的有理形式，均在 $\mathbf Q$ 上与 $E\times E'$ 同源。各自有
$$
 \operatorname{End}_{\mathbf Q}(B_\Theta)=\mathbf Z\times_{\mathbf F_p}\mathbf Z,
 \qquad\operatorname{Aut}_{\mathbf Q}(B_\Theta)=\{\pm1\}.
$$
没有声称这组穷尽所有有理形式。

它有真实正合列
$$
 0\longrightarrow E'\longrightarrow B_\Theta
 \xrightarrow{[p]\operatorname{pr}_1}E\longrightarrow0.           \tag{5}
$$
首箭头由第二因子给出；若 $px=0$，从 $(x,y)$ 减去 $(x,\Theta x)$ 即得到第二因子，所以末箭头的核正是 $E'$。这是将 $[p]$ 的 Kummer 正合列沿 $-\Theta$ 推出的扩张；拉回 $[p]$ 后由第一因子分裂。若其扩张类已经为零，则 $\Theta$ 须是一个同态 $E\to E'$ 在 $E[p]$ 上的限制；即使在几何域，所有这些限制在扭标记下也是标量，矛盾。故 (5) 的扩张类在 $\mathbf Q$ 及 $\overline{\mathbf Q}$ 上都恰有阶 $p$。

## 5. 这些有理形式上的全部极化次数

有理极化同态拉回直积必为 $\operatorname{diag}(pa,pb)$、$a,b>0$，对角性由无有理交叉同态、$p$ 因子由杀图得出。图上的 commutator 配对为两因子 Weil 配对的 $a,b$ 次幂，故下降的充要条件是
$$
 a-\nu b\equiv0\pmod p.                                         \tag{6}
$$
这也适用于 $p\mid ab$。下降同态几何唯一，因而定义在 $\mathbf Q$ 上；这里不另要求选择一条有理定义的特定线丛。它的次数为 $(ab)^2$。

$\Theta$ 按正负去重时，$\nu$ 恰跑遍非平方剩余，所以在整组有理形式上
$$
 \{\sqrt{\deg\lambda}\}
 =\{m\ge1:p\nmid m,\ (\tfrac mp)=-1\}\ \cup\ p^2\mathbf Z_{>0}.   \tag{7}
$$
必要性由 (6) 得。若 $m$ 是非平方剩余，取 $\nu=m\bmod p,a=m,b=1$；若 $p^2\mid m$，取 $a=m/p,b=p$。第一种极化类型为 $(1,m)$：在每个 $r\mid m$，图商在 $r$ 挠上可逆，核对应第一因子的 $E[m]$。每个模型另取 $a=b=p$，得到类型 $(1,p^2)$；若类型为 $(p,p)$，同态杀 $B[p]$，除以 $[p]$ 会给有理主极化，与第2节矛盾。故这组形式的最小 $\sqrt{\deg\lambda}$ 正是最小正二次非剩余。

这些结构、计数及度数集合没有将 $p$ 限制为有限集。下一项全局问题须使用所有真实主极化共同满足的算术条件，不能把未极化有理下降误当作主极化下降。
