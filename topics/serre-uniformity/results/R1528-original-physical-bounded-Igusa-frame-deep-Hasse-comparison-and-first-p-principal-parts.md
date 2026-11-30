# R1528　原物理有界 Igusa 生成元、深 raw Hasse 比较与首 p 的 PS 主部

2026-11-30。Astra-serre-24b8836b-20261126；global_route。**已证明下列同一物理有界代表的整比较、原节点精度与 PS 原函数首 p 主部。** 全文纸证，未执行数学程序。

本篇保持 R1200 的源、靶及 Weil 槽，采用 R1488 的实际物理 strict Cartier 典型化。新输入不是另选一个模 p 的 Hasse 根：它从原 finite-flat Cartier character 的唯一次数小于 p 的代表得到。该代表在普通分支上的方程可到模 p² 精确识别为字面物理 Hasse Kummer 方程；在原 full SS raw 环里还有远深于当前 Picard 窗口的比较。指定 pointed Poincaré 代表与这个有界代表的差仍保留。原全部 Ω、fixed-P 共链的 old u_N、实际 u_N+9v_N/4 和饱和 I/pI 非包含并未因此闭合。

## 1. 原物理坐标与两同源

固定
$$
p=12g-1>37,\qquad d=p-1,\qquad m=d/2,\qquad
k=(p+1)/6,\qquad n=k-1,\qquad e=p^2-1.
\tag{1528.1}
$$
取原满六 fine 覆盖上的两个实际短 Weierstrass 椭圆方案及原同源
$$
\phi:\mathcal E_-\longrightarrow\mathcal E_+,\qquad
\psi=\phi^\vee:\mathcal E_+\longrightarrow\mathcal E_-.
$$
物理微分为 ω±=dX±/(2Y±)，并记
$$
\phi^*\omega_+=\lambda\omega_-,
\qquad \psi^*\omega_-=x\omega_+,\qquad \lambda x=p.
\tag{1528.2}
$$
原 ordinary V 分支是 φ mod p 为 Verschiebung、ψ mod p 为相对 Frobenius 的分支；在这个普通形式开上 λ 为单位。

对两个物理参数 T±=−X±/Y±，用 R1488 的同一整 strict 典型化
$$
T_\pm=\kappa_\pm(S_\pm),\qquad
\ell_\pm(S)=S+\frac{H_\pm}{p}S^p+
                 \frac{H_{p^2,\pm}}{p^2}S^{p^2}+\cdots.
\tag{1528.3}
$$
这里 H± 是字面整数多项式
$$
H_\pm=[X^{p-1}](X^3+\mathfrak a_\pm X+\mathfrak b_\pm)^m;
$$
所有靶系数均沿原真实靶映射拉回。坐标 strict 性意味着 (1528.2) 的 λ、x 不变。一般物理族的高 Hazewinkel 参数没有被归零。

令 Q 是原 ker φ 生成元，P 是同一满 p 标记中的另一点。写
$$
q=S_-(Q),\qquad r_\ker=S_+(\phi(P)),\qquad
\zeta_p=e_p(P,Q).
\tag{1528.4}
$$
因典型 log 只含 p 次幂，每个 Teichmüller 标量 â 的乘法准确为 S↦âS。于是 ker ψ 的全部根是 0 和 â r_ker。

## 2. 原 Weierstrass 除法与整 character 系数

在实际 SS raw 完备环上，φ、ψ 在闭 SS 点均是次数 p 的纯不可分同源，故两个形式幂级数的 Weierstrass 次数准确为 p。Weierstrass preparation 给
$$
\psi(S)=K(S)\,\mathcal U(S),\qquad
K(S)=S^p-r_\ker^dS,\qquad
\mathcal U(S)=\sum_{j\ge0}U_jS^j,\quad U_0\in R^\times.
\tag{1528.5}
$$
K 的认定不是只在闭点的根比较：泛纤维上它包含真实的全部 p 个根；两边 monic、次数相等，而原基环 p-无挠，所以整个 Weierstrass 多项式相同。K 的系数按原循环子群下降，U_j 亦在同一节点基环中。源侧同样有
$$
\phi(S)=(S^p-q^dS)\mathcal V(S),\qquad V_0\in R^\times,
\qquad \lambda=-q^dV_0,\quad x=-r_\ker^dU_0.
\tag{1528.6}
$$

