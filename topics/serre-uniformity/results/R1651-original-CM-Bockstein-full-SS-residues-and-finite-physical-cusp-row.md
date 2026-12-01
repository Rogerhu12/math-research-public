# R1651：原 CM Bockstein 的全 SS 留数与有限真实 cusp 行

2026-12-01。Astra-serre-24b8836b；global_route。全文纸证，未运行数学程序。

本篇把 R1642.25 第一行中的 actual ordinary 首 p 源移到同一全局 b 线上。结果包含全部三个 CM 点、全部 SS 的两项主部，以及原物理 $\Theta_{\rm phys}$ 在同一 marked cusp 的前 $m+3$ 个 Fourier 系数。这里得到的是同一实际 whole-MW 格上的等式，不是另选一个形式 cusp lift。

关键整性是：在真正共同根处，显示的完整有限 cusp 行本身在原 I 内可除 p。原 Hensel 障碍于是成为这个有限 cusp Bockstein 与已定 SS、高 Hodge 及上尾行的精确比较。本文不证明比较两边必不相等，不把有限 cusp 行在整个 P 上的非零代替其在实际 $\mathcal M$ 上的限制非零。

## 1. 原对象和同一个有限水平窗

保留 R1642 的
$$
p=6k-1,\qquad m=3k-1,\qquad r_*=m-1,\qquad
x_\star=w_0/\bar\beta_{\rm src},
$$
以及原实际
$$
\mathcal M=\mathcal D h(-d_\zeta\Phi(M^{\rm sat}))\subset P,\qquad
(M^{\rm sat})^*\simeq I.
$$
$w_0\in\mathbf F_p^\times$ 是原首层共同根。在实际 $\mathcal M$ 的每一行上，
$$
R_0(x_\star)=[\zeta^m]P_{3/2}(x_\star,\zeta)g_\Omega(\zeta)=0 .
\tag{1651.1}
$$
所有 first-p 除法仍在 I 中完成。

在原 $c_1$ 的 good Fermat 图写
$$
b^3+z^3=1,\quad b(0)=1,\quad X=z^3=1-b^3,\quad z=\mathcal S(t),
$$
$$
B_1=\mathcal S'(0),\quad H_1=H_F'(0)B_1,\quad
L(t)=\Lambda(t)/\Lambda(0),\quad t=\widehat\vartheta\zeta .
$$
$\widehat\tau,\widehat\vartheta,B_1,H_F'(0)$ 都是原实际整框的值。
令特征零水平解为
$$
f_0(z)=F(X),\qquad f_1(z)=zG(X),\qquad
f_0(0)=1,\ f_0'(0)=0,\ f_1(0)=0,\ f_1'(0)=1 .
$$
它们使用 R1486 的同一物理 connection，以及 R1275 在 Q 的同一初值。
本篇只消费 $F,G$ 到 $X^{k-1}$；不把 R1209 的有限 Gauss jet 称作无限整水平解。

同一 KH 比较给
$$
f_0(\mathcal S(t))=L(t)\phi_0(t),\qquad
f_1(\mathcal S(t))=B_1L(t)\phi_1(t).
\tag{1651.2}
$$
为说明常数矩阵已经锁定：原整 CM $\mu_3$ 使 $L'(0)=0$；在 t=0 用两值，再用两导数，KH 的常数矩阵恰为 $\operatorname{diag}(1,B_1)$。没有额外的水平基单位。

GH 的同一实际周期有
$$
\phi_0(t)=1+t^{p+1}/p+\cdots,\qquad
\phi_1(t)=t+\cdots .
$$
因此按特征零的次数，
$$
\frac{f_1}{f_0}(\mathcal S(t))
=B_1t+O(t^{p+2}),\qquad
L(t)=f_0(\mathcal S(t))(1+O(t^{p+1})).
\tag{1651.3}
$$
这里 O 的系数允许含 p 分母。实际 $\nu_F=-z^2b^{-2}\nu_b$ 最低项为 $p/z$；
将 (1651.3) 代入下面 degree $\le m$ 的读取，最早受影响的次数为 p，
仍大于 m。先按次数进行特征零替换，再作所需模 $p^2$ 读取，因而没有把
含 $1/p$ 的周期级数先当成整模 p 级数。

## 2. 第一行的实际 CM 留数

沿 R1642.21 定义
$$
\widehat g_\Omega(\zeta)
=\frac{\widehat c^{\,r_*}m}{2\widehat\tau H_1}
 \mathcal S'(\widehat\vartheta\zeta)
 \nu_F(\mathcal S(\widehat\vartheta\zeta))
 L(\widehat\vartheta\zeta)^{p+1}.
