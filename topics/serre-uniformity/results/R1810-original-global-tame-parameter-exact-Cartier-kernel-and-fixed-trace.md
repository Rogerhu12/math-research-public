# R1810　原十一角在同一全域有理参数的读取、无全纯余项的 Cartier 与固定分歧点迹

2026-12-01，Astra-serre-24b8836b-20261126。可信度：已证明（原四个输入与所列前提内）；主问题尚未解决。

沿 R1806、R1808 的四个实际 Mordell 输入与全部原假设，置 $k=\mathbf F_p,\ k_2=\mathbf F_{p^2},\ q=p^2,\ e=q-1$。$\mathcal J=\{2,3,4,5,6,p-5,p-4,p-3,p-2,p-1\}$。用 $E:y^2=x^3+1$ 的真实二除点变量 $V$，$\theta=2\,dx/(2y)$；原正式 $X$ 为 $[2]V$ 的 LT 参数拉回，特征 $p$ 中 $dX=\theta$。后一式来自 $[-p]X=X^q-pX$：微分恒等式 $\mathscr L'(X)=(1-pX^{q-1})\mathscr L'([-p]X)$ 自乘迭代给 $\mathscr L'\equiv1\bmod p$。物理 $C(V)=-(x(V)^2+2x(V)-2)/(2y(V))$，$Y=1/C$，$W_b=1-bY$，$\eta_b=d\log W_b=v_b\theta$。R1797、R1803 的有理二同源 $E\longrightarrow E':h^2=C^4-3C^2+3$ 的复合到 $E$ 是 $[2]$，微分 $dC/h=\theta$。取 $b=\bar c$ 与参考 $1$。下文的剩余角在同一实际 $X$ 上；$H_*=\bar h\tau(P_*)$ 一直是 R1808 的原算术值。

## 1　一份有理函数保留全部实际 tame 角色

令 $\mathcal T$ 为 $C$ 在有限值的分歧点在 $E$ 上的全体原像，即 $E'$ 的四个 $h=0$ 点的两两原像。此八点均非 $O$，Galois 稳定。因为 $E'$ 的交换两张之对合是 $Z\mapsto\mathcal T_2-Z$、$\mathcal T_2$ 是非零二挠，这些点在 $E'$ 上阶四，在 $E$ 上由八消去。$C$ 的这些有限值不等于 $0,1,b$（原 $h(b)\ne0$）；在 $T\in\mathcal T$，$v_b(T)=0$，也有 $v_1(T)=0$。原 $D_b=\operatorname{div}W_b$ 的每一点在 $E(k_2)$：两零在 $E'$ 有标记 $(b,\pm h(b))\in E'(k)$，两极在 $(0,\pm\sqrt 3)\in E'(k)$，因 $p\equiv11\bmod12$。各点在定义于 $k$ 的度二 étale 同源下的原像均在 $k_2$。对 $b=1$ 同样成立。$E$ 的算术 $p^2$ 次幂自同态是 $[-p]$，所以 $[p+1]D_b$ 在此意指倍点消去其全部支撑。

写 $D=d/(dx/2y)$，$\beta=D^{p-1}x\in k^\times$ 是 R1806 原规范，令
\[
 P_0(V)={1\over8}\sum_{T\in\mathcal T}{2\over\beta}
       \big\{(D^{p-2}x)(V-T)-(D^{p-2}x)(-T)\big\}.
\]
则 $P_0(O)=0,\ dP_0=\theta$。每个 $T$ 仅可能有 $p$ 阶极，在与 $\theta$ 相切的平移参数 $t=X(V-T)$ 中，其唯一负项为 $(4/(8\beta))t^{-p}$。确 $x\sim(z/2)^{-2}$，$(-1)^{p-2}(p-1)!\equiv1$；$dP_0$ 正则排除了其余所有非 $p$ 倍负项。

对每一 $\lambda\in k_2^\times$，在原 $K=\mathbf Q(\sqrt{-3})$ 的固定本位嵌入选 $a_\lambda\in\mathcal O_K$ 同时满足
\[
 a_\lambda\equiv[\lambda]\pmod{p^2\mathcal O_{K,p}},\qquad
 a_\lambda\equiv1\pmod{8(p+1)\mathcal O_K}.
\]
互素 CRT 给这样的非零数。对 $\lambda^p$ 配共轭，对 $\lambda\in k^\times$ 可选有理整数，故下式定义于 $k$：
\[
             P={1\over e}\sum_{\lambda\in k_2^\times}
                       \lambda^{-1} P_0([a_\lambda]V).                 \tag{1}
\]
每个 $[a_\lambda]$ separable，微分乘 $\lambda$，所以 $P(O)=0,\ dP=\theta$。极点限于 $[a_\lambda]^{-1}\mathcal T$，每处阶至多 $p$；不同标记并极按系数相加。$[a_\lambda]$ 固定 $D_b$ 的每个支撑而这些点不在 $\mathcal T$，故此支撑与全部极不交，且 $P(S)=0\ (S\in\operatorname{supp}D_b)$，因为 $\sum\lambda^{-1}=0$。同样适用参考输入。

