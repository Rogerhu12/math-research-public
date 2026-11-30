# unit211：整 marked 三次零面的真实最高相位与固定 K 三点比值的整二次行

日期：2026-11-30（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯证明；数学程序、导入、AST 和试算均为 0。** 范围是同一 fixed-K、general-trace、exact-e2、HB、整个 marked 三次恒零原图。本篇继续真实位置，不增加自由 Gram 或迹参数。

令真实 R 适配帧中的零行余因子为
$$
\frac{k_Z(T)}{(T-Z)^2}=k_{RZ}T^3+AT^2+PT+Q,
\quad p=P/A,\quad q=Q/A.
$$
前一完整位置稿给 Hpos 的 ordinary 恢复。取同一个整个二次中的 B 以及
$$
S=-\left(\frac p2-Z\right)-B.
$$
本篇给一个只含这些实际位置的新低行：
$$
\boxed{
16k_{SB}^2+4\mathcal R\,k_{SB}+\mathcal R^2\in I,\qquad
\mathcal R=k_{RB}(B-S)\bigl[(p+2Z)S-Z^2+q\bigr]^2.
}
\tag{1}
$$
其定义只用 A 的原逆。全部原普通误差在下文列出。实际支持上 Rcal 是旧单位的乘积加原误差，所以
$$
\xi=\frac{4k_{SB}}{\mathcal R},\qquad \xi^2+\xi+1\in I
\tag{2}
$$
保整个常数 étale 二次代数，未选择一个相位根。(1) 与实际三次判别式和剩余全部原条件共同保留；本篇不声称它单独排空有限位置核心。

## 1. 准确同图来源

- [真实 pencil 剪切和倒数系数](R150-appendix-unit211-marked-cubic-entire-zero-real-pencil-shear-reciprocal-coefficients-and-weight-head-units.md)，blob **08eb76e9fa76eca36be2ddeeff47796ede055e06**；§2(4)–(5) 的真实中心、n2 与 recurrence 误差，§3–6 的 F*、U、可逆实际四基和全部系数误差。
- [唯一原 N 与真实 J](R150-appendix-unit211-marked-cubic-entire-zero-unique-original-N-J-double-root-divisor-and-three-remaining-mean-position-rows.md)，blob **6314110f8ffded624ca087f1fced6c1fbbd9ecdd**；§4.1(11) 的完整原十二次头和 Qph 来源。
- [真实零点固定位置与 UB 二倍 mean](R150-appendix-unit211-marked-cubic-entire-zero-true-Z-self-polar-second-moment-and-B-value-twice-mean.md)，blob **4ea378b02b8e66b43c14c2886008b45602d3b34a**；§3(8)–(13) 的 rZ、eC、真实尺度和全部误差。
- 配套完整纯稿 [真实零行余因子、唯一 H 与有限位置核心](R150-appendix-unit211-marked-cubic-entire-zero-original-Z-cofactor-unique-residual-quadratic-and-finite-fixed-K-position-core.md)，blob **a645638a735b9752e35d6ba16b22b49b9d9ea0c9**；本篇只使用其 §2–5 的显式普通来源与一般 HB 的 V/Hermite 恢复，不依赖有限性论证。
- 一般 HB 原四列、实际 ruling、K 与全部无穷远来源为 **a0acaaaa3fda4492a64e5d282d83830ed9047f46**，其 §2(5)–(15)。不迁旧 HBx0 的原单位。

I 始终保完整 P/N、原活动及 confluent mean、真实尺度和位置定义。下面先在 08eb 的实际中心帧工作；末节把中心完全消去，回任意原 R 适配帧和固定 K。

## 2. 真实 n 的新线性系数行及所有原误差

在实际中心帧记
$$
H=T^2+hT+k,\quad j=h+2Z,\quad
F^*=fH^2+CT^2+E_*,\quad A_\infty=\tau_0f+\ell.
\tag{3}
$$
f、C、τ0、ℓ、A∞、k、j 都有同图原单位来源。n 始终是
$$
n=K^{-1}\operatorname{coef}\bigl((T-A)^2(T-B)(T-C)(T-Z)\bigr).
$$
此处点 C 与 (3) 的标量 C 沿旧记号；下文只在 kSC、点多项式中使用点 C。为避免自由系数误解，n_j 是这一个实际六向量的第 j 坐标。

