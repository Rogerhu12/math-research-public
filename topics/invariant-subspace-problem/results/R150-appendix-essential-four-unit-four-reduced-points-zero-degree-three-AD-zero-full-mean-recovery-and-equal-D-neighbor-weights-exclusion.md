# R150：整 AD 零面四均值的精确三变量恢复与两个 D 邻居等权闭面排除

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（Asia/Taipei）。

**状态：已证明。** 本篇继续零点恰邻 $A,B,C$、$m\ne0$ 的完整原 $G_{AD}=0$ 分支。全部四条原 mean 进一步支付 $b-\tfrac12,c-\tfrac12,\mu$，并把原尺度 $u$ 精确恢复为

$$
u=\frac{b-\tfrac12+(c-\tfrac12)t}{b-\tfrac12-(c-\tfrac12)t}.
\tag{1}
$$

原四均值随后等价于一个有已支付分母的三变量恢复式。加入同一原三次常数来源，整个 $b=c$ 闭面普通返还 $1$；这里 $b,c$ 是唯一非邻点 $D$ 的两个活动邻居 $B,C$ 的权，不是先前 degree4 图中的同名条件。

本篇保留所有原半权、幂零厚度及未使用物理方程。没有数学程序执行，不宣称一般 $b\ne c$ 图已排空。

## 1. 已付原恢复及记号

沿用[整 AD 图的第四均值恢复](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-AD-zero-second-moment-units-and-last-mean-scale-recovery.md)。在同一个已付 $G_{BD}$ 单位归一化中，

$$
G=
\begin{pmatrix}
0&x&y&0\\
x&0&e&1\\
y&e&0&t\\
0&1&t&0
\end{pmatrix},\qquad a+b+c+d=1.
\tag{2}
$$

原 $a,b,c,d,e,t$ 都是单位。记

$$
s=b+c,\quad z_0=s-\frac12,\quad w=1-t,\quad
\rho=\frac{1-2d}{2}=a+z_0,\quad u=\frac e w,
\tag{3}
$$

$$
\mu=b+ct,\qquad p_2=b+ct^2,\qquad
Q=\mu^2-\frac{p_2}{2}.
$$

前稿已支付 $w,s,s-1,Q,p_2-\mu^2,\rho,u$ 为单位。此时未先支付 $\mu$ 或各半权差。

同一个原 $D$ 三次来源为

$$
\mathscr P(t)=\gamma(b)+3\beta(b)ct
+3b\beta(c)t^2+\gamma(c)t^3=0,
\tag{4}
$$

其中 $\beta(z)=z(z-\tfrac12)$、$\gamma(z)=z(z-\tfrac12)(z-1)$。原 $\mathscr P'$ 与
$\mathscr B=c\gamma(b)+2\beta(b)\beta(c)t+b\gamma(c)t^2$
也都已经支付为单位；这些支付保留此前原一次、二次及三次常数来源，不是任意二节点多项式假设。

原第四 mean 与原 $D$ 二次来源已经准确给

$$
ax=\rho-cu,\qquad ay=t(\rho+bu),\qquad e=wu,
\tag{5}
$$

$$
d_A=\frac{\rho\mu-bcwu}{a},\quad
d_B=\frac12-ctu,\quad d_C=\frac t2+bu,\quad
d_D=\mu,\quad F=\frac\mu2.
\tag{6}
$$

其余三个原 mean 尚未在 (5)–(6) 中删去。本篇正使用它们。原定义不变：

$$
E_i=e_i-2(\mathsf Dd)_i-2d_i^2+4Fd_i,\qquad
\mathsf D=G\operatorname{diag}(a,b,c,d).
\tag{7}
$$

原标量

$$
\mathcal Q_2=F^2-\frac12\tau(d^2)+\frac18\operatorname{tr}(\mathsf D^2)
=\frac{\tau E}{8}
\tag{8}
$$

因此是四条原 mean 的普通组合。

## 2. 四均值给线性尺度关系

置

$$
p=b-\frac12,\qquad q=c-\frac12,\qquad
h=p+qt,\qquad Z=p-qt,
\tag{9}
$$

$$
J_0=c+bt^2-2bcw^2.
$$

先不对 $p,q,h,Z$ 取逆。把 (5)–(6) 代入原 (7)–(8)，准确得到

