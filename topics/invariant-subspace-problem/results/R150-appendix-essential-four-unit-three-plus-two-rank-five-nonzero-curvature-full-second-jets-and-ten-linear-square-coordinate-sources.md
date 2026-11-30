# R150附录：原全单位rank H5的3+2在p可逆图上的完整二阶P/N与十个线性V来源

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return。  
日期：2026-11-30（UTC）。

## 1. 结论和准确条件

本附录只作纯代数推导，没有数学程序执行。当前一般3+2已付原 \(u,A,c,\kappa,\eta\) 单位；本文另外明确限制在
\[
\boxed{p\ \text{可逆的开图}.}
\tag{1}
\]
本稿按这一开图完整证明。随后已刊的[整个曲率零面普通排除](R150-appendix-essential-four-unit-three-plus-two-rank-five-entire-curvature-zero-C43-all-fields-original-ordinary-exclusion.md)（3991）由全C43原返回与K平方有限提升支付了一般3+2中的p，因此此处的开图恢复现可用于该同一一般原商；本稿以下代数推导和条件范围不变。

在式(1)上，原十五个P/N/mean来源有保持全部误差的恢复：

- 剩余自由参数可取 \(x,A,D,F,t\)，分母只用 \(A,c,p\) 及有理常数；
- 五个已恢复原来源为零；
- 第六个原奇来源成为 \(2\Delta t/(pA)\)，其中 \(\Delta\) 未付款；
- 其余九个原来源均是 \(A_i(x,A,D,F)+B_i(x,A,D,F)t^2\)；
- 对这十五来源生成的剩余理想，取 \(V=t^2\) 后，其与基环的交恰为这九行及第十行 \(\Delta V\) 的理想。

最后一条保 \(t=0,\Delta=0,V=0\) 的所有厚度。没有反演 \(t,\Delta\) 或任何新单头。

本模型是原物理数据的必要恢复。本文的交理想等式专指这十五个原来源的生成理想，不声称任意参数值都来自固定K曲线，也不省略其余原物理约束。普通1若在这个来源理想中真正得到，当然足以返回原图；本文并没有取得该普通1。

## 2. 已刊恢复及原十五值的定义

引用：

- [原3+2模型、u0整面排除](R150-appendix-essential-four-unit-three-plus-two-rank-five-original-model-and-base-pairing-zero-exclusion.md)；
- [七参数原恢复与三条奇jet身份](R150-appendix-essential-four-unit-three-plus-two-rank-five-seven-parameter-original-recovery-and-three-odd-jet-linear-identities.md)；
- [整中央半值面排除与六参数恢复](R150-appendix-essential-four-unit-three-plus-two-rank-five-entire-central-half-original-exclusion-and-six-parameter-recovery.md)；
- [整方差零面原N二阶排除](R150-appendix-essential-four-unit-three-plus-two-rank-five-entire-variance-zero-original-N-second-ordinary-exclusion.md)。

原规范化代数是
\[
\mathcal A=\mathscr R[\epsilon]/(\epsilon^3)
\times\mathscr R[\delta]/(\delta^2),\qquad
\tau(Z_0+Z_1\epsilon+Z_2\epsilon^2;\,Y_0+Y_1\delta)
=aZ_0+Z_2+bY_0+Y_1,\quad a+b=1.
\tag{2}
\]
实际五行完整为
\[
\begin{aligned}
T_0&=(p\epsilon^2;\,1+v\delta),\\
T_1&=(-2p\epsilon+q\epsilon^2;\,w+r\delta),\\
T_2&=(p+q\epsilon+s\epsilon^2;\,h+j\delta),\\
T_B&=(1+w\epsilon+h\epsilon^2;\,0),\\
T_{B,1}&=(v+r\epsilon+j\epsilon^2;\,k\delta).
\end{aligned}
\tag{3}
\]
原算子
\[
\mathsf DZ=T_0(aZ_0+Z_2)+T_2Z_0+T_1Z_1
+T_B(bY_0+Y_1)+T_{B,1}Y_0,
\tag{4}
\]
及
\[
d=\mathsf D1=(x+\ell\epsilon+M\epsilon^2;\,D+e\delta),\qquad
2F=ax+M+bD+e
\tag{5}
\]
均保持真实乘法。

