# R1303　原 Dixon 谱 Padé 靶的完整反序、Fermat 三次式与常 Wronskian

日期为 2026-11-29。**已证明。** 取 $p=6N+5>37,\ \ell=2N+1$。用原 Dixon 笔记 (J.19–28) 与 R1301 的 $D_0,T=D_0^3,\lambda,q_n,r_n$，其中 $r_n$ 是实际右侧反序的谱多项式，不是 $q_n$ 的导数。本文在原 Fermat 椭圆的一个明确三次商上，计算同一短谱之比的整个模 $\lambda^\ell$ 靶，包括它与负反射的微分关系。

## 1. 原短谱的全双端关系与真实反序矩

在零纤维的 $C^2,C^5,\ldots,C^{p-3}$ 块，原第 $2N+1$ 个边界多项式是 $q_\ell=\lambda^\ell$，见 (J.21)。将 (J.20) 从 $2N$ 反排，$a=3(2N-j)+2=-(3j+3)$，前后项互换后正是 (J.22) 的 $r$ 递推。右端越界项 $q_\ell$ 在模 $\lambda^\ell$ 消去。$r_0=1$，而反序首槽是 $q_{2N}$；内步求解的系数单位，因此
$$
 q_{2N-j}\equiv q_{2N}r_j\pmod{\lambda^\ell}\quad(0\le j\le N),
 \qquad q_N\equiv q_{2N}r_N\pmod{\lambda^\ell}. \tag{1303.1}
$$

记 $\sigma(t)$ 为原 $\theta(w)=wF(w^3)$ 的形式逆，$F(x)={}_2F_1(1/3,2/3;4/3;x)$，$B(x)=(1-x)^{-2/3}$。于是 $\sigma'=(1-\sigma^3)^{2/3},\,\sigma'(0)=1$。令 $b_j=(\partial_t^{3j+3}\sigma(t)^3)|_{t=0}$。准确有
$$
 q_{2N}(\lambda)=\sum_{i=0}^{2N} b_{2N-i}\lambda^i. \tag{1303.2}
$$
由 (J.23) 左边第 $i$ 谱系数是 $(-1)^i/(3i+1)!$ 乘 $[x^{2N-i}]BF^{3i+1}$。令 $x=w^3,t=wF(w^3)$，$dt/dw=B(w^3)$，对 $[w^{3(2N-i)}]$ 的留数换元后读
$[t^{3(2N-i)}](t/\sigma(t))^{6N+2}$。因 $6N+2=p-3$，在所需阶内幂可换为 $(\sigma(t)/t)^3$，取到的系数是 $b_{2N-i}/(p-2-3i)!$。Wilson 给 $(3i+1)!(p-2-3i)!=(-1)^i$。定义 $\theta$ 时 $F$ 的低阶分母均可逆，形式逆的线性项为一，且所读最大导数 $p-2<p$；此处未通过首个 $p$ 阶乘。

## 2. 同一椭圆商的有限谱核

在 $A^3+C^3=1$ 上 $D=D_0,\ DA=C^2,\ DC=-A^2$。取
$$
 x=AC,\quad y=C^3,\quad x^3=y(1-y),\qquad Dx=2y-1,\quad Dy=-3x^2.
$$
几何上 $(A,C)\mapsto(\zeta A,\zeta^2 C)$（$\zeta^3=1$）固定这两个函数，添加 $C$ 恢复原函数域，故是可分三次商。商 $E'$ 的光滑射影立方模型有唯一无穷点 $O$，$x,y$ 极阶为二、三。令 $P=(0,0)$、$-P=(0,1)$；负号是此模型的反演 $(x,y)\mapsto(x,1-y)$，使 $D$ 变号。商上 $D^p=0$ 由原 $D_0^p=0$ 限制。它对应无零点的全纯不变微分。取 $O$ 处参数 $u$ 使 $Du(O)=1$，由 $Dx=2y-1,\ x^3=y(1-y)$ 得 $x\sim-u^{-2},\ y\sim u^{-3}$。

