# R1767　高斯与六角 CM 的满导子单点 Euler 单位及原标记的全层刚性

令
$$
 (A,K,\varpi,f)=
 (\,y^2=x^3-x,\ \mathbf Q(i),\ 1+i,\ (1+i)^3\,)
 \quad\text{或}\quad
 (\,y^2=x^3+1,\ \mathbf Q(\sqrt{-3}),\ \sqrt{-3},\ 2\sqrt{-3}\,).
$$
对在 $K$ 惰性的每个 $p>37$ 和给定的全局标记 $F[p]\simeq A[p]$，记 $s=\min_{v_qj(F)<0}v_p(-v_qj(F))$。则 $s\ge1$；有限时 $s$ 恰为原标记可提升到的最大整层。空分母时 $F\sim_{\mathbf Q}A$。结论亦适用于与 $A$ 的任一有理二次扭存在给定全局标记的情形，先把双方同扭再还原即可。$e_2^*(\Lambda)=0$ 使 R1765–66 的原点核和在两个参考上都为零，此处使用各自真实完整 Euler 单位的非零导子平移。没有从 $A$ 有某个有理挠点推出 $F$ 也有该点。

## 1　完整导子与一个真实的本原平移

记 $\mathcal O=\mathcal O_K$。两行有 $A[f]\simeq\mathcal O/(f)$ 为 $\mathcal O$-模；以下显式点都是本原生成元。
* 高斯取 $S=(i,1-i)$。倍点公式 $x(2S)=(x(S)^2+1)^2/(4x(S)(x(S)^2-1))=0$，故 $2S=(0,0)$ 正是 $[1+i]$ 的非零核点。$(1+i)^2=2i$，得湮灭理想 $(1+i)^3$，每个本原点横坐标为 $\pm i$。
* 六角取 $S=(-1,0)+(0,1)=(2,-3)$。第一项生成 $A[2]$ 这个 $\mathcal O/(2)=\mathbf F_4$ 直线，第二项在 $[\zeta_3]$ 下固定，为 $\ker[\sqrt{-3}]$ 的非零点。两个理想互素，故和生成 $A[2\sqrt{-3}]$。改变生成元时横坐标为 $2$ 的三次单位根倍数。

所有 CM 自同态在 $K$ 上定义，故两行的 $A[f]$ 全在 $K$ 上。第一行 $(\mathcal O/(1+i)^3)^\times$ 有四元，$1,-1,i,-i$ 模该理想互异。第二行 $(\mathcal O/(2\sqrt{-3}))^\times=\mathbf F_4^\times\times\mathbf F_3^\times$，$\mu_6$ 在其上双射。两行 $\mu_K\simeq(\mathcal O/(f))^\times$、$h_K=1$。这也直接核实了完整导子：对与坏位及 $f$ 互素的素理想，CM Hecke 特征 $\psi$ 的值是该理想的生成元；因 $A[f](K)=A[f]$，这个生成元模 $f$ 为 $1$。每个理想都只有一个这样的生成元，故 $\psi$ 等于由此归一的导子整除 $(f)$ 的 Hecke 特征（两者在所有好素理想上相等）。高斯的任一真因子都使 $-1\equiv1$；六角删 $(2)$ 或 $(\sqrt{-3})$ 分别使 $\mu_3$ 或 $\mu_2$ 的非平凡单位化为 $1$。因此无限型一次的特征不可能使用真因子作导子。此处 $f$ 精确，$K(f)=K$；相应有理椭圆导子是 $4\cdot8=32$ 和 $3\cdot12=36$。

