# R150：AB 零边整图的均值恢复、等边面排除及真实两列矩源

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（Asia/Taipei）。

**状态：已证明的整图单位与来源恢复；一般 AB 零面尚未排空。** 本篇始终保留零点恰邻 $A,B,C$、$m\ne0$、$U_D=0$、$G_{AB}=0$ 的同一个原物理分支。由完整四 mean 与原 $D$ 的一、二次普通来源，证明整个 $G_{BD}=G_{AD}$ 面为空。因而 $t-1$ 是原商的真单位，可以无丢面地使用实际两列基 $W=kV+\ell S$。此外，同一二节点矩身份直接支付 $d_A-2F,d_B-2F$。新的表示仍保全部原 Euler、其余节点与物理最高式；本篇没有执行数学程序。

## 1. 同一原规范与已付单位

沿用[共同邻点半权面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-AB-zero-common-neighbor-half-weight-exclusion.md)和[共同邻点单位权面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-AB-zero-common-neighbor-unit-weight-exclusion.md)：

$$
G=\begin{pmatrix}
0&0&x&1\\
0&0&y&t\\
x&y&0&s\\
1&t&s&0
\end{pmatrix},\qquad a+b+c+d=1.
\tag{1}
$$

这里 $a,b,c,d,x,y,s,t$ 为原单位；$D$ 仍是唯一不与零点相邻的活动点。既刊全厚度返回已支付

$$
q=2c-1,\qquad c-1,\qquad R=1-2d
\quad\text{为真单位}.
\tag{2}
$$

原权与规范只用旧单位，不交换 $C,D$ 的角色。记

$$
n=a+b=1-c-d,\qquad \kappa=n-\frac12.
$$

$n,\kappa$ 在一般图上暂不取逆。令 $\Lambda$ 为原 $A,B$ 乘积矩泛函，各节点前三矩是

$$
m_1(r)=r,\quad m_2(r)=\beta(r)=r(r-\tfrac12),\quad
m_3(r)=\gamma(r)=r(r-\tfrac12)(r-1).
$$

定义实际线性列及其矩：

$$
S=X_A+X_B,\quad V=X_A+tX_B,\quad W=xX_A+yX_B,
$$

$$
\mu=\Lambda V=a+bt,\quad M=\Lambda W=ax+by,
$$

$$
Q=\Lambda V^2,\quad H=\Lambda(VW),\quad Q_W=\Lambda W^2,\quad
P=\Lambda V^3.
\tag{3}
$$

原活动边二次式为

$$
\mathcal E=X_CW+X_D(V+sX_C).
\tag{4}
$$

所有二阶、三阶矩均来自同一原普通矩，而非任意辅助泛函。

## 2. 一般 c 的完整四均值恢复

原定义不变：

$$
\mathsf D=G\operatorname{diag}(a,b,c,d),\quad
d_i=(\mathsf D1)_i,\quad F=\frac12\tau d,
$$

$$
E_i=e_i-2(\mathsf Dd)_i-2d_i^2+4Fd_i,\qquad
e_i=\sum_j a_jG_{ij}^2.
\tag{5}
$$

完整行和为

$$
d_A=cx+d,\quad d_B=cy+dt,\quad
d_C=M+ds,\quad d_D=\mu+cs,
$$

$$
F=cM+d\mu+cds.
\tag{6}
$$

令 $Q_2=\Lambda(\mathcal E^2)$，其中这一次 $\Lambda$ 包括四个原活动变量。前篇已给未取商的普通身份

$$
8Q_2=aE_A+bE_B+cE_C+dE_D.
\tag{7}
$$

保全 (6) 后，原 $E_C,E_D,Q_2$ 精确为

$$
E_C=2qQ_W+4dH+4dqsM-2dRs\mu-dRqs^2,
\tag{8}
$$

$$
E_D=-2RQ+4cH-4cRs\mu+2cqsM-cRqs^2,
\tag{9}
$$

$$
Q_2=\frac{cq}{2}Q_W+2cdH+cdqsM
-\frac{dR}{2}Q-cdRs\mu-\frac{cdRq}{4}s^2.
\tag{10}
$$