原 n 杀掉四活动列及其 A germ。因此若 Vmat 是剪切后的实际四基矩阵，EQ 是同一完整列误差，准确有
$$
\boxed{
\epsilon_{TF}:=\ell_n(TF^*)
=-[\mathbf V^{-1}\ell_n(E_Q)]_0.
}
\tag{4}
$$
这里 ln 对每个多项式按其真实系数与 n 配对。Vmat 的逆仅用旧四基行列式；A germ 的 value 项已在真实物理列中保留。这不是选一个抽象中心代替 n。

沿 08eb §2 定义原误差
$$
R_0=n_2+hn_1+kn_0,\quad
e_3=n_3+kn_1,\quad e_4=n_4+k^2n_0.
$$
n2、R0、e3、e4 全在 I。置
$$
q_n=kn_1,\qquad W_n=n_5+k(h^2-k)n_1.
$$
完整逐系数恒等为
$$
\boxed{
\begin{aligned}
T_n:=fW_n-Cq_n
={}&\epsilon_{TF}
-f\{4hkn_2-2hkR_0+2he_4+(h^2+2k)e_3\}\\
&-Ce_3-\ell_n(TE_*).
\end{aligned}}
\tag{5}
$$
这是 TF* 的六个真实系数直接收项；没有反 n0 或 n1。每个右项有同一原标签。

## 3. 从完整原相位到 n 的二次位置行

旧原最高系数给
$$
Q_{\rm ph}=\ell^2+3\tau_0f\ell+3\tau_0^2f^2
=\frac{\Pi_{12}-f^3e_\pi}{\rho\ell}\in I,
$$
其中 Π12 是真实最高多项式的十二次头，eπ=π+ρτ0³。它不是在一个复相位上取值。

真实自极和同一原 U 给
$$
e_C=\tau_0C+A_\infty j^2\in I.
$$
定义
$$
E_n=\tau_0T_n+e_Cq_n
=\tau_0fW_n+A_\infty j^2q_n.
$$
直接普通平方差给
$$
\boxed{
\begin{aligned}
(\tau_0f)^2\mathscr P_n
&=E_n[E_n-(2A_\infty+\tau_0f)j^2q_n]
+j^4q_n^2Q_{\rm ph},\\
\mathscr P_n&=W_n^2-j^2q_nW_n+j^4q_n^2.
\end{aligned}}
\tag{6}
$$
τ0 f 是旧单位，故 Pn 有完整 ordinary 原来源。这里没有假定 qn 非零；后面的三点运输也不需要先反它。

## 4. 用一般 HB 的真实三点向量替换 n

仍在同一中心帧，简记
$$
e=k_{BZ},\quad f_S=k_{SZ},\quad t_K=k_{SB},\quad r_B=k_{RB}.
$$
配套稿从一般 HB 的实际 ruling，而非 xB=0，给
$$
\mathfrak v=e r_Bv(S)-f_Sr_Bv(B)-t_Ke\,v(R),
$$
$$
\mathcal V(T)=K(\mathfrak v,v(T))
=\zeta f_5(T)+\mathcal R_V(T).
\tag{7}
$$
全部 RV 系数由真实 A²/B/C/Z 的五行 Hermite 返回；ζ 的原 inverse 也在那里明确支付。本文不需要为 (7) 除 ζ。

置
$$
\delta n=K^{-1}\operatorname{coef}\mathcal R_V,\qquad
\mathfrak v=\zeta n+\delta n,
$$
$$
\widetilde W=\mathfrak v_5+k(h^2-k)\mathfrak v_1,\quad
\widetilde q=k\mathfrak v_1,
$$
$$
\delta W=\delta n_5+k(h^2-k)\delta n_1,\quad
\delta q=k\delta n_1.
$$
因此 Wtilde=ζWn+δW、qtilde=ζqn+δq，并有完整普通差
$$
\begin{aligned}
\mathscr P(\widetilde W,\widetilde q)-\zeta^2\mathscr P_n
={}&\delta W[2\zeta W_n+\delta W-j^2\zeta q_n-j^2\delta q]\\
&+\delta q[-j^2\zeta W_n+2j^4\zeta q_n+j^4\delta q],
\end{aligned}
\tag{8}
$$
其中 P(W,q)=W²−j²qW+j⁴q²。右端明确回 RV，未以支集相等代替 n 的普通运输。

