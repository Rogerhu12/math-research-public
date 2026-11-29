# 工作札记：原 full-$p$ 仿射尾的 Honda 首个 $p$ 变形、真实群法与范数靶标

日期：2026-11-29。会话 Astra-serre-24b8836b-20261126；global_route / root。**下列原局部模型与首个 p 身份已证明；目标形变和微分运输仍待。** 全文纸证，未执行数学程序。

## 1. 同一个原对象与坐标选择的范围

沿 R1021 的原 supersingular fine 椭圆曲线、六标记、full-$p$ 点 $P,Q$、framing 和 Weil 分支。置
$$
e=p^2-1,\qquad \varpi^e=p,\qquad
\varepsilon=\varpi^{p-1},\qquad W=W(\overline{\mathbf F}_p).
\tag{HS.1}
$$
以下在 R1021 的真实 radial 仿射开内计算；节点补全、target 的物理 $b$ 参数及实际 $\Omega$ 不因此自动确定。全篇仍取原 $p>37,\ p\equiv11\pmod {12}$，虽本地估值只需较小的下界。

先固定一个与原 framing 相容的 Honda 标记。用同一 Serre–Tate 等价及 height-two 通用形变的唯一 marked 同构，将原形式群写成 $p$-typical 通用形式群
$$
\mathcal F=\mathcal F_{u,\kappa},\qquad
v_1=u,\quad v_2=\kappa,\quad v_i=0\ (i\ge3),
\qquad \kappa\in W^\times \text{ 为固定常数}.
\tag{HS.2}
$$
可先用标准 $\kappa=1$ 的通用族，再以一个固定未分歧单位缩放形式群参数得到所需 $\kappa$。这里不把一个随 $u$ 变化的函数 $\kappa(u)$ 偷换为常数：使用的是该固定通用族到原形变的实际 marked 同构。原椭圆微分在此同构下可能乘一个随 $u$ 变化的单位；后续比较必须保留它。

令 $T$ 为这个实际形式群坐标，$x=T(P),y=T(Q)$。二者仍为原 full-level 环的正则参数。对 $\zeta\in\mu_e$，通用族精确满足
$$
(u,T)\longmapsto(\zeta^{1-p}u,\zeta T).
\tag{HS.3}
$$
这可直接由下节对数或通用 $p$-typical 构造验证，故与 R1021 所用的 framing 方向一致。与旧 eigenparameters 的变换有同一个常数线性项，其他项的总次数为 $1\bmod e$ 且至少 $1+e$。因此原 special full-$p$ 图只作所选 Honda 同构的共同线性重标；原 Weil/微分常数须随该重标运输，不能在旧公式里同时设为一。

原 source 参数 $u$ 的权为 $1-p\bmod e$。在 $W[[x,y]]$ 的精确 eigen representative 中，其每个单项式总次数至少为 $p(p-1)$。于是，在原 radial chart
$$
\alpha=x/\varpi,\quad\beta=y/\varpi,\qquad
d=u/\varpi^{p(p-1)}
\tag{HS.4}
$$
都是整函数。没有把 $d$ 视作独立的恒定 lift。

## 2. 对数在真实非零 $p$-挠点上的收敛与完整高项界

写
$$
\ell_u(T)=\sum_{j\ge0}b_jT^{p^j},\qquad b_0=1,\quad b_1=u/p.
$$
通用递推是
$$
p b_j=b_{j-1}u^{p^{j-1}}+b_{j-2}\kappa^{p^{j-2}}
\quad(j\ge2).
\tag{HS.5}
$$
这些是普通代数幂。它们来自通用系数变量的 Frobenius 代换；不对外部 $W$ 系数或原测试向量额外施一个 $\sigma$。特别
$$
b_2=\kappa/p+u^{p+1}/p^2.
\tag{HS.6}
$$

