# R1356　原第二读数的 Hermite 求积、有限带伴随及第一端为零后的指定单位

2026-11-29。**已证明。** $p=6N+5>37,\ k=N+1,\ M=2N+1$。沿用 R1296 与 R1352 的原 $G,H,F$ 和 Newton 行：
$$
 P_i^u(s)=(u+s)_i(u-s)_i,\quad x=s^2,\quad
 M_i(s)=\frac{P_i^a(s)}{(7/6)_i i!(2i+1)},\quad a=5/6,\qquad
 G=\sum_{i=0}^Ng_iM_i,\quad H=\sum_{i=0}^NH_iM_i .
$$
$g_i=(5/6)_i/(4/3)_i$，$H_i$ 为 R1294 的真实非齐次输入。原 $R$ 由四个 Wilson 参数 $(a,1/3,2/3,1/2)$ 所给；一般四元组 $(a,b,c,d)$ 在这里的算子是
$$
 R_{a,b,c,d}P=B(s)(P(s+1)-P(s))+B(-s)(P(s-1)-P(s)),\qquad
 B(s)=\frac{(s+a)(s+b)(s+c)(s+d)}{2s(2s+1)} .
$$
作用在偶多项式上，$0,\pm1/2$ 处均按整多项式消极后的值读取。$RG=\lambda_NG$，$\lambda_n=n(n+4/3)$，$(R-\lambda_N)H=F=-D_cG/(12A_G)$，$D_cP=(P(s+1/2)-P(s-1/2))/(2s)$，$A_G=G(1/3)\ne0$。

以下 $b=-1/6=-k,\ c=d=1/3,\ S=a+b+c+d=4/3$，$R^\dagger=R_{a,b,c,d}$。得到一个规范化泛函 $\mathcal L$，其 $\mathcal L(M_i)$ 正是 R1352 最后一节针对同一 $g_i,H_i$ 的第二组权 $W_i^\dagger$。写
$$
 J=(x-1/9)(x-1/36),\qquad L=J(R-\lambda_N).
$$
若真实原端 $e=0$，则
$$
 \boxed{\quad \mathcal L(G)=0,\qquad
 \mathcal L(xG)=\frac1{54}\sum_{i=0}^N\frac{W_i^\dagger g_i}{i+4/3}\ne0,\qquad
 \mathcal L(JF)=-\frac{\mathcal L(xG)}{9A_G}\ne0.\quad}            \tag{1356.1}
$$
$F$ 是同一第四端方程的原强迫。R1352 把 $e=0$ 时的原 $K_4$ 锁为 $\mathcal L(H)$ 的单位倍；(1356.1) 没有把该读数和 $\mathcal L(JF)$ 等同。

## 1. 在两个整数点和 N 个双点上的真实求积

在 $\mathbf F_p(\varepsilon)$ 取 $b_\varepsilon=b+\varepsilon,\ a_\varepsilon=a-\varepsilon$，保持 $a_\varepsilon+b_\varepsilon=-M$ 在此域成立。令 $s_j=b_\varepsilon+j$，$0\le j\le M$，权与总质量为
$$
 m_j(\varepsilon)=\frac{b_\varepsilon+j}{b_\varepsilon}
 \frac{(2b_\varepsilon)_j(-M)_j(b_\varepsilon+c)_j(b_\varepsilon+d)_j}
 {j!(2\varepsilon)_j(1+b_\varepsilon-c)_j(1+b_\varepsilon-d)_j},\qquad
 Z_\varepsilon=\frac{(1+2b_\varepsilon)_M(1-c-d)_M}
 {(1+b_\varepsilon-c)_M(1+b_\varepsilon-d)_M}.
$$
$\mathcal L_\varepsilon(P)=\sum m_j(\varepsilon)P(s_j^2)/Z_\varepsilon$；对偶多项式 $P(s)$ 采用同一记号。有限 Dougall 恒等式给 $\sum m_j=Z_\varepsilon$，且
$$
 \mathcal L_\varepsilon(P_i^{a_\varepsilon})
 =\frac{(a_\varepsilon+b_\varepsilon)_i(a_\varepsilon+c)_i(a_\varepsilon+d)_i}{(S)_i}.
                                                                    \tag{1356.2}
