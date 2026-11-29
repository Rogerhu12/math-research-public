# R12 后续：实际四次幂衰减、每条射线的增长与极分解模型的相似障碍

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**状态：完整纯证明。** 不执行数学源，不再算旧有限头或旧失败目标。本篇给原主理想、实际极分解模型及其任何可能有界整数次根的统一结论。证明包括需要的整函数射线引理；不以根存在为前提的已知事实替代根构造。

## 1. 原实际尾的四次指数幂界

取原 Haar 尾 $C=A^{(m_0)}$，$m_0\ge0$。
[R9 原权和精确 dyadic 幂式](R9-radial-odometer-and-nilpotent-approximants.md)给
$$
a_r=e^{-10-B_r},\qquad
B_r=\frac{280}{3}(16^r-1)-90\,8^r+300\,2^r-200.
\tag{1}
$$
对于 $r=0$，$10+B_0=20$；对于 $r\ge1$，$8^r\le16^r/2$，故
$$
10+B_r
=\frac{280}{3}16^r-90\,8^r+300\,2^r-\frac{850}{3}
\ge\frac{145}{3}16^r+300\,2^r-\frac{850}{3}
\ge20\,16^r.
\tag{2}
$$
所有权小于1。将 R9 的准确幂式应用到这个固定尾，
$$
C^{2^j}=I_{2^j}\otimes
\left[
\left(\prod_{s=0}^{j-1}a_{m_0+s}^{\,2^{j-s-1}}\right)
A^{(m_0+j)}
\right].
$$
于是
$$
\|C^{2^j}\|\le a_{m_0+j}
\le e^{-20\,16^{m_0}16^j}.
\tag{3}
$$
若 $2^j\le n<2^{j+1}$，由 $\|C\|<1$ 及 $16^j>n^4/16$，
$$
\boxed{\|C^n\|\le e^{-\gamma_{m_0}n^4},
\qquad \gamma_{m_0}=\frac54\,16^{m_0},\quad n\ge1.}
\tag{4}
$$
这里只用了完整实际幂，不是删回绕后的幂零模型。

以下称一个有界算子 $Z$ 满足条件 (F)，若存在 $A\ge1,a>0$ 使
$$
\|Z^n\|\le A e^{-a n^4}\qquad(n\ge0).
\tag{F}
$$

### 1.1 全实际主理想及有限矩阵放大

令 $\mathscr C=\{C\}'$。对任意 $R\in\mathscr C$，
$$
(CR)^n=C^nR^n,\qquad
\|(CR)^n\|\le e^{-\gamma_{m_0}n^4}\|R\|^n.
$$
线性项 $n\log^+\|R\|$ 可吸收到一半负四次项和一个固定常数内。因此每个 $CR$ 满足 (F)，包括无有限非零喷射假设的实际成员。

同样，对每个固定 $d$ 和 $\mathbf R\in M_d(\mathscr C)$，
$$
\mathbf Z=(I_d\otimes C)\mathbf R
$$
满足 (F)，因为 $\mathbf R$ 与 $I_d\otimes C$ 交换。这里不要求 $\mathbf R$ 的矩阵条目彼此交换。

### 1.2 已实际构造的极分解模型

[实际极分解模型](R12-appendix-actual-polar-half-range-model-and-completely-contractive-commutant-source.md)对每个已给的原准亲和 $P\in\mathscr C$ 构造
$$
CX=XT_P,\qquad
T_P=\rho(C),\qquad
\|\rho(F)\|\le\|F\|.
$$
$\rho$ 是实际幺代数同态，故
$$
\|T_P^n\|=\|\rho(C^n)\|\le\|C^n\|.
\tag{5}
$$
所以 $T_P$ 满足 (F)。该旧构造已证明 $T_P$ 单射且稠密像；这里不重新假定未知根。

### 1.3 有界整数次根和相似保持此界

