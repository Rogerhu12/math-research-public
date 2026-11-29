# O4：原对数边界与低极 Gauss 补偿的完整函数域恒等式

日期：2026-11-29。状态：下列恒等式与极界已证明；原 $I/pI$ 共同根排除仍未完成。

本札证明原对数边界的 Cartier 恒等式和最后安全 Gauss 截断的全局补偿，但尚未把它们变成原 $I/pI$ 共同根的排除。尤其不消费已经撤回的“二平面闭包在 $\lambda=0$ 强迫本征线”，也不假设实际 $q^2$ 的剩余值为非平方。

## 1. 同一原对象

保持 R1275、R1307、R1316、R1374：
$$
p=6n+5\equiv11\pmod {12},\quad m=3n+2,\quad
B=b^3,\quad r=1-b^3,\quad A=bQ(B),\quad A_1=-Q_0.
$$
$Q$ 首一、次数 $n$，$Q_0=\binom mn$；$n$ 为奇数，$Q(1-x)=-Q(x)$。
原 Igusa 曲线和同一三次椭圆商为
$$
I:u^m=r^{n+1}A,\qquad E':b^3+z^3=1,\qquad
U=\gamma bz,\quad V=v_0(b^3-z^3),
$$
$$
E:V^2=U^3+v_0^2,\quad
\omega=dU/(2V)=\kappa_E dz/b^2=-\kappa_E db/z^2,
\quad \kappa_E^p=-\kappa_E.
$$
这里 $\gamma^3=-4v_0^2$，$\kappa_E=\gamma/(2v_0)$，$D=d/\omega$。
原标记点是 $Q'=(1,0)\mapsto Q_E=(0,v_0)$，而
$$
f_1=zA/A_1=zbQ(z^3)/Q_0,\qquad
(D^2+U/4)f_1=0,\qquad
\mathcal C(\omega/f_1^2)=-Q_0^2\omega.
$$
最后两个式子是 R1275.3–5 的完整函数域结论。

## 2. 原 $A$ 边界确为 Cartier 固定的对数微分

为避免与旧文的 $\beta_{T_A}$ 混淆，本节记
$$
\beta_{\rm bd}=\frac{u}{r}\,db.
$$
这正是形式输入 $T=A$ 的微分；不把 $A$ 添加到原实际 new 空间。
在 $I\times_bE'$ 的正规化上置 $\upsilon=u/z$。R1316.7 给
$$
\upsilon^m=A_1f_1,\qquad
\upsilon^p=A_1^2f_1^2\upsilon,\qquad
\beta_{\rm bd}=-\frac{\upsilon}{\kappa_E}\omega.
$$
因此利用 $A_1^2=Q_0^2$、$\kappa_E^{1/p}=-\kappa_E$，
$$
\mathcal C(\upsilon\omega)
=\frac{\upsilon}{A_1^2}\mathcal C(\omega/f_1^2)
=-\upsilon\omega,
\qquad
\boxed{\mathcal C(\beta_{\rm bd})=\beta_{\rm bd}.}
\tag{W1}
$$
可分拉回与 Cartier 相容且对微分单射，故 (W1) 下降到原 $I$。

它的全部极界可直接在原模型核准。每个 SS 点以 $u$ 为参数，$db$ 阶 $m-1$，故 $\beta_{\rm bd}$ 阶 $m$；每个 $r=0$ 点上 $\operatorname{ord}r=m$、$\operatorname{ord}u=n+1$、$\operatorname{ord}db=m-1$，故阶为 $n$。在原 $m$ 个无穷点，令 $t_\infty=1/b$，则
$$
u=\xi_\infty b^2+\cdots,\quad \xi_\infty^m=1,
\qquad \beta_{\rm bd}=\xi_\infty\,dt_\infty/t_\infty+\text{正则项}.
$$
所以只有这些简单极，留数均在 $\mathbf F_p$。

令 $\partial$ 是原函数域上的对偶导子，即
$$
\partial b=r/u,\qquad \beta_{\rm bd}(\partial)=1.
$$
一维 Cartier–导子恒等式
$$
((\mathcal C\theta)(\partial))^p
=\theta(\partial^p)-\partial^{p-1}(\theta(\partial))
$$
用于 (W1) 给 $\partial^p=\partial$。它在 $k(I)^p$ 上可对角化，因 $X^p-X$ 无重根，且 $\partial\ne0$，必有非零特征值 $a\in\mathbf F_p^\times$。取一个对应的函数并作 $a^{-1}$ 次幂，得到 $h\in k(I)^\times$ 满足 $\partial h=h$；所以 $\beta_{\rm bd}=dh/h$。这给全局对数性，不另选几何 Igusa 参数。

