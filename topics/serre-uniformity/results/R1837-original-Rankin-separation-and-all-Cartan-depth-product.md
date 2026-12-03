# R1837：原伴随 Rankin 分辨与全部异常整 Cartan 深度的统一乘积界

2026-12-04。设 $E/\mathbf Q$ 非 CM，$p>37$ 的剩余像不满。按 Furio–Lombardo 的正规化子归约，$K$ 为原非裂 Cartan 商二次域，$\varepsilon=\varepsilon_K$。此处只需像落在正规化子并有非平凡商号，且 $p$ 在 $K$ 未分歧惰性。记 $j=j(E)\ne0,1728$，定义平方自由整数，空积为一：
$$
 R=\prod_{\substack{q\ {\rm prime},\ q\ge5:\\
 v_qj<0\ \mathrm{or}\ 
 (v_qj\ge0\ \mathrm{and}\
 [\,3\nmid v_qj\ \mathrm{or}\ 2\nmid v_q(j-1728)\,])}}q .
$$

**定理。** 任给 $\epsilon>0$，存在只依赖 $\epsilon$ 的常数，原曲线有一个 $q\nmid6pR$，满足
$$
  \varepsilon(q)=-1,\qquad
  a_q\ne0,\qquad q\ll_\epsilon R^{1+\epsilon},\qquad p\mid a_q .       \tag{1}
$$
这里 $a_q$ 是 $E$ 在 $\mathbf Q_q$ 的一个真正好约化二次扭的整数 Frobenius 迹，换好扭至多改号。于是对全部有理 $j$，
$$
                       p\ll_\epsilon R^{1/2+\epsilon}.                \tag{2}
$$
若 $p\equiv1\bmod12$ 且 $j$ 整，$D=|\operatorname{disc}K|$，则
$$
                  p\ll_\epsilon D^{1/2+\epsilon},\qquad
                  D\gg_\epsilon p^{2-\epsilon}.                       \tag{3}
$$
更强地，§§5–7 的 (11) 把 (2) 左侧换成同一条原曲线全部 $p>37$ 异常素数的实际整 Cartan 深度幂之积。(3) 量化实际商域的判别式增长。没有得到 $D$ 或 $R$ 的绝对上界。使用 Hoffstein–Lockhart 的无例外形式时允许常数无效。

## 1. 原曲线、二次扭与局部导子

记 $V$ 为 $E$ 的秩二 Weil–Deligne 参数，在每处 $q$ 可取辅助 $\ell\ne q$；采用酉归一化以论 $L$ 函数，End 参数不受该归一影响。置
$$
 A=\operatorname{End}(V)=1\oplus\operatorname{Ad}^0(V),\qquad B=A\otimes\varepsilon.
$$
两者在 $E$ 的一切二次扭下不变。以 $a_q(A)$ 表示 Artin 导子指数，勿与迹混淆。

对 $q\ge5$ 潜好处，惯性作用有限、驯、循环，稳定化指数为 $d=12/\gcd(12,v_q\Delta_{\min})\in\{1,2,3,4,6\}$。这从极小短式在最大未分歧底上作好模型伸缩得到。$3v_q(c_4)-v_q\Delta_{\min}=v_qj$，$2v_q(c_6)-v_q\Delta_{\min}=v_q(j-1728)$，所以 $3\mid v_qj,\ 2\mid v_q(j-1728)$ 恰为 $6\mid v_q\Delta_{\min}$，即 $d=1,2$。$d=2$ 时惯性为 $[-1]$，在 $\mathbf Q_q$ 上作一个分歧二次扭即好，因奇 $q$ 只有一种分歧二次惯性型。$d=1,2$ 时 $A$ 不分歧。若 $d>2$，原惯性发生元的两个本征值不同，其中心化子维二，故 $A$ 驯导子指数二。

