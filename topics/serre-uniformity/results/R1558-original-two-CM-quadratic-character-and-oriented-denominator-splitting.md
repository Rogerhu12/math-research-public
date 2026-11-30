# R1558：原两套 CM 标记的二次角色与同一分母的正负定向

2026-11-30。Astra-serre-24b8836b-20261126，o2_gaussian_resume / root。全文纸证。**以下同一原四域分支的辅助结论已证明；O0–O6 仍 OPEN，固定四曲线不代全部无 CM E/Q。**沿 R1529、R1531、R1548、R1553 同指标四域的原假设。记 $D=\mathbf Q(\sqrt{3d})$、$K=\mathbf Q(\sqrt{-d})$、$K_0=\mathbf Q(\sqrt{-3})$，$d=19,43,67,163$，$p\equiv11\bmod12$ 在 $K$ 惰且充分大，$B_p(G)=Z^p>1$。每个 $\ell\mid Z$ 避 $6dp$；称 $\ell\equiv1\bmod p$ 为正，$\ell\equiv-1\bmod p$ 为负。它们分别在两 CM 域同时分裂和同时惰性，均在 $D$ 分裂。结果用先前 R1529 的两组定向理想，区别于 R1553 对正位二阶射影 Frobenius 的 $p$ 次幂检测。

## 一　一个只在两 $p$ 位之一分歧的二次扩张

令 $\lambda(k)=(k/p)$，$t=(p+1)/2$ 为偶数。在 R1529 的同一两套高坐标取 $A_d[p]$ 与 $E_0[p]$；$M_d$ 到 $E_0$ 的扭已在 $D$ 上平凡，保真实 Mordell 标签 $v_*$。将两 CM 剩余域各与 $k=\mathbf F_{p^2}$ 识别。任选其中一个识别的另一嵌入，相应运输后面的 $p$ 素与根标签。对 $g\in G_D$，两 CM 域的二次号相同，记共同号为 $\epsilon(g)$。其在两坐标的作用分别为 $v\mapsto a_g v^{\sigma_g}$、$w\mapsto b_g w^{\sigma_g}$，其中 $\sigma_g=1$ 或 $p$。由两个 Weil 行列式，$N(a_g)=N(b_g)=\epsilon(g)\omega(g)$。置
$$
             s(g)=(a_g/b_g)^t\in\{\pm1\}.                             \tag{S.1}
$$
合成时的有限域 Frobenius 固定这两值，故这是 $G_D$ 的真字符。若坐标作标量重选，在线性部分不变，在同时半线性部分只差一个常号；后面的同一实际低标记归一将此差明确吸收。以下固定原坐标，不自行改定向。

$p$ 在 $D$ 分裂。由 R1411 §2 两套实际好超奇异惯性在每个 $p$ 位各为满二级基本角色。在一处它们可能同一嵌入或互为 $p$ 次；在另一处正好相反：取一个只反转两 CM 域之一的全局元，将第一处惯性共轭到第二处即可。故 $s$ 在同型的 $p$ 位惯性平凡，在对换型的 $p$ 位 $\mathfrak p$ 上惯性为 $\omega^{(p-1)/2}$，因为 $(b^{p-1})^t=b^{(p^2-1)/2}$。这个惯性非平凡。

其余有限位无歧。$A_d$ 仅坏于 $d$。$M_d$ 在 $D$ 上用 $E_0:Y^2=X^3+1$。在 $2$，过未歧底只需三次根作 $X=2^{2/3}X',Y=2Y'+1$ 即获好，惯性三群不能有二次商。在 $3$，$d\equiv1\bmod3$，$D$ 的完成含 $\sqrt3$，取 $X=\sqrt3 X'-1,Y=3^{3/4}Y'$ 得好模型 $Y'^2=X'^3-\sqrt3 X'^2+X'$。剩余惯性至多在点上乘 $-1$。在 $d$，$E_0$ 好，另一套 $A_d$ 在有理底上为驯四阶惯性（R1336 §2），在分歧二次底 $D$ 后只余标量 $\pm1$。这两处都被偶数 $t$ 杀掉。其它位两原曲线均好。$\epsilon$ 在 $G_D$ 本身也在全部有限位无歧：对应 $KK_0/D$，奇素数 $3,d$ 在 $D$ 已吸收唯一的二次分歧，两个负基本判别式均奇。

