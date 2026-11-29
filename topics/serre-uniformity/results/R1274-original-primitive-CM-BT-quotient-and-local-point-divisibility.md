# R1274：实际最高 CM 本原 BT 商、双向复合及原完整点的局部除法

日期：2026-11-29。**已证明。** 取 $p=6N+5\equiv11\bmod12$、$p>37$，$m=(p-1)/2$、$a=m^2$、$e_0=m(p+1)$、$R=W[\pi_0]$、$\pi_0^{e_0}=p$。令 $w=e_0-a=a+2m$。按需扩大同一个未分歧 $W=W(k)$，使所用的 tame 特征分裂。沿用 R1218 的原实际 $\mathcal H$，R1221.11 的高度二 CM 槽 $h:\mathcal H\to\mathcal C$，以及 R1220.14 的实际主拟极化 $\lambda_{\mathcal H}$。以下只关心 new 槽；$h$ 的泛纤维在 old 上为零，故整地如此。在 $\mathcal H$ 上取原整 new projector，或仍保留 $h$ 为零的 old，结果相同。

R1269 的 $\Lambda=X\oplus Y$ 是同一 $M_{\mathcal H,+a,\rm new}$ 的 $W$-格，原 $\mathscr B$、$q=T\Pi$、$g$、$\eta=\mathscr B(g,g)\ne0$ 均不换归一，记 $s=v_p(\eta)$。本文将原 (1269.4) 的两个值实现于一个明确的局部群，其中的 $[p^s]$ 来自两个实际 BT 态射在**整个高度二**上的复合。

## 1. 两条同一尺度的晶体线

记 $M_H=\mathbb D(\mathcal H_k)(W)$、$M_C=\mathbb D(\mathcal C_k)(W)$，采用 R1220 的反变约定。二者的 $+a,-a$ 晶体槽分别写为 $M_{H,\pm},M_{C,\pm}$；后者各秩一。R1221.12–14 在同一个第二 PD 评价中给
$$
\mathrm{Fil}_{C,R}=R M_{C,-},\qquad
\mathrm{Fil}_{H,R}=\{y+\pi_0^{2m}Ty:y\in R M_{H,-}\},
\qquad
(M_{H,-}\cap h_k^*M_{C,-}[1/p])=W\Pi g .
\tag{1274.1}
$$
$\Pi=F\alpha^{-1}$ 在 $M_{H,+}\to M_{H,-}$ 为整单位同构。这里 $\alpha$ 是 R1220 §5 保持实际模型的算术半线性下降。R1221 §4 的全 CM 商、相同 Serre tensor、实际 image 和所选 $\mathbf Z_p$ 槽都带该下降；故 $h_k^*$ 与 $F,\alpha$ 分别交换，亦交织 $\Pi_C=F_C\alpha_C^{-1}$ 与 $\Pi_H$。也可先由下降稳定的泛晶体像限制 $F,\alpha$ 的相应作用，再由 $h_k^*$ 的单射核准同一关系。$\mathrm{Fil}_{C,k}=M_{C,-}/p$ 是 $\ker\bar F_C$（按半线性扭转读取）。于是 $F_C$ 在 $M_{C,+}\to M_{C,-}$ 模 $p$ 非零，为秩一格间半线性单位，$\Pi_C$ 在两槽间为 $W$-线性单位。并且 $\Pi_C^2=-p$ 由 $h_k^*$ 泛单射及原 $\Pi_H^2=-p$ 得到。

因而 $h_k^*M_{C,+}=p^d Wg$、$h_k^*M_{C,-}=p^d W\Pi g$，具有同一整数 $d\ge0$。取 $c\in M_{C,+}$ 的 $W$-生成元，使 $h_k^*c=p^d g$；则 $h_k^*\Pi_C c=p^d\Pi_Hg$，没有给第二线独立另选的相位。对全部晶体除以 $p^d$ 后仍整且交织 $F,V$。完美域 Dieudonné 全忠实给 $\psi_k:\mathcal H_k\to\mathcal C_k$ 并有 $[p^d]\psi_k=h_k$。

## 2. 在原分歧底真正除去这个 p 幂