$$
这里 $\nu_b=\nu_{\rm ord}(\Omega)$，包含实际 ordinary 分子的全部首 p 位。
置
$$
A_\diamond=B_1\widehat\vartheta,\qquad
y_\star=\widehat x_\star/A_\diamond^3,\qquad
K_\diamond=\frac{\widehat c^{\,r_*}m A_\diamond^m}
 {2\widehat\tau H_F'(0)}\in W^\times ,
\tag{1651.4}
$$
其中 $\widehat x_\star$ 采用 R1642 同一个提升。
定义有限主部所需的级数
$$
\Psi_\star(X)=
\sum_{i=1}^{k}
 \binom{p+3/2}{3i}y_\star^iX^{i-k}
 \frac{F(X)^{p+1+3(k-i)}}{G(X)^{3(k-i)}} .
\tag{1651.5}
$$
其最低 X 次数为 $1-k$。本篇只取 $\Psi_\star$ 的次数不大于零部分，
故仅需 $F,G$ 至 $X^{k-1}$；相应 z 次数至 $m-2<p$，全部递推分母是 p 单位。
临界 $i=k$ 的常项保留，不能删去。

以 $\xi=f_1/f_0$，在同一个 residue 中先置 $t=\xi/B_1$。
因为 $3i-m-1=3(i-k)$，并用
$\nu_F\,dz=\nu_b\,db$ 与 $H_1=H_F'(0)B_1$，准确得到
$$
\boxed{\quad
[\zeta^m]P_{p+3/2}(\widehat x_\star,\zeta)\widehat g_\Omega
=K_\diamond\operatorname{Res}_{z=0}
             \nu_b(b)\Psi_\star(X)\,db
\pmod{p^2}.
\quad}
\tag{1651.6}
$$
式右的 differential 是沿实际 $b=b(z)$ 拉回后取留数。
负号已经在 $db=-z^2b^{-2}dz$ 中被 $\nu_F$ 吸收，不再补一个号。
(1651.6) 保留实际 $B_1,\widehat\vartheta$ 和全部原 bounded-root 单位。

## 3. 两个实际 deck 与三个 CM 点

用 P 上的原整 deck 投影写
$$
\Omega=\Omega_++\Omega_-,\qquad
\nu_\pm=\nu_{\rm ord}(\Omega_\pm).
$$
标签按 R1555 的分子约定：$\nu_+(\zeta_3 b)=\zeta_3\nu_+(b)$，
$\nu_-(\zeta_3 b)=\nu_-(b)$。这不假定 $\mathcal M$ 分别被两个投影保持；
只先在 P 上拆分实际输入，再把合并泛函限制回同一个 $\Omega\in\mathcal M$。

设 $\operatorname{pp}_{X\le0}$ 保留有限 Laurent 展开的非正次数，定义
$$
K_+(X)=\operatorname{pp}_{X\le0}
       \big((1-X)^{-1/3}\Psi_\star(X)\big),\qquad
K_-(X)=\operatorname{pp}_{X\le0}
       \big((1-X)^{-2/3}\Psi_\star(X)\big),
$$
$$
W_+(b)=bK_+(1-b^3),\qquad
W_-(b)=b^2K_-(1-b^3).
\tag{1651.7}
$$
$K_\pm$ 是 $X^{-1}$ 的次数至多 $k-1$ 的多项式。故 $W_\pm$ 的有限极只在
三点 $b^3=1$，而无穷远极阶分别至多一、二。

在所选 $b=1$ 支，$W_\pm-\Psi_\star=O(X)$。
原 $\nu_\pm$ 在 CM 至多是一个 p 倍简单极；乘上这个差没有留数。
同时
$\nu_+W_+\,db$ 与 $\nu_-W_-\,db$ 的完整 $\mu_3$ 字符都平凡。
因此三点的留数相同，且 $X=z^3$ 的 ramification 为三，准确给
$$
\boxed{\quad
\operatorname{Res}_{z=0}\nu_b\Psi_\star\,db
=\sum_{\xi^3=1}\operatorname{Res}_{b=\xi}
  (\nu_+W_++\nu_-W_-)\,db .
\quad}
\tag{1651.8}
$$
这里左边等于三倍 $b=1$ 的留数，右边亦然；没有再加三次平均或别的 fine trace。
此步骤同时运输 $\nu$ 的首 p 位、实际 CM 简单极和整核的外系数。

## 4. 全部 SS 两项主部与无穷远

写
$$
S_\pm=\mathcal S(\overline{\Omega_\pm}),\qquad
\nu_\pm=\widetilde S_\pm+pT_{1,\pm}\pmod{p^2}.
$$
R1546、R1555 在每个 $A(s)=0$ 给
$$
\operatorname{PP}_sT_{1,\pm}
=\frac{a_{-2,s}(S_\pm)}{(b-s)^2}
 +\frac{a_{-1,s}(S_\pm)}{b-s}.
$$
原 $H(\mathcal B_s(0))/p$、simple coefficient 与所有实际 $\Gamma$ 均保留在
这些已定系数中。不把 SS 点的实际 lift 换成 Hasse 零 lift。

定义
$$
D_\star(\Omega)=\sum_{A(s)=0}\sum_{\epsilon\in\{+,-\}}
 \left\{a_{-1,s}(S_\epsilon)\overline W_\epsilon(s)
       +a_{-2,s}(S_\epsilon)\overline W_\epsilon'(s)\right\}.
\tag{1651.9}
$$
和式取全部几何 SS 根一次；也可取各闭点的原域迹一次，不能两者叠加。
外部输入系数不作 Frobenius。
$W_\epsilon$ 在 SS 正则，故 double pole 的留数准确是 $a_{-2}W'$；
没有把它并入 simple coefficient。

(1555.19–21) 使 $\nu_\pm$ 成为同一个 $\mathbf P^1_b$ 上的模 $p^2$ 有理函数，
有限极只有 SS 和三个 CM，且无穷远极阶至多 $m-1$。
p 倍极的横截面提升可任取同余的坐标，因为
$p/(x+pa)=p/x\bmod p^2$；但这不改动 $a_{-1}$ 已含的 actual $H_0$。
原有理 differential 的留数定理遂给
$$
\sum_{\xi^3=1}\operatorname{Res}_{b=\xi}
       (\nu_+W_++\nu_-W_-)\,db
=-pD_\star(\Omega)-C_\star(\Omega)\pmod{p^2},
\tag{1651.10}
$$
其中
$$
C_\star(\Omega)=\operatorname{Res}_{b=\infty}
                 (\nu_+W_++\nu_-W_-)\,db .
\tag{1651.11}
$$
本篇的 (1651.9) 是 ordinary 底曲线上的留数和，不是 R1608 的 raw-node
Picard packet。故不另添该文的 Weil、connected-line、normalizer 或
ramification trace。那些数据已经进入 $\nu$、$a_{-1}$、$a_{-2}$ 的实际来源。

## 5. $C_\star$ 是原 $\Theta_{\rm phys}$ 的一个短 cusp 行

固定 R1630 的同一个 $q=q_6$，并写真实物理微分
$$
\omega_b=k_b(q)\,\omega_{\rm Tate}.
$$
$k_b$ 在该 cusp 的阶恰为一；其整首单位由同一个物理 Tate 框固定，
不设为一。字面 $H$ 的整尖常数也不归一。
R1555 §4 已证明 $q_6$ 与 $1/b$ 是同一未分歧参数，故在本步不额外除六。

R1630.3 的真正 q-expansion 是
$$
\Theta_\epsilon(q):=\Theta_{\rm phys}(\Omega_\epsilon)(q)
=12r(q)^{2k+1}\mathcal A(b(q))\nu_\epsilon(b(q))k_b(q)^{2p+2}.
$$
置
$$
J_\epsilon(q)=
\frac{q\,b'(q)W_\epsilon(b(q))}
 {12r(q)^{2k+1}\mathcal A(b(q))k_b(q)^{2p+2}} .
\tag{1651.12}
$$
于是直接换参得
$$
\boxed{\quad
C_\star(\Omega)=
\operatorname{CT}_{q}
  \{J_+(q)\Theta_+(q)+J_-(q)\Theta_-(q)\}.
\quad}
\tag{1651.13}
$$
这个定义保留 $q\,b'$、$k_b$、字面 $\mathcal A$ 及全部相位的首 p 位。

次数可在同一物理框逐项核：
$\operatorname{ord}_qr=-3$，
$\operatorname{ord}_q\mathcal A=-(m-1)$，
$\operatorname{ord}_qk_b=1$，所以 (1651.12) 的分母阶为
$$
-3(2k+1)-(m-1)+(2p+2)=m.
$$
而 $q b'$ 极阶一，$W_+,W_-$ 的极阶至多一、二。
因此
$$
J_+\in q^{-m-2}W[[q]],\qquad
J_-\in q^{-m-3}W[[q]]\pmod{p^2}.
$$
$\Theta_\pm$ 在 cusp 至少一阶零，故
$$
\boxed{\quad
C_\star(\Omega)=
\sum_{j=1}^{m+2}[q^{-j}]J_+\ a_j(\Theta_+)
+\sum_{j=1}^{m+3}[q^{-j}]J_-\ a_j(\Theta_-)
\pmod{p^2}.
\quad}
\tag{1651.14}
$$
所有 Fourier 下标严格小于 p。式中仍保所有 j，包括不能直接用
R1630.8 的 good-Hecke 首系数公式代换的偶数或坏素数下标。

(1651.14) 使用的是 actual $\Theta(P/p^2P)$，不是同权任意 cusp 空间。
R1630.10 的原 $12p$ 检测和 R1268 的整正则模使每个这里的实际 Fourier
泛函可唯一写成 $\ell_{\rm phys}$ 复合原 Hecke order 的元素；
它们也可用该文原有限 good-Hecke 基整线性合成。
对 $(j,6p)=1$，准确元素是
$\chi_j\zeta_6^{-j_0\epsilon_j}\mathsf T_j$；
其它 j 必须保留这次真正有限合成，不能径称 $\mathsf T_j$。
本篇不更换原 $e_{\rm phys}$ 或校准单位。

## 6. 在同一个 I 内的可除性

合并 (1651.6)、(1651.8)、(1651.10)，得到完整 actual 等式
$$
\boxed{\quad
[\zeta^m]P_{p+3/2}(\widehat x_\star,\zeta)\widehat g_\Omega
=-K_\diamond\{C_\star(\Omega)+pD_\star(\Omega)\}
\pmod{p^2}.
\quad}
\tag{1651.15}
$$
所有泛函先在 $\mathcal M$ 上同时读取，通过
$(M^{\rm sat})^*\simeq I$ 解释为 I 的元素。

左边约模 p 正是 (1651.1)。所以
$$
C_\star|_{\mathcal M}\in pI/p^2I .
\tag{1651.16}
$$
这不是由它在 $\mathcal R/p\mathcal R$ 的像为零推出；它直接由原共同根
和 (1651.15) 在 I 中推出。于是
$$
\boxed{\quad
\overline{\frac1p[\zeta^m]
 P_{p+3/2}(\widehat x_\star,\zeta)\widehat g_\Omega}
=-\bar K_\diamond
 \left\{\overline{C_\star(\Omega)/p}+D_\star(\Omega)\right\}
\quad\text{于 }I/pI .
\quad}
\tag{1651.17}
$$
只对完整 (1651.14) 的和作除法；各 Fourier 系数和两个 deck 的部分和
不分别声称被 p 整除。

若把 whole lift 改成 $\Omega+p\Omega'$，$\Omega'\in\mathcal M$，
则 $C_\star/p$ 的变化为 $\overline C_\star(\Omega')$。
由 (1651.15) 的约化与原共同根，这一变化为零。
所以 (1651.17) 确在原 $\mathcal M/p\mathcal M$ 上有定义。
对任意 ambient $\Omega'\in P$ 没有这个消失，不能借它自由修正分子。

改变 $\widehat x_\star$ 的首 p 位只引入 $R_0'(x_\star)$ 的共同倍数，
同 R1642 的 Hensel 导数商一致。若为了显示而改变实际
$A_\diamond,K_\diamond$ 的首 p 常数，须同步作同一个 kernel 比较；
本篇直接保留它们，未作这种换元。

## 7. 代入完整障碍：SS、全局高度二源、top 和上尾

为缩写记
$$
\begin{aligned}
G_\star(\Omega)={}&
-[\zeta^m]P_{3/2}(x_\star,\zeta)\mathfrak f_\vartheta(\zeta)g_\Omega(\zeta)\\
&+[\zeta^{m+p+1}]
 \{\vartheta^{-p-1}P_{3/2}(x_\star,\zeta)
       -\tfrac35P_{5/2}(x_\star,\zeta)\}g_\Omega(\zeta)\\
&+C_{\rm high}w_0^{2k}[\zeta^m]J(x_\star,\zeta)g_\Omega(\zeta),
\end{aligned}
\tag{1651.18}
$$
其中 $\mathfrak f=v_{2,F}/h_F^{p+1}$ 是 R1611、R1642 的同一个全局物理函数，
$\mathfrak f_\vartheta$ 是其 actual CM 拉回；
$\vartheta^{-p-1}$ 不作旧同名参数的化简。
$C_{\rm high}$、$P_\alpha$、$J$ 以及实际 high $\Gamma$ 全沿 R1642。
两个有极项仍在同一参数先合成，未用全局 residue 定理分别删掉其中一项。

原完整下一 p 障碍现在准确为
$$
\boxed{\quad
\bar C_*^{-1}\operatorname{Ob}(w_0)
=
-\bar K_\diamond
 \left\{\overline{C_\star/p}+D_\star\right\}
+G_\star
\quad\bmod \mathbf kR_0'(x_\star).
\quad}
\tag{1651.19}
$$
因此原共同根可提升，必须有以下 **同一实际 $\mathcal M$ 上**的有限行关系：
$$
\boxed{\quad
\overline{C_\star/p}+D_\star-\bar K_\diamond^{-1}G_\star
\ \in\ \mathbf kR_0'(x_\star).
\quad}
\tag{1651.20}
$$
这同时保留 non-CM SS 的 simple 和 double 两项、literal $H_0$、
原 $v_2$ 全局源、临界四分之一补正、高 top 与全部上尾。
第一项现在是 (1651.14) 的 actual 短 cusp Bockstein，不再是一个没有
全局来源的局部 regular 常数。

## 8. 当前新增限制与尚未闭合的最后门

(1651.20) 给可直接逐基比较的额外必要条件：在原
$M^{\rm sat}/pM^{\rm sat}$ 中，任何杀 $R_0'$ 的真实向量都必须使
左边的同一个有限 cusp、SS 与 high 行组合为零。
若能找到一个使该组合非零的原向量，就排除原共同根提升。

这里没有从其 ambient 短 Fourier 行非零推此结论。
$\mathcal M$ 仅按原 even-Hecke 和饱和构造；odd-Hecke 及坏下标的有限合成
可在 P 中计算，但不能据此扩大 $\mathcal M$。
同样，(1651.9) 的全 SS 留数和不能只保 double PP；
(1651.14) 不能用一个任意全纯 cusp lift 代实际 meromorphic $\Theta$；
(1651.17) 不能在 I 以外进行除 p。
这些量词保留了原全部 inactive 因子和 $(I\cap p\mathcal R)/pI$。

本篇尚未证明 (1651.20) 的左边在原导数商非零。下一问题已缩为原真实
短 cusp Bockstein 与已列全局几何行在 $V_{\mathcal M}$ 上的比较，
而不是再选择一个局部 $\nu$ 的提升。O0–O6 及最终目标仍 OPEN。

## 来源与核验

- R1642.4、17、20–25：同一个 actual CM reader、全局高度二源、原 I 内除 p、critical/top/上尾和 Hensel 商。
- R1486、R1275.1–4 及原 physical Hodge–Honda KS 札记 KH.5–10：同一 char0 connection、CM 初值、两个水平解与实际 B1。
- R1555.3–5、7–18、19–25：完整 ordinary trace、真整 scalar 与 deck 运输、三 CM 简单极、全部 SS 双极、same q6 及 cusp 次数。
- R1630.3、8–14：实际 meromorphic cusp 对象、所有尖单位、原 12p 检测、整 Hecke 正则模和固定 $a_1$ 相位。
- R1268、R1273、R1560：同一实际 $\mathcal M$、参考提升和 I 的对偶，不经 ambient 模 p 嵌入。

O2 独立核了 (1651.2–3) 的常数矩阵和有限次数误差范围，以及
三 CM 的 $\mu_3$ 权、$X=z^3$ 的唯一三倍、$W-\Psi=O(X)$ 对真 p 简单极无留数、
SS 的 $a_{-1}W+a_{-2}W'$ 和不叠加 node trace；另逐项核了同一 q6 的真实 cusp 分母阶 m、两个核的下界 −m−2/−m−3、短窗 m+3<p 和完整求和后才能除 p。全文未运行数学程序。


主会话终核：全文逐式审读，并重读 R1275 的同一标记点/实际连接和 KH.5–10 的水平基比较、R1555.17–25 的全有限极及真正 cusp 次数、R1630.3/.8–14 的物理截面与有限整检测、R1642.21–25 的完整障碍。手核 t=ξ/B₁ 的幂及 H₁=H_F′(0)B₁，故 K◇ 的 θ、B₁ 和负号均固定；替换误差先按特征零次数界丢弃，未将 1/p 周期直接约化。两个核 W−Ψ=O(X) 仅去无留数项，所有 CM 首 p 简单极、SS 两主部、actual 首 p 正则项和 cusp 相位保持。最后只在真实共同根的原 I 内对完整有限行除 p；(19–20) 同时保留 R1642 的高度二、critical/top 和上尾。O2 已另核文末列明的局部/端点及次数范围。本文给实际限制式，不宣称 whole-MW 非零或原最终目标完成。
