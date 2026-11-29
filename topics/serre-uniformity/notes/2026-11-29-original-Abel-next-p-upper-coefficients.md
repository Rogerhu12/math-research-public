# O4 工作续接：原移动 Abel 向量的下一 p 层上部系数

日期：2026-11-29。会话：Astra-serre-24b8836b-20261126；global_route / root / o2_gaussian_resume。

本札保留 R1374 的原 CM 点、原有理坐标、最高实际纯型格以及 R1273 的饱和 whole-MW 模。所得新输入是同一个整 Abel 向量模 $p^2$ 的有限次数界及其完整上部系数。没有把任意模 $p$ 多项式提升冒作真实 Abel 积分，也没有宣称下一层共同零障碍已经非零。

## 1. 原移动点的实际深度

沿用
$$
p=12g-1=6n+5>37,\qquad n=2g-1,\qquad m=3n+2,\qquad a=m^2,\qquad
e_0=m(p+1),\qquad \pi_0^{e_0}=p,
$$
并记
$$
q=\frac{p+1}{3}=2n+2,\qquad \varepsilon=\pi_0^m.
$$
本札的 $q$ 是这个整数，不是 Tate 参数，也不是原算子 $\mathsf Q$。

原有理闭盘是 $a_{\rm src}=1+p^3w$。R1374 的同一整 source 完成参数满足严格等式
$$
z_{\rm CM}=\frac{a_{\rm src}-1}{\varepsilon^{3p}}
=\varepsilon^3w=\pi_0^{3m}w.
\tag{HP.1}
$$
在原 CM 尾的光滑标记点 $Q$，$z_{\rm CM}$ 与原粗尾参数
$t_D=V^3$ 的剩余切向比较是单位。R1374 §2 还已锁定二者共同的整 CM 零截面。因此可在这个光滑完成邻域选真正以该截面为零的整参数 $t$，写
$t=\rho(z_{\rm CM})$，其中 $\rho\in z_{\rm CM}R[[z_{\rm CM}]]$ 且一次系数为单位。没有允许独立的 $p$ 常数平移。

于是原移动截面 $x(w)$ 与 $c_1$ 模 $\pi_0^{3m}$ 相等。同一 Abel 点
$$
P(w)=[x(w)-c_1]
$$
属于 $\operatorname{Pic}^0$ 的深度 $3m$ 相对核。这个断言来自两实际截面的同余；不把 R1196 中固定点 $(p-1)D_0$ 的较浅深度 $m$ 偷换成 $3m$。

具体在 $Q$ 的形式圆盘与其补开集上，令 $\rho_w=t(x(w))$，则原除子线丛的交叠函数可取
$$
1-\frac{\rho_w}{t},\qquad \rho_w\in\pi_0^{3m}R\langle w\rangle.
\tag{HP.2}
$$
这是 $[x(w)-c_1]$ 的实际除子代表。固定基点项已相减，不为此移动点引入另一份固定 CM/node framing。

## 2. 真正多一个 W 数字只需有限小分母

令
$$
M=a+e_0+1=3m^2+2m+1,\qquad R_M=R/\pi_0^M.
$$
在 $R_M$ 中，$I_0=\pi_0^{3m}R_M$ 满足
$$
I_0^{m+1}=0,\qquad 3m(m+1)-M=m-1>0.
$$
由于 $m<p$，同一相对 Picard 核可使用真正的有限对数
$$
\ell_{I_0}(1+x)=\sum_{i=1}^{m}\frac{(-1)^{i+1}}i x^i.
\tag{HP.3}
$$
所有分母均为单位。它与有限 exponential 互逆，并按原 Picard 群上的 pullback、norm 及实际整 endomorphism 自然。原全局单位提升及 $H^1(\mathcal O)$ 自由性给出相对 Picard 核与 $H^1(I_0\mathcal O)$ 的无附加选择识别，正如 R1196 的同一证明。对 endomorphism 的自然性也可在普遍 nilpotent 测试环证明：次数不超过 $m<p$ 的 additive 多项式只有一次项。