完整 $k_2^\times$ 作用在该式中的精度如下。原严格 CM–LT 同构由特征零的同一带微分对数确定；$[\mu]$ 的 Teich 作用在 $X$ 上正是 $\mu X$。两个 $\mathcal O_{K,p}$ 作用相差 $p^2 t$ 时，正式群相减为 $[t]\circ[p^2]$；$[-p]X=X^q\bmod p$ 给 $[p^2]X=X^{q^2}\bmod p$。正式加法律 $F(U,B)-U$ 被 $B$ 整除，故两作用的普通幂级数之差也是 $O(X^{q^2})$。证及每一 $a_\lambda\mu$ 与 $a_{\lambda\mu}$，重排 (1) 得 $P(\mu X)=\mu P(X)\pmod{X^{q^2}}$。这对所有 $\mu$ 同时成立。结合 $dP=dX$，其线性后项的指数 $n<q^2$ 必须既 $n\equiv1\bmod e$ 又 $p\mid n$。至 $q(p+1)$ 的完整展开因而是
\[
        P=X+uX^q+vX^{q(p+1)-p}+O(X^{q(p+1)+1}),\qquad u,v\in k.    \tag{2}
\]
这里 $n=1+e\ell,\ \ell\equiv1\bmod p$，所列是 $\ell=1,p+1$；无须假定任一系数为零。

## 2　逐槽配准及第一角的额外边界

对 $p\nmid n$ 定义 $L_n^{(P)}(b)=\operatorname{Res}_O P^{-n}\eta_b/n$，$L_n^{(X)}$ 同理；该定义就是在相应参数读对数第 $n$ 槽的模 $p$ 值。用 $s_m=\operatorname{Res}_O X^{-m}\eta_b$，则 $s_1=-b,\ s_{pq}=s_p=s_1$，且一般 $s_{mq}=s_m$。这是 $d\log W_b$ 受绝对 Cartier 固定、其系数在 $k$ 的直接后果（$s_p=pL_p\bmod p$，并不判作零）。

对 $2\le j\le p$，$N=q+j-1$，由 (2) 的一次项足以给
\[
 L_N^{(P)}-L_N^{(X)}=-u\,s_j .
\]
另一槽 $N'=q(j+1)-1$ 有 $-1/N'=1$；$P^{1-q(j+1)}=P(P^q)^{-j-1}$，而 $P^q=X^q+O(X^{q^2})$，后项对这些留数不作贡献。故
\[
 -L_{N'}^{(P)}+L_{N'}^{(X)}
       = u\,s_{qj}+\mathbf1_{j=p}\,v\,s_p .
\]
特别 $j=p-1$ 的 $q p-1$ 槽尚未遇 $v$。所以 R1808.(6) 的所有 $j\in\mathcal J$ 在逐个 $b$ 已有 $M_j^{(P)}=M_j^{(X)}$。第一角 (1808.9) 用 $j=p$ 的两项，再加 $+L_{2q-1}$，此加项改为 $-u s_q=-u s_1$；总改变量 $v s_p-u s_1=-(v-u)b$ 在 $\Delta_1=({}\cdot{})(b)-b({}\cdot{})(1)$ 上消失。此处包括最深的 $q(p+1)-1$，没有以 $X$ 的 $p$ 次原函数自由代替真角色。

设
\[
                \mathfrak B_b^{(P)}
                   =\mathcal C_{\rm abs}^2(P\,\eta_b).               \tag{3}
\]
以参数 $P$ 展开，$[P^j](\mathfrak B_b^{(P)}/dP)=-L_{q(j+1)-1}^{(P)}(b)$。故把 (1808.6,9) 中的 $L^{(X)}$、$\mathscr B_b\,dX$ 及系数参数一起换为 $L^{(P)}$、(3) 以及 $P$，原十一个已校准读数逐个相等，$H_*$、$f'_j(b)$、$\rho(b)$ 均继续按原物理模型。又 $P=X+O(X^q)$，读取 (3) 的 $j\le p$ 项时，亦可直接用 $X$（这里 $dP=dX$）。

## 3　全部全域留数与 holomorphic 余项的消去