## 二　在同一有理分母处的两种分解

在每个 $\ell\mid Z$ 取 R1529 的共同几何位 $w$。仍以 $n=N(v_*)$、$\nu=N(v_0)$ 表原 Mordell 标签和 Frey 连通标签的范数；$h_w=4n\nu$，$k_\ell=-\epsilon_{0,S(w)}\lambda(h_w)$。若 $\ell$ 正，两个实际模 $p$ Frobenius 都是标量 $\pm1$：Mordell 点有理且阶 $p$，另一套由原 Tate 与满的非分裂 Cartan 比较（R1553 §3）。故 $s=1$，在两个 $D$ 位都成立。

若 $\ell$ 负，记选定 $D$ 位的算术 Frobenius 为 $g$。它在两条相关高线上各有本征值 $\pm1$。在 Mordell 侧原 $-2V_{v_*}=\bar P$ 在该剩余域有理；在 Frey 侧 $v_0$ 为原 Tate 连通 $\mu_p$ 的非零点，至多未歧二次扭，故本征值为 $\pm\ell\bmod p$。所以
$$
 b_g v_*^p=\pm v_*,\quad a_g v_0^p=\pm v_0,\qquad
       s(g)=\lambda(N(v_*)N(v_0))=\lambda(h_w).                      \tag{S.2}
$$
这里 $t$ 偶消去两个号，且 $(v^{1-p})^t=\lambda(Nv)$。该式不需反除任何模 $p$ 调节子。换另一个 $D$ 位，R1411 (RG.2) 给 $h_w$ 反号，而 $\lambda(-1)=-1$，故两读数相反。

使用 R1529 (7) 实际定出的理想 $\mathfrak z'$：在 $L_-L_+$ 内以 $s_M=s_F^3=+1$ 选择，再投至第三域 $D$。在其选定的 $D$ 位恰有 $\lambda(h_w)=-\sigma_*$，$\sigma_*=\pm1$ 为原 $(+++)$ 三线标记。定义
$$
 s^\flat=s\,\epsilon^{(1+\sigma_*)/2},\qquad F=\bar{\mathbf Q}^{\ker(s^\flat)}
 \quad\text{（取 $G_D$ 的固定域）}.                                  \tag{S.3}
$$
于是 $\mathfrak z'$ 的**每一个**原素因子均在二次扩张 $F/D$ 分裂。对反定向理想 $\bar{\mathfrak z}'$，正有理素数上方的原位分裂，负有理素数上方的原位惰性。这来自两套实际半线性算术 Frobenius；先任取在 $\ell$ 的一个平方根再调选素理想不能替代给定的 $\mathfrak z'$。也可换用 R1531 的 $\mathfrak z$，即 $v(z_0)>0$ 的素理想之积。此处 $\epsilon_{0,S}=-1$，故负位上 $s^\flat=(-\sigma_*)k_\ell$，正位仍为 $+1$。

## 三　固定实二次域内的短整数及正规闭包

由 R1531 §1 的 $\mathrm{Cl}(D)=1$，可写 $F=D(\sqrt\theta)$ 且 $(\theta)=\mathfrak p$。确实任取 Kummer 代表，其在 $\mathfrak p$ 为奇赋值，其余奇剩余特征位皆偶；在二位亦必偶，否则即分歧。对分式理想的平方部分主化再改代表即可。$2$ 在 $D$ 分裂（$3d\equiv1\bmod8$）。两处 $\theta$ 都是有理二进单位，给无歧或平凡二次代数，其方类为 $1$ 或 $5\bmod8$；所以 $N\theta\equiv1\bmod4$。因 $|N\theta|=p\equiv3\bmod4$，准确得到
$$
             N\theta=-p .
$$
乘固定基本单位的偶次幂可平衡到两个实嵌入的 $|\theta|\asymp_d\sqrt p$，且不改变扩张。故 $\theta=(M+N\sqrt{3d})/2$，$|M|,|N|\ll_d\sqrt p$，$M^2-3dN^2=-4p$。扩张仅一个实处变复，另一个保持实。该 $\theta$ 指 (S.3) 的平方类，不能把任一给定范数的元不经类核对便替入。