若 $R^d=Z$，其中 $d\ge1$ 为整数且 $R$ 有界、$Z$ 满足 (F)，写 $n=dk+r$、$0\le r<d$，则
$$
\|R^n\|\le
\left(\max_{0\le r<d}\|R^r\|\right)A e^{-a k^4}.
$$
对 $n\ge2d$ 有 $k\ge n/(2d)$，有限多个小 $n$ 由常数吸收，故 $R$ 也满足 (F)。若 $Z$ 单射且稠密像，$R$ 同样单射且稠密像。

若 $S$ 为任意有界可逆算子，
$$
(S^{-1}ZS)^n=S^{-1}Z^nS,
$$
所以条件 (F) 也在任意这种相似下保持。常数允许依赖 $R,d,S$，没有声称统一常数。

## 2. 两个实际整函数及其全平面增长

设 $Z$ 满足 (F)。两个范数收敛级数
$$
\mathcal E_Z(z)=\sum_{n\ge0}\frac{z^nZ^n}{n!}=e^{zZ},
\qquad
\mathcal R_Z(z)=\sum_{n\ge0}z^nZ^n
\tag{6}
$$
对所有 $z\in\mathbb C$ 定义算子值整函数。后一式逐项望远镜并取范数极限，准确满足
$$
(I-zZ)\mathcal R_Z(z)=\mathcal R_Z(z)(I-zZ)=I.
\tag{7}
$$
所以 $\mathcal R_Z(z)$ 是实际 $(I-zZ)^{-1}$，不是形式逆。

令 $L=\log^+|z|$。对实数 $n\ge0$，
$$
nL-\frac a2n^4\le
\frac{3}{4(2a)^{1/3}}L^{4/3}.
$$
在 (6) 中忽略有利的 $n!$，得到
$$
\boxed{
\max\{\|\mathcal E_Z(z)\|,\|\mathcal R_Z(z)\|\}
\le K_a A
\exp\!\left[\frac{3}{4(2a)^{1/3}}
(\log(2+|z|))^{4/3}\right],
}
\tag{8}
$$
其中 $K_a=\sum_{n\ge0}e^{-an^4/2}<\infty$。这是全算子范数界，因此也适用于乘任意固定有界右来源 $X:E\to H$ 后的所有标量系数。

## 3. 自含射线引理

**引理。** 设整函数 $f$ 满足
$$
|f(z)|\le M\exp[C(\log(2+|z|))^{4/3}]
\tag{9}
$$
且对某条射线有
$$
|f(te^{i\theta})|\le B(1+t)^k,\qquad t\ge0,
\tag{10}
$$
其中 $k\ge0$ 为整数。则 $f$ 为次数不超过 $k$ 的多项式。

**证明。** 旋转变量后只需 $\theta=0$。固定 $0<\alpha<1/2$、$\varepsilon>0$。在外部割平面
$$
D=\{z:|z|>1\}\setminus[1,\infty)
$$
取 $\arg(-z)\in(-\pi,\pi)$，考虑
$$
F_\varepsilon(z)=\frac{f(z)}{z^k}
\exp[-\varepsilon(-z)^\alpha].
$$
在整个割平面及其两侧边界，
$$
\Re(-z)^\alpha\ge |z|^\alpha\cos(\pi\alpha)>0.
$$
射线两侧由 (10) 给 $|F_\varepsilon(t)|\le2^kB$；内圆 $|z|=1$ 上由 $f$ 的固定最大值控制，且指数模不超过1。令
$$
M_0=\max\{2^kB,\max_{|z|=1}|f(z)|\}.
$$
在外圆 $|z|=R$ 上，(9) 给
$$
|F_\varepsilon(z)|
\le MR^{-k}
\exp[C(\log(2+R))^{4/3}
-\varepsilon R^\alpha\cos(\pi\alpha)]
\longrightarrow0.
$$
对截断割域用最大模原理，再令外半径趋于无穷，可得
$|F_\varepsilon(z)|\le M_0$。固定 $z$ 后令 $\varepsilon\downarrow0$，
$$
|f(z)|\le M_0|z|^k\qquad(|z|>1).
$$
对任意 $n>k$ 用半径 $R$ 的 Cauchy 系数公式，再令 $R\to\infty$，第 $n$ 个 Taylor 系数为零。证毕。

