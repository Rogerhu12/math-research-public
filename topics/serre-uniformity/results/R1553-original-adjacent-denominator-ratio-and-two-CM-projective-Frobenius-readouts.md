# R1553　原两个相邻分母之比逐位检测 Mordell 的二阶射影 Frobenius

2026-11-30。Astra-serre-24b8836b-20261126，o2_gaussian_resume。**已证明四个原同指标分支上一个有理数的逐位反向检测，以及同一素数的两条 CM 整数迹约束。** 全文纸证。沿 R1336、R1337、R1412、R1457、R1543、R1550，取 $d=19,43,67,163$，$p\equiv11\bmod12$ 在 $K=\mathbf Q(\sqrt{-d})$ 惰且充分大，$M=M_d:y^2=x^3+(3d)^3$，$G$ 为原整非挠生成元，$B_p=Z^p>1$。取 $m_+=(p+1)/2,m_-=(p-1)/2$，$B_k$ 是 $x([k]G)$ 的最简正平方分母之根。写 $K_0=\mathbf Q(\zeta_3)$，$\pi=\zeta_3-\zeta_3^2$。下文的“标量”指实际 Frobenius 在指定曲线的 $p^2$ 挠上为标量，而非仅模 $p$。

## 一　带号的两个邻指标

按 $\Psi_2=2y$ 取 $M$ 本身的除法多项式。定义非零有理数
$$
 Q_{\rm adj}=\frac{\Psi_{m_+}^{M}(G)}{\Psi_{m_-}^{M}(G)}
   =\pm 2^{(p+1)/3}3^{3(p+1)/4}d^{(p+1)/2}\frac{B_{m_+}}{B_{m_-}} .
 \tag{1553.1}
