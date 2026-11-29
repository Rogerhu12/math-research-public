# R1372　原 Hermite 读数的对称 Beta 模型、固定邻矩与第四端的多项式伴随链

2026-11-29。**已证明。** 设 $p=6k-1=6N+5>37$ 为素数，$N=k-1,\ M=2k-1$。以下均在 $\mathbf F_p$ 内。取 R1371 的 $x=s^2,c=1/3,\ P_j^c=(c+s)_j(c-s)_j$ 及原 $G,H,F,A_G=G(c)$。记 R1356 的 Hermite 泛函为 $\mathcal L$。$R$ 是原差分算子；$R^\dagger=R_{5/6,-1/6,1/3,1/3}$ 专指 R1356 §1 的另一套自伴 Wilson 算子。后者不表示 R1371 的 Jacobi 矩阵或原 $R$ 关于 $\mathcal L$ 的伴随。

令 $g_j^{\rm old}=(5/6)_j/(4/3)_j$。原第一端 $e=0$ 等价于 $\mathcal L(G)=0$；在此条件下，由 R1365.7 及其后的原 $\mathcal L(H)$ 分部式，
$$
 K_4=\kappa_H\,\mathcal L(H),\qquad
 \kappa_H=-\frac{12\delta^2 M_0\,g_{N-1}^{\rm old}}{6^7\,108^{N-1}},
 \qquad M_0=-\frac{2\,16^M\binom{3M}M}{6M+1}.
$$
该原尺度是单位。本篇全程保留同一 $G,H$ 的实际次数与末系数。

## 1. 两个同参数给完整 Beta 配对

记 $\beta_i=(7/6)_i(1/6)_i$，并取线性映射 $S(P_i^c)=\beta_i z^i$。R1356.2 的两次矩参数移动给
$$
 \mathcal L(P_i^c P_j^c)=\beta_i\beta_j\frac{(2/3)_{i+j}}{(4/3)_{i+j}} .
                                                                    \tag{1372.1}
$$
确实在其一般权上先乘 $P_i^c$，将一个 $c$ 移为 $c+i$，再用未移的 $d=c$ 读 $P_j^c$。第一矩为 $(a+c)_i(b+c)_i(2c)_i/(4/3)_i$；第二步的相应三因子为 $(a+c)_j(b+c)_j(2c+i)_j$，分母 $(4/3+i)_j$。令一般权的形变参数趋零即得式中 $\beta$。在 $i+j\le M$ 的范围 $(4/3)_{i+j}$ 是单位，$(4/3)_d$ 的第一个零在 $d=4k-1$。特别全 $0\le i,j\le N$ 的混合项及以后 $i+j\le2N+1$ 的边界项均合法。

设 $w(z)=z^{4k-1}(1-z)^{4k-1}$，定义
$$
 \mathbf E[f]=\frac{[z^{p-1}]w(z)f(z)}{(-1)^M\binom{4k-1}M}.
$$
对 $0\le j\le M$，逐个二项系数相除给 $\mathbf E[z^j]=(2/3)_j/(4/3)_j$。在此次数范围它对于 $z\mapsto1-z$ 对称，例如由有限 Vandermonde 对每个单项可得。于是 $\mathcal L(PQ)=\mathbf E[(SP)(SQ)]$ 在上述全混合范围成立。这里 $\mathbf E$ 是有限系数，所需分部都只用 $[z^{p-1}]f'=0$；后面的有理表达在指定多项式上抵极后使用。

令 $\theta=z\partial_z,\ \rho f(z)=f(1-z)$。由于 $xP_i^c=(i+c)^2 P_i^c-P_{i+1}^c$，乘 $x$ 的真传输为
$$
 X=(\theta+1/3)^2-z(\theta+7/6)(\theta+1/6),\qquad
 X+\rho X\rho=J_\beta+1/36,\quad
 J_\beta=z(1-z)\partial_z^2+(2/3)(1-2z)\partial_z .