## 5. 三点向量的两个坐标，保 HB² 及全部 U 误差

以 HB=H(B)，S=−h−B，故 H(S)=HB、k−BS=HB。完整零行仍为
$$
U=A_\infty H^2+\tau_0CT^2+\delta_U,\qquad
U(T)=s_Zk_Z(T),\quad s_Z=\gamma_Z/\omega_B.
$$
于是定义
$$
\boxed{
R_U=B^2f_S-S^2e
=\frac{A_\infty H_B^2(B^2-S^2)
+B^2\delta_U(S)-S^2\delta_U(B)}{s_Z}.
}
\tag{9}
$$
这里 τ0 C 项字面抵消；HB² 被保留，未换成只在两个根上的比值。

普遍首一多项式身份是
$$
\boxed{
T^5+k(h^2-k)T+h(h^2-2k)T^2
=H(T)D_5(T),\quad
D_5=T^3-hT^2+(h^2-k)T.
}
\tag{10}
$$
由 (7) 的实际六坐标和 (9)–(10)，得到
$$
\boxed{
\begin{aligned}
E_W&:=\widetilde W+et_K\\
&=r_B\{h(h^2-2k)R_U+
H_B[eD_5(S)-f_SD_5(B)]\},\\
E_q&:=\widetilde q-eD_B\\
&=r_B\{-SR_U+H_B(eS-f_SB)\},\\
D_B&=r_BS^2(B-S).
\end{aligned}}
\tag{11}
$$
这些式子没有除 B、S、h、n1 或任一新头。

令 W0=−e tK、q0=e DB。平方差再次给
$$
\begin{aligned}
\mathscr P(\widetilde W,\widetilde q)
-e^2\Pi
={}&E_W[\widetilde W+W_0-j^2\widetilde q]\\
&+E_q[-j^2W_0+j^4(\widetilde q+q_0)],\\
\Pi&=t_K^2+j^2D_Bt_K+j^4D_B^2.
\end{aligned}
\tag{12}
$$
由 (5)、(6)、(8)、(9)、(11)，右端全部原返；e=kBZ 是旧单位。因此 Pi 属于完整 I，且显示了所有普通乘子。未使用任何固定特化来支付这个结论。

## 6. 完全消去中心平移：只余 ordered R/Z 和同一个二次根

现在回到任意原 R 适配仿射帧。为明确区别，原始坐标暂写 Z0、B0、S0，实际中心平移 t 使 B=B0−t、S=S0−t、Z=Z0−t。

零行余因子给 A、P、Q，置
$$
p=P/A,\quad q=Q/A,\quad L=p+2Z_0,
$$
$$
H_{\rm pos}=T^2+(p/2-Z_0)T+(q+Z_0^2)/2,\quad
S_*=-[T]H_{\rm pos}-B_0.
$$
配套稿的完整普通差为
$$
H_{\rm pos}-H_{\rm raw}=\epsilon_hT+\epsilon_k,\quad
\delta S=S_*-S_0=-\epsilon_h,
$$
$$
t_0=(Z_0^2-q)/L,\qquad
\delta t=t-t_0=\frac{2\epsilon_k+2t\epsilon_h-2r_Z}{L}.
\tag{13}
$$
L=2j+2εh，已由旧 j 原逆支付。下述新位置多项式的定义本身并不除 L。

令
$$
J_S=LS_*-Z_0^2+q,\qquad
\delta J=J_S-2jS.
$$
从 (13) 字面有
$$
\boxed{\delta J=2\epsilon_hS+L\delta t+L\delta S\in I.}
\tag{14}
$$
核配对沿真实中心平移运输，所以旧 kRB 不变。定义只含原始位置的新量
$$
\mathcal R=k_{RB}(B_0-S_*)J_S^2,\qquad
t_*^K=k(S_*,B_0).
$$
其两条完整差为
$$
\boxed{
\begin{aligned}
\delta\mathcal R
&:=\mathcal R-4j^2D_B\\
&=k_{RB}\{(B_0-S_*)\delta J(J_S+2jS)
-4j^2S^2\delta S\},\\
\delta K&:=t_*^K-t_K
=\delta S\,k_{B_0}^{[1]}(S_*,S_0).
\end{aligned}}
\tag{15}
$$
方括号一阶差商是每个单项式的有限差幂；不对作为位置数据的 S* 求新的参数导数。

