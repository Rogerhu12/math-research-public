# R1519　正 Miller 原函数的真实 CM 接触、完整 Möbius 主部及反标记的首 $p$ 槽

2026-11-30。会话 Astra-serre-24b8836b-20261126，o1_theta_resume。**已证明（原候选的等价实现及必要恒等式）**；全文纸证。

保持 R1500、R1513、R1517 的 $p=6k-1\equiv11\bmod12,\ p>37,\ k$ 偶，$a=2k,\ n=a-1,\ N=k-1,\ m=3k-1$；$B=b^3,\ X=s^3=1-B,\ U=\gamma bs,\ V=v(2B-1),\gamma^3=-4v^2,\ \kappa=\gamma/(2v)$，故 $\kappa^2\gamma=-1$。基曲线 $E_0$ 的分裂 $U=0$ 标记为 $Q=(0,v),-Q=(0,-v)$，无穷点为 $O$。取 $D=d/\omega,\ \omega=dU/(2V)$，$Db=-s^2/\kappa,\ dB=3U^2\omega/(2v)$。$P=P(B)$ 为原首一 Jacobi，$P(1)=A_1,\ P(0)=-A_1$，$h=UP/\gamma,\ f_1=h/A_1$，$D^2 f_1=-U f_1/4$。原 $Q$ 短函数 $f_0(Q)=1$，保留 R1275 的整个 $Z_0/f_1+A_E I_Q=-\kappa f_0/f_1$，含 $DI_Q=U,\ I_Q(Q)=0,\ A_E=A_1^2/\delta$。只在该短展开的合法精度使用此式。全局 Gauss 最后安全截断
$$
 C(X)=\sum_{i=0}^n \frac{(1/6)_i^2}{(2/3)_i\,i!}X^i
$$
与原 $f_0$ 在此所需精度相同。已发表的 ML/Gauss 札记 W6–W9 给
$$
 D(-\kappa C/f_1)=\frac{1+\alpha J(X)}{f_1^2},\quad
 J(X)=\int_0^X t^n P(t)\,dt,\quad \alpha=3c_n/(4P(0)).
 \tag{1}
$$
其中 $c_n=[X^n]C$，$J$ 自 $X^a$ 起。以下不把 $C$ 当作全局齐次解。

## 一、原 P2 与低前缀的物理椭圆实现

设 $M$ 为 R1500 的真实 $M_B$，$\deg M\le a,\ M\equiv A_1^2 B^n/P^2\bmod X^k$，并满足 P2。R1500.3–4 在 $B$ 线上给唯一 $\deg E\le n$ 及 $j=(B/X)^a E$，其中
$$
 dj=M\,d(B/X)^a,\quad M= E+(BX/a)\partial_B E,\quad E(1)=1 .
$$
这已付正 Miller 原函数；本篇使用下面的同一物理 $p$ 次标架。取 $g=b^2/s=\gamma B/U$，它下降 $E_0$。确有
$$
 U^4B^{2a-2}X^{-a-1}=\gamma^4 g^p,\qquad
 Y=\frac{2v}{\gamma^2}\frac{j}{g^p}
    =\frac{E(B)}{\kappa B^n U},\qquad
 DY=\frac{M P^2}{B^n}\,h^{-2}=\frac{\gamma^2 M}{B^n U^2}.
 \tag{2}
$$
第一式两边除去常数后都是 $b^{2p}s^{-p}$，其余由 $dB$、$3a=1$ 得。在 $Q$ 是一阶极，在 $-Q$ 至多 $3n+1=p-1$ 阶极，在 $O$ 至少二阶零，其余有限处整。令
$$
        F_Y=-f_1Y/\kappa=P(B)E(B)/(A_1 B^n).
$$
由 (1)，相应 $E_C=A_1 B^n C/P$ 在 $X=0$ 的 $\mathcal D=1-(BX/a)\partial_X$ 像为
$M_C=A_1^2 B^n(1+\alpha J)/P^2$。原 $M$ 与 $M_C$ 相符至 $X^{k-1}$；$\mathcal D$ 在 $X^i$ 的对角为 $1-i/a$，在 $0\le i\le k$ 全为单位，特别 $i=k$ 时为 $1/2$。因此
$$
 F_Y-f_0=\Delta X^k+O(X^{k+1}),\quad
 Y+\kappa f_0/f_1=O_Q(U^m),\qquad
 \Delta=2[X^k]\!\left(M-\frac{A_1^2 B^n}{P^2}\right).            \tag{3}
$$
在原 $b=1$ 支 $X=s^3,\ f_1=s+O(s^4)$；$3k=m+1$ 正给此精度。在 (3) 用原 $f_0$ 时，$I_Q$ 的补项已保留。

P3 进来时钉的是 (2) 的实际导数。在每个内部 $\beta$ 的升点 $S$，
$$
 DY(S)=\chi\,\frac{\gamma^2X_\beta^a w(X_\beta)^p}{\beta^n U(S)^2},
       \qquad\chi=\Lambda/A_1^2 .
