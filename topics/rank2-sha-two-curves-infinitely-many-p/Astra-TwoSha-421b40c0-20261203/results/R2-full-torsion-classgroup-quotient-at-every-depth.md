# R2：两条原曲线在共同挠点域的所有整层不歧商

**状态：已证明的中间结论。** 令 $E_d:y^2=x^3-d^2x$，$\mathcal D=\{1,137,219,30003\}$，$J=\{137,219\}$，其中 $30003=137\cdot219$。用母题已证两条目标曲线有理秩均为二。置 $S_0=\{2,3,73,137\}$。排除 $2,3,5,73,137$ 及对 $v\in S_0,d\in\mathcal D$ 的有限群 $E_d(\mathbf Q_v)/E_{d,1}(\mathbf Q_v)$ 的阶的所有素因子，其中 $E_{d,1}$ 为极小模型的形式约化核。此后 $p$ 可取其余任一素数，$n\ge1$ 任意。

写 $V_{d,n}=E_d[p^n]$，$K_{d,n}=\mathbf Q(V_{d,n})$，$L_n=K_{137,n}K_{219,n}$，$M_n=K_{1,n}(\sqrt{137},\sqrt{219})$。以各地真实 Kummer 像定义 $S_{d,n}=\operatorname{Sel}_{p^n}(E_d/\mathbf Q)$，置
$$
 U_{d,n}=\ker(S_{d,n}\longrightarrow E_d(\mathbf Q_p)/p^n).
$$
若 $U_{d,n}\cong\bigoplus_j\mathbf Z/p^{e_{dj}}$ 为不变因子分解，略去阶一项，则普通理想类群 $\mathrm{Cl}(L_n)$ 存在 $\operatorname{Gal}(L_n/\mathbf Q)$-等变商
$$
 \bigoplus_{d\in J}\ \bigoplus_j E_d[p^{e_{dj}}].
 \tag{1}
$$
相应不歧阿贝尔扩张中，所有 $p$ 与 $S_0$ 上的素位全分裂。特别
$$
 v_p h(L_n)\ \ge\ 4n+
 2\sum_{d\in J}\log_p|\Sha(E_d/\mathbf Q)[p^n]|.
 \tag{2}
$$
此外，对四个 $d$ 均有自然同构
$$
 U_{d,n}\ \simeq\
 \operatorname{Hom}_{\operatorname{Gal}(M_n/\mathbf Q)}
       (\mathrm{Cl}(M_n),E_d[p^n]).
 \tag{3}
$$
此处 (3) 用整个普通理想类群。两个对照 $d=1,30003$ 的右端对所有充分大 $p$、所有 $n$ 同时为零；这个最后的余有限断言另排除它们的有限有理挠和有限整 $\Sha$ 的素支集。

## 共同域与两个原表示

缩放 $(x,y)\mapsto(d x,d\sqrt d\,y)$ 给出从 $E_1$ 到 $E_d$ 的同构，故四挠点域的全 $x$ 坐标子域同为 $X_n$。固定每个 $x$ 的矩阵在一组基向量及其和上各作一个符号，$p$ 奇迫为共同 $\pm I$。两符号确实出现：由 Dirichlet 取好 $q\equiv3\bmod4$、$q\equiv1\bmod p^n$。配对 $x$ 与 $-x$ 的 Legendre 符号得四曲线 $a_q=0$，故 $\mathrm{Fr}_q^2=-qI=-I$。因而每个 $[K_{d,n}:X_n]=2$。

$K_{1,n}$ 在 $3,73,137$ 不歧，$\mathbf Q(\sqrt{137},\sqrt{219})$ 的每个非平凡二次子域至少在其中一处歧，故两域相交 $\mathbf Q$。于是 $\operatorname{Gal}(M_n/X_n)=C_2^3$。记 $\tau$ 为 $E_1$ 的挠点符号，$a,b$ 为两平方根符号。四曲线上的标量符号依次为 $\tau,\tau a,\tau b,\tau ab$。$L_n/X_n$ 的角色群为 $\{1,\tau a,\tau b,ab\}$，所以
$$
 K_{137,n}\cap K_{219,n}=X_n,\qquad
 L_n=K_{137,n}(\sqrt{30003})=K_{219,n}(\sqrt{30003}).
$$
其中第三二次子域是 $X_n(\sqrt{30003})$，不是 $K_{30003,n}$。$L_n$ 不含 $K_{1,n}$ 或 $K_{30003,n}$。在 $L_n/\mathbf Q$ 中，$137$ 和 $73$ 的惯性分别含 $s=(-I,+I)$ 和 $t=(+I,-I)$，因为 $E_1$ 在两处好、恰一固定二次扭分歧。它们在联合伽罗瓦群中均为中心元。

