# R1636：原全部低次 next-p Abel 系数与同一饱和格的 Hensel 障碍

日期：2026-12-01。会话：Astra-serre-24b8836b-20261126；global_route / root / o2_gaussian_resume。全文纸证，未执行数学程序或新增素数探针。

**已证明以下实际读取式。** 对原移动点、原最高纯格及原饱和 whole-MW 族，尚未读取的下一 p 层次数 \(1,\ldots,n\) 都可由同一个 CM 参考值、实际 ordinary 分子和已付 top 行计算。所有这些低列的参考只读取同一源函数的第 \(m-1\) 个 Taylor 系数，因而共用 R1602 的已算常数 \(\kappa_{\rm CM}-b_0\)，不需要另外选择逐列参考。

本篇保留实际 source 单位 \(\beta_{\rm src}\)。它的首 p 位只改变同一个 Hensel 导数方向，只有在该真实商中才可不计算它。结合既有临界、中间和上部列，得到同一个 \(I/pI\) 中完整下一 p 层障碍的有限式；本文没有证明该障碍非零，没有把 ambient 的首 p 正则余项任意改成零。

## 1. 原对象与一次 p normal

保持
$$
p=12g-1=6n+5>37,\quad m=(p-1)/2=3n+2,\quad
d=p-1,\quad e=p^2-1,\quad e_0=e/2,
$$
$$
a=m^2,\quad \varpi^e=p,\quad \pi_0=\varpi^2,\quad
\varepsilon=\pi_0^m=\varpi^d,\quad \varepsilon^{p+1}=p .
\tag{1636.1}
$$
原纯整格仍记为 \(P\)，原有理盘及移动 Abel 积分为
$$
w=\frac{a_{\rm src}-1}{p^3},\qquad
\mathcal H_\Omega(w)=\pi_0^{-a}
\int_{c_1}^{x(w)}\Omega\in W\langle w\rangle,\quad
\mathcal H_\Omega(0)=0,\qquad \Omega\in P.
\tag{1636.2}
$$
这是 R1374、下一 p 层札记和 R1273 的同一积分。字母 \(P\) 在本篇指余切格；原固定除子 \((p-1)D_0\) 没有更改。

对 \(1\le i\le n\)，置
$$
j=3i,\qquad N=m-3i,\qquad
2\le N\le m-3,\quad 3\le j\le m-2,\quad N+j=m .
\tag{1636.3}
$$
所需 small normal 是 \(\pi_0^{Nm}=\varpi^{Nd}\)；其下一 p 位是同一 normal 向上 \(e_0\)，即 raw 向上 e，不是另一个任选 normal。

采用 R1467 的同一个 actual 标记：
$$
A=\alpha,\quad B=\beta-pD_\alpha(\beta)\pmod{p^2},\quad
C=A^pB-AB^p=\widehat c_M\pmod{p^2},
\qquad \widehat c_M^d=1,
$$
$$
\delta=d_{\rm src},\qquad
\eta_d=\frac{d\delta}{d},\qquad
\mathscr D=d\,\partial_\delta,\qquad
r_*=m-1,\quad L=r_*/2,\quad
a_N=(-1)^N(N+2)!/2 .
\tag{1636.4}
$$
这里 \(\delta\) 是原真实 Honda 源参数除去 \(\varepsilon^p\) 后的函数；不是把特征 p Dickson 多项式任意提升。先在全部实际 Weil 分支作 level 作用，然后才读所选 CM 原像。

