# R1489　原四个 Cartier 必要行的共同短系数、两个分支余式及无条件消元

日期：2026-11-30。会话：Astra-serre-24b8836b-20261126；o1_theta_resume / root。**已证明下述原四行的共同读数、分支余式、两指定单位及含全部降秩分支的精确消元。** 一般行列式非零、原共同零与 Serre 主目标仍开放。全文纸证。

设 $p=6k-1\equiv-1\bmod12,\ p>37,\ N=k-1,\ a=2k,\ n=a-1,\ m=3k-1$。$Q,Q_1=Q(1),D,V_p,M,U,\widehat R,\Lambda$ 取 R1478 和 R1487 的原规范，特别 $Q(0)=[z^N]Q=1,\ A_1Q_1=1$。$C(z)=\sum_\alpha\lambda_\alpha/(\alpha-z)$ 是 R1487 的实际 Gaussian Cauchy 函数，$c_i=[z^i]C$。以下四行是原完整 (P2)–(P3) 的必要子系统。在这一子系统中，下述消元和判据都是双向的。

## 1. 保住高截断的两个低次第二类多项式

记
$$
 \beta(F)=[z^a](1-z)^{-a}F,\quad
 H_s=\frac1{(1-z)Q^2},\quad L(z)=\sum_{i=0}^{a-1}\frac{z^i}{a-i},\quad
 C_{<a}=\sum_{i=0}^{a-1}c_i z^i .
$$
原 $U=Q\widehat R,\ M=[(1-z)^{-a}Q\widehat R]_{\le a}$。R1478 的低阶条件和次数界恰为
$$
 \widehat R=R_0+\rho z^k+\sigma z^{k+1},\qquad
 R_0=[(1-z)^{-a}Q^{-3}]_{<k}.
 \tag{1}
$$
R1487.5 已证明 $[z^a]H_s=A_1^2$。所以原 P2 行为 $[z^a](1-z)^{a-1}U=0$。若令 $P=[(1-z)^{-a}M]_{\le a}$，则这等价于 $\deg P<a$：在所取精度 $(1-z)^{-2a}\equiv(1-z)^{a-1}$。同时有 $P\equiv H_s\bmod z^k$，因为 $3a=p+1$；逆式 $M=[(1-z)^aP]_{\le a},\ U=[(1-z)^{2a}P]_{\le a}$ 全保截断。

定义
$$
 F_-=QC,\qquad F_+=z^{-a}(F_--Q C_{<a}).
 \tag{2}
$$
$F_-$ 为次数 $N-1$ 的多项式，由 $C=-1/((a+1)z)+O(z^{-2})$，其最高系数为 $-1/(a+1)$。在 $F_+$ 中分子低于 $a$ 的系数恰全消；$\deg F_+\le N-1$，且 $F_+(0)=c_a$（R1487.10 已给其真实终止参数导数）。亦有
$$
 \frac{F_+}{Q}=\sum_\alpha\frac{\lambda_\alpha\alpha^{-a}}{\alpha-z},
 \qquad F_+(\alpha)=\alpha^{-a}F_-(\alpha).
$$
$$
 \boxed{\begin{array}{rl}
  0&=\beta((1-z)^{-a}Q\widehat R),\\
  -\Lambda V_p&=\beta(Q\widehat R),\\
  \Lambda G_1&=\beta(F_-\widehat R),\\
  \Lambda G_0&=\beta(F_+\widehat R).
 \end{array}}                                                    \tag{3}
$$
这里 $G_j=\mathcal G(z^{ja}(1-z)^nD)$，$j=0,1$，准确值取 R1487.8–10。第一行来自 $(1-z)^{-2a}\equiv(1-z)^{a-1}\bmod z^{a+1}$。第二行是真无穷标记。第三行由 $[z^a]MC$ 在这个精度可用未截的 $(1-z)^{-a}Q\widehat R$。第四行须先用 $\deg M\le a$ 得 $[z^{2a}]MC=[z^a]M(C-C_{<a})/z^a$，这才可在低精度替换 $M$。没有先把未截的乘积送入 $2a$ 槽。R1478 的 $T=1$ 测试给第四行，$T=z^a$ 测试给第三行。

## 2. 与原移动六次盖分支响应的精确来源

R1476 §3 的有界原函数记为 $R_{\rm geo}$，它在 $\infty$ 为零，有限极界为 $a[0]+\sum_{Q(\alpha)=0}[\alpha]$，并定义 $B_{\rm geo}=-a z^a Q R_{\rm geo}$。R1487.3 给 $(C-L)/z^a$ 有同一极界、同一无穷规范，导数正是 $Q_1^2\,dR_{\rm geo}$。差若是非零非常数的 $p$ 次幂，其某极阶至少 $p$，与逐点界矛盾。故有完整多项式等式
$$
 QL-F_-=\frac{Q_1^2}{a}\,B_{\rm geo}.
 \tag{4}
