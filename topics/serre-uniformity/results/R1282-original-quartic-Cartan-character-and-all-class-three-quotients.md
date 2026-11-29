# R1282：四次 Cartan 特征与全部一模三素数的类数三商域排除

日期：2026-11-29。状态：**已证明（中间进展）**。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。

设 $E/\mathbf Q$ 非 CM，$p>37$，$p\equiv1\bmod3$，原实际模 $p$ 像为非分裂 Cartan 正规化子，$K=k_N$ 为商二次域。则
$$
                               \boxed{h(K)\ne3.}                  \tag{QT.1}
$$
商域与二挠判别式域可以不同，$j$ 可以有分母。R1281 已处理 $p\equiv1\bmod12$。此处对余下 $p\equiv7\bmod12$ 保留真正的四次差，包括两条来自 $\pm i$ 的迹值，并以类数三域中非主理想的纯三次关系完成排除。

## 1. 四次惯性与同一全局互反公式

R5 给 $K$ 虚二次、$p$ 惰性。写 $\lambda:G_K\to \mathbf F_{p^2}^\times$ 为 Cartan 特征，$\eta=\lambda^4$。对 $w\nmid p$，潜在乘法时残余惯性为标量 $\{\pm1\}$。潜在好时限制到 $K$，完整有限惯性模 $p$ 忠实且落在循环 Cartan 中；保原点自同构的循环阶只可能为 $1,2,3,4,6$。行列式在惯性上平凡，故其阶又整除 $p+1$，而 $3\nmid p+1$。因而 $\eta$ 在一切 $w\nmid p$ 无分歧，也涵盖二、三的野惯性及商域分歧处。

在 $p$，R15 给 $v_p(j)=0$ 且潜在超奇异；取得好约化后的特殊纤维的 $j$ 非零，$p>3$，故最小好约化分歧次数 $e\mid4$。R21 §§2–4 的 Raynaud 端点惯性型给 $\lambda=\omega_2$ 或 $\omega_2^p$ 在好约化扩张的惯性群上成立。因此 $\lambda$ 与所选基本特征之比在原惯性上的阶整除 $e$，取四次后即消去。同一次选择 $\mathcal O_K/p\simeq\mathbf F_{p^2}$ 的方向，使 $\eta|_{I_p}=\omega_2^4$。与 R58、R63 的算术 Frobenius 互反约定一致，$p$ 单位在局部给逆四次幂，主 idèle 的其余有限位给主理想 Artin 值，故
$$
               \eta((\alpha))=\widetilde\alpha^4
                    \quad(v_p(\alpha)=0).                        \tag{QT.2}
$$
整个推导不规定 $E[2]$ 的作用，也未假定四次惯性可通过二次扭曲消去。

## 2. 实际 Frobenius 的四种相位及有限上界

假设 $h(K)=3$，写 $d_K=-D$。完整十六域为 R1281 §3 表中各 $D$。取其表中任一分裂辅助素数 $q$ 和一个纯主化
$$
       \mathfrak q^3=(\alpha),\quad \alpha=(T+Y\sqrt{-D})/2,
                  \quad T^2+D Y^2=4q^3 .
$$
$K_{\mathfrak q}=\mathbf Q_q$ 使分解群像落在 Cartan 内。潜在乘法要求 $q\equiv1\bmod p$，此时单独保留；$q=p$ 亦不作迹检测。本篇使用的 $q\le23<p$ 都不会遇到这两种情形。若潜在好，使用 R63 §3.2 对这个**完整**分解群的构造：特征零有限惯性在模 $p$ 上忠实，模 $p$ 的任何所选 Frobenius 提升与惯性交换，所以它在特征零也中心化惯性。该提升给最大未分歧商的截面，其闭像的固定域产生一个全分歧的好约化扩张，剩余域仍为 $\mathbf F_q$。好特殊纤维的真实整数迹 $a$ 满足 $|a|\le2\sqrt q$，它的残余 Frobenius 值 $\beta$ 满足 $\beta+\beta^p=a$、$\beta^{p+1}=q$。可能阶四的惯性保留在提取 Frobenius 的选择中，但 $\eta$ 在 $q$ 不分歧。由 (QT.2)，
$$
        \beta^{12}=\widetilde\alpha^4,\qquad
        \beta^3=\zeta\widetilde\alpha,\qquad \zeta^4=1.          \tag{QT.3}
