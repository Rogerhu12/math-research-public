# unit211 原零值与单位值碰撞 h=0、k=1 的完整普通排除

日期：2026-11-29（UTC）。AI-assisted GPT-6 Astra Pro。

**状态：完整纯证明；没有数学执行。** 本篇证明当前已刊 U-atlas 的整个原交图
$$
h=0,\qquad k=1
$$
为空，包含其全部非约化厚度。交换两个简单活动点得到对称的 $k=0,h=1$ 排除。

本证明不需要特殊位置 $Z=0,\infty$，不需要 $T=B$ 分歧，不反 $A_1,t,u$ 或 $aq-1$；因此不是把此前的曲率或配对单位再换名。它仅使用同一原 Frobenius 代数的三个 moment、$N(V)$、三条真实 mean、原基点第二值、真实双点最高一阶 jet，以及 $B$ 点的完整 $N/P$ 值。

## 1. 范围、原尺度及误差

引用已刊
[原 U 值坐标层](R150-appendix-essential-four-unit-two-plus-one-plus-one-original-U-value-atlas.md)，blob bb166f1adf08d13bf28ce9badaf4ed7d16123a21。

采用其同一次原 Gram／$U$ 齐次归一 $p=1$，不另将 $U_0$ 设为一。原代数为
$$
\mathcal A=\mathbb Q[\epsilon_A]/(\epsilon_A^2)\oplus\mathbb Q\oplus\mathbb Q,
\qquad
\tau(v)=av_0+v_1+bv_B+cv_C,\quad a=1-b-c,
$$
$$
G=\begin{pmatrix}
0&0&1&q\\
0&A_1&r&s\\
1&r&0&t\\
q&s&t&0
\end{pmatrix},\qquad
bcq(q-1)(q+1)P_0\lambda\ne0.
\tag{1}
$$
原 $P_0=-U_0^3$ 为单位。下文甚至不需要 $q\pm1$ 的逆，但保持已刊原图。

记
$$
g_0=(0,0,1,q),\quad
g_1=(0,A_1,r,s),\quad
g_B=(1,r,0,t),\quad g_C=(q,s,t,0),
$$
$$
D_Gv=\tau(G(\,\cdot\,,\,\cdot\,)v),\quad d=D_G\mathbf1,\quad
f=\tau(d)/2,\quad u=\tau(g_0)=b+cq.
$$
完整原多项式为
$$
P(v)=\frac12\{\tau(v^3)-3\tau(v)\tau(v^2)+2\tau(v)^3\},
\tag{2}
$$
$$
N(v)=\frac12\tau((d-f\mathbf1)v^2)
-\tau(v)\tau(dv)+f\tau(v)^2+\frac14\tau(vD_Gv).
\tag{3}
$$

三个简单／基点 mean 使用同一真实定义
$$
E_i=\tau(g_i^2)-2\tau(dg_i)-2d_i^2+4fd_i,\qquad i=0,B,C.
\tag{4}
$$
没有把双点第二行当成另一个简单点。真实最高一阶 jet 是
$$
P_1=[z]P(g_0+zg_1),
\tag{5}
$$
这里 $z$ 只是外部一阶参数。原条件为
$$
N(g_0)-\lambda P_0=0,\qquad P_1-3wP_0=0,
$$
$$
P(g_B)-h^3P_0=0,\qquad N(g_B)-\lambda h^2P_0=0.
\tag{6}
$$
最后两个就是完整单点 $P_B,N_B$，不是偶部、范数或任意替代值。

令
$$
V=(1,w,h,k),\qquad
M_1=\tau V-\lambda,\quad
M_2=\tau V^2-2\lambda^2,\quad
M_3=\tau V^3-4\lambda^3.
\tag{7}
$$
原完整梯度给 $M_1=M_2=M_3=N(V)=0$，同时保留 (4)、(6)。这些原来源均已在 U-atlas 的 (1)、(2)、(11) 登记。

## 2. h=0、k=1 的 moment 厚度必须先保

置 $\eta=\lambda-\tfrac12$。在 $h=0,k=1$ 上，先由 $M_1$ 普通线性消去
$$
w=\eta+b-\tfrac12.
$$
其余两式成为
$$
M_2=b-\tfrac12-2\eta^2,\qquad
M_3=2b-1-6\eta^2-4\eta^3,
$$
$$
M_3-2M_2=-4\lambda\eta^2.
$$
仅使用原 $\lambda$ 单位，可得精确双向理想
$$
\boxed{
(M_1,M_2,M_3)
=(b-\tfrac12,\ \lambda-\tfrac12-w,\ w^2).
}
\tag{8}
$$

