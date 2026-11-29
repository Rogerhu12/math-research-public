# R1308　原两个 Fourier 字符槽与 Dixon 短谱的全系数运输及中心对称 Gram 矩阵

日期为 2026-11-29。**已证明。** 保持 R1305 的 $p=6k-1=6N+5>37,\ell=2k-1,\ m=3k-1,\Gamma=(2v)^{2k},\ c=-4/v,\ \gamma^3=-v/4$，$D=d/\omega$，$D=-2\gamma D_0,\ D^3=2v T$。本文先在固定 $\mathbf F_p$ 模型上取 R1061.46–50、59 的相对线性变换矩阵，再按底域线性延拓，记为 $\Phi$；系数不作绝对 $p$ 次根。令 $R_0=FQ_E=-Q_E$，这是实际相对 Picard 参数的标记点。以下 $U,V$ 可作为源或参数的原坐标，以自变量区分。

## 1. 整个实际源块及其单极基本源

对 $0\le n\le2N$ 置
$$
 f_n=U^2(V+v)^{2N-n}(V-v)^n,\qquad f_\infty=2\gamma(V+v)^\ell,\qquad
 g_n=f_n/U .
$$
$f_N=U^m$，$f_n$ 是 $L((p-1)O)$ 的整个 $U^2 k[V]_{\le2N}$ 基，$g_n$ 是其中的 $U k[V]_{\le2N}$ 基：一次多项式 $V+v,V-v$ 独立，二元齐次 $2N$ 次单项给一组基。两块也由 $U\mapsto\zeta U$ 区别。$f_\infty$ 在 $-Q_E$ 单独消失 $p-2$ 阶，在 $O$ 极阶 $p-2$。

R1305 的真三次商坐标满足
$$
 x=AC=\frac{2\gamma(V+v)}{U^2},\qquad y=C^3=\frac{V+v}{V-v},
 \qquad D_0 x=2y-1,\quad D_0 y=-3x^2 .
$$
在 $R=R_0$，实际核 $K(T_E,R_0)=g_{Q_E}(T_E)$，其中 $U^m g_{Q_E}=y^k$。故有完整函数身份
$$
 f_n g_{Q_E}=y^{\ell-n}=C^p C^{-(3n+2)},\quad
 f_0g_{Q_E}=y^\ell,\qquad f_\infty g_{Q_E}=xy^\ell .
$$
由群反射 $\iota$（$\iota^*\eta=-\eta^{-1},\,C=\eta^{-2}$）将 (J.20) 的 $C^{3n+2}=q_n(T)C^2$ 变为倒数及 $T\mapsto-T$；$C^p$ 为微分常数。因此
$$
 f_ng_{Q_E}=q_n\big(-D^3/(2v)\big)(f_0g_{Q_E}),\qquad
 f_0g_{Q_E}=-D(f_\infty g_{Q_E})/(2\gamma). \tag{1308.1}
$$
第二式由 $D_0(xy^\ell)=((3\ell+2)y-(3\ell+1))y^\ell=y^\ell$。这些等式的双方皆在原 $E$ 函数域，非仅在标记的局部做相等。

## 2. 标记处全部小于 $p$ 的 Picard 系数

以 $\tau=\Psi(R)/\delta$ 作 $R_0$ 局部参数，因 $\Psi(R_0)=0$ 且 $D_R\Psi=\delta$。对同一原源的两个有理函数 $b_0,b_1$，若 $b_1g_{Q_E}=D(b_0g_{Q_E})$，则在 $R_0$ 的相对变换满足
$$
              \Phi_{b_1}(R(\tau))=-\delta\tau\,\Phi_{b_0}(R(\tau))
                                  \pmod{\tau^p} . \tag{1308.2}
