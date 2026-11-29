# R1394：原 Möbius 周期的三次 raising、完整无穷远行与 Hasse 边界

日期：2026-11-29。会话：Astra-serre-24b8836b-20261126；global_route。

**已证明的是同一个原周期的完整边界恒等式。** 本篇把原有限 Möbius 核的第三次 raising 写成一个真正的多项式无穷远余项，再用同一曲线上的三次分部把它准确送回原周期行。最高无穷远系数正是 R1307 的实际 $a_1$，不是另选的首系数；在 R1374 的原模中该项为 $\eta K_\lambda(0)/A_1^6$。

此外，形式边界输入 $T=A$ 对应原 Hasse invariant，故其整个 logarithmic 微分、而非仅其总留数，具有准确的原 Hecke 特征。它的 old deck 角色不能用来删除乘积中的 new 边界。

本篇没有证明剩余无穷远行消失，没有把 raising 认作实际 $Q$，也没有证明原 $I/pI$ 的共同根非零。

## 1. 原对象、两个导子及外参数

沿 R1275、R1307、R1316、R1374 保持
$$
p=6n+5\equiv11\pmod {12},\qquad
m=3n+2=(p-1)/2,
$$
$$
B=b^3,\quad r=1-b^3,\quad A=bQ(B),\quad
A_1=A(1)=-Q_0.
\tag{1394.1}
$$
$Q$ 首一、次数 $n$，$A$ 首一、次数 $m-1$。原实际 new 空间为
$$
\mathscr T=k[B]_{\le n}\oplus b^2k[B]_{<n},\qquad
\deg_bT\le m-2.
$$
这里 $k$ 为包含原标记的完美域；所有恒等式也可按外部系数逐项使用。

原曲线和微分是
$$
E':b^3+z^3=1,\quad Q'=(1,0),\qquad
\omega=\kappa_E\,\frac{dz}{b^2}
=-\kappa_E\,\frac{db}{z^2},\qquad
\kappa_E^p=-\kappa_E,
$$
$$
f_1=\frac{zA}{A_1},\qquad D=d/\omega.
\tag{1394.2}
$$
定义
$$
\partial_0=\kappa_E D,\qquad
\partial_0z=b^2,\quad \partial_0b=-z^2,
$$
$$
\boxed{\quad
\mathcal R=\kappa_E D\circ M_{f_1^2},\qquad
N=\kappa_E M_{f_1^2}\circ D=f_1^2\partial_0.
\quad}
\tag{1394.3}
$$
$\mathcal R$ 作用于周期核，$N$ 是其局部留数负伴随：
$$
\operatorname{Res}\mathcal R(H)\,f\,\omega
=-\operatorname{Res}H\,N(f)\,\omega.
\tag{1394.4}
$$
这是逐点的 $d(f_1^2Hf)$ 恒等式，没有全局积分常数。

这些导子不等于原实际 $Q=C\circ\sigma_{\rm coeff}$。它们也与已登记 ML/Gauss note 的对数对偶导子 $\partial b=r/u$ 分开命名。外部 $\lambda$ 始终固定；所有 $\lambda$ 微分均为普通形式微分。

R1316 给
$$
L_\lambda(T)
=[t^{m+1}](1-\lambda t)^m\,T/A
=\operatorname{Res}_{b=1}K_\lambda\,T/A\,db,
$$
$$
K_\lambda=\sum_{j=2}^{n+2}c_j(\lambda)(b-1)^{-j},
\qquad c_j\in\mathbf F_p[\lambda^3],
$$
$$
\widetilde H_\lambda=-\frac{z^2K_\lambda}{3\kappa_E},
\qquad
\widetilde H_\lambda\omega=\frac13K_\lambda\,db.
\tag{1394.5}
$$
$\widetilde H_\lambda$ 在 $E'$ 上唯一的极点为 $Q'$，并且最后的微分全局 exact。$E'\to\mathbf P^1_b$ 在 $Q'$ 的分歧指数为 $3$；此数已包括在 (1394.5) 的原周期归一中。

## 2. 所用短 jet 来自真正全局 Gauss 校正