先在这个原商再取 $w=0$。于是
$$
b=\lambda=\tfrac12,\qquad c=\tfrac12-a.
\tag{9}
$$
本篇先证明这个再取商的原理想为单位，最后使用 (8) 的 $w^2=0$ 有限提升回来。**不把 (8) 本身冒称约化，也不提前删掉 $w$。**

## 3. P0 单位与 NV、E0 的完整三角恢复

直接将 $g_0$ 代入 (2)，在 (9) 中有
$$
\boxed{
2P_0=acq^2\{(1+2a)q-3\}.
}
\tag{10}
$$
因为 $P_0,c,q$ 原本为单位，(10) 立即支付 $a$ 以及花括号的单位；没有使用任何新投影。

写
$$
\ell=2f,\qquad z=aq,\qquad Y=z+s.
$$
这里 $z$ 是原基点参数的乘积，与 (5) 的临时 jet 参数无关。为避免混用，后文只把 $z$ 用作 $aq$。

在 (9) 中，$V=\mathbf1-e_B$。由 (3) 的完整极化，
$$
N(V)=\frac{2f-d_B}{4}.
\tag{11}
$$
因此 $d_B=\ell$。结合 $d_B=a+r+ct$ 及定义 $\tau(d)=2f$，准确得到
$$
r=\ell-a-ct,\qquad A_1=-2c(aq+s)=-2cY.
\tag{12}
$$
注意第二式用的是原定义中的 $f$，不是另添独立 $f$ 后假设成立。

原 $E_0$ 此时完整化为
$$
E_0=2cq(z-1+\ell-d_C).
$$
只除旧单位 $2cq$，便有
$$
d_C=\ell+z-1,\qquad s=\ell-1-t/2.
\tag{13}
$$
所以在 (11)–(13) 的原商，
$$
d_1=A_1+\tfrac12 r+cs=\tfrac12 r-cs-2cz.
\tag{14}
$$
这三角运输全都双向；每条只用原值、mean 或定义的普通差商。

## 4. 真 N0 与真 P1：不倒 z−1 的两条完整关系

定义原误差的单位倍
$$
F_0=\frac{4N(g_0)-2P_0}{cq},\qquad
F_P=-\frac{2P_1}{3cq}.
\tag{15}
$$
因 $\lambda=\tfrac12,w=0$，它们正是 (6) 的基点第二值与真实最高一阶 jet。

直接按 (2)、(3) 展开，在前述原商中
$$
F_0=t+(z-1)(2\ell+4z-2)-z\{(1+2a)q-3\},
\tag{16}
$$
$$
F_P=r-(2z-1)s+2(z-1)d_1.
\tag{17}
$$
(17) 也可由未删 jet 的公式看出：
$$
P_1=\frac32\left\{\tau(g_0^2g_1)
-2u\,\tau(g_0g_1)-( \tau g_0^2-2u^2)d_1\right\}
=-\frac32cq\,F_P.
$$
这里没有独立第二行的最高值。

为显示普通返回，置
$$
d=1-a,\qquad
R_\ell=2cq(z-d)+(3-4c)z-4a,
$$
$$
L_\ell=2(z-1)\ell-R_\ell,\qquad
t_0=2c\{(1+a)q-2\}.
$$
逐项整理 (16)、(17) 有两个未取商身份
$$
\boxed{
F_P-(z-d)F_0=-zL_\ell,\qquad
F_0=(t-t_0)+L_\ell.
}
\tag{18}
$$
$z=aq$ 已付单位，所以 (18) 双向返回
$$
t=t_0,\qquad L_\ell=0,
$$
并且从未反 $z-1$。

再设
$$
K_a=(2a+1)z+1-4a.
$$
由 $Y=\ell+z-1-t/2$，完整普通恒等式为
$$
\boxed{
2(z-1)Y-zK_a
=L_\ell-(z-1)(t-t_0).
}
\tag{19}
$$
这就是之后使用的 $Y$ 关系，保留 $z-1=0$ 的全部厚度。

## 5. 两条完整简单 mean 支付 d、1+a 并恢复全部行

(4) 在同一原商中逐项为
$$
\frac{E_B}{c}
=-2\ell(q+t-1)+t^2+\{(1-4a)q+1\}t+4z-2,
\tag{20}
$$
$$
E_C=\ell(2cq+1-t)+\frac{t^2}{2}
+\left\{\frac12-\left(\frac12+a\right)q\right\}t
+4cq(z-1)-1.
\tag{21}
$$
因此完整未取商组合是
$$
\boxed{
\frac{E_B/c-2E_C}{2q}
=d(t+2-2\ell)-4cz
=-2(dY-az).
}
\tag{22}
$$

左边是原两条 mean 的普通单位倍。由于 $4cz$ 已为单位，(22) 在原商中显式支付 $d$：
$$
d^{-1}=\frac{t+2-2\ell}{4cz}.
$$
随后
$$
dY=az.
\tag{23}
$$