\tag{4}
$$
在 $-Q$ 的原 $M(0)=\chi w(1)^p$ 单独保持。R1517 的整个实际首 $p$ Miller 消极式使用 $J_M=M/X^a=B^nU^2(DY)/(\gamma^2 X^a)$，因此 (2)–(4) 与 P3 的对象相同。它们没有将 $D^2Y$ 另作节点任意量。

还有一个无条件的比较代表。在 $X=0$ 取
$$
 E_*=B^{k-1}[A_1 B^k C/P]_{\le k},\qquad M_*=\mathcal D E_* .
 \tag{5}
$$
它有 $\deg E_*\le n$，直接给 $F_*-f_0=O(X^{k+1})=O_Q(U^{m+4})$，$Y_*$ 在 $-Q$ 的极阶至多 $3k+1=m+2$。此代表用于比较全主部，未指定为符合原 $r$ 的可整除条件或 P3 的 $M$。

## 二、原完整 Möbius 行的两 deck 与所有极

R1316 的原单标记 $Q'$ 是 Fermat 盖 $b=1,s=0$，该度三同源在此 étale。对 $T=P_+(B)+b^2R_-(B)$，$\deg P_+\le N,\deg R_-<N$，原 $A=bP$。原行用 $H_\lambda=(f_0-\lambda f_1)^m/(\kappa f_1^{m+2})$ 取 $Q'$ 的 $H_\lambda(T/A)\omega$ 留数。$\lambda$ 是外参数。将两原 deck 分别在该标记写为
$$
 1/b=B^{-a}b^p,\qquad b=B^a b^{-p},\qquad
 b^{\pm p}=1+O(s^{3p}),\quad
 \mathcal T(B)=B^{-a}P_+(B)+B^a R_-(B).
$$
因 $3p>m+2$，整个负主部可从这一支下降 $E_0$，无需将其它两个 CM 升点的留数相加。取
$$
 \nu_\lambda=\frac{(-Y/\kappa-\lambda)^m\,\mathcal T\,\omega}
                    {\kappa f_1^2P}.
$$
在 $Q'$ 比较 $(F_Y-\lambda f_1)^m$ 与原分子。由 (3)，第一差为 $m\Delta s^{m+1}+O(s^{m+2})$，独立于 $\lambda$。又 $\omega=\kappa(1+O(s^3))ds$。故准确有
$$
 L_\lambda(T)=\operatorname{Res}_Q\nu_\lambda
       -m\Delta\,\frac{P_+(1)+R_-(1)}{A_1}.
 \tag{6}
$$
于是所有 $L_\lambda-L_0$ 的整个主部差都由此全局代表给出；对 (5)，所有 $L_\lambda$ 的主部亦准确，包括 simple 槽。单独的 $L_0$ 在一般候选 $M$ 上仍保 (6) 的校正。

内部 $SS$ 处 $Y$ 整，核本身仅含 $f_1^{-2}$，乘原输入后至多三阶极。在 $-Q$ 正块的整核 $\nu_\lambda$ 极阶至多 $m(p-1)+p+3$，负块至多 $m(p-1)-p+1$，分别用 $B^{\mp a}$ 的阶 $\mp(p+1)$、$f_1^{-2}$ 的二阶极；若 $Y$ 实际极阶降低，界相应降低。对 (5) 可将两界中的 $m(p-1)$ 改为 $m(m+2)$。在 $O$，$f_1^{-2}$ 零阶 $p-1$，$Y=O(U^{-1})$；正块 $B^{-a}P_+/P$ 至少零 $p+1$ 阶，负块 $B^a R_-/P$ 极阶至多 $p-2$。因此无穷没有被省略的极。其他有限极仅可能如上述出现在 $Q,-Q$ 及内部 SS。

在任一内部 $S$ 以 $f_1$ 为参数，$Df_1(S)\ne0,\ D^2 f_1(S)=0,\ D^3f_1(S)=-U(S)Df_1(S)/4$。将 $1/P=U/(\gamma A_1f_1)$，以 $\omega=df_1/(Df_1)$ 读三极的留数，得到
$$
 \operatorname{Res}_S\nu_\lambda
 = \frac{(D^2+U/4)\{U\mathcal T(-Y/\kappa-\lambda)^m\}(S)}
           {2\kappa\gamma A_1(Df_1(S))^3}.                         \tag{7}
$$
确实对 $H/(Df_1)$ 就 $f_1$ 求二导，在 $S$ 等于 $D^2H/(Df_1)^3-H D^3 f_1/(Df_1)^4$。由 (6)–(7) 原整个行等于负的内点留数和、负的实 $-Q$ 留数及 (6) 的校正。不能从 (4) 删除 (7) 展开时的 $D^2Y$ 或反标记读数。

## 三、原最高 $\lambda^{3N}$ 只有一个首 $p$ 系数