$$
确实乘 $P_i^{a_\varepsilon}(s_j)$ 把权的长 $M$ 变为 $M-i$（因 $a_\varepsilon+b_\varepsilon=-M$），外带 $(a_\varepsilon+b_\varepsilon)_i(a_\varepsilon-b_\varepsilon)_i$；用两次总质量相除即得。相同公式对中心 $c$ 也成立：乘 $P_i^c$ 后外带 $(c+b_\varepsilon)_i(c-b_\varepsilon)_i$ 并将权参数 $c$ 换成 $c+i$，取总质量之比。故在原点取极限得到
$$
 \mathcal L(M_i)=W_i^\dagger=\frac{(2/3)_i(7/6)_i}{(4/3)_i i!(2i+1)}
 \quad (0\le i\le N).
$$
这里及下文的有限参数移动先对一般参数清分母；在实际使用的最终式中，$0\le i\le M$ 的 $(S)_i$ 及 $Z_0=(2/3)_M(1/3)_M/(1/2)_M^2$ 均为单位。

为自足，所用求和为
$$
 \sum_{j=0}^n\frac{A+2j}{A}
 \frac{(A)_j(B)_j(C)_j(-n)_j}{j!(1+A-B)_j(1+A-C)_j(1+A+n)_j}
 =\frac{(1+A)_n(1+A-B-C)_n}{(1+A-B)_n(1+A-C)_n}.
$$
可在一般参数上对 $n$ 归纳。乘 $(1+A-B)_n$ 后两端都是 $B$ 的次数至多 $n$ 的多项式。取 $B=-r,\ 0\le r<n$ 时交换两个终止上参数，以较短 $r$ 的公式计算，显示的两右端因 $(u)_{n+r}=(u)_n(u+n)_r$ 一致。另取 $B=1+A-C$，$n\ge1$ 时右端零，左端剩下以 $1+2j/A$ 加权的 Gauss 终止和。对不带 $j$ 和带 $j$ 项各用一次有限 Vandermonde，共同分母 $(1+A+n)_n$，分子分别为 $(1+n)_n,-2n(1+n)_{n-1}$，其和为零。$n=0$ 直接成立。

(1356.2) 使 $\mathcal L_\varepsilon$ 在次数至多 $M$ 的所有多项式上正则。实际支撑须取合流极限，不能将单项直接代入 $\varepsilon=0$。$m_0=1$。对于 $1\le j\le M,\ j\ne k$，在零的留数是
$$
 r_j=\frac{b+j}{2b}
 \frac{(2b)_j(-M)_j(b+c)_j^2}{j!(j-1)!(1+b-c)_j^2}\ne0 ;
$$
在 $j=k$ 两个一阶因子相消，有限非零值由此式将 $(b+j)$ 换成 $1$ 得。除 $(2\varepsilon)_j$ 外各独立分母在该段为单位。若 $1\le i\le N$，$j=k+i,k-i$ 两节点在 $x$ 上都遇于 $i^2$；其权留数严格互负。这由对每个碰撞点插值取值的多项式用上段正则性立即得到，所需次数不超过 $N+1\le M$。因 paired 节点为 $s=\pm i+\varepsilon$，其对 $P(x)$ 的一阶项给 $4i\,r_{k+i}P'(i^2)/Z_0$，非零。有限值项则精确为 $P(i^2)$ 乘 $(\operatorname{CT}m_{k+i}+\operatorname{CT}m_{k-i})/Z_0$；归一分母的一阶项因留数和零无贡献。两个单点 $k^2,0$ 的权分别是 $1/Z_0,m_k(0)/Z_0$，均非零。这一消极说明 $\mathcal L$ 对任意多项式也有极限，且穿过商
$$
 \mathscr H=\mathbf F_p[x]/\big[(x-k^2)x\prod_{i=1}^N(x-i^2)^2\big].
$$
乘积配对 $\langle P,Q\rangle=\mathcal L(PQ)$ 在 $\mathscr H$ 完美：两个单点的权可逆，每个双点的局部基 $1,x-i^2$ 取行列式为其导数权平方的负号。

