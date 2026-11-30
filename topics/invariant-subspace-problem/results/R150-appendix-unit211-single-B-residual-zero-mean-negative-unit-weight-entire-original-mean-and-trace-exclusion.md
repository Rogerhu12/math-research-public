# unit211 单 B 零均值图：负单位权整面的原三 mean、完整迹与固定普通常数返回

日期：2026-11-30（UTC）。作者：Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯证明；数学程序执行 0 次。** 在同一固定原 K、真实 $2A+B+C$、光滑 $(1,4)$、原单位点落曲线、准确 $e=2$、$H(B)=0$、$\tau(g_B)=0$ 的图中，本文证明
$$
\boxed{b+1\ \text{为原临界商中的单位}.}
\tag{1}
$$
这里只排整个 $b=-1$ 面。旧 W 或其它权重图的单位没有迁入，当前 HBx0 整图仍未排空。

本篇只用已经完整发表的同图原 mean 恢复、Lambda 单位、原完整加权迹。新 B 三 jet 的首一权重二次不是本篇前提。模5部分是固定常数三次商内对真实 G、D、tau 的纯手乘法；没有执行 gcd、矩阵、有限域或任何数学程序。

## 1. 原来源与同一点数据

使用：

- [原 q0 整排除](R150-appendix-unit211-single-B-residual-zero-mean-zero-A-C-pairing-original-immersion-and-dual-jet-exclusion.md)，671832adf19e39cc920a992dbfcfc94c7e70fba2，4013；
- [原完整三 mean 与 f 单位](R150-appendix-unit211-single-B-residual-zero-mean-complete-three-means-original-total-scalar-unit.md)，b1f1743b6e2242862a9e40d7a052d9e249749e1b，4014；
- [正确 Lambda 及 B 切向](R150-appendix-unit211-single-B-residual-zero-mean-original-gradient-head-unit-and-true-B-tangent-recovery.md)，正确修订 a364c1bc9af2161cd1ed40bdda5d0f8878e63260，4022；
- [正半权整面原 mean/trace 排除](R150-appendix-unit211-single-B-residual-zero-mean-positive-half-weight-entire-original-mean-and-trace-exclusion.md)，d8eca925fd0a3bf374934760e583e6614733601f，4045。这里只引用其 §5 对既有完整迹来源的自足说明，不使用其半权特化来替代本篇的新计算。

原规范为 $\tau=(a,1;b,c)$、$a+b+c=1$，实际
$$
G=\begin{pmatrix}
0&0&1&q\\
0&r_G&s&t_G\\
1&s&0&l\\
q&t_G&l&0
\end{pmatrix},\qquad
D=G\begin{pmatrix}
a&1&0&0\\1&0&0&0\\0&0&b&0\\0&0&0&c
\end{pmatrix}.
\tag{2}
$$
$\mathbf d=D1=(u,v,0,y)$，$2f=\tau\mathbf d$。已刊普通恢复为
$$
\begin{gathered}
z=l-1,\quad a=c(z^2-1),\quad b=1-cz^2,\quad s=-czl,\\
w=cq,\quad u=b+w,\quad t=2f/(cz),\\
v=cl(t-zu),\quad y=lu-t,\quad
t_G=l(2-z)w-t,\quad r_G=c[(z+2)t-2lw].
\end{gathered}
\tag{3}
$$
旧单位包括 $b,c,z,l,q,w,t,f,\Lambda$，其中
$$
\Lambda=lz(z+3)w+(z+2+bl)t.
\tag{4}
$$
(3) 的真实 value、germ、mean 和定义误差均由前引三篇支付。本篇所有代入继续保其有限差商。

完整三 mean 是
$$
E_A=b(1-2b)-2b(z+3)w+
\left(\frac1c-2(z+2)\right)w^2
+2[(1+cz)w+czb]t,
$$
$$
\begin{aligned}
E_C={}&l^2b(1-2b)-2bl(z+3)w
+l\left(\frac{3-z}{c}-4\right)w^2\\
&+2b(2z+3+czl)t
+2\left(-\frac1c+z+2+czl\right)wt
-2(1+cz)t^2,
\end{aligned}
$$
$$
\boxed{
W=(aE_A+E_1+cE_C)/2
=l(3-z)w^2-2wt-c(1+b)t^2.
}
\tag{5}
$$
$E_1$ 是真实双点一阶 mean，未换成一个简单点。