R1467.30–31 的实际比较是
$$
[\Omega]_{N,\le1}
=\varpi^{Nd}\left\{
\widehat\gamma_N\Omega_N^{\rm ref}
+p\frac4{a_N}C^{-r_*}
       (u_N f_0+v_N f_2)\eta
\right\}\pmod{\varpi^{Nd}p^2},
\tag{1636.5}
$$
$$
F_{r_*}=(A^2+3B^2)^{r_*},\quad
H_N=\Theta^NF_{r_*},\quad
f_0=C^dH_N,\quad f_2=\Delta_2H_N,\quad
\Delta_2=A^{p^2}\partial_A+B^{p^2}\partial_B .
$$
\(\widehat\gamma_N=\widehat{\widetilde\gamma}_{N,c_1}\) 始终指 R1467.30 与 R1563 的 **full-Weil** 旧系数整提升，\(\gamma_N\) 是其剩余值；不是早期固定 \(C=c_M\) 分支的旧系数。后者须乘 \(c_M^{r_*}\) 才成为此处的 full-Weil 系数。\(u_N,v_N\) 包括实际 \(\Omega\) 的全图拼接，不是可任选的参数。上述比较的全节点极界、首 p raw 改元和 Jacobian 已由 R1467 §8、R1563 支付。本篇只使用这个一次 p 范围，不需要把参考提升为数域中严格纯的模 p³ 对象。

## 2. 原 source 的精确立方比较

R1442 CMF.1–3 与原 Honda 靶札记 HT.1 给同一源 formal group 参数
$$
u_H=\varepsilon^p\delta ,
\tag{1636.6}
$$
且 \(u_H=0\) 是原 \(j=0\)、原六标记的整 CM section。其 framing 中的几何 \(\mu_3\) 是物理 CM 自同构的同一 Teichmüller 子群，不是另选 Morava 标记。

原物理 fine 参数 \(v_{\rm src}\) 满足
\(v_{\rm src}^3=1-a_{\rm src}^3\)。R1374、下一 p 层札记 HP.18–20 的同一整 \(\mu_3\) 字符论证，在实际 Honda 参数中仍严格成立：参数 \(u_H\) 受非平凡字符作用，物理 \(v_{\rm src}\) 受相同字符作用，二者在共同 CM section 为零。因此
$$
v_{\rm src}
=\kappa_{\rm src}u_H+\kappa_4u_H^4+\kappa_7u_H^7+\cdots,
\qquad \kappa_{\rm src}\in W^\times .
\tag{1636.7}
$$
这里 \(\kappa_{\rm src}\) 是真实物理/Honda 比较的线性系数，未假定它为 Teichmüller 单位。

置 \(t_{\rm src}=\delta/\varepsilon\)。由于 \(\varepsilon^{p+1}=p\)，沿同一移动盘有 \(u_H=p\,t_{\rm src}\)。代入 (1636.7) 及
\(a_{\rm src}=(1-v_{\rm src}^3)^{1/3}\)，得
$$
\boxed{
w=\beta_{\rm src}t_{\rm src}^3+
p^3t_{\rm src}^6 W[[t_{\rm src}^3]],
\qquad \beta_{\rm src}=-\kappa_{\rm src}^3/3\in W^\times .
}
\tag{1636.8}
$$
因三可逆，形式反演亦在同一粗参数环中成立。特别在模 p²，
\(\delta^{3i}=\varepsilon^{3i}\beta_{\rm src}^{-i}w^i\)，
其它次数不混入这一系数。

此处没有使用任意 \(w^*\) 替换原 w。旧 R1423 的 source 差在第一 p 位只为线性重参数，正是本式保留完整 \(\beta_{\rm src}\) 后的一种坐标表述。也没有把原物理 CM 取值换成剩余点或任意 Hasse 零点。

## 3. 其它 normal 与积分分母不能返回

原算术 tame 作用固定实际源 \(u_H\)，按
\(\sigma(\varpi)=\zeta\varpi\) 缩放，故
\(\delta\) 的角色为 \(\zeta^{-pd}=\zeta^d\)。
原最高纯型及 (1636.2) 的归一给权 \(2a=md\)。

对 primitive 的 \(\delta^j\) 槽，允许的 raw normal 因此满足
$$
Nd+jd\equiv md\pmod e,\qquad
N\equiv m-j\pmod{p+1}.
\tag{1636.9}
$$
对 (1636.3)，非负允许值的最小者正是 N，下一者 N+p+1。
它们分别是 (1636.5) 的旧层和一次 p 层；再下一层含 p²。
不存在 \(N-(p+1)\ge0\) 的低层。

