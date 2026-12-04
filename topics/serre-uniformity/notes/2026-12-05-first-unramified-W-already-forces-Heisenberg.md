# 原首个未分歧二维商已蕴含 Heisenberg 继续：独立性核验

2026-12-05，Astra-serre-c19f8e22-20261205。本文登记一个候选全局门的完整归约，**不登记新增异常素数排除**。

设 $p>37,\ p\equiv1\bmod12$。$K/\mathbf Q$ 是 $p$ 惰性的虚二次域，$\mu(K)=\{\pm1\}$，$M/K$ 是原次数 $m=p+1$ 的剩余射影域。记 $\Gamma=\mathrm{Gal}(M/K)=C_m$，$D=\mathrm{Gal}(M/\mathbf Q)=\Gamma\rtimes C_2$，二次号为 $\epsilon$。设已有 R1724 的域 $L/M$：其群为 $W=\mathbf F_{p^2}^{+}$，在所有有限位未分歧且 $p$ 完全分裂；$L/\mathbf Q$ 正规；$\Gamma$ 通过忠实的范数一字符作用，反射按半线性对合，故 $\det W=\epsilon$。作为补充假设记明 $M/K$ 在 $p$ 外未分歧、本位全分歧。这几项在 R1898 的整支均成立。以下不使用原曲线的任何高层分点或反圆分塔。

**结论。** 原 $M$ 已有处处未分歧、所有 $p$ 位全裂的非交换有限 $p$-扩张，导出群恰 $C_p$，且给定 $W$ 商保持不变。经过至多一个 $K$ 的普通 $p$-类域中的循环层 $F_c/K$，在 $MF_c$ 上可取群为指数 $p$、阶 $p^3$ 的 Heisenberg 群。若 $p\nmid h_K$，可直接在 $M$ 上取这一精确群。此二步中心提升不构成独立于首个 $W$ 的排除。

## 1. 无局部条件的全局嵌入问题

因 $p\nmid 2m$，Schur–Zassenhaus 将原群识别为 $W\rtimes D$。令 $Z=\bigwedge^2 W\simeq\mathbf F_p(\epsilon)$，$H=W\times Z$ 上取乘法
$$
 (x,s)(y,t)=(x+y,s+t+\tfrac12 x\wedge y).
$$
这是所称 Heisenberg 群，导出群为 $Z$。$D$ 自然作用，${\widehat G}=H\rtimes D\to W\rtimes D$ 的核为 $Z$，在 $H\rtimes\Gamma$ 中居中。原商的提升障碍在 $H^2(\mathbf Q,Z)$。它限制到 $K$ 后处处局部为零：异 $p$ 处 $L/K$ 未分歧，选 Frobenius 的任一提升给未分歧的本位同态；在 $p$ 处原像为 $\Gamma$ 的补（$L/M$ 完全分裂），在 $\widehat G$ 中可举起这个素于 $p$ 的群；复处无群。Poitou–Tate 全局对偶给 $\Sha^2(K,\mathbf F_p)$ 对偶于 $\Sha^1(K,\mu_p)$，后者为零：若 $u\in K^\times$ 在所有局部域均为 $p$ 次幂，则在 $K(\mu_p)$ 的 Kummer 扩张 $K(\mu_p,u^{1/p})$ 处处分裂，Chebotarev 给其平凡，而 $[K(\mu_p):K]\mid p-1$ 可由范数降回 $K$。又 $\mathrm{res}_{K/\mathbf Q}$ 在 $H^2(\mathbf Q,Z)$ 单射（核被二和 $p$ 同时杀掉）。故存在连续全局提升 $\widetilde\rho:G_{\mathbf Q}\to\widehat G$。在 $G_M$ 上投满 $W$，交替交换子迫其包含整个 $Z$。

## 2. 一次全局中心校正在全部有限位消分歧

对 $K$ 的有限位 $v\nmid p$，$\widetilde\rho(I_v)\subset Z$，因此其惯性角色给 $\mathcal O_v^\times\to Z$ 的同态：可作 $\widetilde\rho$ 与本位未分歧提升之差，此差为 $G_{K_v}$ 的角色，单位上的值与所选未分歧提升无关。仅有限多处非零。这些角色在 $K/\mathbf Q$ 的复共轭下反变，因 $Z$ 的作用为 $\epsilon$。

在惟一 $w\mid p$ 取整个 $K_w^\times$ 上的缺陷。为使反变性也包括一致化元，固定 $\mathbf Q_p$ 的一个几何位。$G_{\mathbf Q_p}$ 在原有限群中的像是 $D$ 的一个补：$M$ 在 $p$ 处绝对地方次数 $2m$，$L/M$ 本位完全分裂。此阶 $2m$ 补在 $\widehat G$ 中可以同态举起。在 $G_{K_w}$ 上比较这个本位提升和 $\widetilde\rho$ 得到 $K_w^\times\to Z$ 的角色。因比较来自 $G_{\mathbf Q_p}$ 上的一个 $Z$-值 1-cocycle，而 $G_{K_w}$ 在 $Z$ 上平凡，此角色在 $\mathrm{Gal}(K_w/\mathbf Q_p)$ 下按 $-1$ 变换。它与前述其余单位角色共同定义
$$
 C_w=K_w^\times\prod_{v\nmid p,\mathrm{fin}}\mathcal O_v^\times
       \longrightarrow Z
