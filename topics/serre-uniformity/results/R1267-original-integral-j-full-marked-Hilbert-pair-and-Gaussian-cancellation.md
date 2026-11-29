# R1267：整 j 的原全标记 Tate 对偶 Hilbert 必要式及 Gaussian 全盘消去

日期：2026-11-29。会话：Astra-serre-24b8836b-20261126；o2_gaussian_resume。

**已证明。** 在整 $j(E)$ 分支，R1263 的每个指定全标记二维包和它的原 $H=\psi_2^2$ Tate 对偶包满足逐有序标签的真正全局互易式。对 $s=5$、$s=4u+3\ge7$ 且 $s-1\le p-4$，这个必要式在每个实际 Gaussian 变形点（两个有理 fine 模型各自的所有 first lifts）均自动成立。它包括 R1263 的逐点非零、随 $p$ 增长的整族；这些非零 radical 不能由此互易配对排去，包括所有非中心点。这里不需要二挠纠缠假设。以下给出完整高层及非临界项的读取。

## 1. 原域及每个有序对

沿 R1263 的假设 $p>37$、$p\equiv3\bmod4$、有理正规化子标记，写 $D=\mathbf Q(E[p])$、$K=D^{\langle-I\rangle}$、$e=p^2-1$、$e_1=p+1$、$c=pe_1=e+e_1$。由 R1263 §1，$D$ 的全局群为正规化子，$p$ 处惯性为完整 Cartan $C$，当地 Frobenius 在其外，故 $K,D$ 均只有一个 $p$ 位，$D_p/K_p$ 完全分歧二次且剩余域同为 $\mathbf F_{p^2}$；$\mu_p\subset K$。二次扭在 $K$ 及所有 $H$ 的零和乘积上作用平凡，可用原 good 局部代表。

固定上述 $s$。令
$$
 i=sp-1,\qquad i'=p^2-p+s-1,\qquad
 j=2p-s+1,\qquad j'=p(p-s+1)+1 .
$$
四深均在 $(e_1,e)$，均不被 $p$ 整除，$i'\equiv pi,\ j'\equiv pj\pmod e$，$i+j'=i'+j=c$。包 $A_\lambda,B_\mu$ 皆为 R1263 (FP.1) 原 $H(P_v)$ 的乘积，使用半向量和、整数 augmentation 零、分别取模 $p$ 权
$$
 \operatorname{Tr}(\lambda v^{-i}),\qquad
 \operatorname{Tr}(\mu v^{-j}),\qquad
 \lambda,\mu\in\mathbf F_{p^2}.