## 2. b=-1：原乘积先成为线性，Lambda 支付 2z+3

令原全理想为 I，在 $J=I+(b+1)$ 中工作。由 (3)
$$
b=-1,\qquad c=2/z^2,\qquad a=2-2/z^2.
\tag{6}
$$
未取商时 $c-2/z^2=-(b+1)/z^2$，无新分母。

令实际比值 $r=t/w$。式 (5) 给
$$
r_*=l(3-z)/2,\qquad
\boxed{r-r_*=-W/(2w^2).}
\tag{7}
$$
这里 r 不同于 Gram 的 $r_G$。原 t、w 为单位，所以 r 为单位；未反 $3-z$ 以求 (7)。

由 (4) 在 (6) 上的字面式
$$
\Lambda/w=lz(z+3)+r
$$
及 (7)，有
$$
\boxed{
\frac{l^2w}{2\Lambda}(2z+3)
=1-\frac{w}{\Lambda}(r-r_*).
}
\tag{8}
$$
所以 $2z+3$ 是这个待排原面上的单位，普通 inverse 为 $l^2w/(2\Lambda)$。没有用逐点非零替代此式。

## 3. 另外两个完整 mean 的精确常数三次恢复

把 (7) 的 $r_*$ 代入同一个 (5)，记结果为 $E_A^*,E_C^*$。它们是
$$
\boxed{
E_A^*=-3+\frac{2(2z+3)(z-1)}z\,w
-\frac{z^3+4z^2-6z-12}{2z}\,w^2,
}
\tag{9}
$$
$$
\boxed{
\frac{E_C^*}{l^2}
=-3+\frac{(2z+3)(z-2)}z\,w
-\frac{(z-2)(z^2-3)}{2z}\,w^2.
}
\tag{10}
$$
所有 $E_i-E_i^*$ 都是 $r-r_*$ 的普通差商。因为原 (5) 对 r 分别至多一次、二次，差商完全由
$r^j-r_*^j=(r-r_*)\sum_{k<j}r^{j-1-k}r_*^k$
给出；其系数只除旧 $z,l,w$。

两个式子的差准确为
$$
\boxed{
\frac{E_C^*}{l^2}-E_A^*
=(2z+3)w\left[-1+\frac{3(z-2)}{2z}w\right].
}
\tag{11}
$$
先按 (8) 支付 $2z+3$，于是
$$
\epsilon_w:=3(z-2)w-2z
=\frac{2z}{(2z+3)w}
\left(\frac{E_C^*}{l^2}-E_A^*\right)
\tag{12}
$$
有原 mean 标签。令
$$
x=z-2.
$$
则
$$
x\,\frac{3w}{2z}=1+\frac{\epsilon_w}{2z}
$$
才支付 x 的原单位，继而
$$
\boxed{
w_*=\frac{2z}{3x},\qquad
w-w_*=\epsilon_w/(3x),\qquad
t_*=\frac{l(3-z)z}{3x}.
}
\tag{13}
$$
整个过程保所有 nil 厚度，没有在两个 mean 因子间选根。

在 (10) 中代 $w_*$，得到未经过约化根选择的恒等式
$$
\boxed{
\frac{E_C^*(z,w_*)}{l^2}
=-\frac{F(x)}{9x},\qquad F(x)=2x^3+3x+4.
}
\tag{14}
$$
例如在 z 中对应分子为 $2z^3-12z^2+27z-18$，在 $z=x+2$ 下正好是 F。式 (7)、(12)–(14)及其有限差商给
$$
F(x)\in J.
\tag{15}
$$
本文保完整三次 F，不选其中任意根。

## 4. 全部真实 G、D、d 和 f 的恢复