原 Cartier character χ_Q:ker ψ→μ_p 满足 χ_Q(φ(P))=ζ_p。它在有限平坦 Hopf 代数中有唯一 degree<p 代表
$$
\chi_Q^{\rm bnd}(S)=1+\sum_{j=1}^{p-1}\mathfrak g_j(S/r_\ker)^j,\qquad
\mathfrak g_j=\frac1{p-1}
 \sum_{a\in\mathbf F_p^\times}(\zeta_p^a-1)\widehat a^{-j}.
\tag{1528.7}
$$
其整性来自实际 Hopf 代数及 monic 除法，再由泛纖維插值识别显示系数；不是径向估值猜测。记
$$
a_{\rm bnd}=\mathfrak g_1/r_\ker,\qquad
\kappa_{\rm cyc}=\mathfrak g_1^d/p.
\tag{1528.8}
$$
ζ_p↦ζ_p^a 把 g₁ 乘 â，所以 κ_cyc∈Z_p×；首 ζ_p−1 项给 κ_cyc≡−1 mod p。

P 改成 aP+bQ 时，r_ker 与 g₁ 同乘 â，因此 a_bnd 不依赖这个辅助 P。Q 的 Teichmüller 重标则将 a_bnd 同乘该标量。这是原 Cartier–Weil 的实际生成元，保持 R1200 的 ± 商 u=a_I²。

由 (1528.2)、(1528.6)、(1528.8) 严格得
$$
\boxed{\quad a_{\rm bnd}^{\,d}=-\kappa_{\rm cyc}\lambda U_0.\quad}
\tag{1528.9}
$$
原 raw 正则环中 a_bnd/q 的 d 次幂为单位。该分式与其逆均整于 raw 的分式域，normality 给
$$
a_{\rm bnd}/q\in R_{\rm full}^\times.
\tag{1528.10}
$$
这也可由原零 section 的整个理想与 RN.2 核准。

## 3. 带完整对侧项的 Hasse 恒等式

令 C_p=[S^p]ψ(S)；这里 C_p 是同源系数，不是先前的二项式 carry polynomial。R1488.12 给
$$
pC_p=xH_+-x^pH_-.
$$
乘 λ 并在原 p-无挠环中消去共同 p，得
$$
\lambda C_p=H_+-x^dH_-.
\tag{1528.11}
$$
(1528.5) 又给 C_p=U_0-r_ker^dU_d。代入 x=−r_ker^dU_0，得到原完整节点上的精确式
$$
\boxed{\quad
a_{\rm bnd}^{\,d}
=-\kappa_{\rm cyc}(H_+-x^dH_-)
+\kappa_{\rm cyc}p\,U_d/U_0.
\quad}
\tag{1528.12}
$$
U₀ 已在 §2 证明为单位。没有从 ordinary 上的倒数外推整性。

在 ordinary V 形式开上，r_ker^d∈pR；ψ mod p 是 S^p 的级数，K mod p=S^p。因此 U mod p 也只含 S^p 的幂，U_d∈pR。又 x^d∈p^dR⊂p²R，所以
$$
\boxed{\quad a_{\rm bnd}^{\,d}\equiv-\kappa_{\rm cyc}H_+
       \pmod {p^2}.\quad}
\tag{1528.13}
$$
原 finite étale 的 ker φ 生成元层在这个 ordinary 开上因此与
$$
A^d=-\kappa_{\rm cyc}H_+
\tag{1528.14}
$$
的同一个 Kummer 层模 p² 同构：映射由 a_bnd 给出，约化是 R1200 的 canonical Igusa 映射，两侧均 finite étale、degree p−1，故同构由其约化唯一提升。固定 Weil 根后 connected P 的恢复和原有限标记一起运输。取 ± 商即 u_bnd=a_bnd²、u_bnd^m=−κ_cyc H_+ mod p²。