$$
\boxed{
4a\mathcal Q_2=
-2\rho z_0Q+4\rho bcwuh
+bc u^2\bigl[J_0+a(w^2-2p_2)\bigr],
}
\tag{10}
$$

$$
\boxed{
a^2E_A=
-2\rho z_0Q+2bcwu(2\rho-a)h
+bc u^2(J_0-2ast).
}
\tag{11}
$$

为固定 (10) 的来源，也可直接在原矩泛函中展开。令

$$
L=X_B+tX_C,\quad T=X_BX_C,\quad
V_1=-cX_B+btX_C,
$$

$$
E_{ABC}=X_A V+eT,\qquad
V=xX_B+yX_C=\frac{\rho L+uV_1}{a}.
$$

所需全部二阶量为

$$
\begin{aligned}
\Lambda L^2&=Q,&
\Lambda(LV_1)&=-bcwh,&
\Lambda V_1^2&=-\frac{bcJ_0}{2},\\
\Lambda(LT)&=bch,&
\Lambda(V_1T)&=bc\left[-bcw+\frac{c-bt}{2}\right],&
\Lambda T^2&=bcpq.
\end{aligned}
\tag{12}
$$

由前稿第四均值恢复有 $\Lambda(E_{ABC}L)=\rho Q$。因完整活动二次式是 $E_{ABC}+X_DL$，

$$
\mathcal Q_2
=\beta(a)\Lambda V^2+2ae\Lambda(VT)+e^2\Lambda T^2+d\rho Q.
$$

代入 (12) 就是 (10)，其中线性 $u$ 项的系数为 $4\rho bcwh$，没有删去该项的一半。

另一方面，恒等式

$$
2p_2-2st-w^2=2wZ
$$

使 (11) 减 (10) 成为

$$
\boxed{
a^2E_A-4a\mathcal Q_2
=2abcwu\,(uZ-h).
}
\tag{13}
$$

全部前因子为旧单位，所以四条原 mean 普通支付

$$
\boxed{uZ=h.}
\tag{14}
$$

再由

$$
2t(s-1)=(t+1)h+(t-1)Z
=Z[(t+1)u+t-1]
\tag{15}
$$

及已付的 $t,s-1$，得到 $Z$ 为单位。$u$ 也是旧单位，故 $h$ 为单位。式 (1) 因而是整个原商上的准确恢复，不是只在新开的 $Z\ne0$ 图上工作。

## 3. 此前未付的半权差与 μ

下面给出另一条原 mean 的完整压缩式；这里只使用 (14)。定义

$$
M=h^2+2z_0t,
$$

$$
N=-z_0(t+2h)-2c^2tu^2+2cwup.
\tag{16}
$$

直接由 (6)–(7) 得

$$
\boxed{aE_B=\rho N+cu^2(M+hZ).}
\tag{17}
$$

它也可以从未压缩的原展开核对：

$$
\begin{aligned}
aE_B={}&\rho z_0(1-2\mu)
+cu[2\rho(h+wp)-2ath]\\
&+cu^2\{c(t-2pw)+a[t(2Z-1)-2p]\}.
\end{aligned}
$$

用 $\rho=a+z_0$ 及 $h=uZ$ 化简，正是 (17)。

### 3.1 两个 D 邻居均不为半权

在原闭面 $b=\tfrac12$ 上，$p=0$、$q=s-1$ 为已付单位。由 (14)，$u=-1$。此时

$$
z_0=c,\quad h=qt,\quad Z=-qt,\quad
N=-4c^2t,\quad M+hZ=2ct.
$$

故同一个 (17) 给

$$
\boxed{aE_B=4c^2td.}
\tag{18}
$$

右侧全为旧单位，整个半权闭面普通返还 $1$。交换 $B,C$，并用已付 $t$ 重新归一化 $G_{BD}$，同样排除 $c=\tfrac12$。因此

$$
\boxed{p,q\quad\text{都是整个原商的单位}.}
\tag{19}
$$

于是 (14) 还给

$$
u-1=\frac{2qt}{Z},\qquad u+1=\frac{2p}{Z},
\tag{20}
$$

所以 $u-1,u+1$ 也都是单位。

### 3.2 μ 成为单位

在 $\mu=0$ 的闭面，原 (4) 给 $p_3=b+ct^3=0$。又有

$$
p_3-\mu=ct(t-1)(t+1).
$$

$c,t,t-1$ 都已为单位，故 $t=-1$。但