对每个 $d$，CM 自同态 $[i]$ 在 $\overline{\mathbf F}_p$ 上有不同特征值 $\pm i$（特征多项式 $X^2+1$，亦由 $\deg([m]+[i])=m^2+1$ 得到）。$5$ 在 $\mathbf Q(i)$ 分裂，故 $\mathrm{Fr}_5$ 与 $[i]$ 交换。直接计数 $\# E_1(\mathbf F_5)=8$，各扭的迹为 $\pm2$，$\mathrm{Fr}_5$ 特征多项式判别式 $-16\ne0\bmod p$，两特征线正是两 CM 线。复共轭把 $[i]$ 变成 $-[i]$，交换两线。因此 $V_{d,1}$ 在 $G_\mathbf Q$ 上绝对不可约，交换子 $\mathbf F_p$。两目标表示因 $137$ 的惯性作用不同而不等价。

## 原有限层的全阶商

在好 $p\ge7$，还原群含完整二挠且 Hasse 界给 $\#E_d(\mathbf F_p)<2p$，故其阶不被 $p$ 整除。形式对数给 $E_{d,1}(\mathbf Q_p)\simeq p\mathbf Z_p$，所以 $E_d(\mathbf Q_p)[p]=0$ 且 $E_d(\mathbf Q_p)/p^n$ 循环、阶 $p^n$。无有理 $p$ 挠；对 $d\in J$，秩二与通常 Kummer 正合列给
$$
 \log_p|S_{d,n}|=2n+\log_p|\Sha(E_d/\mathbf Q)[p^n]|,\qquad
 \log_p|U_{d,n}|\ge n+\log_p|\Sha(E_d/\mathbf Q)[p^n]|.
 \tag{4}
$$
未要求全局点的局部像满。

选定不变因子生成元 $x_{dj}$，阶 $p^{e_{dj}}$。省略 $d$ 写 $V_m$。$H^0(\mathbf Q,V_m)=0$，故 $H^1(\mathbf Q,V_e)\to H^1(\mathbf Q,V_n)$ 由系数嵌入诱导并为单射。乘 $p^e$ 在 $V_n$ 上分解为映到 $V_{n-e}$ 再嵌回 $V_n$，后箭头亦在 $H^1$ 上单。因此由系数正合列，任何被 $p^e$ 杀的类在 $H^1(\mathbf Q,V_e)$ 有唯一前像 $y$（$e=n$ 直接取原类）。相应 $y_{dj}$ 模 $p$ 经包含到原 $H^1(\mathbf Q,V_n)$ 正是 $p^{e_{dj}-1}x_{dj}$；这些不变因子的阶 $p$ 的元素线性无关。因此每个 $d$ 的 $y_{dj}\bmod p$ 独立。

令 $G=\operatorname{Gal}(L_n/\mathbf Q)$。对每个目标，中心元 $z$ 可取在其 $V_1$ 上作用 $-I$。比较余循环 $u(zg)$ 与 $u(gz)$ 可知 $2u(g)$ 是上边界，故 $H^1(G,V_1)=0$。于是各组剩余类限制到 $G_{L_n}$ 后仍独立。此群上系数作用平凡，所有 $y_{dj}$ 限制均为真同态；联合像是 (1) 的目标 $A$ 中的 $G$ 稳定子群 $B$。固定 $d$：若联合同态模 $p$ 在其 $V_{d,1}$ 的同型直和里像不满，余商有一个同构于 $V_{d,1}$ 的简单商。因全直和是半单模且交换子为 $\mathbf F_p$，复合映射给出一个非零标量线性组合消灭整个像，与独立性矛盾。联合像内部用中心元 $s$ 的 $(1\pm s)/2$ 拆开两目标，故 $B+pA=A$。有限迭代得 $B=A$，允许各因子阶不同。

好 $v\ne p$ 处，乘 $p^n$ 在好整数模型上有限 étale，各局部点均在不歧扩张中可除，故通常 Kummer 类不歧。固定 $v\in S_0$ 的 Kummer 群为零，因 $p$ 在其 pro-$v$ 形式群上可逆且还原的有限商阶已排除。$p$ 处由 $U$ 定义严格为零。上层各 $y_{dj}$ 包含至 $V_{d,n}$ 等于上提的 $x_{dj}$；系数已平凡且包含单，故在上述惯性或分解群上其同态确实为零。类域论给 (1) 和标记素位全分裂。其阶为 $\prod_{d\in J}|U_{d,n}|^2$，由 (4) 推出 (2)。若两个原 $p^\infty$ 群均无限，各自余有限型给 $|\Sha[p^n]|\ge p^n$，故对所有 $n$ 有 $p^{8n}\mid h(L_n)$，不用奇偶性。

## 精确 Hom，同一普通类群