以 $1,h,\ldots,h^{p-1}$ 为 $k(I)^p$ 基，立即得到
$$
\boxed{\quad
\bigl((\mathcal C(f\beta_{\rm bd}))/\beta_{\rm bd}\bigr)^p
=f-\partial^{p-1}f.
\quad}
\tag{W2}
$$
对 $T\in\mathbf F_p[b]$ 的原实际 new 输入，这具体是
$$
\boxed{\quad
(\mathsf QT/A)^p=(1-\partial^{p-1})(T/A).
\quad}
\tag{W3}
$$
一般外部系数必须按 R1316 的相对 Frobenius 约定处理，不能把 (W3) 当成对外系数取 $p$ 次幂的线性恒等式。

## 3. 同一 ML 行的真实主部类

R1316 的核是
$$
K_\lambda=\sum_{j=2}^{n+2}c_j(\lambda)(b-1)^{-j},
\qquad c_j\in\mathbf F_p[\lambda^3].
$$
置
$$
g_\lambda=K_\lambda r/u.
$$
则原行准确为
$$
L_\lambda(T)=\operatorname{Res}_{b=1}
g_\lambda(T/A)\beta_{\rm bd}.
\tag{W4}
$$
这里仍以 R1316 的原 $b$-留数读取；在 $I$ 上可按原分歧乘数同时运输，两侧一致。
作为全局函数，$g_\lambda$ 在每个 SS 点至多是 $u^{-1}$ 的简单主部，在其余两个 CM 点有正阶，在无穷点至少一阶零。在所选 CM 点，其极阶至多 $(m+1)(n+1)$。此外
$$
g_\lambda^p\beta_{\rm bd}
=\frac{r^{4n+2}K_\lambda(b^p)}{A^2}\,db
\tag{W5}
$$
对 $\lambda\in\mathbf F_p$ 成立；形式外参数版逐系数取 $p$ 次核、保持外参数固定。
(W5) 精确复得 R1316.22，说明缺失的项是真实主部类的 Frobenius，而非可以从形式 p 曲率删除的误差。

## 4. 一个低极、实际有理的 Gauss 校正

置
$$
x=z^3=(1-V/v_0)/2,\quad h=2n+1=(p-2)/3,
$$
$$
C(x)=\sum_{j=0}^{h}c_jx^j,\qquad
c_j=\frac{(1/6)_j^2}{(2/3)_j\,j!}.
\tag{W6}
$$
所有所列分母、$c_h$ 都为单位：$2/3=4n+4$ 于剩余域，分母的首个零恰在下一项 $j=h+1$。这是原 $F$ 的最后一个安全截断，因而在原周期所需的全部 jet 与 $f_0$ 相同。$C$ 本身是 $E$ 上 $V$ 的次数 $h$ 多项式，唯一极 $O$，阶恰 $p-2$。

令
$$
\mathcal G=x(1-x)\partial_x^2+(2/3-4x/3)\partial_x-1/36.
$$
有限 Gauss 递推逐项消去，最高项给
$$
\mathcal GC=-(h+1/6)^2c_hx^h=-c_hx^h/4.
$$
同一 $E'$ 导子计算为 $(D^2+U/4)F(x)=-9U\mathcal GF$，故
$$
\boxed{\quad
(D^2+U/4)C=\frac{9c_h}{4}U x^h.
\quad}
\tag{W7}
$$
这保留原首共振源，绝不是把 $C$ 宣称为第二个全局水平解。