$$
h=\mu-\frac{1+t}{2}
$$

随后为零，与第 2 节支付的 $h$ 单位矛盾。因此

$$
\boxed{\mu,\quad F=\mu/2\quad\text{都是单位}.}
\tag{21}
$$

这是使用其余 mean 后才得到的新来源，未从前稿的 $Q$ 单位倒推 $\mu$ 单位。

## 4. 全四均值的精确三变量恢复

在 $u=h/Z$ 的同一原商中，定义

$$
A=z_0Q+bc u^2(st-wZ),\qquad K=A+bN,
\tag{22}
$$

其中 $M,N$ 仍为 (16)。这里 $(st-wZ)$ 的第二项必须保留。

由 (10)，使用

$$
2wZ+w^2-2p_2=-2st,\qquad
J_0-z_0w^2+2z_0p_2=2M,
$$

得到准确形式

$$
\boxed{
2a\mathcal Q_2=-\rho A+bc u^2M,\qquad
aE_B=\rho N+cu^2(M+hZ).
}
\tag{23}
$$

因此四条 mean 给

$$
\rho K=-bc u^2hZ.
\tag{24}
$$

右侧全为已付单位，故 $K$ 也在整个原商中为单位，并且

$$
\boxed{
\rho=-\frac{bc u^2hZ}{K},\qquad
a=\rho-z_0,\qquad d=\frac12-\rho.
}
\tag{25}
$$

唯一剩下的均值关系可以写成

$$
\boxed{\mathscr J:=MK+hZA=0.}
\tag{26}
$$

所有 (22)–(26) 都只依赖 $b,c,t$ 及已付分母，因为 $u=h/Z$、$Q,\mu,h,Z$ 都是这三参数的真实有理式。

这里有完整反向。保留原 (4)、旧单位及 (25)，由 (26) 有

$$
\rho A-bc u^2M=-\frac{bc u^2}{K}\mathscr J,\qquad
\rho N+cu^2(M+hZ)=\frac{cu^2}{K}\mathscr J.
$$

于是 (23) 返还 $\mathcal Q_2=E_B=0$；(13) 返还 $E_A=0$。用 (5) 重建原边时，前稿 (20) 的双向恢复返还 $E_D=0$。最后

$$
cE_C=8\mathcal Q_2-aE_A-bE_B-dE_D=0
$$

