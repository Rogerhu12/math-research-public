# R1512　原有向半步的非挠有理端、物理 Jacobi 伴随与整个标记代数中的逆元

沿用 R1504、R1507、R1509 的 $p=6k-1\equiv11\bmod12,\ p>37,\ N=k-1,\ a=2k,\ m=3k-1,\ \rho=2^a,\ \rho^3=4$。本篇 $z=B,\ X=1-B$ 是实际物理标记。$P(B)$ 为首一对称 Jacobi，$P(1-B)=-P(B),\ A_1=P(1)=-P_0$。R1372 §3 的 $L={}_2F_1(-N,k;a+1;z),\ g_X=(X_{\rm op}-1/9)f$ 使用 $X_{\rm op}=(\theta+1/3)^2-z(\theta+7/6)(\theta+1/6)$，不要与 $1-B$ 混同。R1509 已证明 $24A_Gg_X=D_L-L,\ D_L=\sum_{j\le N}l_jz^j/(2j+1)$，给其完整双 Dixon 原函数。

## 一　在两条真实 $z=1$ 分支上读同一个点

R1294 的旧有限源记为 $G_o(t)=\sum_{j=0}^N(5/6)_j t^j/(4/3)_j$。R1509 的 $\tau(x,Y)=3xY G_o(-4x^3)$ 在 $E_\beta:Y^2=1+4x^3$ 上满足 $d\tau=3dx/Y$，唯一极在 $O$ 恰 $p$ 阶。记 $e_N=(-4)^N(-N)_N/(a+1)_N=4^N N!/(a+1)_N$。在 $y$ 的全有理线上，写
$$
 \varphi=\frac{(y-1)(y+3)^3}{16y^3},\quad
 L_+=\frac{2^{2-a}(1+y)^a}{(y+3)y^m},\qquad
 L_-=\frac{2^{2-a}(y-1)^{2a-1}}{(y+3)y^m}.
$$
将 R1509.3 除以其 $S$，用该篇 $P_1,P_2$ 的 $-4x_i^3$ 逐项得
$$
 D_L(\varphi)=L_+\left\{\tfrac32+
       \frac{3y}{(1+y)^2}G_o\!\left(\frac4{(1+y)^2}\right)\right\}
 +L_-\left\{\tfrac32+
       \frac{3y}{1-y}G_o\!\left(\frac4{1-y}\right)\right\}.       \tag{1}
$$
式中为同一 $G_o$ 在两个指定位置的值。原 $L$ 的两支和为 $L_++L_-$，其有限末项均已包括在内。单项有极处应取整个 (1) 的正则值。

取 $d^2=3,\ i^2=-1,\ \lambda=id$。因 $p\equiv11\bmod12$，$d\in\mathbf F_p,\ i^p=-i,\lambda^p=-\lambda$。置
$$
 A=(\rho/2,-d),\qquad A'=(-\rho/2,-i).
$$
在 $y=3$ 取 $r=2d,\ W=d,\ b=2/\rho,\ s=-1$，则 $S=1$，R1509 的 $P_2=A,\ P_1=-[2]A$：倍点横坐标为 $-x(A)/2$，纵坐标为 $Y(A)/2$。在 $y=-1$ 取 $r=-2i,W=i,s=1$，亦有 $S=1,\ P_2=A'$。在那里 $b=0$，须保 $C_1\tau(P_1)$ 的有限首项。因 $x_1=-1/(\rho b^2),Y_1=r/(2b^3)$，有
$$
 \lim_{b\to0}b^p\tau(P_1)=3e_N r/(2\rho^{3N+1}).