记
$$
e=1-2a=2c,\qquad j=1+a,\qquad R=4a^2-3a+1.
$$
将 (19) 与 (23) 作普通消元，
$$
\begin{aligned}
&d\{2(z-1)Y-zK_a\}
-2(z-1)(dY-az)\\
&\hspace{25mm}=-z\{ejz+R\}.
\end{aligned}
\tag{24}
$$
故只反已付 $z$ 后，得到
$$
ejz+R=0.
\tag{25}
$$
$e=2c$ 为旧单位；新 $j$ 的付款也有明确普通身份：
$$
R=j(4a-7)+8,\qquad
8=(ejz+R)-j(ez+4a-7).
\tag{26}
$$
所以 $j$ 在原商为单位。没有先假设 $a\ne-1$。

(12)、(13)、(18)、(23)、(25) 现在同点恢复
$$
\boxed{
\begin{aligned}
q&=-\frac{R}{aej},&
t&=-\frac da,\\
r=s&=\frac{R}{dj},&
\ell&=\frac{3a-1}{2a}+\frac{R}{dj},\\
Y&=\frac{az}{d},&
A_1&=-2cY.
\end{aligned}}
\tag{27}
$$
所有分母仅为刚由原式支付的 $a,d,e,j$ 及有理常数。

例如 $t+d/a=(t-t_0)+(ejz+R)/a$，而
$r-s=d+at$；所以 (27) 不是只给解集参数化，每条差都由显示的普通原关系返回。$s=Y-z=-ez/d$ 连同 (25) 给其显示分式，最后 $\ell=s+1+t/2$。

## 6. 完整 B 点 N/P 迫一个平方为零的偏移

保留原 $P_B=P(g_B)$、$N_B=N(g_B)$。因 $h=0$，原条件就是 $P_B=N_B=0$。

在 (11)–(14) 的原商中，直接用完整二次和三次：
$$
\boxed{
4N_B-2P_B-2\ell E_B
=2c(t+2)\{Y(t-1)+qr\}.
}
\tag{28}
$$
给出各真 trace，避免把 (28) 当成替代核：
$$
\tau(g_B^3)=a+3r+ct^3,\qquad
\tau(dg_B^2)=d_1+(a+2r)u+ct^2(Y+t/2),
$$
$$
\tau(g_BD_Gg_B)=A_1+2ct(Y+qr).
$$
由 $d_B=\ell=2f$，(3) 减去 (2) 的准确系数先给
$$
4N_B-2P_B
=2\tau(dg_B^2)-\tau(g_B^3)
+\tau(g_BD_Gg_B)+2\ell E_B.
$$
再代 $A_1=-2cY$、$s=Y-aq$ 及 $u=\tfrac12+cq$，即得到 (28)。没有丢掉 $E_B$ 的乘子。

把 (27) 代入右边：
$$
t+2=\frac{3a-1}{a},\qquad
Y(t-1)+qr=-\frac zd(1+eq),
$$
$$
1+eq=\frac{d(3a-1)}{aj}.
$$
所以 (28) 在全部已显示原关系下准确为
$$
\boxed{
4N_B-2P_B-2\ell E_B
=-\frac{ez}{a^2j}(3a-1)^2.
}
\tag{29}
$$
前面的系数为已付单位。故
$$
\boxed{(3a-1)^2=0}
\tag{30}
$$
属于同一个原商，而非只说明 $a$ 在几何点上等于 $1/3$。

## 7. 同点原 PB 为非零常数加幂零，给普通单位

在 (30) 的中心 $a=1/3$，(27) 精确为
$$
c=\frac16,\quad q=-3,\quad t=-2,\quad
r=s=\frac12,\quad A_1=\frac16,\quad
\ell=\frac12,\quad f=\frac14.
\tag{31}
$$
原 $g_B=(1,\tfrac12,0,-2)$ 有
$$
\tau(g_B)=\frac12,\qquad
\tau(g_B^2)=2,\qquad
\tau(g_B^3)=\frac12.
$$
因此原 (2) 直接给
$$
\boxed{P_B=-\frac98.}
\tag{32}
$$
这是同一个完整原 $P_B$，不是对新核的数值后选点；(31) 是 (30) 的唯一规范常数中心。

为给完全 ordinary 的厚度返回，按 (27) 定义有理函数 $P_B(a)$，取
$$
D(a)=8a^3(1-a)^3(1+a)^3,\qquad F(a)=D(a)P_B(a).
$$
(27) 表明 $F\in\mathbb Q[a]$，$D$ 是已付单位。记
$$
\varepsilon=a-\frac13,\qquad
F_*=F(1/3)=-\frac{512}{2187}\ne0,
$$
并以普通精确线性差商定义
$$
J(a)=\frac{F(a)-F_*}{a-1/3}\in\mathbb Q[a].
$$
恒有
$$
\boxed{
F_*^2=(F_*-\varepsilon J)\,D P_B+\varepsilon^2J^2.
}
\tag{33}
$$
第二项由 (29)、(30) 返回，第一项就是原 $P_B$ 的普通乘子。除非零有理数 $F_*^2$ 后，(33) 明确给单位。