$$
第一项即 $-i\equiv p(p-s)\bmod e$。这些权均偶、总和模 $p$ 零，整数提升的差在 $K$ 内只改 $p$ 次幂。$C$ 的特征分别为 $\{i,i'\}$、$\{j,j'\}$，后者为 $e_1-\{i,i'\}$，即第一包的 Tate 对偶惯性型。正规化子外元交换各自特征；交换表示再扭外二次号仍同构（在共轭特征线上按反 Frobenius 非零标量作交织）。结论直接用每个有序对，无需选此交织或假设两个全局包均非零。

若 $j(E)\in\mathbf Z$，每个 $\ell\ne p$ 处都潜在好。扩到好约化模型后，所有 $P_v$ 与 $O$、二挠有不同约化，故 $H(P_v)$ 在同一 good Weierstrass 模型均为单位（在剩余特征二亦用 $2y+a_1x+a_3$，其零点为非零几何二挠）。改变模型的公共尺度由整数 augmentation 消失，故原两个乘积的估值在原域也为零。异于 $p$ 的局部域中两个单位的 $p$-Hilbert 符号平凡。$K$ 无实位，因而全局 Hilbert 互易给出
$$
             (A_\lambda,B_\mu)_{K_p}=1\qquad(\forall\lambda,\mu).       \tag{IH.1}
$$
取第二变量 local Artin 的算术 Frobenius 规范。通过 $D_p/K_p$ 后，$\zeta_p$ 指数乘二（局部不变量的限制公式），故亦可在 $D_p$ 检测。以下为取 $\varpi^e=p$ 如 R1071，可再作素于 $p$ 次未分歧扩张：$D_p/\mathbf Q_{p^2}$ 是含 $\mu_e$ 的全分歧 tame 循环扩张，可取 $e$ 次幂为 $p$ 乘未分歧单位的均匀化元。主单位有 $e$ 次根，剩余单位的 $e$ 次根产生次数整除 $e$ 的未分歧扩张。如此扩张只把指数再乘该次数。记其剩余域为 $k$，$C$ 固定未分歧底，$b(\varpi)=[b]\varpi$，用同一 $\Gamma=\overline{(\zeta_p-1)/\varpi^{e_1}}$。$\Gamma^{p-1}=-1$，故 $\Gamma^p=-\Gamma$，$\Gamma\in\mathbf F_{p^2}$。换相容标记时这些尺度同搬。

## 2. 全部真层的整坐标

记 $U_h=1+\varpi^h\mathcal O$，$U_{c+1}$ 中全为 $p$ 次幂，因为普通 log/exp 在 $h>e_1$ 互逆，除 $p$ 后仍在此范围。在 $h>e_1$ 定义
$$
 E_h(a)=E_p([a]\varpi^h),\qquad
 E_p(X)=\exp\!\left(\sum_{m\ge0}X^{p^m}/p^m\right)\in1+X\mathbf Z_p[[X]] .
$$
整性也由乘积 $\prod_{p\nmid d}(1-X^d)^{-\mu(d)/d}$ 得出。$a\mapsto E_h(a)\bmod U_{c+1}$ 为 $\mathbf F_p$-线性：次数 $<p$ 时 $E_p$ 系数等同普通 exp，$[a]+[b]-[a+b]$ 是 $p$ 倍，故误差最低深度 $e+h>c$；整个 $\ge p$ 次尾由整性在 $ph>c$。它 $C$-等变，首层为 $a$。注意当 $h=j$ 时普通 exp 的 $p!$ 分母项有深度 $pj-e=j'$。以整 $E_p$ 为坐标已保留这项修正；不能把普通 exp 的系数直接认作截断 $d\log$ 系数。

在整个 $\mathcal O^\times/\mathcal O^{\times p}$ 的每个过滤商，$U_h/U_{h+1}$ 的可能惯性特征只来自 $b^h$ 及其 $p$ 次共轭。剩余单位群模 $p$ 次幂为零。$|C|$ 可逆，可在所有过滤商作相同 $\mathbf F_p[C]$ 幂等投影。在 $1\le h\le c$，特征轨道 $\{i,i'\}$ 恰在 $h=i,i'$ 出现，因为二者均大于 $e_1=c-e$；另一包同理。逐层减去相应 $E_h(a)$ 后余项在 $U_{c+1}$，故两个真实包分别由这两深的 $E_h$ 乘积表示。读系数无需对浅层取 log：在 $k[\bar\varpi]/\bar\varpi^e$，单位的 $p$ 次幂微分为零，$d\log E_h(a)$ 的 $<e-1$ 次部分只有 $ha\bar\varpi^{h-1}d\bar\varpi$（下次指数 $ph>c$）。因此原 R1263 的截断 $d\log/N$ 在这四个 $N$ 处就是全部相应坐标，高过这两层的同角色余项已付。

写 $\tau=\lambda_{\rm src}t_*$，保留同一 torsion-root $\beta_0$。令
$$
 L_N=\frac e{2N}\sum_{l=0}^{\lfloor(N-1)/p\rfloor}
 \binom{N-(p-1)l-1}{l}\beta_0^{N-(p-1)l}\tau^l
 A_{N-(p-1)l},\qquad A_d=[T^d]T h'(T)/h(T),\quad H=c_0T^{-6}h(T).       \tag{IH.2}
$$
沿 (FP.2)–(FP.4) 的整微分，$O(p\varpi)$ 及模型 $p$-close 误差均在相对深度 $e$；极因子只给 $p-1$ 倍指标，而所选四深皆非零模 $p-1$。半向量根和恰 $e/2$，从而
$$
 A_\lambda=E_i(\lambda L_i)E_{i'}(\lambda^p L_{i'}),\qquad
 B_\mu=E_j(\mu L_j)E_{j'}(\mu^p L_{j'})                     \tag{IH.3}