支付第四条 mean。原 $D$ 二次来源也仍成立，因为
$(1-t)(-3\mathscr B/\mathscr P')=t(b+c)$，且 (5) 给
$y-xt=et(b+c)/[a(1-t)]$。

所以这是在所列原局部化中的真正四均值恢复。它没有声称其余原最高式或所有物理系数自动成立。

原 $D$ 一次来源确可由这些同源式恢复，而不是另添一个自由方程。矩递推给

$$
\begin{aligned}
\Lambda(E_{ABC}^2L)
={}&\mu\mathcal Q_2-\frac14(bE_B+ctE_C)\\
&-2d\Lambda(E_{ABC}L^2)-\beta(d)\mathscr P.
\end{aligned}
\tag{27}
$$

右边每项都有原来源。原 Euler 三次常数
$\Lambda(E_{ABC}^3)=0$ 则仍保留，下一节真正使用它。

## 5. b=c 闭面的全部恢复

现施加整个原闭面 $b=c$。由 (19)、$h$ 单位，有

$$
p=q=b-\frac12,\quad
h=p(1+t),\quad Z=p(1-t),\quad
1+t\ \text{为单位},
$$

$$
u=\frac{1+t}{1-t}.
\tag{28}
$$

原 (4) 准确因式分解为

$$
\mathscr P
=\beta(b)(1+t)
[(b-1)(t^2+1)+(2b+1)t].
$$

已付 $\beta(b),1+t$ 后得到

$$
\boxed{b(1+t)^2=t^2-t+1,\qquad Q=\frac b2(1-t)^2.}
\tag{29}
$$

由 (22) 的完整式，直接有

$$
K=-bhZ.
$$

所以 (24) 给

$$
\rho=bu^2.
\tag{30}
$$

第一条 (23) 此时成为 $A=bM$。用 (29) 展开其差，准确为

$$
A-bM=bt[-z_0+2b^2u^2].
$$

$b,t$ 为旧单位，故

$$
z_0=2b^2u^2=2b\rho.
\tag{31}
$$

另一方面，(29) 与 $u^2=(1+t)^2/(1-t)^2$ 给

$$
\rho=1+\frac{t}{(1-t)^2},\qquad u^2=4\rho-3.
$$

结合 (30)–(31) 后，所有分母仍仅为旧单位，得到

$$
\boxed{4b^2-8b+1=0.}
\tag{32}
$$

例如 $(4b-1)\rho=3b$ 与 $4b\rho=4b-1$ 直接给
$(4b-1)^2=12b^2$。因此整个原商中，

$$
\boxed{
\rho=b-1,\quad
a=-b-\frac12,\quad d=\frac32-b.
}
\tag{33}
$$

由 (5)、(28)、(30) 有 $x=y$，并且

$$
\boxed{\frac{x}{e}=\frac{y}{e}=-\frac1{2a}.}
\tag{34}
$$

确切地，
$a(x/e)=b(u-1)/(1-t)=2bt/(1-t)^2
=2b(\rho-1)=-1/2$，
最后一步只用 (32)。

## 6. 同一原三次常数的终端单位

原 $D$ 的三条普通来源分别给

$$
\Lambda L^3=0,\qquad
\Lambda(E_{ABC}L^2)=0,\qquad
\Lambda(E_{ABC}^2L)=0.
$$

这里最后一条也已由 (27) 付全。原完整节点势的 Euler 身份、原零点三次来源和以上三式给

$$
\Lambda(E_{ABC}^3)=0.
\tag{35}
$$

这是[原 D 来源恢复稿](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-AD-zero-binary-transversality-and-source-recovery.md)保留的同一个三次常数，不是新引入的约束。

在 (28)–(34) 上，

$$
E_{ABC}=xX_A(X_B+X_C)+eX_BX_C,\qquad
X=\frac xe=-\frac1{2a}.
$$

全部二节点混合项保留后，

$$
\begin{aligned}
\frac{\Lambda(E_{ABC}^3)}{e^3}
={}&\gamma(a)X^3\gamma(2b)\\
&+3\beta(a)X^2 b^2(2b-1)(2b-\tfrac32)\\
&+3aX\,b^2(b-\tfrac12)^2(2b-2)\\
&+b^2(b-\tfrac12)^2(b-1)^2.
\end{aligned}
\tag{36}
$$

例如
$\Lambda[(X_B+X_C)^2X_BX_C]
=b^2(2b-1)(2b-\tfrac32)$，
而
$\Lambda[(X_B+X_C)X_B^2X_C^2]
=b^2(b-\tfrac12)^2(2b-2)$；
它们是原 $\beta,\gamma$ 的直接展开，不作同权删项。

用 (32)–(34)，有

$$
(b-\tfrac12)^2=b,\qquad (b-1)^2=\frac34,\qquad
(b+\tfrac12)^2=3b.
$$

式 (36) 的第一项、第二项与后两项之和，分别约为

$$
\frac{25-196b}{48},\qquad
\frac{356b-47}{32},\qquad
\frac{15-111b}{16}.
$$

所有除法均由原 $a,b$ 或数值常数支付。相加得到

$$
\boxed{\frac{\Lambda(E_{ABC}^3)}{e^3}
=\frac{10b-1}{96}.}
\tag{37}
$$

最后普通整数身份

$$
\boxed{
25(4b^2-8b+1)-(10b-19)(10b-1)=6
}
\tag{38}
$$

结合 (32)、(35)、(37) 直接返还 $1$。因此在原完整分支中，

$$
\boxed{I+(G_{AD},\,b-c)=(1).}
\tag{39}
$$

这不是仅在约化点上推出不相容；(38) 给同一原商的有限普通单位证书。全部半权先由原 mean 闭面支付，未删去可能的幂零层。

## 7. 尚保留的范围

本篇新增完整四均值的三变量原恢复、$b-\tfrac12,c-\tfrac12,\mu$ 等单位，以及整个 $G_{AD}=0,b=c$ 面的排除。于是 $b-c$ 在原 $AD=0$ 商中成为单位。

一般不等权的三变量图仍须满足 $\mathscr P=0$、$\mathscr J=0$、原三次常数及所有 $A,B,C,w$ 节点／物理多项式条件。这里没有把三变量恢复误作存在证，也没有排除整 $AD=0$，更没有将另一轨道 $AB=0$ 或完整 $K_4$ 自动纳入。普通 Hilbert 不变子空间问题仍未完成。