若 $q\ge5$ 且 $v_qj<0$，至多二次扭后为 Tate，$A$ 的有限惯性平凡，单幺幂对数为矩阵空间上 $X\mapsto[N,X]$，其中 $N$ 为二阶非零幂零矩阵。其核维二，故 $a_q(A)=2$。对 $\varepsilon$，$p$ 处不分歧由 [R5](R5-quadratic-self-twist-and-inertness.md)。其它 $q\ge5$，在 Tate 处模 $p$ 无非平凡 $p$ 元，因正规化子阶素于 $p$；其惯性像是标量，$\varepsilon$ 不分歧。在潜好处若 $\varepsilon$ 分歧，真正的有限循环惯性发生元模 $p$ 在外陪集，行列式为一。外元平方为负行列式乘单位阵，故该元有阶四；模 $p$ 在此有限 $p'$ 群上忠实，得 $d=4$。在 $A$ 上它的本征值为 $1,1,-1,-1$；乘 $\varepsilon$ 后仍有两个不变量。由此
$$
              a_q(A)=a_q(B)=2\,\mathbf1_{q\mid R}\qquad(q\ge5).        \tag{4}
$$
二、三处用绝对指数。任何有理椭圆曲线的导子在 $2,3$ 的指数至多 $8,5$。有限惯性部分的张量界 $a(U\otimes T)\le\dim(T)a(U)+\dim(U)a(T)$ 可逐上分歧群用不变量余维不等式后积分得到；如有 Weil–Deligne 幂零算子，先对有限惯性用此界，再加至多表示维数的单幺幂修正。原椭圆参数有限部分导子不超过其完整导子。$\varepsilon$ 为有理二次特征，在二的导子指数至多三、三的至多一。因此 $A,B$ 在二三的导子指数有绝对上界。无穷处 gamma 参数只取权二椭圆参数的 End 及其符号扭。两个次数四 $L$ 函数的有限导子都至多 $C R^2$。

后面要用新形式的**水平**，再选一个全局二次扭。对每个 $q\ge5,\ q\nmid R$，原曲线或好或有中心 $[-1]$ 惯性；以需要去掉 $[-1]$ 的有限个素数的乘积作有理二次扭，就能同时得到好约化。其它奇素因子作单位只给未分歧扭。在 $q\mid R$，任何二次扭的导子指数至多二，因只有驯潜好或二次潜乘法。在 $2,3$ 用同一绝对界。因此所得 $F/\mathbf Q$ 的水平满足
$$
                        N_F\le 2^8 3^5 R^2 .                          \tag{5}
$$
没有把原曲线冗余二次扭可引入的水平塞进 (2)。所有原来 $q\nmid6pR$ 的局部好扭也可同时取 $F$；二次标量保留商号和模 $p$ 迹零与否。

## 2. 完整 Euler 多项式的比较

令 $\pi$ 为 $F$ 对应的权二、平凡中心特征的酉尖自守表示。两个原始 $L$ 函数为
$$
\begin{aligned}
 {\mathscr A}(s)&=L(s,\pi\times\widetilde\pi)=\zeta(s)L(s,\operatorname{Ad}\pi),\\
 {\mathscr B}(s)&=L(s,\pi\times(\widetilde\pi\otimes\varepsilon))
                   =L(s,\varepsilon)L(s,\operatorname{Ad}\pi\otimes\varepsilon).
\end{aligned}
$$
这是特征零原自守表示的 Rankin–Selberg 卷积。局部 Langlands 对张量对的 $L$ 因子、$\epsilon$ 因子的相容性及椭圆模形式的局部—整体相容，给原始卷积的导子即 §1 的 $A,B$ 导子。因为 $F$ 非 CM，$\pi$ 不是二面体诱导，Gelbart–Jacquet 的 $\operatorname{Ad}\pi$ 是 $\mathrm{GL}_3$ 尖自守表示。故 $\mathscr A$ 有 $s=1$ 的简单极点而 $\mathscr B$ 整。也可检查 $\pi\ne\pi\otimes\varepsilon$：开像给 $V_\ell F|_{G_K}$ 仍绝对不可约；比较特征零 Frobenius 后，若有该自扭，其非标量交织算子会在 $G_K$ 上交换，矛盾。两卷积具通常的次数四函数方程。