令 $a=D^{p-1}x$。$D^j x$ 对 $0\le j\le p-2$ 在 $O$ 的极阶恰为 $j+2$，因最高系数是 $-(-1)^j(j+1)!$。因此 $D^{p-2}x\sim-u^{-p}$。$D L(pO)\subset L(pO)$，因 $p$ 阶极的最高项求导消去；$D$ 杀掉的商函数恰为几何函数域的 $p$ 次幂（可用任一 separating 参数），而 $L(O)$ 只有常数。故 $D^{p-2}x$ 不在核，$a$ 非零，又因 $D^p x=0$ 得 $a\in\mathbf F_p^\times$。

在 $\overline{\mathbf F}_p[z]/(z^p)$ 置
$$
 k_z=\sum_{j=0}^{p-1} z^j D^{p-1-j}x\ \in L(pO)[z]/(z^p),\qquad
 A_*(\lambda)=-2q_{2N}(-\lambda)-\lambda^\ell. \tag{1303.3}
$$
$Dk_z=zk_z$ 的两个端项是 $D^p x=0$ 与 $z^p x=0$。负反演给 $k_z(-P)=k_{-z}(P)$，因 $p-1$ 为偶。在 $P$ 由 $C=0,A=1$ 的 Fermat 原像，用 (J.23) 的 $t=\theta(C)$，$D=-\partial_t$；$Dx=2y-1$。因此 $(D^j x)(P)$ 只在 $j=1\bmod3$ 非零或可能非零。若 $0\le i\le2N$，
$$
 (D^{p-1-3i}x)(P)
 =2(-1)^{2N+1-i}b_{2N-i}.
$$
还有 $Dx(P)=-1$ 在 $j=3\ell$ 的 $z$ 槽。结合 (1303.2)，准确为
$$
                 k_z(P)=A_*(z^3),\qquad A_*(0)=a. \tag{1303.4}
$$

## 3. 三次水平乘积及两点 Wronskian

取本原三次根 $\zeta$。$k_z k_{\zeta z} k_{\zeta^2 z}$ 被 $D$ 杀掉，每个 $z$ 系数都属 $L(3pO)$；由于 $D$ 的核为函数域的 $p$ 次幂，每个系数在 $L(3O)^p=\langle1,x^p,y^p\rangle$。这里按独立的 $z^j$ 槽取核，不声称环内的 $z$ 本身是 $p$ 次幂。$k_z$ 的 $u^{-p}$ 项只有 $-z$，所以三者乘积的 $y^p$ 系数恰为 $-z^3$。在 $-P,P$ 作差消去 $1,x^p$。因 (1303.4) 只含三次幂，得
$$
 \boxed{\quad A_*(\lambda)^3-A_*(-\lambda)^3=\lambda
                       \pmod{\lambda^{\ell+1}}.\quad} \tag{1303.5}
$$
确实 $3\ell=p-2$，末 $\lambda^\ell$ 仍保留。特别 $q_{2N}'(0)=1/(48 q_{2N}(0)^2)$ 非零；这是整谱靶的导数。

另取 $M_z=k_z k_{-z}$。同理它的系数在 $L(2O)^p=\langle1,x^p\rangle$。最高 $u^{-2p}$ 项是 $-z^2$，$x^p\sim-u^{-2p}$，故 $M_z=B_*(z)+z^2 x^p$。$z$ 导数在 $\overline{\mathbf F}_p[z]/(z^p)$ 良定义，$D\partial_z k_z=k_z+z\partial_z k_z$。于是
$$
 J_z=a(\partial_z k_z)k_{-z}-(D^{p-2}x)M_z