写 $z=x+2$、$l=x+3$。从 (3)、(6)、(13)直接得到
$$
\begin{gathered}
b=-1,\quad c=2/z^2,\quad a=2-2/z^2,\\
q=\frac{z^3}{3x},\quad
s=-\frac{2l}{z},\quad
t_G=-\frac{lz(x+1)}{3x},\quad
r_G=-\frac{2l^2}{3z},
\end{gathered}
\tag{16}
$$
$$
\boxed{
\begin{gathered}
u=\frac{4-x}{3x},\qquad
v=-\frac{2l(x^2+x+1)}{3xz},\qquad
y=\frac{l(x^2+2)}{3x},\\
f=\frac{l(1-x)}{3x}.
\end{gathered}}
\tag{17}
$$
这里 (16)–(17) 仍是同一个真实矩阵 (2)。例如
$r_G=c[(z+2)t_*-2lw_*]$
先给 $2l[-z^2+z+2]/(3zx)$，因
$-z^2+z+2=-(z-2)(z+1)$，才化为 (16)。

更强地，在自由 $\mathbb Q[x,x^{-1},z^{-1}]$ 上就有字面恒等式
$$
D1=(b+cq,\ r_G+bs+ct_G,\ a+s+cl,\ aq+t_G+bl)
=(u,v,0,y),\qquad au+v+cy=2f.
\tag{17a}
$$
例如最后一个等式的共同分子，在提出 $2l/(3xz^2)$ 后，恰为
$(x+1)(4-x)-(x+2)(x^2+x+1)+(x^2+2)=(1-x)z^2$。
因此 d、f 从未成为自由参数，也不需在本处借 F 约化来修正实际 D。所有原数据到 (16)–(17) 的误差仅由 (6)–(14) 的原有限差商逐次回填。

全部非恒定分母都只含已付 x、z；常数分母只含2、3。原 l、t、q、Lambda 及其它旧单位像保留，没有把一个新三次范数倒置。

## 5. 原加权迹及其完整来源

沿用原完整多项式
$$
P(h)=\frac12\tau h^3-\frac32\tau h\,\tau h^2+(\tau h)^3,
$$
$$
N(h)=\frac12\tau((\mathbf d-f)h^2)
-\tau h\,\tau(\mathbf dh)+f(\tau h)^2+\frac14\tau(hDh).
$$
设
$$
A_2=\tau\mathbf d^2,\quad A_3=\tau\mathbf d^3,\quad
A_D=\tau(\mathbf dD\mathbf d),\quad C_3=\operatorname{tr}D^3,
$$
$$
S_3=\tau_S\tau_T G(S,T)^3.
$$
$S_3$ 是全双和。原组合准确是
$$
\boxed{
T_0=S_3/2-3A_D-4A_3+12fA_2-8f^3-C_3/2.
}
\tag{18}
$$
不能将第一项改成 $S_3$。

已刊正确 a364c1 与4045 §5的完整普通身份为
$$
\tau(P(g))-2\tau(N(g))
=T_0+\tau((f-\tfrac52\mathbf d)E_{\rm act}),
$$
$$
\tau(P(g))-2\tau(N(g))
=\tau(F_P)-2\tau(F_N)-2\rho P(\mathbf U)-\rho mE_Z.
\tag{19}
$$
其中双点迹包含 $DP(g_A)[g_1]$、$DN(g_A)[g_1]$；$P(\mathbf U)$ 与 $E_Z$ 来自实际零点 Z。于是 $T_0\in I$。未添加外部 R/S mean，未只取三个约化节点。

定义
$$
D_T=54x^3z^4,\qquad \mathcal T(x)=D_T T_0(x),
\tag{20}
$$
其中 $T_0(x)$ 按 (2)、(16)、(17)、(18) 的真实有限乘法形成。所有中间量都是这些显示定义，而非计算所得 payload。