对 $q\nmid6pR$，$F$ 真好。若 $\varepsilon(q)=1$ 两 Euler 因子一致。若 $\varepsilon(q)=-1$ 且 $a_q(F)=0$，设原两根为 $\alpha,\beta$，则 $\beta=-\alpha$，$A$ 的四个归一根是 $1,1,-1,-1$，乘 $-1$ 后整个多项式一致，包括全部素数幂系数。若 $\varepsilon(q)=-1$、$a_q(F)\ne0$，$A$ 的一次迹为 $a_q(F)^2/q>0$，$B$ 为其负。此时 $p\mid a_q(F)$：原残余 Frobenius 在正规化子外，而外元在线性表示上迹零，二次扭只乘一个符号。Hasse 给 $p^2\le4q$。

## 3. 删除 Euler 因子后的主项与误差

置 $S=\{q:q\mid6pR\}$，右上角 $(S)$ 表示删除这些有限因子。固定非负、非零 $w\in C_c^\infty((1/2,1))$，其 Mellin 变换 $\widehat w(1)>0$，在定宽带中竖向任意次幂衰减。

Hoffstein–Lockhart Theorem 0.2 及其后印页 164 的 Remark，明列全纯权 $k$ 时只须用 $kN$ 代 $\lambda N$；原始定理不要求 $N$ 无平方因子。任给 $\eta>0$，允许一个例外、把它吸收到无效常数的结论给
$$
                  L(1,\operatorname{Ad}\pi)\gg_\eta (2N_F)^{-\eta}.
$$
所用为原始伴随 $L$ 值；该文印页 162 的 Gelbart–Jacquet $F$ 及局部修正区分原始伴随和含不完全局部因子的卷积。由 (5) 右侧 $\gg_\eta R^{-2\eta}$，重标参数可写 $R^{-\eta}$。不用有效零点自由区域。

各有限处 Euler 局部倒根绝对值至多一。好和有限潜好时这是 Hasse 与到好域后 Frobenius 的纯性，在有限惯性时再取不变量。Tate 型的酉参数为 Steinberg 扭，其 End 在幂零核上的两个根为 $1,q^{-1}$，各至多差未分歧单位相位。对 $A,B$ 的各删素，$\sigma=1/2$ 线上逆局部乘子至多 $(1+q^{-1/2})^4$。在 $s=1$，$A$ 的逆乘子绝对值至少 $(1-1/q)^4$。任给 $\eta>0$，充分大 $q$ 的这两因子分别 $\le q^\eta$、$\ge q^{-\eta}$；乘遍 $q\mid R$ 得 $O_\eta(R^\eta)$、$\gg_\eta R^{-\eta}$。额外的 $2,3,p$ 各只需绝对常数，即使 $p\nmid R$ 也不引入 $p^\eta$ 损失。自对偶的实根绝对值至多一，非实根成共轭对，所以 $A$ 的各局部逆乘子在 $s=1$ 处为正。故
$$
       r_S=\operatorname{Res}_{s=1}{\mathscr A}^{(S)}(s)
                                      \gg_\eta R^{-\eta}.             \tag{6}
$$

在 $\sigma>1$，两个原始 Euler 乘积由 $\zeta(\sigma)^4$ 一致控制。在固定宽临界带，用原始函数方程、固定无穷型的 Stirling 界及 Phragmén–Lindelöf 凸性，得
$$
 |{\mathscr A}^{(S)}(\tfrac12+it)|+|{\mathscr B}^{(S)}(\tfrac12+it)|
                   \ll_\eta R^{1/2+\eta}(1+|t|)^{C_\eta}.            \tag{7}
$$
具体地，$\sigma=1+\eta'$ 绝对有界，$\sigma=-\eta'$ 经函数方程为 $O_{\eta'}((C R^2)^{1/2+\eta'}(1+|t|)^{C'})$。以 $(s-1)/(s+2)$ 乘 $\mathscr A$ 去极点，在中线解回乘数有绝对上界。插值给原始函数的 $Q^{1/4+O(\eta')}$，再乘上述删素因子、取足够小 $\eta'$ 得 (7)，其中 $Q$ 为原始算术导子。

把 $\mathscr A^{(S)}-\mathscr B^{(S)}$ 的 Dirichlet 系数记 $d_m$。Mellin 反演并移线至 $1/2$ 得
$$
       \sum_m d_m w(m/X)
        =r_S\widehat w(1)X+O_\eta(R^{1/2+\eta}X^{1/2}).              \tag{8}
