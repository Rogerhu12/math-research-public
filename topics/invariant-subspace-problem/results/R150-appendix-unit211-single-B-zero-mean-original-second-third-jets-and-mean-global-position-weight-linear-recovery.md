# unit211 单 B 零均值图：原二阶、三阶 jet 与 mean 的全位置权重一次恢复

日期：2026-11-30（UTC）。作者：Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯证明；数学程序执行 0 次。** 本文只在同一固定原 K、真实 $2A+B+C$、光滑 $(1,4)$、原单位点落曲线、准确 $e=2$、$H(B)=0$ 且 $\tau(g_B)=0$ 的图中工作。旧 R/Z 曲线、真实四位置和所有原尺度保持不变。

新结论是：真实二阶、三阶 B jet 与一个完整 mean 组合，给 trace 权重 b 的**全图一次普通恢复**，除数只有已经支付的原单位。没有为恢复 b 选择任何新的最高头、伴随根或判别式分支。全部原 P/N、活动/confluent/零点 mean 随后都能直接回到同一点位置系数环；这不等于这些位置条件已经有限或排空。

## 1. 原来源与全部分母范围

主要原来源为：

- [正确 Lambda 与完整三 mean 恢复](R150-appendix-unit211-single-B-residual-zero-mean-original-gradient-head-unit-and-true-B-tangent-recovery.md)，a364c1bc9af2161cd1ed40bdda5d0f8878e63260，4022；
- [真实 B 二 jet 与 marked S](R150-appendix-unit211-single-B-residual-zero-mean-true-two-jet-negative-half-weight-and-marked-root-discriminant-units.md)，1b0069b757eb0aefdfa7c5939a9d76d33deb3bd0，4030；
- [完整 B 一 jet 与 S 原极式](R150-appendix-unit211-single-B-zero-mean-original-first-jet-two-position-equations-and-marked-S-polar-model.md)，378c4f3b783767d417447091d25bb8c29ba2afe1，4035；
- [同 K 的四位置三次与 A/C 恢复](R150-appendix-unit211-single-B-zero-mean-true-cubic-double-activity-recovery-and-four-position-original-model.md)，ff2d4fc57858419e68e2ccc890ff1ad204869e8a，4037；
- [完整有序 R/Z 图与无穷远运输](R150-appendix-unit211-single-B-zero-mean-original-R-Z-bicubic-full-ordered-quadratic-atlas-and-four-position-transport.md)，394ab47f22ba38224dde9e81e7227b3410bb6d2e，4041；
- [完整二、三 jet 与首一权重二次原模型](R150-appendix-unit211-single-B-zero-mean-true-second-third-jets-monic-weight-quadratic-and-complete-position-source-model.md)，449f8dc8dc265b7f414399017df9d79946603423。以下称“三 jet 原稿”；直接引用其完整原误差，不要求重新运行任何目标。

在真实 R-adapted frame 取 R 为无穷远，首一
$$
H(T)=(T-B)(T-S),\qquad h=B-S.
$$
真实旧单位包括 $z,l,q,c,1-b,\alpha,h$；其中 $l=z+1$、
$1-b=cz^2$。完整四位置恢复中的
$$
T_{\rm pos}=l\left[(2-z)q+z\frac{\sigma_C}{\sigma_A}\right]
$$
也是原单位，因为三 jet 原稿 §2 给
$$
t-cT_{\rm pos}
=\epsilon_t-\sigma_C\epsilon_\theta+l(2-z)\epsilon_w,
\tag{2}
$$
而原 t、c 均为单位。具体
$T_{\rm pos}(c/t)=1-(t-cT_{\rm pos})/t$
是 ordinary 付款；不是对未知 norm 的反演。

此后简写 $T=T_{\rm pos}$，并令
$$
r=T/q.
$$
r 的逆同样只来自原 $t,w=cq$ 与 (2)。r 不同于原双点自 Gram $r_G$。

全部权重仍是
$$
c=\frac{1-b}{z^2},\qquad a=1-b-c.
\tag{3}
$$
a 的零面没有被反演或删去。本篇也不需要新的 $b=-1$ 排除作为前提。

## 2. 同一个真实四次差与两个位置系数

