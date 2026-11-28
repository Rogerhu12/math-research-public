# R1253：实际 CM 全纯微分与低阶 SS 主部的 Serre 配对

日期：2026-11-28。**已证明。** 在 [R1229](R1229-original-CM-Cartier-primitive-and-Frobenius-trace.md)、[R1249](R1249-original-Hahn-jets-and-actual-CM-input-moments.md) 的同一范围 $p=6N+5\equiv11\bmod12$、$p>37$，$m=3N+2$、$\ell=2N+1$，取 $B=b^3$、$r=1-B$、$A=bQ(B)$、$g=r^{N+1}A$、$u^m=g$。以下在实际特殊纤维工作。对 $S\in\mathbf F_p[B]_{\le N}$ 和任意 $T\in k[b]_{\le m-2}$ 定义
$$
\alpha_S=\frac{bS}{uA^2}db,\qquad \beta_T=\frac{uT}{rA}db,\qquad c_S=[B^\ell]r^{\ell+1}S.
$$
R1249.6 的同一提系数给 $\mathcal C(\alpha_S)=c_S db/u$，因为 $u^p=u r^{\ell+1}A^2$、$\deg_b(b r^{\ell+1}S)<2p-1$。$\alpha_S$ 在 SS 点的极阶至多 $m+2<p$，在 CM 与无穷远正则，且 Cartier 像全纯使每个留数为零。$\beta_T$ 全纯：在 SS 阶至少零，CM 阶至少 $N$，无穷远阶至少 $m-2-\deg_b T$。因而在每个 SS 点 $s$ 可取无常数的有限极部 $f_s$，使 $\alpha_S-df_s$ 正则。以下显示式固定主部与 Serre 配对的符号：
$$
P(S,T)=\sum_{A(s)=0}\operatorname{Res}_s(f_s\beta_T).
\tag{1253.1}
$$
这是上述二类输入的主部上同调类与全纯 $\beta_T$ 的 Serre 配对。

## 1. 真实局部及全局主部