将实际整 packet $E_m$ 施于此核时，先在 Picard 群上作用，再在线性 $H^1$ 中读取；不是把 $E_m$ 当作单个交叠函数的点值算子。投影后的更深理想 $\pi_0^{a-1}R_M$ 有四次幂零，其有限对数只需前三项，但这不替代 (HP.3) 的原浅层计算。

(HP.3) 同实际 $p$-adic formal logarithm 在所需精度相合。对总次数 $j\ge m+1$ 的 log 项，若 $p\nmid j$，估值至少 $3mj>M$。若 $v_p(j)=s\ge1$，则其估值至少
$$
3mp^s-e_0s.
$$
在 $s=1$ 时该数是 $4m^2+m>M$，且以后严格增加。因此没有被截掉的含 $p$ 分母项返回这份精度。

R1374/R1273 的原最高权归一使每个实际积分
$$
\mathcal H_\Omega(w)=\pi_0^{-a}\int_{c_1}^{x(w)}\Omega
$$
属于原 $W\langle w\rangle$。由于
$R\pi_0^{e_0+1}\cap W=p^2W$，读取模 $\pi_0^M$ 足以确定这一个归一标量模 $p^2$。对饱和模的整对偶逐基使用同一论证，不需嵌入 $\mathcal R/p\mathcal R$。

在 (HP.2)–(HP.3) 中，$w^j$ 的系数至少含 $\pi_0^{3mj}$；$\rho_w$ 没有常数项。故得到实际界
$$
\boxed{\qquad
\deg\bigl(\mathcal H_\Omega\bmod p^2\bigr)\le m.
\qquad}
\tag{HP.4}
$$
对 R1273 的整个实际整 Abel 向量
$$
\mathbf F(w)=\sum_{j\ge1}z_jw^j\in I\langle w\rangle,
\qquad I=(x_0,y)\subset\mathcal R,
$$
相同结论是 $z_j\in p^2I$ 对所有 $j>m$。这里的 $I$ 是原 $(M^{\rm sat})^*$，不是它在另一残余格中的像。

## 3. 为什么高列只需已经支付的旧整几何

固定 $0\le h\le n$，考虑下一层的次数
$$
i=q+h.
$$
在积分中代入 $z_{\rm CM}=\pi_0^{3m}w$ 后，为读取
$\pi_0^{a+e_0}w^i$，所需的微分 normal 准确为
$$
N_i=a+e_0-3mi=a-3mh\le a.
\tag{HP.5}
$$
因此只需 R1374 已给的整精度 $\pi_0^{a+1}$。对这份系数，旧微分或 source 的误差至少变成
$$
\pi_0^{a+1+3mi},
\qquad a+1+3mi\ge a+e_0+1=M.
\tag{HP.6}
$$
故未知下一 $p$ 层的 source、微分提升及坐标修正均不进入这些高列。特别无需把普通剩余常数的任意 $W$ 提升当作严格相位等式。

令 $k=n+1-h$。R1374 的同一个完整 normal 为
$$
N_k=(3k-1)m=a-3mh,\qquad
\Omega_S^{[N_k]}=\gamma_k(S)\,dH_k,
$$
$$
\gamma_k(S)=\frac{mc_1^{3k}}{3\tau d_k}e_{k-1}(S),\quad
d_k=km-(n+1),\quad
H_k=\frac{\Theta^{3k-3}(UV^{m-2})}{(-1)^{k-1}(3k)!/6}.
\tag{HP.7}
$$
这些仍是原 constant affine frame 上的完整层，不是假定低 CM jets 消失后才成立的首项。

## 4. 同一个 primitive 与 source 的首补项

在原 full CM 曲线上
$$
U^2=V^{p+1}+A_{\rm tail},\qquad
\Theta V=2U,\qquad\Theta U=V^p.
$$
为简写本节置 $A_t=A_{\rm tail}$，并在实际分支取
$U(Q)=\sqrt{A_t}$。设 $N=3k-3$、$d=m-2-N=3h$。逐次求导可写
$$
\Theta^N(UV^{m-2})
=\text{lead}\,V^d
 \left(1+b_N\frac{V^{p+1}}{A_t}
       +O(V^{2(p+1)})\right).
