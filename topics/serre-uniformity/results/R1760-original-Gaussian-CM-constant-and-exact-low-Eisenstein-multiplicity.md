# R1760：原 Gaussian CM 常数的高低读取与第一低 Eisenstein 母的确切重数

日期：2026-12-01（UTC）。会话：Astra-serre-24b8836b-20261126；global_route / o2_gaussian_resume。

**已证明。** 本篇继续 [R1756](R1756-original-Gaussian-canonical-carry-and-three-cuspidal-Hurwitz-slots.md)，读取原 $\chi=\omega^{-2}$ 标签在真实有理 Gaussian CM 点的常数项，而不只读取减去该常数后的粗盘多项式。这个原常数给出一个额外的三阶导数关系。在 $p\mid B_{p-3}$ 且第一粗盘斜率也为零时，原低权 $G_{p-5}$ 在 Gaussian 点的消失阶准确为 $5$ 或 $7$，不能达到 $9$。

本篇不证明第一斜率总是非零，不删除 R1756 的非零粗盘候选，也不将中心深盘只含 CM 点作为结论。全部证明为纸面推导，没有新增或重跑数学程序。

## 1. 原参考、原常数与需要扩大的窗口

设
$$
p=4k+3>37,\qquad m=2k+1,\qquad
\mathfrak b=3k+2,\qquad e=p^2-1.
\tag{1760.1}
$$
保持原参考
$$
E:y^2=x^3+x,\qquad dz=\frac{dx}{2y},
$$
以及原 Hurwitz 归一
$$
x(z)=z^{-2}+\sum_{\substack{d\ge4\\d\ {\rm even}}}(d-1)G_dz^{d-2}.
\tag{1760.2}
$$
通用短式上的实际 Serre 导数仍为
$$
\delta=6b\,\partial_a-\frac43a^2\,\partial_b,
\qquad
\beta=[X^{p-2}](X^3+X)^m=\binom mk\ne0.
\tag{1760.3}
$$
所有没有另写标架的值在 $(a,b)=(1,0)$ 计算。$\beta$ 是实际 Cartier 系数，不是 R1071 的 Moore/Weil 单位 $\beta_0$。

对原 $\chi=\omega^{p-3}=\omega^{-2}$，其常数项使用
$$
N=(p+1)(p-3)=e-2p-2,\qquad N/4=pk+k.
\tag{1760.4}
$$
这比 R1756 §2 明写的 $p(k-1)+\mathfrak b$ 窗口高 $m$，所以不能仅援引旧窗口后直接抽取。

[R1071](R1071-original-p-local-cuspidal-label-polynomials.md) §§11–12 已证明原 canonical eigenparameter 与实际 additive logarithm 相差 $O(z^{p^2})$，并且读 $G_N$ 所需的整个有限展开均在 $N+1<p^2$ 内。因此这里仍使用原参数，并未添加自由的首共振系数。

## 2. 同一 canonical log 在新窗口的完整进位

取 $v=x^{-1/2}\sim z$、$y\sim-v^{-3}$，则
$$
z=vF(v^4),\qquad
F(t)=\sum_{i\ge0}\frac{B_i}{4i+1}t^i,\qquad
B_i=\binom{-1/2}{i}.
$$
保留 R1756 的
$$
f(t)=\sum_{j=0}^{m}\frac{B_j}{4j+1}t^j,\qquad
C=-(-1)^k4^k m!(k!)^2=\frac2\beta.
$$
本篇明确采用
$$
\mathcal B(T)=\sum_{a=0}^{k}B_aT^a\pmod{T^{k+1}},
\qquad
E(T)=\sum_{a=0}^{k-1}\frac{(2a+1)B_a}{4a+3}T^a.
\tag{1760.5}
$$
$\mathcal B$ 比旧窗口多保留 $T^k$；$E$ 仍只到 $T^{k-1}$。

对全部 $i\le pk+k$，同一实际整系数满足
$$
\boxed{\quad
\overline F(t)=f(t)\mathcal B(t^p)
  +Ct^{\mathfrak b}E(t^p)
\quad\text{至 }t^{pk+k}.
\quad}
\tag{1760.6}
$$
逐项证明如下。写 $i=ap+j$，$0\le j<p$。若 $a<k$，R1756 的 Lucas/Wilson 分块完全适用；若 $a=k$，窗口只允许 $0\le j\le k<m$，这些都是普通块，分母 $4j+1$ 为单位。唯一可能抵消分母 $p$ 的 exceptional 余类仍是 $j=\mathfrak b$，其 quotient 分母为 $4a+3$。所需 exceptional 包只有 $a\le k-1$，故 $4a+3\le p-4$。

