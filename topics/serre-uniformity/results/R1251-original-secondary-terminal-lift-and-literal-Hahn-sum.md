# R1251：二级末端的下一位与原字面 Hahn 双和的准确比较

日期：2026-11-28。**已证明。** 本篇在 $p=6N+5\ge41$ 处把 [R1248](R1248-original-first-secondary-double-pole-and-next-digit.md) 的字面 $V_N^\circ$ 与 [R1225](R1225-original-Hahn-right-factor-single-source-and-marked-sum.md) 的原字面 $W_N$ 比较到模 $p^2$。所有调和数都在明确的有限区间中读取。

## 1. 一次只改一个下参数，并保留整终止长度

令 $\tau=p/6=N+5/6$，$n=N-r$。保持原
$$
u_r=\frac{(2/3)_r(1/6)_r(1/2)_r}{(4/3)_r(r!)^2},\qquad
h_{r,d}=\frac{(-n)_d d!(2/3)_d}{(r+4/3)_d(3/2)_d(5/3)_d},\qquad
W_N=\sum_{r=0}^Nu_r\sum_{d=0}^{N-r}h_{r,d}.
$$
在有理数上取 $\widetilde h_{r,d}$ 只将 $(r+4/3)_d$ 换成 $(r+4/3-\tau)_d$；$u_r$ 和 $(-n)_d$ 都保留。令 $\widetilde W_N$ 是同一个三角形上相应的和。置 $z=r-\tau$，则 $z+5/6=-n$、$z+4/3+n=1/2$ 为**有理数上的准确等式**。因此 R1194 (HC.21)–(HC.23) 的两步有限证书在此处直接于 $\mathbf Q$ 成立。具体，若 $t_r^*=-\sum_{d=0}^{n}\widetilde h_{r,d}/12$，取 $\alpha=z+4/3=1/2-n$，对 $r<N$ 相邻行比是 $\alpha(n-d)/(n(\alpha+d))$；其 $d=n$ 端为零。两行相减后剩下 HC.22 的 $-1/(3\alpha)$ 乘 $\sum_{d=0}^n(-n)_d d!/((\alpha+1)_d(3/2)_d)$，此和由 HC.23 的证书准确为 $-\alpha/(\alpha-1)$。同时 $r=N$ 的原行只有 $d=0$。于是
$$
(z+1/6)t_r^* -\frac{(z+5/6)(z+2/3)}{z+4/3}t_{r+1}^*=-\frac{1}{36(z+1/3)},\qquad t_N^*=-1/12.
\tag{1251.1}
$$
两项式在 $r<N$ 读，末端单独读；未引入负长度或非整数截断。

## 2. 同一变形的精确可分离表达

用一个自变量 $t$ 记有理函数
$$
H_r(t)=\frac{(4/3-t)_r(1/6-t)_r}{(5/6-t)_r(2/3-t)_r},\quad
b_r(t)=u_rH_r(t),\quad a_s(t)=\frac{1}{18H_s(t)(s+1/3-t)(s+1/6-t)},
$$
$$
V(t)=\sum_{0\le r\le s\le N}a_s(t)b_r(t).
$$
在 $t=0$ 恰有 $a_s(0)=A_s^\circ$、$b_r(0)=B_r^\circ$、$V(0)=V_N^\circ$，均保持 R1248.4 的原尺度。对 $r<N$，(1251.1) 除以 $(z+1/6)H_r(\tau)$ 后变为相邻两个 $t^*/H(\tau)$ 之差 $-a_r(\tau)/2$。在 $r=N$，$z=-5/6$，$(z+1/3)(z+1/6)=1/3$，实际末端为 $t_N^*/H_N(\tau)=-a_N(\tau)/2$。从 $N$ 倒读再乘原 $u_r$，有限换序即得
$$
\boxed{\displaystyle \widetilde W_N=6V(\tau)\quad\text{于 }\mathbf Q.}
\tag{1251.2}
$$
这是一个在**特定** $t=\tau$ 成立的有限等式。下一节分别展开两端各自明确定义的有限变形，不把 (1251.2) 当成关于任意 $t$ 的恒等式求导。

## 3. 保留全部一阶项的模 $p^2$ 身份

令 $\mathcal H_s(x)=\sum_{i=0}^{s-1}1/(x+i)$（$\mathcal H_0(x)=0$），定义
$$
u_s^{(1)}=-\mathcal H_s(4/3)-\mathcal H_s(1/6)+\mathcal H_s(5/6)+\mathcal H_s(2/3).
$$
这是 $H_s'(0)/H_s(0)$，与原 $u_s$ 是不同对象。明确写出两条有限纠正项
$$
\begin{aligned}
D_1&=\sum_{0\le r\le s\le N}A_s^\circ B_r^\circ
\left[u_r^{(1)}-u_s^{(1)}+\frac1{s+1/3}+\frac1{s+1/6}\right],\\
D_2&=\sum_{r=0}^Nu_r\sum_{d=0}^{N-r}h_{r,d}\,\mathcal H_d(r+4/3).
\end{aligned}
\tag{1251.3}
$$
$D_1=V'(0)$ 来自两个 $H$ 的方向相反和外部两个一次分母各自的导数。$D_2$ 只来自原内核唯一被替换的下参数，因为 $1/(r+4/3-t)_d$ 的对数导数为 $+\mathcal H_d(r+4/3)$。$d=0$ 项的此导数为零，而 $D_1$ 的 $s=0$ 外因子导数不能删除。

所有 Taylor 系数在 $t=0$ 的 $\mathbf Z_{(p)}$ 中：$r,s\le N$，$r+d\le N$，$5/6+i$ 在 $i\le N-1$ 时尚未出现 $p/6$；$s+1/6$、$s+1/3$ 的整数倍分别位于 $1,\ldots,6N+1$、$1,\ldots,3N+1$，不达 $p$。$(4/3)_r,(2/3)_r,(1/6)_r$ 与 $(r+4/3)_d,(3/2)_d,(5/3)_d$ 在这一三角形皆为单位。扰动到 $t=\tau\in p\mathbf Z_{(p)}$ 保持这些单位；特别 $(5/6-\tau)_r=(-N)_r$ 在 $r\le N$ 处合法。因而可逐项使用模 $p^2$ 的有限乘积展开
$$
V(\tau)\equiv V_N^\circ+\tau D_1,
\qquad \widetilde W_N\equiv W_N+\tau D_2.
$$
由 (1251.2) 和 $\tau=p/6$ 得准确符号
$$
\boxed{\displaystyle 6V_N^\circ-W_N\equiv\frac{p}{6}(D_2-6D_1)\pmod{p^2}.}
\tag{1251.4}
$$

在 $W_N\equiv0\pmod p$（特别在原共同零）时，R1248.5 同时给 $V_N^\circ\equiv0\pmod p$；这时可除一次 $p$。令 $L=(N+1)p-1$、$K_*=(p^2-1)/6$、$G=(pA_{K_*})(pB_{K_*})$，则 R1248.4 与 (1251.4) 给
$$
\boxed{\displaystyle pT_L\equiv G\left[\frac{W_N}{6p}+\frac{D_2-6D_1}{36}\right]\pmod p.}
\tag{1251.5}
$$
其中 $G$ 为单位。括号为零当且仅当该二级末端整。等式保留的是原**有理** $W_N$ 的下一位和两条显示的有限调和纠正；仅知模 $p$ 的谱 jet 消失并不足以单独确定 $W_N/p$ 或将它置零。此处也未忽略两个纠正项的潜在抵消。全篇为纸面证明。
