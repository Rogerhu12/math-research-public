# R150：严格总和二共同 RNC 头层的二次两根分离、实际 i 一次恢复及两个完整纯位置来源

AI-assisted research note — 2026-12-01 UTC.

性质：完整纯数学推导；没有执行、导入、AST、pilot 或重播数学程序。

## 1. 准确原范围与新增结论

仍只在严格总和二、唯一二加二四邻、指定 i 的 Ui=2m 补面工作。
原理想为
$$
\mathfrak J=I+(p)+(\ell_{ab}:0\le a<b\le4).
\tag{1}
$$
I 含全部实际 P/H、四 mean、真实 K/Gamma/query/self 与尺度定义。
原二十八余式呈示中的 FbarZ 始终保留。

所接来源是：

- 4244 完整实际 rest pencil 与尺度：
  a02e6861c63883f962f72029da60f17d1b73de73。
- 4246 全四方向 Hankel、方向递推、实际 i 二次：
  970a697d9ae38526a8b846e7793d620ea2894b2f。
- 4248 rho-nu 付款、真实四次和全三 rest 根：
  0b194b04e817516b93cac9265ffe626e4698aa9f。
- 4268/4270 的 j 单位及 a1 普通为零：
  9fae74671de22a3741acd6f8394f89d8a4f8522d、
  a56fa8f4bc463491185bfe721d441c932c3670dd。
- 4274 同点四实际 K、全 P/H/四 mean：
  74ffa8f0790dc3e94021f552ab2a7d62a4de7994。
- 4275 完整四加一射影 Hankel 方案长度 48：
  50ac4c2c0aa2778eecbfdc6286973666e66e127e，
  主提交 1aac51dd9bb0084a977baa240375d8e270588dd8。

因此下文使用 a1=0 的每一步都在整个 (1) 上有普通来源；
不再把它作为尚未付款的附加条件。

本篇证明：

1. 方向二次的两个根在真实物理商上普通分离。
2. 原 h/k 比值先在纯 (w,nu) 底环恢复；
   分母直接来自实际 k(xi) 和方向递推，不倒未知范数。
3. 四点矩插值分子的一次余式头 C1 成为普通单位，
   实际 i 点由 xi=-C0/C1 一次恢复。
4. 两个明确的纯 (w,nu) 来源与原六矩保完整双向。
   它们不是从一条二次扩张等式拆出的两个无来源系数。
5. 同 4275 的固定公共尺度 Artin 纤维界可由 3456 收为 1728。

不预称两个纯基来源非零、独立，或已将原图排空。
本篇没有运行新的有限代数计算，也不重跑任何旧 FIRST。

## 2. 原帧、完整四子式底环与六个真实矩

采用同一个实际帧
$$
M_w=\begin{pmatrix}w&-1\\1&0\end{pmatrix},\qquad
K=S_5(M_w)^tK_0S_5(M_w),
$$
$$
K_0=
\begin{pmatrix}
0&0&0&0&5&-1\\
0&0&0&-32&5&-1\\
0&0&54&-4&5&0\\
0&-32&-4&-8&0&0\\
5&5&5&0&0&0\\
-1&-1&0&0&0&0
\end{pmatrix}.
\tag{2}
$$
系数基为 (1,T,...,T^5) 的升幂基，不补二项式因子。
marked 点送新无穷端，四个活动点在该帧有限。
它们的原齐次坐标为 (w x-1:x)，所以 x=0 完整保留。

定义
$$
k(T)=K(e_5,v(T)),\quad h(T)=K(e_4,v(T)),\quad
v(T)=(1,T,\ldots,T^5)^t,
$$
$$
k_2=w(12-6w-2w^2),\quad
k_3=w^2(w-2)(w+6),\quad [T^4]h=-2k_3.
\tag{3}
$$
w、k3 及另一 primitive 整层的处理沿 4246/4248 的原单位见证。
本篇不由“有限坐标”反任何活动坐标。

用下标 r 表示六个矩坐标，置
$$
b=K^{-1}(e_1+\nu e_0),\quad
n^{(0)}=K^{-1}e_0,\quad
n_\rho=b+(\rho-\nu)n^{(0)}.
\tag{4}
$$
b 不是同块活动标号 b 的权，也不是查询多项式 b(z)。

4275 的常数底环是全部四个实际三阶 Hankel 子式的仿射商
$$
A_H=\mathbb Q[w,\nu]/(M_{012},M_{013},M_{023},M_{123}),
\tag{5}
$$
其中四个子式来自
$$
K_0^{-1}\operatorname{coef}\bigl((T-w)^4-\nu(T-w)^5\bigr).
$$
它是完整长度 48 射影方案的开部，故 QQ 长度不超过 48。
使用全部四个子式，既不改成一个选定子式，也不以旧 Sylvester 包替代 (5)。