$$
更一般，只要在原标记处有 $b_1g_{Q_E}=P(D)(b_0g_{Q_E})$，右边就以 $P(-\delta\tau)$ 代替 $-\delta\tau$。不需假中间每个微分都另为合法 Fourier 输入：由 (1061.67) 对两端实际 $b_i$ 的所有 $r<p$，$(D_R+h_Z)^r\Phi_{b_i}(R_0)$ 是 $C_{\rm rel}(\Psi^r b_i g_{Q_E}\omega)/\omega'$。因 Cartier 杀恰当微分，分部将 $D^j$ 换成 $(-\delta)^j r^{\underline j}\Psi^{r-j}$，$j>r$ 时为零。先固定一般 $Z$，则 $h_Z$ 于 $R_0$ 正则；有常项一的局部积分因子 $I_Z$ 满足 $I_Z'=h_Z I_Z\bmod\tau^{p-1}$。逐阶只除 $1,\ldots,p-1$，故 $(D_R+h_Z)^r\Phi(R_0)$ 正是 $r![\tau^r]I_Z\Phi$。对 $0\le r<p$ 合并后，公共单位 $I_Z$ 消去，证明 (1308.2)。尤其
$$
 \Phi_{f_n}=\frac{\delta\tau}{2\gamma}\,
       q_n\!\left(\frac{\delta^3\tau^3}{2v}\right)\Phi_{f_\infty}
                    \pmod{\tau^p} . \tag{1308.3}
$$

基本源的**全局**像也可固定。对一般 $R$，$K(T_E,R)$ 在 $T_E=-Q_E$ 正则。在 $U=0,V=-v$ 的源支，
$f_\infty=c_\infty U^{p-2}(1+O(U^3)),\
c_\infty=2\gamma(-1/(2v))^\ell$，$\omega=-(1+O(U^3))dU/(2v)$。
在目标 $F(-Q_E)=Q_E$ 的不变微分首项为 $dU'/(2v)$；相对 Cartier 保留 $U^{p-1}dU$ 的系数。故 $\Phi_{f_\infty}(R)=-c_\infty\partial_U K(-Q_E,R)$。
由 (1061.65) 此式是 $c_\infty K(-Q_E,R)(h_{-FR}(-Q_E)+\Psi(R))/(2v)$。在 $\mathbf F_p$ 模型识别中 $v^p=-v$，所以
$$
 h_{-FR}(-Q_E)=((V(R)-v)/U(R))^p,\qquad
 K(-Q_E,R)=-1/K(R,Q_E)=-1/g_{-Q_E}(R).
$$
后者用 (1061.76) 以前的规范互易式。分子第一式加 $\Psi$ 是 (1061.95) 中 $\tau_{Q_E}^*\Psi$，其中 $\tau_{Q_E}$ 是原椭圆平移。因 $\ell$ 奇、$\ell+1=2k$，有
$$
 \boxed{\displaystyle \Phi_{f_\infty}(R)
       =\frac{2\gamma}{\Gamma}
         \frac{\tau_{Q_E}^*\Psi(R)}{g_{-Q_E}(R)}.} \tag{1308.4}
$$
这是一般 $R$ 上得到的有理函数身份。

## 3. 原 Fourier 多项式与谱的准确复合

在 $R_0$ 写 $X=-U^3/v^2,\ s=(1-X)^{1/2},\ V=-vs$。令 $F_E(X)=sS(-v^2X)/a_0$ 是 R1137(T47) 的实际目标，$a_0=\delta/(2v^2)$；于是 $\Psi=-\delta U F_E/(2v)$。由原 Miller 函数，
$$
 g_{-Q_E}=U^{-m}((s+1)/(s-1))^k.
$$
在 $(\tau_{Q_E}^*\Psi)/g_{-Q_E}$ 中来自 $\Psi$ 的项阶 $1+m+3k=p+1$；另一项保留实际 $(V-v)^p/U^p$。利用 $s-1=U^3/(v^2(s+1))$ 与 $(-v)^p=v$，算得
$$
 \frac{\tau_{Q_E}^*\Psi}{g_{-Q_E}}
      =v^{1-2k}(1+s)^{4k-1}+O(U^{p+1}).
$$
特别 (1308.4) 在 $R_0$ 是单位。令 $L=4k-1$、$H_0=\delta(2v)^{\ell-1}$、
$\kappa=\delta^3/(16v^2)$。由真实角色 (1061.51) 得 $\Phi_{f_n}=U h_n(V)$，其中 $\deg h_n\le2N$；也可直接用 $k[E\setminus O]=k[V]\oplus U k[V]\oplus U^2k[V]$ 及极阶界读出。将上式及 (1308.4) 代入 (1308.3)，约去 $U$，得
$$
 \boxed{\displaystyle
 h_n(-vs)=H_0 F_E(X)
   \left(\frac{1+s}{2}\right)^L
   q_n\big(\kappa X F_E(X)^3\big)\pmod{X^{\ell+1}} .} \tag{1308.5}