下一 exceptional 项是
$$
i=kp+\mathfrak b>pk+k.
$$
它的形式 quotient 分母 $4k+3=p$ 不在本篇窗口，绝不定义或使用 $E_k$。所有后续幂乘均由非负次数的整单位级数进行，故该项不能从高次回流。并且本窗 $4i+1<p^2$，没有第二个原分母进位。

在同一窗口中，$F(t)^p=f(t^p)$、$F(t)^{p^2}=1$。后续低变量 $T$ 的次数至多为 $k<p$；换元用的低 $F(T)$ 可直接以 $f(T)$ 代入。

## 3. 同一五次矩准确读取原 CM 常数

记 R1756 §6 已完整求出的五次矩为
$$
a_0=4\beta^{-3},\qquad a_1=\frac12\beta^{-3},
\qquad a_2=-6\beta^{-3},
$$
以及
$$
u_1=2\beta^{-2},\qquad u_2=4\beta^{-2},
\qquad a_p=-\frac3{2\beta}.
$$
在 $t^p=T$ 中取 $t^k$ 槽，保持同一个
$$
\begin{aligned}
Q_5={}&\mathcal B^5(a_0+a_1T+a_2T^2)
 +5C\mathcal B^4E(u_1T+u_2T^2)\\
&+10C^2\mathcal B^3E^2a_pT^2
 +10C^3\mathcal B^2E^3T^2
 +5C^3\mathcal B E^4T^3 .
\end{aligned}
\tag{1760.7}
$$
所有含 $E$ 的项至少带一个 $T$，所以本节到 $T^k$ 的抽取只需 (1760.5) 的 $E$。没有偷用分母为 $p$ 的下一项。

由原 Lagrange 公式、$N\equiv-3\pmod p$ 及 $2-N=5+2p-p^2$，
$$
G_N=-\frac{2}{(N-2)(N-1)}[t^{N/4}]F^{2-N}
=-\frac1{10}[T^k]f(T)^2Q_5(T).
\tag{1760.8}
$$
这里保留了 Hurwitz 归一中的 $N-1$。