置 $S_0=R/(\pi_0^{2m})$。R1217.11 使 $\mathcal H_{S_0}$ 带特殊标记常值，R1221 §4 对同一个实际 $\mathcal C$ 使用相同 tame 权间距与小 PD 评价，给 $\mathcal C_{S_0}$ 带标记常值。具体地，两晶体权差的首个正代表至少 $2m$，特殊 Hodge 补空间可 tame 平均；故小 PD 评价中图的全部正次 $1,\ldots,2m-1$ 都为零。R1217 §3 的 $\pi_0^{p-1}=0$ 小 PD 与此图给保持特殊标记的常值提升。两常值模型间取 $\psi_k$ 的常数基变换 $\psi_0$，Grothendieck–Messing 的态射唯一性同时给 $[p^d]\psi_0=h_{S_0}$。这里 $S_0$ 特征 $p$，但 BT 上的 $[p^d]$ 仍是该态射，并未化为零。

再取 $I=(\pi_0^{2m})\subset R$ 的 usual divided powers。由 R1220.12，
$v_{\pi_0}(x^j/j!)\ge(p-1)+(j-1)(p-3)/2$ 对 $x\in I$ 成立，与 $W$ 的 $p$-PD 相容并拓扑幂零。沿 R1220.13 的同一 $(S_0,R,I)\to(k,W,(p))$ 评价，两晶体分别是 $M_H\otimes_W R,M_C\otimes_W R$，且
$$
\mathbb D(h_{S_0})(R)=p^d(\mathbb D(\psi_k)(W)\otimes R).
$$
左边保持 (1274.1) 的实际 Hodge；$\mathrm{Fil}_{H,R}$ 是直和因子，商无 $p$ 挠，故右边除去 $p^d$ 仍保持 Hodge。先在完整 $R$ 的自由商中消 $p^d$，然后才模各 $p^j$。在 $R/p^j\to S_0$ 上依次用 nilpotent-PD 态射比较，给唯一与该 Hodge 相容的 $\psi_j$；唯一性使它们相容，逐有限平坦层取极限给
$$
\psi:\mathcal H\longrightarrow\mathcal C,\qquad [p^d]\psi=h .
\tag{1274.2}
$$
所有原 tame / 算术下降与 deck 相容性沿唯一性保持，亦可在同一个 Hom 中从 $h$ 及无 $p$ 挠消去 $p^d$。这仅是原两个常值厚化上的除法。由 (1274.1) 的纯 $\Pi_Hg$ 和 $T\Pi_Hg=0$，$\psi^*(\Pi_C c)=\Pi_Hg$ 正是实际本原余切；余商中的 $c$ 同样映为本原 $g$。在这里 $c,\Pi_C c$ 是 $W$-晶体坐标，无须它们分别是算术下降固定的基。

## 3. 整个高度二上的乘法复合

取实际反对称同源
$$
j=\psi\lambda_{\mathcal H}^{-1}\psi^\vee:
\mathcal C^\vee\longrightarrow\mathcal C .
$$
在反变晶体中，$\mathbb D(j)$ 是 $M_C$ 到由实际 Cartier 对偶确定的 $M_C^\vee$ 的映射；其交错矩阵就是 $P_{\mathcal H}$ 拉回到 $\mathbb D(\psi)M_C$ 上的矩阵。此处 $P_{\mathcal H}$ 依 R1220.5–9 是同一 $\lambda_{\mathcal H}$ 的完美 cohomology 型，已含原 $1/p$。在有序基 $(c,\Pi_C c)$ 上，同槽为零；按 $P_{\mathcal H}(\Pi_Hg,g)=\mathscr B(g,g)=\eta$，两异槽依次为 $-\eta,+\eta$。若将 $M_{\mathcal C^\vee}$ 与线性对偶的两输入约定交换，则整个矩阵同乘 $-1$，$j$ 仍按上式定义。特别**整个二维**矩阵及其两个 Smith 因子均恰有 $p^s$ 的公共尺度，除去后在特殊晶体为完美同构。