对任一几何点 $S\ne O$ 令 $Z_S$ 为唯一 Cartier 固定、在 $S,O$ 两点有简单极及留数 $+1,-1$ 的微分，$Z_O=0$。具体写
\[
 k_S(V)={y(V)+y(S)\over2(x(V)-x(S))},\qquad
 Z_S=\mathcal C_{\rm abs}(k_S\theta),\qquad z_S=Z_S/\theta .
\]
此核与两个留数按 $\theta=2\omega$ 规范；当 $S$ 是二挠仍由局部参数 $y$ 给准确留数。$k_S\theta$ 与它的 Cartier 像有相同两个留数，差全纯，超奇性 $\mathcal C\theta=0$ 给所断固定及唯一。在有限域代数闭包上，也可取 $n=\operatorname{ord}S$，$p\nmid n$，等价地 $Z_S=d\log f_{n,S}/n$，$\operatorname{div}f_{n,S}=n[S]-n[O]$。以下一度在几何泛点代入 $S$ 时，只用首个由 Cartier 给的定义，在系数域的完美闭包上成立。

因 $P$ 与 $D_b$ 极不交且在后者取值零，$P\eta_b$ 只可在上述极纤维有极，阶至多 $p$。故第一次 Cartier 已只有简单极。减去按留数配准的各 $Z_S$ 后全纯，再次 Cartier 消去它，给完整恒等式
\[
 \mathfrak B_b^{(P)}
       =\sum_S \big(\operatorname{Res}_S P\eta_b\big)^{1/q} Z_S .     \tag{4}
\]
留数总和零，故参考 $O$ 没有添极。进一步，在每个 $[a_\lambda]S=T\in\mathcal T$ 处用 $t=X(V-S)$，$P$ 对应该标号的主部恰 $(4/(8e\beta))\lambda^{-1-p}t^{-p}$。$\eta_b$ 在该处正则；它固定于 Cartier 且 $dt=\theta$，故 $[t^{p-1}]\eta_b/dt=v_b(S)^p$。记 $c_0=4/\beta\in k^\times$，得到
\[
 \mathfrak B_b^{(P)}
 = {c_0\over8e}\sum_{\lambda,T}\operatorname{Nm}_{k_2/k}(\lambda)^{-1}
             \sum_{[a_\lambda]S=T} v_b(S)^{1/p}\, Z_S.               \tag{5}
\]
$\lambda^{-1-p}$ 属 $k$，每一不同几何极点的全部贡献按同一点相加；开根是实际绝对逆 Frobenius。至此没有待定的全纯微分。

## 4　同源迹在一个固定分歧点回收全部前像

把 $Z$ 留作变元，先在另一变元 $S$ 上计算。为每个固定 $T\in\mathcal T$ 定义唯一核
\[
 \mathcal K_T(Z)= z_Z(T)-{1\over e}\sum_{\lambda}
                                    \lambda^{-p}z_{[a_\lambda]Z}(T).
                                                                    \tag{6}
\]
这个表示本身确实是 $Z$ 上的**有理函数**，可在施下一次 Cartier 前验证。设 $W=D^{p-2}x$。由 R1763.(7) 的加法（也可将 $\ell(S,Z)=2k_Z(S)$ 的 $D_S\ell=x(S)-x(S-Z)$ 再微分 $p-2$ 次），
\[
      z_Z(S)=k_Z(S)-\tfrac12 W(Z)^{1/p}.
\]
具体地 $-D_S^{p-1}\ell=W(S-Z)-W(S)=\ell^p-W(Z)$，而 Cartier 作用于 $\ell\,\omega$ 的 $p$ 次幂系数是 $-D_S^{p-1}\ell$；乘 $\theta=2\omega$ 后得到所示尺度。若令 $r_\lambda(Z)^p=W([a_\lambda]Z)-\lambda W(Z)$，右端微分零，故 $r_\lambda$ 为系数扩至 $k_2$ 后的真正有理函数。由于 $\lambda^{1/p}=\lambda^p$，(6) 中 $W(Z)^{1/p}$ 的两项字面相消。等价的全有理写法是
\[
 \mathcal K_T(Z)=k_Z(T)-{1\over e}\sum_\lambda\lambda^{-p}
             \{k_{[a_\lambda]Z}(T)-\tfrac12 r_\lambda(Z)\}.            \tag{7}
\]
另一验证是将 $z_Z(S)-k_Z(S)$ 的 $S$-常数在 (6) 中按 $\#\ker[a_\lambda]\equiv\lambda^{p+1}$ 消去。以下 $\mathcal C_Z$ 只对已完成此消去的真正有理微分作用。