$$
最后一式由两项展开得到。$X$ 在两边乘积总次数允许时自伴，可由 (1372.1) 或 $z^2(1-z)$ 的分部直接核。$J_\beta$ 对真 Beta 泛函亦自伴。在次数 $\le N$ 的原旗，$S R^\dagger S^{-1}=-J_\beta$：两者保旗且在 $z^j$ 上有相同次数对角 $j(j+1/3)$，对同一非退化旗和每个低旗自伴；R1356 §2 的简单谱与每个次数旗的非退化性使各阶首一正交多项式唯一，因而两个算子相等。

## 2. 确切邻矩与一个真实 Gauss 截断

由 R1371.2，
$$
 SG=A_G g(z),\qquad
 g(z)=\sum_{i=0}^N b_i^G z^i,\qquad b_i^G=\frac{(1/2)_i(1/6)_i}{(i!)^2}.
$$
这些系数与 R1232 的原 $u_i$ 逐个满足 $b_i^G\mathbf E[z^i]=u_i$。因此 $\mathcal L(G)=A_G U_N,\ U_N=\sum_{i=0}^N u_i$。又 $X1=1/9-7z/36$，故 $\mathcal L(xG)=A_G\mathbf E[(1/9-7z/36)g]$。下面给出它的固定值。

为清楚起见，令 $C(y)=\sum_{i=0}^N u_i/(i+y)$，$q(i)=(i+2/3)(i+1/6)(i+1/2)$、$d(i)=i^2(i+1/3)$。原 $u_iq(i)=u_{i+1}d(i+1)$。用 $d(0)=0$ 并保 $N+1$ 的真正尾项，得到
$$
 q(-y)C(y)-d(1-y)C(y-1)
 =(29/36-y)U_N+\frac{u_{N+1}}{72(y-5/6)} .
$$
具体将 $q(i)/(i+y)$、$d(i)/(i+y-1)$ 各除出二次多项式，后一商减前一商为 $29/36-y$；移动端为 $u_{N+1}d(N+1)/(N+y)$，$d(N+1)=1/72$。在 $y=4/3$ 两个 Cauchy 和均正则，而 $d(-1/3)=0,\ q(-4/3)=-35/54$。在 $U_N=0$ 时 $C(4/3)=-3u_{N+1}/70$。从 $\mathbf E[z^{i+1}]/\mathbf E[z^i]=(i+2/3)/(i+4/3)$ 得到
$$
 \boxed{\qquad e=0\quad\Longrightarrow\quad
 \mathbf E[zg]=u_{N+1}/35,\qquad
 \mathcal L(xG)=-A_Gu_{N+1}/180\ne0 .\qquad}                     \tag{1372.2}
$$
$u_{N+1}$ 的每个因子在此范围均为单位。$C(1/3)$ 的系数在 $4/3$ 处消失，不能由这一取值向后跨过；原 $C(-2/3)$ 未在此求值。

写 $y=SH,\ f=SF$，另置
$$
 \mathcal D=z(1-z)\partial_z^2+(1-5z/3)\partial_z-1/12 .
$$
R1371.1 的 $C$ 行和 R1358.1 的 $D$ 行，在 $\beta_j$ 尺度下给出
$$
 (\theta+1/6)S(R-\lambda)P=-(\theta-N)\mathcal D(SP)
 \qquad(\deg_x P\le N).
$$
确实 $\mathcal D Y$ 的 $j$ 系数是 $(j+1)^2Y_{j+1}-(j+1/2)(j+1/6)Y_j$；$S(R-\lambda)P$ 的 $j$ 系数是它乘 $-(j-N)/(j+1/6)$。顶行仍保留 $\mathcal D g$ 的真实源。具体地
$$
 \mathcal Dg=-\frac29 b_N^G z^N,\qquad
 (\theta-N)\mathcal D y=-(\theta+1/6)f .                         \tag{1372.3}
$$
第一式的 $-2/9$ 来自 $-(N+1/2)(N+1/6)$；$(1/6)_{N+1}$ 不为零。把 $g$ 当成无源的完整 Gauss 解会丢失这个系数。

