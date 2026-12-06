# 非极大浅三次原分支的真实必要析取与低权严格群的量词

令 p≡11 (mod 12)，p>37，凡引用带有有限例外集的结果时均取其原充分大范围。设 J_{p,1} 为 R1930 的六分点 Robert 端点，v_* 为该稿指定素位。J_{p,1} 与原有理椭圆曲线 E 的 j(E) 是不同的对象。以下逐项保留原假设。

## 从实际非 CM 点到析取

[R1912 §1](../results/R1912-original-shallow-cubic-strict-CM-class-group-gate.md) 第9–20行沿 R1857、R1905、R1909 的同一个活跃非 CM 一次块及实际有理点，仍要求那些结果的局部槽及充分大范围。准确非极大浅三次数据为 (1912.1)
\[
 B=W+\pi^2 O,\quad v_\pi(p)=3,\ v_\pi(M)=2,\quad
 z\ne0,\quad A=x/z\in O,\quad B+BA=O .
\]
O 为整闭包，实际除法格为 B。在 (1912.13)–(1912.17)（特别第193、224行）从同一真实整 Selmer 格提取首分次。全局首阶偶数时得到正标签 p-严格类，全局首阶奇数时得到负标签有限 Selmer 类，负标签偶维及一维当地 Kummer 像再给非零严格类。因此至少有一个原指定普通类群槽非零。

[R1913 (1913.4)–(1913.5)](../results/R1913-original-six-p-crossed-Robert-coefficients.md) 第60、67行将原两标签放在两对交叉系数。对该同一有效输入，(b_{h,1},b_{h′,2})=(0,0) 或 (b_{h,2},b_{h′,1})=(0,0)。[R1925 (1)–(4)、§5](../results/R1925-original-first-crossed-coefficient-and-exact-central-vanishing.md) 第33、38、176行分别证明 b_{h,1}=0、原正标签重数 r_+>0 当且仅当 b_{h′,2}=0、原负标签重数 r_->0 当且仅当 L(f_-χ_{−p},2)=0 当且仅当 b_{h,2}=0。最后一个条件并蕴含 b_{h′,1}=0。[R1930 (3)](../results/R1930-original-lowest-weight-CM-endpoint-and-second-digit.md) 第47行对原 k=1 给 b_{h′,2}=0 当且仅当 v_*(J_{p,1})≥2。合并得原必要条件
\[
 \boxed{\quad (1912.1)\text{ 及原活跃块假设}\ \Longrightarrow\ 
       [v_*(J_{p,1})\ge2\ \text{或}\ L(f_-\chi_{-p},2)=0].\quad}
\]
此处 f_-=AI_{K/Q}(ψ₀³κ₄⁻¹) 是固定有理权四、级108、平凡中央角色的新形式。其未扭根号为负，p处真二次扭后为正，见 [R1918 (1918.2)](../results/R1918-original-CM-parity-integral-Coleman-depth-and-third-digit.md) 第31行。[R1922 (1)](../results/R1922-original-fixed-weight-four-prime-twist-density-and-negative-class-exclusion.md) 第17–21行对 p≡11、23 (mod 24) 两类各给正自然密度素数集，其负标签中央值非零。因此负标签的中央零并非由函数方程自动给出；也未证全部充分大 p 的非零。在这两组内，上列浅分支的必要条件只剩 v_*(J_{p,1})≥2。

## 截至 R1975 的两种四元数标记

同取 N=p+1，H=H_{3p}，a=1+N/2，α=χ^a，E₀:y²=x³+1，E₄:y²=x³+4。两处均保原素位。R1965 对全部 p>37、p≡11 (mod 12) 证明 E₄^{(−p)} 的解析与算术秩一；对 R1961 的原充分大 p 范围还给真实 t=dim Sel_p=1 及低曲线 Sha[p]=0。

* [R1963 (T1)–(T2)](../results/R1963-original-quaternionic-period-length-and-additive-prime-converse.md) 的权二四元数整周期为 𝒫=Σ_b G(y_b)，满足 2v_λ(𝒫)=length_W e_{α⁻¹}Sha(E₀/H)[p^∞]。[R1959 (1)](../results/R1959-original-dual-Selmer-line-and-low-weight-quadratic-twist.md) 给同槽的模 p 维数 2z+1−t=2z，其中 z 是低曲线 p-Selmer 在 p 的严格核维数。[R1973 总结、§1](../results/R1973-original-elliptic-Selmer-tower-and-single-strict-parameter.md) 给 d=0⇔z=0，[R1975 §§1–3](../results/R1975-original-integral-strict-specializations-and-wild-Sha-length.md) 比较同一整严格群的特化。因而 d>0⇔𝒫≡0 mod λ，涉及的是 E₀/H 的 α⁻¹ 槽。
* [R1967 (1)、(8)–(10)](../results/R1967-original-positive-Robert-class-and-fixed-weight-four-period.md) 的权四四元数周期为不同的 𝒫₂。其正 Robert 条件 b_{h′,2}=0⇔r_+>0⇔e_{χ^{−a−1}}Sha(E₄/H)[p]≠0，该最后一项的维数为 2⌈r_+/2⌉。(10) 中另一个 E₀/H 的真实槽是 e_α，其 Sha[p] 维数为 2⌊r_+/2⌋。它是 α 槽，低权 𝒫 用的却是 α⁻¹。两条周期都按 D=Q√−p 的理想类加总，但模 λ 的权二切向与权四除 Hasse 导数平方用的原始函数不同。包含共轭对的 CM Weil/Cassels 配对同时共轭系数并反转群元，不能只反转角色把这里的两个有限群识别。
* [R1957 (Main)](../results/R1957-original-integral-Sha-descent-and-Weber-half-index-Euler-criterion.md) 的半指标取单位是 v_*(J_{p,1})=1 的充分条件。单独半指标为零不推出 v_*(J_{p,1})≥2。[R1959 (1) 后](../results/R1959-original-dual-Selmer-line-and-low-weight-quadratic-twist.md) 明确区分对偶槽非零所迫的 Weber 全局点可除与正 Robert 系数零。

据这些已登记的式子，上述浅三次必要析取的正标签尚不能改成低权 d>0。这里也没有给反例证明不同槽的零性永不相关。尤不能把低权 d>0 作为任一异常有理 j、任一个所谓深度>1输入或 O1/O4 全部输入的必要条件。O1 的同一个 δ 仍须同时满足所有真实输入 N_i+δD_i=0，含 D_i=0 时的 N_i=0。O4 仍须在原极像 E_M 上对完整总行检验末行独立；真实尖、CM 相位、临界及双上尾、正 p 补、非主理想格等原约束不能由单个固定 CM 槽代替。