令 $G=\operatorname{Gal}(M_n/\mathbf Q)$，$V=E_d[p^n]$。固定两平方根而在 $K_{1,n}$ 上作 $-I$ 的中心 involution 生成 $C$，在四个 $V$ 上都作 $-I$。因 $|C|=2$ 在系数上可逆且 $V^C=0$，$H^k(C,V)=0$ 对所有 $k$，由 Hochschild–Serre 得 $H^k(G,V)=0$ 对所有 $k$。于是 inflation–restriction 给
$$
 H^1(\mathbf Q,V)\simeq \operatorname{Hom}_{G}(G_{M_n},V).
$$
在 $v\notin S_0\cup\{p\}$，$M_n$ 不歧，两域的局部惯性相同，真 Kummer 像恰为不歧条件。包含已证；不歧群 $V/(\mathrm{Fr}_v-1)V$ 的阶等于 $|V^{\mathrm{Fr}_v=1}|=|E_d(\mathbf Q_v)[p^n]|=|E_d(\mathbf Q_v)/p^n|$，最后由形式群 pro-$v$ 及还原有限商。在每个固定 $v\in S_0$，由排除条件 $H^0(\mathbf Q_v,V)=0$，Weil 自对偶与局部 Tate 对偶给 $H^2=0$，$v\ne p$ 的局部 Euler 特征为一，故整个 $H^1(\mathbf Q_v,V)=0$。

在 $p$，写 $D_w$ 为 $M_n$ 的分解群。先有 $I=\mathbf Q(i)\subseteq X_n$：固定所有 $x$ 的矩阵为 $\pm I_2$，和 $[i]$ 交换，故不能把 $i$ 变成 $-i$。$M_n/I$ 阿贝尔，因为 $K_{1,n}/I$ 的作用在秩一 CM 模 $\mathbf Z_p[i]$ 的乘法群，两固定平方根扩张也阿贝尔。

若 $p$ 分裂，$D_w$ 位于上述阿贝尔群。整 CM 幂等 $\mathbf Z_p[i]=\mathbf Z_p\times\mathbf Z_p$ 将好模型的 $p$-可除群分成两个高度一因子。两因子的维数和为一，故恰一因子 étale，另一 connected。étale 惯性平凡、Frobenius 特征值模 $p$ 不为一，因为 $E_d(\mathbf F_p)[p]=0$。connected 惯性模 $p$ 是满圆分角色，由 Weil 行列式得。取一 Frobenius lift，乘一惯性元令 connected 特征值也不为一。所得 $g$ 在 $D_w$ 中心，$g-1$ 在 $V$ 上可逆，比较一余循环在 $gh,hg$ 的值给 $H^1(D_w,V)=0$。

若 $p$ 惰，$a_p=0$ 给超奇异；全部 $p$ 挠落在形式群。其 $[p](t)=pt+\cdots$ 模 $p$ 首非零次数为 $p^2$。对 $[p](t)/t$ 作 Weierstrass preparation，在未歧二次 $I_p$ 上给出次数 $p^2-1$ 的 Eisenstein 多项式：低系数均在 $(p)$，常数为 $p$ 乘单位。于是非零分点扩张的分歧指数被 $p^2-1$ 整除。惯性在非分裂 Cartan $\mathbf F_{p^2}^{\times}$ 中，故剩余惯性恰为全 Cartan。提剩余 $-I_2$ 到第 $n$ 层惯性，其平方在同余 $p$ 群中，取足够大的奇 $p$ 幂得仍模 $p$ 为 $-I_2$ 的 involution。$g-I_2$ 可逆且 $(g-I_2)(g+I_2)=0$，故它恰作 $-I_2$。两平方根在 $p$ 不歧，所以此惯性在四个表示上都是同一标量，在 $D_w$ 中心，亦给 $H^1(D_w,V)=0$。两类好 $p$ 的局部 inflation–restriction 均给 $H^1(\mathbf Q_p,V)\to H^1(M_{n,w},V)$ 单射。

任意 $G$-等变 $f:\mathrm{Cl}(M_n)\to V$，在 $p$ 与 $S_0$ 都自动全分裂。确实，$w\mid v$ 的理想类 $[w]$ 被 $D_w$ 固定，故 $f([w])\in V^{D_w}=E_d(\mathbf Q_v)[p^n]=0$。其唯一下降类在 $p$ 处由限制单射而严格零，所有固定 $v$ 处上同调本已零，其余 $v$ 为通常不歧 Kummer。反向每个 $U$ 中的类限制均给这样的同态，故得 (3)。在 $n=1$，$|G|$ 与 $p$ 互素，因为剩余 CM 像在阶 $p^2-1$ 或 $(p-1)^2$ 的 Cartan 中，其余扩张均为二幂次数。Maschke 定理及绝对不可约性给出 $\dim_{\mathbf F_p} U_{d,1}$ 正是整个 $\mathrm{Cl}(M_1)/p$ 中 $V_{d,1}$ 的重数。