实际源定义为
\[
\begin{aligned}
P(Z)&=\tfrac12\tau Z^3-\tfrac32\tau Z\,\tau Z^2+(\tau Z)^3,\\
N(Z)&=\tfrac12\tau[(d-F)Z^2]-\tau Z\,\tau(dZ)
+F(\tau Z)^2+\tfrac14\tau(Z\mathsf DZ),\\
E&=aT_0^2+2T_0T_2+T_1^2+bT_B^2+2T_BT_{B,1}
-2\mathsf Dd-2d^2+4Fd .
\end{aligned}
\tag{6}
\]
A块沿 \(T_0+zT_1+z^2T_2\) 取前三P/N系数；B块沿 \(T_B+zT_{B,1}\) 取前两系数。十五标签固定为
\[
P_0,P_1,P_2,P_B,P_{B,1},
N_0,N_1,N_2,N_B,N_{B,1},
E_0,E_1,E_2,E_B,E_{B,1}.
\tag{7}
\]
本文始终使用真实
\[
N_2=B_N(T_0,T_2)+N(T_1),
\tag{8}
\]
其中 \(B_N(Z,W)=N(Z+W)-N(Z)-N(W)\)。

## 3. 保原误差的偶坐标和两个奇变量

设
\[
c=2x-1,\quad A=x^2-\frac b2-v,\quad
C=\frac{b+2v}{2}-x(b+v)=xp-A,\qquad f=2P_0.
\]
最后等号只用 \(p=x-b-v\)，不增加假设。

已刊P0恢复是
\[
\begin{aligned}
p_*&=xc^2-2(3x-2)A,\\
v_*&=2x^2c-2(3x-1)A,\\
b_*&=2x^2(3-4x)+6cA,
\end{aligned}
\qquad
p-p_*=v-v_*=f,\quad b-b_*=-2f.
\tag{9}
\]
在其准确商中以下省略星号，并置 \(a=1-b\)。由E0/N0恢复
\[
\begin{aligned}
e_*&=2xF-xp-(b+v)D-A,\\
k_*&=-4A(F-p)-4CD+2ce_*,
\end{aligned}
\tag{10}
\]
且完整误差为
\[
e-e_*=-E_0/2,\qquad k-k_*=4N_0-cE_0.
\tag{11}
\]
随后
\[
h=D-a,\quad j=e-av-k,\quad
M=2F-ax-bD-e,\quad s=M-ap-bh-j.
\tag{12}
\]

定义两个原奇量
\[
U=\ell-xw,\qquad S=r-vw,\qquad q=pw+U-S.
\tag{13}
\]
原P1完整身份为
\[
\frac23P_1=2AU-cS+fw.
\tag{14}
\]
由于c已付，在准确P0/P1商中可写
\[
U=ct,\qquad S=2At.
\tag{15}
\]
取商前的差为
\[
S-\frac{2AU}{c}=\frac{fw-\frac23P_1}{c}.
\tag{16}
\]
这里没有除U或t。

## 4. 完整原P2及其奇二次误差

置
\[
W=j-vh.
\tag{17}
\]
先不删 \(f,P_1\)。直接从原三次式(6)展开二jet，得到
\[
\boxed{
\begin{aligned}
P_2-2wP_1-\frac32f(h-w^2)
={}&3As+3\left(A-\frac c2\right)W
+3pA(a-h)-9xp^2\\
&+3xU^2-3US .
\end{aligned}}
\tag{18}
\]