这一步只使用实际 ordinary canonical connected subgroup 及其 Cartier dual 的生成元层；没有把 ordinary 分裂延到 SS。SS 的完整式仍是 (1528.12)。

## 4. 圆分常数的明确首 p 位

令
$$
W_p=((p-1)!+1)/p.
$$
则
$$
\boxed{\quad
\kappa_{\rm cyc}\equiv(p-1)!
=-1+pW_p\pmod {p^2}.
\quad}
\tag{1528.15}
$$
这里可直接用 R1516 的 Artin–Hasse 特化证明，避免另引未核的 Gauss-sum 规范。

在 AH strict 坐标 t 中，
$$
E_p(t)=\exp\!\left(\sum_{\nu\ge0}t^{p^\nu}/p^\nu\right),
\qquad E_p(t_\zeta)=\zeta_p,
$$
且 [p] mod p=t^p。令 Q_\zeta=t_\zeta^d。该群的 [p] 的 t^p 系数由同源首行准确为 1−p^{p−1}。Teichmüller 等变和其余系数模 p 为零给
$$
0=p+(1-p^{p-1})Q_\zeta+p\,O(Q_\zeta^2),
\qquad Q_\zeta=-p\pmod {p^3}.
$$
此论证在整 p-series 上进行；不需要 log 在非零 torsion 上单射。

E_p 的 t^p 系数为
$$
e_p=\frac1{p!}+\frac1p=\frac{W_p}{(p-1)!}\equiv-W_p\pmod p.
$$
对 E_p(â tζ) 作同一个 Teichmüller 抽取，
$$
\mathfrak g_1/t_\zeta
=1+e_pQ_\zeta+O(p^2)
=1-pe_p\pmod {p^2}.
$$
故
$$
\mathfrak g_1^d/p
=(1-pe_p)^d Q_\zeta/p
\equiv-1-pe_p\equiv-1+pW_p.
$$

因此 (1528.13) 中的系数可在普通模 p² 读数写成 −(p−1)!。
下节的深 raw 比较始终使用 **精确 κ_cyc**，不把其 p² 截断混作任意更深精度的常数。若另把根归一到 A^d=H，须同步乘已知的整常数根；这里仍保持原 character，不作该换框。

## 5. 实际 p-典型同源使 U_d 深至 x^p

(1528.12) 的单位余项有比 ordinary 模 p 消失更强的整性：
$$
\boxed{\qquad U_d\in x^pR.\qquad}
\tag{1528.16}
$$
证明使用同一个实际 ψ 的整个 degree<p² 段。

因 ψ 与所有 Teichmüller 标量交换，写
$$
\psi(S)=xS+C_1S^p+
 \sum_{\ell=2}^{p}C_\ell S^{1+\ell d}+O(S^{p^2}),
\qquad C_1=C_p.
$$
从 ℓ_-(ψ)=xℓ_+(S) 的 degree 1+ℓd<p² 比较，
$$
C_\ell+\frac{H_-}{p}
 [S^{1+\ell d}]\psi(S)^p=0.
$$
在该提取中，p 个因子的下标之和为 ℓ−1∈[1,p−1]。每个多项系数均被 p 整除；没有“全部 p 个因子同为非零下标”的例外。逐 ℓ 归纳给
$$
C_\ell\in x^{p+1-\ell}R,\qquad
C_\ell\equiv
-H_-\frac{\binom p{\ell-1}}p
 x^{p+1-\ell}C_1^{\ell-1}
 \pmod {x^{p+2-\ell}}.
\tag{1528.17}
$$
最低 x 次只来自 ℓ−1 个 C₁ 因子。任一 C_i（i≥2）引入至少一个额外 x，以上归纳完全在整环中完成。

设 q_\psi=r_ker^d=−x/U₀。Weierstrass 除法逐项给
$$
U_d=\sum_{j=1}^{p-1}q_\psi^{j-1}C_{j+1}
       +q_\psi^{p-1}U_{pd}.