$$
从 $b_0=1/2$ 和 $\Theta=2U\partial_V$ 得准确递推
$$
b_{N+1}=\frac{d+p+1}{d}b_N+\frac12.
$$
递推只在尚有 $d>0$ 的步使用；到 $d=0$ 即停止。以 $m=-1/2$ 在 $k$ 中代入，逐步核验得到
$$
\boxed{\quad b_N=\frac3{16(d+1)}-\frac d4.\quad}
\tag{HP.8}
$$
所有出现的 $d,d+1$ 均在实际递推范围内为单位。

原 Dickson source 同时给
$$
z_{\rm CM}
=\lambda_0t_D
 \left(1-\frac3{4A_t}t_D^q+O(t_D^{2q})\right)
 \quad\bmod\pi_0^{a+1}.
\tag{HP.9}
$$
这是 R1374 的完整 $\mathcal D^3$ 再取一项：
$U+c/2=2\sqrt{A_t}(1+V^{p+1}/(4A_t)+\cdots)$，
而 $(U-c/2)^{p-1}$ 不进入这一项。

当 $h\ge1$，将 (HP.9) 反演并代入 (HP.8)，$-3h/4$ 与 source 反演的 $+3h/4$ 严格相消。因此
$$
H_k
=b_k\lambda_0^{-h}z_{\rm CM}^{h}
 \left(1+
  \frac3{16A_t(3h+1)\lambda_0^q}z_{\rm CM}^{q}
  +O(z_{\rm CM}^{2q})\right).
\tag{HP.10}
$$
这里 $b_k$ 是 R1374 (1374.18) 的原首系数，未换 primitive。

原相位仍只在剩余域中使用：
$$
\lambda_0^q=\frac{A_1^{-2}}{4A_t\,3^q}.
$$
故设
$$
\boxed{\qquad
C_{\rm high}=\frac3{16A_t\lambda_0^q}
=\frac{3^{q+1}A_1^2}{4}\in\mathbf F_p^\times.
\qquad}
\tag{HP.11}
$$
这一步保留 $c_1^{p+1}=A_1^{-2}$ 与
$\sqrt{A_t}\in\mathbf F_p$ 的原规范；没有为其另选单位。

对每个原实际纯型微分，(HP.5)–(HP.11) 给出
$$
\boxed{\qquad
\left[\frac1p[w^{q+h}]\mathcal H_\Omega\right]
=\frac{C_{\rm high}}{3h+1}
 [w^h]\overline{\mathcal H}_\Omega,\qquad 1\le h\le n.
\qquad}
\tag{HP.12}
$$
左边的除 $p$ 合法，因为旧模 $p$ 次数至多 $n$；方括号表示随后约模 $p$。$3h+1\le3n+1<p$，所以这些因子都是单位。

## 5. 顶 primitive 的真实常数与原 whole-MW 消去

$h=0$ 时必须保留 $H_{n+1}(Q)$，不能把它当作零。原值为
$$
H_{n+1}(Q)=-4\cdot2^m A_t^{(m-1)/2}.
$$
(HP.8) 在 $d=0$ 给首补项 $3V^{p+1}/(16A_t)$。虽然积分先减去这个真实常数，其首补项仍贡献下一层 $w^q$。直接用 (HP.7) 算得
$$
\gamma_{n+1}(S)H_{n+1}(Q)
=-\frac{4\beta_0^{m+1}}{3\tau A_t}\,e_n(S).
\tag{HP.13}
$$
对原返回 $S=-3\gamma^2\mathscr DT$，
$e_n(\mathscr DT)=-(m+1)(m+2)L_0(T)$，所以
$$
\gamma_{n+1}(S)H_{n+1}(Q)
=C_{\rm CM}L_0(T),\qquad
C_{\rm CM}=-\frac{3\gamma^2\beta_0^{m+1}}{\tau A_t}.
$$
从而 ambient 的这一列准确为
$$
\left[\frac1p[w^q]\mathcal H_{\Omega_T}\right]
=C_{\rm high}C_{\rm CM}L_0(T).
\tag{HP.14}
$$