为明确保原来源，未使用P1时的奇二次部分严格为
\[
\frac32f w^2+6AUw-3cSw-3US+3xU^2.
\tag{19}
\]
原偶部分中的h系数使用
\[
A(b+v)+C-\frac{cv}{2}=\frac f2-Ap.
\]
再用(14)消去 \(6AUw-3cSw\)，正好得到(18)，没有漏掉P1误差。

在准确恢复商(15)中，令 \(V=t^2\)，式(18)成为
\[
\boxed{
P_2=P_{2,0}+3c(v-p)V,
}
\tag{20}
\]
\[
P_{2,0}=3As+3\left(A-\frac c2\right)W
+3pA(a-h)-9xp^2.
\]
此处用 \(xc-2A=v-p\)，它由变量定义成立。
\(v-p\) 未付款，不能以P2关于V的这个单头删除其零面。

## 5. 完整原N2：保留N(T1)的全部五trace

定义
\[
K=(1-x)D-F+A.
\tag{21}
\]
以下恒等式在(9)–(12)的准确恢复商中成立，尚未使用N1/E1，也不要求p=0：
\[
\boxed{
\begin{aligned}
N_2={}&(K+p)W+
p\bigl[(x^2-A)h-xM\bigr]
+3p^2(x-F)-\frac32p^3\\
&+Apw^2+(F-2x+2p)U^2
+(1+2x-D)US-S^2\\
&+w\bigl[(3xp-A)U+(A+K-p)S\bigr].
\end{aligned}}
\tag{22}
\]

完整来源可由下列真实trace逐项核对：
\[
\begin{aligned}
\tau[(d-F)T_0T_2]
&=p^2(x-F)+(D-F)[(b+v)h+j]+eh,\\
\tau(dT_2)
&=xM+(D-x)(bh+j)+Mp+eh+\ell q,\\
\tau(dT_0)&=xp+(b+v)D+e,\\
\tau(T_0\mathsf DT_2)
&=(ap+s)(b+2v)+p^3
+2p[(b+v)h+j]+kh\\
&\quad+q[(b+v)w+r].
\end{aligned}
\tag{23}
\]
原第一jet自身的二次值是
\[
\begin{aligned}
N(T_1)={}&2p^2(x-F-p)
+\left(\frac{D-F}{2}-p\right)(bw^2+2wr)
+\left(\frac e2+\frac k4\right)w^2\\
&+(D-x)\ell q+(F-D+2p)\ell^2
-e\ell w+\frac q2[(b+v)w+r].
\end{aligned}
\tag{24}
\]
将(23)放入
\[
B_N(T_0,T_2)=
\tau[(d-F)T_0T_2]-x\tau(dT_2)-M\tau(dT_0)
+2FxM+\tfrac12\tau(T_0\mathsf DT_2),
\]
再加(24)，得到(22)。

具体地，奇变量的总余项在代入(13)后为
\[
Apw^2+(F-2x+2p)U^2+(1+2x-D)US-S^2
+(3xp-A)Uw+(A+K-p)Sw .
\]
偶部分则是(22)第一行。这个分解没有从平方、对称性或N1推断N2；它由原二次式完整展开得到。

取商前，(22)的差由(9)(11)及各原多项式有限差商回到 \(P_0,E_0,N_0\)，没有新分母。

## 6. p可逆时只解N1，E1保持为真实奇来源

在准确(9)–(16)商中，已刊奇身份为
\[
N_1=2pxU+\left(K-\frac p2\right)S+2pAw,
\tag{25}
\]
\[
\frac{E_1}{2}=(2p-3x+2F)U+(1+x-D)S+(2px-A)w.
\tag{26}
\]
未取E0/N0商前，(25)左边准确是
\(N_1-UE_0/2-2wN_0\)；(26)左边准确是
\((E_1-wE_0)/2\)。