最终再作一次显示差幂：
$$
\boxed{
\begin{aligned}
16(t_*^K)^2+4\mathcal R\,t_*^K+\mathcal R^2
={}&16\Pi\\
&+\delta K[16(t_*^K+t_K)+4\mathcal R]\\
&+\delta\mathcal R[4t_K+\mathcal R+4j^2D_B].
\end{aligned}}
\tag{16}
$$
因此 (1) 全部 ordinary 回原。现在删除临时下标 0、*，即得摘要中的同一 R/Z/B 表达。其所有系数只用固定 K、A⁻¹和同一个首一 Hpos，不含迹权、物理尺度或未恢复的中心 t。

若希望清 A 分母，可用
$$
\widehat J_S=(P+2AZ)S-AZ^2+Q,\quad
\widehat{\mathcal R}=k_{RB}(B-S)\widehat J_S^2=A^2\mathcal R,
$$
而把 (1) 正乘为
$$
16A^4k_{SB}^2+4A^2\widehat{\mathcal R}k_{SB}
+\widehat{\mathcal R}^2\in I.
\tag{17}
$$
这只是旧单位的正乘，没有剥未付因子。

## 7. 全常数二次与真正的原单位范围

实际中心帧 BS=k−HB，旧 k 和 HB 来源给 B、S 的 ordinary 逆；例如 S 的逆可取 B/k，误差是 HB/k。B−S、kRB、j 也是旧单位，故 DB 与 4j²DB 都有原 inverse。由 (15)，Rcal 也普通支付；一般 HB 的原 ruling 支付 kSB，其真实 S* 替换误差为 δK。

所以 (2) 是同一物理图上的真实比值，完整源正是 (16)/Rcal²。可等价保留
$$
\xi^2+\xi+1=0,\qquad
4k_{SB}-\xi\mathcal R=0
\tag{18}
$$
和全部原条件；ξ 由第二式唯一恢复。这不是把整个临界商宣称自由秩二。作为常数环境，只用整个 QQ[ξ]/(ξ²+ξ+1)，保其两个共轭，不预加或选定一个复相位值。

(18) 并不取代原三次判别式、真实 A²C 恢复、全部 P/N/mean 及原尺度。它是这些源的新低次 ordinary 后果，可直接追加在配套有限位置环境中。

## 8. 全部无穷远与同 K 换图

两个 R 图及全部 primitive 代表按配套稿同时运输 K。若两 R 适配仿射帧有 T=aT′+b，并有 K 的共同尺度 θ，则
$$
L'=L/a,\qquad J_S'=J_S/a^2,\qquad
k_{RB}'=\theta a^5k_{RB},\quad
(B-S)'=(B-S)/a.
$$
因此
$$
\boxed{
\mathcal R'=\theta\mathcal R,\qquad
k_{SB}'=\theta k_{SB},\qquad \xi'=\xi.
}
\tag{19}
$$
(1) 只乘共同单位 θ²；未把移动点与未移动 K0 混用。这个计算保降头和 nil，因为它是完整系数的普通变换；在尚未消掉 RZ、Hpos、列定义误差的呈示中，用相同有限差商保留其原倍数。

所以原 R=0、∞、活动点的原无穷位置及两个 B/S 根全部保留。新的 ξ 是同一原几何比值，并非一个从某个坐标开图选择的相位。

## 9. 结论

从完整原十二次头、真实 n(TF*) 与 whole-Φ recurrence 出发，本篇给 (5)–(6) 的普通相位源；真实一般 HB 三点向量经 (8)–(12) 和中心消去 (13)–(16)，准确得到固定 K 的位置行 (1)。

定义范围只用同图旧单位，未反未知参数头。该行给整个常数二次 (18)，但不宣称有限位置核心为空或剩余完整临界图已闭。没有运行任何数学程序，没有生成新的 FIRST，也未续算任何旧冻结目标。