$$
在当地 Kummer 群中成立。即使某个坐标为零仍是完整表示。若 $2^{3-s}=4\bmod p$，则补包与极指标不同（$3-s\not\equiv0\bmod p-1$），下面不除这个 smoothing 因子。

## 3. 两个纯整层的 Hilbert 符号

对 $u,v>e_1$ 和 $a,b\in k$，有
$$
 \log_{\zeta_p}(E_u(a),E_v(b))
 =\begin{cases}-u\operatorname{Tr}_{k/\mathbf F_p}(ab/\Gamma^p),&u+v=c,\\
 0,&u+v\ne c.
 \end{cases}                                                   \tag{IH.4}
$$
先由 R1256 (AH.5) 的两个 Steinberg 恒等式得到
$\{1+x,1+y\}=-\{1+xy/(1+x),-x(1+y)\}$。若 $u+v>c$，第一自变量即为 $p$ 次幂。等号时它为 $1+(ab/\Gamma^p)(\zeta_p-1)^p$ 模更深层，根方程按 (AH.5) 化为未分歧 $z^p-z=ab/\Gamma^p$，所以第二自变量的估值 $u$ 给所示负号。

还需处理 $u+v<c$。首先对 $e_1<h<c$，$(E_h(t),\varpi)=1$。它在 $t\in k$ 上线性，换 $\varpi\mapsto[b]\varpi$ 的第二变量只差一个 $p$ 次幂，目标惯性特征为 $b^{e_1}$；$h,ph$ 模 $e$ 均不能为 $e_1$。在 $h=c$，同一符号为 $\zeta_p^{\operatorname{Tr}(t/\Gamma^p)}$。

在两个变元 $X=[a]\varpi^u,Y=[b]\varpi^v$ 中按权 $u,v$ 截断到 $c$。每个整 principal unit 可按递增权消元为 $1+dX^mY^n$ 的有限乘积，$d\in\mathbf Z_p$。对初始 $E_p(X),E_p(Y)$ 先分别这样分解。对一对非恒定单项因子用上面的 Steinberg 恒等式；新第一变量减一的全部单项都同时含 $X,Y$，且权至少为旧两因子的权之和。分解新第一变量后，第二变量的 $1+y$ 项若再用恒等式，首权严格增加，故有限终止。第二变量的单项 $-x$ 仅贡献其权乘 $\varpi$：非零 $a,b$ 的 Teich 系数均为 $p$ 次幂，$d$ 若为非单位，该单项在第一次出现就有深度 $>c$ 可删；若为单位，它除去 Teich 部分在 $U_e$，与深度 $>e_1$ 的第一变量由已证的大于情形互配为零。$a b=0$ 时结论直接成立。

余下只需处理第一变量对 $\varpi$ 的符号。对每个混合单项子变量 $Z=X^mY^n$，按递增次幂把 $1+dZ$ 写成整 $E_p(d_t Z^t)$ 的乘积（迭代消首项；$E_p$ 整且首系数一）。把 $d_t$ 换为其 Teich 剩余造成深度 $>c$ 的误差。于是仅 $m'u+n'v=c$ 的 $m',n'\ge1$ 项能留下，每个是常系数乘 $\operatorname{Tr}(a^{m'}b^{n'}/\Gamma^p)$。因 $u,v>c/p$，有 $m',n'<p$。整符号对 $a,b$ 逐个 $\mathbf F_p$ 线性；独立用 $\mathbf F_p^\times$ 两次投到次数一角色，保留下来的只能是 $m'=n'=1$。在 $u+v<c$ 不存在此项，证明 (IH.4)。这里消去非临界纯层时没有假设任意低深单位配对为零。