$$
被 $D$ 杀掉，系数在 $L(3O)^p$。第一项极阶至多 $2p$，第二项仅 $-(D^{p-2}x)z^2x^p$ 贡献 $u^{-3p}$，恰为 $-z^2$。在 $\pm P$ 均有 $D^{p-2}x=0$，因为 $p-2=0\bmod3$。将 $J_z(-P)-J_z(P)=-z^2$ 用 (1303.4) 写开，消去 $z^2$ 后得
$$
 \boxed{\quad 3a\{A_*'(\lambda)A_*(-\lambda)
                    +A_*(\lambda)A_*'(-\lambda)\}=1
                \pmod{\lambda^\ell}.\quad} \tag{1303.6}
$$
这里 $A_*'(-\lambda)$ 是先求导后代入。原差在 $z^p$ 截断，消 $z^2$ 后只在 $z^{p-2}$ 截断，所以不提升 (1303.6) 到 $\lambda^{\ell+1}$。

## 4. 全部真实靶系数是原 reciprocal Dixon 的连续低系数

设 $F_+=A_*(\lambda),F_-=A_*(-\lambda)$，两者常项 $a$。微分 (1303.5)，并用 (1303.6) 的 $F_+'F_--F_+ F_-'=1/(3a)$，消去一个导数，得
$$
 3\lambda F_+'=F_+-F_-^2/a,\qquad
 3\lambda F_-'=F_--F_+^2/a\pmod{\lambda^\ell}. \tag{1303.7}
$$
例如 $F_+(F_+^2F_+'-F_-^2F_-')=(F_+^3-F_-^3)F_+'+F_-^2(F_+'F_--F_+F_-')$。常项处由 (1303.5) 得 $[\lambda]F_+=1/(6a^2)$。

以 $a^3t^3=\lambda$ 代入，(J.28) 的同一 $B_-(t)=(\sigma(t)/t)^{-1/2}$ 给出
$$
 \boxed{\quad -2q_{2N}(-a^3t^3)=a\,B_-(t)^2
                          \pmod{t^{3\ell}} .\quad} \tag{1303.8}
$$
以下证明包含偶次谱槽。特征零设 $b=(1-\sigma^3)^{1/3}$，则 $\sigma'=b^2,\ b'=-\sigma^2$；直接微分并比较初值，有 $\sigma(-t)=-\sigma(t)/b(t)$。令 $\mathcal F(\lambda)=at/\sigma(t),\ \mathcal G(\lambda)=\mathcal F(-\lambda)$，则 $\mathcal G/\mathcal F=b(t)$，且 $\mathcal F^3-\mathcal G^3=a^3t^3=\lambda$。由 $\sigma'=b^2$ 又有 $3\lambda\mathcal F'=\mathcal F-\mathcal G^2/a$。成对 Laurent 坐标 $(\mathcal F/z,-\mathcal G/z)$（$z=at$）因此在同一 Fermat 立方上，其倒数使小参数回到原 $\sigma$。$\sigma=t-t^4/6+\cdots$，故 $\mathcal F$ 与 $F_+$ 常项、一次项均相同。写 $F_+/a=\sum h_j\lambda^j$，(1303.7) 对 $2\le j\le\ell-1$ 给
$$
 (3j-1+2(-1)^j)h_j=-(-1)^j\sum_{i=1}^{j-1}h_i h_{j-i}.
$$
偶 $j$ 时因子为 $3j+1$，奇 $j$ 时为 $3j-3$，在本段全为单位。这逐系数给 $\mathcal F=F_+\bmod\lambda^\ell$；所用 $\sigma$ 低系数由 (J.23) 的安全反演亦均 $p$ 整。$q_{2N}$ 的次数为 $\ell-1$，故 (1303.8) 支付它的每一个系数。在 (1303.3) 额外出现的 $-\lambda^\ell$ 只按 (1303.4–5) 保留，不据 (1303.8) 把它认作特征零 reciprocal 的下一项。

于是 (1303.1) 还给原两短谱在同一个 reciprocal Dixon 上的实际比值接触
$$
 B_+(t)\,q_N(-a^3t^3)+\tfrac a2 B_-(t)\,r_N(-a^3t^3)
                   =0\pmod{t^{3\ell}},\qquad B_+(t)=B_-(t)^{-1}. \tag{1303.9}
$$
此式未除 $r_N(0)$。若约去 $\lambda=0$ 的实际公因子，则接触阶也须作相应扣除。两谱任何公共根都只能为零：完整 $2N+1$ 阶物理三对角的行列式为 $\lambda^\ell$；在其中央行展开，左右 $N$ 阶主块行列式均为零的点使整行列式为零（中央对角项含二者，另两项分别含一者）。结合 (1303.1) 及 $q_{2N}(0)\ne0$，它们在零的消失阶相同。

## 5. 实际待排的两个移位子式

写 $H_n^d(b)=\det(b_{i+j+d})_{0\le i,j<n}$，$R_n$ 是 $r_n$ 除首系数的首一式。原右侧在 $A=0$ 的局部参数由 $DA=C^2$ 给出 $A=\sigma(t)$。设 $\bar T$ 是 $T$ 在 $A^3,A^6,\ldots$ 模常数的原 (J.22) 作用，$b_j=6[A^3]\bar T^j A^3$，因为在 $T^{j+1}A^3$ 的常数只能由前一步 $A^3$ 的下系数 $6$ 提供。故泛函 $\Lambda(\lambda^j)=b_j$ 满足 $\Lambda(\lambda^i r_j)=0$ 于 $i<j$，而 $i=j$ 时是 $6$ 乘从 $A^{3j+3}$ 连续向下到 $A^3$ 的全部内边系数。范围 $j\le N+1$ 内的边与 $r_j$ 首系数均为单位。故至所需范围 $R_j$ 是其首一正交多项式，$H_N^0(b),H_{N+1}^0(b)$ 为单位。若出现超出 (1303.2) 安全反演的 $b_{2N+1}$，这里直接用整微分 $T^{2N+2}$ 定义和约化，无阶乘分母。

有
$$
 R_N(0)=(-1)^N H_N^1(b)/H_N^0(b),\qquad
 H_N^2(b)/H_N^0(b)=R_N(0)R_{N+1}'(0)-R_N'(0)R_{N+1}(0).
$$
第一式来自正交多项式的矩行列式，亦可将最后评价行 $(1,0,\ldots,0)$ 展开。第二式可在 $N+2$ 列、首 $N$ 行依次为 $(b_i,\ldots,b_{i+N+1})$，末两行为单项在 $0$ 的评价与一阶导数的矩阵中证明。按末两行展开仅余 $H_N^2(b)$，符号为正；列从单项式换为首一 $R_j$ 后，前 $N$ 行的最后两列正交为零，左上行列式为 $H_N^0(b)$，末两列正是显示的 Wronskian。$R_N(0)=0$ 时 $R_{N+1}(0)\ne0$，由原相邻递推向左传播至 $r_0=1$ 得证。

令 $a_h=(D^{3h+1}x)(P)$（$a_0=-1,\ a_\ell=a$）。由 §2 有 $b_i=(-1)^{i+1}a_{i+1}/2$，故 $H_N^d(b)=2^{-N}(-1)^{N(d+1)}H_N^{d+1}(a_\bullet)$。结合 (J.26–27) 或 (1303.1–2) 与 R1301.2，在 $\mathbf F_p$ 的真实门为
$$
 e=0\ \Longleftrightarrow\ H_N^2(a_\bullet)=0,\qquad
 e=0\ \Longrightarrow\ 
 \big(K_4=0\ \Longleftrightarrow\ H_N^3(a_\bullet)=0\big). \tag{1303.10}
$$
第二矩阵最高指标 $2N+1=\ell$，恰是已算非零的 $a$；单个最高槽和 (1303.5–9) 的整靶约束均未直接证明这个指定子式非零。全文为纸面证明。
