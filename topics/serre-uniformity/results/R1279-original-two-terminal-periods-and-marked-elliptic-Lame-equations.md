# R1279：实际 CM 核及唯一负前驱在同一标记椭圆上的两条非齐次方程

日期：2026-11-29。**已证明。** 在 R1275 的 $p=6N+5\equiv11\bmod12$、$p>37$ 行，用该文的 $z^3+b^3=1$、$B=b^3$、$r=z^3=1-B$、$E,Q_E,\omega,D,\gamma,v_0,\kappa_E$。$A=bQ_{\rm J}(B)$、$Q_0=Q_{\rm J}(0)$、$A_1=A(1)=-Q_0$。$f_1=zA/A_1$ 是实际标记椭圆上的全局函数，$f_0=F(z^3)$、$t=f_1/f_0$ 为原 good 短 jet。写 $\mathcal L_m=D^2+U/4$ 及 $W_E(f,g)=fDg-gDf$，$J=z^{p+1}=r^{2N+2}=((v_0-V)/(2v_0))^{2N+2}$。这是 R1113.5 的一个原零谱 Miller 多项式的明确标量倍。

## 1. 同一椭圆微分给实际源运输

对实际多项式 $T(b)$ 令 $S=\mathscr DT$，这里 $\mathscr D=r\partial_b^2-4b^2\partial_b-9b/4$ 是 R1229 的 Picard–Fuchs 算子。其 Wronskian 为
$$
F_T(b)=r^{2N+3}(A T'_b-T A'_b),\qquad F'_T=r^{2N+2} A S .
\tag{1279.1}
$$
此式对两个角色成立，$F_T$ 只有在 $T$ 为正多项式时才自动是 $B$ 的多项式；在负行下文保留其完整 $b$ 字符。原导数 $D b=-z^2/\kappa_E$ 与 $f_1=zA/A_1$ 给
$$
 W_E(f_1, f_1 T/A)
 =-\frac{z^{-p}}{\kappa_E A_1^2}F_T .
$$
右端来自 $r^{2N+3}=z^{p+4}$。对这个式子再微分并用 $D(z^{-p})=0$、$\mathcal L_m f_1=0$，得到
$$
 \mathcal L_m(f_1 T/A)=\frac{z^2 S}{\kappa_E^2 A_1}.
\tag{1279.2}
$$
这些首先是 Fermat 函数域上的恒等式。为分别下降到 (1275.1) 的 $E$，所用的 $p$ 次乘子随两个角色不同。

对 $T_A(B)$ 有 $S=A$。置 $\Phi_A(B)=F_{T_A}$，则
$$
 G_+= z^p f_1 T_A/A= JT_A(B)/A_1\in k(E),
$$
$$
 \boxed{\quad
 W_E(f_1,G_+)=-\Phi_A/(\kappa_E A_1^2),\qquad
 \mathcal L_m G_+=J f_1/\kappa_E^2,\qquad
 D\Phi_A=-(Q_0^2/\kappa_E)J f_1^2 .\quad}
\tag{1279.3}
$$
在该式中 $B=(1+V/v_0)/2$。$\Phi_A(1)=0$，并由 R1255 §3 有 $3\partial_B\Phi_A=r^{2N+2}Q_{\rm J}^2$。因此 (1279.3) 的第三式将指定原多项式而非一个可加任意 $p$ 次幂的原函数固定下来。

## 2. 唯一负前驱与全节点非齐次项

设 R1269 的整 CM 同余因子 $\eta$ **满足 $\eta\in pW$**，即当前实际 CM 自配对模 $p$ 为零；已证其本身在特征零非零。此时且仅此时，R1262 的 $\widetilde B^{-1}T_A=P_A$ 具有 $\deg P_A<N$，并且 $b^2P_A$ 是以 $T_A$ 为像的唯一实际负 Cartier 输入。确实 R1262.5 的最高项是 CM 自配对的单位倍，且原负块单射。$P_A$、$T_A$ 的剩余多项式均在 $\mathbf F_p$，所以该特定输入的 coefficient Frobenius 与原线性 $Q$ 准确相容。

令 $S_-=\mathscr D(b^2P_A)$。R1229 的节点 Cartier 评价给实际 $s$、$A(s)=0$ 上
$$
 S_-(s)=-2 A'_s \Phi_A(s^3)^p .
