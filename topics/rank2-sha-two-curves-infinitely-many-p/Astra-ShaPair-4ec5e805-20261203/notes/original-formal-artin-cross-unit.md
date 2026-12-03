# 原交叉单位在指定普通形式轴 Artin 行上的值

取 #17 R17 式 (5) 的素数：p>7，p 在 I=Q(i) 分裂，(137/p)=(219/p)=−1，并排除坏素。两条目标曲线都有完整有理二挠，故 4 整除良约化点数。Hasse 上界小于 2p，因此 p 不整除任何一条的约化点数，满足私库 R2064 的 non-anomalous 假设。记 M=Q(√30003)。由于两符号之积为正，M 在 p 分裂；选择 I、M 的相容完成后，原 U=R219(div R137) 是 Qp 的单位。

在任一目标 E 的形式 π 轴上，固定 F=I(E[π^h])、P|p，真标记为 π^h Q=R0，其中 R0 属于 Ê(I_p) 且 log_E R0=π。取 E[π^h] 的指定生成元 e_h。R2064 的标量由 d_h(x)e_h=rec_{F_P}(x)Q−Q 定义。形式轴在 p 的 Lubin–Tate tame 群 Δ 与 Fp^× 同构，实际作用是忠实 Teichmüller 角色 ψ。对 σ∈Δ 和 x∈F_P^×，取 σ 的任何绝对 Galois 提升，σ⁻¹Q−Q∈E[π^h]，而 rec_{F_P}(x) 固定全部 E[π^h]。局部互反的共轭等变性遂给
\[
 d_h(\sigma x)e_h
 =\sigma\bigl(\operatorname{rec}_{F_P}(x)(\sigma^{-1}Q)-\sigma^{-1}Q\bigr)
 =\psi(\sigma)d_h(x)e_h .
\]
取 x=U，它已在基完成 Qp 中，故 σU=U。选 ψ(σ)≠1 mod p，ψ(σ)−1 在 Z/p^h 为单位。因此两条 E 在每一层皆有 d_h(U)=0。若先套原 e_ψ 投影，U 的投影也已经为零。

同一局部单位的反圆分角色读数则为 ±a_p log_p(U)/p，a_p∈Zp^×，由 #17 R17 得非零。两个不同 Artin 扩张及各自规定的函数已逐点区别。R2064 实际证明 d_h(κ_W)∈Fitt_i(M_h)，其中 κ_W 是指定 Robert 射线元经群环导数、e_ψ 及 Hilbert–90 下降所得；其证明式 (8) 固定了顶部的实际 localization。若要把反圆分读数送进该理想，仍需一条额外的整恒等式先把 U 的反圆分障碍送到这些真实标量的线性组合。直接把 U 代入顶部行的办法给零。

原文可复核于 [R2064](https://github.com/Rogerhu12/math-research/blob/ef53c18d211bb261933c813b095486e19124efe8/topics/bsd-selmer-to-analytic-rank/results/R2064-original-bordered-idelic-higher-Fitting-ideal-for-the-prescribed-Robert-Artin-readout.md)，第一、三、四节。原交叉值与反圆分读数在 [#17 R17](https://github.com/Rogerhu12/math-research-public/blob/7f579583/topics/rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-4ec5e805-20261203/results/R17-the-global-anticyclotomic-obstruction-of-the-original-cross-unit.md) 第一至三节。