$$
这里 $3N+1$ 偶数，且 $W^{-p}=i,\ \rho^{3N}=4^N=\rho^{-2}$。根的符号与取 $S=1$ 同步。于是
$$
 \boxed{\quad D_L(1)=\frac{3\rho}{2}+\frac32 e_N\rho^2+
          \frac3d\tau(A)=\frac{3\rho}{2}-\frac32 e_N\rho^2+i\tau(A').\quad}    \tag{2}
$$

核这里倍点与两臂的相容。取 $O$ 处 $t=-2x/Y,\ x=t^{-2}+\cdots,\ Y=-2t^{-3}+\cdots$，故 $\tau=-6e_N t^{-p}+\cdots$。在整个椭圆上
$$
 \tau([2]P')-2\tau(P')=-18e_N(x^2/Y)^p,\qquad
 \tau([\lambda]P')-\lambda\tau(P')=(6e_N/\lambda)(Y/x)^p .
 \tag{3}
$$
第一式左侧导数零，其 $p$ 次根只在 $E[2]$ 有至多单极，且在 $[-1]$ 下反号、在 $x\mapsto\zeta_3 x$ 下权为二（$p$ 次逆角色）。写成 $Y h(x)$，有限可有的三单极迫 $h(x)=H(x)/(1+4x^3)$ 且 $\deg H\le2$，角色只留 $x^2/Y$。由 $O$ 处 $t([2])=2t+\cdots$ 定首常数。第二式使用在本式规范下的真实三同源
$$
 x([\lambda]P')=(x+x^{-2})/\lambda^2,\qquad
 Y([\lambda]P')=Y(1-2/x^3)/\lambda^3 .
$$
代入给相同三次曲线、导子乘子 $\lambda$ 且在 $O,(0,\pm1)$ 外无极；这是以 $(0,\pm1)$ 为核的三同源（保 $O$ 的非恒曲线态射是群态射；横坐标在 $x$ 上给度三）。其差的 $p$ 次根形为 $Yh(x)$，仅允许 $x=0$ 单极及 $O$ 单极，故仅为 $Y/x$ 的倍数。用 $t([\lambda])=\lambda t+\cdots,\lambda^{-p}=-1/\lambda,\lambda^2=-3$ 锁第二首常数。这也从群律解释了两实端不独立：$A'=-[\lambda]A$，由 (3) 严格有 $i\tau(A')-d\tau(A)=3e_N\rho^2$。代 (3) 于 $y=3$ 的 R1509.3 正给 (2) 首式；于 $y=-1$ 直接代消极值则给次式。

特别
$$
 D_L(1)=\frac{3\rho}{2}\{1-3G_o(-2)\}+
                      \frac32\frac{N!}{(a+1)_N}.                  \tag{4}
$$
对应点确有不随 $p$ 变的有理源：在整曲线 $\zeta^2=\xi^3+108$ 上取 $P_*=(6,-18)$，由 $\xi=12x/\rho,\ \zeta=6dY$ 回收 $A$。可在特征零固定 $\rho^3=4,\ d^2=3$ 作相同缩放，底域约化后取上述实际支。弦切公式给 $2P_*=(-3,-9),3P_*=(-2,10)$，故 $6P_*$ 的横坐标为 $109/25$。整短 Weierstrass 模型上的有理扭点具有整数坐标（Nagell–Lutz），所以 $P_*$ 非挠。这里只读取指定端的 $g_X(1)$，两次写法没有提供两个独立单位，也不同于实际整个第四泛函。

## 二、原有限 $f$ 的守恒式与节点值

记 $c=2/3,\ {\cal J}=BX\partial_B+c-kB,\ {\cal B}=X\partial_B-k$，令 $q={\cal J}f,\ K=Xg_X/B$。R1509.4–5 给
$$
 X H_C q={\cal J}K,\qquad {\cal B}q=K-f/12,\qquad
 H_C=BX\partial_B^2+(1-a)(1-2B)\partial_B-k^2.
$$
设
$$
 P_b=BX P'+(a+NB)P,\qquad
 \Omega=BX(Pq'-P'q)-a(1-2B)Pq-BP K .
$$
有以下全多项式恒等式
$$
 \begin{split}
 P_b&=aP_0\,{}_2F_1(-N,-N-1;a;B),\\
 P_b'&=k(N-\theta)P,\qquad X P_b'+kP_b=k(a+N)P,\\
 P_b(1-B)-P_b(B)&=kP(B),\\
 \boxed{\quad\Omega=-P_b q-BP f/12,\qquad \Omega'=-P_b\,g_X/B .\quad}    \tag{5}
 \end{split}
$$
第一行的 $B^j$ 系数相对 $P_j$ 为 $(j+a)(N+1)/(N+1-j)$，在 $0\le j\le N$ 整段分母为单位；升到 $N+1$ 的两项严格相消。后两一阶式由 $BX P''+(1+a)(1-2B)P'=N^2P$ 及 $2a+N=-k$ 得，反射用同一 $P(1-B)=-P(B)$。将 $P_bq$ 加入 $\Omega$ 后余 $BP({\cal B}q-K)$，即 (5) 首个框式。另由同一 $P$ 与 $H_C$ 方程直接微分 Wronskian，
$$
 (BX(Pq'-P'q)-a(1-2B)Pq)'=P H_Cq .
$$
减去 $(BP K)'$，用 ${\cal J}K/X=BK'+(c-kB)K/X$ 即得 $-P_b K/X=-P_b g_X/B$。没有 $B=0$ 极，因 $g_X(0)=0$。$\deg\Omega=2N$：$P_b$ 的最高系数 $(a+N)(N+1)$ 与 $g_{X,N}=-N l_N/[12A_G(2N+1)]$ 均为单位，而 $2N<p$。积分常数真实为 $\Omega(0)=-acP_0 f(0)$，不由导数擅定。

## 三、完整正块含 $B=0$ 的物理逆

令 $J_{\rm SS}=BP(B)$，原节点代数取 $A_{\rm SS}=\mathbf F_p[B]/(J_{\rm SS})$。原 Cauchy 第二分子为 R1495 的 $R_c$，其在内部根 $\beta$ 的值是 $-1/K_\beta,\ K_\beta=\beta(1-\beta)P'(\beta)$。取 $I_0=\beta_0/2,\ T_Z=I_0P-R_c$；R1497.1 已确定 $R_c=(3\kappa\gamma/A_1)Z_0+(3\kappa/\delta)VP$，故 $T_Z$ 是同一物理有界第二类源的规范代表。R1495.9 的准确方程为
$$
 BX(P R_c'-P'R_c)-a(1-2B)P R_c=1-aI_0P^2 .
$$
展开得
$$
 \boxed{\quad
 P_b T_Z-1=BP\{I_0X P'+I_0NP-XR_c'+kR_c\}.
 \quad}                                                           \tag{6}
$$
从而 $T_Z$ 是 $P_b$ 在**全** $A_{\rm SS}$ 的乘法逆。内部值 $P_b(\beta)=K_\beta$；附加点 $P_b(0)=aP_0,\ T_Z(0)=1/(aP_0)=3/P_0$。由 (5–6)，$q=-T_Z\Omega$ 在同一全代数中逐点成立，包含此额外点。以 $\Phi_{T_A}=w(X)$ 使用 R1259.4，遂有
$$
 -\frac{G(T_A,q)}{6m^2}
 =-\frac{w(1)\Omega(0)}{aP_0^2}
         -\sum_{P(\beta)=0}\frac{w(1-\beta)^p\,\Omega(\beta)}{K_\beta^2}.
 \tag{7}
$$
与此相校准，$-G(T_A,P_b)/(6m^2)=a w(1)+\sum_\beta w(\beta)$，全根反射和 Frobenius 置换可在这一无权内部和消去。又由 R1259.5 与 $\epsilon_\beta=K_\beta^{p-1}$，有 $G(T_Z,P_b)=6m^2(1+3\sum_\beta(1-\beta)^a)$。这两个指定标量均未预设非零。(7) 的真正平方权和、两端的 Dixon 输入和 (6) 的逆相位还有待作用到完整 whole-MW/原共同零门。未将正代数乘法当作 Hecke 乘法。

**来源。** R1259、R1294、R1372、R1380、R1495、R1497、R1504、R1507、R1509。本文除读原结果外均为纸证。


**root 核验。** 在 $Y^2=1+4x^3$ 上直接核倍点、实际 $\sqrt{-3}$ 三同源的坐标及切向首项，两个 $D_L(1)$ 表达确由同一 $A'=-[\lambda]A$ 相连；$y=-1$ 的 $b^p\tau(P_1)$ 有限项未丢。固定 $\zeta^2=\xi^3+108$ 的三次倍点及 $6P_*$ 非整坐标给非挠性，只据此保指定端点，不推其模 $p$ 原函数非零。Jacobi 方程逐式给 $P_b'$、反射和守恒式，$g_X(0)=0$ 支付有限性，$\Omega(0)$ 为真实积分常数。由原 $R_c$ 的 Wronskian 方程展开得到 (6)，且 $B=0$ 准确为 $P_b(0)T_Z(0)=1$。回读 R1259.4–5，按其同一 Frobenius 权逐项代入得到 (7) 与两个校准行；没有删平方分母或额外标记，也没有把两个实臂算作两个独立单位。全文纸证，未执行数学程序。