设
\[
\begin{aligned}
H&=pxc+A\left(K-\frac p2\right),\\
L&=c(2p-3x+2F)+2A(1+x-D),\\
\Delta&=pAL-(2px-A)H.
\end{aligned}
\tag{27}
\]
式(15)给
\[
N_1=2(Ht+pAw),\qquad
E_1=2[Lt+(2px-A)w].
\tag{28}
\]
本图pA已付，所以只解N1：
\[
w_*=\chi t,\qquad
\chi=-\frac{H}{pA},\qquad
w-w_*=\frac{N_1}{2pA}.
\tag{29}
\]
不解E1，不除 \(\Delta\)。两原奇式具有完整普通组合
\[
\boxed{pAE_1-(2px-A)N_1=2\Delta t.}
\tag{30}
\]
于是准确N1商中
\[
E_1=\frac{2\Delta t}{pA}.
\tag{31}
\]
\(\Delta=0\) 与 \(t=0\) 两面以及它们的交和所有厚度都保留。

完整五参数恢复为(9)–(12)，以及
\[
\boxed{
w=\chi t,\quad
q=(p\chi+c-2A)t,\quad
r=(v\chi+2A)t,\quad
\ell=(x\chi+c)t.}
\tag{32}
\]
所有分母只用 \(A,c,p\) 与有理常数。x、D、F、H、L、Δ、χ及χ+2没有付款。

## 7. 九个真正的线性V余源

用(32)代入同一原五行(3)，先按(6)形成全部十五个真实值。五个已恢复零标签是
\[
[P_0,P_1,N_0,N_1,E_0].
\]
E1保式(31)。其余九源仍依固定顺序
\[
\mathcal R=
[P_2,P_B,P_{B,1},N_2,N_B,N_{B,1},E_2,E_B,E_{B,1}].
\tag{33}
\]

\(\epsilon\mapsto-\epsilon\) 与相应第一jet变号，使t反号而保持trace及原Gram乘法；式(33)各项为t偶。P/N对Gram总次数至多3，mean至多2，且所有奇条目对t一次，偶条目不含t。因此每个真实余源严格为
\[
\boxed{R_i=A_i(x,A,D,F)+B_i(x,A,D,F)V,\qquad V=t^2.}
\tag{34}
\]
这是由完整原定义指定的系数，不把九个来源自由化为任意线性行。

其中P2由(20)给出。完整N2的两个系数为
\[
\begin{aligned}
N_{2,0}={}&(K+p)W+
p[(x^2-A)h-xM]+3p^2(x-F)-\tfrac32p^3,\\
N_{2,1}={}&Ap\chi^2+c^2(F-2x+2p)
+2Ac(1+2x-D)-4A^2\\
&+\chi[c(3xp-A)+2A(A+K-p)].
\end{aligned}
\tag{35}
\]
这正是全N2(22)，不删原 \(N(T_1)\)。

另几个直接可用的真实系数为
\[
\begin{aligned}
P_B={}&D^3-3D^2+\tfrac32(a+1)D-a
+\tfrac32(1-D)\chi^2V,\\
\frac{P_{B,1}}3={}&
\left(D^2-D+\frac a2\right)(e-v)
-\left(D-\frac12\right)j\\
&+\left[-\frac{\chi^2}{2}(e-v)
+(1-D)\chi(v\chi+2A)\right]V,\\
E_B={}&2\left[D(2F-x)-M-\left(D^2-D+\frac a2\right)\right]
-c\chi(\chi+2)V.
\end{aligned}
\tag{36}
\]
这里 \(P_{B,1}\) 是原B第一jet，故其比例3明确保留。

原E2的奇二次部分在(13)下严格为
\[
-2(A+xp)w^2-2(3x+p)Uw+2(1+x)Sw-4U^2+2US.
\tag{37}
\]
故其V系数为
\[
-2(A+xp)\chi^2-2c(3x+p)\chi
+4A(1+x)\chi-4c^2+4Ac.
\tag{38}
\]
其常数项、以及 \(N_B,N_{B,1},E_{B,1}\) 的两个系数，均仍由(3)–(6)完整定义；不需要任一系数非零来定义模型。

## 8. 基1,t的完整交理想及双向普通乘子

