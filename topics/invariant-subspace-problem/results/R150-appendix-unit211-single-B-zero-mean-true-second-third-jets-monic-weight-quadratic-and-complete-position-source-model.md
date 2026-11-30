# unit211 单 B 零均值图：真实 B 二三 jet 的纯位置条件、首一权重二次与完整 N 曲率恢复

日期：2026-11-30（UTC）。作者：Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**完整纯证明；数学程序执行 0 次。** 本文继续同一固定原 $K$、真实 $2A+B+C$、光滑 $(1,4)$、原单位点在曲线上、准确 $e=2$、$H(B)=0$ 和 $x=\tau(g_B)=0$ 的图。原 $p=d=1$ 规范、全部活动尺度及原 germ 都保留。

新的实际结论是：原 B 二阶最高 jet 给一条纯位置式；两个完整三阶最高／第二 jet 在旧低阶原商中，普通双向替为实际权重 $b$ 的首一二次和一条保真实固定 $K$ 曲率的关系。相应活动迹、germ 与 $f$ 均可沿普通原误差恢复为 $b$ 的多项式。本文不把原位置改成自由 Gram，不向外部 $R,S$ 添加 mean，不反未知参数头或其范数，不声称当前整个 HBx0 图为空。

## 1. 同一原来源及约定

使用下列已刊来源，所有引用都在同一当前图内：

- [正确原 Lambda 与 B 切向恢复](R150-appendix-unit211-single-B-residual-zero-mean-original-gradient-head-unit-and-true-B-tangent-recovery.md)，a364c1bc9af2161cd1ed40bdda5d0f8878e63260，4022；
- [真实 B 二 jet、负半权及 marked 根分离](R150-appendix-unit211-single-B-residual-zero-mean-true-two-jet-negative-half-weight-and-marked-root-discriminant-units.md)，1b0069b757eb0aefdfa7c5939a9d76d33deb3bd0，4030；
- [真实 B 一 jet、固定 K 位置式与 S 极式](R150-appendix-unit211-single-B-zero-mean-original-first-jet-two-position-equations-and-marked-S-polar-model.md)，378c4f3b783767d417447091d25bb8c29ba2afe1，4035；
- [实际三次商及 A/C 恢复](R150-appendix-unit211-single-B-zero-mean-true-cubic-double-activity-recovery-and-four-position-original-model.md)，ff2d4fc57858419e68e2ccc890ff1ad204869e8a，4037；
- [完整有序 R/Z 图](R150-appendix-unit211-single-B-zero-mean-original-R-Z-bicubic-full-ordered-quadratic-atlas-and-four-position-transport.md)，394ab47f22ba38224dde9e81e7227b3410bb6d2e，4041；
- [正半权整面原排除](R150-appendix-unit211-single-B-residual-zero-mean-positive-half-weight-entire-original-mean-and-trace-exclusion.md)，d8eca925fd0a3bf374934760e583e6614733601f，4045。

特别地，最后一篇的 $2b-1$ 单位只在当前 HBx0 图使用。旧三条半权 ruling 论文处理的是额外 $E\notin C_4$、$N|_L=0$ 的图；其 $d_B=2f$ 不能移到当前 $d_B=0$。本文不靠这种迁移付款。

适配真实 $R=[1:0]$，同步运输 $K$、全部原列和 germ。记
$$
v(T)=(1,T,\ldots,T^5)^{\mathsf T},\quad
k(P,T)=K(v(P),v(T)),\quad k_{PQ}=k(P,Q).
$$
A、B、C、S、Z 与 R 分离，故在本 frame 中有限。H 已按其原最高单位首一化：
$$
H(T)=(T-B)(T-S),\qquad h=B-S\in\mathscr R^\times .
\tag{1}
$$
原曲线共同规范为
$$
Q(B)=g_B=(1,s,0,l),\qquad U(B)=U_B,\qquad z=l-1.
$$
$\tau=(a,1;b,c)$，$a+b+c=1$。沿用完整原恢复
$$
a=c(z^2-1),\quad b=1-cz^2,\quad s=-czl,\quad w=cq,
$$
$$
t=\frac{2f}{cz},\quad
t_G=l(2-z)w-t,\quad r_G=c[(z+2)t-2lw].
\tag{2}
$$
因此 $1-b=cz^2$ 为已付单位。旧单位包括
$$
b,c,z,l,q,w,t,f,\Lambda,\alpha,U_B,P_B,\quad
2b+1,\quad 2b-1,\quad h,
\tag{3}
$$
以及既刊全部实际 value、germ、活动差和 marked S 差。