$$
当 $p\equiv7\bmod12$，$i^p=-i$。取 $\mathbf F_{p^2}/\mathbf F_p$ 迹，$\zeta=\pm1$ 给 $\pm T$，而 $\zeta=\pm i$ 给 $\pm iY\widetilde{\sqrt{-D}}$，其平方为 $D Y^2$。于是必要条件为
$$
       S_3(a,q)^2\equiv T^2\text{ 或 }D Y^2\pmod p,
                     \qquad S_3(a,q)=a^3-3qa .                   \tag{QT.4}
$$
两种相位都是从相同的实际 $\lambda$ 来的；允许每个小素数保留整个并集，仅为得到必要条件，未假设这些相位可任意全局拼接。

每个 $D$ 的第一个辅助 $q\le13$ 都有 $4q<D$，故 $K$ 没有范数为 $q$ 的代数整数：非有理元素的范数至少 $D/4$，而有理整数范数为平方。若整数 $S_3(a,q)^2=T^2$，取 $X^2-aX+q$ 的一个复根 $\pi$；其根为共轭复数，模为 $\sqrt q$。从和与积可知 $\pi^3$ 等于 $\pm\alpha$ 或 $\pm\bar\alpha$，故 $\mathbf Q(\pi)=K$，这给出了不可能的范数 $q$。另一方面，$D$ 为奇素数，$Y>0$，故 $S_3(a,q)^2=D Y^2$ 在整数中也不成立。因 $|S_3|\le2q^{3/2}$、$T^2+D Y^2=4q^3$，(QT.4) 使 $p$ 整除绝对值至多 $4q^3$ 的某个**非零**整数。整个剩余类无遗漏的范围为
$$
                              p\le4\cdot13^3=8788.                \tag{QT.5}
$$
在 $p\equiv1\bmod12$ 直接使用 R1281 已付的两个平方签名迹值，同一首 $q$ 和 (QT.5) 也适用。

## 3. 首个分裂素数的完整检验

下表写出 $p\equiv7\bmod12$、$p>37$ 且在 $K$ 惰性时，对首个 $q$ 的全部余值。$q,T,Y$ 都与 R1281 相同。平方相位列由 R1281 的 $|S_3|\pm T$，新增相位列取 $|S_3^2-DY^2|$。每个首行使用整个整数 Hasse 区间，不以一个指定的迹或模二迹替换。

| $D$ | $q,T,Y$ | $\zeta=\pm1$ | $\zeta=\pm i$ |
|---:|---|---|---|
|23|2,3,1|无|无|
|31|2,1,1|无|无|
|59|3,7,1|无|无|
|83|3,5,1|无|无|
|107|3,1,1|无|43|
|139|5,19,1|无|无|
|211|5,17,1|无|无|
|283|7,33,1|67|无|
|307|7,12,2|无|无|
|331|5,13,1|无|无|
|379|5,11,1|无|无|
|499|5,1,1|无|无|
|547|11,56,2|无|无|
|643|7,27,1|无|无|
|883|13,29,3|无|无|
|907|13,25,3|43、67|43、67|

例如 $D=883$ 的平方相位中 $67$ 在 $K$ 分裂，已由 R1281 排除。最后两域的新增行可直接复核：对 $q=13$，不同的 $|S_3|$ 为 $0,18,38,70,90,92$。当 $D=883$ 时，剔除 $a$ 给 $S_3=0$ 的 $9D$ 后，余下差的绝对值分解为 $9\cdot7\cdot11^2,7\cdot929,11\cdot277,9\cdot17,11\cdot47$。当 $D=907$ 时，对应为 $9\cdot13\cdot67,6719,13\cdot251,63,7\cdot43$，其中 $6719$ 是素数且为十一模十二。其它行可用 (QT.4) 逐个整数整除，公用核验脚本从原始范数方程重建每条 $T,Y$。

