# R150：混合相邻两缺边面的四条原 mean 单位返回

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（Asia/Taipei）。

**状态：已证明。** 在零点恰邻 $A,B,C$ 且 $m\ne0$ 的完整原分支中，

$$
G_{AB}=G_{AD}=0
\tag{1}
$$

的原闭面为单位理想。交换零点的三个邻居 $A,B,C$，得到全部六个混合相邻两缺边面：共同顶点是零点邻居，而两条缺边中恰有一条连接唯一非邻居 $D$。

这是前稿没有覆盖的图轨道。证明不把 (1) 置换成 $G_{AB}=G_{AC}=0$，不把 $D$ 的活动两邻结构当成零点两邻结构，也不借已经刊出的不同轨道结论。新的核心是四条原 mean 的一个短恒等链；三角形的第三边无需为单位，且全部半权厚度都保留。没有执行数学计算。

## 1. 同一原模型

保留[三邻非零矩完整碰撞面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-nonzero-moment-equal-neighbor-face-is-empty.md)的所有原定义：

$$
a,b,c,d,U_A,U_B,U_C,m\ \text{为单位},\qquad
U_D=0,\qquad a+b+c+d=1.
\tag{2}
$$

原活动 Gram 为对称零对角矩阵 $G$。置

$$
\mathsf D=G\operatorname{diag}(a,b,c,d),\quad
\mathbf d=\mathsf D1,\quad
F=\frac12\sum_i a_i\mathbf d_i,\quad
\mathbf e_i=\sum_j a_jG_{ij}^2.
$$

四条原 mean 为

$$
E_i=\mathbf e_i-2(\mathsf D\mathbf d)_i
-2\mathbf d_i^2+4F\mathbf d_i.
\tag{3}
$$

原最高节点值在仅有一个活动邻居的活动行上，是

$$
\mathcal C_i=\gamma(a_j)G_{ij}^3+U_i^3,\qquad
\gamma(z)=z(z-\tfrac12)(z-1).
\tag{4}
$$

这些是[原五点梯度字典](R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md)中的同一原来源。

## 2. 一个保持全部四条 mean 的代数引理

本节的字母暂用于抽象重标的四个活动点。设

$$
G=
\begin{pmatrix}
0&0&0&1\\
0&0&e&f\\
0&e&0&h\\
1&f&h&0
\end{pmatrix},\qquad a+b+c+d=1.
\tag{5}
$$

只要求

$$
b,c,d,f,h,\quad R:=1-2d
\quad\text{为单位}.
\tag{6}
$$

不要求 $e$ 为单位，也不要求 $a-1/2$、$b-1/2$、$c-1/2$ 为单位。结论是四条 (3) 的原商为零。

令

$$
s=a+bf+ch,\qquad z=s-\frac12,\qquad F=ds+bce.
\tag{7}
$$

由 (3)，原 $E_A$ 为

$$
E_A=d\bigl[R(1-2s)+4bce\bigr].
$$

因此在 $E_A=0$ 的原商中，

$$
\boxed{2bce=Rz,\qquad 4F-2s=-R.}
\tag{8}
$$

再置

$$
\Delta=(1-2b-2c)R+4bc,\qquad
k=\frac{\Delta}{4bcd}.
\tag{9}
$$

直接展开原 (3)，并仅使用 (8)，得到

$$
\boxed{
\frac{bE_B}{Rd}
=bf(f-1)+z(1-h-2f)+kz^2,
}
\tag{10}
$$

$$
\boxed{
\frac{cE_C}{Rd}
=ch(h-1)+z(1-f-2h)+kz^2,
}
\tag{11}
$$

$$
\boxed{
\frac{E_D}{R}
=bf(f-1)+ch(h-1)-z(f+h).
}
\tag{12}
$$

为明确真实来源，(10) 的展开在 (8) 后为

$$
E_B=Rd\,f(f-1)
+ce\bigl[(1-2b-2c)e+2d(1-h-2f)+2z\bigr].
$$

将 $ce=Rz/(2b)$ 代入并乘以 $b/(Rd)$，$z^2$ 项恰为 $\Delta/(4bcd)$，即 (10) 的系数。式 (11) 交换 $B,C$ 得到；式 (12) 来自

$$
E_D
=R(a+bf^2+ch^2)-2bce(f+h)-2s^2+4Fs.
$$

因此 (10)–(12) 都是原 mean 的普通组合，没有另换一个方程组。

### 2.1 三条 mean 的线性组合

用 (12) 加上 (10) 减去 (11)，在四条 mean 的原商中得到

$$
2f\,[b(f-1)-z]=0.
$$

交换 $B,C$ 得

$$
2h\,[c(h-1)-z]=0.
$$

$f,h$ 都是 (6) 的单位，故

$$
\boxed{z=b(f-1)=c(h-1).}
\tag{13}
$$