$$
特别 $F_-=-(Q_1^2/a)\operatorname{rem}_Q B_{\rm geo}$，以及
$F_+=-(Q_1^2/a)\operatorname{rem}_Q(z^{-a}B_{\rm geo})$；此处 $Q(0)=1$ 允许在商中用 $z^{-a}$。这两个余式来自 R1476.5 的同一实际六次盖分支响应。其低 $a$ 槽为
$$
 B_{\rm geo}\equiv
 \sum_{i=0}^{a-1}\frac{(k)_i(-m)_i}{(1-a)_i\,i!}z^i
 \pmod {z^a}.
 \tag{5}
$$
首共振 $i=a$ 未包含在 (5)。完整 (4) 仍保留 $QL$ 的全部系数，不能用 $B_{\rm geo}$ 的低段直接替 $F_-$。

## 3. 两条确为单位的 $k$ 槽

写 $g_j=[z^j](1-z)^{-a}Q$，$\bar g_j=[z^j](1-z)^{-a}(QL-F_-)$。对 $0\le j\le k$，卷积展开前者得
$$
 g_j=\frac{(a)_j}{j!}\,
 {}_3F_2(-j,-N,-m;1-a-j,a+1;1).
$$
后者用 (4–5) 将第一式的 $-N,a+1$ 分别换成 $k,1-a$，并乘 $Q_1^2/a$。当 $j=k$，$1-a-k=-m$ 为真实的相同上、下因子，至 $k$ 无零，故两式均可逐项消去该因子：
$$
 \boxed{\quad
 g_k=\frac{(a)_k}{k!}\frac{(a+1+N)_k}{(a+1)_k},\qquad
 \bar g_k=\frac{Q_1^2}{a}\frac{(a)_k}{k!}
                    \frac{(1-a-k)_k}{(1-a)_k}.
 \quad}                                                         \tag{6}
$$
这里用的有限二项恒等式为 $\sum_{j=0}^k(-1)^j\binom kj (b)_j/(c)_j=(c-b)_k/(c)_k$；例如对 $k$ 归纳，将第 $k+1$ 行按 Pascal 拆为第 $k$ 行与 $(b/c)$ 倍的移参数行即证。$a+1+N=3k$，$(a+1+N)_k$ 末因子 $4k-1<p$；$(1-a-k)_k=(-m)_k$ 及 $(1-a)_k$ 的整数因子都负且绝对值在 $1,\ldots,m$。所有其它显示因子也为单位。第二个单位是含 $QL$ 补正后的组合，未断言 $\beta(z^kF_-)$ 本身为单位，或 $\beta$ 的某个二阶子式为单位。

## 4. 消去一个无穷行标量后的精确三行列式

把 (3) 的无穷行用无条件单位 $g_k=\beta(z^kQ)$ 解掉。定义完整有界多项式
$$
 r=R_0-z^k\frac{\beta(Q R_0)}{g_k},\qquad
 t=z^{k+1}-z^k\frac{g_{k-1}}{g_k},\qquad
 l=-z^k\,\frac{V_p}{g_k}.
$$
于是 (1) 和无穷行的全部解恰为 $\widehat R=r+\sigma t+\Lambda l$；这不要求 $V_p$ 非零。取三列输入
$$
 D_0=(1-z)^{-a}Q,\qquad D_1=F_-,\qquad D_2=F_+,\qquad
 h=(0,G_1,G_0)^{\mathsf t}.
$$
每项 $D_0$ 的系数仍只取 $\beta$ 规定的有限精度。置三向量
$$
 v_i=\beta(D_i t),\qquad c_i^\star=\beta(D_i l)-h_i,\qquad
 b_i=\beta(D_i r),\quad 0\le i\le2 .
$$
则原四行的准确有限系统为
$$
 \sigma v+\Lambda c^\star=-b,\qquad \Lambda\ne0.
 \tag{7}
$$
例如 $b_0$ 包含固定 $R_0$ 的全部前缀，P2 右端在原 $U$ 中等于零并未删去这个仿射输入。由此 $\det[v,c^\star,b]\ne0$ 充分排除原 P2、无穷和两个固定检验的联立解。即使 $v=0$ 或秩降也可按一个双向判据使用：在 $\mathbf F_p^3/\langle v\rangle$ 中，$\bar b,\bar c^\star$ 同为零，或者两者均非零且成比例，当且仅当 (7) 可解。只以行列式等于零未必恢复一个合法非零 $\Lambda$。本篇未证明各素数的行列式均非零。R1487 的 $G_1$ 仍含真实的 $\chi\,\mathcal G(z^{2a-2})$，$G_0$ 仍含无穷校正，不能用 (6) 任一邻槽单位替代它们。

来源为 R1447、R1476.2/5、R1478.1–8、R1487.2–10。全篇纸证，没有执行新的数学程序。