因 $3N=m-2$，这个允许的最高 $\lambda$ 槽只保 $Y^2$，(6) 的共同校正在这里没有贡献。利用 $dB=3U^2\omega/(2v),\ U^6=\gamma^6 B^2X^2,\ \kappa^2\gamma=-1$，所取全微分从 $B$ 线拉回为
$$
 \frac{\binom m2 A_1^2}{3}
       \frac{E(B)^2}{X^2 P(B)^3}
       \left(\frac{P_+(B)}{B^{p+1}}+\frac{R_-(B)}{B^a}\right)dB .
$$
常数验算：原 $Y^2$ 槽的因子是
$(-1)^m\binom m2\,2vA_1^2/(3\kappa^5\gamma^4)$，而 $m$ 奇、$\gamma^3=-4v^2$。在 $Q$ 与 $-Q$ 的 $E_0\to\mathbf P^1_B$ 分歧度均三，故
$$
 [\lambda^{3N}]L_\lambda(T)=\binom m2 A_1^2
 \operatorname{Res}_{B=1}\frac{E^2}{X^2P^3}
       \left(\frac{P_+}{B^{p+1}}+\frac{R_-}{B^a}\right)dB .       \tag{8}
$$
在反标记 $B=0$，对应这最后留数的两项正是 $[B^p]E^2P_+/(X^2P^3)$ 与 $[B^{a-1}]E^2R_-/(X^2P^3)$。内部每一 $\beta$ 是三条不分歧升点，其合成与同一个 $B$ 线公式相符。

对实际正输入 $P_+=P,\ R_-=0$，原 $G(P,T)/(6m^2)=P(0)T(0)$，即附加节点的规范线。$T/A=1/b$ 以 $t=f_1/f_0=s+O(s^4)$ 展开有 $[t^3]1/b=1/3$。亦可在 (8) 用 $E=1+3X/16+O(X^2)$，由 (3) 的 $C_1=1/24,\ [X]\mathcal P/A_1=25/48,\ B^n=1-nX+\cdots$ 得；$B^{-p-1}=1+X+O(X^2)$。故
$$
 [\lambda^{3N}]L_\lambda(P)=-\tfrac13\binom m2=-\tfrac18 .
$$
此值的直接局部含义是已知 Möbius 公式的 $1/b$ 首个非恒槽。本篇的全域式另外给出它与真 $-Q$ 的 $p$ 槽及所有内部双极的同一关系：
$$
 \boxed{\quad
 [B^p]\frac{E^2}{X^2P^2}
 +\sum_{P(\beta)=0}
 \frac{a E(\beta)\{2M(\beta)-X_\beta E(\beta)\}}
      {X_\beta^3\beta^{p+2}P'(\beta)^2}=\frac{a}{A_1^2}.
 \quad}                                                          \tag{9}
$$
确实，$E' =a(M-E)/(BX)$。在 $\beta$ 计算 $E^2/(X^2 B^{p+1}P^2)$ 的双极留数，用 Jacobi 方程 $P''/P'=-(1+a)(1-2B)/(BX)$ 正得 (9) 的各项。$B=1$ 的留数为 $-a/A_1^2$，其余无极。若还满足 P3，在 (9) 代 (4) 的真实 $M(\beta)$ 即可。该输入属于实际正块；其为整个饱和 MW 湮灭族所能选取尚需另证，(9) 的各项也尚未证明不能抵消。

**来源与区别。** R1275 的原 Lamé 局部比值，R1316 的原单支 ML 与完整 Möbius 行，2026-11-29《原 ML 对数边界与 Gauss 补偿》W6–W9，R1498、R1500、R1513、R1517。R1500 已给 $B$ 线的 $j$ 与 P2，R1316 已给单支 ML 代表。本篇新处是 (2) 的指定椭圆 $p$ 次标架与连同 $I_Q$ 的真实接触、实际 P3 导数、完整有源两 deck 的三极/反标记公式，以及 (9) 的首 $p$ 槽。全文为纸面推导。


## 原范围与局部校准

式 (1) 沿用已登记札记 W6–W9 的受迫 Gauss 截断，未将该截断提升为全局齐次解。式 (3) 由同一个 $\mathcal D$ 的低次对角求出，未改变 $I_Q$ 的积分常数；式 (6) 因而保留原行的 simple 槽。式 (7) 由三阶极的完整留数计算得到，式 (9) 在 $B$ 线上使用实际 $P''/P'$ 与 $E'$，并保留反标记的 $[B^p]$ 系数。最高 $\lambda$ 槽在输入 $P$ 上的 $-1/8$ 是原局部 Möbius 行已有的校准值；新增是与真椭圆 $Y$、其 P3 导数及全部剩余极的同一全域关系。尚未证明该输入属于完整饱和 MW 湮灭族，也未证明这些剩余项不能抵消，因此不据此关闭 O1 或 O4。