取原 Wronskian
$$
W=f_1DC-C Df_1,\qquad
J(x)=\int_0^x t^hQ(t)dt,\qquad
\alpha=3c_h/(4Q_0).
$$
$\deg J=m<p$，所以这是无 $p$ 分母的唯一零常数多项式原函数。由 (W7)、$D^2f_1=-Uf_1/4$，
$$
DW=(9c_h/4)f_1U x^h.
$$
又 $Dx=-3U^2/(2v_0)$、$f_1/U=Q(x)/(\gamma Q_0)$，得到
$\kappa_E W_x=-\alpha x^hQ(x)$。
这次积分没有隐藏的 $p$ 次多项式：$W$ 在所有有限点正则，$\mu_3$ 不变，$O$ 极阶至多 $3m$，故是 $V$ 的次数至多 $m<p$ 多项式。原 $Q_E$ 上 $C=1$、$f_1=0$、$Df_1=1/\kappa_E$ 锁住常数。因此
$$
\boxed{\quad
\kappa_E(f_1DC-C Df_1)=-1-\alpha J(x),
\qquad
d(C/f_1)=-\frac{1+\alpha J(x)}{\kappa_E f_1^2}\omega.
\quad}
\tag{W8}
$$
$C/f_1$ 在 $O$ 的极阶恰为 $m-1$，在 $f_1$ 的各有限零点至多简单极；可能发生的分子消去不能先排除。对 (W8) 取绝对 Cartier，还得到
$$
\boxed{\quad \mathcal C(J\omega/f_1^2)=Q_0^2\omega/\alpha.\quad}
\tag{W9}
$$
这里 $\alpha\in\mathbf F_p^\times$，$\kappa_E^{1/p}=-\kappa_E$ 的共同尺度在等式中完整抵消。

## 5. 与原 Kλ 的准确范围及尚未付清处

在 R1316.11 中可把原短 $F(r)$ 换成 (W6) 的 $C(r)$，所得 $K_\lambda$ 不变。也可以先形成真正的全局函数
$$
\widehat H_\lambda=(C-\lambda f_1)^m/(\kappa_E f_1^{m+2}),
$$
然后在所选 $Q'$ 只取原 $\mu_3$ character 的同一主部。这个过程不需要一个全局水平 $f_0$。

但是 $\widehat H_\lambda$ 在另外两个 $Q_E$ 的原像、全部有限 $f_1$ 零点以及 $O$ 的原像一般也有极。$O$ 的极阶至多 $m(m-3)$。因此不能把它直接代替 R1316 唯一单极代表并删掉这些地方。式 (W8) 把这一步的失配锁成具体的 $J$，但尚未证明这些额外项只读原 $a_1$，或只落在 $L_0,L_\lambda$ 两行。

真正任务仍是对每个 $\lambda\in\mathbf F_p^\times$，在原 $I/pI$ 而非 $I$ 的 ambient 像中排除
$$
\eta L_\lambda(\mathbb V)-\xi L_\lambda(\mathbb U)=0,
$$
并保留 $\mathscr D\mathbb V=\mathfrak t\mathcal J\mathbb U-A$ 的整首行。以上没有给新的余域块非平方性、无 inactive 性或共同根非零结论。

## 6. 原来源、先前范围与核验

本札只消费以下原来源，保持它们各自的曲线、标记与实际 new 空间：

- [R1275：原标记椭圆 Lamé 周期与有界原函数](../results/R1275-original-marked-elliptic-Lame-CM-period-and-bounded-primitive.md)，尤其 §§1–3 的 $f_1$、Cartier 与原 $\kappa_E$。
- [R1307：实际单位 Hecke–Cartier 系统与原周期理想行](../results/R1307-original-unit-Hecke-Cartier-system-and-period-ideal-rows.md)，实际 $\mathsf Q$、$-A$ 边界和真实 $I/pI$。
- [R1316：完整 Möbius 周期的全局主部及 Cartier 伴随](../results/R1316-original-Mobius-period-global-principal-parts-and-Cartier-adjoint.md)，同一 $\upsilon$、$K_\lambda$ 与相对 Frobenius。
- [R1374：原 source 的 CM 相位与完整盘轮廓](../results/R1374-original-source-CM-phase-and-complete-disc-profile.md)，原两 deck、同一 $\lambda$ 和整 $L_0$ 消去。

[R1266](../results/R1266-original-good-Gauss-resonance-and-complete-period-poles.md) 已付原 $F$ 的第一共振与周期的两层 $p$ 分母；它没有本札 (W6)–(W9) 的最后安全截断、次数小于 $p$ 的 Wronskian 原函数及其 Cartier 读数。旧 [PF cusp–Cartier note](2026-11-15-sigma-original-PF-cusp-Cartier-and-period-correction.md) 对另一 PF 方程有类似补偿机制，不能作为本札同一 $1/6$ 参数、同一标记椭圆尺度的替代来源。

root 已独立逐式核验 (W1)–(W9)，包括全部极界、原实际 $\mathsf Q$ 箭头和 $\deg W<p$ 排除隐藏 $p$ 次项。O2 窄核了对偶导子、Gauss 余项与 Wronskian 的尺度；本札证明自足，不以审计代替证明。没有执行数学程序或重跑已登记探针。
