# 原43底层的结构性消失：共同p标记、权二整商与完整CM轨道

**结论。** 在[两split原系统](2026-11-29-two-split-euler-system-residual-selmer.md)的原假设、固定Q定义驯退化测试和一次固定整格下，E=389a1、K=Q(√−43)、h=(p−1)/2、j=h+1、ψ((α))=α^j所得底类满足

\[
 \overline\kappa_1=0.
 \tag{Z0}
\]

排除的只是该文已经排除的固定有限素及p≥11的非异常条件。这关闭“用原底类非零完成主目标”的具体入口；原条件Selmer桥仍是正确条件命题，但不能从这个底类支付其非零前提。本节**不**把含真实p次环类方向的导数一并判零。

## 1. 残余CM表示与唯一有理收缩

记U为原θ_ψ的二维剩余表示，采用与Tate模块一致的算术规范。在G_K上U=χ⊕χ^c。K类数一，p惰，ψ((α))=α^j，2j=p+1；因此逐主理想直接得到

\[
 \chi^2=\omega,\qquad
 \chi\chi^c=\omega^j,\qquad
 \det U=\epsilon_K\omega^j.
\]

ω是模p圆分角色，ε_K=χ_−43，ω^h=χ_−p。故作为G_Q表示，

\[
 U\otimes U(-1)
  =\mathbf1\oplus\epsilon_K\oplus\chi_{-p}
                      \oplus\epsilon_K\chi_{-p}.
 \tag{Z1}
\]

四角色互异，特别平凡商唯一。U在p的惯性是两个不同的niveau-2角色，且在G_Q上绝对不可约。原η₁分量正对应(Z1)中前两项；其K上类记x，Q上的平凡分量由x+cx读取。下面先证明这个和为0，再用原系统自身的一次导数互反排其差。

## 2. 真正的共同p标记映射

在p可逆的特征零模曲线上，π:Y₁(Mp)→Y₁(M)附加一个非零p分点v。其有限étale推前的k系数置换层，按p-diamond的r次角色取分量P_r；因p−1为单位，该投影是整的。对0≤r≤p−1有真实层映射

\[
 \phi_r:P_r\twoheadrightarrow\operatorname{Sym}^r A[p],
 \qquad [v]\longmapsto v^{[r]}.
 \tag{Z2}
\]

对偶的齐次多项式若在全部F_p²直线上为零，在r≤p−1范围内即为零，所以(Z2)满。除幂与通常对称幂间的r!都是p单位。

三腿取r₀=p−1=2h、r₁=r₂=h。上方**同一个v**的小对角在有限推前后，纤维张量为

\[
 \sum_{v\ne0}v^{[2h]}\otimes v^{[h]}\otimes v^{[h]}
 =-(p-1)[12]^h[13]^h.
 \tag{Z3}
\]

可直接核：除以p−1后对P¹(F_p)取代表(t,1)和(1,0)。总次数为2(p−1)；有限域幂和只留下t^(p−1)项，最高项与无穷代表抵消。该系数中binom(p−1,i)=(−1)^i，恰是右端两个行列式。也可将第一条线性型送至e₁，剩余和Σ_s(a+bs)^h(c+ds)^h=−b^hd^h。这个恒等式是全部张量的等式，不是一个模p特征值的类比。

高权与权二的额外Tate差为(2h+h+h)/2=p−1；μ_p^(⊗(p−1))有规范平凡化：改变Weil生成元乘a∈F_p×，其(p−1)次幂不变。因此(Z3)无遗漏的χ_−p扭曲。

有限推前、Gysin和étale Abel–Jacobi的边界映射自然性，把原共同标记的权二小对角送至原端点Det类，乘一次固定单位−(p−1)。三个非Eisenstein h¹投影消去Gross–Schoen的低坐标补项；所有原驯退化、两条389旧映射在两边执行同一真图。

### p处Hecke方向

(Z2)与完整U_p相容。点级U_p遍不等于〈v〉的p子群H，标记送至φ_H(v)；下层T_p多出的H=〈v〉项为0^r=0（本处r>0）。所以φ_rU_p=T_pφ_r，无额外p幂。

若按原协变T′记号书写，须用反向同源而非把正向公式照抄。Castella–Do Remark2.1.1中的pr₁,*pr_p^*在点级用对偶同源\widehatφ传标；Y₁(Mp²)上pr₁标pQ、pr_p标Q modH，恰有\widehatφ(Q modH)=pQ。同样只漏掉送为零的那条p线。prime-to-p旧图的可能ℓ^r标量必须在两边同留，均是本处的驯单位。

## 3. 满商与同一个二维Hecke头