Rubin Def.7.16、8.1 对完整导子只取一个射线代表，可取单位理想。故 $\Lambda(P)=\Theta_b(S+P)$，$\eta=\eta_1^{(b)}(\mathcal O)=\Lambda(P)$，其中 $P=\xi(\Omega/\psi((p)))$ 是第一层的本原点，$S=\xi(\Omega/f)$。若所选周期和 $f$ 的生成元给出上述显式 $S$ 的另一个本原单位倍数，则横坐标仍为前段的 $p$-单位。一般任一 $P\ne0\in A[p]$ 给同一个 CM 轨。纯 $\Theta_b(P)$ 的对称性不能替换这个 $\Lambda$。[Rubin，CM 主定理、Def.7.16、Def.8.1](https://swc-math.github.io/notes/files/99RubinCM.pdf#page=37)。

## 2　原 $\eta$ 的第二阶首项

选平滑 $b\in\mathcal O$ 满足 $b\equiv1\bmod6f$，并相应满足 $b\equiv i$ 或 $b\equiv\sqrt{-3}\bmod p$。两行均有 $(b,6fp)=1$。令 $N=b\bar b$，则 $\psi((b))=b$，$b S=S$，而 $b^2-N\equiv-2$ 或 $-6\bmod p$。在 $A$ 各自的原微分 $dz=dx/(2y)$ 上，Rubin Prop.7.12、Th.7.13 给
$$
 \left.\frac{d^2}{dz^2}\log\Theta_b(S+z)\right|_{z=0}
   =-12\{N E_2(S;\Lambda)-b^2 E_2(bS;\Lambda)\}
   =12(b^2-N)x(S).                                             \tag{1767.1}
$$
$E_2(S;\Lambda)=\wp(S)+e_2^*(\Lambda)$；两个格上非实单位作用迫 $e_2^*=0$，故最后一式没有附加项。它是特征零真有理函数在该整点的二阶导数。Rubin Th.7.22(i) 给 $\Lambda$ 在 $p$ 处的原单位整级数，因导子点保准确素于 $p$ 的湮灭理想，且整个导子与平滑互素；特征零所有评价均非零。Rubin Prop.8.2(i) 给 $\eta$ 为全局真单位，包含 $2,3$ 的所有有限位。[Rubin，Prop.7.12、Th.7.13、7.22 与 Prop.8.2](https://swc-math.github.io/notes/files/99RubinCM.pdf#page=36)。

令 $L=\mathbf Q(A[p])=K(A[p])$，$C=\operatorname{Gal}(L/K)=\mathbf F_{p^2}^{\times}$，$\sigma_a P=aP$。原 $P$ 的 Teich 整参数 $T(P)$ 是唯一 $p$ 位的一致化元，$\sigma_aT(P)=[a]T(P)$，$T=v+O(v^5)$、$z=v+O(v^5)$，$v=x^{-1/2}$（R1765 §1）。只用 $z$ 的前两项计算 (1) 的剪截。写乘法群的算子
$$
             u=\eta^{(\sigma_2-1)(1+\sigma_{-1})}\in\mathcal O_L^\times.
$$
因 $S,\Lambda(0)\in K$（后者指在 $\mathcal O_{K_p}^\times$ 中的真函数值），$\eta^{1+\sigma_{-1}}=\Lambda(P)\Lambda(-P)$，而 $\sigma_2-1$ 消去常因子 $\Lambda(0)^2$。偶积的平方首系是 $\Lambda''/\Lambda-(\Lambda'/\Lambda)^2=(\log\Lambda)''$；没有 $1/2$。于是
$$
 u\equiv1+12(2^2-1)(b^2-N)x(S)\,T(P)^2\pmod{T(P)^3}.             \tag{1767.2}
$$
在两行该首系对全部给定 $p$ 均为单位。此式不把形式对数本身代入非零 $p$ 挠点，也没有让 $\sigma_{-1}$ 同时改变 $S$。

## 3　回同一线性域、射影域及有理标记

令 $W$ 为反 Cartan 伴随平面，$V=W^\vee(1)$、$\chi|_C=[\gamma]^2\oplus[\gamma]^{2p}$ 如 R1765。由 (2) 真单位之 $C$ 轨张满 $U_2/U_3=\mathbf F_{p^2}$，局部 $p$ 次幂在该层为零。反射作用为 $x\mapsto a\bar x$ 且 $a\bar a=1$，所以不论 $\bar S$ 对应哪个单位倍点，得到的 $\Delta=C\rtimes\langle\tau\rangle$ 模都是唯一的 $V$；其在全局单位模 $p$ 中重数一。因 $\sigma_2-1$ 和 $1+\sigma_{-1}$ 在 $\chi$ 上皆单位，(2) 亦证明原来单个 $\eta^\chi$ 模根单位及 $p$ 次幂非零。Rubin Cor.9.8 给 $\mathrm{Cl}(L)[p^\infty]^\chi=0$，与 $e_V\mathcal O_L^\times/(\cdot)^p$ 在唯一 $p$ 位的单射同时成立。[Rubin，Cor.9.6–9.8](https://swc-math.github.io/notes/files/99RubinCM.pdf#page=47)。

取 $M=L^{\mathbf F_p^\times}$。R1765 §4 的反射用的是此同一个 $L/M$：$W$ 的未歧商在唯一 $p$ 位全裂，经素于 $p$ 的底换，其 Kummer radical 是 $V$ 的虚单位；类群消失使其来自真单位，与本位单射矛盾。$\epsilon_K$ 部分由 $h_K=1$ 消失。于是射影类群上整个迹零伴随商为零。R1765 §§5–6 的有限平坦下降、本位指定标记整提升、Tate 分母精确深度和 Faltings 同源证明不依赖 $j(A)\ne0,1728$：在 $p>3$ 幾何特殊纤维的保原点自同构作用在切向仍然忠实，包括阶 $4,6$。因此给定全局剩余标记的最高层和同源断言如开头。没有把相同剩余 $j$ 替换成全局标记。

例如 R21 (1.3) 中若原 $A_d:y^2=x^3-dx$ 的 $d$ 为有理平方，则它是本高斯参考的有理二次扭；这整个支的整数 $j$ 非 CM 情形排除。六角参考的任一有理二次扭同理。尚未把所有变化的四次、六次扭认作二次扭，此结论也不排非整 $j$ 的第一浅层。