$$
若没有 $q\le X$ 满足 (1) 的局部见证，则 §2 的**完整** Euler 因子在 $q\le X$ 全相同（$q\in S$ 的均已删去），故 $d_m=0$ 对一切 $m\le X$ 成立。由 (6)–(8) 得 $X\ll_\eta R^{1+4\eta}$。取超过此上界的 $X$，必有 (1) 的素数；$\eta$ 可任意小。$R=1$ 时同一证明全为绝对常数（固定 $\epsilon$）。再用 $p^2\le4q$ 得 (2)。

## 4. 判别式范围、原真曲线与余缺

若整 $j$ 且 $p\equiv1\bmod12$，[R1815](R1815-original-variable-Cartan-field-and-exact-integral-twist-conductor.md) 的同一全局扭在奇 $q\nmid D$ 好、奇 $q\mid D$ 有阶四惯性；也可由 $I_q\cap C$ 中行列式一的惯性阶整除 $p+1$ 和 $(12,p+1)=2$ 判断 $q\ge5$ 的非中心型。$q=p$ 至多二次扭后好。故 $R=\prod_{q\mid D,\ q\ge5}q\le D$，给 (3)。此时整 $j=t^3$，$q\ge5$ 的支撑正由 $v_q(t^3-1728)$ 奇的 $q$ 组成。因此原曲线还需满足 $R\gg_\epsilon p^{2-\epsilon}$。对一般同余类，若 $p\in R$，其余支撑仍须提供 $R/p\gg_\epsilon p^{1-\epsilon}$；仅把特征素数本身放进坏支撑不足以容纳无限原序列。

[R1325](R1325-original-virtual-Artin-witness-and-superquadratic-discriminant.md) 用原二或四挠的有限 Artin 表示在若干分支给更强指数，其中的 $D$ 是二挠符号域判别式，也要核该分支其他假设。这里不用二挠符号域异于 $K$ 或模四满，且非整 $j$ 的 Tate 素数也含在同一真正导子内。分辨素数的上界 (1) 在 $R$ 增大时增长。若能对同一原分支独立获得 $R\le C p^{2-\delta}$、某固定 $\delta>0$，(2) 会直接给绝对 $p$ 上界；这里没有得到这种相反控制。

Rolen 的 2011 预印本曾提出更小的 $1/4$ 次方坏素乘积界，作者在 arXiv 明示因 (14) 错误而撤稿。其初稿 (14) 对带 $\chi(n)$ 的有符号和使用逐项上界，(8) 比较的是两个原始卷积的函数方程，未使用那一步。

## 5. 整层外元与同一好扭

以 $\mathcal P$ 记同一条原曲线的全部 $p>37$ 异常素数，此集有限（Serre 开像）。记 $\varepsilon_p$ 为该素数处实际正规化子商域的二次特征。以 $b_p\ge1$ 记同一条曲线 $p$ 进 Tate 格可落在整非裂 Cartan 正规化子的最高模 $p^{b_p}$ 层。若层数无界，整基变换群紧且可行变基集合闭而递减，会使整像完全在正规化子内，与开像矛盾。置 $P=\prod_{p\in\mathcal P}p^{b_p}$，空积取一。下面加强 (2) 为
$$
               \boxed{P\ll_\epsilon R^{1/2+\epsilon}},               \tag{11}
$$
并由此得到
$$
       \prod_{q\mid R,\ q\notin\mathcal P}q
             \gg_\epsilon P^{2-\epsilon}/\operatorname{rad}(P)
             \gg_\epsilon P^{1-\epsilon}.                            \tag{12}
$$

按 §1 取同一个全局二次扭 $F$，在 $6R$ 外好、$N_F\le2^8 3^5R^2$。中心标量不改变这些整数层和商号。任取 $q\nmid6R$，若 $q\ne p$ 且 $\varepsilon_p(q)=-1$，则
$$
                              p^{b_p}\mid a_q(F).                     \tag{9}
