

# R295续：固定CM投影与有向Hecke读数

承接 [原混合导子与theta续卷§§18–32](R295-original-s-mixed-conductors-and-magnetic-translates.md)。各节仍是同一原S路线；本课题主目标未完成。

## 33. 固定有理CM投影、双退化迹与原零质量

沿 ordinary-cm-product 与 ray-hecke-moments 两稿。将目标 p 也限为在固定有限正规射线域 F 完全分裂、避开此前全部固定坏素。这是原 R295 允许的正密度集合。可扩大 F 含 μ_L、所有固定余角域，保证 π,b、所有有限射线角色在两个 p 理想处的所需标量为1（π,b 指有限射线剩余为1，非其代数数值为1）。所有保留的 θ(ψ₁₇χ) 的 p-Hecke 两根均为 b 与 π；b 在选择的 p 位为单位。各 f 的 tame Nebentypus 在 p 取1。

在固定水平 Γ₁(L) 的权二经典尖形式上，取固定谱投影 P 到所有与 E₁₇ 在完全分裂于 F 的辅助素 Hecke 特征相等的新形式之全旧空间。该空间的源新形式是上一稿已证的固定列。良好 Hecke 算子在固定水平同时半单，保 Q 上的 q 结构。该特征条件因 a_l(E₁₇) 有理而在所有代数共轭下稳定；相应谱投影在固定有理良好 Hecke 代数中。确可在固定复化交换半单代数中先用各有限个互异的特征作 Lagrange 投影，加总后由 Galois 下降得有理投影。这一 P 及所需有限多枚好 Hecke 素可一次选出，目标 p 再避它们。P 同所有坏素 U_a 交换。

记 tr 是 Γ₁(L)∩Γ₀(p) 到 Γ₁(L) 的非归一迹。两个退化映射分别忘去 C 或商去 C。对权二微分，后者拉回为 pV_p（Tate 的 μ_p 商使 q↦qᵖ，dq/q 乘 p；L 标在商中的 diamond_p 因 p≡1 mod L 为恒等）。前者拉回为恒等的 q 级数。忘群推前复合前者拉回是 p+1，复合商群拉回是 T_p，因而 tr f=(p+1)f，tr V_pf=T_pf/p。于是对任何上述保留的源 f 及它在 L 的任一旧伸缩
    tr(f−πV_pf)=(p+1−π(π+b)/p)f=p(1−b⁻²)f.
这个因子特征零非零；它在所选位不应被臆定为单位。p-new 的两退化迹均为零（正交新空间与两旧拉回正交）；任何非所述 CM 型的 p-old 在迹后被 P 消去。任一保留的 f 的普通 p 线由 f−πV_pf 张成，其 U_p 本征值为 b，可重复任一 tame 旧向量。故上一稿真正的原首系数为
    C_p= a₁(P tr H_p)/(p(1−b⁻²))
       = Σ_a (6t_a)⁻¹ a_a(P tr e(Fₐ′+b⁻¹Gₐ′))/(p(1−b⁻²)).
这等式不要求 H_p 的各个其它本征组分消失。

另需剔清原 G 中的 ℓ_p(−17)。因为 b,π≡1 mod 4M，P_a(bx,by)=P_a(x,y)。对固定真 P_a，在 x 或 y 上删 π 整除和删 b 整除得到同一零阶 q 级数：用 x=πx′ 或 x=bx′（以及 y 同理），源权均不变、Norm 均乘 p；分别进行两变量容斥。于是 Fₐ(0)=Gₐ(0)=Tₐ。在完全分裂的辅助素射线上，零阶原和 Σ_{v unit}d_N(v) 各 N 恰为0（原 mixed primitive μ 质量零及逐轴逆容斥）。沿 p 回返求极限，并按原辅助删除 (1−V_l)² 逐个反演，得 H_p^0=Σ_a(6t_a)⁻¹U_a(1+U_p⁻¹)eTₐ 在所有该射线的 m 处系数为零。上稿同样的平方自由好素分离证明其保留 CM 首读数也零。在 P tr 后 U_p=b，一致得到
    (1+b⁻¹) Σ_a(6t_a)⁻¹a_a(P tr eTₐ)=0.
因 |b|_C>1，可除。原移位 ℓ_p(−17) 的整项在此总和准确消去，不能由该固定非零对数直接推出原一阶非零。余下两种真实单位图上的坐标对数差及其 b⁻¹ 仍须保留。

**相关Stark公式的实际范围。** 根核Darmon–Lauder–Rotger，*Stark points and p-adic iterated integrals attached to modular forms of weight one*，§3.2 Lemma3.2及Theorem3.3：在分裂p的rank(2,0)分配中相应regulator有一零列；其所证非零的Heegner乘积针对rank(1,1)，Theorem3.3另要求共同水平无平方因子。§1.1/§3.1对cuspidal weight-one源要求两个p根不同；本节p全split F使有限角两个根都为1。因此不能把该定理的非零结论接到本节的原CM总读数。这里只核范围，未采用未支付的Gross–Zagier或Stark比较。原文：https://people.maths.ox.ac.uk/lauder/papers/DLR.pdf 。