这个证明不需要另外引用一个未展开的 Phragmén–Lindelöf 判据。增长尺度的作用是它小于每个固定 $R^\alpha$；射线两侧的角度费用由 $\alpha<1/2$ 明确支付。

## 4. 任意右来源的射线增长和核结论

令 $X:E\to H$ 为任意有界算子，$Z$ 满足 (F)。对于任意 $\theta\in\mathbb R$ 和整数 $k\ge0$，以下任一假设都推出同一个准确核关系：
$$
\begin{aligned}
&\sup_{t\ge0}
(1+t)^{-k}\|e^{te^{i\theta}Z}X\|<\infty,
\quad\text{或}\\
&\sup_{t\ge0}
(1+t)^{-k}\|(I-te^{i\theta}Z)^{-1}X\|<\infty
\end{aligned}
\quad\Longrightarrow\quad
\boxed{Z^{k+1}X=0.}
\tag{11}
$$
证明：对每个 $u\in E$、$v\in H$，将 §3 引理应用到
$\langle\mathcal E_Z(z)Xu,v\rangle$ 或
$\langle\mathcal R_Z(z)Xu,v\rangle$。它们次数不超过 $k$，故 (6) 的第 $k+1$ 个系数为零。由全部 $u,v$ 得 (11)。

若 $Z$ 单射，(11) 迫 $X=0$。特别对每个非零有界 $X$、每个相位和每个 $k$，
$$
\boxed{
\limsup_{t\to\infty}
\frac{\|e^{te^{i\theta}Z}X\|}{(1+t)^k}=\infty,
\qquad
\limsup_{t\to\infty}
\frac{\|(I-te^{i\theta}Z)^{-1}X\|}{(1+t)^k}=\infty.
}
\tag{12}
$$
若某个 limsup 有限，紧时间区间上的连续性会给 (11) 的全射线界，所以确实矛盾。

(12) 是 limsup 结论；本篇不把它加强成逐点趋于无穷，也不声称对相位有统一下界。对不单射的 $Z$，正确结论保留为 (11)，不删除可能的幂核。

## 5. 全部相似后仍无旋转增生性

**定理。** 若 $0\ne Z$ 满足 (F)，则对任意有界可逆 $S$ 和任意相位 $\theta$，
$$
\Re(e^{i\theta}S^{-1}ZS)
$$
既不是正算子，也不是负算子。

证明：设 $A=e^{i\theta}S^{-1}ZS$ 增生。因 $A$ 有界，对每个 $h$，
$$
\frac d{dt}\|e^{-tA}h\|^2
=-2\Re\langle A e^{-tA}h,e^{-tA}h\rangle\le0.
$$
故 $\|e^{-tA}\|\le1$，也即
$$
\|e^{-te^{i\theta}Z}\|\le\|S\|\|S^{-1}\|.
$$
在 (11) 取 $X=I$、$k=0$，得到 $Z=0$，矛盾。负算子情形把相位加 $\pi$ 即可。

由 (F)，$Z$ 拟幂零。因此 $0\in\sigma(S^{-1}ZS)\subset\overline{W(S^{-1}ZS)}$。数值域凸性和分离直线给进一步结论
$$
\boxed{0\in\operatorname{int}W(S^{-1}ZS)
\qquad(0\ne Z\text{ 满足 (F)}).}
\tag{13}
$$
若零不是内部点，便有经过零的支撑直线，使某个旋转实部单号，与上段矛盾。这里没有统一的圆盘半径。