$$
初始常数为 $-\delta v^{-2k}2^L/(2\Gamma)=H_0$，等价于 $v^{p-1}=-1$。约去 $U$ 后精度 $O(U^{p-1})$；两边都只含 $U^3$，而 $3\ell=p-2<p-1$，所以确含 $X^\ell$ 槽。在 $n=N$，$h_N(-vs)=\mathsf Q(X)=H_p(-v^2 X)$；这给实际 Fourier–Padé 分母的全部系数，且右边 $X^{N+1},\ldots,X^{2N+1}$ 全为零。作为原 (T47) 的 $F_E$ 始终按同一代数级数理解。

## 4. 整个字符块的对称矩阵

现用 $w=C$ 在 $A=1$ 的原 Fermat 点，$y=w^3,\ b=(1-y)^{1/3}$。则 $U=-s_0w/b^2,\ V=-v(1+y)/(1-y)$，$s_0=v/\gamma$。$\theta(w)=w F_D(y)$，$F_D={}_2F_1(1/3,2/3;4/3;y)$，记 $t=\theta(w)$。由 $D_0=-\partial_t$ 及 $D=-2\gamma D_0$，$\tau=t/(2\gamma)$ 到本节所用次数；形式上两者导数相同、常项为零，次数 $<p$ 内逐项可积。于是
$$
 X=-4y/(1-y)^2,\quad F_E(X)=t b^2/w,\quad
 \kappa X F_E(X)^3=-a^3 t^3\quad (a=-\delta/\Gamma).
$$
这里最后一式用 $\Gamma^3=(2v)^{p+1}=-4v^2$；比较下述 $w^{3i+1}, i\le2N$ 全在 $p$ 以下。令
$$
 R_n(y)=\frac{(1-y)^{2N}}{H_0}\,h_n\!\left(\frac{-v(1+y)}{1-y}\right)
       =\sum_{i=0}^{2N} M_{ni}y^i .
$$
因 $(1+s)/2=1/(1-y)$，$L=4k-1$，(1308.5) 化为
$$
       t q_n(-a^3t^3)=w b^2 R_n(w^3)
$$
在上述所有次数成立。具体地，未约去分子的幂时是 $tq_n=w b^{p+2}R_n$，因为 $2+6N-3L=-p-2$；常项一的 $b^p$ 在 $<p$ 的 $w$ 槽不贡献。由 (J.23) 对每个谱系数有
$$
 w b^2 \sum_{i\ge0}[\lambda^j]q_i(\lambda)w^{3i}
       =\frac{(-1)^j t^{3j+1}}{(3j+1)!}.
$$
代入得到整块
$$
 \boxed{\displaystyle
 M_{ni}=\sum_{j=0}^{\min(n,i)}
       a^{3j}(3j+1)![\lambda^j]q_n(\lambda)\,[\lambda^j]q_i(\lambda),
 \qquad \Phi f_n=\delta\sum_{i=0}^{2N}M_{ni}\,g_{2N-i}.} \tag{1308.6}
$$
第二式用 $(V+v)/(V-v)=y$ 和 $H_0=\delta(2v)^{2N}$。所有阶乘最高至 $6N+1<p$。写 $Q_{ij}=[\lambda^j]q_i$，则 $M=Q\,\operatorname{diag}(a^{3j}(3j+1)!)Q^{\mathsf t}$；方阵 $Q$ 下三角，其对角是 $(-1)^j/(3j+1)!$，故每个从零起的前 $b$ 阶主子式均为 $\prod_{j<b}a^{3j}/(3j+1)!$，是单位。又 $[-1]^* f_n=f_{2N-n}$，原相对核满足 $K(-T_E,-R)=K(T_E,R)$，源、输出微分都同取负号，所以 $\Phi$ 与反演交换。因 $V(1/y)=-V(y)$，得 $R_{2N-n}(y)=y^{2N}R_n(1/y)$，亦即 $M_{2N-n,2N-i}=M_{ni}$。中行的首两槽与末两槽仍可能同时消失；完整前主子式的单位性不能代替这个指定行的非零。全文为纸面证明。