\tag{1528.18}
$$
这里先在下降的原 $\Gamma_0$ 节点 $R_0=W[[x,\lambda]]/(x\lambda-p)$ 作整除：$q_\psi=-x/U_0$、实际 strict 同源以及 $\mathcal U$ 的全部系数都从 $R_0$ 来。在 $R_0/(x)=k[[\lambda]]$ 的整个分量上，ψ 是相对 Frobenius 再接原短 Weierstrass 的线性缩放；R1488 的 strict 典型化与这两步相容，故
ψ(S)=δ S^p 于该整个分量，δ 是实际剩余单位。
在 R1516 的常判别式标记中它正是 δ=−ρ^{-1}。
所以 $\mathcal U=\delta$ 于 $R_0/(x)[[S]]$，从而 $U_{pd}\in xR_0$。再将这个整恒等式拉回 full level，得到 $U_{pd}\in xR$；没有先把 $r_\ker^d=0$ 的非约化拉回环取约化，也不是只在一个闭点消失。

(1528.17) 先给 U_d∈x^{p−1}。模 x^p，其首系数为
$$
-H_-U_0\sum_{j=1}^{p-1}
 (-1)^{j-1}\frac{\binom pj}{p}=0.
$$
最后严格等于零来自 (1−1)^p 及 p 为奇数。于是得到 (1528.16)。
这里未把整同源本身假定为只含 p 次幂的普通级数；只在实际 Frobenius 分量用了该事实。

## 6. 同一 full SS raw 环及原节点上的深比较

回到 R1021 的 raw 完备正则环，极大理想 𝔪 由原两个真实 level 参数生成。
两个物理 strict 坐标变换整且首导数为单位，不改变它们生成的极大理想。

由 (1528.6)，λ∈𝔪^d。实际 φ_typ 无 degree 2,…,p−1 项，所以
$$
r_\ker=\phi_{\rm typ}(S_-(P))\in\mathfrak m^p.
$$
再用 x=−r_ker^dU₀，
$$
x\in\mathfrak m^{pd}.
$$
因 p∈𝔪^e，(1528.12)、(1528.16) 给
$$
\boxed{\quad
a_{\rm bnd}^{\,d}+\kappa_{\rm cyc}H_+
 \in\mathfrak m^{\,N},\qquad N=p(p-1)^2.
\quad}
\tag{1528.19}
$$
首项 x^dH_- 已保；它给这里安全的 N。pU_d 的阶至少 e+p²d=p³−1。
不需要额外假设 literal H_- 的首 raw 阶。

现在只取与原 ordinary V 选择相容的 full node。按原 Edixhoven–Parent 图写
zw=varpi^t，raw 𝔪 的像包含在 (z)，且 q/z 为单位。后一条件恰是该 node 的 connected line ℓ 不包含实际 kernel 生成元 Q。
原 R1453 包取核 Sℓ；trace-zero Cartan 元 S 无 Fp 固定线，所以 Sℓ≠ℓ。
其全部 gSg^{-1} 运输也无固定线。因此这个条件覆盖原 connected-line 包的全部相关节点，非仅选一条有利的 ordinary 分支。

由 (1528.10)，a_bnd/z 是单位。故
$$
G_{\rm Kum}:=\frac{-\kappa_{\rm cyc}H_+}{a_{\rm bnd}^{\,d}}
\in1+z^{N-d}R_{\rm node},
\qquad N-d=p^3-2p^2+1.
\tag{1528.20}
$$
因 d 可逆，存在唯一 g_Kum∈1+z^{N-d}R_node，使 g_Kum^d=G_Kum。
于是 a_Kum=a_bnd g_Kum 是同一 node 上真实整的 Kummer frame，且
a_Kum^d=−κ_cyc H_+。这是指定 a_bnd 的唯一近单位比较，不是新任意首项。

此 unit 比在原固定-P 精度内没有节点留数。沿 RN.5–RN.8，用原整 dualizing Ω 的全部系数，
$$
v_\varpi\operatorname{Res}
 \left(\frac{(g_{\rm Kum}-1)^j}{j}\Omega\right)