直接检查各项的分母，得到
$$
\mathcal T\in\mathbb Z[1/2,1/3][x],\qquad \deg\mathcal T\le11.
\tag{21}
$$
事实上 (20) 已同时清掉显示的2、3分母。为使这个界可以直接从原定义核对，先由 $D=GW_\tau$ 的对称性写
$$
A_D=r_Gu^2+2cy\,[q(au+v)+t_Gu].
\tag{21a}
$$
逐项共同分母和清后次数如下；允许分子实际发生消去：

| 原量 | 一个共同分母 | 乘 $D_T$ 后次数上界 |
|---|---|---:|
| $S_3/2$ | $27x^3z^2$ | 11 |
| $A_3$ | $27x^3z^2$ | 11 |
| $A_D$ | $27x^3z^4$ | 10 |
| $C_3$ | $9x^2z^2$ | 10 |
| $fA_2$ | $27x^3z^2$ | 10 |
| $f^3$ | $27x^3$ | 10 |

例如 $A_2$ 可取分母 $9x^2z^2$、分子次数至多6；(21a) 可取分母 $27x^3z^4$、分子次数至多10。以下只需要较松的 $\deg\mathcal T\le12$。

本文唯一固定 $\mathcal T$ 为 (16)–(20) 的字面有理表达式清分母所得多项式；(17a) 保证它与实际 D 定义完全一致。原数据替换误差用相同有限差幂返回，不另选一个终端多项式。由 (15)、(19)
$$
\boxed{\mathcal T(x)\in J.}
\tag{22}
$$

## 6. 全三次常数代数内的真实模5迹

以下是纯手乘法，不是程序运行或一个被选中的模5根。模5，
$$
\bar F=2f_3,\qquad f_3=x^3+4x+2,\qquad x^3=x+3
$$
于整个
$$
\mathcal K=\mathbb F_5[x]/(f_3).
$$
$f_3(0)=2$、$f_3(-2)=f_3(3)=1$，所以 x、z=x+2 在整个三次商中为单位。其明确逆为
$$
x^{-1}=2x^2+3,\qquad z^{-1}=4x^2+2x+2,
\qquad z^{-2}=x^2+2x+2.
\tag{23}
$$
这些都是字面乘法后按 $x^3=x+3$ 短除，未选择域根。

将 (16)–(17) 的全部真实数据带入，得到：

| 实际量 | 在 $\mathcal K$ 的代表 |
|---|---|
| a | $3x^2+x+3$ |
| b | $4$ |
| c | $2x^2+4x+4$ |
| l | $x+3$ |
| q | $4x^2+2x+2$ |
| $r_G$ | $4x^2+3x+1$ |
| s | $2x^2+x+4$ |
| $t_G$ | $4x^2+3x+2$ |
| u | $x^2+2$ |
| v | $2x^2+3x+1$ |
| y | $x^2+x$ |
| f | $2x^2+3x+4$ |

实际 D 的四行在同一商内为
$$
D=
\begin{pmatrix}
0&0&4&x^2+3\\
4x^2+3x+1&0&3x^2+4x+1&x+4\\
2x+2&1&0&3x+3\\
x^2+2x+3&4x^2+2x+2&4x+2&0
\end{pmatrix}.
\tag{24}
$$
因此
$$
\boxed{
D\mathbf d=
(4x^2+2x+3,\ 3x^2+x+4,\ 0,\ 3x^2+2x+2).
}
\tag{25}
$$
例如 $D\mathbf d$ 的 B 分量为零，是这张真实表的结果，不是将 D 独立改成另一个矩阵。

保双点导数项，按
$$
A_2=au^2+2uv+cy^2,\quad
A_3=au^3+3u^2v+cy^3,
$$
$$
A_D=au(Dd)_A+u(Dd)_1+v(Dd)_A+cy(Dd)_C
$$
分别得
$$
A_2=3x^2+x+4,\qquad
A_3=x^2+2x+4,\qquad
A_D=2x^2+4x.
\tag{26}
$$
全双和和三周期用完整原式
$$
S_3/2=b(a+3s)+c(aq^3+3q^2t_G)+bcl^3,
$$
$$
C_3=3br_G+3cr_Gq^2+6bcl(aq+t_G+qs)
$$
给
$$
S_3/2=x^2+4x,\qquad C_3=2x^2+4x.
\tag{27}
$$
可逐项核对：$S_3/2$ 的三对贡献分别是
$x^2+x,\ x^2+x+1,\ 4x^2+2x+4$；
$C_3$ 的三组贡献分别是
$3x^2+x+2,\ 4x^2+3x+2,\ 1$。