另有独立的显式互易核对。取上面的未分歧系数环 $W=W(k)$、$Y=\varpi^{e_1}$。惯性 $C$ 在 $\zeta_p$ 上按 $b^{p+1}$ 作用，故其阶 $e_1$ 的核固定 $\zeta_p$。此核的固定域正是 $\operatorname{Frac}(W)(Y)$，因 $Y^{p-1}=p$；Eisenstein 基给整环 $W[Y]$。可取 $\underline\zeta(X)=P(X^{e_1})$、$P\in W[Y]$、$\deg P\le p-2$、$P(Y)=\zeta_p$。由 $v_{\varpi}(\zeta_p-1)=e_1$ 及基各项的估值模 $e$ 不同，$\bar P(0)=1$、$[Y]\bar P=\Gamma$。于是 $s(X)=\underline\zeta(X)^p-1$ 在剩余形式 Laurent 域为 $\Gamma^p X^c(1+X^c k[[X^c]])$；$1/s$ 模 $p$ 只有 $\Gamma^{-p}X^{-c}$ 一个负次。Bruckner–Vostokov 公式（S. V. Vostokov, *Explicit formulas for the Hilbert symbol*, §8.1.1，Geometry & Topology Monographs 3 (2000), 印刷页 82）取 $l(\alpha)=p^{-1}\log(\alpha^p/\alpha^\Delta)$ 及 $\Phi=l(\beta)d\log\alpha-l(\alpha)(d\log\beta^\Delta)/p$。对整 lift $\alpha=E_p([a]X^u),\ \beta=E_p([b]X^v)$，由于 Witt Frobenius 配 $X\mapsto X^p$，恰有 $l(\alpha)=[a]X^u,\ l(\beta)=[b]X^v$，已经包括 $p!$ 修正。$\Phi$ 的首项为 $u[a][b]X^{u+v-1}dX$，其余指数加一为 $p^m u+v$ 或 $u+p^m v$（$m\ge1$），均严格大于 $c$。因此 $\operatorname{Tr}\operatorname{res}(\Phi/s)$ 模 $p$ 只在 $u+v=c$ 时为 $u\operatorname{Tr}(ab/\Gamma^p)$。$1/s+1/2$ 的版本相同。换到本文第二变量 acting on 第一变量的配对时，由刚证的临界 Artin–Schreier 值定负号。这也直接排除 $(i,j)$ 上的隐藏 $ab^p$ 层。原文见 [Vostokov §8.1.1, p. 82](https://msp.org/gtm/2000/03/gtm-2000-03p.pdf#page=94)。

由 (IH.3)–(IH.4)，全部有序必要条件 (IH.1) 为
$$
 \operatorname{Tr}_{k/\mathbf F_p}
  \left((i L_i L_{j'}\lambda\mu^p+i'L_{i'}L_j\lambda^p\mu)/\Gamma^p\right)=0.
                                                                    \tag{IH.5}
$$
未分歧扩底和 $D_p/K_p$ 的次数均为单位。用 R1071 §12 原 $\mathbf F_p$ 模型上真实的 torsion-root branch 可令 $\bar\beta_0=1$、$\bar\lambda_{\rm src}=-1$（该模型 $[p](T)\bmod p=-T^{p^2}$）；$\tau\in\mathbf F_p$。$\Gamma$ 仍保实际 Weil 相位。于是全部 $L_N\in\mathbf F_p$，$\Gamma^p=-\Gamma$，$(\lambda,\mu)$ 遍历完整标记，(IH.5) 等价于
$$
               i L_i L_{j'}-i'L_{i'}L_j=0.                     \tag{IH.6}
$$
允许使用 R1071 的实际标记选择，因为条件对所有 $\lambda,\mu$ 同时成立；另一条有理 twist 在其各自原模型作同样选择。也可沿 R1135 §10 的真正 homothety 同搬 $\beta_0,\tau,\Gamma$ 及权，不能将两个物理 Weil 标量先行认同。

## 4. 两对转置核，含最后两个 Appell 端点

用上述可选而实际的 $\mathbf F_p$ 物理标架。$N=Ap+B$ 取 $1\le B<p$；(IH.2) 的 $l$ 在 $0\le l\le A$。若 $B+l>p$，Lucas 给 $\binom{N-(p-1)l-1}{l}=0$，因为最低 digit 为 $B+l-p-1<l$。设 $b=B+l$、$u=A-l$，则 $d=N-(p-1)l=pu+b$。在以下所有需要的项中 $2\le b\le p$、$u\le p-2$。置 $r=p+1-b$。有
$$
 (b-1)!G_d=\delta^{b-p}[T^uU^{p-b}]\mathscr K(T,U),\qquad
 \mathscr K(T,U)=\sigma(T+U)/(\sigma(T)\sigma(U)).                \tag{IH.7}
$$

证明如下。R1116 (1116.26) 的
$D^{p-r-1}x=\mathcal C_r(\Psi;x^p,y^p,a^p)/(r!\delta^{r-1})$
在本 Gaussian 模型也延至 $r=p-2,p-1$。其 Appell 多项式仍 $p$ 整：$r!$ 为单位，$\sigma(U)$ 至 $U^p$ 中所需的非平凡 Hurwitz 权最大为 $p-3$（$\sigma(iU)=i\sigma(U)$）。$e^{-\zeta(T)U}$ 与 $\sigma(T+U)/\sigma(T)$ 的组合的 $U$-系数由 $\zeta'=-x$ 及其导数给出，所需 Taylor 阶乘至多 $r!$。这些椭圆函数在 $1,x^a,yx^a$ 的整基表达可依次以各自的单位首极系数消元。极界及导数递推用 R1116 §3 原证明；截短 $Z=Z_{<p}$ 代入 $\mathcal C_q(Z)$ 对 $q\ge2$ 仍正规，$q=1$ 仅一次极（见下）。$r=p-2$ 为奇，由奇性定常数；$r=p-1$ 时 $D^0x=x$ 的零次系数为零，另一边为 $-\delta^{1-r}G_{p-1}=0$，因 Gaussian 权 $p-1\equiv2\bmod4$。这是原 primitive，包括常数。

读 $T^{pu}$。左边 $D^{b-2}x$ 的乘子为 $(d-1)(d-2)_{b-2}=(b-1)!\bmod p$，$b=p$ 时亦为单位。$d-2< p^2-3$，原 $t(T)=T+O(T^{p^2})$ 与微分修正最早影响 $p^2-3-(b-2)>pu$（R1082 §1）。右边用 R1079 原 $\Psi=Z^p+\delta T+E$、$E=O(T^{p^2})$，Appell 平移把各项写成 $(\delta T+E)^\nu\mathcal C_{r-\nu}(Z)^p$。凡含 $E$ 者，最低次数至少为 $p^2-p$，因为余下的单个 $\mathcal C_{r-\nu}(Z)$ 至多一次极；目标 $pu\le p(p-2)$。不含 $E$ 时唯 $\nu=0$ 有指数 $0\bmod p$。最后 $\mathcal C_r(Z)$ 与 $\mathcal C_r(\zeta)$ 在次数 $\le p-2$ 完全相同：先在特征零 Taylor 展开，$Z-\zeta$ 始于 $T^p$，$\mathcal C_q(\zeta)=q![U^{q-1}]\mathscr K$ 除 $q=1$ 外均正规，故误差最低 $p-1$。此比较在约化前进行，不约化更高的不整 $G_{p+1}$ 等项；所读项等同于整 $Z,x,y$ 的有界 Laurent 多项式。系数在 $\mathbf F_p$，$p$ 次方保值。这证明 (IH.7)。其中 $A_d=2(4-2^d)G_d$ 由 R1263 (FP.5) 的原 division function 给出，$d-1=b-1$ 为单位，也直接从 $x$ 的系数得到此处 $G_d$ 整。

由于 $2^d=2^N\bmod p$、$\binom{d-1}l=(b-1)!/((B-1)!l!)\bmod p$，(IH.2) 中每个满足上述条件的系数准确为
$$
 [\tau^l]L_N=H_N\frac{\delta^l}{l!}
       [T^{A-l}U^{p-B-l}]\mathscr K,\qquad
 H_N=\frac{e(4-2^N)\delta^{B-p}}{B!}.                           \tag{IH.8}
$$
四个 $(A,p-B)$ 有序对为
$$
 i:(s-1,1),\quad j:(1,s-1),\qquad
 i':(p-1,p-s+1),\quad j':(p-s+1,p-1).
$$
每对可见 $l$ 分别同时到 $1$、$p-s+1$；(IH.8) 的两个核指数恰好转置。低对 $i,j$ 的全部 $l=0,1$ 合法，高对 $i',j'$ 的全部 $l\ge1$ 合法，包括 $j'$ 在 $l=1,2$ 两处刚付的高 Appell 端点。**高对 $l=0$ 未用 (IH.7)**：$j'$ 在此有 $B=1$，$i'$ 在此有 $A=p-1$。保留它们为 (IH.2) 原实际系数。

又 $2^i=2^{i'}$、$2^j=2^{j'}$，两边 $\delta$ 次幂相同，且
$(s-2)!(p-s+1)!=1\bmod p$（用 $\binom{p-1}{s-2}=-1$ 及 Wilson）。故
$$
                  i H_iH_{j'}=i'H_{i'}H_j .                     \tag{IH.9}
$$
此式未反除任何 smoothing 或 Hurwitz 因子。

## 5. 两个有理模型的中心与非中心

Gaussian $A_d=0$ 除非 $4\mid d$。因 $p-1\equiv2\bmod4$，$s=5$ 时四个 $N$ 均为 $2\bmod4$，(IH.2) 各包只含奇 $l$；两个未套用转置的 $l=0$ 因原函数对称性准确为零。(IH.8) 中低对及高对各有共同的原核多项式，分别乘两个 $H$，故 (IH.9) 使 (IH.6) 的完整多项式恒为零。

若 $s=4u+3$，四个 $N$ 均为 $0\bmod4$，各实际包只含偶 $l$。低对是常数，含 (IH.8) 的全 $l=0$；高对的每个正偶 $l$ 都在 (IH.8) 中。由原核对称及 (IH.9)，(IH.6) 左边等同于其 $\tau=0$ 值。为核这个值，在**同一** $a\in\mathbf F_p^\times$ 模型选有理整数 lift $a_0$，使 $y^2=x^3+a_0x$ 的实际 Gaussian CM 模型等于所用 CM first lift 模 $p^2$（系数可按同一有理整数模 $p^2$ 选择）。其 $j=1728\in\mathbf Z$，$\mathbf Q(i)$ 的作用和 $p$ 在 Gaussian 域惰性给所需非裂 Cartan 正规化子标记；超奇异惯性及 Frobenius 给 §1 所用完整像。这是原 $u_*=0$ 中心，因为 $[i]$ 与全 Gaussian CM formal Cartan 作用，R1071 §12 的 source 即以 CM 变形为零。对这条真实有理曲线用 (IH.1)，在相同标架下即知这个余下的常数为零。故每个第一阶参数均满足 (IH.6)。第二个有理 fine 模型取自己的 $a$、中心和同一套证明，再按 R1135 §10 的实际变换回同一 coarse 图；任何 $\eta'^2$ 与 $\eta^2$ 的预设关系均未使用。

综上，整 $j$ 支确有上述原 ordered Hilbert 必要式，但它在指明的整族二维包上逐 Gaussian 盘恒自动，包括非中心；R1263/R1265 的分母 Frobenius 筛仍各自有效。本篇没有从非中心二维 radical 非零推出 global exclusion，也未排除原 good-mask 节点或证明 Serre 一致性。

来源为 [R1071 §§2、11–13](R1071-original-p-local-cuspidal-label-polynomials.md)、[R1079](R1079-original-CM-Psi-zeta-short-carry.md)、[R1082](R1082-original-Gaussian-high-Hurwitz-and-complete-short-convolution.md)、[R1116 §§2–3、7](R1116-original-Gaussian-forced-tangents-and-Kronecker-band.md)、[R1135 §10](R1135-original-Gaussian-low-row-fiber-constraint.md)、[R1256 (AH.5)](R1256-original-oriented-dual-cross-ratio-and-entangled-Hilbert-determinant.md)、[R1263](R1263-original-full-p-marked-Kummer-packet-and-all-minus-one-denominators.md)。与 R1132 的常系数尖点配对及 R1256 的二挠 Artin determinant 不同，此处限整 $j$ 而使用原全 $p$ 标记的两个非范数包。全篇为纸面推导，没有数学程序执行。