例如 (10) 直接来自
$\beta(c)Q_W+2d[cH+\beta(c)sM]
+\beta(d)[Q+2cs\mu+\beta(c)s^2]$；
因此两条交叉项均未删除。

为写出全部普通误差，定义

$$
\mathcal H=2cH-R(Q+cs\mu),\qquad
\mathcal M=qM-R\mu-\frac{Rq}{2}s,
$$

$$
\mathcal W=Q_W+\frac{dR}{cq}Q+\frac{2dR}{q}s\mu
+\frac{dR}{2}s^2.
$$

则未取商的准确返回是

$$
\boxed{
\mathcal H=\frac2d\left(Q_2-\frac c4E_C\right),\quad
\mathcal M=\frac{E_D-2\mathcal H}{2cs},\quad
\mathcal W=\frac{E_C-(2d/c)\mathcal H-4ds\mathcal M}{2q}.
}
\tag{11}
$$

(7) 将 $Q_2$ 返回原四 mean，分母只有已付 $c,d,s,q$。所以在原 mean 商中，

$$
\boxed{
H=\frac{R}{2c}(Q+cs\mu),\qquad
M=R\left(\frac{\mu}{q}+\frac s2\right),
}
\tag{12}
$$

$$
\boxed{
Q_W=-\frac{dR}{cq}Q-\frac{2dR}{q}s\mu-\frac{dR}{2}s^2.
}
\tag{13}
$$

没有对 $\mu,Q,M,H,Q_W,n,\kappa$ 取逆；一般 $c=1$ 旧恢复只是这里的一个专化，而本篇不重复其闭面证明。

## 3. 原 D 的三条普通来源及 Euler

从 (4) 先对独立普通矩取 $D$ 节点偏导，再代原矩。因为 $U_D=0$，零点混合项只产生零点的一、二阶矩，均为零。除非零有理常数后，真实三源为

$$
\mathcal D_3=P+3csQ+3\beta(c)s^2\mu+\gamma(c)s^3,
\tag{14}
$$

$$
\mathcal D_2
=c\Lambda(V^2W)+2\beta(c)sH+\gamma(c)s^2M,
\tag{15}
$$

$$
\mathcal D_1
=\beta(c)\Lambda(VW^2)+\gamma(c)sQ_W.
\tag{16}
$$

$c,\beta(c)$ 已付，故可以令

$$
T_2=\mathcal D_2/c
=\Lambda(V^2W)+qsH+\frac{q(c-1)}2s^2M,
$$

$$
T_1=\mathcal D_1/\beta(c)
=\Lambda(VW^2)+(c-1)sQ_W.
\tag{17}
$$

它们是同一原 $D$ 的普通来源，不是对 $c,d$ 等新权参数求导。

完整五点原势在零点普通矩 $(0,0,1)$ 下满足
$Q_{\rm node}=\Lambda_{\rm act}(\mathcal E^3)+P(U)$。
这里 $P(U)=\mathcal C_w$ 是原零点的三次节点来源，所以本篇使用的
$\Lambda_{\rm act}(\mathcal E^3)=Q_{\rm node}-\mathcal C_w$
是原六次 Euler 与原 $\mathcal C_w$ 的普通差。零点第三矩没有被删除。

因此原 Euler 的该同源差保留完整身份

$$
\Lambda(\mathcal E^3)
=\gamma(c)\Lambda(W^3)
+3d\mathcal D_1+3\beta(d)\mathcal D_2+\gamma(d)\mathcal D_3.
\tag{18}
$$

所以由已经支付的 $\gamma(c)$，其剩余来源为 $\Lambda(W^3)=0$。第 4 节的等边面排除只需 $T_1,T_2$ 和四 mean，未使用 (14) 或 (18)。

## 4. 整个 t=1 面的普通单位返回

现在仅为证明 $t-1$ 是单位而取其完整零面；不约化，不选数值权。此时 $V=S$。下降阶乘的原乘积矩给：对任一 $A,B$ 的齐次 $r$ 次式 $Z$，只要总节点次数在当前前三矩范围内，