沿用三 jet 原稿 §3 的真实四次差
$$
\mathcal D_B(T)=
\frac{k_{RA}k_C(T)-k_{RC}k_A(T)}
{k_{RA}k_{BC}-k_{RC}k_{AB}}
-\frac{k_Z(T)}{k_{BZ}}.
$$
其分母为 $z k_{AB}k_{RC}$，全为原单位。普通 Hermite 长除给
$$
\mathcal D_B(T)
=H(T)(T-B)[L_1(T-B)+L_0]+\mathcal R_D(T).
\tag{4}
$$
这里 $\mathcal R_D$ 是前稿显示的原 B 值、一 jet、S ruling 值余式。B/S 都是真实位置；没有添加 S mean。$L_0,L_1$ 只按 (4) 定义。

定义两个纯位置函数
$$
\boxed{
H_b=\frac12+\frac{3lhL_0}{\alpha^2},\qquad
J_b=\frac{3lhL_1}{2\alpha^3}.
}
\tag{5}
$$
这里 $H_b$ 不是 $H(B)$。不反 $H_b$、$J_b$、$L_1$ 或它们的任何组合。

三 jet 原稿 (33)–(34) 已给完整普通来源：
$$
\boxed{q_b=b^2-H_bb+J_b\in I.}
\tag{6}
$$
I 表示当前原临界理想；书写时先保既有低阶原恢复商。未取商时，(6) 的原 P 三 jet、P 二 jet、$\mathcal R_D,\mathcal R_\Phi$、切向误差及节点 value 标签均按该稿原式保留。

## 3. 完整 mean 组合给第二个首一二次，含全部恢复差

同图原式是
$$
\boxed{
W=(aE_A+E_1+cE_C)/2
=l(3-z)w^2-2wt-c(1+b)t^2.
}
\tag{7}
$$
$E_1$ 是双点真正的一阶 mean。令
$$
\boxed{
B_{\rm pos}
=1+\frac{z^2[2r-l(3-z)]}{r^2},
\qquad q_W=b^2-B_{\rm pos}.
}
\tag{8}
$$
Bpos 是纯位置函数，不是新自由参数。

为给出未取商的来源，记
$$
\delta_c=c-\frac{1-b}{z^2},\quad
\delta_w=w-cq,\quad \delta_t=t-cT.
$$
令 $W_*=W(cq,cT)$，则完整差式为
$$
\begin{aligned}
W-W_*={}&l(3-z)\delta_w(w+cq)\\
&-2(\delta_wt+cq\delta_t)
-c(1+b)\delta_t(t+cT).
\end{aligned}
\tag{9}
$$
并有字面恒等式
$$
\boxed{
q_W=\frac{z^2W_*}{c^2T^2}+z^2(1+b)\delta_c .
}
\tag{10}
$$
这由
$$
W_*=c^2\left[l(3-z)q^2-2qT-c(1+b)T^2\right]
$$
直接展开。式 (2)、(7)、(9)、(10) 给 qW 的完整原 mean 标签。唯一反演的 $c,T,z$ 都已有原单位来源。

特别地，qW 是全部原 mean 的一个必要组合，不能以 qW 单独替换原四个 mean。

## 4. 原 B 二 jet 的精确归一，不省略 f 与 scalar 误差

令
$$
\Phi(T)=\varphi(Q(T))
=A_0H(T)(T-B)+\mathcal R_\Phi(T),
$$
$$
E_2^*=2P_BL_0+A_0,\qquad
\epsilon_P=P_B-(1-b)l/2.
$$
这里
$\epsilon_P=(P_B-clz^2/2)+(lz^2/2)\delta_c$，
所以它包括原 PB scalar 误差与原权重误差，而非一个附加假设。
完整 B 二阶来源为
$$
E_N^*=\Lambda\Phi''(B)+2bf\,lz(2b+1)\alpha^2.
\tag{11}
$$
它就是4030原二 jet，包含真实曲率和全部旧余式。本文不把一个自由 N 二次型替代它。

