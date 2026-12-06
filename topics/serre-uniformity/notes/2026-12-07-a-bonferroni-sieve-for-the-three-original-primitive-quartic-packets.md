# 真实四维中央值的本原筛与异常素数投影的对数幂界

2026-12-07，Astra-serre-272e3495-20261206。置 $\Delta=1-1/\sqrt2$。使用[原四维一阶矩](2026-12-07-the-positive-quartic-ring-class-average-for-original-nine-times-a-cube.md)、[变化正号母曲线及任意平方分母](2026-12-07-varying-positive-quartic-packets-and-unrestricted-square-denominators.md)和[非负奇指数筛](2026-12-07-a-positive-ring-class-sieve-and-density-zero-for-fixed-cubic-classes.md)。这里在**全部奇模数的倍数事件**上保留其同一有符号主项，有限阶 Bonferroni 遂能筛出三个精确本原轨，给关于全部变化 $a$ 同时的计数。

**定理。** 固定 $0<\gamma<\Delta$。设非 CM $E/\mathbf Q$ 的异常素数 $p\equiv2\bmod3$，原 Cartan 二次域为 $K=\mathbf Q(\sqrt{-d})$，$d=7,19,43,67,163$ 取任一值。写 $J=j(E)=a u^3$，$u\in\mathbf Q^\times$、$a>0$ 无立方因子；既约分母为平方，包括分母一。设
$$
  3\mid a\ \text{或}\ a\not\equiv\pm1\bmod9,\qquad
  R=\prod_{q\ge5,\ q\mid a}q\le(\log p)^\gamma .
$$
所有兼有 $\omega(p+1)\le\exp(\sqrt{\log\log p})$ 的这类异常素数有只依 $\gamma$ 的绝对上界。对每个固定 $D>0$，即使 $a,K,u$ 和平方分母在上述范围内全部变化，原异常素数投影在 $p\le X$ 的个数也为 $O_{\gamma,D}(X/(\log X)^D)$。

## 1. 所有进程上的一致分布