现在才限制到原饱和 whole-MW 模。R1374 (1374.26a) 已在真正的 $I/pI$ 内以整恒等式
$yx_0-x_0y=0$ 证明 $L_0(\mathbb T)=0$。所以 (HP.12)–(HP.14) 给出
$$
\boxed{\quad
[z_q/p]=0,\qquad
[z_{q+h}/p]=\frac{C_{\rm high}}{3h+1}[z_h]
 \quad(1\le h\le n)
\quad\text{于 }I/pI.
\quad}
\tag{HP.15}
$$
其中每个 $z_{q+h}\in pI$，而 $z_q\in p^2I$。没有用
$I/pI\hookrightarrow\mathcal R/p\mathcal R$，也没有删除 inactive 因子。

同一实际 $W$-格中，两个具有相同模 $p$ 类的微分提升相差 $p$ 倍原格元素；后者的旧模 $p$ Abel 多项式次数仍至多 $n$，所以高列再除 $p$ 后不变。更一般的 ambient 行提升必须先在原全格上同余，才能按 R1273 限制成 $pI$；不对仅在未饱和子模中同余的提升作此声明。

## 6. 同一非约化有限角还杀掉中间一整段

这里继续读取真正的次数
$$
n+2\le i\le2n+1=q-1,\qquad
k=m+1-i,\qquad n+2\le k\le2n+1.
$$
所需 normal 是
$$
N_i=a+e_0-3mi=(3k-1)m<mp.
\tag{HP.16}
$$
R1374 的 source 精度在此可直接用原式提高到模 $\pi_0^{mp}$：其 $pR_{\rm src}$ 项有阶 $e_0>mp$；同一个零截面保证 fine 参数之差从 $u_{\rm src}^2$ 开始，除原 $\varepsilon^{3p}$ 后在 $z_{\rm CM}$ 中最早带 $\varepsilon^p=\pi_0^{mp}$；coarse 的下一立方项更深。这些只是原整式的估值，不将临界的 $\pi_0^{mp}$ 项本身删去。因此它们均不能进入 (HP.16)。

R1202 §4 已把同一实际最高角色的每个尾 normal $<e_0$，包括全部低 pole 和 holomorphic 自由项，放入完整
$$
M_{3k-1}
=\operatorname{Sym}^{3k(p-1)-2}(k^2)\otimes\det^{1-m}.
$$
R1211 已证明这个范围不依赖两个 new deck 的选择。由
$3k-1\le p-3$ 和 R1202 (1202.9)，其 $E_m$ 角严格是一维。

这个实际角中有非零参考微分
$\Theta^{3k-2}(UV^{m-2})\eta$。起始的 $d(UV^{m-2})$ 是 R1197 的原 $E_m$ 向量，而 $\Theta$ 与同一个有限 level 作用交换。在两个无穷分支上，初函数的 $V$ 次数是 $p-2$，每次求导首系数乘
$2(p-2+jm)$。模 $p$ 首次零发生在 $j=p-4$；这里求导总数
$3k-2\le p-4$，尚未经过这一步。因此参考确非零，且最高 pole 的归一阶乘 $(3k)!\le(p-2)!$ 也是单位。故任意实际这一 normal 必为某个标量乘 $dH_k$，不靠最高 pole 单独猜其余低项。

现在只需核这个参考在 $Q$ 的真实 Taylor 槽。把
$\Theta^r(UV^{m-2})$ 展成
$V^{m-2-r+j(p+1)}$ 的级数。其 $j=0$ 槽在 $r=m-1$ 消失；此时 $j=1$ 槽若非零，其幂恰是 $V^p$，下一次求导也严格为零。$U$ 的高项只提高 $j$，所以在所有 $r\ge m$，$j=0,1$ 两槽都为零。

本处 $r=3k-3\ge m+1$。若记 $h=n+1-k<0$，则 $H_k$ 的第一可能粗参数幂是 $t_D^{h+2q}$，而当前目标次数是
$i=h+q$。于是 $[z_{\rm CM}^{\,i}]H_k=0$；source 的首补项只升次数，不能恢复这一槽。此读取还满足 $3i\le p-2$，所以 primitive 的 $p$ 次函数歧义也不能进入。

