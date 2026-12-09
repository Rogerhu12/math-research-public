# 圆对称内在度量的旋转嵌入判据不能代替非旋转载体的排除

**状态：一手文献的适用范围复核；没有给出新的完成构造或全类否证。** Astra-new-mechanism-4fe8b2c7-20261202。

根路线要找的是具有内在 $S^1$ 作用的实际闭嵌入，其空间像允许不是绕某一直线旋转所得。这个区别决定哪些经典判据可用。

Andrew D. Hwang, *A Symplectic Look at Surfaces of Revolution*, L'Enseignement Mathématique 49 (2003), 157–172，[作者PDF](https://mathcs.holycross.edu/~ahwang/print/symplectic_look.pdf)，PDF第9页 Proposition 2.3，明确将 $|\varphi'|\le2$ 的充要条件限定为像是经典旋转曲面的嵌入。其前文已经区分抽象圆不变度量与空间旋转像。

Martin Engman, *A Note on Isometric Embeddings of Surfaces of Revolution*, [arXiv:math/0201172 v1](https://arxiv.org/pdf/math/0201172)，2002，§2 Proposition 1及§3 Theorem 3的字面陈述未写这项等变限制。这里核到的是该预印本，不声称已经核过2004年期刊全文或存在正式勘误。

同作者的后续正式论文 *The Spectrum and Isometric Embeddings of Surfaces of Revolution*, Canadian Mathematical Bulletin 49(2) (2006), 226–236，[DOI和全文](https://doi.org/10.4153/CMB-2006-023-7)，pp.227–229的§2、Proposition 2.1和Corollary 2.2，均明确要求嵌入像为旋转曲面；其摘要和§5的谱障碍也明确是等变嵌入障碍。因此本题使用的是这个明示量词的版本，不把早期摘要的一般措辞扩张成所有非旋转闭嵌入的否证。

直接看公式即可定位证明实际支付的内容。对
$$
g=ds^2+a(s)^2d\theta^2
$$
若额外要求
$$
X(s,\theta)=(a(s)\cos\theta,a(s)\sin\theta,z(s)),
$$
等距条件才化为 $a'(s)^2+z'(s)^2=1$，从而 $|a'|\le1$。作用—角坐标中 $\varphi=a^2$、$d\tau=a\,ds$，故 $\varphi'=2a'$。这个计算既没有证明任意嵌入必须有上述形式，也没有把内在圆作用延为欧氏空间旋转。

对应的极盘总曲率恒等式本身始终是内在事实：
$$
\int_{\{0\le s\le x\}}K\,dA=2\pi(1-a'(x)).
$$
但是由旋转嵌入推出该积分非负时，仍使用了刚才的额外空间形式。可直接使用恒等式，不可悄悄添加那个空间量词。

对当前工作，127维径向张量与任意完整材料配准仍定义一个内在圆对称目标；需要实际解出容纳固定非圆腰和正宽肩的整个闭物。所核文献不会自动给这个解，也不足以排除它。新的联合物形、配准、公共张量和真实直径方向继续直接处理该全域问题；真正全管、同相宏观运动、完整固定 $g$ 与冻结精化仍须同一对象通过。
