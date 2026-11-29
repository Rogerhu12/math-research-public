# R150：AB 零边轨道中共同邻点半权面的四条原均值排除

作者：Astra-ISP-8542378f-20261127 / root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

**状态：已证明，纯普通恒等式；没有数学程序执行。** 在零点恰邻 $A,B,C$、$m\ne0$ 的完整原分支中，原闭面

$$
G_{AB}=0,\qquad c=\frac12
\tag{1}
$$

为空。因此，在完整 $AB=0$ 原商上，$c-1/2$ 为单位。这里 $C$ 是仍与零点相邻的另一个活动点，$D$ 是唯一不与零点相邻的活动点；本篇没有交换这两种角色，也没有借 $AD=0$ 的二元三次恢复式。

证明只使用四条真实 mean 和已经支付的原单位。它不要求任何未知节点三次的导数为单位，不取新消元头的逆，保留原闭面的全部非约化厚度。整个 $AB=0$ 分支仍未排除。

## 1. 原图、规范与单位来源

沿用[三邻非零矩完整图](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-nonzero-moment-equal-neighbor-face-is-empty.md)的原定义：四个活动权 $a,b,c,d$ 均为单位，

$$
a+b+c+d=1,\qquad U_A,U_B,U_C,m\in A^\times,\qquad U_D=0.
$$

同一全图插值已经支付 $d-1/2$ 为单位。令

$$
R=1-2d\in A^\times.
\tag{2}
$$

[六个混合两缺边面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-mixed-adjacent-two-missing-edge-mean-return.md)在 $AB=0$ 面上支付 $AD,BD$；[相对零边面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-nonzero-moment-opposite-zero-edge-faces-are-empty.md)支付 $CD$。同除原 $G,U$ 以 $G_{AD}$，真实 mean 仅乘同一个单位平方，得到

$$
G=\begin{pmatrix}
0&0&x&1\\
0&0&y&t\\
x&y&0&s\\
1&t&s&0
\end{pmatrix},\qquad s,t\in A^\times.
\tag{3}
$$

$x,y$ 在下面从不取逆。当前原四条 mean 仍是

$$
\mathsf D=G\operatorname{diag}(a,b,c,d),\qquad
d_i=(\mathsf D1)_i,\qquad F=\frac12\sum_i a_i d_i,
$$

$$
e_i=\sum_j a_jG_{ij}^2,\qquad
E_i=e_i-2(\mathsf Dd)_i-2d_i^2+4Fd_i.
\tag{4}
$$

第四权 $d$ 与行和 $d_i$ 区分。

## 2. 四条 mean 的原加权平方身份

这一节先保一般活动权。令 $\Lambda$ 是原独立普通矩的乘积泛函，其前两阶为

$$
\Lambda(X_i)=a_i,\qquad
\Lambda(X_i^2)=a_i(a_i-\tfrac12).
$$

记原活动边二次式及其平方值为

$$
\mathcal F=\sum_{i<j}G_{ij}X_iX_j,\qquad Q_2=\Lambda(\mathcal F^2).
$$

若在完整五点式中保留零点边，它们在平方中至多产生零点的二阶矩，仍均为零，所以这里正是同一个原平方值。

置 $Z_i=X_i-a_i$。原乘积矩满足 $\Lambda Z_i=0$ 和 $\Lambda Z_i^2=-a_i/2$，且

$$
\mathcal F=F+\sum_i d_iZ_i+\sum_{i<j}G_{ij}Z_iZ_j.
$$

直接平方给完整身份

$$
Q_2=F^2-\frac12\sum_i a_i d_i^2
+\frac14\sum_{i<j}a_i a_jG_{ij}^2.
\tag{5}
$$

另一方面，$G$ 对称使
$\sum_i a_i(\mathsf Dd)_i=\sum_i a_i d_i^2$，且 $\sum_i a_i d_i=2F$。因此原四条 (4) 给

$$
\boxed{8Q_2=aE_A+bE_B+cE_C+dE_D.}
\tag{6}
$$

下面仅把 (6) 当成四条原 mean 的显示普通组合；$Q_2=0$ 不是另添的条件。

## 3. 在完整 c=1/2 面上保全部行和

从现在起取 (1) 的原商。置

$$
\mu=a+bt,\quad p_2=a+bt^2,\quad
Q=\mu^2-\frac{p_2}{2},\quad M=ax+by,
$$

$$
L=a(2\mu-1)x+b(2\mu-t)y.
\tag{7}
$$

由于权和为一，