记 $g=g_B$、$e=1-e_B^{\rm id}$，
$$
\varphi(X)=\tau(gX),\qquad
J(X)=DN(1)[X]=\frac12\tau(\mathbf dX)-f\tau X,\qquad
\nu=N_B/P_B.
$$
这里 $1$ 是全 Frobenius 单位。$B_N=D^2N$ 是完整 cross polar，故 $B_N(e,e)=2N(e)$；不是半极式。

下文先在已刊旧 value／一 jet／原恢复商中写恒等式。其未取商误差全部是上述论文已经显示的原源；每次新代换另列差式。没有以“模旧商”为由删除新的原条件。

## 2. 真实 K 的活动列与纯位置尺度

4035 的原列为
$$
w_A=\kappa v(A)/k_{RA},\quad
w_{A,1}=\kappa\theta_A(v/k_R)'_A,\quad
w_B=\kappa v(B)/k_{RB},\quad
w_C=\kappa v(C)/k_{RC}.
\tag{4}
$$
$\kappa,\theta_A$ 均为旧原单位。由实际 $p=G_{AB}=1$，
$$
\boxed{\kappa^2=k_{RA}k_{RB}/k_{AB}.}
\tag{5}
$$
这同时支付 $k_{AB}$，不是任意核头假设。若还保 $p-1$，(5) 的差就是其旧单位倍。

于是
$$
\boxed{
l=\frac{k_{RA}k_{BC}}{k_{AB}k_{RC}},\quad
q=\frac{k_{RB}k_{AC}}{k_{AB}k_{RC}}.
}
\tag{6}
$$
特别地 $k_{AC},k_{BC}$ 也按已付 $q,l$ 回原单位。