$$
证明：在实现 $b_p$ 的整基里，模 $p^{b_p}$ 的正规化子是未分歧二次代数单位与该代数对合的半直积。其商号约化到模 $p$ 同一商号。每个外元 $x\mapsto u\bar x$ 的 $\mathbf Z/p^{b_p}$ 线性迹为零（扩标量后矩阵反对角），故真正的好 Frobenius 迹满足 (9)。若 $q=p\in\mathcal P$ 且 $q\nmid 6R$，则 $F$ 在 $p$ 好超奇异。实际上好普通时惯性半单化为 $1,\chi_p$，有非零单幺幂则模像阶被 $p$ 除，若没有则有阶 $>2$ 的分裂射影元，两者均与非裂正规化子包含矛盾。好超奇异在 $p>37$ 时满足 $a_p(F)=0$（$p\mid a_p$, Hasse）。因此任何 $q\nmid6R$ 若已知 $a_q(F)\ne0$，必自动避开 $\mathcal P$ 中的这个 $q$，应用 (9) 不会把不同素数上的 Tate 匹配混为一谈。

## 6. 同一有限多二次群的解析投影

令 $L$ 为全部 $\varepsilon_p$ 的商域的合成，$H=\operatorname{Gal}(L/\mathbf Q)$。$X=\widehat H$ 恰是所给各二次角色生成的群。每个 $\psi\in X$ 的奇分歧素数只能来自 $6R$；在 $q\ge5$ 处分歧时，至少一个真实 $\varepsilon_p$ 分歧，本文 §1 的原惯性核对给固定 $F$ 的真实惯性 $C_4$（若 $p=q$，$\varepsilon_p$ 在 $p$ 原来不分歧）。于是每个 $A\otimes\psi$ 的 $q\ge5$ 局部导子仍精确为 $2\mathbf1_{q\mid R}$，其中 $A=\operatorname{End}(V_\ell F)$ 取酉归一化；二三由统一常数控制，参见本文 (4)。$X$ 的所有二次特征导子整除 $24R$（二处至多 $8$，三处至多 $3$，每个 $q\mid R$ 至多 $q$），由中国剩余定理有 $|H|=|X|\le 8\cdot 2^{\omega(R)}\ll_\eta R^\eta$。后一不等式可将 $q$ 充分大时的 $2\le q^\eta$ 逐素相乘，剩余有限个小素数计入 $\eta$ 常数。

设 $\pi$ 为 $F$ 的权二酉自守表示，$S=\{q:q\mid6R\}$。不需要把 $\mathcal P$ 全加进 $S$。对 $h\in H$ 置
$$
 {\cal T}_h(s)=\frac1{|H|}\sum_{\psi\in X}\overline{\psi(h)}
                   L^{(S)}(s,\pi\times(\widetilde\pi\otimes\psi)).
$$
零特征项就是 $\zeta(s)L(s,\operatorname{Ad}\pi)$ 删除 $S$ 后的函数，具简单极点；所有非平凡 $\psi$ 项整，因同一 $F$ 非 CM。本文 (5)–(8) 中的极点残数下界、凸性与删素常数现对全部 $\psi$ **一致**，导子 $\le C R^2$ 且无穷型只两种。对每个 $\eta>0$，重标指数后，平滑移线给
$$
 \sum_m T_h(m) w(m/Y)
   =\frac{\operatorname{Res}_{s=1}L^{(S)}(s,A)}{|H|}
                   \widehat w(1)Y
      +O_\eta(R^{1/2+\eta}Y^{1/2}),\qquad
 \frac{\operatorname{Res}_{s=1}L^{(S)}(s,A)}{|H|}\gg_\eta R^{-\eta}.
$$
误差在 $|H|$ 个 twist 上取平均，没有乘一个遗漏的 $|H|$。固定足够大的 $\epsilon$ 常数并取 $Y=C_\epsilon R^{1+\epsilon}$，在前式中先取足够小的 $\eta$，主项严格大于误差。故存在某个 $m\le Y$ 使 $T_h(m)\ne0$。在删素之外原始 Euler 系数满足 $a_{A\otimes\psi}(m)=\psi(m)a_A(m)$，包括每个素数幂。角色正交遂给出
$$
     (m,6R)=1,\qquad \operatorname{Art}_{L/\mathbf Q}(m)=h,
                      \qquad a_A(m)\ne0 .                             \tag{10}
$$
这里 $m$ 是整数，论证无需在某个完全指定的多二次 Frobenius 类中取得同样小的一个素数。