R1548 (QG.3) 已给真生成元 $\eta_0=(b+c\sqrt{3d})/2$，$(\eta_0)=\mathfrak z$，$|b|,|c|\ll_d\sqrt Z$。$\ell\mid Z$ 时 $\ell\nmid c$，否则 $\ell\mid b$，有理整除使两个共轭位同时入理想。于是同一个有理整数
$$
                T=2c(Mc-Nb),\qquad |T|\ll_d\sqrt p\,Z                \tag{S.4}
$$
在所有这些 $\ell$ 上都是单位，且其 Legendre 符号在正 $\ell$ 等于 $+1$，在负 $\ell$ 等于 $(-\sigma_*)k_\ell$。这是因为在选定的 $\mathfrak l\mid\mathfrak z$，$\sqrt{3d}\equiv-b/c$，$T\equiv4c^2\theta$。选择的符号和所有高度常数均有固定来源。

正规闭包是 $\widetilde F=D(\sqrt\theta,\sqrt{\bar\theta})$。两平方类在两个不同 $p$ 位分歧，故在 $D$ 独立；其平方根乘积生成 $\mathbf Q(\sqrt{-p})$。交换两个平方根给一个阶二的 $\mathbf Q$ 自同构，故全群为二面体八阶；送 $\sqrt\theta\mapsto\sqrt{\bar\theta},\sqrt{\bar\theta}\mapsto-\sqrt\theta$ 的四阶元固定 $\sqrt{-3dp}$。因此 $\widetilde F/\mathbf Q(\sqrt{-3dp})$ 是循环四次且各处无歧。在 $p$，$D$ 已分裂，两个二次扩张只有一个局部发生分歧；在 $3,d$，$\widetilde F/D$ 无歧，$D/\mathbf Q$ 已有分歧指数二；这些有理素数全在 $\mathbf Q(\sqrt{-3dp})$ 分歧二，从而相对无歧。二位与其它位原来均无歧，底域没有实位。每个原正 $\ell$ 在 $\widetilde F/\mathbf Q$ 完全分裂。这一类域的存在本身不依 $B_p$ 完幂；同一 $\mathfrak z'$ 的指定分裂型和 (S.4) 才用原分母标记。

最后，主互反用于已有的 $z_0$ 不会强迫正位出现。确实在 $\mathfrak p$，$[p]R\equiv-R$ 及 R1548 的 $4\mid a_0$ 给 $\overline{z_0}=-\overline{U_0}^{-a_0}$（此横线指取剩余），是非平方。$z_0$ 范数一，两个实号相同；$F$ 恰一个实处变复。各共轭素位上 (S.3) 的值之积，正处是 $+1$、负处是 $-1$。由 $(z_0)=\mathfrak z/\bar{\mathfrak z}$ 得到 $\operatorname{sgn}(z_0)=-(Z\bmod p)$，右边用整数 $\pm1$。而 $X+1$ 在非二挠实点恒正，$\Psi_{2p}(R)=2Y([p]R)\Psi_p(R)^4=\Psi_p(P)(2Y(R))^{p^2}$ 给 $\operatorname{sgn}(z_0)=\operatorname{sgn}\Psi_p(P)$。由 R1361 (DP.1) 的 $\Psi_p(2)<0$ 及原除法比模 $p$ 为一，恰是同一个实号，而非矛盾。全负支、全部相关 $p$ 进读数为零的支都保留。

**根复核。** root 回读 R1529 全部同尖定向及式 (7)、R1531 的普通类数一与原 z₀ 理想、R1548 的实际 η₀/单位规范和除法复合式、R1361 (DP.1)。独核 s 的半线性乘法、两 p 位的不同惯性、2/3/d 的实际好模型、由两个二位无歧方类迫 Nθ=−p、二面体闭包及其循环四次相对无歧、同一整数 T 的所有原位剩余，以及主互反与实号的准确相等。后一个相等已明确为自动相容；没有宣称原 Z 必有正素因子。未运行数学程序或重跑旧探针。