对 $j/p^s$ 重用 §2 的真实除法。$\mathcal C^\vee_{S_0}$ 因对偶也带标记常值，$\mathcal C$ 与 $\mathcal C^\vee$ 的 Hodge 商均自由，故得实际 $j_0:\mathcal C^\vee\to\mathcal C$、$[p^s]j_0=j$。特殊晶体的 $j_0$ 已可逆；其 Hodge 的实际限制模 $\pi_0$ 为同构，秩一 Nakayama 给实际 Hodge 上同构，所以逆也保 Hodge，随同一比较提升。置
$$
i=\lambda_{\mathcal H}^{-1}\psi^\vee j_0^{-1}:
\mathcal C\longrightarrow\mathcal H .
$$
于是完整实际 BT 上
$$
\boxed{\psi i=[p^s].}
\tag{1274.3}
$$
$\psi$ 在两个特殊晶体槽的反变像均为本原直和项，故 $i$ 的反变映射满，协变 Lie 像是本原 CM 线。更直接地，$\psi^*$ 实际 Hodge 生成元为 $\Pi_Hg$，故经两主同构及对偶，$di$ 的像是原 $R g$：用 $P_{\mathcal H}$ 的完美性，$d\psi$ 正是与 $\Pi_Hg$ 的 evaluation（按原有序约定）；$di$ 为此行的极化对偶，再由 $j_0$ 的整单位改变 CM 的生成元。此论证在两槽同时进行，不把某一 Lie 槽的范数读数提升为未经证明的 BT 自同态。

## 4. 原局部形式点的精确除法

对 $\mathcal D=\mathcal C$ 或 $\mathcal H_{\rm new}$，记 $\mathcal F_D$ 为其形式群中约化到原点且被原 tame 下降固定的 $R$-点。这里允许固定的未分歧系数底，不强加额外的未分歧 Frobenius 固定条件。$\mathcal C$ 的唯一实际余切权为 $-a$，$\mathcal H_{\rm new}$ 的每个余切权也为 $-a$：由 (1274.1) 的图，$\pi_0^{2m}Ty$ 与 $y$ 有相同的精确 tame 权，因 $2m+a=-a\bmod e_0$。取实际本征不变微分基，对形式群的参数逐一 tame 平均，使其线性部是这些基，整个参数亦具同一角色。于是一个 tame 固定点的全部参数值恰在 $\pi_0^wW$；反之取这些参数的任意一组值都给固定点，因为参数为一套形式坐标。$w/e_0=(m+2)/(2m+2)>1/(p-1)$。在此盘上实际形式 log 是等距双射到 Lie 的同一盘：其次数 $n$ 的系数分母至多 $p^{v_p(n)}$（R1196 §2 的不变微分证明）；两个半径 $\pi_0^w$ 的输入差在第 $n\ge2$ 项增加至少 $(n-1)w-e_0 v_p(n)>0$ 的赋值。因而线性为一的 log 可用严格压缩求逆，取 tame 固定部分再除 $\pi_0^w$，得
$$
\mathcal F_C\simeq W,\qquad \mathcal F_H\simeq\Lambda .
\tag{1274.4}
$$
第一同构以 $\omega_C=\Pi_C c$ 为本原实际余切生成元，并按原 evaluation 选择总体符号；第二个采用 R1220.16–17 的实际主拟极化及 R1222.19 的同一 Lie 读取。由 §2 及 R1222.3，$d\psi$ 在这组坐标为 $x\mapsto\mathscr B(g,x)$。确切地，$\langle\omega_C,d\psi(x)\rangle=\langle\Pi_Hg,x\rangle$，后者按同一 Lie 极化约定为 $\mathscr B(g,x)$；若 evaluation 采用相反整体次序，先将 $\omega_C$ 乘 $-1$ 即得此等号。$d i$ 的像为 $Wg$，与 (1274.3) 相容；例如其在给定坐标的生成元为 $(p^s/\eta)g$，系数是单位。

原 $P=(p-1)D_0$ 及 $E_mP$ 为 R1196.6–9 的实际形式点。令 $P_H=e_{\rm new} f(E_mP)$、$P_C=\psi(P_H)$；定义均与 tame 下降相容。其归一后的坐标分别为原 $v=v_{\mathcal H}$ 和
$$
\pi_0^{-w}\log_{\omega_C}P_C=\mathscr B(g,v)=b_0 .
$$
因此每个 $j\ge0$ 都有
$$
P_C\in[p^j]\mathcal F_C\iff b_0\in p^jW,\qquad
\operatorname{ord}\big(P_C\bmod\psi i(\mathcal F_C)\big)
=p^{\max\{0,s-v_p(b_0)\}} .
\tag{1274.5}
$$
采用 $v_p(0)=+\infty$ 和零类的加法阶一。这是一个确切的同一局部 CM 点读数；全局有理 CM 点的可除性还要求除点下降至相应全局域。