$$
\Lambda(SZ)=(n-r/2)\Lambda Z.
\tag{19}
$$

因此

$$
\mu=n,\quad Q=n\kappa,\quad H=\kappa M.
$$

由 (11) 得

$$
s_0=\frac{2n\kappa}{cq},\qquad
\boxed{s-s_0=-\frac2{Rc}
 \left(\mathcal H-\frac{2c\kappa}{q}\mathcal M\right).}
\tag{20}
$$

$s,c,q$ 为旧单位，故在当前原 mean 商中 $n,\kappa$ 都是真单位。再由原 $\mathcal M$，

$$
\boxed{M-\frac{R^2n}{2cq}=\frac{\mathcal M}{q}
+\frac R2(s-s_0).}
\tag{21}
$$

这里用 $c+\kappa=R/2$。所以 $M$ 也在当前完整闭面中为单位。

完整 (13) 精确给

$$
\boxed{Q_W=-\frac{dR^2n\kappa(1-d)}{c^2q^2}}
\quad\pmod{(E_A,E_B,E_C,E_D,t-1)}.
\tag{22}
$$

其普通误差可以直接写成

$$
Q_W+\frac{dR^2n\kappa(1-d)}{c^2q^2}
=\mathcal W-
\left[\frac{2dRn}{q}+\frac{dR}{2}(s+s_0)\right](s-s_0).
\tag{23}
$$

核 (22) 的括号只需

$$
1+\frac{4n}{q}+s_0=\frac{R(1-d)}{cq}.
$$

因此这里没有丢掉 $d=1$ 面，也没有对 $1-d$ 取逆。

定义

$$
J=n-1+(c-1)s.
$$

原 (17)、(19) 在整个 $t=1$ 面中给

$$
\boxed{T_1=JQ_W,}
\tag{24}
$$

$$
\boxed{\frac{T_2}{M}
=\left(\kappa+\frac{qs}{2}\right)J-\frac{ds}{2}.}
\tag{25}
$$

(25) 是普通代数身份：展开后等于
$(n-1)\kappa+qs\kappa+q(c-1)s^2/2$，差项使用
$n+c-1=-d$。由于 $d,s,M$ 为已付单位，原 $T_2=0$ 使
$J(\kappa+qs/2)=ds/2$；所以 $J$ 是当前完整原商的单位。

由 (22)、(24) 及 $d,R,n,\kappa,c,q$ 的单位性，遂得 $1-d$ 的原来源，即在此原商中 $d=1$。此时

$$
n=-c,\quad \kappa=-c-\frac12,\quad
s=s_0=\frac{2c+1}{q}.
$$

将其代回未删去的同一个 $T_2$，得到

$$
\boxed{\frac{T_2}{M}=-\frac{2c+1}{2q}=\frac{\kappa}{q}.}
\tag{26}
$$

右侧为已经支付的真单位，矛盾，给完整普通常数返回。全部身份的条件差均由已显示的 $t-1$、mean 与 $d-1$ 普通差商返回，故

$$
\boxed{I+(G_{AB},t-1)=(1).}
\tag{27}
$$

这证明 $t-1$ 在一般 $AB=0$ 原商上为单位，而非只在 $c=1$ 面或某个约化开图上成立。

## 5. 无丢纤维的实际两列坐标

由 (27)，在整个原 $AB=0$ 图可以定义

$$
k=\frac{y-x}{t-1},\qquad
\ell=\frac{tx-y}{t-1},\qquad
W=kV+\ell S.
\tag{28}
$$

这是原边的准确恢复：

$$
x=k+\ell,\qquad y=kt+\ell.
$$

$k,\ell,n,\kappa$ 在这一一般图中仍不被当作单位。下面全部原矩精确为

$$
M=k\mu+\ell n,\quad H=kQ+\ell\kappa\mu,\quad
Q_W=k^2Q+2k\ell\kappa\mu+\ell^2n\kappa,
\tag{29}
$$

$$
\Lambda(V^2W)=kP+\ell(n-1)Q,
$$

$$
\Lambda(VW^2)=k^2P+2k\ell(n-1)Q
+\ell^2(n-1)\kappa\mu,
$$