由实际方向 B=d1 b、d1 的旧付款和坐标运输，
在当前帧可定义
$$
\Delta=b_0b_2-b_1^2,\qquad
S=\frac{b_0b_3-b_1b_2}{\Delta},\qquad
P=\frac{b_1b_3-b_2^2}{\Delta},
$$
$$
Q(T)=T^2-ST+P,\qquad
e_r=b_{r+2}-Sb_{r+1}+Pb_r,\quad 0\le r\le3.
\tag{6}
$$
Delta 是 4246 的 DeltaB/d1²，已有普通单位。
四条 er 的原来源由同一全四子式/递推桥返回。
这里只在实际已付 Delta 支持上解释这些有理式。

实际 i 坐标记 xi。原来源给
$$
e_Q=Q(\xi)\in\mathfrak J,\qquad
\Gamma_i k(\xi)=2+\epsilon_{Ui}-\epsilon_{5i}.
\tag{7}
$$
Gamma_i 是实际旧单位。
因此 k(xi) 的普通逆可取 Gamma_i/2，逆误差正是
(epsilonUi-epsilon5i)/2。

三个实际 rest 点 x_b,x_c,x_d 与全部两两点差、Gamma 和 c_j 均为旧单位支撑。
保完整六矩误差
$$
e_{\rho,r}=(n_\rho)_r-\sum_{j=b,c,d}c_jx_j^r,
\qquad 0\le r\le5.
\tag{8}
$$
它们是 4244/4248 的真实 pencil/K/幅度来源。
本篇会显式使用第 3、4、5 矩；不把它们当成前三矩恢复后的自动条件。

## 3. 首一短除及全部递推费用

对任意 deg F<=5，按同一个首一 Q 作字面短除
$$
F(T)=Q(T)q_F(T)+r_{F,0}+r_{F,1}T.
$$
记
$$
\mathcal B(F)=\sum_{r=0}^5[T^r]F\,b_r,\qquad
\mathcal E_b(F)=\sum_{j=0}^3[T^j]q_F\,e_j.
$$
则在未取任何递推商时有
$$
\boxed{\mathcal B(F)=b_0r_{F,0}+b_1r_{F,1}+\mathcal E_b(F).}
\tag{9}
$$
短除只用首一 Q，不倒其判别式。

令
$$
h=Qq_h+h_0+h_1T,\qquad k=Qq_k+k_0+k_1T,
$$
$$
L_h=b_0h_0+b_1h_1,\qquad L_k=b_0k_0+b_1k_1.
$$
真实 K 对称且 Kb=e1+nu e0，所以
$$
\mathcal B(h)=\mathcal B(k)=0,\qquad
L_h=-\mathcal E_b(h),\quad L_k=-\mathcal E_b(k).
\tag{10}
$$
若 K、b 暂独立，则前两个零保留为
(e4)^t(Kb-e1-nu e0)、(e5)^t(Kb-e1-nu e0)，并加真实 K 定义差。
不在未替换的 K 上把它们免费置零。

对任一一次式 r0+r1T，设
$$
L_r=b_0r_0+b_1r_1,\qquad
\eta_r=\frac{b_2r_1+b_1r_0}{\Delta}.
$$
由 Delta 的字面定义，直接展开得
$$
\boxed{
r_0+r_1T=\eta_r(-b_1+b_0T)
+\frac{L_r}{\Delta}(b_2-b_1T).}
\tag{11}
$$
故 h、k 的两个余式比例不是新独立约束：
它们在原方向递推商中已经属于同一个 primitive 线性核。
例如 h1 k0-h0 k1 由 Lh、Lk 和
1=(b2/Delta)b0-(b1/Delta)b1 普通返回。
本篇不把这个自动行计作新增纯位置源。

## 4. eta_k 的实际普通付款与纯位置 fi