令 $n_Q=\operatorname{ord}_Q W_b$，则 (3) 还等于
\[
 {c_0\over8}\sum_{T\in\mathcal T}
  \left\{\mathcal C_Z\big(v_b(Z)\mathcal K_T(Z)\theta_Z\big)
                  -\sum_{Q\in\operatorname{supp}D_b}
                         n_Q\,z_Q(T)^{1/p} Z_Q(Z)\right\}.            \tag{8}
\]
这里仅需同源在变量 $Z$ 上的正向值和八个固定分歧点，(5) 的全部逆像求和已经消去。

证明如下。由 $Z_S=\mathcal C_Z(k_S(Z)\theta_Z)$，(5) 可先把 $v_b(S)k_S(Z)$ 在每个 $[a_\lambda]S=T$ 的整纤维相加，再对 $Z$ 作用一次 Cartier。对泛 $Z$，$g_Z(S)=v_b(S)k_S(Z)$ 在 $S$ 上仅有简单极，因 $k_S(Z)=-k_Z(S)$，在 $S=Z$ 的留数（对 $\theta_S$）为 $-v_b(Z)$，在固定 $Q$ 为 $n_Q k_Q(Z)$，并可在 $O$ 有极。故
\[
  g_Z(S)=A(Z)-v_b(Z)z_Z(S)
                  +\sum_Q n_Q k_Q(Z)z_Q(S).
\]
减去各第三类后差全纯，除 $\theta_S$ 为 $S$-常数。因 $v_b(T)=0$，代入 $S=T$ 得
$A(Z)=v_b(Z)z_Z(T)-\sum_Q n_Q k_Q(Z)z_Q(T)$。对任一点 $U$ 有函数迹 $\operatorname{Tr}_{[a_\lambda]}z_U=\lambda z_{[a_\lambda]U}$。确微分迹保留推前的两个留数、交换 Cartier，超奇性给唯一；转完美闭包时只在 $S$ 上使用，亦可由有理加法核及迹后再施 Cartier 直接验证。若两极推到同一点则迹全纯且 Cartier 固定，从而为零。常数的函数迹乘 $\deg[a_\lambda]=N_{K/\mathbf Q}a_\lambda\equiv\lambda^{p+1}\bmod p$。用 $\lambda^{-p-1}/e$ 求和，常数恰保一份；所有 $Q$ 由 $[a_\lambda]$ 固定且 $\sum\lambda^{-p}=0$，该列消失。只余由 $[a_\lambda]Z$ 给的 (6) 以及上式 $A$ 的固定 $Q$ 项。已按 (7) 消完泛点的 $p$ 次根，再施 $\mathcal C_Z$ 即 (8)。

## 5　核的实际短窗与原门

(8) 中最后的 $C$ 只需输入到 $X^{p(p+1)-1}$。甚至 (6) 的同源平均在这个窗的作用可以逐槽给出。固定 $T$，在 $Z\to O$ 的真参数写
\[
         z_Z(T)=-\tfrac12(\beta/2)^{1/p}X^{1/p}+A_T(X),
                    \qquad A_T\in\bar k[[X]] .
\]
确 $W(Z)\sim2^p X^{-p}$，且 $D_XW=\beta/2$，故 $\{W(Z)-(\beta/2)X\}^{1/p}$ 是整幂 Laurent 级数，唯一负项为 $2/X$。$k_Z(T)$ 的负项为 $1/X$，两者相消。于是由 $[a_\lambda]X=\lambda X+O(X^{q^2})$，在上述窗有
\[
  \mathcal K_T(X)=A_T(X)-[X^p]A_T\,X^p
                 -[X^{q+p-1}]A_T\,X^{q+p-1}
                                     \pmod{X^{q+p}}.                 \tag{9}
\]
分数项亦因 $\lambda^{1/p}=\lambda^p$ 相消，误差阶 $q^2/p=p^3>q+p$；整数指数的平均选择 $n\equiv p\bmod e$，所以只剔去所列两项。这里不以未知的泛点 $p$ 次根当成有理函数，也不以 $\mu_6$ 代替完整 $\mu_e$。

(4)、(8)、(9) 给原源、参考两点及全部十一角共用、无任意全纯余项的读取。$\mathfrak B_b^{(P)}$ 只在预定极纤维可有简单极，原 $D_b$ 全部零点及极点的贡献依 (1) 与 (8) 确切处理。在 (1808.10) 中 $D_*(b)$ 与原 $H_*=\bar h\tau(P_*)$ 的等式仍须在固定 $c$ 的同一提升检验。所证的几何运输及留数相消不判定这四个指定点对全部 $p$ 的共同零集。