这适用于 §1 的全实际 $C\mathscr C$、全部固定矩阵放大、真实 $T_P$ 及任何可能有界整数次根。它严格增加了[原主理想正锥稿](R12-appendix-actual-principal-ideal-empty-accretive-cone-and-tail-cost.md)未处理的任意相似范围，并覆盖不是原表示像内成员的可能根。

## 6. 实际闭逆的全来源预解障碍

额外设 $Z$ 单射且稠密像，令
$$
Y=Z^{-1},\qquad\operatorname{Dom}Y=\operatorname{Ran}Z.
$$
与 [R190 的准确闭逆域证明](R190-radical-inverse-resolvent-growth-and-slow-first-numerical-ranges.md)相同，$Y$ 是真实闭稠密算子；这里也可直接由
$Zx_n\to u,x_n\to v\Rightarrow Zv=u$ 看出闭性。
由 (7)，对每个复数 $\lambda$，
$$
(Y-\lambda I)^{-1}=Z(I-\lambda Z)^{-1}.
$$
这给空谱的实际逆，而非形式计算。

对 $s>0$ 定义
$$
B_s^\theta=(I+se^{i\theta}Y)^{-1}
=Z(Z+se^{i\theta}I)^{-1}
=I-(I+s^{-1}e^{-i\theta}Z)^{-1}.
\tag{14}
$$
对任意非零有界 $X:E\to H$ 及每个整数 $k\ge0$，由 (11) 得
$$
\boxed{
\limsup_{s\downarrow0}s^k\|B_s^\theta X\|=\infty.
}
\tag{15}
$$
否则 (14) 中的后一个实际整预解在对应射线上有多项式界，从而 $Z^{k+1}X=0$，矛盾。

因此这些标准预解不能在全空间强收敛；事实上取任意非零向量为秩一来源，即可排除该向量上的有界性。此结论不使用非零有限喷射。

也不可能有某个旋转的 $-Y$ 生成一个 $C_0$ 半群。为说明所需接口：若有半群 $U(t)$，强连续性和半群律给
$\|U(t)\|\le M e^{\omega t}$；对 $\lambda>\max(\omega,0)$，
$$
\int_0^\infty e^{-\lambda t}U(t)\,dt
=(\lambda I+e^{i\theta}Y)^{-1},\qquad
\|(\lambda I+e^{i\theta}Y)^{-1}\|
\le\frac{M}{\lambda-\omega}.
$$
积分的真实双向逆关系由在有限区间对生成元分部积分、再用闭性取得，完整步骤已在 R190 §5 写出。置 $s=1/\lambda$，即给
$\|B_s^\theta\|\le M/(1-\omega s)$，与 (15) 的 $X=I,k=0$ 矛盾。这里明确讨论的是无界闭逆的生成元资格；有界 $Z$ 本身当然生成指数半群，只是该族没有上述多项式增长控制。

## 7. 新范围、旧结论与仍须构造的根

[R230 的全交换子快型增长稿](R230-appendix-fixed-positive-normal-state-and-fast-entire-growth-for-all-commutant-tests.md)已经建立某些实际行和固定正常态的快型整函数上界。本篇不重做该正常态或有限窗口构造；本篇新增的是 §3 的全射线反推、§4 的任意右来源核关系，以及它们在实际 $T_P$ 和任何可能有界根上的应用。

R190 的既有闭逆结论依实际范数多项式代数内的非零有限喷射。本篇的原主理想结论无需这种喷射，且包含任意相似后的半平面障碍；(15) 的结论是明确的 limsup，未冒称 R190 那种具体系数给出的全相位逐点下界。

上述结果没有排除一般复有界平方根 $R^2=T_P$。它只说明这样的根若存在，任何旋转相似都不能增生，指数和整预解在每条射线上都有 (12) 的增长。也没有从这个障碍推出 $Y^2=CP^2$ 无解、共同分母不存在、或原普通不变空间已经产生。实际根和同一分母的双来源仍须继续构造；普通 Hilbert ISP 完成标准尚未达到。