$$
\Lambda(W^3)=k^3P+3k^2\ell(n-1)Q
+3k\ell^2(n-1)\kappa\mu+\ell^3n\kappa(n-1).
\tag{30}
$$

将 (29)–(30) 代入 (12)–(18)，就得到同一原图的完整低矩来源。特别，以下组合保留了一般 $c$ 下不能删除的第二项：

$$
\boxed{
T_1-kT_2
=H[(n-1)\ell-cks]
+(c-1)sM[\kappa\ell-(c-\tfrac12)ks].
}
\tag{31}
$$

可用 $Q_W=kH+\kappa\ell M$ 逐项核 (31)。仅在旧 $c=1$ 面中第二项才消失；不能把那个特例直接搬来支付一般 $H,k,\ell$ 或任何新消元头。

## 6. 同一个原 A、B 节点的漂移单位

[整 AD 零面的漂移证明](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-AD-zero-drift-unit-and-single-parameter-source.md)第 2 节的自含二节点矩身份只用原前三矩。这里把它应用到实际 $C,D$ 两节点，而非将 AD 的权/边恢复搬到 AB。

置

$$
L_A=xX_C+X_D,\quad L_B=yX_C+tX_D,
$$

$$
\mathcal Z_A=sX_CX_D+(a-\tfrac12)L_A+bL_B.
$$

对 $C,D$ 的原乘积矩，

$$
\Lambda\mathcal Z_A=F-\frac{d_A}{2},\qquad
\Lambda(L_A\mathcal Z_A)=\frac{E_A}{4},
$$

$$
\Lambda(L_A^2\mathcal Z_A)=N_A-\frac{P_A}{2}.
\tag{32}
$$

最后一式直接来自 $N_A=\Lambda(L_A^2\mathcal E)$、$P_A=\Lambda L_A^3$；对 $A,B$ 积掉原矩后仍保两个实际来源。

定义

$$
T_A=-d_A^2+(x+1)d_A-\frac{cx^2+d+x}{2}.
$$

准确普通身份为

$$
\boxed{
N_A-\frac{P_A}{2}
=-\frac{T_A}{2}(d_A-2F)
+\frac{2d_A-x-1}{4}E_A.
}
\tag{33}
$$

同样，

$$
T_B=-d_B^2+(y+t)d_B-\frac{cy^2+dt^2+yt}{2},
$$

$$
\boxed{
N_B-\frac{P_B}{2}
=-\frac{T_B}{2}(d_B-2F)
+\frac{2d_B-y-t}{4}E_B.
}
\tag{34}
$$

记 $Z_i=U_iH_i-m\mathcal C_i=U_iN_i-mP_i$。由原
$P_i=-U_i^3$、$m,U_i$ 单位以及[整个三邻等邻值面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-nonzero-moment-equal-neighbor-face-is-empty.md)的 $v_i-1$ 普通单位，$v_i=U_i/(2m)$，(33) 给

$$
mP_A(v_A-1)
=Z_A+\frac{U_AT_A}{2}(d_A-2F)
-\frac{U_A(2d_A-x-1)}4E_A.
\tag{35}
$$

$B$ 同理。因此整个原图中

$$
\boxed{d_A-2F,\quad d_B-2F,\quad T_A,\quad T_B
\quad\text{全为真单位}.}
\tag{36}
$$

此处没有假设 $d_C-2F$ 或 $d_D-2F$ 非零。

## 7. 保留范围

本篇新增的是整个 AB 零图的 $t-1$ 单位、完整一般四 mean 的普通恢复、真实两列矩坐标和两个活动漂移单位。各式可用于后继原 $P/N$、三矩或最高物理来源，但没有自动支付 $k,\ell,H,M,\mu,Q,n,\kappa$ 在一般图中的逆。

整个原 $AB=0$ 面仍须处理 (14)–(18)、剩余节点和完整物理要求；(28) 仅是无丢纤维的恢复。AD0 的固定四来源首次输入与本篇独立，未被执行、重排或替换。普通不变子空间问题仍未完成。