令 $u=TF(T)^4=z^4$，则 $du/dT=F^3\mathcal B$。留数换元时的总 $F$ 指数为
$$
2+4(k+1)-3=4k+3=p.
$$
在低 $u$ 窗中 $F^p=1$，所以
$$
G_N=-\frac1{10}[u^k]\frac{Q_5}{\mathcal B}.
$$
R1756 已从同一真 $\sigma,\zeta$ 证明
$$
\frac{Q_5}{\mathcal B}
=\frac5{2\beta^3}
  \left(\frac{\sigma''''}{\sigma}-\frac25\right).
$$
该身份通过本节扩大的 $\mathcal B$ 窗口继续成立；所用
$H(T)=\mathcal B(T)+2TE(T)$ 只需 $E_{k-1}$。因 $4k=p-3>0$，常数不贡献，得到
$$
\boxed{\quad
G_{(p+1)(p-3)}
=-\frac1{4\beta^3}
   [z^{p-3}]\frac{\sigma''''}{\sigma}.
\quad}
\tag{1760.9}
$$

## 4. 真 Kronecker 热递推与全部物理标架

R1756 对同一个
$$
\Theta(z,u)=\frac{\sigma(z+u)}{\sigma(z)\sigma(u)}
$$
证明了完整线性热式
$$
\delta\Theta=\Theta_{zu}-\frac a3zu\Theta.
$$
其三次递推为，对本篇所需 $n<p$，
$$
[z^n]\frac{\sigma''''}{\sigma}
=-\frac4{n(n-1)(n-2)}
\left\{\delta^3G_{n-2}
+\frac{n-2}{3}(\delta a)G_{n-2}
+\frac{3n-4}{3}a\,\delta G_{n-2}\right\}.
\tag{1760.10}
$$
令 $n=p-3$。在 $b=0$ 时 $\delta a=0$，而
$n(n-1)(n-2)=-60$、$(3n-4)/3=-13/3$。因此
$$
\boxed{
G_{(p+1)(p-3)}
=-\frac{\delta^3G_{p-5}-(13/3)\delta G_{p-5}}
       {60\beta^3}
}
\quad\text{at }(1,0).
\tag{1760.11}
$$
这是原常数，不是重新选择参考后人为置零的系数。

更一般地，在同微分标架的 $E_A:y^2=x^3+A x$、$A\ne0$ 上，令
$$
\mathcal R_A=\delta^3G_{p-5}-\frac{13}{3}A\,\delta G_{p-5}.
$$
其权为 $p+1$，而 $\beta$ 权也为 $p+1$。沿 $A=\lambda_0^4$ 的实际微分运输可得
$$
\boxed{\quad
G_{(p+1)(p-3)}
=-\frac{\mathcal R_A^{\,p}}{60\beta^3}.
\quad}
\tag{1760.12}
$$
两边权均为 $(p+1)(p-3)$。这个 $p$ 次方不能在扩域标架中擅删；只在原 $\mathbf F_p$ reference 才可省略。

## 5. 同一有理 CM 点给出的实际条件

原 $\chi=\omega^{-2}$ 确在 R1062 的 forced 模块中。若
$$
p\mid B_{p-3},
\tag{1760.13}
$$
[R1751](R1751-original-Wolstenholme-cuspidal-local-zero-and-noncentral-CM-disk-exclusion.md) 已用 Kurihara、Ribet 及唯一主 $p$ 素全裂，证明该角色的真实全局单位本位映射为零。R1067 将原有理点的完整规范标签放入这一 $p$-only 单位空间。该结论适用于真实有理 Gaussian CM 点，不能只用于假设中的非 CM 点。

R1071 的原常数逐字是
$$
\mathcal P_{\chi,s}(0)
=-(p+1)\,\beta_0^N\,\frac{A_N}{N},
\qquad
A_N=(c^2-c^{-4})G_N.
\tag{1760.14}
$$
所有显示的外因子都是单位：$N\equiv-3\pmod p$，regularizer 已按原角色选择，$\beta_0$ 是原 full-level 单位。由真实 CM 点的本位零，(1760.14) 强制 $G_N=0$。配合 (1760.11)，得
$$
\boxed{\quad
p\mid B_{p-3}
\ \Longrightarrow\
\delta^3G_{p-5}(1,0)=\frac{13}{3}\delta G_{p-5}(1,0).
\quad}
\tag{1760.15}
$$
这一步没有除以零的 circular-unit 系数，也没有把 ambient 标签任意改为零。

若还满足 R1756 第一条原粗盘斜率的零条件
$$
D_1=\delta G_{p-5}(1,0)=0,
\tag{1760.16}
$$
则其三次导数也为零。由于 $G_{p-5}$ 权为 $4k-2$，其在 $\mathbf F_p[a,b]$ 中只含奇次 $b$。$\delta b(1,0)=-4/3$ 为单位；一次导数零先消 $b$ 项，三次导数零再消 $b^3$ 项。因此
$$
\boxed{\qquad
\overline G_{p-5}\in b^5\mathbf F_p[a,b].
\qquad}
\tag{1760.17}
$$
这是模 $p$ 的整个原多项式断言，不是特征零多项式的可除性。

## 6. 反向完整 theta 身份给出一个确切单位

下面把 (1760.17) 的可能重数准确限制为 $5$ 或 $7$。

使用 R1075 的 coefficient-one 归一
$$
\mathcal E_w=-\frac{B_w}{2w}
  +\sum_{n\ge1}\sigma_{w-1}(n)q^n,
\qquad G_w=\frac2{(w-1)!}\mathcal E_w.
$$
记 $H=E_{p-1}$，并按每一步的实际权定义
$$
\mathcal T_w f=H\delta f+w(\delta H)f.
$$
它的 $q$ 展开是 $\theta f=q\,df/dq$。对 $p\nmid n$，
$n^5\sigma_{p-6}(n)=\sigma_5(n)$；对 $p\mid n$，完整右侧的 Frobenius 差保留准确的零。常数亦抵消。固定权 $q$ 原理因而给
$$
\boxed{\quad
\mathcal T^5\mathcal E_{p-5}
 =H^6\mathcal E_6-\mathcal E_6^p .
\quad}
\tag{1760.18}
$$
两边权为 $6p$。这与 R1075 的正向恒等式使用同一个原归一，并非删去 Frobenius 项的近似。

令 $L=H^2\delta$。实际权逐次约化为 $w+i$，直接归纳给
$$
\mathcal T^i f=H^{-w-i}L^i(H^w f).
$$
取 $w=p-5,i=5$，在特征 $p$ 中 $\delta(H^p)=0$，得到真实有理函数身份
$$
L^5(H^{-5}\mathcal E_{p-5})
 =H^6\mathcal E_6-\mathcal E_6^p .
\tag{1760.19}
$$

为读其 Gaussian jet，沿同一常判别式短族取有限参数 $\tau$，使 $\delta=\partial_\tau$，
$a(0)=1,b(0)=0$。$a$ 为偶，$b$ 为奇，且 $b_\tau(0)=-4/3$。
R1075 的同权 $q$ 身份给
$$
\delta H=\beta_{\rm Car},\qquad
\delta^2H=\frac a3H.
$$
第二式也可直接核：$12\delta H=E_{p+1}$，对后者取实际权 $p+1$ 的 Serre 导数，其 $q$ 展开为 $-E_4/12$；除以 $12$ 并恢复同权 $H$ 得 $aH/3$。

取同一方程的偶有限解 $Q$，满足
$$
\delta^2Q=\frac a3Q,\qquad Q(0)=\beta^{-1},\qquad \delta Q(0)=0.
$$
这里只需到 $\tau^{12}$；$p>37$ 使全部递推分母为单位，不调用未支付的无限特征 $p$ 水平解。Wronskian 的导数为零、初值为一，所以在所需有限窗口
$$
Q\delta H-H\delta Q=1.
$$
置
$$
U=H/Q.
$$
则 $U$ 是同一 fine 圆盘的奇参数，并且
$$
\partial_U=Q^2\delta,\qquad L=U^2\partial_U,\qquad
H=\beta^{-1}U+O(U^3).
\tag{1760.20}
$$
此外 $\mathcal E_6=-12b/7$，故
$$
[U]\mathcal E_6=\frac{16}{7\beta^2}.
$$
(1760.19) 右侧的首项因此准确为
$$
\frac{16}{7\beta^8}U^7.
$$
其 Frobenius 项有阶 $p>7$，只是在当前指定槽不贡献，并非从完整式删去。

算子 $(U^2\partial_U)^5$ 在 $U^2$ 上乘
$2\cdot3\cdot4\cdot5\cdot6=720$。其它输入幂不会进入 $U^7$。
所以
$$
[U^2](H^{-5}\mathcal E_{p-5})=\frac1{315\beta^8}.
$$
Wilson 给 $(p-6)!=1/120$，故原 Hurwitz 母满足
$$
\boxed{\quad
[U^2](H^{-5}G_{p-5})=\frac{16}{21\beta^8}\ne0.
\quad}
\tag{1760.21}
$$
若改用 $a=A\ne0$ 的同一 reference，右边为 $16A^2/(21\beta^8)$，仍是单位。

在 (1760.13)、(1760.16) 下，$H^{-5}G_{p-5}$ 是偶正则 series。其常数可以为零或非零，但 (1760.21) 的二次项不能为零。因此
$$
\boxed{\quad
\operatorname{ord}_{b=0}G_{p-5}(a(b),b)\in\{5,7\}.
\quad}
\tag{1760.22}
$$
这里 $a(b)$ 是同一常判别式 fine 族，$b$ 本身是参数。等价地，在已经消去 $b,b^3$ 项后，原齐次多项式的 $b^5,b^7$ 两项不可能同时消失。没有以一般 Wronskian 的非零替代这两个指定系数；其非零组合由 (1760.18) 的真实首 $U^7$ 项直接支付。

## 7. 对原剩余分支的消费范围

在 $p\mid B_{p-3}$ 时，任何没有被 R1756 第一斜率排除的 Gaussian 非中心粗盘候选，都必须满足 (1760.17) 与 (1760.22)。这些是来自**真实 CM 常数及同一低权母**的附加条件；不是把同一个粗盘余根再换一次坐标。

这仍不证明该条件不可能。重数 $5$、$7$ 均须保留；不能从低母非恒零或 (1760.21) 的单位直接宣布 $D_1$ 非零。R1756 第二条粗盘标签的 $S_4$、$D_2$ 及全部 source/Weil 因子照旧保留。中心深盘、R1740 的 $b=0$ 分支和 O6 总目标亦不因本篇关闭。

## 8. 来源与核验范围

- R1071 §§5、11–12：原常数、完整 canonical logarithm 窗口、原 Moore/source 标架。
- R1062 的 forced $\omega^{-2}$ 分量、R1067 的原 $p$-only 标签、R1751 的同角色单位本位零：用于 §5 的真实有理 Gaussian CM 点。
- R1756 §§2–6：原第一进位、三个五次矩、$Q_5/\mathcal B$、真正二变量 Kronecker 热式。§2 明确补付旧文窗口之外的普通 $T^k$ 项，未使用 $E_k$。
- R1075 的实际 $G_w/\mathcal E_w$、Serre/Cartier 归一及固定权 $q$ 原理；本篇 §6 完整证明所用反向五次 theta 身份。
- global_route 给出原 CM 常数的新窗口及高低式、原 Kummer 零的消费、有限 $Q,U$ 标架与具体单位；o2_gaussian_resume 独核常数和 Kronecker系数，并给出反向 theta 的重数入口，双方分别核准 $16/(21\beta^8)$。

本篇没有数学执行；未调用新预印本的未支付推论。


## 主会话来源核对

root 已回读 R1071.(20) 的原常数及§4.2对所有高层i=0回返的排除，逐项核新pk+k窗口中只增普通B_k、不调用分母为p的E_k。原Q₅高低换元、Kronecker三阶因子−60、微分齐次Frob均核回同一Gaussian模型；反向theta的完整Frob差、有限Q/U及Wilson的240因子准确给16/(21β⁸)。证明不依赖有限探针，也不将所余5/7重数称为已排。