## 3. 第四端的真实有限 Jacobi 源

令 $B(z)=\sum_{i=0}^N(-N)_i(N+1)_i z^i/[(4/3)_i i!]$。此处 $(-N)_i$ 使 $B$ 真正终止。原 $f=SF$ 满足
$$
 (2\theta+1)(X-1/9)f=-\frac{\theta B}{12A_G},\qquad \deg f<N .  \tag{1372.4}
$$
由 R1370.6，
$$
 [z^j]f=\frac{(7/6)_j(1/6)_j}{8A_G\,j!(5/3)_j}
 \sum_{i=j+1}^N \frac{(5/6)_i(2/3)_i}{(4/3)_i(7/6)_i(2i+1)} .
$$
记尾内项为 $d_i^F$，并将 $j=N$ 的空尾取零。$(X-1/9)f$ 的第 $i$ 项是 $i(i+2/3)f_i-(i+1/6)(i-5/6)f_{i-1}$（这里 $f_j=[z^j]f$）。两个尾相减只剩 $-d_i^F$；消去归一后准确为 $-i(1/6)_i(5/6)_i/[12A_G(4/3)_i i!(2i+1)]$，$1\le i\le N$，第零项为零。$5/6=-N,\ 1/6=N+1$ 给出 (1372.4)，包括 $i=N$ 的末行。$X-1/9$ 从次数 $<N$ 单射到无常数项的次数 $\le N$，因为对每个 $z^j$ 的升次系数 $-(j+7/6)(j+1/6)$ 均为单位；$2i+1$ 在此处也可逆。故方程与次数唯一锁定原 $f$。

## 4. 严格消费首端为零的多项式伴随

用 $\mathbf E$ 取分部。$w'/w=-1/(3z)+1/[3(1-z)]$，故
$$
 \theta^*=-\theta-1/3-\frac1{3(1-z)},\qquad
 \mathcal D^* z^j=(j-1/3)^2z^{j-1}+(1/36-j^2)z^j .
$$
第二式也可由 $\mathcal D=J_\beta+(1-z)\partial_z/3-1/12$ 取得。只对无常数项多项式施该 $\mathcal D^*$，只对含 $1-z$ 的多项式施 $\theta^*$，因此实际各测试行没有相应端点极。

取 $P=\sum_{j=1}^k r_jz^j$，$r_1=9/4$ 且 $r_{j+1}/r_j=(j^2-1/36)/(j+2/3)^2$ 对 $1\le j<k$。这些比均可逆，最高 $j=k=1/6$ 的次数项消失；由显示的伴随式 $\mathcal D^*P=1$。由 (1372.3)
$$
 \mathbf E[g]=-\frac29 b_N^G\,\mathbf E[Pz^N] .
$$
在 $e=0$ 时，存在唯一 $Q=(1-z)R_1,\deg R_1\le N$ 使 $(\theta^*-N)Q=P$。确实对任意 $R$ 有
$$
 (\theta^*-N)((1-z)R)=-(1-z)\theta R+(1/6+z/2)R .
$$
其 $0,\ldots,N$ 行三角对角为 $1/6-j$，均为单位，像在次数 $\le k$ 中的余维恰一；必要条件 $\mathbf E[z^N P]=0$ 由 $(\theta-N)z^N=0$ 得。该测试非零，因为 $\mathbf E[z^N]$ 是单位，故它也是充分条件。由第零行和 $P(0)=0$ 得 $Q(0)=0$。

再取唯一的 $\deg Z\le N$ 使 $(X-1/9)Z=P-2Q/3$；右边无常数项、次数 $\le k$，上述的升次单位论证在 $j=N$ 仍成立。最后取 $W=(1-z)R_2,\deg R_2\le N$ 使 $(2\theta^*+1)W=Z$。此时
$$
 (2\theta^*+1)((1-z)R_2)=2[-(1-z)\theta R_2+(-1/6+5z/6)R_2].