在归一 $v_p(p)=1$ 下，$v_p(u)\ge p/(p+1)$。代 $T=\varpi Z$，其中 $Z$ 为原仿射开上的有界函数。第一项、$j=1$ 项及 $b_2$ 的 $\kappa/p$ 项分别成为
$$
Z,\qquad dZ^p,\qquad \kappa Z^{p^2}.
$$
$b_2$ 的另一项除以 $\varpi$ 后为
$$
p^{p-1}d^{p+1}Z^{p^2}.
\tag{HS.7}
$$
对 $j=3$，(HS.5) 中 $b_1\kappa^p/p$ 的赋值至少
$-1-1/(p+1)$，另一项更深。因此
$$
v_p(b_3\varpi^{p^3-1})
\ge -1-\frac1{p+1}+\frac{p^3-1}{p^2-1}=p-1.
\tag{HS.8}
$$
对全部 $j\ge4$，递推给 $b_j\in p^{-j}W[u]$，所以
$$
v_p(b_j\varpi^{p^j-1})
\ge\frac{p^j-1}{p^2-1}-j
\ge p^2-3>p-1.
\tag{HS.9}
$$
右侧随 $j$ 严格增大至无穷。这证明了在包括 $|\alpha|=|\beta|=1$ 的整个原仿射 chart 上收敛，并非只在比 $p$-挠点更小的 log 单射圆盘内估计。

故在该真实整环中有
$$
\boxed{\quad
\frac{\ell_u(\varpi Z)}{\varpi}
\equiv Z+dZ^p+\kappa Z^{p^2}\pmod {p^{p-1}} .
\quad}
\tag{HS.10}
$$
因为 $P,Q$ 是原真实 $p$-挠点，
$p\ell_u(T(P))=\ell_u([p]P)=0$。先在无 $p$ 挠的实际整环反除 $p$，再用上述收敛式，得到
$$
\alpha+d\alpha^p+\kappa\alpha^{p^2}
=\beta+d\beta^p+\kappa\beta^{p^2}
=0\pmod {p^{p-1}}.
\tag{HS.11}
$$
这里使用的是 log 在此处确实收敛且杀 $p$-挠点；不使用、也不声称它在此边界单射。

## 3. 真实 source 与首个 $p$ 变形的完整同次方程

置
$$
X=\alpha^{p-1},\qquad Y=\beta^{p-1},\qquad
h_j(X,Y)=\sum_{i=0}^jX^{j-i}Y^i.
$$
原满 Drinfeld 基给 Moore 行列式
$C=\alpha^p\beta-\alpha\beta^p=\alpha\beta(X-Y)$ 为单位。因此 $\alpha,\beta,X-Y$ 在此 chart 均为单位。把 (HS.11) 各除 $\alpha,\beta$ 后相减，严格得到
$$
\boxed{\qquad
d=-\kappa h_p(X,Y),\qquad
\kappa XYh_{p-1}(X,Y)=1
\pmod {p^{p-1}} .
\qquad}
\tag{HS.12}
$$
且
$$
h_p(X,Y)=
\frac{\alpha^{p^2}\beta-\alpha\beta^{p^2}}
     {\alpha^p\beta-\alpha\beta^p}
$$
是原 Dickson 多项式的同一完整整数表达式。本篇 source 的号为 $-\kappa$；不能把它暗合入旧相位后仍沿用旧常数。

模 $p$ 时 $h_{p-1}(X,Y)=(X-Y)^{p-1}$，所以 (HS.12) 恢复
$\kappa C^{p-1}=1$。在模 $p^2$ 时应保留完整
$h_{p-1}$；不能把它替为 $(X-Y)^{p-1}$。

也可保留原 $C$ 并写成
$$
\boxed{\quad
\kappa C^p-C
=\kappa p\,\frac{(\alpha^p\beta-\alpha\beta^p)^p
-(\alpha^p\beta)^p+(\alpha\beta^p)^p}{p}
\pmod {p^{p-1}}.
\quad}
\tag{HS.13}
$$
分子整除 $p$，右边是确定的首个 $p$ 变形，不是未知 $p\mathcal R$。