定义
$$
\begin{aligned}
E_{47}:={}&
z^2[b(2b+1)\alpha^2-2(z+2+bl)hL_0]f\\
&-(1-b)^2l(z+3)qhL_0.
\end{aligned}
\tag{12}
$$
这是三 jet 原稿 (47)，以下再把它的普通来源写明。记
$$
\epsilon_\Lambda
=z(1-b)\Lambda
-(1-b)^2l(z+3)q-2z^2f(z+2+bl).
$$
则准确
$$
\boxed{
\begin{aligned}
E_{47}={}&\frac z{2l}
\left[
E_N^*-2h\Lambda E_2^*
+4h\Lambda\epsilon_PL_0-\Lambda\mathcal R_\Phi''(B)
\right]\\
&+hL_0\epsilon_\Lambda .
\end{aligned}}
\tag{13}
$$
核对只用 $\Phi''(B)=2A_0h+\mathcal R_\Phi''(B)$。

$\epsilon_\Lambda$ 不是新条件。由原
$\Lambda=lz(z+3)w+(z+2+bl)t$，
$$
\begin{aligned}
\epsilon_\Lambda={}&
l(z+3)(1-b)\,[z^2w-(1-b)q]\\
&+z(z+2+bl)\,[(1-b)t-2zf].
\end{aligned}
\tag{14}
$$
两个括号分别为
$$
z^2(\delta_w+q\delta_c),\qquad
-z^2\delta_ct-2z(f-czt/2).
$$
所以 (13) 是只用原 jet、原节点、原 f/weight 恢复的完整 ordinary 组合。若保 Lambda 原定义误差，再加其字面倍数 $z(1-b)$ 即可。

定义
$$
\Omega=\frac{z+2}{l}+\frac{z(z+3)}r,
\qquad
\delta_f=f-\frac{(1-b)^2T}{2z^3}.
\tag{15}
$$
$\delta_f$ 的来源也完整保留：
$$
\begin{aligned}
\delta_f={}&
\left(f-\frac{czt}{2}\right)+\frac{cz}{2}(t-cT)\\
&+\frac{zT}{2}\delta_c
\left(c+\frac{1-b}{z^2}\right).
\end{aligned}
\tag{16}
$$
若 f 始终用真实 $\widehat f=\tau(D1)/2$，三 jet 原稿 (15a) 的
$-c^2\mathcal E_G/2$
正是此处相应差项，不得静默删去原 self-Gram 条件 $\mathcal E_G$。

令
$$
A_{47}=z^2[b(2b+1)\alpha^2-2(z+2+bl)hL_0].
$$
代入 $f=(1-b)^2T/(2z^3)+\delta_f$，得到
$$
\boxed{
E_{47}-A_{47}\delta_f
=\frac{(1-b)^2\alpha^2T}{3z}\,e_2,
}
\tag{17}
$$
其中
$$
\boxed{
e_2=3b^2+(2-H_b)b-(H_b-\tfrac12)\Omega .
}
\tag{18}
$$
因此 e2 的原归一倍率为
$$
\frac{3z}{(1-b)^2\alpha^2T},
$$
所有因子都是旧原单位。没有反 $(z+3)$、花括号 $A_{47}$ 或 $H_b$。

例如把 $\vartheta=lhL_0/\alpha^2$ 代入 (17) 中括号，先得
$2b^2+(1-2\vartheta)b-2\vartheta\Omega$；
乘 $3/2$ 后，$H_b=1/2+3\vartheta$ 正给 (18)。这是同一点二阶原来源的尺度核对。

## 5. 全图一次恢复及其完全普通逆向

定义纯位置函数
$$
\boxed{
b_*=\frac{J_b}{2}-B_{\rm pos}
+\frac{H_b-\tfrac12}{2}\Omega .
}
\tag{19}
$$
全局字面恒等式为
$$
\boxed{
2(b-b_*)=e_2-2q_W-q_b.
}
\tag{20}
$$
所以
$$
b-b_*\in I.
$$
这里没有先假设某个位置头不为零。特别是 $H_b=0$、
$J_b+B_{\rm pos}=0$ 或二者同时零的整面及增厚都服从同一个 (20)。