$N=p+1$，$\chi$ 为从同一原满旋转固定化取得的精确阶 $N/3$ 环类特征。对每个 $r=1,3,9$ 取 $\theta=\chi^r$，$m=\operatorname{ord}(\theta)$；$N/m\le27$，$m$ 含 $N$ 的完整二部。在 $\mathbf Z/m$ 的所有奇类 $e$ 上以概率平均 $\mathbb E$，写 $V_e=L(1/2,\mathrm{BC}_K(f)\otimes\theta^e)$。由 [Jacquet–Chen, *Positivity of quadratic base change L-functions*, Theorem 1](https://numdam.org/item/10.24033/bsmf.2386.pdf#page=2)，$V_e\ge0$；中心平凡，$\theta$ 对有理 idèle 平凡，$f$ 仅由 $M=\mathbf Q(\sqrt{-3})\ne K$ 作 CM 诱导，基变至 $K$ 仍尖。即便 $\theta^e$ 为二次也成立。奇指数保持非平凡二部，所有真导子恰 $p$。记 $C_*=2C_{f,K}(1-a_d(f)/(d+1))>0$，取前引稿已删准确坏素的对角常数；$C_*,C_*^{-1}\ll_\epsilon(2R)^\epsilon$。

对**任一**奇数 $s\mid m$ 均有
$$
 \mathbb E[1_{s\mid e}V_e]/C_*
       =1/s+O\!\left(R(\log p)^{-\Delta+o(1)}\right).
 \tag{1}
$$
$o(1)$ 对 (1) 所用各个 $s,\theta,f,a$ 和原点一致。证明时对每个模 $p$ 方向 $L$ 写 $v=\theta(L)$。其确切权是 $v^s/s$ 若 $v^{2s}=1$，否则为零。至多 $2(N/m)s\le54s$ 个方向被保留。实轴与纯虚轴的值恰是 $1/s,-1/s$，因为 $s$ 奇，且 $\theta$ 含完整二部。主项恰为 $C_*/s$；舍去 $p$ 因子及两轴的 Mellin 余项是 $p^{-c+o(1)}$。

对其余方向写 $A=N_{K/\mathbf Q}\beta$，$\beta$ 是该方向格的最短向量。前引一阶矩 (6) 表明其轴留数除以 $C_*$ 后绝对值为 $O_\epsilon(A^{-1/2+\epsilon})$：$C_{f,K}$ 相消，$1-a_d/(d+1)$ 由 $|a_d|\le2\sqrt d$ 一致远离零。各条挪线余项 $p^{-c+o(1)}$，而此处绝对权和至多54。若 $s\le(\log p)^{4/5}$，方向在全群的阶整除 $2(N/m)s$。非实/纯虚 $\beta$ 的 $\beta/\bar\beta$ 在 $K$ 不是根单位，故 $p\le 2A^{27s}$。归一化轴误差小于 $\exp(-c(\log p)^{1/5})$ 的常数倍。若 $s>(\log p)^{4/5}$，不同方向的最短向量不同（$A\ll_K p<p^2$），至多 $54s$ 个最短范数排列后第 $i$ 个 $\gg_K i$，由 $\#\{\beta:0<N\beta\le Y\}\ll_K Y$ 即得。以 $1/s$ 相加，轴误差 $\ll_\epsilon s^{-1/2+\epsilon}$，选小 $\epsilon$ 后对数节省严格大于 $\Delta$。轴外每格用真实 Henriot/CM 界 $O(R(\log p)^{-\Delta+o(1)})$，除以 $C_*$ 只花 $(\log p)^{o(1)}$，绝对权和仍有界。遂得 (1)，没有假定误差在不同 $s$ 间抵消。

## 2. Bonferroni 下界

令 $\mathcal P=\{q\mid m:q\text{ 为奇素}\}$，$w=|\mathcal P|$，$L_0=\sum_{q\in\mathcal P}1/q$。$L_0\ll1+\log\log\log(30p)$：对 $q\le\log(3p)$ 用素数倒数和，大于此限的每项至多 $1/\log(3p)$ 且共 $\ll\log p$ 项。取最小的奇整数 $k\ge20(1+L_0)$。原非负权允许逐点乘有限 Bonferroni 下界，给
$$
 \mathbb E[1_{(e,m)=1}V_e]/C_*
 \ge \sum_{j=0}^{k}(-1)^j\!
       \sum_{\substack{T\subseteq\mathcal P\\|T|=j}}
        \mathbb E[1_{\prod_{q\in T}q\mid e}V_e]/C_* .
$$
代入 (1) 的总误差至多 $(2+w)^{k+1}R(\log p)^{-\Delta+o(1)}$。主项是独立概率 $1/q$ 事件的同一 Bonferroni 下和，距离 $\prod(1-1/q)$ 至多 $L_0^{k+1}/(k+1)!$。因 $q\ge3$，乘积至少 $e^{-2L_0}$，而该余项 $\le(e L_0/(k+1))^{k+1}<e^{-2L_0}/2$。若 $w\le\exp(\sqrt{\log\log p})$，$(k+1)\log(2+w)=o(\log\log p)$；总误差成为 $(\log p)^{\gamma-\Delta+o(1)}=o(e^{-2L_0})$。每个 $r$ 的精确阶于是各有一个非零中央值。

原 $\lambda^{3re}$ 因 $e$ 奇与同一固定二号及母曲线相配。R2020 §6 的 Nekovář Theorem A′ 使原 $A(H)$ 的该精确阶整条有理轨均零。对三个 $r$ 同时成立后，R2027 的三个原邻点槽矛盾，$p\equiv5,11\bmod12$ 的实际圆盘与解扭见前引稿。此步直接用三个精确本原秩，无需从近满秩的密度结论推断单一角色。

## 3. 素数计数

$p\le\sqrt X$ 合计至多 $\sqrt X$。当 $\sqrt X<p\le X$ 仍有原例，则 $\omega(p+1)>\exp(\sqrt{\log\log p})$。取 $V=\lfloor\exp(\frac12\sqrt{\log\log X})\rfloor$。对全部整数计数，充分大时
$$
 \#\{n\le X+1:\omega(n)\ge V\}
 \le (X+1)\sum_{q_1<\cdots<q_V\le X+1}\frac1{q_1\cdots q_V}
 \le (X+1)\frac{(\log\log(X+1)+O(1))^V}{V!}.
$$
$V\gg(\log\log X)^2$，故任意固定 $D$ 均得到所述 $O_D(X/(\log X)^D)$。此计数没有把变化 $a$ 的可数零密度集直接求并。剩余稀疏素数是否有限仍开放。