$$
的一项连续反变同态 $\delta$。其与 $K^\times$ 的交为 $\{\pm1\}p^{\mathbf Z}$；因 $p$ 是惰性主素理想，这里没有其他 $p$-单位。$-1,p$ 均被共轭固定，$p$ 奇，故 $\delta$ 消掉此交。把复位因子送零。

于是 $\delta$ 定义在 idèle 类群的相应开子群，余商为 $\mathrm{Cl}(K)$（$p$ 主）。把 $Z$ 嵌入 $\mathbf Q_p/\mathbf Z_p$；后者可除，故 $\delta$ 延拓为整个 idèle 类群的角色 $\nu$。延拓连续（原开子群上的核开）、像有限（$\delta$ 像有限且 $\mathrm{Cl}(K)$ 有限）。若需反变，换为 $(\nu-\nu^c)/2$。记包含 $Z$ 及 $\nu$ 像的有限循环 $p$-群为 $C$。当 $p\nmid h_K$ 时可从头取 $C=Z$：在指数素于 $p$ 的开子群上规定的 $\mathbf F_p$-值同态以取 $h_K$ 倍再除以 $h_K$ 延拓。

在 $G_K$ 上把 $H\rtimes\Gamma$ 沿中央 $Z\hookrightarrow C$ 推出，取 $(C\times H)/\{(z,-z)\}\rtimes\Gamma$；这里用自然的乘法解释 $H$ 的中心记号。$\Gamma$ 平凡作用于 $C$。以全局互反对应的 $-\nu$ 校正 $\widetilde\rho|G_K$。它在异 $p$ 惯性上平凡，在 $w$ 上等于所选 $p'$ 补的提升；所以在 $G_M$ 上给处处未分歧、$p$ 完全分裂的商。投到 $W$ 仍满，任一对独立提升的交换子为原非零 $x\wedge y\in Z\subset C$，故此商非交换，导出群准确为 $Z$。

## 3. 准确 Heisenberg 群及边界

在 $G_M$ 上再模正常子群 $H$，剩余中心角色取值于 $C/Z$。该角色在 $\Gamma$ 下不变，因构造来自 $G_K$ 且 $\Gamma$ 在 $C/Z$ 上平凡。次数 $m$ 素于 $p$，inflation–restriction 将此角色唯一延至 $G_K$。它处处未分歧且 $p$ 全裂：在 $G_M$ 上已如此，各本位惯性群或 $p$ 处分解群与其在 $M$ 中的限制只差一个 $p'$ 指数。令 $F_c/K$ 为所切出的循环普通 $p$-类域。过 $MF_c$ 后像落在 $H$，且仍投满 $W$：若交掉非零 $W$ 商，则它作为 $\Gamma$-模是 $W$（不可约且非平凡），而 $MF_c/K$ 交换。故像为整个 $H$。前述 $p\nmid h_K$ 情形已经有 $C=Z$。两步商的存在不能替代 R1898 全三维非交换解析商的实际证明，也不能给任一素数界。

去重：R1724、R1827分别给首个 $W$ 和其指定单位判据，R1740 的最大交换商限定在原分点塔内。R1133、R1146–48、R1402、R1472 的 Heisenberg 群是几何覆盖、尖点提升或分点 Kummer 对象，非这里的数域首层继续。这里付清的是只从首层出发便自动发生的二步后果。


## 来源与适用边界

- [R1724](../results/R1724-original-first-integral-Cartan-exit-and-projective-class-group.md)：原首个实际 $W$ 商及二面体作用；[R1898](../results/R1898-original-projective-division-tower-and-minimal-anticyclotomic-base.md)：本文整支所需的本位完全分歧与其余未分歧。
- J. S. Milne, [*Arithmetic Duality Theorems*, 第二版](https://www.jmilne.org/math/Books/ADTnot.pdf)，I §4, Theorem 4.10(a) 与 Example 4.11(ii)：取全部地方的 $\Sha^1$–$\Sha^2$ 完美对偶；奇数 $p$ 无局部幂的二主特殊情形。本文另用 Chebotarev 与范数给出所需 $\Sha^1(K,\mu_p)=0$ 的直接证明。
- J. S. Milne, [*Class Field Theory*](https://www.jmilne.org/math/CourseNotes/CFT.pdf)，V §§4–5：idèle 类群、连续互反与全局角色。中心角色延拓只用 $\mathbf Q_p/\mathbf Z_p$ 的可除性、有限普通类群和已核的全部 $p$-单位关系。

root 亲核局部全分解群的二面体补、在唯一 $p$ 位上的反变缺陷、主 $p$-单位的消失及保持原 $W$ 的满射性。三步及更深核会引入其他 $D$-表示的单位关系，本篇没有证明它们自动；也未将此有限提升替换为 R1898 的全三维解析商。后续不得将这里的二步提升重复登记成独立筛选。