\ge \frac{(N-d)j}{2}-e\,v_p(j).
$$
而
$$
\frac{N-d}{2}>M_{\rm raw}=2m^2+2e+2,\qquad
\frac{N-d}{2}>e
$$
对当前 p>37 均成立；更强地，
$
\frac{N-d}{2}-e>M_{\rm raw},
$
因为两边之差的两倍为 $p^3-9p^2+2p+2>0$。所有 j 的分母都已包含，原允许的一次除 p 后仍严格超过固定-P 精度。该结论只排这个指定深 unit 的误差；没有排 Poincaré off-kernel、CM twister 或 Ω 自己的首 p 系数。

一般对侧 node 若 q/z 不是单位，不能据 (1528.19) 反除 q；此时保完整 (1528.12)。原支持 CM 点可先在 R1486 的平滑满二物理模型上使用上述 frame 比；H 与 a^d 在短 Weierstrass 缩放下同权，所以 G_Kum 精确不变。随后仍把原 ram3、满层 node、两 CM frame 与实际 Ω 一起运输，不删除 R1442/46 的任何相对平凡化项。

## 7. 物理 frame 与所有标记的协变

若真实短框改为 T_\pm^{new}=c_\pm T_\pm、
ω_\pm^{new}=c_\pmω_\pm，R1488 给
$$
H_\pm^{new}=c_\pm^{1-p}H_\pm,\quad
x^{new}=(c_-/c_+)x,\quad
a_{\rm bnd}^{new}=a_{\rm bnd}/c_+.
$$
所以 (1528.12)、(1528.19) 的两边同乘 c_+^{1-p}。
U_d/U₀ 也同乘 c_+^{-d}。因此 Kummer 比 G_Kum 不变。

改变原 Weil 分支时，g₁ 与 r_ker 同步变化，κ_cyc 是同一个 Z_p 常数。
未把任何单支 γ₁、Moore c₀ 单独当成满 framing 不变量。
实际 σ 的 source/target Frobenius 基变、原 μ12 根及物理 Λ 因子仍沿 R1488/R1516 同时运输。新比较不是从残首式选一个任意 W 提升。

## 8. 原 pointed Poincaré 的首 p 差仍显式保留

在同一个物理 strict p-典型靶坐标 S 中，把 PF.4–6 的原指定提升记为 χ_Poi。
它和 χ_bnd 在同一 finite-flat 核上的限制相同，故有唯一整商
$$
\chi_{\rm Poi}(S)-\chi_{\rm bnd}(S)
=(S^p-r_\ker^dS)\mathcal H_Q(S).
$$
于是
$$
a_{\rm Poi}-a_{\rm bnd}=-r_\ker^d\mathcal H_Q(0).
\tag{1528.21}
$$
这里 H_Q 是把原物理 pointed frame 通过 κ_+ 真正运输后得到的商；不与旧 Honda 有界代表的商混同。

在 ordinary V 支，由 r_ker^d=−p/(λU₀) 及 (1528.9)，展开 d 次幂准确给
$$
\boxed{\quad
a_{\rm Poi}^{\,d}
\equiv-\kappa_{\rm cyc}H_+
-p\,\frac{\overline{\mathcal H_Q(0)}}{a_I}
\pmod {p^2}.
\quad}
\tag{1528.22}
$$
最后分式只在余域普通开中读取，再乘 p；其提升无关。
同样
$$
u_{\rm Poi}
=u_{\rm bnd}(1+p\epsilon_Q)\pmod {p^2},\qquad
\epsilon_Q=\frac{2\overline{\mathcal H_Q(0)}}{a_Ih_+}.
\tag{1528.23}
$$
κ_cyc 的深比较没有控制 H_Q。PF.7、PF.13–14 已将这个指定 a_Poi 表为同一有限 Miller/chord 或 division-polynomial 式；它不是允许任选为零的参数。

任何把 u_Poi 改写为 u_bnd 的原微分、primitive、line frame、overlap 都须按 (1528.23) 同时变换。例如对同一已指定函数 T/A，
$$
f_{\rm Poi}=(1-p\epsilon_Q)f_{\rm bnd},\qquad
df_{\rm Poi}=df_{\rm bnd}
-p\,d(\epsilon_Q f_{\rm bnd})\pmod {p^2}.
\tag{1528.24}
$$
局部 exact 不使这个有极 primitive 的全 Čech 类自动为零。也没有从椭圆 Poincaré line 的 frame coboundary 跳到 modular 固定点差 P=(p−1)D₀ 的全 Picard 类。