## 2. 两个真实整数端以及带宽二的伴随

对一般 $\varepsilon$，$R^\dagger_\varepsilon=R_{a_\varepsilon,b_\varepsilon,c,d}$ 对上述有限权对称。由相邻权比逐因子有 $m_j B(s_j)=m_{j+1}B(-s_{j+1})$，左右外项分别被 $B(-s_0)=0,\ B(s_M)=0$ 杀掉。极限 $R^\dagger$ 保持 $\mathscr H$ 上的实际等价类：可在一般参数先以 $\prod_{j=0}^M(x-s_j^2)$ 的任意多项式倍测试，这些输入的像仍在全部节点为零，取整系数多项式的除法余数再特化即得。$R^\dagger$ 的次数对角是 $\lambda^\dagger_i=i(i+1/3)$，来自两项在无穷远的首系数。$0\le i<j\le M$ 时 $i+j\le 2M-1<4k-1$，而 $-1/3$ 的正代表为 $4k-1$。故谱简单，特征向量可逐次选成各次数的首一多项式。对称性及全商完美性使每一条特征线的范数都是单位，特别次数 $\le N$ 的真旗也非退化。

暂将原算子变形为 $R_{\rm old,\varepsilon}=R_{a_\varepsilon,c,2/3,1/2}$，取 $J_\varepsilon=(x-b_\varepsilon^2)(x-c^2)$。在一般权上 $J_\varepsilon(R_{\rm old,\varepsilon}-\lambda_N)$ 的左外项由 $J_\varepsilon(s_0^2)=0$ 消去，右外项由 $s_M=-a_\varepsilon$ 消去。故可在有限点上真取伴随。其前移系数是
$$
 B^\dagger_\varepsilon(s)\,
 \frac{B_{\rm old,\varepsilon}(-s-1)}{B^\dagger_\varepsilon(-s-1)}
 J_\varepsilon((s+1)^2),
$$
后移系数由 $s\mapsto-s$ 得，对角乘法不变。比中的额外分母由所列 $J_\varepsilon$ 整除。特化与上一段同样保商；在 $s=k$ 处的单点外移由 $J$ 杀，在 $s=N$ 的双点外移导数由 $B_{\rm old}(N)=0$ 杀。零点 $s=0$ 用已经取消对称极的多项式作用。

现置 $K(x)=x^2/2-8x/27$。准确地有
$$
                  L^\sharp-L=[R^\dagger,K].                       \tag{1356.3}
$$
确实除去 $B^\dagger(s)$ 后，前移系数的差为
$$
 (s+1/3)(s+1/2)(s+4/3)(s+5/6)
 -(s-1/3)(s+1/6)(s+2/3)(s+1/2)
   = K((s+1)^2)-K(s^2).
$$
两侧后移由反射，零阶对角差为零。这给出 $L,L^\sharp$ 均升次数至多二；在 $R^\dagger$ 的正交首一基中因此两边各带宽至多二。在 $x^i$ 上 $L^\sharp$ 的 $x^{i+2}$ 系数是
$$
 \lambda_i-\lambda_N+\tfrac12(\lambda_{i+2}^\dagger-\lambda_i^\dagger)
                   =(i+3/2)(i+11/6).                              \tag{1356.4}
$$
$0\le i\le N-2$ 均非零；第二个因子的首零在 $N-1$，没有越过。由 (1356.2) 和 R1352 的齐次 Sears 行，$e=0$ 等价于 $\mathcal L(G)=0$。若 $\mathcal L(xG)$ 亦零，则 $LG=0$ 给 $\mathcal L(G L^\sharp x^i)=0$，从 $i=0$ 逐级由 (1356.4) 强迫所有 $\mathcal L(x^jG)=0,\ 0\le j\le N$。该次数旗已证非退化，使 $G=0$，与 $G(-a)=1$ 矛盾。这支付 (1356.1) 的真实邻矩非零性。由 (1356.2)，
$$
 \frac{\mathcal L(xP_i^a)}{\mathcal L(P_i^a)}
 =(i+a)^2-\frac{(i+a+b)(i+a+c)(i+a+d)}{i+S}
 =\frac1{54(i+4/3)} \quad(0\le i\le N).