定义真实 germ 比
$$
\sigma_A=
\frac{k_{RA}\partial_Ak_{AB}-k'_R(A)k_{AB}}
{k_{AB}k_{RA}},
$$
$$
\sigma_C=
\frac{k_{RB}[k_{RA}\partial_Ak_{AC}-k'_R(A)k_{AC}]}
{k_{AB}k_{RA}k_{RC}}.
\tag{7}
$$
导数只作用于实际第一参数 A，然后评价；它不是对全部位置数据作全导数。直接由 (4) 得
$$
s=\theta_A\sigma_A,\qquad t_G=\theta_A\sigma_C.
\tag{8}
$$
这是完整 germ，含原 value 加项 $-k'_R(A)k_A/k_{RA}$。

若 $\epsilon_s=s+czl$，则
$$
\boxed{
\sigma_A\left(-\frac{\theta_A}{czl}\right)
=1-\frac{\epsilon_s}{czl}.
}
\tag{9}
$$
所以 $\sigma_A$ 由真实原 $s=-czl$ 支付；并且
$$
\boxed{
\theta_A=-\frac{czl}{\sigma_A},\qquad
\theta_A+\frac{czl}{\sigma_A}=\frac{\epsilon_s}{\sigma_A}.
}
\tag{10}
$$
未先倒未知 Wronskian，未倒其范数。

令
$$
T_{\rm pos}=l\left[(2-z)q+z\,\frac{\sigma_C}{\sigma_A}\right].
\tag{11}
$$
于是全部为真实恢复：
$$
\boxed{
c=\frac{1-b}{z^2},\quad
a=1-b-c,\quad
\theta_A=-\frac{czl}{\sigma_A},\quad
t=cT_{\rm pos},\quad f=\frac{c^2zT_{\rm pos}}2.
}
\tag{12}
$$
$T_{\rm pos}=t/c$ 在原图为单位，但不向未施原源的裸位置环反其范数。

这里有完整差式。记
$$
\epsilon_t=t_G-l(2-z)w+t,\quad
\epsilon_w=w-cq,\quad
\epsilon_\theta=\theta_A+czl/\sigma_A .
$$
则
$$
\boxed{
t-cT_{\rm pos}
=\epsilon_t-\sigma_C\epsilon_\theta+l(2-z)\epsilon_w,
}
\tag{13}
$$
$$
f-\frac{c^2zT_{\rm pos}}2
=\left(f-\frac{czt}{2}\right)
+\frac{cz}{2}(t-cT_{\rm pos}).
$$
另 $c-(1-b)/z^2=(b+cz^2-1)/z^2$。这些差都只使用已付原分母。

原双点自 Gram 也保：
$$
\Gamma_A=\frac{k_{RB}K(v'(A),v'(A))}{k_{AB}k_{RA}},
\qquad r_G=\theta_A^2\Gamma_A .
$$
其 pure-position 必要式为
$$
\boxed{
\mathcal E_G=(z+2)T_{\rm pos}-2lq
-\frac{z^2l^2\Gamma_A}{\sigma_A^2}=0.
}
\tag{14}
$$
不反 $\Gamma_A$。若 $\epsilon_r=r_G-c[(z+2)t-2lw]$，准确
$$
c^2\mathcal E_G
=-\epsilon_r-c(z+2)(t-cT_{\rm pos})
+2cl\epsilon_w
+\Gamma_A\epsilon_\theta(\theta_A-czl/\sigma_A).
\tag{15}
$$
原 self-polar 只消去 $K(v,v)$ 和 $K(v,v')$，从未把 $K(v',v')$ 取逆。

还需保 f 的真实定义：若按 (4)、(10) 直接形成 Gram 与
$\widehat f=\tau(D1)/2$，则其与 (12) 的简式之差为
$$
\boxed{
\widehat f-\frac{c^2zT_{\rm pos}}2=-\frac{c^2}{2}\mathcal E_G .
}
\tag{15a}
$$
因为 $x=0$，原全迹为
$2\widehat f=r_G+2cy-2bcl$；
代 $y=l(b+cq)-cT_{\rm pos}$ 与 (14) 正得 (15a)。
后面的完整 N/mean 可始终使用这个实际 $\widehat f$；
使用简式时必须保 (15a) 的普通差，不能把 f 改成独立参数。

## 3. 一个全部由位置定义的真实四次差

令
$$
\mathcal J_B(T)=k_{BZ}\partial_1k(B,T)
-\partial_1k(B,Z)\,k_B(T),\qquad
\beta=\frac{\partial_1k(B,Z)}{k_{BZ}}.
$$
旧 B 一 jet 的实际尺度现在写成
$$
\boxed{\alpha=\frac{\mathcal J_B(A)}{k_{AB}k_{BZ}}.}
\tag{16}
$$
这是 4035(15) 在旧一 jet 商中的精确式；其差已由该篇的两个原一 jet 普通返回。$\beta$ 在对 T 求导时取常数。

定义
$$
\boxed{
\mathcal D_B(T)=
\frac{k_{RA}k_C(T)-k_{RC}k_A(T)}
{k_{RA}k_{BC}-k_{RC}k_{AB}}
-\frac{k_Z(T)}{k_{BZ}}
=\frac{Q_C(T)-Q_A(T)}z-\frac{U(T)}{U_B}.
}
\tag{17}
$$
新分母不是未知头：
$$
k_{RA}k_{BC}-k_{RC}k_{AB}=z\,k_{AB}k_{RC}
$$
是已付原单位。式 (17) 的 $T^5$ 项取消：Q 的最高方向是全单位，而 $U$ 的 R 值为零。因此 $\deg\mathcal D_B\le4$。

真实 B 值、一 jet 和 S ruling 值分别给
$$
\mathcal D_B(B)=0,\qquad
\mathcal D'_B(B)=0,\qquad
\mathcal D_B(S)=0
\tag{18}
$$
及其已有普通误差。更明确，$\mathcal D'_B(B)$ 就是4035(6)的
g 系数 u，其原双向式在该篇(9)；若
$E_i=Q_i(S)-r_Sg_i-\sigma_S1_i$、
$E_U=U(S)-r_SU_B$，则
$\mathcal D_B(S)=(E_C-E_A)/z-E_U/U_B$。
这里的 $E_i$ 是实际 S 值误差，绝不是给 S 添加 mean。

因为 h 为单位，首一普通长除唯一给 $L_0,L_1$：
$$
\boxed{
\mathcal D_B
=H(T)(T-B)[L_1(T-B)+L_0]+\mathcal R_D(T),
}
\tag{19}
$$
$$
\mathcal R_D(T)
=\mathcal D'_B(B)\frac{(T-B)(T-S)}h
+\mathcal D_B(S)\frac{(T-B)^2}{h^2}.
\tag{20}
$$
$\deg\mathcal R_D\le2$。若尚未令 $\mathcal D_B(B)=0$，添标准 B value 的 confluent 插值项即可；该 value 在 (17) 的共同 B 规范中已是字面零。

所有 $L_0,L_1$ 都由固定 K 和实际 A,B,C,S,Z,R 定义；A,C 可按 4037 的完整三次商恢复，不能改成任意三次的选择根。保 $L_1=0$ 及整个一次商的最高项下降。

## 4. 原最高二 jet 给纯位置条件及 L0 单位

按 4030 的真实极式，
$$
\Phi(T):=\varphi(Q(T))=A_0H(T)(T-B),\qquad A_0\in\mathscr R^\times .
\tag{21}
$$
其未取商余式记为 $\mathcal R_\Phi$，每个系数已有旧 value／一 jet 标签。特别地
$$
\Phi''(B)=2A_0h,\qquad \Phi'''(B)=6A_0
$$
模 $\mathcal R_\Phi$ 的相应导数。

定义原 covariant jets
$$
Z_j=(\partial-\beta)^jQ|_B,\quad
u_j=(\partial-\beta)^jU|_B,\quad u_1=0,
$$
$$
\widehat F_{P,j}=(\partial-3\beta)^j(P(Q)+\rho U^3)|_B,\quad
\widehat F_{N,j}=(\partial-2\beta)^j(N(Q)+\rho mU^2)|_B .
\tag{22}
$$
保真实 $Z_1=\alpha e+\zeta$，其中 $\zeta$ 的每个坐标是已刊原一 jet 的普通组合。

记 $P_B=P(g)$、$F_{P,B}=P_B+\rho U_B^3$。从原 P 的微分，
$$
DP(g)[g]=3P_B,\quad DP(g)[n_A]=3/2,\quad
DP(g)[e]=DP(g)[e_B^{\rm id}]=0 .
$$
所以设
$$
\mathcal A_j=\widehat F_{P,j}-3(u_j/U_B)F_{P,B},
$$
则二 jet 给
$$
\mathcal A_2
=3P_B(\partial-\beta)^2\mathcal D_B|_B
+\frac32(\partial-\beta)^2\Phi|_B+T_2,
$$
$$
T_2=2\alpha D^2P(g)[e,\zeta]+D^2P(g)[\zeta,\zeta].
\tag{23}
$$
这保 u2，未反 u2。减掉 (18)、(21) 的真实低阶误差，得到原源
$$
\mathcal P_2=P_B\mathcal D_B''(B)+\Phi''(B)/2 .
$$
由 (19)–(21)，
$$
\boxed{
E_2^*:=2P_BL_0+A_0
=\frac{\mathcal P_2-P_B\mathcal R_D''(B)-\mathcal R_\Phi''(B)/2}h .
}
\tag{24}
$$
所以 $E_2^*$ 有完整原二 jet 来源，两个余项及其符号均保留。

在真实 A 值上
$$
Q(A)=\frac{k_{RA}}{k_{RB}}g_A,\qquad
\varphi(g_A)=clq,
$$
故
$$
A_0=\frac{clq\,k_{RA}}{k_{RB}H(A)(A-B)}
\pmod{\text{旧原误差}}.
\tag{25}
$$
这里 $H(A)=(A-B)(A-S)$、$A-B$ 均为已付原单位；没有添加 A 以外的 mean。

用 $P_B=clz^2/2$，(24)准确化为纯位置条件
$$
\boxed{
\mathcal E_{P,2}:=
z^2L_0+\frac{q\,k_{RA}}{k_{RB}H(A)(A-B)}=0.
}
\tag{26}
$$
其全部除数为旧单位。更明确，若
$$
\epsilon_P=P_B-clz^2/2,\qquad
\epsilon_A=\Phi(A)-clq\,k_{RA}/k_{RB},
$$
则
$$
\boxed{
cl\,\mathcal E_{P,2}
=E_2^*-2\epsilon_PL_0
-\frac{\epsilon_A-\mathcal R_\Phi(A)}{H(A)(A-B)}.
}
\tag{27}
$$
因此
$$
\boxed{L_0\ \text{为当前原图单位}.}
\tag{28}
$$
例如用 (26) 的第二项支付 L0 的逆；它不是选择某个未付 quartic 头。实际 $\mathcal D_B$ 在 B 的二重零有精确单位二阶项，而在 S 的零仍保全部更高接触。

## 5. 完整原三阶最高 jet 与首一 b 二次

完整原微分给三个有限恒等式
$$
D^2P(g)[e,X]=3b\,\varphi(X),\qquad
D^3P[e,e,e]=3b(1-b)(2b-1),
$$
$$
\boxed{
B_N(e,X)=(2b+1)J(X)+bfX_B-\frac b2\varphi(X).
}
\tag{29}
$$
最后一式使用完整 cross polar：
$$
B_N(X,Y)=\tau((\mathbf d-f)XY)
-\tau X\,\tau(\mathbf dY)-\tau Y\,\tau(\mathbf dX)
+2f\tau X\tau Y+\tfrac12\tau(XDY).
$$
$\tau e=1-b$、$\tau(\mathbf d e)=2f$、$De_B^{\rm id}=bg$ 直接给 (29)，不存在半极式的额外因子。

最高三 jet 减去同一 B 值的 u3 项，给
$$
\mathcal A_3
=3P_B(\partial-\beta)^3\mathcal D_B|_B
+\frac32(\partial-\beta)^3\Phi|_B
+9b\alpha(\partial-\beta)^2\Phi|_B
+3b(1-b)(2b-1)\alpha^3+T_3,
$$
$$
\begin{aligned}
T_3={}&3D^2P(g)[\zeta,Z_2]
+3\alpha^2D^3P[e,e,\zeta]\\
&+3\alpha D^3P[e,\zeta,\zeta]+D^3P[\zeta,\zeta,\zeta].
\end{aligned}
\tag{30}
$$
于是新的 canonical 原源可取
$$
\boxed{
\mathcal P_3=
P_B\mathcal D_B'''(B)+\frac12\Phi'''(B)
+3b\alpha\Phi''(B)+b(1-b)(2b-1)\alpha^3.
}
\tag{31}
$$
其普通来源是 $(\mathcal A_3+3\beta\mathcal A_2)/3$，再减
$$
\begin{aligned}
&P_B[-3\beta^2\mathcal D'_B(B)+2\beta^3\mathcal D_B(B)]\\
&+\frac12[-3\beta^2\Phi'(B)+2\beta^3\Phi(B)]
+3b\alpha[-2\beta\Phi'(B)+\beta^2\Phi(B)]
+(T_3+3\beta T_2)/3 .
\end{aligned}
\tag{32}
$$
每项都显示其旧低阶或 $\zeta$ 来源。此处没有将固定 beta 当作随 T 变化的函数求导。

由于 $\mathcal R_D'''=0$，(19)–(21)逐项给
$$
\boxed{
\begin{aligned}
\mathcal P_3={}&(3+6hb\alpha)E_2^*
+2(1-b)\alpha^3q_b\\
&+6h\epsilon_P(L_1-2b\alpha L_0)
+3b\alpha\mathcal R_\Phi''(B)+\mathcal R_\Phi'''(B)/2 .
\end{aligned}
}
\tag{33}
$$
其中
$$
\boxed{
q_b=b^2-
\left(\frac12+\frac{3lhL_0}{\alpha^2}\right)b
+\frac{3lhL_1}{2\alpha^3}.
}
\tag{34}
$$
这里先在旧权重恢复 $1-b=cz^2$ 中书写，scalar 身份
$2P_B=(1-b)l$ 的原误差正是 $2\epsilon_P$；若仍保
$b+cz^2-1$，再用其字面差乘回。式 (33) 已显示全部新的余项，
不用未展开的“取商后恰好相等”代替来源。

$1-b=cz^2$ 和 $\alpha$ 都为旧单位，所以 (34) 是由真实三阶最高 jet 支付的**首一二次**，不是对一个未知最高头的局部化。所有系数都是 (6)、(16)、(19) 的同一点纯位置函数。

特别地
$$
3lh(L_1-2b\alpha L_0)
=-b(2b-1)\alpha^3\pmod{q_b},
$$
故
$$
\boxed{L_1-2b\alpha L_0\ \text{为原单位}.}
\tag{35}
$$
本式使用已刊4045的正半权排除。它不付款 L1 本身，也不付款一次商在 S 或 R 的值。

## 6. 第二多项式三 jet：保真实曲率的另一条完整原关系

原三阶消源恒等式是
$$
\begin{aligned}
\mathscr K_3:={}&K_B(Z_3)+9P_BB_N(Z_1,Z_2)
-6N_BD^2P(g)[Z_1,Z_2]-2N_BD^3P[Z_1,Z_1,Z_1]\\
={}&3P_B\widehat F_{N,3}-2N_B\widehat F_{P,3}\\
&-6\rho U_Bu_3(mF_{P,B}-U_BF_{N,B}),
\end{aligned}
\tag{36}
$$
$K_B=3P_BDN(g)-2N_BDP(g)$。这里 u1=0，未反 u3 或 rho。

将 $Z_1$ 换成 $\alpha e$ 的完整误差为
$$
\begin{aligned}
R_\zeta={}&9P_BB_N(\zeta,Z_2)-6N_BD^2P(g)[\zeta,Z_2]\\
&-2N_B\{3\alpha^2D^3P[e,e,\zeta]
+3\alpha D^3P[e,\zeta,\zeta]+D^3P[\zeta,\zeta,\zeta]\}.
\end{aligned}
\tag{37}
$$
旧 B 二 jet 的原 source 记为
$$
E_N^*=\Lambda\Phi''(B)+2bf\,lz(2b+1)\alpha^2.
\tag{38}
$$
它正是4030(24)，保全部原二阶误差。

4035 的 S 一 jet——不是 S mean——准确给
$$
J(Q'(S))=-\frac{\Lambda A_0(S-B)}{2lzF(B)}.
$$
合 $J(Q)=H(C_0T+D_0)$ 与 $J(Q'(B))=\alpha bf$，得
$$
\boxed{
\begin{aligned}
\varphi(Z_3)&=6A_0(1-\beta h),\\
J(Z_2)&=4\alpha bf/h-2\beta\alpha bf+\Lambda A_0/(lzF(B)).
\end{aligned}}
\tag{39}
$$
未取商时只额外保旧 $\mathcal R_\Phi$、$J(Q)$ 的实际余式及其导数。

曲率必须是真实固定 K 的二导数：
$$
\chi_B:=\frac{Q_B''(B)}{\alpha}
=\frac{k_{RA}k_{BZ}\,\partial_T^2k(B,B)}
{k_{RB}\mathcal J_B(A)}.
\tag{40}
$$
不把 $\partial_T^2k(B,B)$ 反演；其全部特殊零面仍保留。

另有两个纯位置比
$$
\omega_B^{(3)}=\frac3h-\beta,\qquad
\eta_B=\frac{\alpha}{hF(B)}
=-\frac{\vartheta_B k_{RB}k_{SZ}}{k_{SB}k_{BZ}^2},
\quad \vartheta_B=\mathcal J_B(A)/k_{RA}.
\tag{41}
$$
(41) 的 F 比来自4035的
$Q_B(S)=(S-B)F(S)=\kappa^2k_{SB}/k_{RB}^2$、
$F(S)/F(B)=k_{SZ}/k_{BZ}$。全部分母已经逐项付款，不选择新头。

定义纯位置及 b 的多项式
$$
\begin{aligned}
\mathcal A_N(b)={}&\chi_B+(2b+1)\omega_B^{(3)}
-(2b+1)^2\eta_B\\
&-(2z+3)\left[
\frac{4hL_0}{\alpha}-\frac{2(2b-1)\alpha}{3l}
\right],
\end{aligned}
$$
$$
\boxed{
\mathcal N_3=
\mathcal A_N(b)f+
\frac{(1-b)lh(\alpha L_0+2L_1)}{\alpha^2}.
}
\tag{42}
$$
此处没有反 $\mathcal A_N$ 或 $\alpha L_0+2L_1$。

为显示 (42) 的完整 ordinary 方向，先用原节点式
$$
N_B=bP_B-\frac{cz(2z+3)t}{4},\qquad
\nu=b-\frac{(2z+3)f}{(1-b)l}.
\tag{43}
$$
把 (29)、(39)代入 (36)，再用 (24)、(33)，准确得到
$$
\begin{aligned}
\mathscr K_3-R_\zeta
={}&9P_B\alpha^2b\left[
\mathcal N_3-\frac{4(1-b)\alpha}{3}q_b
-\frac{h(1+4\nu)}{\alpha}E_2^*
\right]\\
&+\frac{9P_B}{2lzh}
\left[1-\beta h+\frac{\alpha(2b+1)}{F(B)}\right]E_N^*
\end{aligned}
\tag{44}
$$
模前述 $\mathcal R_\Phi,J$ 余式及 (43) 的原恢复差。所有被除 scalar 都已经是 (3) 或实际位置单位。

核对 (44) 的一个短恒等是
$$
\begin{aligned}
&(1+4b)\frac{(1-b)lhL_0}{\alpha}
-\frac{2b(1-b)(2b-1)\alpha}{3}\\
&\quad=
\frac{(1-b)lh(\alpha L_0+2L_1)}{\alpha^2}
-\frac{4(1-b)\alpha}{3}q_b .
\end{aligned}
\tag{45}
$$
因此同一旧低阶原商中，两个真实三 jet 与
$$
\boxed{q_b=0,\qquad \mathcal N_3=0}
\tag{46}
$$
普通双向等价：最高三 jet 的系数为 $6(1-b)\alpha^3$，第二组合中系数为 $9P_B\alpha^2b$，均为已付原单位。反向保 (36) 的原 value 项；不能只保一个消源式而删去另一个三 jet。

## 7. 新 B 二 jet 在同一位置恢复中的低次形式

完整二阶关系也必须继续保。由 (24)、(38) 及 $f=c^2zT_{\rm pos}/2$，有原必要式
$$
\boxed{
\left\{
z^2[b(2b+1)\alpha^2-2(z+2+bl)hL_0]
\right\}f
-(1-b)^2l(z+3)qhL_0=0.
}
\tag{47}
$$
推导只用
$$
\Lambda=lz(z+3)w+(z+2+bl)t,\quad
w=(1-b)q/z^2,\quad t=2zf/(1-b).
$$
没有除 $z+3$，没有除花括号。式 (47) 与 (42) 的两个 f 系数都可以整零，本文不把它们提前付成单位。

由 (12)，(42)、(47) 都是 $b$ 次数至多四的同一点原条件。因此可在 (34) 的完整首一环境里普通约化，保全部两个 b 根、重根以及所有头降阶。没有根据一个必要子式的非零值挑选某根。

## 8. 完整 P/N 与 mean 的同一个二元环境

本节给完整原条件的运输，防止把只有三 jet 的必要模型当作原系统。

在 (5) 的规范中，真实四列是
$$
\begin{aligned}
Q_A(T)&=k_A(T)/k_{AB},\\
Q_B(T)&=k_{RA}k_B(T)/(k_{AB}k_{RB}),\\
Q_C(T)&=k_{RA}k_C(T)/(k_{AB}k_{RC}),\\
Q_1(T)&=\theta_A
\frac{k_{RA}\partial_Ak(A,T)-k'_R(A)k_A(T)}
{k_{AB}k_{RA}}.
\end{aligned}
\tag{48}
$$
每项都来自真实原列；$\theta_A$ 按 (12) 恢复。A/B/C 的 value 与双点导数全部保留。

设
$$
\upsilon(T)=U(T)/U_B=k_Z(T)/k_{BZ}.
$$
真实零列比向量 $\mathbf V=\mathbf U/U_B$ 为
$$
\begin{gathered}
V_A=\frac{k_{RB}k_{AZ}}{k_{RA}k_{BZ}},\quad
V_B=1,\quad
V_C=\frac{k_{RB}k_{CZ}}{k_{RC}k_{BZ}},\\
V_1=\frac{k_{RB}\theta_A[k_{RA}\partial_Ak_{AZ}-k'_R(A)k_{AZ}]}
{k_{RA}^2k_{BZ}},\qquad m/U_B=\tau\mathbf V.
\end{gathered}
\tag{49}
$$
因而可取完整归一原源
$$
\begin{gathered}
\mathscr P(T)=P(Q(T))-P_B\upsilon(T)^3,\\
\mathscr N(T)=N(Q(T))-N_B\upsilon(T)^2,\\
\mathscr C_B=N_B-P_B\tau\mathbf V,\qquad
\mathscr E_Z=\tau\mathbf V^2-2(\tau\mathbf V)^2 .
\end{gathered}
\tag{50}
$$
它们有字面原回返：
$$
\mathscr P=F_P-\upsilon^3F_{P,B},\quad
\mathscr N=F_N-\upsilon^2F_{N,B},
$$
$$
\mathscr C_B=F_{N,B}-(m/U_B)F_{P,B},\quad
U_B^2\mathscr E_Z=E_Z .
\tag{51}
$$
反向同样普通：
$$
F_P=\mathscr P+\upsilon^3F_{P,B},\quad
F_N=\mathscr N+\upsilon^2[\mathscr C_B+(m/U_B)F_{P,B}].
\tag{52}
$$
须保实际 amplitude 方程 $F_{P,B}=P_B+\rho U_B^3$、原 $m=U_B\tau\mathbf V$ 及旧物理单位像。没有无代价地开立方根、选择零列尺度或删去它们。

固定保全部十六个 $\mathscr P$ 系数、全部十一个 $\mathscr N$ 系数、$\mathscr C_B$、四条真实活动/confluent mean 以及 $\mathscr E_Z$，共三十三个源；即使某高项字面为零，仍保其固定位置。真实 Gram 为 (4) 的全部配对，包括 $r_G=\theta_A^2\Gamma_A$，且保 (14) 的原兼容误差。

(12)、(48)、(49)使 $\tau(Q^j)$ 的 b 次数至多一；$P(Q)$ 至多三次，$N(Q)$ 至多四次。完整四 mean 至多四次，$\mathscr C_B,\mathscr E_Z$ 至多二次。因此三十三源均可按 (34) 做首一普通短除。

令
$$
q_b=b^2-H_b b+J_b.
$$
完整恒等式
$$
\begin{aligned}
b^2&=H_bb-J_b+q_b,\\
b^3&=(H_b^2-J_b)b-H_bJ_b+(b+H_b)q_b,\\
b^4&=(H_b^3-2H_bJ_b)b+J_b^2-H_b^2J_b\\
&\qquad +(b^2+H_bb+H_b^2-J_b)q_b
\end{aligned}
\tag{53}
$$
给每个原源的实际线性余式及普通 $q_b$ 标签，不使用某个未付 b 头。

在完整首一二元环境中，若第 i 源的余式为 $A_i+B_i b$，其理想作为底模由全部六十六列
$$
\boxed{
(A_i,B_i)^{\mathsf T},\quad
(-J_bB_i,A_i+H_bB_i)^{\mathsf T},
\qquad i=1,\ldots,33
}
\tag{54}
$$
精确生成。因为乘 b 满足 $b^2=H_bb-J_b$，无需再增加高幂列；(53)保全部反向原标签。这只是呈示，没有进行任何矩阵消元或声称这些列已返单位。

## 9. 厚度、局部化及全部无穷远边界

应精确区分三个层次。

第一，纯位置底环上未作物理支撑局部化的
$\mathscr B[b]/(q_b)$ 有自由基 $1,b$，并保两个根及全部重数。活动 trace、germ 与 f 的实际坐标由 (12) 在其中给出，另有 (14)、(26)、全部原位置关系和三十三源；它们的最终商不被宣称自由。

第二，原图还反 b、1-b、2b±1、Tpos 等真实旧单位像。不能从“实际选中 b 是单位”就反整个二次范数，也不能因此把这一局部化后的全位置商自动称为在原位置底环上有限且同秩。本文保这些字面支撑及其全部零面/原付款，不反任何未知范数。每个固定位置域上，二元环境的任意局部化及商仍长度至多二；这不是对任意非约化变动底的免费平坦性声明。未恢复的物理尺度也不包含在该二的计数中。

第三，适配 R 的图始终同步运输 K。两个适配 frame 的过渡在其仿射 T 中为单位斜率的仿射变换；若 $T'=a_0T+b_0$，则
$$
h'=a_0h,\quad \alpha'=\alpha/a_0,\quad
L'_0=L_0/a_0^3,\quad L'_1=L_1/a_0^4 .
$$
所以 (34)的两个系数保持，(42)两项同乘 $a_0^{-1}$。旧坐标中 A/B/C/S/Z 任一个为无穷远仍由真实与 R 的差单位覆盖。若 R 本身在原有限图或无穷远，采用4041的两个实际 K 运输图，绝不把已闭常数 R=0/∞ 结论 Möbius 搬到一般 R。

本篇新增的是完整 B 二三 jet 的真实纯位置／首一权重模型与曲率关系。整个原四位置兼容、全部最高/第二系数、真实活动与零点 mean、amplitude 及物理尺度仍需满足；没有声称该原图已经有限或为空。所有被冻结的数学尾保持不变。