令
$$
F_W=b_*^2-B_{\rm pos},\qquad
F_P=b_*^2-H_bb_*+J_b.
\tag{21}
$$
另有普通差幂
$$
q_W-F_W=(b-b_*)(b+b_*),
$$
$$
q_b-F_P=(b-b_*)(b+b_*-H_b),
$$
$$
e_2-\{2F_W+F_P\}
=(b-b_*)[3(b+b_*)+2-H_b].
\tag{22}
$$
最后一式使用 (19)，使 $e_2(b_*)=2F_W+F_P$。

因此，在同一个原低阶恢复商中有精确理想等式
$$
\boxed{
(q_b,q_W,e_2)=(b-b_*,F_W,F_P).
}
\tag{23}
$$
这同时给正向和反向，保全部非约化结构。不是从一个无穷多根中选出的有理分支。

若希望不出现 $b_*/2$ 的记号，写
$$
R_b=2b_*=J_b-2B_{\rm pos}+(H_b-\tfrac12)\Omega .
$$
两个位置条件可等价取为
$$
\boxed{
R_b^2-4B_{\rm pos}=0,\qquad
H_bR_b-2J_b-2B_{\rm pos}=0.
}
\tag{24}
$$
第一式为 $4F_W$；第二式为 $2(F_W-F_P)$。
(24) 仍只是完整原系统的两个位置条件；不能删去其它原 P/N、mean 或几何兼容。

## 6. 真实 weight、germ 和 f 的同一点恢复

由 (19) 定义
$$
c_*=(1-b_*)/z^2,\qquad a_*=1-b_*-c_*,
$$
$$
\theta_{A,*}=-\frac{c_*zl}{\sigma_A},
\qquad t_*=c_*T,\qquad
f_*=\frac{c_*^2zT}{2}.
\tag{25}
$$
所有差都有普通源：
$$
c-c_*=\delta_c-\frac{b-b_*}{z^2},
$$
$$
a-a_*=-(b-b_*)-(c-c_*),
$$
$$
\theta_A-\theta_{A,*}
=\epsilon_\theta-\frac{zl}{\sigma_A}(c-c_*),
$$
$$
t-t_*=\delta_t+T(c-c_*),
$$
$$
f-f_*=
\left(f-\frac{c^2zT}{2}\right)
+\frac{zT}{2}(c-c_*)(c+c_*).
\tag{26}
$$
每个使用的 inverse 都是既有真实原单位；没有从位置系数的另一个共轭值偷取单位。

特别地，真实 D 始终从实际 Gram 与 $\tau=(a,1;b,c)$ 形成。
完整 self-Gram 兼容
$$
\mathcal E_G=(z+2)T-2lq
-\frac{z^2l^2\Gamma_A}{\sigma_A^2}
$$
照旧保留；它不是新的自由变量。若直接使用实际
$\widehat f=\tau(D1)/2$，则其位置值固定为
$$
\widehat f_*=f_*-\frac{c_*^2}{2}\mathcal E_G.
$$
$\widehat f-\widehat f_*$ 的误差按实际 Gram、权重的有限差商与 (26)
返回。不得把这个实际 trace 值静默改为 $f_*$ 后删去 $\mathcal E_G$。

b 本身为原单位，所以 qW 也支付 Bpos 的实际单位像：
$$
\frac{B_{\rm pos}}{b^2}=1-\frac{q_W}{b^2}.
$$
类似地，已刊 $2b\pm1$ 给 $4B_{\rm pos}-1$ 的实际单位像。这里只是在原商中用显示普通身份付款，不把这些函数在一个未施原条件的裸位置环里预先看成处处单位。

a 的整零面仍按原条件保留；本次一次恢复没有反 a。新的负单位权面若另获原排除，可再支付 $1-B_{\rm pos}$，但本篇任何推导均不依赖这一后继。

## 7. 全部原 P/N 和五个 mean 的直接位置呈示