令
\[
B=\mathbb Q[x,A,D,F,(Acp)^{-1}][V],
\]
其中c、p按(9)定义；允许再取任意保持本次定义的基环商。置
\[
\widetilde B=B[t]/(t^2-V).
\]
这是对任意基环都以 \(1,t\) 为自由基的首一扩张，不要求基环约化或域。

在 \(\widetilde B\) 中，准确十五来源的剩余理想是
\[
\mathfrak I=(R_1,\ldots,R_9,\Delta t),
\tag{39}
\]
因为(31)只差已付单位。定义基环十行理想
\[
\mathfrak J=(R_1,\ldots,R_9,\Delta V)\subset B.
\]
则有严格等式
\[
\boxed{\mathfrak I\cap B=\mathfrak J.}
\tag{40}
\]

**证明。** 每个 \(\widetilde B\) 乘子唯一写为 \(a+tb\)。若一个基环元素G满足
\[
G=\sum_i(a_i+tb_i)R_i+(a+tb)\Delta t,
\]
展开为基 \(1,t\) 的两个系数：
\[
G=\sum_i a_iR_i+b\Delta V
+t\left[\sum_i b_iR_i+a\Delta\right].
\]
唯一性迫方括号为零，常数项便给 \(G\in\mathfrak J\)。反向，\(R_i\in\mathfrak I\) 且 \(\Delta V=t(\Delta t)\in\mathfrak I\)，故成立。这个证明保所有幂零系数，没有点集步骤。

特别，若未来真正取得基环普通1
\[
1=\sum_i u_i R_i+v_0\Delta V,
\tag{41}
\]
则不选t根，直接把第十行恢复为原奇来源：
\[
\boxed{
\Delta V=
\frac t2\,[pAE_1-(2px-A)N_1].
}
\tag{42}
\]
式(41)因而给全部原来源的普通乘子；反向，任何这十五来源的普通1都可按上述基系数运输为(41)。没有把两头 \((\Delta,t)\) 中任意一头先支付为单位。

十行都是关于V一次，故它们的全部二行普通组合可以使用。本文没有执行这些组合或求任何gcd，也未指定新FIRST。

## 9. N1回填与全部三角恢复的普通误差

式(34)是对w准确代入 \(w_*\) 后的值。对任何原余源，在此前P0/E0/N0/P1恢复后写
\[
R(w)=\sum_{j=0}^{d}r_jw^j.
\]
完整差商是
\[
R(w)-R(w_*)=(w-w_*)\sum_{j=1}^{d}r_j
\sum_{k=0}^{j-1}w^{j-1-k}w_*^k.
\tag{43}
\]
由(29)，这个差是N1的普通倍数，只除已付 \(2pA\)。其它恢复的误差逐项来自(9)(11)(16)及同样有限差商。不存在通过极限、根选择或泛域稠密性回原的步骤。

式(42)在P0/E0/N0/P1准确恢复商中是原N1/E1的完整组合；加上上述已给误差，即回到原十五来源。各物理尺度κ/η/u已付，\(\rho^2=\kappa\) 的自由二次扩张仍保 \(1,\rho\) 两个系数；普通1下降取常数系数。

## 10. 本文付出的内容与尚未完成的目标

本文新付了：

1. 完整一般P2身份(18)，含原P0/P1误差；
2. 完整一般N2身份(22)及其五trace来源，明确保N(T1)；
3. 只除已付pA的N1恢复与未付款奇来源 \(\Delta t\)；
4. 全九真实线性V行及第十行 \(\Delta V\)；
5. 自由基 \(1,t\) 下双向普通交理想等式和回原乘子。

没有得到十行理想的普通1，没有排除 \(\Delta=0,t=0\) 或一般p可逆图。整个p0另由3991的全C43普通证书及K平方提升闭合；本稿不以较早的必要覆盖代替该完整证明。此十行来源可在原条件内继续纯推；任何后续计算必须另有完整事前输入，而非把本文当作存在或排除结论。
