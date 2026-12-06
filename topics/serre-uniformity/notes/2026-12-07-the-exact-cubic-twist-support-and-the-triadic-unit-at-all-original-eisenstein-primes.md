# 原三次扭在所有分子素的精确支撑及三进单位检验

设 $E/\mathbf Q$ 非 CM、$p>37$、原非裂 Cartan 二次域是 $M=\mathbf Q(\sqrt{-3})$，且 $J=j(E)=m/n$ 既约，$n>0$。不限制 $v_3(p+1)$、分子支撑或分母大小。固定 R21 的全局 CM 取向，写
$$ \lambda_{\rm lin}=\psi c(\gamma)\nu_4,\qquad c(x)=\psi_{x^4}/\psi,\qquad U=4\gamma\in\mathbf Q^\times/\mathbf Q^{\times3}. $$
$\psi$ 是 $y^2=x^3+1$ 的实际角色，$\gamma=b^2$ 是同一个有理 cubic twist，$\nu_4$ 阶整除四。则
$$ \{q\ne3:v_q(U)\not\equiv0\bmod3\}
 =\{q\ne3:q\mid m,\ 3\nmid v_qm\}. \tag{1} $$
若原三处没有三阶射影惯性，则 $U_3=[4]$。尤其若右边所有素数都 $\equiv\pm1\bmod9$，原点必有真实野三惯性。此时 $J-1728=-3w^2$ 于 $\mathbf Q_3$，且 $v=w/24$ 满足
$$ \operatorname{unit}_3\left((1-v)/(1+v)\right)\not\equiv\pm1\bmod9 . \tag{2} $$
这里 $\operatorname{unit}_3(x)=3^{-v_3x}x$。没有一个普通素需要预选，原 $p$ 若在分子中也按 (1) 精确处理。

对 $q\ge5,q\ne p$，$\psi$ 好，投影到 $3$ 部不见 $\nu_4$；若 $v_qJ>0$，真判断是 $\delta_{\min}\equiv-v_qJ\bmod3$，特征至少五的好化指数 $12/(12,\delta_{\min})$。若 $v_qJ=0$，好化自同构至多四，若为极点，Tate 惯性仅标量。$p$ 处用 R294 两个实际 Raynaud 指数比较得到 $v_p\gamma\equiv v_pJ\bmod3$，参见[最高三层稿 §一](2026-12-07-the-top-cubic-rotation-and-mordell-descent-at-every-eisenstein-residual-prime.md)；不需要 $3\parallel p+1$。二处 $y^2=x^3+16$ 是 $\psi c(2)$ 的好模型，所以原三次惯性角色正是 $c(4\gamma)$。$3\nmid v_2 J$ 且非极点时缩放判别式强制惯性含三；$3\mid v_2J$ 时 $J$ 为二进立方，真三挠四条线的三分拆域为 $M_2(\sqrt[3]J)=M_2$，排几何三阶惯性。因二进有理单位全为立方，这给出 (1) 的二位。

三处 $\psi$ 的惯性无三，因 $A_1[2]$ 在 $M$ 全有理。若原三惯性平，$c(\gamma)|_{M_3}$ 未歧反圆分所以平凡。否则同一野 $C_3$ 的全分解群共轭符号既是原 Cartan 商又是二挠号，于是 $J-1728=-3w^2$，R2036 B 的同惯性 Cardano 计算给 $\langle\gamma\rangle_3=\langle(1-v)/(1+v)\rangle_3$。现在若 (1) 的全部素数均 $\pm1\bmod9$，则 $U$ 的三进单位部分必为立方，不论三的赋值如何。三惯性平时这与 $U_3=[4]$ 矛盾；非平时 $\gamma=U/4$ 的单位部分必为非立方，给 (2)。

**一个原三进方类为 $[-3]$ 的整支。** 任取正奇无立方因子 $a$，每个 $q\mid a$ 都 $\equiv\pm1\bmod9$，允许任意多且任意大。于是 $a$ 为三进立方。取整数 $u$ 使 $a u^3$ 足够三进接近 $1-9^2$；这样的整数构成非空开进程，因为 $(1-9^2)/a$ 为三进立方。对
$$ J=1728a u^3, $$
式 (1) 的全部素数均满足条件。但 $1-au^3$ 是 $v_3(v)=2$ 的平方（平方根在 $9$ 邻域，开条件），所以 $[J-1728]_3=[-3]$，$1\pm v\equiv1\bmod9$。这违反 (2)，对所有原 $p>37$ 排除 $K=M$。只对族中的非 CM 成员主张异常像排除。分母任意时，主判据 (1)–(2) 仍逐点成立；这里给的整数族仅用于区分已付范围。

R2052 §4.3 的已付空指定素集已覆盖 $p\equiv11\bmod12$、$a$ 奇、$p\nmid a$、当地平方类 $[3]$ 的一段，不能从该段重复计数。R2036 在平方分母且受限根基 $R\le p^{1-\varepsilon}$ 下有三进 Cardano 与六方向平均。本段 $[-3]$ 例的根基完全无界，且不依任何固定 $7$、$13$ 的 ordinary 定向。在 $p\equiv5\bmod12$ 正侧平方分母的实际二进限制可能早已排除看似合适的残类；未以这些空残类证明本判据的扩围。它只迫真支撑中的三进非立方，不保证存在某枚绝对有界的普通素。