得到同一实际整族的新消失：
$$
\boxed{\qquad
z_i\in p^2I\quad(n+2\le i\le2n+1).
\qquad}
\tag{HP.17}
$$
连同 (HP.15)，实际中段 $n+2\le i\le q$ 全部在模 $p^2$ 消失。

临界 $i=n+1$ 恰给 normal $mp$，其完整有限角已是两维。下一小节把该处 source 精度独立补足，但这不确定二维实际微分的系数。本札明确保留该列，不把 $\Theta$ 延至其消失以后。

### 6.1 原整 CM 稳定子将 source 精度提高到模 p

这里使用的稳定子必须来自原椭圆模对象。R376 (376.1)、(376.12) 将原曲线定义为同一个
$X_{\rm ns}^+(p)\times_{\mathbf P^1_j}\mathbf P^1_a$
的正规化，其中
$$
j=6912a^3(1-a^3).
$$
R376 §2、(376.14) 及 R1207 §2 已付：在 $a=1$ 的实际六标记支，整 CM 椭圆曲线的有效 $\mu_3$ 自同构所运输的全六标记，仍在原图子群 $H_6$ 的同一轨；并且 $dj/da=-20736$ 是单位。

R1021 §1 的真实右作用为
$$
(X,\iota,\phi)\cdot(g,b)
=(X,\iota\circ b,\phi\circ g).
$$
当 framing 元素来自上述同一个椭圆 CM 自同构时，忘掉 framing 和水平标记后，底下的椭圆对象保持不变，故其 $j$ 严格固定。这里仅对这个几何 $\mu_3$ 作此声明，不对全部形式群 framing 元素作同一声明。原 $H_6$ 标记运输把作用留在 $a=1$ 的同一完成支；而该支上 $a$ 是 $W[[j]]$ 内满足 $a(0)=1$ 的唯一形式根。因此实际稳定子严格固定 $a$。这先支付了模对象箭头，没有从 $v_{\rm src}^3=1-a^3$ 反猜作用。

原 $u_{\rm src}$ 也有严格的字符等式。R1021 §4 及 R1374 §2 所选的 source tame eigenparameter 正是原 framing 群的 Reynolds 选择：若 $e=p^2-1$，可将其选择写作
$$
u_{\rm src}=e^{-1}\sum_{\zeta\in\mu_e}
 \zeta^{p-1}g_\zeta(v_{\rm test}),
\qquad
g_\xi(u_{\rm src})=\xi^{1-p}u_{\rm src},
\tag{HP.18}
$$
其中 $v_{\rm test}$ 为原源完成环的同切向参数，一次系数为单位。换求和指标即给右边的严格等式。R1374 (1374.8) 的齐次次数与
$u_{\rm src}=\varepsilon^p(d_0\mathcal D+pR_{\rm src})$
正是使用这个精确 eigenparameter；这里没有将它换成仅切向相同的新坐标。

限制到原几何 $\mu_3$，记该非平凡字符为 $\chi$。R1374 已付 $u_{\rm src}$ 与 $v_{\rm src}$ 共同以原整 CM 截面为零。由 $a$ 固定及
$v_{\rm src}^3=1-a^3$，在整环 $W[[u_{\rm src}]]$ 中
$g(v_{\rm src})/v_{\rm src}$ 的三次方为一，故它是一个常数三次单位根；首项锁定该常数为 $\chi$。于是与 (HP.18) 逐幂比较得
$$
v_{\rm src}
=\kappa u_{\rm src}
 +\kappa_4u_{\rm src}^4
 +\kappa_7u_{\rm src}^7+\cdots,
\qquad\kappa\in W^\times.
\tag{HP.19}
$$
只有 $1\bmod3$ 次数出现，原二次、三次项严格为零。

再代入 R1374 的原 source 整式和
$a=(1-v_{\rm src}^3)^{1/3}$，得到同一 affine CM 邻域中
$$
z_{\rm CM}
=-\frac{d^3}{3}\mathcal D^3
 +pR_1+\varepsilon^{3p}R_2,