本次 \(j=3i<p\)，从微分取 primitive 只除这个 p 单位。
原移动点的有限 Picard log 位于深度 \(3m\)，其完整截断和所有较高 p 分母已由上部札记 HP.1–4 支付。固定本次 Taylor 次数 j 后，既无被截高次降阶，也无新 p 分母可令 p² 层返回。

(1636.8) 的非线性差含 p³；在这些单位分母的低系数中不会降低精度。
所以 (1636.5) 的一次 p 数据足以给原
\([w^i]\mathcal H_\Omega\bmod p^2\)。
这个论证使用原实际 normal 和合法移动 Abel 积分，不从 punctured ordinary 的任意模 p² lift 推回全图。

## 4. 全部低列共用同一个 actual CM 参考值

写 R1467/R1602 的同一参考
$$
F^{\rm ref}=\Omega_0^{\rm ref}/\eta_d,\qquad
\Omega_N^{\rm ref}=a_N^{-1}\mathscr D^N(F^{\rm ref})\,\eta_d.
$$
在实际有限 étale \(\delta\)-图上，它的真 primitive 为
$$
Z_N^{\rm ref}=\frac1{a_N}\mathscr D^{N-1}F^{\rm ref}
\quad (N\ge1),\qquad dZ_N^{\rm ref}=\Omega_N^{\rm ref}.
\tag{1636.10}
$$
这是源导子恒等式，未另加 p 次函数或常数。实际积分最后减去 CM 常数；常数不影响所读 j>0 槽。

由 \(j+N-1=m-1=r_*\)，Taylor 系数严格给
$$
\boxed{
[\delta^j]Z_N^{\rm ref}
=\frac{a_m}{a_N\,j!\,d^j}Z_{\rm CM},\qquad
Z_{\rm CM}=\frac1{a_m}\mathscr D^{r_*}F^{\rm ref}(0).
}
\tag{1636.11}
$$
该式在同一整局部环中成立，不仅是模 p 的符号计算。

R1602.15、24 已计算此真实值：
$$
\zeta_0=2^{r_*}r_*!(-3)^L,\qquad
Z_{\rm CM}=\frac{4\zeta_0}{a_m}(1+p\kappa_{\rm CM})\pmod{p^2},
$$
$$
\boxed{
\kappa_C:=\kappa_{\rm CM}-b_0
=\frac32q_p(2)-\frac34q_p(3)-\frac{11}{4}\quad\bmod p .
}
\tag{1636.12}
$$
\(\zeta_0\)、\(a_N\) 和后面的阶乘全按这些整数字面值使用。
它们的 first-p carry 不能用任意 Teichmüller 提升替代。

这里读的是同一 CM section 上参考的 Taylor 系数。full 拉回后的 path integral 等于原积分的拉回；\(\delta^{3i}\) 已是粗参数的 i 次幂，因而没有额外除三、除二或除六。R1602 在静态 residue 中出现的各 ramification 因子不能搬到 (1636.11)。

## 5. 两条 pure kernel 在这个 CM 槽的准确比值

本节先在 R1467 的标准常 Moore 框计算。取
$$
s^2=-3,\quad a_0=A+sB,\quad b_0'=A-sB,\quad
V=a_0b_0',\quad U=(a_0^{p+1}+b_0'{}^{p+1})/2 .
$$
于是 \(V=A^2+3B^2\)、\(U^2=V^{p+1}-3C^2\)、
\(\Theta V=2U,\Theta U=V^p\)。
在所选 CM 点，\(U_0^p=-U_0\)。
这是当前标准框；旧 R1374 的物理 \(\sqrt{A_{\rm tail}}\in\mathbf F_p\) 是已运输的另一尺度，不能在该旧框把 \(U_0^p=-U_0\) 原样书写。