开曲线上的层核给H²=0，因此(Z2)在H¹上满；到非Eisenstein块后尖点边界为零，等于proper parabolic H¹。随后取原完整Hecke特征商仍满。

两CM腿权k=h+2满足3≤k≤p−1，p∤43，余表示绝对不可约。Edixhoven的乘一结果在Kilford–Wiese Th1.2、Prop2.3及Edixhoven–Couveignes等Th2.5.7中以完整Hecke形式给出：对应weight2、level43p的m₂在J₁(43p)[m₂]中只有一份U。Kilford–Wiese Prop2.1进一步明确给Tate模块的**余商头**V/m₂V也是二维，且局部Tate模块在整Hecke代数上自由秩2。这里不需要ordinary假设；不能仅凭socle二维猜head二维。

因而任何从这个实际H¹经(Z2)到原U的满商，与任何char0本原weight2商的image lattice约化，均经过**同一个二维头**。在固定Galois识别下，两者只差单位标量。原389旧重数先用既定退化分别送到43层，不能在更大层直接冒用乘一。

第一腿另行处理，不能把weight p+1套到k≤p−1。p普通且a_p(E)≠±1，原两p-old图的Gram矩阵为

\[
 \begin{pmatrix}p+1&T_p\\T_p&p+1\end{pmatrix},
\]

其行列式模原特征为1−a_p(E)²单位，给真整直和。p-new的平凡nebentype weight2部分只有U_p=±1，不属于原块；固定level389其它特征形在原已排的有限同余素外也不属于它。原块只剩E的单位根α稳定化，整阶是Z_p，故其二维头就是E[p]。φ_(p−1)及原f的残商与这一真实权二商也只差单位。

## 4. 一对真正对偶的权二提升

取通过原m₂的任一特征零weight2本原提升G。它的nebentype为

\[
 \epsilon_K\chi_{-p},
\]

导子恰43p，所以level43p上无旧形重数。取其复共轭形式\bar G；有ρ_\bar G≅ρ_G^∨(1)。由(Z1)，U^∨(1)≅U。

还要核坏处的完整特征。p处若G或\bar G ordinary，局部余表示便可约，与U的niveau-2不可约性矛盾；所以两者U_p模极大理想均为0。43处惯性为1⊕ε_K，p′惯性的不变量一维；它的Frobenius读数由同一个余U决定，故两者U₄₃也与原特征相同。这样\bar G确实经过同一个包含坏处的m₂，而非只有素外同余。

令T_G、T_\bar G为真实H¹到两个char0商的像格。特征零对偶配对可乘一个标量使矩阵内容为1；模极大理想若有核则由U绝对不可约迫整张量配对全零，矛盾。因此有本原完美整收缩

\[
 T_G\otimes T_{\bar G}(-1)\longrightarrow\mathcal O.
 \tag{Z4}
\]

它约下正是(Z1)的唯一平凡商。可扩张系数域以同时放入全部提升；原x在有限剩余域上的零与否不会被这种忠实域扩张改变。本步骤不把有分母的特征零幂等直接约化：先取image lattice，再使用实际满商和二维头。

经(Z3)及这些三腿单位比较，原x+cx的非零等价于权二共同标记小对角的(Z4)收缩非零。

## 5. 收缩的几何支撑是完整有理CM轨道

在有理系数中，(Z4)来自Jacobian极化及G的Hecke投影，首腿是E投影和真实p-old退化。可先取固定nebentype的diamond投影，再用好素数T_ℓ的有限线性组合实现G投影。理由是不同本原特征零Galois表示的character线性独立；Chebotarev使好Frobenius迹向量张成全部有限维坐标空间。可让所选ℓ避开任意有限的旧退化度数集合。

每个这样的Hecke图与原小对角相交，给总度数ℓd的自同源，且ℓ∤d。该度数非平方，故不可能是整数乘法；交点椭圆曲线有CM。图、diamond、旧退化均定义于Q，所以推到X₀(389)后是完整Q-Galois CM轨道及尖点的有理线性组合。系数域线性或Q_p线性组合不改变“每个有理轨道的E像为零”的结论。

补项可具体核：取Q定义的尖点零循环作每腿基点。在本处其次数可选为p单位（先取合适∞尖点轨道）；若第一腿固定，E像为O；若第二或第三腿固定，Hecke及退化保尖点，另一相交腿也只能是尖点；若两腿都固定，相关线丛从常值点拉回为平凡，交类0。因此没有未支付的任意基点或canonical divisor贡献。

## 6. 389处的全部CM轨道逐层消失

令γ:X₀(389)→E，γ(∞)=O。E有理torsion为0，故γ(0)=O；其Atkin–Lehner符号为−1，所以γw₃₈₉=−γ。