## 5. 负前驱给同一 CM 有限群中的第二个点

由 (1274.4) 在这个深局部点群上运输 $W$-模与 $X,Y,q$；$q$ 为 R1268 的真实整 Hecke 算子在该模的作用，任意 $W$-系数运算只用局部 log/exp。写 $v=xe+qye$ 如 R1268.25。取 $P_H$ 的 $Y$ 坐标 $qye$，用 $q:X\to Y$ 的整满性取任一正部前像点 $P'$. 若 $\tilde y\in\mathbb A^{\rm ev}$ 提升 $y$，可取其 (1274.4) 坐标为 $\tilde y e$。所有这种前像之差恰在 $\ker q=Wg=i(\mathcal F_C)$。于是 $\psi(P')$ 在 $\mathcal F_C/\psi i(\mathcal F_C)$ 的类与所选前像无关。由 $\mathscr B(g,\tilde ye)=\chi(\tilde y)$，这个类的坐标为 (1269.3–4) 的 $b_1\bmod\eta$。特别 $\eta$ 的单位倍不改变实际子群 $[p^s]\mathcal F_C$。由 (1274.4) 将商视为 $W$-模，有
$$
\boxed{\displaystyle
\frac{\mathcal F_C}
{\psi i(\mathcal F_C)+W P_C+W\psi(P')}
\ \simeq\ W/(\eta,b_0,b_1)
\ \simeq\ \mathcal R/(I,\lambda).}
\tag{1274.6}
$$
其 $W$-长度为 $\min(s,v_p(b_0),v_p(b_1))$。右端及其两个剩余周期出自 R1269；本文增加的是本原商、相同高度二槽的反向实际态射、被真实 $[p^s]$ 除去的点群及两个原局部点。$P'$ 是经整 Hecke 满块取的局部点，未指定为一件全局 MW 除点。

在额外的 $p\equiv2,5\bmod9$、充分大且处于本篇 $p\equiv11\bmod12$ 行时，R726 可核 $P_C$ 的特征零非挠性。确实 $\theta_m=\theta_{-1}^{-m}$ 且 $\gcd(m,p+1)=1$、$-m\equiv1\bmod6$，故 $\zeta_{p+1}\mapsto\zeta_{p+1}^{-m}$ 固定 $K=\mathbf Q(\zeta_3)$。R575 §1、§5 给 $\alpha^3=4$、$\kappa_4(\sigma)=\sigma(\alpha)/\alpha\in\mu_3\subset K$；下标四是三次扭曲的被开方数。这个系数自同构固定每个 $\kappa_4$ 的值，亦固定 $\alpha'\epsilon_3(\alpha')\in K$（理想生成元 $\alpha'$），故为固定 $K=\mathbf Q(\zeta_3)$、$\epsilon_3,\kappa_4$ 的同一本原系数轨道。R616.6–7、R726.4–5 给原 $\beta=q_1[c_1-c_0]$ 的 $F$ 生成及 $p$ 进 log 同构；该同构 $F$-线性，故 $\log\beta$ 在每个选定系数嵌入槽非零。R1010.2 的 $D_0=(3-(1+\delta+\delta^2))[c_1-c_0]$ 在非平凡 CM deck 上恰为 $3\beta$。R1212.CM2 与 R1221.11 识别 $h$ 的泛像正为其中唯一 $k=m$ 槽；R1218.10 的 $if=pq_{V_m}$ 在这个槽为 $p$，故 $fE_m$ 与其后的 $h$ 在该线非零。额外的 $p-1,p^d,\pi_0^w$ 都是非零的特征零尺度，于是 $P_C$ 的 log 非零。这个判别不比较 $v_p(b_0)$ 与 $s$，也不排除两端剩余周期共同消失。原最后 CM jet 与 Serre 目标继续开放。全篇为纸面证明。