令
$$
\xi'=S-\xi,\qquad u_\xi=b_1-\xi b_0,\quad u_{\xi'}=b_1-\xi'b_0.
$$
不先反 xi'-xi。
字面乘法为
$$
\boxed{
u_\xi u_{\xi'}=-\Delta+b_0e_0-b_0^2e_Q.}
\tag{12}
$$
因此
$$
u_\xi^\#=-u_{\xi'}/\Delta,\qquad
u_\xi u_\xi^\#-1=(-b_0e_0+b_0^2e_Q)/\Delta.
\tag{13}
$$
两个 u 都在整 J 上普通为单位，全部根与 nil 保留。

取 (11) 的 eta_h、eta_k。
在实际 i 点有完整恒等式
$$
k(\xi)=-\eta_k u_\xi+E_k,\qquad
E_k=e_Qq_k(\xi)+\frac{L_k}{\Delta}(b_2-b_1\xi).
\tag{14}
$$
令 kxi#=Gamma_i/2。
则 eta_k 的普通逆见证可取
$$
\eta_k^\#=-u_\xi k_\xi^\#,
$$
$$
\boxed{
\eta_k\eta_k^\#-1=
(k(\xi)k_\xi^\#-1)-E_k k_\xi^\#.}
\tag{15}
$$
只用了 (7)、(10)、实际 Delta 和 u。
没有倒入 k 在自由二次代数上的未知范数。

eta_k 是纯 (w,nu) 有理函数。
它的分子 b2 k1+b1 k0 也随 Delta 成为实际支持单位。
以后在有限 A_H 上局部化这个分子，均附回 (15) 的普通证书。

定义纯底函数
$$
f_*=\eta_h/\eta_k,\qquad
J_f=q_h-f_*q_k,\qquad L_f=L_h-f_*L_k.
$$
由 (11)
$$
\boxed{
h-f_*k=QJ_f+\frac{L_f}{\Delta}(b_2-b_1T).}
\tag{16}
$$
原实际 fi=h(xi)/k(xi) 若独立呈示，保
epsilon_f=k(xi)fi-h(xi)。
完整差为
$$
\boxed{
f_i-f_*=
\frac{\epsilon_f+e_QJ_f(\xi)+
 L_f(b_2-b_1\xi)/\Delta}{k(\xi)}.}
\tag{17}
$$
所有分母由 (7)、(15) 和旧 Delta 付款。

## 5. rho、真正四次与所有实际根

设 aw=12-6w-2w²，bw=w(w-2)(w+6)，并令
$$
\kappa_{\rm pos}=6a_w/b_w-2\nu,\qquad
\rho_*=\kappa_{\rm pos}-3f_*.
\tag{18}
$$
沿 4248 的完整定义，
E_rho=rho+3b1-kappa_pos，
epsilon_f^(1)=2(fi-b1)-a1。
于是
$$
\boxed{
\rho-\rho_*=E_\rho+\frac32a_1+
\frac32\epsilon_f^{(1)}-3(f_i-f_*).}
\tag{19}
$$
epsilon_f^(1) 含原 Gamma、Ui 和 epsilon_f 的全部费用；
a1 在整个 J 的普通来源沿 4270 返回。

由已付 rho-nu 及 (19)，rho*-nu 也是同图普通单位。
其纯底支持不能仅因名字相近而不带这个实际差。

定义
$$
g(T)=-\frac{h(T)-f_*k(T)}{2k_3}
=T^4-\sigma_1T^3+\sigma_2T^2-\sigma_3T+\sigma_4,
$$
$$
q_2(T)=-J_f(T)/(2k_3),\qquad
E_g(T)=-\frac{L_f}{2k_3\Delta}(b_2-b_1T).
$$
g 与 q2 分别真正首一四次、首一二次，且
$$
\boxed{g=Qq_2+E_g.}
\tag{20}
$$
Eg 的系数全有 (10) 的原来源。
本式在已恢复的固定 K 上是字面式；独立 K 的最高项差见第 12 节。

原四点记 x_i=xi、x_b、x_c、x_d。
4248 的 a1=0 查询关系、(17)、(19) 给 g(x_j) 的原乘子。
记
$$
g_{\rm phys}(T)=\prod_{j=i,b,c,d}(T-x_j).
$$
完整差由四点 Lagrange 直接写为
$$
\boxed{
g-g_{\rm phys}=
\sum_{j=i,b,c,d}
g(x_j)\frac{g_{\rm phys}(T)}
{(T-x_j)g_{\rm phys}'(x_j)}.}
\tag{21}
$$
只有原点差逆；不反新的 quartic 判别式或某个位置范数。

## 6. 另一根属于实际 rest，整个二次判别式付款

用字面差商定义
$$
g_3(T)=\frac{g(T)-g(\xi)}{T-\xi},\qquad
g_{\rm rest}(T)=\prod_{j=b,c,d}(T-x_j).
$$
由 (21)
$$
g_3-g_{\rm rest}=
\frac{(g-g_{\rm phys})(T)-(g-g_{\rm phys})(\xi)}{T-\xi}
\in\mathfrak J[T].
\tag{22}
$$
g3 是整个首一三次，不选择一个根或一个不可约因子。

再置
$$
q'(T)=\frac{g_3(T)-g_3(\xi')}{T-\xi'}.
$$
注意 Q=(T-xi)(T-xi')+eQ。
对 g=(T-xi)g3+g(xi) 施 (9)，得未取商身份
$$
\boxed{
\mathcal B(g)=
u_\xi g_3(\xi')+
\sum_{r=0}^2[T^r]q'\,e_r
-e_Q\mathcal B(q')+g(\xi)b_0.}
\tag{23}
$$
真实 B(g)=0 来自同 K 的第 4、5 行；
若定义独立，其误差与 (10) 完全相同。
用 (13) 乘回，g3(xi') 普通属于 J。

g3(xi) 与原单位
$$
V_i=\prod_{j=b,c,d}(\xi-x_j)
$$
只差 (22) 的实际误差。
所以 Vi^-1 给 g3(xi) 的普通逆见证。
令
$$
D_g=\frac{g_3(\xi')-g_3(\xi)}{\xi'-\xi}.
$$
这是多项式差商，不要求先反根差。
由
$$
(\xi'-\xi)\left(-D_g/g_3(\xi)\right)
=1-g_3(\xi')/g_3(\xi)
\tag{24}
$$
得到 xi'-xi 的完整普通单位。
这里除 g3(xi) 是已经付款后的缩写，原逆误差沿 Vi 返回。

进一步
$$
\mathcal D_Q:=S^2-4P=(\xi'-\xi)^2-4e_Q
\tag{25}
$$
也成为纯底的真实支持单位。
这包括整个判别式零厚层的普通排除，
并非从两个不同几何点的约化论证得到。

(22)、(23) 表明 xi' 是原三 rest 点的完整三次中的一个根。
没有选定它等于 b、c 或 d。
若需要分解，三个原点差给全三个 CRT 幂等块；
三块都保留。

例如对任一在每个 x_j 都为旧单位的多项式 A(T)，
令
$$
L_j(T)=\frac{g_{\rm rest}(T)}
{(T-x_j)g_{\rm rest}'(x_j)},\qquad
A^\natural(T)=\sum_{j=b,c,d}A(x_j)^{-1}L_j(T).
\tag{26}
$$
A A^natural-1 的首一 g_rest 余式为零；
将 T=xi' 代入并保 (22)、(23)，即给 A(xi') 的普通逆。
所有逆都来自实际三个值，不来自未知 Norm(A)。

## 7. 四点矩分子、前三矩之外的完整费用

令
$$
n_*=K^{-1}(e_1+\rho_*e_0)=b+(\rho_*-\nu)n^{(0)}.
$$
记它的六个坐标为 n0,...,n5。
与真实 (8) 的差是
$$
e_{*,r}:=n_r-\sum_{j=b,c,d}c_jx_j^r
=e_{\rho,r}-(\rho-\rho_*)n^{(0)}_r.
\tag{27}
$$
因此六条 e*,r 都有原来源；没有抹掉后三条。

定义真正的四点矩分子
$$
\begin{aligned}
C_4(T)={}&n_0T^3+(n_1-\sigma_1n_0)T^2\\
&+(n_2-\sigma_1n_1+\sigma_2n_0)T\\
&+n_3-\sigma_1n_2+\sigma_2n_1-\sigma_3n_0.
\end{aligned}
\tag{28}
$$
它只用前四矩，但这四矩属于同一个 n*。

为完整显示误差，设
$$
m_r=\sum_{j=b,c,d}c_jx_j^r,\qquad
g_{\rm phys}=T^4-\sigma_{1p}T^3+\sigma_{2p}T^2-\sigma_{3p}T+\sigma_{4p},
$$
$$
\delta\sigma_r=\sigma_r-\sigma_{rp},\qquad
\widetilde C(T)=
\sum_{j=b,c,d}c_j\frac{g_{\rm phys}(T)}{T-x_j}.
$$
则 DeltaC=C4-Ctilde 的完整系数为
$$
\begin{aligned}
\Delta C={}&e_{*,0}T^3+
(e_{*,1}-\sigma_1e_{*,0})T^2\\
&+(e_{*,2}-\sigma_1e_{*,1}+\sigma_2e_{*,0})T\\
&+e_{*,3}-\sigma_1e_{*,2}+\sigma_2e_{*,1}-\sigma_3e_{*,0}\\
&-\delta\sigma_1m_0T^2+
(-\delta\sigma_1m_1+\delta\sigma_2m_0)T\\
&-\delta\sigma_1m_2+\delta\sigma_2m_1-\delta\sigma_3m_0.
\end{aligned}
\tag{29}
$$
deltaSigma 由 (21) 返回，e*,r 由 (27) 返回。
所以这是全未取商多项式误差，不只是零商中的插值解释。

在 i 点
$$
C_4(\xi)=\Delta C(\xi),
\tag{30}
$$
而在 rest 点
$$
C_4(x_j)=c_jg_{\rm phys}'(x_j)+\Delta C(x_j).
\tag{31}
$$
右端每个 c_j g_phys'(x_j) 都是同图旧单位。
此处 c_j 原付款来自实际 Gamma、rest pencil 与真实点差，
不是自由四点矩分解的任意系数。

## 8. C4(xi') 与一次头 C1 的真实单位见证

令
$$
\omega_j=c_jg_{\rm phys}'(x_j),\qquad
W_C(T)=\sum_{j=b,c,d}\omega_j^{-1}L_j(T),
$$
其中 Lj 是 (26) 的真实三点 Lagrange 基。
对 C4 WC-1 按首一 g_rest 短除，商记 q_CW。
在三个 xj 上读余式，得到完整身份
$$
\boxed{
C_4(T)W_C(T)-1=
q_{CW}(T)g_{\rm rest}(T)+
\sum_{j=b,c,d}\frac{\Delta C(x_j)}{\omega_j}L_j(T).}
\tag{32}
$$
将 T=xi' 代入，g_rest(xi') 由 (22)、(23) 返回。
因此 WC(xi') 是 C4(xi') 的原普通逆。
这个证明没有倒 C4 的未知范数，也未挑一个 rest 根。

在纯底环中首一短除
$$
C_4(T)=Q(T)q_C(T)+C_0+C_1T.
\tag{33}
$$
C0、C1 只依 (w,nu) 及已付的纯分母；
qC 的次数至多 1。

由于 Q(xi')=Q(xi)=eQ，字面
$$
\boxed{
C_1(\xi'-\xi)=C_4(\xi')-C_4(\xi)
-e_Q\bigl(q_C(\xi')-q_C(\xi)\bigr).}
\tag{34}
$$
于是可取
$$
C_1^\#=(\xi'-\xi)W_C(\xi').
$$
它的全部普通逆误差是
$$
\boxed{
C_1C_1^\#-1=
\bigl(C_4(\xi')W_C(\xi')-1\bigr)
-W_C(\xi')\left[C_4(\xi)+
e_Q(q_C(\xi')-q_C(\xi))\right].}
\tag{35}
$$
(30)、(32) 已将右端逐项返回原标签。
故 C1 是整个 J 上的新普通单位，而不是事先假设的非零一次头。

定义纯底函数
$$
\boxed{\xi_*=-C_0/C_1.}
\tag{36}
$$
真实坐标的完整差为
$$
\boxed{
\xi-\xi_*=
\frac{C_4(\xi)-e_Qq_C(\xi)}{C_1}.}
\tag{37}
$$
没有选择 Q 的一个根；原 i 由本身的零矩系数唯一指定。
另一根 xi'=S-xi 同步恢复为 S-xi*。
xi*=0 对应原 i 无穷端，始终保留。

## 9. 两个真正纯底来源与全部六矩的反向恢复

### 9.1 实际 i 二次的纯底普通源

置
$$
\boxed{\mathcal E_Q=C_0^2+S C_0C_1+P C_1^2.}
\tag{38}
$$
三个符号均为正。
直接乘法给
$$
\boxed{
\mathcal E_Q=C_1^2e_Q-
(C_1\xi+C_0)(C_1\xi-C_0-SC_1).}
\tag{39}
$$
又 C1 xi+C0=C4(xi)-eQ qC(xi)。
所以 (30)、(39) 给 E_Q 的完整原普通组合。

这是把同一个实际 xi 同时满足 Q 与 C4 的条件消掉后得到的原来源。
不是把一条 a+t b=0 免费拆为 a=b=0。

### 9.2 第五矩提供的另一纯底来源

记
$$
\mathcal N_*(F)=\sum_{r=0}^5[T^r]F\,n_r,\qquad
\boxed{\mathcal E_K=\sum_{r=0}^5[T^r](Tg)\,n^{(0)}_r.}
\tag{40}
$$
Tg 的次数恰为 5，完全在原六矩范围内。

由 (20)
$$
\mathcal B(Tg)=
\sum_{r=0}^3[T^r](Tq_2)e_r+\mathcal B(TE_g).
\tag{41}
$$
这里 TEg 的所有系数已有 (10) 的实际来源。

另一方面由 (27)
$$
\mathcal N_*(Tg)=
\sum_{j=b,c,d}c_jx_jg(x_j)+
\sum_{r=0}^5[T^r](Tg)e_{*,r}.
\tag{42}
$$
二者都是完整原误差，且
$$
\boxed{
(\rho_*-\nu)\mathcal E_K=
\mathcal N_*(Tg)-\mathcal B(Tg).}
\tag{43}
$$
只用 4248 的 rho-nu 单位和 (19) 付款 rho*-nu，
故 EK 有普通原来源。
这里确实使用尚未删去的第 4、5 矩。

另有真实 K 的字面等式
$$
\mathcal N_*(g)=0,
\tag{44}
$$
因为 coef(g)=-K(e4-f*e5)/(2k3)，
而 Kn*=e1+rho*e0。
若 K/n* 独立，(44) 的误差就是相应定义向量的第 4、5 分量，
不称原自由坐标中无条件为零。

### 9.3 反向：不遗漏第 3、4、5 矩

在纯底上施 E_Q=EK=0，取 xi=xi*，并仍保全部定义误差。
则
$$
Q(\xi_*)=\mathcal E_Q/C_1^2,\qquad
C_4(\xi_*)=q_C(\xi_*)\mathcal E_Q/C_1^2.
\tag{45}
$$
令 g3=(g-g(xi*))/(T-xi*)，保 g(xi*) 的实际余式，
添完整有序 rest 三根并在原差支撑局部化。
按原前三矩的真实 Vandermonde 公式恢复 c_j。

一个有用的字面恒等式是
$$
\boxed{\mathcal N_*(g_3)=C_4(\xi_*).}
\tag{46}
$$
它由 g=(T-xi*)g3+g(xi*) 的前三个系数直接展开。
常数 g(xi*) 不进入 (28)，所以 (46) 没有略去该费用。

写 g3=T³-s1 T²+s2 T-s3，令
d_r=n_r-sum_j c_j x_j^r。
前三矩 d0,d1,d2 是恢复定义误差。
逐项得到
$$
d_3=s_1d_2-s_2d_1+s_3d_0+
C_4(\xi_*)-\sum_jc_jg_3(x_j),
\tag{47}
$$
$$
d_4=\sigma_1d_3-\sigma_2d_2+\sigma_3d_1-\sigma_4d_0+
\mathcal N_*(g)-\sum_jc_jg(x_j),
\tag{48}
$$
$$
d_5=\sigma_1d_4-\sigma_2d_3+\sigma_3d_2-\sigma_4d_1+
\mathcal N_*(Tg)-\sum_jc_jx_jg(x_j).
\tag{49}
$$
用 (41)、(43)、(44)、(45) 逐一回填。
每一步均为普通恒等式；没有高矩首项逆。

所以在真实根、前三矩定义及全部既付支持之上，
(38)、(40) 恰保留消去 xi 后所需的完整高矩相容。
正向由六矩得到两纯底源，反向由它们恢复所有六矩。
不能只保 E_Q 而删 EK，也不能只在点集上声称反向。

本节不证明 EK、E_Q 在 A_H 中独立或非零。
若它们已由其它原条件推出，完整普通输入仍应如实保其来源，
不能把一个非零特化见证替代整个有限商的返回。

## 10. 纯底有限环境、实际根次序与 1728 界

从完整 A_H 出发，保已付款的 w、k3、Delta 支持。
随后按本文真实证书保 eta_k、C1、D_Q、rho*-nu 等纯底支持。
若有理表示有分母，取同一完整分子分母电路；
分母只由此前已付款的因子构成，不在自由商中反未知范数。

令 A_* 表示这些真实支持局部化后的 A_H，再施
$$
\mathcal E_Q=0,\qquad\mathcal E_K=0.
\tag{50}
$$
这个定义使用两个完整纯底元素，不需要计算它们的任何 QQ 因子。

有限 Artin 环在任一元素处局部化是其乘法算子的 Fitting 直和因子，
故
$$
\operatorname{length}_{\mathbb Q}A_*\le48.
\tag{51}
$$
原 nil 不被约化；只删除已由真实单位证明不可能出现的支持分量。
(51) 不等于“共有 48 个简单物理解”。

在 A_* 上，fi、rho、xi、xi' 均由纯有理表达一次恢复。
原实际 i 二次已经由 (36)、(38) 吸收，不再追加一个独立二次根。

再以真实首一 g3 添全部三个有序 rest 根：
先首一三次，再首一二次，第三根由和恢复。
初始完整分裂环境自由 6 元；
原点差等支撑局部化及其它实际来源之后不再称自由。

特别 xi' 是 g3 的已知根。
将三 rest 排序按 xi'=xb、xc、xd 分作三个 CRT 块，
各块剩余二次全根保留，仍是全部 3×2=6 个排序。
本篇没有因为已知 xi' 就选定一个物理标号。

因此所有五位置、nu、rho 的实际有限环境满足
$$
\boxed{\operatorname{length}_{\mathbb Q}A_{\rm pos}\le48\cdot6=288.}
\tag{52}
$$
这里尚不计权根、公共幅度根，也不称 (50) 已为空。

沿 4248 用全部真实位置恢复 c_j，再置
$$
\omega_j=c_jk(x_j),\qquad
\theta=\frac{\omega_c-\omega_d}{3\omega_b},\qquad
v^2=\frac2{1-\theta^2},\quad u=1+\theta v,\quad r=2u-1.
\tag{53}
$$
这是完整原权二次；两个根及底环 nil 都保。
不能从一条 a+v b=0 擅自抽出两个系数零条件。

原 U、Gamma 恢复为
$$
U=(2,-2/r,2(u-v)/r,2(u+v)/r),
$$
$$
\lambda_b=U_c-U_d,\quad
\lambda_c=U_d-U_b,\quad
\lambda_d=U_b-U_c,\quad
a_4=\frac{8v}{r^2\omega_b},
$$
$$
\Gamma_i=2/k(\xi_*),\qquad
\Gamma_j=a_4c_j/\lambda_j\quad(j=b,c,d).
\tag{54}
$$
所有旧权、U、lambda、幅度与 Ev 定义差沿原来源保留。
j2 是实际查询系数，不重复添加旧恢复中使用过的二次。

在同一真实查询上用 P6 恢复 chi，
或使用 4274 的等价 chi=jK/jQ，必须同时附其普通 P6 误差。
再保完整
$$
\eta^3=\chi,\qquad
m=\tau_0^2/\eta,\quad s_{\rm act}=\tau_0/\eta,\quad
\gamma_j=s_{\rm act}\Gamma_j.
\tag{55}
$$
公共 tau0 仍是实际自由尺度，不任意归一成 1。

对与 4248/4275 完全相同的明列物理坐标商、
固定 tau0 的任意 Artin 底环 T，有
$$
\boxed{\operatorname{length}(A_{\rm phys})
\le1728\,\operatorname{length}(T),\qquad1728=48\cdot6\cdot2\cdot3.}
\tag{56}
$$
不计未列矩阵轨道或额外自由尺度。
原全部 P/H/四 mean、FbarZ 和支持仍同点施加；
这个界不把必要有限环境偷换为完整物理商的自由呈示。

## 11. 与四 K、P6 以及所有剩余来源的同点接合

(50) 的两个来源只压缩了原位置/方向/六矩接口。
其它物理来源继续采用 4274 的真实恢复，不能因有限性而删除。

具体而言，以 (53)、(54) 形成同一个
$$
G^K_{ab}=\Gamma_a\Gamma_bK(v(x_a),v(x_b)).
$$
独立自项仍按真实 RNC 定义返回。
4274 的两 Gram 方向、两个实际 K 收缩，以及
四条 Kic、Kid、Kbc、Kbd 都在这些同一实际位置上评价。
全六边与四边的两条旧单位枢轴及其 thetaJ/thetaZ 误差保持。

P6 仍保正乘原身份
$$
2(\rho-\nu)C_6+3D_a k_3j_K
=2(\rho-\nu)F_{P6}+3k_3R_{D_a}
+3D_a k_3(j_K-j).
\tag{57}
$$
不由本篇 (50) 预称这个位置源自动为零。

所有原 P 系数、完整高 H 的保留组、
原低查询相容、四 mean 都必须继续施加。
若使用 4245 的 QZ 首一环境，
还保原定义 EZ 的真实 FbarZ 余式；不能只保其余 27 行。

正向是全部原来源推出 (50) 及新的实际恢复。
反向是从完整有限环境恢复 K、位置、权、幅度、查询，
再附回全部上述原剩余来源。
(45)–(49) 负责完整六矩的反向；
原 P/H/mean 的反向由同点有限差商接回，
没有在不同根或不同公共尺度上分别满足来源的放宽。

## 12. 原定义、曲率、自项与尺度的完整返回

### 12.1 方向归一与 K 的实际费用

若原方向 B、d0、d1、nu 独立，
保
$$
E_B=KB-d_0e_0-d_1e_1,\qquad E_\nu=d_0-\nu d_1,
$$
则
$$
B-d_1b=K^{-1}(E_B+E_\nu e_0).
\tag{58}
$$
这是本文 (6) 所有普通递推和 Delta 支撑的真实来源。
在四个三阶子式及 Delta 中逐列作有限差商，
附回原 Sym5、K 与 d1 的单位误差。
不把当前帧的系数直接当作原固定帧系数。

对暂独立的 K，须先保 K-Kw、b-Kw^-1(e1+nu e0) 等定义差。
(10)、(20)、(44) 的零行和首一头只能在固定恢复 K 后字面使用。
独立呈示通过同一个有限差商返回，
特别保 K55、K45、K44+2K35 的原自极定义费。

### 12.2 新逆仅作普通证书，不隐藏饱和

本文每个新单位都给了原见证：
eta_k 用 (15)；
根差用 (24)；
D_Q 用 (25)；
C4(xi') 用 (32)；
C1 用 (35)。
rho*-nu 用旧 rho-nu 证书及 (19)。

若 aa#=1+E、E 属原理想，局部化计算返回 a^N F 属原理想，
则字面
$$
F=(a^\#)^N a^N F+
\left[1-(aa^\#)^N\right]F,
$$
$$
1-(aa^\#)^N=(1-aa^\#)\sum_{j=0}^{N-1}(aa^\#)^j.
\tag{59}
$$
给有限普通返回。
多个新逆按固定次序逐个施 (59)。
所以本篇结论是 ordinary 成员式，不只是某个饱和或约化商中的结论。

对有理恢复的有限替换，
多项式用
$$
X^n-Y^n=(X-Y)\sum_{r=0}^{n-1}X^{n-1-r}Y^r,
$$
逆用
$$
X^{-1}-Y^{-1}=-(X-Y)/(XY).
\tag{60}
$$
每次分母都已有本篇或父稿的实际证书。
(29) 已单独列出最关键的前四矩/四次系数误差，
不以通用“存在差商”省略这部分。

### 12.3 实际 query、Gram 与四 mean 随动

恢复 fi、rho、xi 后，真实列差记 DeltaZa。
所有六边的差逐项为
$$
K(Z_a+\Delta Z_a,Z_b+\Delta Z_b)-K(Z_a,Z_b)
=K(\Delta Z_a,Z_b)+K(Z_a,\Delta Z_b)+K(\Delta Z_a,\Delta Z_b).
\tag{61}
$$
有 DeltaK 时再加其在完整新列上的配对。
自项取 a=b，保完整平方项，不只保一阶误差。

令 D=Gdiag(a)、d=G a、F=tau(d)/2。
原
$$
N_G(V)=\tau(dV^2)/2-F\tau(V^2)/2
-\tau(V)\tau(dV)+F\tau(V)^2+\tau(VDV)/4.
\tag{62}
$$
G 变化时 D、d、F 全部同时变化。
同一个 N 对 G 线性，故它的普通差为
$$
B_{N_G}(V,\Delta V)+N_G(\Delta V)
+N_{\Delta G}(V+\Delta V),
\tag{63}
$$
BN 是未除二交叉项，另保实际权变化的有限差。

原四 mean 的完整变化为
$$
\begin{aligned}
\Delta E={}&\Delta e-2D\Delta d-2(\Delta D)d
-2(\Delta D)(\Delta d)\\
&-4d\Delta d-2(\Delta d)^2
+4F\Delta d+4(\Delta F)d+4(\Delta F)(\Delta d).
\end{aligned}
\tag{64}
$$
Deltae 保每条实际边平方和的线性、平方项及权差。
不能把新的 fi/rho/xi 替换后仍固定旧 mean 矩阵。

P 的实际差保三次极化的三个项；
H=N_G(qhat)+chi khat² 的差保 (63)、
chi 定义差、khat 变化的线性及平方项。
原 raw m、gamma_w、s_act 和两 primitive 的公共单位
沿 (55) 与 4244 的实际 P/H 归一同步返回。
没有在本篇把规范 Gamma 当作原 gamma，或另取公共尺度根。

### 12.4 无穷端与全部厚度

另一 marked primitive 已由 4246 的原证书处理；
本篇 (2) 只使用在全 J 已付款的 w、k3。
实际 i 及三个 rest 的原无穷端均由 x=0 保留，
全过程没有反 xi 或任何 xj。

新 D_Q 支持是原图上的普通付款，不把未付款的
“二次可分”当作起始假设。
A_H、本篇支持局部化、所有根环境和额外原来源均保持方案厚度。
任意 Artin 基上的 (56) 按其完整长度计算。

## 13. 精确可继续使用的有限输入

本篇给出的新小位置输入是：

- 同一固定 K、同一完整四个三阶 Hankel 子式；
- 真实短除定义的 h0,h1,k0,k1、eta_h/eta_k；
- 实际 rho*、四次 g、前四矩 C4 与其余式 C0+C1T；
- 两条完整纯基来源 EK、EQ；
- 所有上述实际已付支持及其 ordinary 证书。

可以在此完整有限代数上提出新的普通成员目标，
但本篇不运行任何目标，不声称两行已排空。
任何未来计算必须保全部四子式、两个完整原来源、
全部分母/支持、零底环的结构性证书与原返回标签。

(56) 是已经证明的实际恢复界。
全原剩余四 K、P6、P/H/四 mean 与 FbarZ 的相容问题继续保留，
不将必要有限界或某一个非零位置多项式当作排空结论。