保持三 jet 原稿 §8 的真实四列 $Q_A,Q_1,Q_B,Q_C$、真实
$\mathbf V=\mathbf U/U_B$、$\upsilon=U/U_B=k_Z/k_{BZ}$。
取完整源
$$
\begin{gathered}
\mathscr P(T)=P(Q(T))-P_B\upsilon(T)^3,\\
\mathscr N(T)=N(Q(T))-N_B\upsilon(T)^2,\\
\mathscr C_B=N_B-P_B\tau\mathbf V,\qquad
\mathscr E_Z=\tau\mathbf V^2-2(\tau\mathbf V)^2,
\end{gathered}
$$
并保 $E_A,E_1,E_B,E_C$ 全四个活动/confluent mean。

这共为
$$
16\ \text{个最高系数}
+11\ \text{个第二多项式系数}
+1\ \text{个节点尺度条件}
+4\ \text{个活动 mean}
+1\ \text{个实际零点 mean}
=33
\tag{27}
$$
个原来源。没有用几个 jet 或节点替代全部系数。

设它们在原恢复后为 $F_i(b)$。三 jet 原稿已给每个
$F_i$ 的完整原标签、b 次数上界及全部旧物理单位像。令
$$
F_{i,*}=F_i(b_*).
$$
对于多项式写法，精确
$$
\boxed{
F_i(b)-F_{i,*}
=(b-b_*)\sum_{j\ge1}f_{ij}
\sum_{k=0}^{j-1}b^{j-1-k}b_*^k .
}
\tag{28}
$$
所有源先在全位置基环定义；不把一次恢复后的一个必要部分误作完整系统。

原几何兼容、(24) 及实际幅度条件
$$
F_{P,B}=P_B+\rho U_B^3,\qquad m=U_B\tau\mathbf V
\tag{29}
$$
继续原样保留。反向恢复完整两个多项式仍是
$$
F_P=\mathscr P+\upsilon^3F_{P,B},
$$
$$
F_N=\mathscr N+\upsilon^2
[\mathscr C_B+(m/U_B)F_{P,B}].
\tag{30}
$$
因此新的位置模型与原全系统的关系是普通双向替代，而非只给必要的 jet 子模型。

用环语言说，在同一原几何基环及旧支持局部化后，
$$
(I_{\rm low},F_1(b),\ldots,F_{33}(b))
$$
可沿 (20)、(26)、(28) 替换成
$$
(I_{\rm low},b-b_*,F_{1,*},\ldots,F_{33,*}),
\tag{31}
$$
并保所有原定义与 (29)。这里 $I_{\rm low}$ 表示已经列出的原几何/低阶恢复来源；(20) 的 qW、qb、e2 均确实来自左侧的完整原系数和 mean，不能在定义此理想时将它们当自由附加假设。

若某个旧物理单位 u 依赖 b，则
$u(b)-u(b_*)=(b-b_*)D_u$。
因此其位置像的付款为
$$
u(b_*)u(b)^{-1}=1-(b-b_*)D_u\,u(b)^{-1}.
\tag{32}
$$
有理写法先按其旧分母清除，再用同一差商。
这说明原支持局部化精确运输到位置像；不要求反演任何未知伴随 norm，也不宣称原支持局部化前的所有裸位置值都存在物理 lift。

## 8. 无穷远与所有增厚

同一个 R-adapted frame 内若改仿射坐标
$T'=aT+b_0$，$a\ne0$，则
$$
h'=ah,\quad \alpha'=\alpha/a,\quad
L_0'=L_0/a^3,\quad L_1'=L_1/a^4.
$$
所以 (5) 的 Hb、Jb 不变，原 value 比 $z,l,q,T$ 及 r 不变；
(8)、(15)、(19) 中 Bpos、Omega、b* 也不变。这个不变性同时由 (20) 的原来源保证。

R 或其它点在旧坐标无穷远时，必须使用4041的真实 K/Sym5 与 germ/value 项运输。本文没有把固定 K 在 R0/R∞ 的特殊结论经一次形式 Möbius 变换外推到全部 R。

所有等式均在任意原交换基环上成立，包含 nil 的位置厚度、双根及头零面。特别是新权重恢复不需要假设 b 二次式可分：它从三个实际原关系的固定线性组合产生。

结论只删除同一点模型中原先尚需保留的 b 二次变量。当前四位置是否有限、是否空以及原 ISP 主目标，都没有由本文单独解决。全过程数学程序执行 0 次；任何既有冻结尾均未重新打开。
