# R1172 — 固定 Heegner 点的指定剩余特征是单边 CM 域里的普通 Miller 范数

令 $K=\mathbf Q(i)$、$E=E_{137}$。取[R1168 的固定曲线全阶支撑定理](R1168-fixed-curve-heegner-points-and-faithful-residual-support.md)所构造的真正 $P=P_p\in E(H)$，此处 $H=H_{2p}$ 是 $2p$ 环类域。以下对每个充分大的分裂好素数及每个这样的点成立。其实第一至第三部分可取任意 $P\in E(H)$，在写值时适当移动该点的除子。记 $n=p-1$，定向两个 CM 系数使 $a,b:G_K\to\mathbf F_p^\times$ 分别给 $E[\pi],E[\bar\pi]$ 上的作用；$\bar\chi=a/b$。考察负权二邻曲所需的那个**指定**点类
$$
 z=e_{\bar\chi^{-1}}e_{\bar\pi}(P\bmod p)\in E(H)/pE(H).
$$
$e_{\bar\pi}$ 是 $\mathcal O_K/p$ 中投到 $E[\bar\pi]$ 坐标的幂等元。这里只用先前有界旧迹之后的 $P$，没有将旧射线域上的任意点误当 $H$-点。

## 1. 一个无特征权的域范数

令 $A=K(E[\pi])$、$B=K(E[\bar\pi])$、$L=K(E[p])$。在 $\pi$ 处的普通惯性像包含且等于 $(\mathbf F_p^\times,1)$，共轭处则为 $(1,\mathbf F_p^\times)$；良好普通的 CM 分解将 formal 特征写作 cyclotomic 乘不分歧单位，另一个为不分歧。因此 $G=\operatorname{Gal}(L/K)=(\mathbf F_p^\times)^2$，$L=AB$，$H$ 对应 $a/b$ 的核。设 $\sigma_t\in\operatorname{Gal}(H/K)$ 满足 $\bar\chi(\sigma_t)=t$。

取 $0\ne T\in E[\pi]$，并以 $K$-有理 Néron 局部参数在原点的首系数 $1$ 规范函数 $f_T$，其除子为 $p(T)-p(O)$。对 $P$ 所代表的次数零除子 $D_P$ 取互素支撑。定义
$$
 U=N_{L/B}\big(f_T(D_P)\big)\quad\text{in } B^\times/B^{\times p}.
 \tag{1}
$$
则有
$$
 U\ne 1\quad\Longleftrightarrow\quad z\ne0,\qquad
 hU=U^{\,b(h)}\quad(h\in\operatorname{Gal}(B/K)).
 \tag{2}
$$
更换 $T$ 为 $[t]T$ 把此类换成其 $t$ 次幂。

具体证明如下。以乘法记号写 Tate 配对
$\langle T,Q\rangle_L=f_T(D_Q)\bmod L^{\times p}$。它是 $Q$ 的 Kummer 余圈与 $T$ 作 Weil 配对之后的乘法 Kummer 类。确实令 $pR=Q$，选 $\mathrm{div}(g)=D_Q-pD_R$；Weil 互反给 $g((T)-(O))f_T(D_R)$ 为该值的 $p$ 次根，比较 Galois 作用所得根之商恰是 Weil 配对（另一互反规范统一取逆）。移动支撑只改变 $p$ 次幂。故该配对双线性、Galois 等变。群 $G_{L}$ 在 $E[p]$ 上平凡，且 $\mu_p\subset L$。在 $E[\bar\pi]$ 坐标，非零 $T$ 给 $E[\bar\pi]\simeq\mu_p$；在 $E[\pi]$ 坐标给零配对。因点 Kummer 映射单射，这个配对对选定坐标单射。