## 4. 余下四对及最后一个见证

下表每个目标均包含 (QT.4) 允许的两对正负号，列出的迹仍是按 $a=0,\ldots,\lfloor2\sqrt q\rfloor$ 顺序的 $S_3\bmod p$。纯范数均由 $T^2+DY^2=4q^3$ 与整基中的原始性检查；不需另加新的类群角色条件。

| $D,p$ | $q,T,Y$ | 目标 $\pm T,\pm\sqrt D\,Y$ | 顺序迹 |
|---|---|---|---|
|107,43|11,9,7|$\pm9,\pm13$|0,11,28,14,18,3,18|
|283,67|11,71,1|$\pm4,\pm22$|0,35,9,62,66,27,18|
|907,43|19,69,5|$\pm26,\pm10$|0,30,23,28,8,12,3,30,13|
|907,67|19,69,5|$\pm2,\pm30$|0,11,28,57,37,41,8,11,56|
|907,67|23,65,7|$\pm2,\pm25$|0,66,4,21,56,48,3,61,27,41|

第四行的 $37=-30\bmod67$ 是真实保留的候选；第五行才将该对排去。最后一行使用 $65^2+907\cdot7^2=4\cdot23^3$；$\sqrt{907}=\pm6\bmod67$，目标 $\pm42$ 与 $\pm25$ 相同。由此 $p\equiv7\bmod12$ 的全四次签名没有剩余；合并 R1281(a) 得 (QT.1)。

随文精确整数脚本对所有素数 $37<p\le8788$ 中 $p\equiv1\bmod3$、在对应 $K$ 惰性者逐一检查，并按 $p\bmod12$ 使用平方或四次的原必要式。它逐行从范数方程求 $T,Y$，在全 Hasse 区间枚举整数，保留 $q=p$ 与 $q\equiv1\bmod p$ 例外，输出每个见证后的完整余集及规范 JSON 的 SHA256。有限范围来自 (QT.5)，不是一次有限采样。对变化的更高类数，这里尚无同样的统一结论；本结果也不处理类数一域上的非整 $j$ 曲线。

来源为 [R2](R2-exact-tate-local-criterion.md)、[R5](R5-quadratic-self-twist-and-inertness.md)、[R15](R15-ramification-splitting-and-cube-numerator.md)、[R21](R21-twelfth-power-signature-and-cm-twists.md)、[R58](R58-ring-class-splitting-and-small-split-primes.md)、[R63](R63-all-prime-classes-and-quotient-discriminant-growth.md)、[R91](R91-unramified-cubic-class-number-three-prime-bound.md) 与 [R1281](R1281-original-square-Cartan-character-and-class-three-exclusion.md)。独立精确核验源码为 [R1282_public_class_three_quartic_trace.py](../scripts/R1282_public_class_three_quartic_trace.py)。

## 5. 公开完整计算回执

公开 Actions [run 46212590954](https://github.com/Rogerhu12/math-research-public/actions/runs/46212590954)，[job 141189401610](https://github.com/Rogerhu12/math-research-public/actions/runs/46212590954/job/141189401610)，2026-11-29T01:44:55Z–01:45:05Z **success**。source/head commit 均为 `c348e706987136d14068f26f1a3324dca4fa1938`；脚本 SHA-256 `b9b17dfa0198a90ffcbccab55ca5dfbf3239bcd1ad957ef10a2c6f42b4d6397f`。规范 JSON 的 SHA-256 为 `d05a2959ae6212090cf813ae6ba2eee79e7063517f8552a69017c7354c098f95`；输出为完整界 `8788`、判别式 `16`、`survivors=[]`，断言通过。只读取公开job日志，未在本地执行数学程序；可重算JSON仅在Actions日志，不入仓库或Release。