令 \(H=\Theta^{N-1}V^{r_*}\)。两个真 primitive 可取
\(C^dH\) 与 \(\Delta_2H\)，因为
\([\Delta_2,\Theta]=0\)。
先在原多项式上作用，然后才限制 \(C^d=1\)。准确 Euler 恒等式给
$$
\Delta_2H=-\delta\Theta H-D_{N-1}H,\qquad
D_{N-1}=Nd-2,\qquad
\delta=-\frac{U^p+U}{V^p}.
\tag{1636.13}
$$
在 Q 有
$$
\delta=-\frac{V}{2U_0}+O(V^{p+2}),\qquad
H=(2U_0)^{N-1}(r_*)_{\underline{N-1}}V^{j}
+O(V^{j+p+1}),
$$
其首系数为单位。因此
$$
\frac{[V^j]\Delta_2H}{[V^j]C^dH}
=j-D_{N-1}=j+N+2=m+2\quad\bmod p.
\tag{1636.14}
$$
从 V 到 \(\delta\) 的首坐标因子在两边相同，且下一项晚于 j；
按真实物理 CM 标记运输后仍给这个比值。由于 j<p，primitive 的 p 次函数歧义亦不进入此槽。

故本处 kernel 读数是
\[
u_N+(m+2)v_N=u_N+\tfrac32v_N,
\]
不是普通无穷 residue 的 \(u_N+\frac94v_N\)。
它也不是 R1576 已被 R1597 更正的完整静态 log 比值：本节只提取指定的 CM Taylor 系数。

## 6. 原低列的完整式与 reference 消元

定义实际整单位
$$
\boxed{
\widehat K_i=
\frac{4\zeta_0\,\beta_{\rm src}^{-i}}
 {a_N(3i)!\,d^{3i}},
\qquad N=m-3i .
}
\tag{1636.15}
$$
由 \(Nm+3mi=a\)，外层 \(\varpi^{Nd}\)、代入 \(\delta=\varepsilon t_{\rm src}\) 和原 \(\pi_0^{-a}\) 准确相消。合并 (1636.5)、(1636.11)、(1636.14)，得到
$$
\boxed{
[w^i]\mathcal H_\Omega
=\widehat K_i
 \left\{\widehat\gamma_N(1+p\kappa_{\rm CM})
       +p\bigl(u_N+(m+2)v_N\bigr)\right\}\pmod{p^2}.
}
\tag{1636.16}
$$
此式先对原 actual \(\Omega\) 成立，不把 kernel 参数当自由变量。

保持 R1563 的同参考 old、top 读数：
$$
\ell_N=-N+2\mathsf H_{N+2}-3,\qquad
L_N^{\rm old}=4\widehat c_M^{-r_*}
                 \{1+p(b_0+\ell_N)\},
$$
$$
p u_N=\frac{\widehat c_M^{r_*}}4
  \bigl(\mathfrak B_{N,c_1}(\Omega)
             -\widehat\gamma_N L_N^{\rm old}\bigr)\pmod{p^2},
$$
$$
v_N=\gamma_N\left(\mathsf H_{N+2}-\frac{11}{6}\right)
-\frac{c_M^{r_*}}{N+3}\Gamma_{N+p+1,c_1}(S_\Omega).
\tag{1636.17}
$$
第二行的整括号已经属于 pW。这里 \(\mathfrak B\) 是同一 full CM 节点、同一 normal form 中的
\([q^{Nd}w_{\rm node}^2\,dq/q]\Omega\)。
它和源盘变量 w 不同。该读数在支持 CM 处按 R1555、R1576 的 good frame计算，保留真实 Hensel 根及整个 \(F=\nu(\Omega)\bmod p^2\)。
\(\Gamma\) 是 R1477/R1511 的实际高 Hodge 行，不用短 Gauss 解代替。