$\operatorname{Gal}(L/B)=\{(t,1)\}$ 在 $T,P$ 上分别作 $tT,\sigma_t P$。所以 (1) 在 $L^\times/L^{\times p}$ 的像为
$$
 \prod_{t\ne0}\langle [t]T,\sigma_tP\rangle_L
 =\left\langle T,\sum_{t\ne0}[t]\sigma_t P\right\rangle_L
 =\langle T,n\,e_{\bar\chi^{-1}}P\rangle_L.
 \tag{3}
$$
在最后一个等式中按通常 $e_\eta=n^{-1}\sum_t\eta(\sigma_t)^{-1}\sigma_t$ 约定。群 $E(H)/p\to E(L)/p$ 因相对次数素于 $p$ 单射，$B^\times/B^{\times p}\to L^\times/L^{\times p}$ 同样单射，$n$ 为单位，故得所述等价。(1) 在 $h=(1,s)$ 下的动作由 (3) 可见：$T$ 固定，而 $e_{\bar\chi^{-1}}P$ 乘 $s$。双线性即给 (2)。

对真实全阶非挠 Heegner 点，可选择任何固定非挠 $R\in E(\mathbf Q)$ 和
$D_P=(P+R)-(R)$。该除子与上述所有 Miller 除子在特征零不相交：$P\notin E(K)$（其忠实复投影非零），$P+R\ne O$，且非零 $E[\pi]$ 生成元不在 $H$。甚至分母在 (1) 中自行成为 $p$ 次幂。令
$$
 \operatorname{div}(g_\pi)=
 \sum_{0\ne S\in E[\pi]}(S)-n(O),
$$
同样取首系数一。核点之和为零，故除子主，Galois 不变性给 $g_\pi\in K(E)$。由除子与首系数比较，
$$
 \prod_{S\in E[\pi]\setminus0} f_S=g_\pi^p,\qquad
 N_{L/B}(f_T(R))=g_\pi(R)^p .
$$
于是只需保留普通乘积 $\prod_{t\ne0}f_{tT}(\sigma_tP+R)$。此处每个 $t$ 是点 $T$ 的真正 Galois 转动；没有在前面给高的点组合加 $t$ 倍系数。

## 2. 理想与可检测的局部位置

在 $B$ 的**每一个**有限位 $w$，$\operatorname{ord}_w U=0\bmod p$。对 $L$ 上好约化的局部环 $\mathcal O_v$，点 $P$ 由 properness 延为整截面，$[p]^{-1}P$ 是 fppf Kummer 扭子。整截面 $T\in E[p](\mathcal O_v)$ 通过整模型的 Weil 配对给 $E[p]\to\mu_p$。故其推前在 $H^1_{\rm fppf}(\mathcal O_v,\mu_p)=\mathcal O_v^\times/\mathcal O_v^{\times p}$，包括 $v\mid p$。在两个固定加性潜在良好约化素数的每一处，可先作固定次数的潜在良好扩张；其与当前局部域的合成相对次数整除一个固定数，对大 $p$ 为单位。扩张后的估值同样是 $p$ 倍，下降仍是 $p$ 倍。场范数把这些估值以剩余次数求和，结论由此成立。因而 $(U)$ 的理想指数不能自己给 (2) 的横向非零；$U$ 给的是实际的 virtual unit，其 $p$ 次根理想类及真单位都可能有贡献。

把 $z$ 的通常点 Kummer 类按 $\bar\chi$ 扭后下降到
$$
 c_P\in H^1(K,\mathbf F_p(a)).
 \tag{4}
$$
这是因 $\mathbf F_p(b)\otimes\mathbf F_p(\bar\chi)=\mathbf F_p(a)$，且 $H/K$ 次数素于 $p$，限制给不变子空间同构。于是 (4) 非零恰为 (2) 的条件。对于任意良好素理想 $\mathfrak l\nmid p$，它未分歧，唯有 $a(\operatorname{Frob}_{\mathfrak l})=1$ 才可能局部非零，因为未分歧一阶群为 $\mathbf F_p(a)/(\operatorname{Frob}_{\mathfrak l}-1)$。这要求 $\mathfrak l$ 在**另一侧** $A/K$ 完全分裂。任意固定好 $\mathfrak l$ 仅能检测有限多个 $p$，由通常 CM Frobenius 值 $\psi(\mathfrak l)-1$ 是固定非零代数整数可见。