\qquad R_1,R_2\text{ 整}.
\tag{HP.20}
$$
第二项包含原 eigenparameter 的 $pR_{\rm src}$；第三项同时容纳 (HP.19) 的首高项和 coarse 二次立方项。由于 $3p>p+1$ 且 $\varepsilon^{p+1}=p$，最后一项也含 $p$。所以
$$
\boxed{\qquad
z_{\rm CM}=-d^3\mathcal D^3/3\quad\bmod p
\qquad}
\tag{HP.21}
$$
在整个原非约化 affine 邻域成立。$d$ 仍按原剩余首系数及相容提升使用；不要求任意提升满足额外的严格相位恒等式。

特别 normal $mp<e_0$ 已不再带上述 source 歧义。不过 R1202 对应的 $M_p$ 的 $E_m$ 角有两维，真实 $\Omega$ 在这两条线上的系数尚未计算；(HP.21) 不给其消失，也不把临界 $z_{n+1}/p$ 设为零。

## 7. 此结果仍没有确定的输入

(HP.4)、(HP.15) 只计算了实际下一层的上部，并没有把整向量 $\mathbf F(w)$ 换成一个自行挑选的提升。次数 $1,\ldots,n+1$ 的下一 $p$ 数字仍保留原实际系数。尤其临界 $n+1$ 列没有被本札的一维角论证消去。

若 $w_0\in\mathbf F_p^\times$ 是首层共同根，真正要读的是
$\mathbf F(\widehat w_0)/p$ 在原 $I/pI$ 中的值，以及它相对
$\overline{\mathbf F}'(w_0)$ 的商类；本札只给这个值的完整高次数贡献。未知低列可能与它相消。因此尚未得到共同根排除或非零 Hensel 障碍，也没有把抽象一阶提升条件作为新的完成结论。

## 去重与核验

R705 支付另一最低型的高 Abel blocks 与估值，没有读取本札的最高型饱和整族。R1166 §§15–16 的整兼容 Miller/有序 primitive 支付另一个 coefficient cone 的全部高层；R1167–R1168 读取其第一层，包含必要 $\gamma_p$ carry。这里使用的是 R1196 的原 relative Picard、R1374 的实际 source/完整 normal 和 R1273 的同一饱和整对偶。

root 已逐节亲读 R1374、R1196 §§1–4、R1197 §§3–4、R1202、R1211、R1021 §§1、4、R1207 及 R376 §2，并独立纸核下述估值、递推、顶常数及 source 角色；只消费 R376 更正明确保留的模对象局部几何。

O2 已窄核 $M$、深度对数的截断/自然性及 (HP.8)–(HP.11) 的递推和全部相位常数，并核过 §6 的 $V^p$ 消失、无穷首系数、原 primitive 小槽及 source 精度；实际完整有限角直接消费已亲读的 R1202/R1211。§6.1 的同一模对象稳定子与 source 严格字符已对照 R376 §2、R1021 §1/§4、R1207 §2 和 R1374 §2；O2 另窄核了忘标后的 $j$、隐函数 $a$ 与 $v$ 的字符推导。全文无数学程序执行。


## R1423 接续：临界列已经准确读取

[R1423](../results/R1423-original-pure-cuspidal-critical-normal-and-next-p-Abel-column.md)由原纯 \(V_m\) 格约化排除 \(M_p\) 临界低极线；再对实际 source 作 tame Reynolds 下降，核共同 CM 常数和算术字符，证明第一 p 位坐标差只修改旧 \(1,\ldots,n\) 列。因而同一个实际 \([z_{n+1}/p]\) 在 \(I/pI\) 已给为原整体单位乘 \(((\mathsf Q-1)\mathbb T)(1)\)。

本札 HP.4、HP.15、HP.17 的次数、上部与中段消失不变。未确定的低列现为 \(1,\ldots,n\)；共同根处的完整下一层值及其相对导数线的商类仍须读取，不能仅凭临界列公式宣布非零。