## 9. 同一 literal Hasse lift 的原 PS 微分缺陷

在原 b 模型的 r(b)=1−b³≠0 普通开，令 H(b) 是目标短 Weierstrass 的字面整数 Hasse 多项式。沿 (1528.14) 取
$$
c_0=-\kappa_{\rm cyc},\qquad
u^m=c_0H,\qquad
\mathcal A=H/r^k.
\tag{1528.25}
$$
这是 §3、§6 已与实际 bounded frame 比较的指定 Kummer 模型。其约化准确为 R1206 的
A=bQ(b³)、h=r^kA、u_I^m=h。c₀ 仍保精确常数，不在更深精度中截断。

令
$$
\mathscr D=r\partial_b^2-4b^2\partial_b-\frac94b,\qquad
\mathcal E=\mathscr D\mathcal A/p.
\tag{1528.26}
$$
R1206 的原 Jacobi 式 D A=0 给 E 整于 r 可逆的基环；它由字面 H 决定。
对同一给定整函数 \widetilde T，定义
$$
f_{\widetilde T}=\frac r u
 \left(\frac{\widetilde T}{\mathcal A}\right)'.
$$
直接展开 u'/u=(k r'/r+A'/A)/m，严格得
$$
\boxed{
df_{\widetilde T}
=\frac1{u\mathcal A}
\left[
\mathscr D\widetilde T
+p\left\{
-\frac{\mathcal E}{\mathcal A}\widetilde T
+\frac1m\left(b^2-r\frac{\mathcal A'}{\mathcal A}\right)
 \left(\widetilde T'-\frac{\mathcal A'}{\mathcal A}\widetilde T\right)
\right\}
\right]db.
}
\tag{1528.27}
$$
本式为该 Kummer 函数域中的整有理恒等式，非仅模 p。
系数等式用的正是
2+1/m=p/m、2k+1=(p+4)/3。
因此它保留原 R1206 返回在首 p 层的全部算子误差。若 T 另含实际 pT₁，须把它完整代入，不能以此改用任意 lift。

## 10. 每个内部 SS 的全部三个负槽

令 s 是字面 H 在一个原内部 SS 剩余点上的 Hensel 零，r_s≠0，且
a₁=𝒜'(s) 为单位。这个 s 仅用于写 Laurent 展开；不是原 Honda–CM 段的未分歧点 b₀，更没有将 H(b₀)/p 设零。沿原实际段读取时仍代 R1516 的真实 base map。

设所有下式均在 s 处取值。负主部恰为
$$
\boxed{\quad
f_{\widetilde T}
=\alpha_s u^{-p}+p\,\beta_s u^{-m-1}
 +\gamma_su^{-1}+O(u^{m-1}).
\quad}
\tag{1528.28}
$$
三个系数完全明确：
$$
\alpha_s=-c_0^2r_s^{2k+1}a_1\widetilde T(s),
$$
$$
\beta_s=c_0r_s^k\widetilde T(s)
 \left(s^2-\frac{\mathcal E(s)}{a_1}\right),
\tag{1528.29}
$$
$$
\gamma_s=
\frac{\mathscr D\widetilde T(s)}{2a_1}
+p\left[
-\frac{\mathcal E(s)\widetilde T'(s)}{2a_1^2}
+\frac{\widetilde T(s)}{2a_1^2}
 \left(\frac{\mathcal E(s)\mathcal A''(s)}{a_1}
                -\mathcal E'(s)\right)
+\frac{s\widetilde T(s)}{a_1}
\right].
\tag{1528.30}
$$

证明可在 z=b−s 中逐项完成。写
A=a₁z+a₂z²+a₃z³+…、H=h₁z+h₂z²+h₃z³+…。
因 T/A 的导数没有 z^{-1} 项，乘 r 后只需 z^{-2},z^{-1},z⁰。
又
$$
z^{-1}=h_1/H+h_2/h_1+
 (h_3/h_1^2-h_2^2/h_1^3)H+\cdots,
$$
$$
z^{-2}=h_1^2/H^2+2h_2/H+
 2h_3/h_1-h_2^2/h_1^2+\cdots.
$$
代 H=u^m/c₀ 即得三种负指数。
中槽使用
$$
r\mathcal A''+(2k+1)r'\mathcal A'
=p(\mathcal E-s^2a_1)\quad\text{于 }s.
$$
末槽再用 D A=pE 及其一次导数；保留整数 2k+1=(p+4)/3，得到 (1528.30)。
约化时 c₀≡1、−m≡1/2，恢复 R1206 的原最高与简单主部。

因而真正首 p 微分是
$$
df_{\widetilde T}
=-p\alpha_su^{-p-1}du
-p(m+1)\beta_su^{-m-2}du
-\gamma_su^{-2}du+O(u^{m-2})du.
\tag{1528.31}
$$
尤其 −pα_su^{-p-1}du 完整留下；中间 u^{-m-1} 槽在模 p 消失，但其首 p 值一般并未消失。
本篇没有以 Cartier 杀掉模 p 原函数的高极为理由删去它们。

## 11. 实际用途和仍需读取的原总类

现在，原 ordinary target 的有界 Cartier 生成元、字面物理 Hasse lift 和首 p 的 PS principal parts 已在同一标记与同一物理 frame 中比较。
(1528.19)–(1528.20) 允许在指定窗口内运输这个 canonical bounded frame；(1528.21)–(1528.24) 则保留原 pointed frame 的实际差。
两者不能互相替代。

还须证明 actual Ω 的普通首 p 分子及其各 SS、三个支持 CM、cusp、twister 的补偿在同一个总 Čech–de Rham 复形中拼接。
本篇未从各盘的 old 维一推出一个全局 holomorphic T₁，也未将 R1473 的 u_N+9v_N/4 取零。
R1477/R1511 已定的 top v_N 与 actual CM H(b₀)/p、b₁、Λ₀继续保持。
I/pI 与其 ambient 模 p 像仍严格区分，inactive 块和全部原有限域参数均未删。

本篇的明确新行可直接代回这些原共链：用 (1528.27) 及 (1528.28)–(1528.31) 保留字面 first-p 几何源，再用 (1528.24) 加回指定 Poincaré 差；不能只保其中一个有利残数宣布非零。

### 原来源与独立窄核

- R1200 §§1–3：原 Cartier–Weil character、V/F 方向与 canonical a_I、u_I。
- R1206 §§1–3：同一 D、A、PS 原函数及完整 p 阶主部。
- R1488 §§1–7：字面 H 的 formal-log p 槽、整 strict Cartier 典型化、真实 isogeny 首行与物理缩放。
- R1491 §§4、6：原 Teich 核及保持精度的整形式读取。
- R1516 §§1–5：整个实际 Frobenius 分量、δ 相位、两物理 Hasse 的整关系、真实节点与 Artin–Hasse 特化。
- [原 raw/node 来源注 RN.1–8](../notes/2026-11-30-original-raw-Cartier-coefficient-and-node-residue-bound.md)：finite-flat monic 代表、真实 regular raw 环、EP 的 π=xw/y=vx 图及完整 dualizing/log 留数界；原作者定位为 Edixhoven–Parent 2021 §2.2.1，pp.239–240。
- R1453 §§1–3：原 connected line 与核 Sℓ 的双索引，完整 level 运输。
- [原 pointed Poincaré 注 PF.1–14](../notes/2026-11-30-original-pointed-Poincare-lift-and-raw-parameter-transport.md)：指定刚化、真实 off-kernel 商及全部 Miller/GM 项。
- O2 独立窄核通过：ordinary 有界式及其正负号、κ_cyc 的 AH 首 p 位、x-adic 递推及二项首项抵消、raw/node 指数与反除条件；三个负槽亦已按完整 Laurent 式独立逐项核准。

没有数学程序执行。原主命题与指定 whole-MW 非包含仍开放。