## 7. 应用每个真实商域皆虚二次

取 **同一个复共轭** $h=c|_L$。所有原 $\varepsilon_p$ 都是奇二次特征，[R5](R5-quadratic-self-twist-and-inertness.md) 对每个真实商域证明其虚性；也可直接用复共轭的两个 $\mathbf F_p$ 本征值 $1,-1$，它不属于非裂 Cartan，故 $\varepsilon_p(c)=-1$。不论这些二次域间是否有偶数个的乘积关系，(10) 此时都确保 $\varepsilon_p(m)=-1$ 对所有 $p\in\mathcal P$ 同时成立。

写 $m=\prod q^{a(q)}$。乘法性及 $a_A(m)\ne0$ 使每个 $a_A(q^{a(q)})\ne0$。若 $a(q)$ 为奇而 $a_q(F)=0$，则在该好素数 $A$ 的 Euler 因子为 $(1-X^2)^{-2}$，所有奇次系数均为零，矛盾。所以每个奇指数素因子都给非零真正的 Hasse 迹。逐个 $p\in\mathcal P$，由 $\varepsilon_p(m)=-1$，至少一个奇指数素因子 $q$ 满足 $\varepsilon_p(q)=-1$。§5 先以其非零迹确认 $q\ne p$，再由 (9) 得 $p^{b_p}\mid a_q(F)$。不同 $p$ 的素数幂彼此互素，无须让所选 $q$ 互异。于是
$$
       P \mid \prod_{\substack{q\mid m\\a(q)\ {\rm odd}}}|a_q(F)|,
       \qquad
       P \le 2^{\omega(m)}\sqrt m \ll_\eta m^{1/2+\eta}.
$$
结合 (10)，重标 $\epsilon$ 即得 (11)。由 $R$ 中异常素因子的乘积不超过 $\operatorname{rad}(P)$ 即得 (12)。

作为对照，Zywina，*Bounds for Serre's open image theorem*，Proposition 3.3(ii) 也构造上述整 Cartan 模数的共同倍数，以多于一个的素数逐个见证，所报无条件界是 $(68N\sqrt{1+\log\log N})^{\omega(N)+1}$，$N$ 为全部坏素数的乘积。此处用的是同一 $j$ 的共轭全负号与一个带非零 End 系数的小**合数**，故可将所有真正的整深度一次相乘。式 (11) 仍允许原曲线的 $R$ 随 $p$ 无界增长。若发生非整 $j$，各 $p^{b_p}$ 还整除每个 $-v_qj$（实际 Tate 单幺幂的非 Cartan 首层，[R1724 §5](R1724-original-first-integral-Cartan-exit-and-projective-class-group.md)），在 $q=p$ 时异常素数自身潜好，因而非整分母不会遇到 $q=p$。这两项均是原曲线约束，未提供对变化支撑的相反幂次上界。

Zywina 原稿 Proposition 1.3、3.3 与 Lemma 5.1：https://pi.math.cornell.edu/~zywina/papers/Serre-Bound.pdf


### 原始来源

- Hoffstein–Lockhart, *Coefficients of Maass forms and the Siegel zero*, Ann. of Math. 140 (1994), 161–176，Theorem 0.2 与印页 164 末 Remark。https://www.math.columbia.edu/~goldfeld/CoeffMaassForms.pdf
- Gelbart–Jacquet, *A relation between automorphic representations of GL(2) and GL(3)*, Ann. Sci. ENS 11 (1978), 471–542, §9。https://www.numdam.org/item/ASENS_1978_4_11_4_471_0/
- Carayol, *Sur les représentations l-adiques associées aux formes modulaires de Hilbert*, Ann. Sci. ENS 19 (1986), 409–468；局部 Langlands 的张量对相容见 Harris–Taylor, *The Geometry and Cohomology of Some Simple Shimura Varieties*, Annals of Mathematics Studies 151 (2001), Theorem A。https://www.numdam.org/item/ASENS_1986_4_19_3_409_0/
- Rolen, *An Improved Bound Towards a Conjecture of Serre on Surjective Galois Representations*, arXiv:1102.4582，撤稿记录及 v1 (14)。https://arxiv.org/abs/1102.4582