由 $bf=b+z$、$ch=c+z$ 及总权关系，

$$
s=a+b+c+2z=1-d+2z.
$$

结合 $z=s-1/2$，得到

$$
\boxed{z=d-\frac12=-\frac R2.}
\tag{14}
$$

所以 $z$ 也是已支付的单位。

将 (13) 代回 (10)，有

$$
z(1-f-h+kz)=0,
$$

因此

$$
kz=f+h-1.
\tag{15}
$$

### 2.2 最后一个普通单位

用 (9)、(13)–(14) 展开 (15) 的分子，得到准确身份

$$
\begin{aligned}
4bcd\,[kz-(f+h-1)]
&=\Delta z-4bcd(f+h-1)\\
&=-2(z+b)(z+c).
\end{aligned}
\tag{16}
$$

这里仅使用 $R=-2z$、$d=z+1/2$ 以及
$f+h-1=1+z/b+z/c$。

于是 $(z+b)(z+c)=0$。但由 (13)，

$$
z+b=bf,\qquad z+c=ch,
$$

两者都是 (6) 中旧单位的乘积。所以 (16) 直接返还 $1$。

这完成引理。证明是局部化环中的有限组合，不依赖商约化，不分支删除半权，也不需要对三角形的第三边 $e$ 取逆。

## 3. 对漏掉混合图的原单位支付

现在返回 (1) 的原标号。活动 $A$ 行只有 $C$ 一个可能的活动邻居，而 $U_A$ 是旧单位。原 (4) 为

$$
\mathcal C_A=\gamma(c)G_{AC}^3+U_A^3=0.
\tag{17}
$$

因此 $G_{AC}$ 与 $\gamma(c)$ 都在整个 (1) 的原商中为单位。特别，

$$
G_{AC},\qquad 1-2c
\quad\text{为真单位}.
\tag{18}
$$

这一步没有假定 $c$ 偏离半权；它由原 $U_A^3$ 单位直接支付该偏离。

另一方面，[三对相对零边面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-nonzero-moment-opposite-zero-edge-faces-are-empty.md)已经在完整原商中支付

$$
(G_{AD},G_{BC})=(1),\qquad
(G_{AB},G_{CD})=(1).
$$

所以在 (1) 上，

$$
\boxed{G_{BC},\quad G_{CD}\quad\text{均为真单位}.}
\tag{19}
$$

不需要先支付 $G_{BD}$ 为单位。

将全部原 $G,U$ 除以 $G_{AC}$，再按

$$
(A',B',C',D')=(A,B,D,C)
$$

重标四个活动点。对应引理 (5) 的参数为

$$
(a',b',c',d')=(a,b,d,c),
$$

$$
e'=\frac{G_{BD}}{G_{AC}},\qquad
f'=\frac{G_{BC}}{G_{AC}},\qquad
h'=\frac{G_{CD}}{G_{AC}}.
\tag{20}
$$

由 (2)、(18)–(19)，(20) 满足引理全部单位假设：

$$
b',c',d',f',h',1-2d'\quad\text{都是单位}.
$$

$e'$ 可以为零。原四条 mean 经过同一个单位缩放及重标，正是引理中的四条式子。因此引理的普通单位返回证明

$$
\boxed{I+(G_{AB},G_{AD})=(1).}
\tag{21}
$$

所有除法均已由原 (17) 或先前相对零边的普通证书支付。

## 4. 全六个混合面及准确余图

只交换零点的三个邻居 $A,B,C$，(21) 给以下六个普通单位理想：

$$
\begin{gathered}
(G_{AB},G_{AD})=(1),\qquad
(G_{AC},G_{AD})=(1),\\
(G_{AB},G_{BD})=(1),\qquad
(G_{BC},G_{BD})=(1),\\
(G_{AC},G_{CD})=(1),\qquad
(G_{BC},G_{CD})=(1).
\end{gathered}
\tag{22}
$$

每一对中恰有一条缺边连接 $D$，共同顶点属于 $A,B,C$。这是本篇真正新增的混合轨道范围。

结合已经证明的邻居三角内两缺边面、相对两缺边面，以及完整五点无活动叶结论，三邻 $m\ne0$ 分支的约化复点现在只可能具有

$$
\boxed{K_4\quad\text{或}\quad K_4\setminus\{\text{一条边}\}}
\tag{23}
$$

作为活动四点子图。这里 (23) 从本篇 (22) 起才获得所缺的来源；先前仅有 $AB=AC=0$ 及 $A,B,C$ 置换时，不能推出 (23)。

本篇没有排除 (23) 的两个剩余图型。原 $AD=0$ 全图横截与恢复可以继续用于其中连接 $D$ 的一缺边型；$AB=0$ 的另一一缺边轨道也仍须保全部原方程。所有物理位置、完整 $H$／最高多项式和原秩条件不变，普通 Hilbert 不变子空间问题仍未完成。