$$
最后等式中的二次与一次项完全抵消。这给出 (1356.1) 指明的实际 Cauchy 槽。

## 3. 半步强迫的准确伴随

这里 $D_c$ 保留 R1296 的半步差分，在原多项式上使用，不假设它保持任意代表的 Hermite 理想。直接以两个移位的乘积相减得
$$
 D_c P_i^a=-iP_{i-1}^{a+1/2}\ (i\ge1),\qquad
 J D_c P_i^a=-i(b^2-x)P_i^c,
$$
因 $a+1/2=c+1$；$i=0$ 的像为零。由 §1 的参数移动，
$$
 \frac{\mathcal L(P_i^c)}{\mathcal L(P_i^a)}=\frac1{6i+1},\qquad
 \frac{\mathcal L((b^2-x)P_i^c)}{\mathcal L(P_i^c)}
            =\frac{(a+b)(b+d)(i+b+c)}{i+S}.
$$
第二式亦由 $xP_i^c=(i+c)^2P_i^c-P_{i+1}^c$ 和首矩相除。于原次数内得
$$
 \mathcal L(J D_c P)=\mathcal L((4x/3-1/54)P).
$$
结合 $F=-D_cG/(12A_G)$ 及 $\mathcal L(G)=0$，给 (1356.1) 最后一式。

完整测试行也只需相邻两个真实基。令 $T_j=(5/3)_j(7/6)_j,\ d_j=(1/6)_j(2/3)_j$，则在 $0\le i,j\le N$ 的全部试验上
$$
 \mathcal L(P_j^a\, J D_c P_i^a)=
 \frac{T_j}{54}\,\mathcal L\!\left(P_i^a
 \left[\frac{6j+7}{d_j}P_j^c-\frac{6j+8}{d_{j+1}}P_{j+1}^c\right]\right).
                                                                    \tag{1356.5}
$$
确实 $\mathcal L(P_i^a P_j^c)/\mathcal L(P_i^a)=d_j(i+a+c)_j/(i+S)_j$，来自把 $a$ 移成 $a+i$ 后读 $c$ 行。对 $\mathcal L((b^2-x)P_i^cP_j^a)$ 同理先将 $b$ 移一、$c$ 移 $i$，得左边除以 $\mathcal L(P_i^a)$ 是 $-T_j i(i+a+c)_j/[54(i+S)_{j+1}]$。用 $i=-(6j+7)(i+S+j)+(6j+8)(i+a+c+j)$ 即成。(1356.5) 的最大混合矩次数为 $2N+1=M$；所需 $(i+S)_{j+1}$ 等分母在此范围均可逆。它给出同一物理半步扰动在此次数旗上的一阶带宽测试，不外推为其他谱或另一个 Hecke 算子。本文没有把原 $\mathcal L(H)$ 未定常槽替换为已证单位。全文为纸面证明。

## 原来源与独立核验

原输入及强迫规范见 [R1296](R1296-original-Racah-half-step-derivative-and-forcing-at-the-marked-zero.md) §§1–3，第二求积权和原 K₄ 的同 H_j 身份见 [R1352](R1352-original-full-reciprocal-Cauchy-product-and-derivative-endpoint.md) 最后一节。root 亲读 R1296 全文并逐项重核本篇：有限 Dougall 的多项式归纳、合流留数与两个单点、全商特化及其正交旗、真实两外端、四次前移差和全部次数阈值均通过。特别邻矩的证明使用完整商的简单谱及已证低次数旗，未把有限域上的对称性当正定性。

半步伴随另从三个中心的有限矩计算独核：插入 P₁^b 先将 b 移一，再将 c 移 i、a 移 j，归一常数恰 1/54；所用最大总次数 2N+1=M，未越过定义范围。O2 对同一全文独立纸核也通过。本文只证明 (1356.1) 的指定邻矩与强迫矩单位；原 ℒ(H) 的非零及总体目标仍 OPEN。