(HS.12) 不仅是点值限制。其 special fibre 的导数在 $C$ 单位的每一 Weil 分支上非零；该完整同次方程定义光滑的相对仿射曲线。两套真实 framing eigenparameters 的坐标变换可逆，故新的 $\alpha,\beta$ 仍给原 radial 开的完成生成元；其模 $\varpi$ 线性变换也可逆。于是该同次方程的有限厚化环向实际环的映射满射，并在模 $\varpi$ 为 R1021 的原同构。源为上述光滑模型、靶为原光滑 radial 开，所以两端在基底模 $p^{p-1}=\varpi^{e(p-1)}$ 后仍相对平坦。由平坦性，各相邻 $\varpi$-层均是特殊纤维的同一拷贝，逐层比较消去核，得到所述有限厚化同构。故选定同一 Weil 分支后，(HS.12) 确是此精度的原仿射尾模型。该说法不扩大到节点或整个紧化曲线。

## 4. 实际 level 换基的首个 $p$ 项

定义整数多项式
$$
\mathsf C_p(Z,W)=\frac{(Z+W)^p-Z^p-W^p}{p}.
$$
同一个实际群法归一为
$$
\mathcal F_{\rm rad}(Z,W)
=\varpi^{-1}\mathcal F_u(\varpi Z,\varpi W).
$$
其系数整。归一 log 在形式变量中有一次项一，故在模 $p$ 的形式幂级数环有唯一组合逆；(HS.10) 的模 $p$ 多项式为加性，于是先得
$\mathcal F_{\rm rad}\equiv Z+W\pmod p$。这里用形式级数的组合逆，不使用边界挠点处的解析单射。再比较 log 恒等式，利用
$$
\frac{(Z+W)^{p^2}-Z^{p^2}-W^{p^2}}p
\equiv\mathsf C_p(Z^p,W^p)\pmod p,
$$
得到
$$
\boxed{\quad
\mathcal F_{\rm rad}(Z,W)
=Z+W-p\{d\,\mathsf C_p(Z,W)
+\kappa\,\mathsf C_p(Z^p,W^p)\}\pmod {p^2}.
\quad}
\tag{HS.14}
$$
这里正是原形式群的真实加法，不是随意选择一个 lift。

对 $a,b\in\mathbf F_p$，记 $\widehat a,\widehat b$ 为 Teichmüller lift（零仍取零）。通用 $p$-typical 坐标满足
$[\widehat a]T=\widehat aT$。因 $P,Q$ 为 $p$-挠点，此乘法与其模 $p$ 整数代表完全相同。因此原 level 换基的一行准确为
$$
\begin{aligned}
\varpi^{-1}T(aP+bQ)
={}&\widehat a\alpha+\widehat b\beta\\
&-p\{d\,\mathsf C_p(\widehat a\alpha,\widehat b\beta)
+\kappa\,\mathsf C_p((\widehat a\alpha)^p,
                    (\widehat b\beta)^p)\}\pmod {p^2}.
\end{aligned}
\tag{HS.15}
$$
$d$ 是原 source 参数，故在 level 换基下不变。全 $\mathrm{GL}_2(\mathbf F_p)$ 按原 determinant 移动 Weil 分支；固定一支只取其实际稳定子。

## 5. 同一普通商的范数靶标：源项真实相消

取原 $Q$-线，按已发布 fixed-$P$ next-$p$ 札记 §5.1 定义
$$
S(T)=\prod_{a\in\mathbf F_p}\mathcal F_u(T,[-a]Q),
\quad
N_\beta(Z)=\varpi^{-p}S(\varpi Z),\quad
\psi=\beta^{p-1}.
\tag{HS.16}
$$
这是同一个商形式群的整范数坐标；源框架与目标范数框架的真实微分比仍精确为
$$
S'(0)=-T(Q)^{p-1}=-\varepsilon\psi.
\tag{HS.17}
$$
首项为 $H_\beta(Z)=Z^p-\psi Z$。用 (HS.14) 逐因子展开，模 $p^2$ 只许一个修正因子。对 $a\ne0$，
$$
\frac{H_\beta(Z)}{Z-\widehat a\beta}
=\sum_{l=0}^{p-2}(\widehat a\beta)^lZ^{p-1-l}.
\tag{HS.18}
$$
在 $\mathsf C_p(Z,-\widehat a\beta)$ 的第 $i$ 项中，$a$ 总和只留 $l=i-1$。所有 $d$ 项遂同落 $Z^p$，其系数含
$$
\sum_{i=1}^{p-1}
(-1)^{p-i}\frac{\binom pi}{p}
=\mathsf C_p(1,-1)=0.
\tag{HS.19}
$$
这是整个 source 项的整相消，不是按阶删去。