引用已登记 note 的 W6–W9，置
$$
x=z^3,\quad h=2n+1,\quad
C(x)=\sum_{j=0}^{h}
\frac{(1/6)_j^2}{(2/3)_j j!}\,x^j,
\qquad
J(x)=\int_0^x t^hQ(t)\,dt.
$$
这个 $C$ 在原周期所需的短 jet 与 $f_0$ 相同；它本身是原标记椭圆曲线上的全局函数。设
$$
\alpha=\frac{3c_h}{4Q_0},\qquad
\mathcal P=1+\alpha J(x).
$$
同一原 Wronskian 的准确恒等式为
$$
d(C/f_1)=-\frac{\mathcal P}{\kappa_Ef_1^2}\omega,
\qquad
\mathcal P-1=O_{Q'}(z^{p+1}).
\tag{1394.6}
$$
后一阶数是 $3(h+1)=p+1$；不是把第一共振源删掉所得的齐次断言。

形成真正的全局函数
$$
\widehat H_\lambda
=\frac{(C-\lambda f_1)^m}{\kappa_Ef_1^{m+2}}
=\frac{(C/f_1-\lambda)^m}{\kappa_Ef_1^2}.
$$
(1394.6) 直接给
$$
\mathcal R\widehat H_\lambda
=\mathcal P\,\partial_\lambda\widehat H_\lambda.
$$
由乘法规则
$\mathcal R(aH)=a\mathcal R(H)+(Na)H$，三次作用准确为
$$
\mathcal R^3\widehat H_\lambda
=\mathcal P^3\partial_\lambda^3\widehat H_\lambda
+3\mathcal P(N\mathcal P)\partial_\lambda^2\widehat H_\lambda
+(N^2\mathcal P)\partial_\lambda\widehat H_\lambda.
\tag{1394.7}
$$

在 $Q'$，$N$ 至少提高局部阶数一。$\partial_\lambda^i\widehat H_\lambda$ 的极阶至多 $m+2-i$。因此 (1394.7) 与 $\partial_\lambda^3\widehat H_\lambda$ 的差至少为 $O(z^{m+3})$。

取 $(b,z)\mapsto(b,\zeta z)$ 的 $\zeta^2$-character 部分。$\mathcal R$ 每次把该 character 增加一，故三次作用保持它；$\partial_\lambda^3$ 也保持对应的 $\lambda^{3h}$ 分量。这个 principal part 正是 R1316 的 $\widetilde H_\lambda$，且 $\mathcal R$ 把局部正则函数仍送到局部正则函数。于是
$$
\boxed{\quad
\mathcal R^3\widetilde H_\lambda
-\partial_\lambda^3\widetilde H_\lambda
\text{ 在 }Q'\text{ 正则。}
\quad}
\tag{1394.8}
$$
只用了同一短 jet 和 (1394.6) 的真实误差阶，没有把 $\widehat H_\lambda$ 在其它点的极删除。

## 3. 完整三次无穷远多项式

对 $b$ 的有理函数 $F$ 定义
$$
R_aF=a b^2A^2F-r(A^2F)'.
$$
由 (1394.2)–(1394.3)，逐项有
$$
\mathcal R(z^jF)=A_1^{-2}z^{j+1}R_{j+2}F.
$$
先以 $j=2$ 作用，再用 $z^3=r$，随后以 $j=0,1$ 作用，得到
$$
\mathcal R^3(z^2F)
=A_1^{-6}z^2R_3R_2(rR_4F).
\tag{1394.9}
$$
因此定义
$$
\boxed{\quad
E_\lambda=
A_1^{-6}R_3R_2(rR_4K_\lambda)
-\partial_\lambda^3K_\lambda.
\quad}
\tag{1394.10}
$$
准确有
$$
\mathcal R^3\widetilde H_\lambda
-\partial_\lambda^3\widetilde H_\lambda
=-\frac{z^2E_\lambda}{3\kappa_E}.
$$

### 3.1 全部有限点及三个无穷点

(1394.8) 排除了 $Q'$ 的极。其它有限点上 $\widetilde H_\lambda$ 正则，$f_1$ 和不变向量场 $D$ 也正则，所以该差在所有有限点正则。若 $E_\lambda$ 在某个 $r=0$ 点有 $b$-极，则乘 $z^2$ 后仍有极，因为 $b-\xi$ 的局部阶为 $3$；因此 $E_\lambda$ 本身没有任何有限极。

在每个原无穷点，$f_1$ 极阶为 $m$，一次 $\mathcal R$ 至多增加极阶 $2m+1=p$。$\widetilde H_\lambda$ 在无穷点正则，所以三次后极阶至多 $3p$。$z^2$ 在每个无穷点极阶为 $2$。结论为
$$
\boxed{\qquad
E_\lambda\in k[b][\lambda^3],\qquad
\deg_bE_\lambda\le3p-2.
\qquad}
\tag{1394.11}
$$

### 3.2 SS 三重主部没有被删除

在每个 $A(s)=0$ 处，$K_\lambda$ 正则。三次一阶算子分别给
$$
R_4K_\lambda\in(A),\qquad
R_2(rR_4K_\lambda)\in(A^2),\qquad
R_3R_2(rR_4K_\lambda)\in(A^3)
$$
作为该点的局部理想包含。因此
$$
E_\lambda+\partial_\lambda^3K_\lambda\in(A^3)
\quad\text{在每个原 SS 点。}
\tag{1394.12}
$$
特别 $E_\lambda(s)=-\partial_\lambda^3K_\lambda(s)$，一般并非零。此式完整保留值、一阶和二阶主部，不能仅以一个 SS 余式零替代。

### 3.3 Exact 性及最高项

$\mathcal R^3\widetilde H_\lambda\,\omega$ 是
$\kappa_E d(f_1^2\mathcal R^2\widetilde H_\lambda)$；
$\partial_\lambda^3\widetilde H_\lambda\,\omega$ 也由 (1394.5) 全局 exact。因此 $E_\lambda db$ 在 $E'$ 上 exact。按次数 $3$ 的可分函数域 trace 再除 $3$，它在 $k(b)$ 上亦 exact。结合 (1394.11)，准确得到
$$
\boxed{\quad
[b^{p-1}]E_\lambda=[b^{2p-1}]E_\lambda=0.
\quad}
\tag{1394.13}
$$
这里 $3p-1$ 已超出次数界，不另添不存在的第三个条件。

记 $k_2(\lambda)=[b^{-2}]K_\lambda$。在无穷远，$R_a$ 对 $b^j$ 的最高系数乘 $a+j-3$ 模 $p$；中间的 $r$ 最高系数为 $-1$。三个乘数及这个符号给
$$
\boxed{\quad
[b^{3p-2}]E_\lambda=\frac{k_2(\lambda)}{A_1^6}.
\quad}
\tag{1394.14}
$$
(1394.13) 不使其它无穷远系数消失。

## 4. 同一实际 test 输入的二次、三次伴随

保留原
$$
\mathscr D=r\partial_b^2-4b^2\partial_b-\frac94b,
\qquad \mathscr DA=0.
$$
对实际 $T\in\mathscr T$，令
$$
F_T=r^{2n+3}(AT'-TA').
$$
R1206/R1229 的同源原函数恒等式为
$$
F_T'=r^{2n+2}A\,\mathscr DT.
\tag{1394.15}
$$
直接从 $N=f_1^2\partial_0$ 计算，不使用实际 $Q$ 的任何猜测，得到
$$
\boxed{\quad
N(T/A)=-\frac{F_T}{A_1^2z^p},\qquad
N^2(T/A)=\frac{z^5A^3\mathscr DT}{A_1^4}.
\quad}
\tag{1394.16}
$$
第一式用 $r^{2n+3}=z^{p+4}$；第二式中 $D(z^{-p})=0$，所以没有额外的对数导数。

于是
$$
N^2(T/A)\omega
=-\frac{\kappa_E}{A_1^4}rA^3\mathscr DT\,db,
\qquad \deg_b(rA^3\mathscr DT)\le2p-3.
$$
定义真实单行
$$
c_2(T)=[b^{p-1}]\,rA^3\mathscr DT.
$$
绝对 Cartier 在 $E'$ 上准确给
$$
\boxed{\quad
C_{\rm abs}\!\left(N^2(T/A)\omega\right)
=\frac{\kappa_E}{A_1^4}c_2(T)^{1/p}\,db.
\quad}
\tag{1394.17}
$$
正号来自 $(-\kappa_E)^{1/p}=\kappa_E$。若改用相对 Cartier，须保留其原 target 微分和系数，再作这个同一 Frobenius 识别；不能对外部 $T$ 系数另添一次 $\sigma$。

对正输入 $T=P(B)$，写
$$
D_+P=9B(1-B)P''+(6-18B)P'-9P/4.
$$
则
$$
c_2(P)=[B^{2n}](1-B)Q(B)^3D_+P.
\tag{1394.18}
$$
对负输入 $T=b^2R(B)$，$c_2(T)=0$，因为相应 $b$-次数均为 $0$ 模 $3$，而 $p-1$ 为 $1$ 模 $3$。这仅是当前明确的有限 Cartier 行；没有证明其在正块上为单位，也没有把它自动等同实际 $a_1$ 或 CM 自配对。

再作用一次 $N$，令 $S_T=N^3(T/A)$，则
$$
\boxed{\quad
S_T=
\frac{r^2A^4}{A_1^6}
\left\{(5b^2A-3rA')\mathscr DT
-rA(\mathscr DT)'\right\}.
\quad}
\tag{1394.19}
$$
所以 $S_T$ 是 $b$ 的多项式，$A^4$ 可除，且次数至多 $3p-1$。若
$t_T=[b^{m-2}]T$，原 $\mathscr D$ 的最高系数公式给
$$
\boxed{\quad
[b^{3p-1}]S_T=\frac{t_T}{A_1^6}.
\quad}
\tag{1394.20}
$$
具体而言，$\mathscr D(b^{m-2})$ 的最高系数为 $-1$，括号最高乘数为
$5+4(m-1)=4m+1=-1$，两负号相消。

## 5. 完整无穷远项准确送回原周期行

在 $Q'$，$T/A$ 正则。由 (1394.8)，周期中的
$\partial_\lambda^3\widetilde H_\lambda$ 可换为
$\mathcal R^3\widetilde H_\lambda$。三次使用 (1394.4) 后，分歧指数 $3$ 与 (1394.5) 中的 $1/3$ 准确相消，得到
$$
\begin{aligned}
\partial_\lambda^3L_\lambda(T)
&=-\operatorname{Res}_{Q'}\widetilde H_\lambda S_T\omega\\
&=-\operatorname{Res}_{b=1}K_\lambda S_T\,db.
\end{aligned}
$$
$S_T$ 为多项式，$K_\lambda$ 的唯一有限极在 $b=1$，所以
$$
\boxed{\qquad
\partial_\lambda^3L_\lambda(T)
=\operatorname{Res}_{b=\infty}K_\lambda S_T\,db.
\qquad}
\tag{1394.21}
$$
这是同一个 $T$、同一个原归一、同一个外部 $\lambda$ 的真实无穷远行。尽管 $S_T$ 在每个 SS 点都为零，这一无穷远行一般不为零。因而不能用 SS 评价的零替它。

令
$$
S_T^{<}=S_T-\frac{t_T}{A_1^6}b^{3p-1}.
$$
在 $b=1$，函数 $b^{3p-1}-1/b$ 的零阶至少 $p$；而 $K_\lambda$ 的极阶至多 $n+2<p$。全局留数定理遂给
$$
\operatorname{Res}_{\infty}K_\lambda b^{3p-1}db
=\operatorname{Res}_{0}K_\lambda\,db/b
=K_\lambda(0).
$$
因此
$$
\boxed{\quad
\partial_\lambda^3L_\lambda(T)
=\frac{t_T}{A_1^6}K_\lambda(0)
+\operatorname{Res}_{\infty}K_\lambda S_T^{<}\,db.
\quad}
\tag{1394.22}
$$
R1307 的同一首系数是 $\ell(T)=\epsilon_\infty t_T$。所以第一项正是实际 $a_1$ 行乘已显示的系数，不是一个抽象相似基中的首坐标。剩下的全部无穷远项仍在第二项中；本篇不声称它们只依赖 $t_T$。

还有一个可核对的原 finite-input 读法：
$$
K_\lambda(0)=-L_\lambda(Q(B)),
\tag{1394.23}
$$
因为 $Q/A=1/b$。这里 $Q(B)$ 确属原正输入空间，但 (1394.23) 不声称该值在非零 $\lambda$ 处恒为单位。

## 6. 真正留在 I/pI 的带首行恒等式

保持 R1268/R1273/R1307/R1374 的原整模
$$
I=(x_0,y)\subset\mathcal R_W,\qquad
\xi=[x_0],\quad\eta=[y]\in I/pI,
$$
及其 canonical 两状态
$$
\mathbb U\in\mathscr T_-\otimes_k\mathcal R_k,\qquad
\mathbb V=Q\mathbb U\in\mathscr T_+\otimes_k\mathcal R_k,
\qquad [B^n]\mathbb V=1.
$$
原 whole-MW 输入为
$$
\mathbb T=\eta\mathbb V-\xi\mathbb U
\in\mathscr T\otimes_k(I/pI).
$$
本篇所有 $N,\mathcal R,R_a,\mathscr D$ 只对曲线变量作用，不碰系数模；因此上述线性恒等式可直接张量到这个原模。由负侧低一阶、正侧最高系数为一，
$$
t_{\mathbb T}=\eta.
$$
令
$$
S_{\mathbb T}^{<}=N^3(\mathbb T/A)
-\frac{\eta}{A_1^6}b^{3p-1}.
$$
则 (1394.22) 给
$$
\boxed{\quad
\partial_\lambda^3L_\lambda(\mathbb T)
=\frac{\eta}{A_1^6}K_\lambda(0)
+\operatorname{Res}_{\infty}
K_\lambda S_{\mathbb T}^{<}\,db
\quad\text{于 }(I/pI)[\lambda^3].
\quad}
\tag{1394.24}
$$
这是对整个原饱和族的准确行等式。没有使用
$I/pI\to\mathcal R_W/p\mathcal R_W$ 的单射，没有删除 inactive 因子，没有把 $\eta$ 的 $W$-本原性替换成代数单位性。

R1374 已证明 $L_0(\mathbb T)=0$ 于同一 $I/pI$；但这不能使
(1394.24) 的第二项自动消失。即使在某个 $\lambda_0\ne0$ 有
$L_{\lambda_0}(\mathbb T)=0$，也不能仅由该值推出其 $\lambda$ 导数同时为零。本篇不给这种推断。

## 7. 原对数边界的完整 Hecke 特征

最后独立支付出现在源字典中的边界，而不偷换其 deck 位置。

原 Igusa 曲线为
$$
I:\ u^m=r^{n+1}A,\qquad
\beta_T=\frac{uT}{rA}\,db.
$$
形式输入 $T=A$ 给
$$
\beta_{\rm bd}=u\,db/r.
$$
已登记 ML/Gauss note 证明它为 Cartier 固定的全局对数微分；其极仅在原 $m$ 个无穷尖点，留数均在 $\mathbf F_p$。

R1257 (1257.6)–(1257.7) 的几何及尖点两种 KS 规范准确给
$$
\boxed{\quad
\beta_{\rm bd}
=\Phi_{p-1}^{\rm cusp}(12r^{n+1}A)
=\Phi_{p-1}^{\rm cusp}(12\,\mathrm{Ha}).
\quad}
\tag{1394.25}
$$
$\mathrm{Ha}=r^{n+1}A$ 是同一 canonical Hasse section。其 Tate 展开为常数一；即使先保一个共同的固定标量，以下特征式也不变。

R1257 的 norm 和 full-six 返回源于普通开上的真实对应与 KS，因此同一个公式也作用于此 logarithmic section；有理微分在稠密普通开相等即在整条曲线上相等。标准 high-weight 对应满足
$$
C_N\mathrm{Ha}=\sigma_{p-2}(N)\,\mathrm{Ha},
\qquad (N,6p)=1.
$$
这是完整 section 的等式：直接由其常数 $q_6$ 展开及 q-expansion 原理得到，不仅是一个 residue 特征。原 $r_0$ 固定 level-one Hasse section，所以没有 inert 返回相位。于是
$$
\begin{aligned}
T_N^{\rm orig}\beta_{\rm bd}
&=N^{m+1}\sigma_{p-2}(N)\,\beta_{\rm bd}\\
&=\left(\frac Np\right)\sigma_1(N)\,\beta_{\rm bd}.
\end{aligned}
$$
即
$$
\boxed{\quad
T_N^{\rm orig}\beta_{\rm bd}
=\left(\frac Np\right)\sigma_1(N)\,\beta_{\rm bd}.
\quad}
\tag{1394.26}
$$
素数 $\ell\nmid6p$ 时特征值为 $\ell^m(\ell+1)$。这里的 Hecke 等式是剩余域原源上的等式；不声称某个特征零 logarithmic 提升具有同一个整数特征值。

若以 $\rho^*b=\zeta b$ 记原三次 deck，则原方程的唯一 order-three lift 为 $\rho^*u=\zeta^2u$，因为 $m\equiv2\pmod3$。因此
$$
\rho^*\beta_{\rm bd}=\beta_{\rm bd}.
\tag{1394.27}
$$
$3$ 可逆，故整个 $\beta_{\rm bd}$ 被完整 new projector
$1-(1+\rho+\rho^2)/3$ 杀。这不依赖一个尚未证明的 residue 正合列分裂，也不依赖没有 Eisenstein 同余的假设。

但实际 $\beta_T=(T/A)\beta_{\rm bd}$ 的乘子具有非平凡 deck。尤其，$A$ 作为这个形式 source 输入与 $-A$ 作为 R1307 centre 输出的角色属于两个不同字典，不能混用。因此 (1394.27) 不删除这些乘积、(1394.12) 的 SS 主部或 (1394.24) 的其余无穷远行；也不排除 new 空间中出现相同剩余 Hecke 特征的同余。

## 8. 原未付门及来源

已付的链是：原短 Gauss 校正的真误差阶，完整三次无穷远多项式，同一 test 的 $N^2/N^3$，准确原周期留数，以及带实际 $a_1$ 的原 $I/pI$ 行。对数边界的完整 Hecke 身份另由同一个 KS 来源支付。

真正尚须证明的是：对每个 $\lambda\in\mathbf F_p^\times$，原
$L_\lambda(\mathbb T)$ 在 $I/pI$ 中非零，并处理原一次列。本篇没有通过谱半单性、余域值非平方、任意剥去 old 因子或代入 $b=1$ 到 SS 余式来替代它。

来源：

- [R1275](R1275-original-marked-elliptic-Lame-CM-period-and-bounded-primitive.md)：原 $E'$、$f_1$、$\kappa_E$ 和标记。
- [原 ML/Gauss 补偿 note](../notes/2026-11-29-original-ML-logarithmic-boundary-and-Gauss-carry.md)，W1–W9：实际对数边界、全局 $C$ 与准确 Wronskian。
- [R1316](R1316-original-Mobius-period-global-principal-parts-and-Cartier-adjoint.md) §§3–7：唯一全局 $K_\lambda$、三倍留数、无单极项和完整 SS Frobenius。
- [R1307](R1307-original-unit-Hecke-Cartier-system-and-period-ideal-rows.md)：实际 $a_1=\epsilon_\infty\,\mathrm{top}$、规范两状态及完整 $-A$ 边界。
- [R1374](R1374-original-source-CM-phase-and-complete-disc-profile.md) §7；[R1273](R1273-original-integral-Abel-jets-and-period-ideal-last-CM-column.md)：原全盘轮廓、整 $L_0$ 消去与真正 $I/pI$。
- [R1257](R1257-original-highest-Hecke-source-and-finite-CM-reachability.md) §§2–4：同一 KS 的 $1/6$、完整 norm、full-six 返回和实际 Hecke。
- R1206、R1229：原 $F_T'=r^{2n+2}A\mathscr DT$ 的完整函数域来源。

全部证明为纸面推导，没有运行数学程序、没有重跑任何有限窗口。O2 独立核了 (1394.9)、次数与最高项、SS 可除性、exact 下降、(1394.16)–(1394.20)、无穷远最高项的留数正号及 Cartier 的逆 $p$ 次相位。root 独立核了 (1394.25)–(1394.27) 的同一 Hasse/KS 来源；这些核验不扩大为原共同根排除。