代回后，未知参考首位 \(b_0\) 与 \(\widehat\gamma_N\) 的提升严格同源抵消：
$$
\boxed{\begin{aligned}
[w^i]\mathcal H_\Omega
=\widehat K_i\Bigg[
&\frac{\widehat c_M^{r_*}}4\,
          \mathfrak B_{N,c_1}(\Omega)\\
&+p\gamma_N\left\{\kappa_C+N+\frac14
                         -\frac12\mathsf H_{N+2}\right\}\\
&-\frac{3p\,c_M^{r_*}}{2(N+3)}
          \Gamma_{N+p+1,c_1}(S_\Omega)
\Bigg]\pmod{p^2}.
\end{aligned}}
\tag{1636.18}
$$
外 p 项只需剩余值；第一行与 \(\widehat K_i\) 必须用所列整提升。
中项使用
\[
\kappa_C-\ell_N+(m+2)(\mathsf H_{N+2}-11/6)
=\kappa_C+N+1/4-\mathsf H_{N+2}/2
\]
于 k，所有分母都为 p 单位。

尤其，(1636.18) 不是把原首中心 \(\widetilde S\) 的普通 Taylor 当作首 p 分子。
\(\mathfrak B\) 含 F 的实际 first-p regular 部分；whole 输入仅允许原 \(V_{\mathcal M}\) 中的改变。

## 7. 这里的 actual 读数已是有限、同源的输入