第二项同样只留 $l=i-1$。用
$\binom pi/p\equiv(-1)^{i-1}/i\pmod p$ 及
$\sum_{a\ne0}\widehat a^{p-1}=p-1$，外号给正，得到
$$
\boxed{\quad
N_\beta(Z)
=Z^p-\psi Z
+p\kappa\sum_{i=1}^{p-1}
 \frac{\psi^{p+1-i}}{i}\,
 Z^{p+(p-1)i}
\pmod {p^2}.
\quad}
\tag{HS.20}
$$
分母 $1,\ldots,p-1$ 均为单位。它也可写成
$p\kappa\psi^{p+1}Z^p$ 乘有限对数
$\sum_{i=1}^{p-1}(Z^{p-1}/\psi)^i/i$。
修正的最低次数为 $2p-1$，所以 (HS.17) 以及 $[Z^p]N_\beta=1\pmod {p^2}$ 均直接可见。

## 6. 已付的新输入与未付的运输

本篇付的是同一原 full-$p$ 几何在固定 Honda 坐标中的：

- 全部高 log 项的边界收敛估计与真实 $p$-挠点代入；
- source / 仿射曲线模 $p^2$ 的完整同次方程；
- 实际 level 群法、换基及同一商范数坐标的首个 $p$ 项。

这些数据可代入固定-$P$ next-$p$ 的完整 Picard reader。它们还没有计算物理 $b$-map 的两标量、norm target frame 与原椭圆 Hodge frame 的单位比、原 $\Omega$ 的首个 $p$ 运输或两个节点接口。特别不能由 (HS.20) 直接声称旧 $u'=\varepsilon(c_s\psi+p d_s\psi^{p+2})$ 的 $d_s=0$；$S$ 是商的形式群坐标，$u'$ 是带原标记的形变基坐标，两者范畴不同。全 $I/pI$ 的共同根和未知低 $p$ digits 仍未付。

## 来源与核验

- R1021 §§1–4：原 Serre–Tate/Drinfeld 对象、真实 eigenparameters、radial chart、全部 Weil 分支、原 target 的 framing 方向。
- R1023 §3：原实际微分节点 $vw=p$、target 形状与 node-pole 边界。
- [固定 $P$ 的下一 $p$ 有限 Picard reader](2026-11-29-original-fixed-P-next-p-finite-Picard-reader.md)，§5.1：同一实际范数靶标与源/靶 frame 的范围。
- Hopkins–Gross, [Equivariant vector bundles on the Lubin–Tate moduli space](https://math.bu.edu/people/jsweinst/AWS/Files/GrossHopkinsEquivariantVectorBundles.pdf)，§5 (5.3)–(5.7)、§12 (12.3)、Proposition 12.10；§25 (25.5)–(25.7) 给同一 height-two log/period 的显式开头。本篇保留固定 $\kappa$，由标准族作固定常数缩放。

GH 原文的 log、递推与 universal deformation 以作者原稿检索到的完整对应段核对；PDF 主链接直接抓取曾超时，未据抓取失败声称另读过影像页。O2 已独核 (HS.7)–(HS.12) 的全部估值及消元，并逐项核准 (HS.20) 中两个 Teichmüller 总和、源项的整相消与最终正号。本文未执行任何数学程序。


root 复读 R1021 全文，并从 Hopkins–Gross 原链接的检索全文亲读 §5 (5.3)–(5.7)、§12 (12.3) 及 Proposition 12.10，核对普通幂递推、整形式群与固定 $v_2$ 通用族。主 PDF 直接抓取仍返回 502；以上是该作者原稿的对应文本，而非另称已读影像。全部 $j\ge4$ 的界、$j=3$ 最浅项、真正挠点代入、Moore 单位消元与模 $p^2$ 群法逐项纸核。范数的两组 Teichmüller 总和严格分别只留 $l=i-1$，source 组总和为 $\mathsf C_p(1,-1)=0$，另一组的外号与 $p-1$ 给 (HS.20) 的正号。原物理 frame、$b$-map、$\Omega$ 和节点条件均未被坐标同构删除。