\tag{1279.4}
$$
直接使用 R1233.3 配合 R1229 的单位节点基：$v_{T_A}=Qv_{b^2P_A}$ 在槽 $s$ 的等式为
$$
 -\,\frac{2m S_-(s)}{\mathfrak B_s^2 A'_s}
 =-\,\frac{m T_A((s^p)^3)}{r_{s^p}A'_{s^p}},
$$
从而用同一 $\mathfrak B_{s^p}^2$ 直接得到 (1279.4)。

在 $X_{\rm ss}(B)=BQ_{\rm J}(B)$ 的根上记 $d_0=1$、$d_\lambda=3$（$Q_{\rm J}(\lambda)=0$）。$\deg S_-\le N$，因为 R1254 的双对角行将次数 $<N$ 的负输入送到次数 $\le N$。又 $A'_s=Q_0$ 在 $B=0$，在非零根为 $3\lambda Q'_{\rm J}(\lambda)$；这些分别为 $d_\lambda X_{\rm ss}'(\lambda)$。全单根插值遂给
$$
\boxed{\displaystyle
 S_-(B)=-2 BQ_{\rm J}(B)\sum_{X_{\rm ss}(\lambda)=0}
       \frac{d_\lambda\Phi_A(\lambda)^p}{B-\lambda}.}
\tag{1279.5}
$$
因此只用正输入的 **同一个** Wronskian 在所有节点的实际 Frobenius 值，就得到负前驱的源。若 $\eta$ 是单位，则 $P_A$ 恰为增广最高次输入；此时上面消去 $X_{\rm ss}$ 整倍数的次数理由不成立，不能以 (1279.5) 宣布实际内部前驱。

置
$$
 G_- =z^{2p}f_1 b^2P_A/A
     =\frac{U^2}{\gamma^2 A_1}r^{(2p-1)/3}P_A(B)\in k(E).
$$
由 (1279.1–2) 得
$$
 \boxed{\quad W_E(f_1,G_-)=-z^p F_{b^2P_A}/(\kappa_E A_1^2),\qquad
                  \mathcal L_m G_-= J^2 S_- /(\kappa_E^2 A_1).\quad}
\tag{1279.6}
$$
第一式两边都是原 $E$ 函数，$z^p F_{b^2P_A}$ 的两个 deck 字符相消。正端与负端分别除 $f_1z^p$、$f_1z^{2p}$ 后正是 R1269.5 的两个 $T/A$；这是在标记的 Fermat 分支作除法，完整乘积在 $Q_E$ 的正规短 jet 由这些等式决定。两端均为非齐次方程，未将它们当成 $(1275.3)$ 的两条齐次解。

## 3. 同一端点卷积和全部 Frobenius 权

定义 $H_0(X)=F(X)^{3/2}G(X)^{1/2}$，取常项为一的幂。令
$$
 R_A(X)=\sum_{X_{\rm ss}(\lambda)=0}
       \frac{d_\lambda\Phi_A(\lambda)^p}{1-\lambda-X}
$$
其中$X=z^3$ 是 good 参数。所有 $\lambda\ne1$，故 $R_A$ 在 $X=0$ 正则。由原两条端点完整周期，有
$$
 \boxed{\begin{aligned}
 L(T_A)&=\tfrac43[X^N] H_0(X)(1-X)^{-2/3},\\
 L(b^2P_A)&=-\tfrac83[X^N]H_0(X)R_A(X).
 \end{aligned}}
\tag{1279.7}
$$
核证如下。对任一 $S=\mathscr DT$，R1213.4、R1214.18 的 same primitive 给 $(m+1)(m+2)L(T)=[t^m]z^2 f_0^3 S/A_1$。用 $t=f_1/f_0$、$f_1=zA/A_1$ 得 $L(T)=\frac43[t^{m-1}]z f_0^4 S/A$。当 $S=A$ 即 R1275.11。当 $S=S_-$，(1279.5) 给 $S/A=-2b^2 R_A(z^3)$。对每个 $0\le j\le N$，由 $dt/dz=1/(b^2F^2)$ 取留数，
$$
 [t^{m-1}]z^{3j+1}b^2F^4
   =[X^{N-j}] F^{m+2}G^{-m}
   =[X^{N-j}]H_0(X).
$$
最后因 $2m=p-1$，只用 $N<p$ 的正规截断。相同计算去掉 $b^2$ 则多出 $(1-X)^{-2/3}$，得 (1279.7)。

因此若第一端为零，第二端准确缩为
$$
 L(b^2P_A)=-\tfrac83 [X^{N-1}]H_0(X)
 \frac{R_A(X)-R_A(0)(1-X)^{-2/3}}{X}.
\tag{1279.8}
$$
原 $\Phi_A(\lambda)^p$ 保留在每个节点；不能把剩下的局部卷积或 R1275 的 Cartier 单位认成已经非零。全篇为纸面证明。