取 $z=u$ 为 SS 参数，$g'_s=r_s^{N+1}A'_s\ne0$，
$b=s+z^m/g'_s+O(z^{2m})$。置 $L=bSr^{2N+2}/g'$、$M=Tr^N/g'$。直接微分 $z^m=g$ 给 $\alpha_S=m z^{-m-2}L(b)dz$、$\beta_T=mM(b)dz$。因此全部负幂的原函数是
$$
f_s=-\frac{m}{m+1}L_s z^{-m-1}-\frac{mL'_s}{g'_s}z^{-1}.
\tag{1253.2}
$$
用 $\mathscr DA=0$ 在 $A(s)=0$ 得 $A''_s/A'_s=4s^2/r_s$。再由 $g=r^{N+1}A$ 得 $g''_s/g'_s=3s^2/r_s$。于是
$$
L_s=sS(s)r_s^{N+1}/A'_s,\qquad L'_s=r_s^{N+1}(S+sS'-4s^3S/r_s)/A'_s,
$$
$$
M_s=T(s)/(r_sA'_s),\qquad M'_s=(T'-s^2T/(2r_s))/(r_sA'_s).
$$
各未注明点值均在 $s$，撇号是 $b$ 导数。这些式子没有除 $s,S,T$。将 $\beta_T$ 的常项与 $z^m$ 项代回，得到
$$
P(S,T)=-m^2\sum_s\frac{2sST'+sS'T+(1-5s^3/r_s)ST}{r_s(A'_s)^3}.
\tag{1253.3}
$$

还可用真正的全局主部去掉 $z^{-m-1}$。唯一 $P_S\in k[b]_{\le m-2}$ 满足 $P_S(s)=sS(s)/(r_s A'_s)$，因为 $A$ 有 $m-1$ 个单根。在 $s=0$ 取值为零。旋转 $b\mapsto\zeta^2b$ 给 $P_S=bR_S(B)$、$\deg R_S<N$，且 $3BrQ'R_S\equiv S\pmod Q$，其中 $Q'$ 指 $B$ 导数，$Q$ 的根均避开 $0,1$。函数 $J=r^{N+2}P_S/u^{m+1}$ 在 CM 阶至少 $m(N+2)-(m+1)(N+1)=2N+1$，无穷远阶至少 $2(m+1)-3(N+2)-(m-2)=0$。因 $-m/(m+1)=1$，它在 SS 的 $z^{-m-1}$ 项恰是 (1253.2) 的首项。减去 $J$ 的主部不改变 (1253.1)，由全局留数定理且 $\beta_T$ 全纯。剩余主部为 $E_{S,s}/z$，其中
$$
E_{S,s}=\frac{(S+sS')/2+3s^3S/(2r_s)-r_sA'_s P'_S}{(A'_s)^2},\qquad
P(S,T)=m\sum_s\frac{E_{S,s}T(s)}{r_sA'_s}.
\tag{1253.4}
$$
确实 $E_{S,s}=(-mL'_s-(r^{N+2}P_S)'_s)/g'_s$，用上式的 $L'_s$ 即得。该表达允许 $s=0$。

## 2. 配至同一指定 CM 全纯向量

R1229 的实际 $G=uH_A(B)$ 满足 $dG=\beta_{T_A}$、$\deg_B H_A=\ell$，故 $h_\ell=[B^\ell]H_A\in\mathbf F_p^\times$。在 SS，$G$ 正则，$df_s-\alpha_S$ 正则。分部求留数后，$G\alpha_S$ 的极仅可在 SS 与无穷远，因而
$$
P(S,T_A)=-\sum_s\operatorname{Res}_s(G\alpha_S)
=\sum_{\infty}\operatorname{Res}(G\alpha_S).
$$
在各几何无穷远用 $t=1/b$。因 $g$ 首项 $b^{2m}$（$N$ 奇）、$m\mid p-1$，有 $m$ 支，$u=\xi t^{-2}(1+O(t))$、$\xi^m=1$，$\xi\in\mathbf F_p^\times$。$G$ 极阶 $2+3\ell=p$，首项 $\xi h_\ell t^{-p}$。$dG$ 全纯，故次数 $-p<i<0$ 的项全部为零，各 $i$ 均不被 $p$ 整除。$\alpha_S$ 在无穷远全纯。由 Cartier 的 Laurent 定义，$\operatorname{Res}(t^{-p}\alpha_S)$ 是输出 $\mathcal C(\alpha_S)$ 在参数 $t$ 的 $dt$ 常系数的 $p$ 次幂。由 $db/u=-\xi^{-1}(1+O(t))dt$，该留数为 $-c_S/\xi$。所以每支贡献 $-c_Sh_\ell$，给
$$
\boxed{P(S,T_A)=-m c_S h_\ell.}
\tag{1253.5}
$$
R1249.3 已给 $c_{T_A}=8(\ell+1)Q_0 C_N/3$ 为单位。对于原 $T_\star$，R1229.6 给 $\mathscr D T_\star=-br^N$。重复 R1249.1 的有限伴随而不除 $Q_0$，$C_\star(x)=\sum w_i[B^i](-r^N)/(i+x)$ 在 $x=1$ 为 $-9L_\star(1)/4$，其中 $w_i=(2/3)_i/i!$、$L_\star(x)=\sum w_i[B^i]T_\star/(i+x)$。另一方面，由终止 Chu–Vandermonde，
$$
C_\star(1)=-\sum_{i=0}^N\frac{(-N)_i(2/3)_i}{(2)_i i!}=-\frac{(4/3)_N}{(2)_N}.
$$
故 $c_{T_\star}=-(\ell+1)L_\star(1)=-4(\ell+1)(4/3)_N/[9(2)_N]$ 也是单位。两种具体 $S$ 的 (1253.5) 同时不为零。

## 3. 准确的 actual special Lie 对偶向量及其范围

R1223.18 的完整评价为 $v_T=-m\sum_t T(t)/(r_t A'_t)e_{t^p}$（$\deg_bT\le m-2$），在 full $M_+$ 的节点基上是同构；这不是 new 部分的维数。R1229.20 原实际型含 $\mathscr B_{\mathcal H}(e_s,e_t)=3\gamma^2\mathfrak B_s^2\mathbf1_{t=s^p}/2$。定义实际 special 向量
$$
\omega_S=-\sum_s\frac{2E_{S,s}}{3\gamma^2\mathfrak B_s^2}e_s.
$$
则原 Gram 的 $s\mapsto s^p$ 与 $v_T$ 的同一 $e_{t^p}$ 逐点配对，(1253.4) 直接给
$$
\boxed{\mathscr B_{\mathcal H}(\omega_S,v_T)=P(S,T),\qquad
\mathscr B_{\mathcal H}(\omega_S,v_{T_A})=-m c_S h_\ell.}
\tag{1253.6}
$$
这里真正的第一槽是上述 $\omega_S$，未将无 $s^p$ 的主部公式认作 $\mathscr B(v_S,v_T)$。

为明确角色，在 $u\mapsto\xi u$ 下 $\alpha_S,\beta_T$ 分别为 $-1,+1$ 角色。在 $\delta:b\mapsto\zeta^2b,\ u\mapsto\zeta u$ 下，$S\in k[B]$ 给 $\alpha_S$ 角色 $\zeta^2$；若 $T=b^aR(B)$，$\beta_T$ 角色 $\zeta^{1+2a}$。因此 Serre 配对在 $a=1,2$ 自动为零，仅 $a=0$ 可见。原 new 的 $T=P(B)+b^2R(B)$ 只有 $2N+1$ 维，另一个 $bR(B)$ 属完整空间中的旧块。实际型的 deck 自伴性使不同 deck 特征空间正交；也可仅把 (1253.6) 限制在原 new 正交投影，$v_{T_A}$ 属该部分，所示单位保持。

特别 $S=Q$ 时 $P_Q=0$（在零点 $s=0$ 亦由因子 $s$），(1253.4) 给 $E_{Q,s}=1/(2A'_s)$，包括 $A'(0)=Q_0$ 的一项。因此 $\omega_Q=-\sum_s(3\gamma^2\mathfrak B_s^2A'_s)^{-1} e_s$ 明确与 R1223 的实际 $Q_{\mathcal H}v_Z=-2m\sum_s(\mathscr DZ)(s)/(\mathfrak B_s^2A'_s)e_s$ 的常数目标同方向。其非零配对对应 R1205 的 $c_Q=\mathfrak c(1)$，而非已在 $\operatorname{im}Q_{\mathcal H}$ 内的向量。式 (1253.6) 证明有这些指定、可写出的 Gram 对偶检测向量；尚未识别 $\omega_{T_A}$ 或 $\omega_{T_\star}$ 为 $v_{T_A},v_{T_\star}$ 或实际整 MW 的原 $v_H$，故不由它宣布 canonical CM 自范数、给定原探针的 CM cross 或 whole-MW 消灭器的指定 jet。全文为纸面证明。