$$
算子在次数 $\le N$ 的各行对角是 $-2(j+1/6)$，全为单位；$j=N$ 的升次系数 $2(N+5/6)$ 恰零。因此 $R_2$ 唯一，而 $W$ 的 $N+1$ 项仍须保留。

按 (1372.3)、(1372.4) 在同一有限系数泛函内依次分部，
$$
 \mathbf E[y]=\mathbf E[P\mathcal Dy]
 =-\mathbf E[(P-2Q/3)f]
 =-\mathbf E[Z(X-1/9)f]
 =\frac1{24A_G}\mathbf E[(Z-W)B] .
$$
第二步用 $(\theta^*+1/6)Q=P+(N+1/6)Q=P-2Q/3$；末步用 $(2\theta^*+1)W=Z$ 及其与 $\theta^*$ 的线性关系。每个乘积总次数至多 $2N+1$。以上唯一使用 $e=0$ 的伴随相容条件由实际截断的非零 $z^N$ 源检测。

## 5. 含原末边的单权

写 $K_j=\mathbf E[z^jB]$。对 $0\le j\le N+1$，插入原 $B$ 后得 $\mathbf E[z^j]$ 乘以终止平衡和 $\,{}_3F_2(-N,N+1,2/3+j;4/3,4/3+j;1)$。有限 Saalschütz 见 R1296 §1 的纸面证明；此和等于 $(1/3-N)_N(2/3-j)_N/[(4/3)_N(-1/3-N-j)_N]$。反序得
$$
 K_0=\left(\frac{(2/3)_N}{(4/3)_N}\right)^2,\qquad
 K_j=K_0\frac{(2/3)_j(1/3)_j}{(1/2)_j(7/6)_j}.
$$
原矩最大指标 $N+j\le 2N+1$；显示的各终式分母全为单位。令 $R_2=\sum_{j=0}^N v_j z^j$，则
$$
 \mathbf E[(Z-W)B]=\sum_{j=0}^N v_j\{-(2j+4/3)K_j+(2j+8/3)K_{j+1}\}
 =-\frac5{18}\sum_{j=0}^N v_j\frac{K_{j+1}}{j+1/3}.
$$
因为 $(j+4/3)(j+1/3)-(j+1/2)(j+7/6)=-5/36$。$j=N$ 时 $Z$ 的越界项虽消，$W$ 的该项仍产生 $K_{N+1}$，使终式涵盖整段。由 (1372.1) 有 $\mathcal L(H)=\mathbf E[y]$，故
$$
 \boxed{\quad e=0\quad\Longrightarrow\quad
 K_4=-\frac{5\kappa_H}{432A_G}
         \sum_{j=0}^N v_j\,\frac{K_{j+1}}{j+1/3}.\quad}           \tag{1372.5}
$$
各 $v_j$ 由上述全多项式方程唯一确定。尚未证明该有限配对非零。全文为纸面证明。

原首源、Hermite 参数移动和标量见 [R1232](R1232-original-finite-Cauchy-source-and-last-moment-reflection.md)、[R1296](R1296-original-Racah-half-step-derivative-and-forcing-at-the-marked-zero.md)、[R1356](R1356-original-Hermite-quadrature-banded-adjoint-and-forcing-unit.md)、[R1365](R1365-original-weighted-trace-and-Hermite-terminal-prefix.md)、[R1370](R1370-original-fixed-terminal-normalization-and-Darboux-double-tail.md) 和 [R1371](R1371-original-fixed-Newton-quotient-and-Jacobi-quadratic-pairing.md)。

## 独立核验

root 与 O2 已分别逐项纸核全文。root 亲读 R1356 的一般参数移动与非退化旗、R1365.7 的原尺度；重新核清 Cauchy 除法的真 N+1 尾、两个不同的 Gauss 截断、伴随余维唯一相容、全部多项式端点及最高 W 项，有限 Saalschütz 的最大混合指标为 2N+1。未将相邻非零矩或单个末系数替代原 K₄。无本地或远端数学程序。