另外
$$
fA_2=4x^2+4,\qquad f^3=2x^2+2.
$$
合全部六项 (18)，准确为
$$
\boxed{T_0=2x^2+2x+1\quad\text{于整个 }\mathcal K.}
\tag{28}
$$
这不是从一个自由 Gram 模型的系数取值；(24)仍是 (2) 的实际 D，全部 dual 项已列。

## 7. 固定普通常数返回，含完整厚度

令
$$
g=3(2x^2+2x+1)=x^2+x+3.
$$
模5的两条完整短除是
$$
\boxed{f_3=(x+4)g+2x,\qquad g=(x+1)x+3.}
\tag{29}
$$
等价地
$$
1=(x^2+1)g-(x+1)f_3.
\tag{30}
$$
而 $\bar D_T=4x^3z^4$ 已由 (23) 证明在整个 $\mathcal K$ 为单位。因此 (28)–(30) 给
$$
\gcd_{\mathbb F_5[x]}(\bar F,\overline{\mathcal T})=1.
\tag{31}
$$
这里允许 $\mathcal T$ 的最高项在模5下降；只要求 F 的三次头2保持。

为把 (31) 变成固定 QQ 普通身份，定义十五阶有理常数矩阵 M，按升幂 $1,x,\ldots,x^{14}$ 排列以下十五列：
$$
\boxed{
F,xF,\ldots,x^{11}F,\quad
\mathcal T,x\mathcal T,x^2\mathcal T .
}
\tag{32}
$$
所有列由 (14)、(16)–(20) 的显示源唯一确定，不进行任何算法运行。因为 $\deg\mathcal T\le12$，它们都在这十五维空间。

若模5有
$$
A F+B\mathcal T=0,\qquad \deg A<12,\quad\deg B<3,
$$
则 (31) 迫 F 整除 B；F 的三次头保持，所以 B=0，继而 A=0。因此 M 的模5约化满秩。故
$$
\det M\in\mathbb Q^\times .
$$
取固定列
$$
\mathbf c=(\det M)^{-1}\operatorname{adj}(M)e_0
$$
并按 (32) 分组，得到完全普通有理多项式身份
$$
\boxed{1=A_*(x)F(x)+B_*(x)\mathcal T(x).}
\tag{33}
$$
唯一被反演的是已由模5满秩证明非零的有理常数，不是任何原参数头、范数或分支值。没有用“支集互素”跳过原厚度。

把 $\mathcal T=D_TT_0$ 和 (15)、(19) 代回，再沿 (6)–(14)的有限差商返回，得到
$$
1\in I+(b+1).
$$
于是 (1) 成立。包含重根或 nil 的任何原基环都服从同一个 (33)；没有选 F 的某个代数根，也没有额外执行常数域或 Euclid 目标。

## 8. 对下一纯位置模型的准确作用

本篇付款只属于当前 HBx0 原图。结合已刊 $1-b=cz^2$，现在 $1-b$ 与 $1+b$ 都是原单位，所以 $1-b^2$ 也为单位。这一结论不移回一般 unit211 或其它旧值图。

若后继采用真实 $r=t/w$、$s_w=1/w$ 或 B 三 jet 的首一 b 环境，必须继续保它们的原 mean/jet 标签及同一点固定 K。本文没有声称任意伴随根的物理单位像自动可逆，更不把所有支撑局部化误称自由同秩。完整四位置、全部原 P/N 与活动/confluent/零点 mean 仍在。

本篇全过程没有数学程序执行、没有打开旧冻结尾、没有把实现或预算变化当新目标。