在原支持 good 图，R1576.9–12 给实际
\(z=\mathcal S_1(t)\)、\(H_F(0)=0\)、
\(C_1(t)=H_F(\mathcal S_1(t))/(H_1t)\) 及
\(\widehat\tau_1^m=c_{\rm cyc}H_1\vartheta_1\)。
同一 bounded-character 的原首根固定 \(\widehat\tau_1\)；
不是从模 p 根任挑整提升。
对 \(F_F=-z^2b^{-2}F_b\)，本篇使用
$$
\mathfrak B_{N,c_1}(\Omega)=
\vartheta_1^N[t^N]\left\{
\frac{d\,\mathcal S_1'(t)}{\widehat\tau_1H_1}
 C_1(t)^{-1-1/m}F_F(\mathcal S_1(t))
\right\}\pmod{p^2}.
\tag{1636.19}
$$
同一 actual pure first-p 极及所有 frame 均在 F_F 中。
这里只在已付的三个支持 CM 框可用 \(H_F(0)=0\)；
一般 SS 的 R1563 reader 仍保 literal \(pH_0\)，未被本篇改动。

R1560 的真正正则生成元 \(\Omega_*\in P_+/p^2P_+\) 及有限 actual Hecke 重构，已将 F 写为
\[
F=\sum_{a\le12p}c_a\,\mathscr K_a F_* .
\]
这是同一个全局 P 的参考，不是逐盘挑一个 lift。
因此 (1636.19) 和 (1636.18) 可用既有的实际 finite kernels、物理 Hasse/Hodge jets 和规定整基有限读取。
本篇不把这些 actual kernels 改成裸标准 Hecke，也不删掉 \(\Gamma\) 中的物理共振。

原 scalar/frame 下，(1636.18) 的模 p 值与 R1374 的整盘轮廓相同：两者都读取同一 \(\Omega\)、同一原 w、同一原归一积分。
此处的 \(\widehat K_i\) 由实际 source 定义，无需以这个模 p 核对去猜它的首 p 位。

## 8. 限制到真正 I/pI，并非 ambient 商

保持 R1268、R1273 的
$$
I=(x_0,y)\subset\mathcal R,\qquad
M^{\rm sat}=(\mathcal R(y,-x_0)\otimes F)\cap\mathcal R^2,
\qquad (M^{\rm sat})^*\simeq I .
\tag{1636.20}
$$
按同一 \(\Phi,\iota\) 将其送入原 P；原共同单位 \(-d_\zeta\) 采用 R1273 的同一去除约定。
在这个实际饱和子格上逐条应用 (1636.18)，即得到原
\(z_1,\ldots,z_n\in I/p^2I\) 的有限读取。
它的整线性来自第一行 \(\mathfrak B\) 和外 p 行的线性，不依赖对 \(\widehat\gamma_N\) 任一非线性 Teich 选择。

两条同模 p 的实际 whole 提升之差是 \(p\mathcal M\)，其首中心变化只能来自 \(V_{\mathcal M}\)。
若只在 ambient P 作任意 p 修改，所得低列一般改变；本篇没有授权这种修改。
所有 inactive 因子、socle 和实际关系格一起保留。
尤其不从 \(z_i\) 在 \(\mathcal R\) 中的可除性反推其在 I 中的可除性。

令
$$
k_0=n+1,\quad q_0=2n+2,\quad
C_{\rm high}=3^{q_0+1}A_1^2/4 .
$$
旧上部札记与 R1423 在同一个 I 内给
$$
z_i\in p^2I\quad(k_0<i\le q_0),\qquad
z_i\in p^2I\quad(i>m),
$$
$$
[z_{q_0+h}/p]=\frac{C_{\rm high}}{3h+1}[z_h]
\quad(1\le h\le n),
\tag{1636.21}
$$
以及原临界
$$
[z_{k_0}/p]=-\epsilon_{\rm pol}\epsilon_\infty^{-1}
 3^{k_0}A_1C_{\rm CM}\bigl((\mathsf Q-1)\mathbb T\bigr)(1),
\quad
\mathbb T=[y]\mathbb V-[x_0]\mathbb U .
\tag{1636.22}
$$
\(\mathsf Q\)、全部外部系数与 Frob 的约定保持 R1423.21。
(1636.18)、(1636.21)、(1636.22) 因而给完整原
\(\mathbf F(w)=\sum z_iw^i\bmod p^2I\)，没有遗留独立可选的低列。

## 9. actual source 首 p 位只沿 Hensel 导数线

保留实际 \(\beta_{\rm src}\)，并为计算记
$$
\beta_{\rm src}=[\bar\beta_{\rm src}](1+pb_{\rm src})\pmod{p^2},
\qquad b_{\rm src}\in k .
$$
若仅在 (1636.15) 中把它换成固定 Teichmüller 提升，所得有限式记为
\(\mathbf F^\natural\)。其它原物理数据完全不动。
由 \(\beta_{\rm src}^{-i}=[\bar\beta_{\rm src}]^{-i}(1-pi b_{\rm src})\) 直接得
$$
\boxed{
\mathbf F(w)=\mathbf F^\natural(w)
-pb_{\rm src}\,w\,\overline{\mathbf F}'(w)\pmod{p^2I}.
}
\tag{1636.23}
$$
这里把模 p 多项式乘 p 的含义是取任一整系数提升，结果与选择无关。
所有 \(i>n\) 的列已经含 p，其 \(\beta\) 的这一替换只改变 p²；
低列的式子因此足以给完整 (1636.23)。
未商之前，此差项不能删除。

若 \(w_0\in\mathbf F_p^\times\) 为首层共同根，则
\(\mathbf F(\widehat w_0)\in pI\)，故真正一次 Hensel 障碍为
$$
\operatorname{Ob}(w_0)=
\left[\frac{\mathbf F(\widehat w_0)}p\right]
\ \in\
(I/pI)\big/\mathbf k\,\overline{\mathbf F}'(w_0).
\tag{1636.24}
$$
原 \(\widehat w_0\) 可取其 Teichmüller 提升。改 lift 为
\(\widehat w_0+pa\) 增加 \(a\overline{\mathbf F}'(w_0)\)；
(1636.23) 增加的也是该同一条线。
所以该商中可以用 \(\mathbf F^\natural\)，而不能在原 w 多项式本身宣称 \(b_{\rm src}=0\)。

这个 k 导数商给任何未分歧提升的必要条件。
原有理点的下一数字只在 \(\mathbf F_p\)，不能由商类为零反推存在原有理提升。
若 \(\overline{\mathbf F}'(w_0)=0\)，商就是整个 \(I/pI\)，上述坐标差也为零。

## 10. 完整 Hensel 向量的有限式及实际剩余门

记 \(\mathbf z_i^\natural\) 为 (1636.18) 在真正 whole 子格的行，
仅将 (1636.15) 的 \(\beta_{\rm src}\) 换成
\([\bar\beta_{\rm src}]\)。
在原共同根处，其低列**总和**可除 p；不能逐个把非 p 整除的
\(\mathbf z_i^\natural\) 先除 p。由已付中上部，(1636.24) 等于
$$
\boxed{\begin{aligned}
\operatorname{Ob}(w_0)=\Bigg[
&\frac1p\sum_{i=1}^n
       \widehat w_0^{\,i}\mathbf z_i^\natural\\
&+w_0^{\,k_0}[z_{k_0}/p]
 +C_{\rm high}w_0^{\,q_0}
      \sum_{i=1}^n\frac{w_0^i}{3i+1}[z_i]
\Bigg]
\quad\bmod\mathbf k\,\overline{\mathbf F}'(w_0).
\end{aligned}}
\tag{1636.25}
$$
第一行必须按固定整基、整阶乘、同一 ordinary 分子先合并，再在 I 内除 p。
因此其中的加法 carry、原 \(\Omega\) 的 actual p 位及同一 period 格都被保留。

这给真实 \(\mathscr E_M\) 上额外的一次 p 条件：若某原共同根可提升，
则 (1636.25) 必为零。它由实际 \(\Omega\in\mathcal M\) 的读数确定；
更换同类的 whole lift \(\Omega+p\Omega'\) 时，变化是
\(\overline{\mathcal H_{\Omega'}}(w_0)=0\)，所以该限制确由
\(\mathcal M/p\mathcal M\) 读出。不同 w-lift 的变化仍仅为上述导数行。

本文已经计算的是此前未知的低 next-p 列及完整障碍的来源与范围。
尚需证明某个所需共同根的 (1636.25) 非零，或直接在同一个实际
\(\mathscr E_M\) 上证明末 Abel 行非包含。ambient 极部单射、独立 CM 最高极阶、
一个已知参考单位或 \(I/pI\) 在另一模中的像，都不能代替这一步。
原 O0–O6 和最终目标仍 OPEN。

## 来源与独立核验

- R1374、下一 p 层上部札记 HP.1–4/15/17、R1423：原移动盘、整积分尺度、完整尾与临界列、真正 \(I/pI\)。
- R1442 CMF.1–3，Honda quotient 札记 HT.1–3：同标准 Honda 源与实际 CM section。
- R1467 §§2、6–8：actual \(\delta\)、level 不变导子、固定参考、整一次 p normal 的完整两核。
- R1477、R1511、R1555、R1563、R1576：原物理高 Hodge、actual ordinary 分子、同 CM good frame 与 old/top 读取。
- R1602.14–24：同一实际 CM 端值、整 \(\zeta_0\) 和 \(\kappa_{\rm CM}-b_0\) 闭式；本篇未重做有限群和。
- R1560、R1630，R1268/R1273：真正 Hecke 正则模、完整 source 参考及饱和 whole-MW 限制。
- o2_gaussian_resume 独立纸核 (1636.11)、(1636.14–18) 的系数、CM 两帧区别和 Hensel 重参数方向；其它 normal 与原移动 log 精度由原完整来源逐项沿用并在 §3 明写。

全文不运行数学程序，不重扫旧窗口，不把本次新约束宣称为非零结论。

root 独立终核：亲读 R1467 的完整 actual normal、R1563 的 old/top 读数、R1602 的同一 CM 端值，以及 R1374、HP.1–21、R1423 的整 Picard 尾和真正 I 限制；另核 CMF.1–3、HT.1–3 所用 Honda 源与物理 CM section。逐式核 j+N−1=r_* 的 Taylor 因子、CM 两核比 m+2、(1636.18) 的调和数/常数消元及完整 β_src 首位的导数方向。高列在 I 内可除 p，低列仅在共同根处先求整总和再除 p；不从 ambient 的可除性反推。该审阅不宣称 Ob(w₀) 非零。