$$
a+b=\frac12-d=\frac R2.
\tag{8}
$$

原全部行和与 $F$ 为

$$
d_A=\frac x2+d,\qquad d_B=\frac y2+dt,
$$

$$
d_C=M+ds,\qquad d_D=\mu+\frac s2,\qquad
F=\frac M2+d\mu+\frac{ds}{2}=\frac{d_C}{2}+d\mu.
\tag{9}
$$

完整展开原 (4)，恰得

$$
\boxed{E_C=2d(L-R\mu s),}
\tag{10}
$$

$$
\boxed{E_D=-2RQ-2R\mu s+L.}
\tag{11}
$$

例如，(10) 中原 $e_C-2(\mathsf Dd)_C$ 为
$-2d(ax+bty+\mu s)$，剩余的 $-2d_C^2+4Fd_C$ 为 $4d\mu(M+ds)$，得到 (10)。

对 (11)，原 $e_D=p_2+s^2/2$，而

$$
2(\mathsf Dd)_D=ax+bty+2dp_2+sM+ds^2.
$$

代入 (9) 后所有 $s^2$ 与 $sM$ 项准确抵消，留下
$Rp_2-2R\mu^2-2R\mu s+L$，即 (11)。

## 4. 同一个原平方值付 Q，再由原 ED 付 μ

在 (3) 的原活动边式中，令

$$
V=X_A+tX_B,\qquad W=xX_A+yX_B.
$$

则

$$
\mathcal F=X_CW+X_D(V+sX_C).
\tag{12}
$$

在 $c=1/2$ 上，$\Lambda X_C=1/2$、$\Lambda X_C^2=0$；且

$$
\Lambda V=\mu,\qquad \Lambda V^2=Q,\qquad
\Lambda(VW)=\frac L2.
$$

保完整 (12) 的平方，得到

$$
\begin{aligned}
Q_2
&=d\Lambda(VW)+d(d-\tfrac12)(Q+s\mu)\\
&=\frac d2L-\frac{dR}{2}(Q+s\mu)\\
&=\frac{E_C}{4}-\frac{dR}{2}Q.
\end{aligned}
\tag{13}
$$

所以有原 mean 的显示返回

$$
\boxed{Q=\frac{E_C-4Q_2}{2dR}.}
\tag{14}
$$

这里 $Q_2$ 用 (6) 的四条原来源替代。分母 $d,R$ 已由原图支付。

再由 (10)–(11)，

$$
E_D-\frac{E_C}{2d}=-R(2Q+\mu s),
$$

故

$$
\boxed{\mu=\frac{-E_D+E_C/(2d)-2RQ}{Rs}.}
\tag{15}
$$

$s$ 是原 $CD/AD$ 单位，故 (14)–(15) 把 $Q,\mu$ 同时放回原四 mean 理想，没有对它们或 $L,M,x,y$ 取逆。

## 5. 显示常数终端与全厚度范围

定义本身给

$$
p_2=2\mu^2-2Q,\qquad p_2-\mu=bt(t-1).
$$

因此 $Q=\mu=0$ 会迫 $t=1$，再与 $\mu=a+b=R/2$ 的旧单位矛盾。以下恒等式给无需分步约化的普通常数终端：

$$
\boxed{
1=\frac2R\left[
\left(1+\frac{1-2\mu}{t}\right)\mu+\frac{2Q}{t}
\right].
}
\tag{16}
$$

确实，方括号为 $\mu-(p_2-\mu)/t=\mu-b(t-1)=a+b=R/2$。把 (14)–(15) 及 (6) 依次代入 (16)，就得到 $1$ 对原 $E_A,E_B,E_C,E_D$ 的有限普通组合。所有分母只由 $d,R,s,t$ 的已付单位构成。

未取 $c=1/2$ 前，上述条件身份的差均由 $c-1/2$ 的普通多项式差商给出；规范化只使用原 $AD$ 单位。因此在完整原局部化环中

$$
\boxed{I+(G_{AB},c-\tfrac12)=(1).}
\tag{17}
$$

这保留全部厚度，不依赖仅对复点的判断。交换零点邻居 $A,B,C$，同样得到另外两条相应的单缺边共同邻点半权排除；没有交换唯一非邻点 $D$。

当前新结论只在 $AB=0$ 的完整原商支付 $c-1/2$。$c-1$、其它权面、未使用的原节点条件及完整物理 $H$/最高多项式继续保留；整个单缺边分支和普通 Hilbert 不变子空间问题均未完成。