这不反某个未知 $P_B$ 头，也不先把 $\varepsilon$ 置零。它利用的是原值本身的非零常数与已付平方幂零关系。

## 8. 回到原 w²=0 厚度并关闭整个交图

以上是在 (8) 的原商再取 $w=0$ 后，得到原理想为单位。每个中途新分母 $a,d,j$ 都由原关系支付；将其提升到 $w^2=0$ 商时，其逆也由同一个有限几何级数提升。

具体地，提升后的单位表达可写为
$$
1=wB+\sum_i A_iF_i
$$
模原 moment，其中 $F_i$ 为本篇实际使用的原误差。因为 $w^2=0$，
$$
\boxed{
1=(1+wB)\sum_i A_iF_i+w^2B^2.
}
\tag{34}
$$
最后一项由 (8) 返回原三 moment。所有关系都在已列原单位环中，(34) 是有限 ordinary 返回；没有用约化零集或 Nullstellensatz 代替厚度付款。

故当前原 U-atlas 中
$$
\boxed{(I_{\rm original},\,h,\,k-1)=1.}
\tag{35}
$$
交换 $B,C$ 及其真实尺度、权重，得到
$$
(I_{\rm original},\,k,\,h-1)=1.
$$

## 9. 对当前特殊 simple-B 分歧图的直接新后果

在 $Z=0,\infty,\ T=B$ 的原图，已由真实 $U$ 除子支付 $h=0$、$k$ 单位。因此 (35) 进一步支付 $k-1$ 单位。

原 moment 普通身份
$$
M_3-2M_2+M_1
=ck(k-1)^2-\lambda(2\lambda-1)^2
$$
随之支付 $2\lambda-1$ 单位；没有直接删去其零面。这个付款与此前的 $A_1,t$ 单位来源不同。

还可在同一未删原图支付 $w$。为完整列出普通来源，设
$$
A_\lambda=2\lambda^2-2\lambda+1,\qquad
B_\lambda=4\lambda^3-6\lambda^2+3\lambda-1.
$$
在 $h=0$ 上，
$$
M_2-2M_1=b+c(k-1)^2-A_\lambda,
$$
$$
M_3-3M_2+3M_1=-b+c(k-1)^3-B_\lambda.
$$
两式相加就是上述 $ck(k-1)^2$ 身份。因此在已付
$ck(k-1)\lambda(2\lambda-1)$ 的原商，三条 moment 双向恢复
$$
\boxed{
c=\frac{\lambda(2\lambda-1)^2}{k(k-1)^2},\qquad
b=A_\lambda-\frac{\lambda(2\lambda-1)^2}{k},\qquad
w=\frac{\lambda(2\lambda-1)(k-2\lambda)}{k-1}.
}
\tag{36}
$$
每条分子差都有前述 $M_i$ 的普通标签，而非分别采用三个不相容的必要值。

若另加 $w=0$，最后一式因已付系数为单位，给 $k=2\lambda$；继而前两式完整给
$$
b=c=\frac12,\qquad a=0.
$$
在这同一点，真实 $g_0=(0,0,1,q)$ 直接有
$$
2P_0=\frac{1+q^3}{2}
-\frac34(1+q)(1+q^2)+\frac14(1+q)^3=0.
$$
这与原 $P_0$ 单位形成 ordinary 单位证书：先由 (36) 的线性差商返回上述权重关系，再按真实 $P_0$ 多项式作普通除法。没有只按约化点数排除。因此
$$
\boxed{(I_{\rm original},h,w)=1
\quad\text{在当前 }k\text{ 单位图上},}
\tag{37}
$$
并由 (36) 同时支付 $k-2\lambda$。

所以本篇在当前特殊 simple-$B$ 图最终新增
$$
\boxed{k-1,\quad 2\lambda-1,\quad w,\quad k-2\lambda
\ \text{全部为原商单位}.}
\tag{38}
$$
仍可按同一原三矩写
$$
a=
\frac{\lambda(k-2\lambda)
\{2(1-\lambda)k+4\lambda-3\}}{(k-1)^2}.
$$
花括号尚未付款，不能据 (38) 把 $a$ 也当单位。全部 $a=0$ 纤维继续保留。

这不关闭整个 $h=0$ 图，也不关闭整个剩余节点图。全部真均值、原最高与第二梯度、完整同点位置和尺度条件仍然同时保留。本篇没有运行任何数学，也没有续算任何已冻结目标。