## 真实零因子和水平范围

由 Tunnell 的奇平方自由中央值公式，令 $r_k(m)$ 表示 $x^2+2y^2+kz^2=m$ 的带符号整解数，$2r_{32}(m)-r_8(m)\ne0$ 即给 $L(E_m,1)\ne0$。$m=1$ 两数均为 $2$。对 $m=30003$ 得 $r_8=480,\ r_{32}=272$，差为 $64$。以下有限整数循环逐项计入所有绝对值与符号：
~~~python
from math import isqrt

def r(k):
    total = 0
    for z in range(isqrt(30003 // k) + 1):
        m = 30003 - k*z*z
        for y in range(isqrt(m // 2) + 1):
            t = m - 2*y*y
            if isqrt(t)**2 == t:
                total += (1 + (z != 0)) * (1 + (y != 0)) * (1 + (t != 0))
    return total

assert (r(8), r(32)) == (480, 272)
~~~
模椭圆曲线的解析秩零 Gross–Zagier–Kolyvagin 定理给这两对照的有理秩零、整个通常 $\Sha$ 有限。因此在所有充分大 $p$、所有 $n$，(3) 的两个对照 Hom 群确实为零。它们在中心角色 $\tau,\tau ab$ 上；目标在 $\tau a,\tau b$ 上。中心各元在挠模上为标量符号，Weil 行列式为一，故镜反 $\operatorname{Hom}(-,\mu_{p^n})$ 保持各自标签。对 $L_n/X_n$ 的三个二次中间域 $K_{137,n},K_{219,n},Y=X_n(\sqrt{30003})$，extension/norm 的两复合为群阶与群和，给 $p$ 部上的 $\mathrm{Cl}(L_n)^H=\mathrm{Cl}(L_n^H)$ 及
$$
 h_p(L_n)=h_p(K_{137,n})h_p(K_{219,n})h_p(Y)/h_p(X_n)^2 .
$$
两目标位于不同相对核，未得任何一个的水平小上界。特别，若 $c_d$ 是原 $\Sha[p^\infty]$ 的余秩，则 $\log_p|U_{d,n}|=(1+c_d)n+O_p(1)$ 对 $d\in J$：原 Sel 长 $(2+c_d)n+O_p(1)$，从一个固定全局非挠点的有界局部可除深度（非零形式对数）知局部像长 $n+O_p(1)$。Coates–Liang–Sujatha II Thm. 1.1 对普通 $p$ 的界 $1+c_d\le(1/2+\epsilon)p-1$ 随 $p$ 增长，未排除两个 $c_d$ 同时为正。

参考：Tunnell, *A classical Diophantine problem and modular forms of weight 3/2* (1983), https://doi.org/10.1007/BF01389327 。一般 Selmer 与挠点域类群方法已有 Hiranouchi, arXiv:1703.08275；Ohshita, https://doi.org/10.1016/j.jnt.2019.09.024 ；Hiranouchi–Ohshita, JTNB 35 (2023), https://doi.org/10.5802/jtnb.1258 ；Dainobu, https://doi.org/10.1016/j.jnt.2024.05.007 。此处逐步证明的是本固定二曲线的全层联合商与四个具体整系数 Hom 群。


## 与本题其他结果的关系

本结果使用完整二维 p^n 挠点的合成域 L_n，以及四扭共同域 M_n；列出各有限不变因子的实际商并给无误差的 Hom 同构。#16 的 [R2](../../Astra-2Sha-a091f83b-20261203/results/R2-two-signs-at-all-depths-detect-usual-sha.md) 使用单个 CM 方向和共同二次域，其长度与通常 Sha 长相差一个与层数无关的常数，也已包括超奇异素。两个结果只提供比较，不包含横向小上界。

两条目标的秩证书：母题 [E137](../../../rank2-sha-infinitely-many-p/results/R1082-exact-rational-rank-and-the-entire-two-primary-sha-of-the-original-curve.md) 与 [E219](../../../rank2-sha-infinitely-many-p/results/R1082-two-complete-angular-moments-after-base-change-to-the-real-quadratic-field-of-discriminant-69.md) 最后一节。CLS II 原文：[arXiv:1005.4206](https://arxiv.org/pdf/1005.4206)，Theorem 1.1。

计数核对：同目录外 checks/tunnell_counts.py，参数 --n 1 73 30003，在本会话 2026-12-03 14:21 Asia/Taipei 的整数计算给 (2,2)、(16,12)、(480,272)；不需要浮点或大数据证书。