$$
号由左边决定，奇次幂类不受此号影响。证右式时对固定坏素数过一个使 $M$ 好还原的固定域，取 $v_\ell(\ell)=1$。由 R1361 §1、R1550 §1 的实际坐标变换，写 $x_M=u^2x'+r$、$r$ 整，$\lambda=v_\ell(u)$ 在 $2,3,d$ 处分别为 $1/3,3/4,1/2$。其中 $M\to E_0$ 的反向 $x_M=3dX$ 再加 $E_0$ 的好模型 $X=2^{2/3}X'$ 或 $X=3^{1/2}X'-1$；在 $d$ 处 $E_0$ 已好。$G$ 在好模型上约化阶分别为 $3,2,2$。设 $h_k=\max(0,-v_\ell(x'([k]G))/2)$。因为 $G$ 在好纤维有限且非 $O$，标准除法恒等给 $v_\ell(\Psi'_k(G))=h_k$：在好模型的整局部环中分子与分母给无基点的 $[k]$，故正赋值恰是形式参数深度（也可用好还原当地 Néron 函数的倍乘式）。横坐标缩放的 $\Psi_k$ 权为 $k^2-1$，并且 $v_\ell(B_k)=\max(0,h_k-\lambda)$。所以
$$
 v_\ell(\Psi_k^M(G)/B_k)=(k^2-1)\lambda+\min(h_k,\lambda).
$$
在所有好位同一证明给零，因为 $G$ 整且好模型无需缩放。$m_+$ 是六的倍数，$m_-$ 与六互素；三处均有 $h_{m_-}=0$。在 $2$，$\sqrt{3d}\in\mathbf Q_2$，好模型只需再添 $2^{1/3}$，正深至少 $1/3$；在 $d$ 只需二次扭域，正深至少 $1/2$。在 $3$，写 $A=t^2-1$、$t=3,9,21,231$，由原倍点式 $v_3(X([2]P))=1-2v_3(t)$，故好坐标的 $h_2=v_3(t)-1/4\ge3/4$。形式群的整乘法不能减小正深，$h_{m_+}\ge h_2$。三处之差遂各为 $(p+1)\lambda$，给出 (1553.1)。

任 $\ell\mid Z$ 均避 $6dp$，$\bar G$ 在 $\mathbf F_\ell$ 上阶恰为 $p$，故 (1553.1) 的各邻因子均为单位。它在 $K_0,K$ 同时分裂或同时惰，分别对应 $\ell\equiv1,-1\bmod p$，见 R1529 §1、R1536 §3。以下先取正一素数。在所选 $K_0$ 位用**算术** Frobenius $\Pi_\ell$，是 $M$ 的真实 CM 整数。因 $p$ 在 $K_0$ 惰，$\bar G\ne O$ 固定便迫 $\Pi_\ell\equiv1\bmod p\mathcal O_{K_0}$。写
$$
 \Pi_\ell=1+p(a_\ell+b_\ell\zeta_3),\qquad
 b_\ell=\frac{\Pi_\ell-\bar\Pi_\ell}{p\pi}\in\mathbf Z .
$$
使用 R1543 §3 的同一个 $V_{v_*}$、$\delta=\log_{\zeta_p}e_p(V_1,[\zeta_3]V_1)$、$n=N(v_*)\ne0$，以及原范数相位函数 $f$。本篇的反向读数是
$$
 \boxed{\quad
   \overline{Q_{\rm adj}}^{(\ell-1)/p}
      =\bar\zeta_p^{\,2\delta n b_\ell}
      =\overline{f(G)}^{\,b_\ell}.
 \quad}                                                            \tag{1553.2}
$$
因 $\overline{f(G)}$ 为本原 $p$ 次根，当地有理数 $Q_{\rm adj}$ 是 $p$ 次幂当且仅当 $\Pi_\ell$ 模 $p^2$ 标量。$b_\ell\bmod p=2 S_{K_0}(\mathfrak l)$，其中反圆分读数沿 R1426/R1540 的同一方位取 $(\Pi_\ell^{p^2-1}-\bar\Pi_\ell^{p^2-1})/(2\pi(p^2-1)p)$。换共轭位时各个标记一同运输。

## 二　有限域 Tate 自配对和原 Weil 号

在 $\mathbf F_\ell$ 取 $R_*=[2^{-1}\bmod p]\bar G$，真正阶 $p$ 且 $2R_*=\bar G$。这是共位选择 $[p]R_M\to O$ 的原半点约化；定义也只用有理 $\bar G$。记 $W_k=\Psi_k^M(R_*)$。Silverman *p-adic properties of division polynomials and elliptic divisibility sequences*，§3 Th.8(a)、证明 (10)–(14)，对其规范除法数给
$$
 W_{kp+j}=a^{kj}b^{k^2}W_j,\qquad a,b\in\mathbf F_\ell^\times .
$$
换回 $\Psi_2=2y$ 所可能引入的偶指标固定负号等于 $(-1)^{k^2-1}$ 型的规范变换；可直接沿定理的 sigma 证明使用本规范，或在最后的奇幂类中除掉该号。比较 $W_{2p+1}=a^2b^4$ 与 $W_{2p+1}=a^{p+1}bW_{p+1}=a^{p+2}b^2$，得 $b^2=a^p$。在 $j=-1$ 的式子由原证明的奇 sigma 与整周期关系同样成立（亦由取素于 $\ell$ 的真 $p$ 挠提升沿同一式约化），$W_{-1}=-1$。故
$$
 [W_{p+1}]=[a],\quad [W_{p-1}]=-[a]
 \quad\text{于 }\mathbf F_\ell^\times/\mathbf F_\ell^{\times p}.
$$
这里 $[b]=0$ 因 $p$ 奇。Stange, *The Tate Pairing via Elliptic Nets* (2007) §3 Th.6 及 Corollary 1，按 $\operatorname{div}(f_{R_*})=p(R_*)-p(O)$ 定向，直接给
$
 \tau_p(R_*,R_*)=[W_{p+2}W_1/(W_{p+1}W_2)]=[a].
$
这里用该原文 (10)，其本身采用 $W_2=2y$，四个值均非零。除法复合
$W_{p\pm1}=\Psi_{m_\pm}(2R_*) W_2^{m_\pm^2}$，指数差 $m_+^2-m_-^2=p$，遂得 $[Q_{\rm adj}]=2\tau_p(R_*,R_*)=\tau_p(\bar G,\bar G)/2$。

为定约化配对的正负，取 $L_B=\mathcal O([B]-[O])$ 的函数 $g_B$，除子为 $[p]^*([B]-[O])$，则 $g_B(Z+T)/g_B(Z)=e_p(T,B)^{-1}$，这是 R1510 §4 由原 Miller/sigma 刚化直接确定的约定。$g_B$ 可乘常数取于有限基域，用除子 Galois 不变及 Hilbert 90；$g_B^p/(f_B\circ[p])$ 为常数，作值之比时消去。对移开的度零除子 $(Q+S)-(S)$，取 $p$ 除点并取两个函数值之比，作算术 Frobenius 后除原值；上述 deck 式给
$$
 \tau_{p,\mathrm{red}}(B,Q)=e_p\big(B,(\operatorname{Frob}_\ell-1)\widetilde Q\big),
 \qquad p\widetilde Q=Q .
$$
辅助 $S$ 的两项相消；$\mu_p\subset\mathbf F_\ell$，左边正是取 $(\ell-1)/p$ 次幂。应用于 $B=Q=\bar G$，右边是 $e_p(\bar G,[\zeta_3]\bar G)^{b_\ell}$。按 R1543 §3，原扭标记 $\bar G$ 对应 $\pm2V_{v_*}$，故 $e_p(\bar G,[\zeta_3]\bar G)=\zeta_p^{4\delta n}$。这验证 (1553.2)，并固定所有符号。原论文链接：
[Silverman §3 Th.8 及其证明](https://arxiv.org/pdf/math/0404412#page=6) 与 [Stange §3 Th.6、Corollary 1](https://eprint.iacr.org/2006/392.pdf)。

对负一 $\ell$，$\mathbf F_\ell^\times$ 的所有元素已是 $p$ 次幂。过 $K_0$ 的剩余次数二，CM 惰性好素数的迹为零，故平方算术 Frobenius 恰是 $[-\ell]$。约化自配对在此域等于 $e_p(\bar G,[-(\ell+1)/p]\bar G)=1$，这与有理单位在低域已是 $p$ 次幂一致。此处只说平方 Frobenius 标量；不把原有理一次 Frobenius 称为标量。于所有 $\ell$，由主单位的 $p$ 次幂双射，剩余域中的幂条件与 $\mathbf Q_\ell$ 中的条件相同。

还可以完全消去 (1553.1) 的三个坏位因子。令 $u/v$ 为 R1550 的原斜率，$v=B_{m_+}B_{m_-}$，$a=x(G),b=y(G)$，$v'=u^3-3auv^2-2bv^3$。由该文 (KC.6) 前的加法律，
$$
 (v'/v)^2=B_p^2(x([p]G)+(u/v)^2-a).
$$
于 $\ell\mid Z$，$\ell\nmid v$，$B_p^2x([p]G)$ 为单位，右边与它模 $\ell^{2pv_\ell Z}$ 一致。因此 $v'$ 是单位，原 $j=(-4x([p]G)/d)^3$ 在该位是 $p$ 次幂（R1436 §1 的真 Tate 参数），$B_p=Z^p$ 给
$2[v'/v]=[d]-2[2]$。R1457 (ET.5) 同一位给 $16[2]+9[3]=0$。代入 (1553.1) 即得
$$
              [Q_{\rm adj}]=[v'/B_{m_-}^2]\qquad(\ell\mid Z).
 \tag{1553.3}
$$
这是同一个全有理测试量的第二种实现。它不要求 $\rho,\tau,c_0$ 或邻位角色非零。

## 三　同一个有理素数上的两条整数迹

仍取正一 $\ell$，令 $\Pi^A_\ell$ 是原固定 $A_d$ 的 CM Frobenius 乘以唯一使其模 $p$ 为一的号。确实原 Tate 支给其模 $p$ 半单化的两个根同为 $\pm1$；在 $K$ 分裂、$p$ 惰时真实 Frobenius 属非分裂 Cartan，故模 $p$ 本身是该标量。$A_d$ 的最大 CM 整环基可取 $1,(1+j)/2$，$j=\sqrt{-d}$。设
$$
 B_\ell=\frac{\Pi_\ell^A-\bar\Pi_\ell^A}{p j},\quad
 t_M=\Pi_\ell+\bar\Pi_\ell,\quad t_A=\Pi_\ell^A+\bar\Pi_\ell^A .
$$
$B_\ell$ 是整数、模 $p$ 为同位的 $2S_K(\mathfrak l)$；改变相应独立复嵌入时该反号与 $j$ 同一运输。准确等式为
$$
 (t_M-t_A)(t_M+t_A)=p^2(d B_\ell^2-3 b_\ell^2),\qquad t_M+t_A\equiv4\bmod p .
 \tag{1553.4}
$$
它来自两个等于 $4\ell$ 的 Frobenius 范数。若两迹相等，两域的同一非实根将生成同一虚二次域，矛盾；根为实也不可能，整数平方不能等于素数 $\ell$。故 $t_M-t_A\ne0$。特别 $(t_M-t_A)/p^2\equiv dS_K^2-3S_{K_0}^2\bmod p$，其中后一读数由 (1553.2) 的一个有理值实际确定。在 $\rho\ne0$、R1510 (RA.3) 的系数非零时，前者亦可由 (RA.4) 同一半点的局部读数恢复；一般仍按固定 CM Frobenius 取值，不反除零。

若两条归一 Frobenius 都模 $p^k$ 为标量，$k\ge1$，则 $p^{k-1}$ 整除 $B_\ell,b_\ell$，所以 $p^{2k}\mid(t_M-t_A)$。Hasse 界和两迹不等给 $\ell>p^{4k}/16$（$\ell$ 为素数使两迹的 Hasse 界严格）。若两侧的真实射影深度不同，(1553.4) 直接给 $v_p(t_M-t_A)$ 等于二者较小者的两倍。特别每个实际正一 $\ell<p^8/16$ 上，若 $S_K(\mathfrak l)=0$，则 $Q_{\rm adj}$ 在 $\mathbf Q_\ell$ 不是 $p$ 次幂；若 $Q_{\rm adj}$ 是该位的 $p$ 次幂，则 $S_K(\mathfrak l)\ne0$。这是真正的同素数二择。现有原分母高度界没有保证存在落在该大小窗内的正一素数，全部负一或全部正一素数很大等情况仍须保留。

## 四　同一有理基数上的两个线性因子

R1540 §2 的 $r_p\in\mathbf Q^\times/\mathbf Q^{\times p}$ 与 (1553.2) 都以同一个 $F=f(G)\in K_0^\times$ 的约化作本原根。固定 R1540 的 $j=\sqrt{-d}$、$\pi=\sqrt{-3}$、$C=\partial^{p-1}X$、$e=p^2-1$、$\rho=S_p(A)$ 及 $v_R$，写
$$
        L=-4ej\rho v_R/(\pi C)\in\mathbf F_p.
$$
该商的标量确在 $\mathbf F_p$：$\rho,C\in\mathbf F_p$ 且 $jv_R/\pi$ 为原标记给定的有理数（见 R1510 §4 的固定 $j\pi$ 尺度及 R1540 §1）。对于充分大 $p$，$L=0$ 恰在 $\rho=0$。取 $\rho\ne0$。因 $(-d/p)=(-3/p)=-1$，可固定 $z\in\mathbf F_p^\times$ 满足 $z^2=d/3$，取 $\gamma$ 为 $2z/L$ 在 $\{0,\ldots,p-1\}$ 的代表；在 $\mathbf Q^\times/\mathbf Q^{\times p}$ 固定
$$
                    Q_\pm=Q_{\rm adj}\,r_p^{\pm\gamma}.
$$
$r_p$ 可直接取 R1540 §2 底层有限乘积的有理范数代表：其每一实际 $Z$ 位都是单位，因 $2l_{t'}\equiv t'\ne0\bmod p$，该倍点约化非零 $p$ 挠且避 $g_0$ 的零极。下传如取逆于固定域度数的整数幂仍是单位代表；任意改变有理代表只乘全局 $p$ 次幂。选另一 $z$ 只交换两个原类。$\gamma$、两个有理类及一个 $\bar F$ 的取法都不依赖 $\ell$。

对每个实际正一 $\ell\mid Z$，在相同的几何位上固定 $\epsilon_{0,S}$，使用算术 Frobenius 及同一 $\bar F$。把 $Q_\pm$ 的单位代表的 $(\ell-1)/p$ 次幂写成 $\bar F^{d_\pm(\ell)}$；$\bar F$ 本原使其指数唯一。R1540 (1540.4) 与 (1553.2) 分别给 $r_p$、$Q_{\rm adj}$ 的指数 $L\epsilon_{0,S}S_K$、$2S_{K_0}$。所以
$$
 d_\pm(\ell)=2(S_{K_0}\pm z\epsilon_{0,S} S_K),\qquad
 d_+(\ell)d_-(\ell)=-\frac43\,\frac{t_M-t_A}{p^2}\pmod p .
 \tag{1553.5}
$$
最后一式来自 (1553.4)；$\epsilon_{0,S}^2=1$，没有把两个独立虚二次 CM 的符号强行认同。故这两个**固定的有理测试类**至少一个在 $\mathbf Q_\ell$ 可除，当且仅当 $p^3\mid t_M-t_A$；它们两个都可除，当且仅当两侧都模 $p^2$ 标量，此时 $p^4\mid t_M-t_A$。仅从 $p^4\mid t_M-t_A$ 并不能反推出同时标量。若 $\ell<p^6/16$，则 $0<|t_M-t_A|<p^3$，两类在该同一位皆不是 $p$ 次幂。若 $\ell<p^8/16$，则它们不可能同时是 $p$ 次幂。每个断言均保留正一素数实际存在且处于指定大小范围的假设。负一位所有有理测试单位原已可除；$\rho=0$ 时 $r_p$ 在全部原位可除、上式的 $\gamma$ 不定义，保留 (1553.2)–(1553.4) 而不反除 $L$。未把全局类的非零视作任一指定分母位上不分裂的证明。

**root 核验。** 亲读 Silverman 原文的规范、Th.8(a) 及 (7–14)，Stange 原文 §2.6、§3 Th.6/Corollary 1 及 W₂=2y；两个邻指标的移位、二分之一配对因子和 R1510 原 deck 号一致。回读 R1457 ET.3–5、R1540 的共同 F 与有理下降、R1543 的同一扭标签，逐项核对坏位尺度、(1553.3) 的 16[2]+9[3] 消去、两迹整数差及固定 Q± 的乘积号。所有负位、ρ=0、无小正位和等深抵消均保留；未执行数学程序，O0–O6 仍开放。