更一般，设N=389，考察任一CM域及任一CM pair(A,C_N)的完整Q轨道。按source CM阶的N导子深度分类。

深度0的水平N边：若N split，两种相反定向的全Pic轨由w_N与复共轭同时交换，因此合成的Q全轨由w_N稳定；若N ramified，唯一水平轨本身稳定；inert没有水平边。故这些完整Q轨的γ和均为零（先在E(Q)⊗Q中除2即可）。

对每个固定j(A)，所有N+1条N线的γ和，是遗忘N线映射的trace。它随j给代数映射X(1)=P¹→E，必为常值；在尖点其值为O，故全部边之和恒为O。

从一个Pic(O_c)轨出发，下降N边构成一个Pic(O_Nc)轨。可由局部单位商的传递作用直接看到；有额外CM单位时，每个轨的稳定子大小相同，先按真实正整数重数求和即可。深度0从“全部边之和0”减去已知水平轨，得到下降Q全轨为0。

深度a≥1恰有一条上升边，w_N将它送到上一层已证明为零的下降轨；其余下降边再次构成一个全Pic轨。从总边之和减去上升轨，归纳得到每层下降轨也为零。

因此**每一个**X₀(389)上的有理CM全轨均在E(Q)⊗Q中为0。额外驯标记下推只使这些轨道带常整数重数。这里的有理除法仅用于证明特征零结果为0，未声称轨道度数或类数是p单位。

## 7. 回到原整类，并用已证互反去掉反号

第5–6节给权二收缩的特征零Abel–Jacobi为0。它原本来自本原整收缩(Z4)，而H¹(Q,T_E⊗O)无极大理想挠：E[p]的大像给H⁰(Q,(T_E⊗O)/ϖ)=0，长正合列即可证明。因此该收缩的整类为0，约下亦为0，遂

\[
 x+cx=0.
 \tag{Z5}
\]

原两split证明§§4–5的(S7)–(S9)已经**无条件**给x−cx=0，所需的是rank E(Q)=2而不是Sha有限：通常p处finite空间一维，故有非零有理strict Kummer类y。若x−cx非零，实际joint Chebotarev可取e=1、B=2的split q，使它和y的finite读数均非零；原第一导数的两个共轭局部贡献读取其差。p处因y strict为0，389处H¹=0，其余处两类未分歧；全局互反矛盾。

这一反号排除没有调用原η₁的p处finite条件，也没有用一个秩零twist冒作p处控制。结合(Z5)，因p奇得x=0，即(Z0)。

## 8. 下一对象必须保留的真实野方向

对于真实p次环类C_q，R=(O/p^b)[C_q]，γ为生成元，原反圆分角色ρ_ac仍非平凡。对满G_K作用有

\[
 \operatorname{Hom}_{R[G_K]}(R(\rho_{\rm ac}),R_{\rm triv})
   =\operatorname{Ann}_R(\gamma-1)=RN_q,\qquad
 N_q=\sum_{\sigma\in C_q}\sigma.
\]

所以本节的平凡系数Chow收缩只能看到完整augmentation/norm，不能把原D_qκ_q=N_qb_q中的下降后b_q读作同一个底层值。它不是“换一个半单socle”能恢复的对象。

接续研究取真实split q的足够深p层和原导数D_q；以原q,qt,qu,qtu四层（及其全部下层）做Shapiro唯一下降，保t,u与q双向分裂。若下降后的原类非零，仍可通过带q定位零的strict测试和奇偶性建立有限Sha界。该类的跨p非零尚须独立证明，本节没有把它从底层零中推出来。

## 来源与核验

- [原端点与四层Selmer桥](2026-11-29-two-split-euler-system-residual-selmer.md)，特别(S7)–(S9)与§8。
- [Kilford–Wiese, On the failure of the Gorenstein property for Hecke algebras of prime weight](https://epub.uni-regensburg.de/13830/1/22-2006.pdf)，Th1.2、Props2.1/2.3：完整Jacobian乘一及二维余商头。
- [Edixhoven–Couveignes等, Computational Aspects of Modular Forms and Galois Representations](https://www.math.u-bordeaux.fr/~jcouveig/publi/book.pdf)，Th2.5.7，明确给所有Hecke算子及diamond的weight2实现和k<p的乘一。
- [Castella–Do原作者稿](https://web.math.ucsb.edu/~castella/Schoen-cm.pdf)，§2.1、Remark2.1.1的协变图箭头；本节的p标记相容在点级另证。
- (Z3)、完整Q-CM轨道的火山归纳、整收缩的内容与无挠返回均在本节直接证明，不依靠未核三重积高度公式。

本节为纯证明与原始文献核验，无本地数学执行。