## 3. 惰性辅助素数上完整的标量检验与准确密度

取 $q\nmid 2\cdot137p$ 在 $K$ 惰性，且 $q\equiv-1\bmod p$。因为 $a_q(E)=0$，在 $K$ 的素理想 $(q)$ 处算术 Frobenius 对整个 $E[p]$ 作用为 $[-q]=1$。此素理想在 $L/K$ 完全分裂，剩余域为 $\mathbf F_{q^2}$。在一个素位按 $p$ 次幂去掉 (1) 的整 $p$ 倍估值，取约化 $\widetilde U\in\mathbf F_{q^2}^\times$；等价地在无零极点的素数直接用 (1) 的乘积。定义
$$
 \mathscr T_q=\widetilde U^{(q^2-1)/p}\in\mu_p(\mathbf F_{q^2}).
 \tag{5}
$$
改变局部参数不影响 (5)，换上方素位或 $T$ 只取非零标量次幂。因此是否为一是内在的。Tate 配对和良好约化相容，(5) 非一等价于 (4) 在 $K_{(q)}$ 的局部化非零。

若 $z=0$，所有 (5) 均为一。若 $z\ne0$，在上述有理 $q$ 中使 (5) 非一的**相对 Dirichlet 密度恰 $1-1/p$**；对任一预指定 $j\ge1$，把射线改成 $q\equiv-1\bmod p^j$ 后同样成立。证明时也解释何以从 $K$ 上的 Chebotarev 可下降到这些特定的有理惰性素数。

$c_P$ 在 $L$ 上的限制是非零同态，截出一个 $p$ 次扩张；在 $G$ 的共轭作用下其平移群特征为 $a$。复共轭的同态特征则为 $b$，故两者线性独立。二个扩张的合成 $M/\mathbf Q$ 为 Galois，$\operatorname{Gal}(M/L)=V=\mathbf F_p(a)\oplus\mathbf F_p(b)$。复共轭交换两坐标。令 $x$ 为某个在 $L$ 上有惰性有理素数作用且平方为一的元素的提升；其在 $V$ 上交换两线，平方作用为一。改变提升为 $v x$ 后，平方的平移量为 $x^2+(1+x)v$，遍历固定直线 $V^x$ 的每个元素同样多次。此直线投到每个坐标都是同构。因而 $1/p$ 的提升在 $K$ 素理想 $(q)$ 处给 (4) 零，其余给非零。符合 $q$ 惰性、$q\equiv-1\bmod p$ 的 $L/\mathbf Q$ Frobenius 正好是这些元素：在不定向 Cartan 陪集中写成 $(u,v)c$，行列式为 $-uv$，平方为标量 $uv$。以 Chebotarev 计数得所称比例。再把基域扩大到 $L(\mu_{p^j})$，它在 $L$ 上的循环 $p$ 部分在 $\operatorname{Gal}(L/K)$ 的共轭作用下平凡，故与 $M/L$ 无共同非平凡子扩张。指定 $-1\bmod p^j$ 对上述提升比例没有影响。

这是从原生带方向的真 Heegner 点到单侧域和真正 Kolyvagin 惰性射线的检验。尚未证明对无穷多个 $p$ 存在 (5) 非一；密度结论的前提是同一 $p$ 上 $z\ne0$，不能反用 Chebotarev 自给该前提。任一研究素的局部零也不能推出点在数域全局可除。

Miller–Kummer 的函数值解释见 Schaefer–Stoll, *How to do a p-descent on an elliptic curve*, Trans. Amer. Math. Soc. 356 (2004), 1209–1231, §2。[作者机构页](https://eref.uni-bayreuth.de/id/eprint/6228/)
