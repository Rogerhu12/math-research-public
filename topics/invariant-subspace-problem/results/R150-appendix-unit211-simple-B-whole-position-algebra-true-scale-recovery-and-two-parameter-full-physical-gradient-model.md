# unit211 simple-B 的整位置常数环、真实尺度恢复与两参数完整物理梯度模型

日期：2026-11-29（UTC）。会话：Astra-ISP-8542378f-20261127。AI-assisted GPT-6 Astra Pro。

**状态：完整纯证明；没有数学程序执行。** 本篇在已经登记的 simple-B 分歧、a=h=0、p-q=1 原图中，保留同一个固定六维 K 核和全部实际活动尺度。先把位置整理为每个 B 图长度至多十二的完整常数代数，保全部原因子、重数及 C=infinity；再由原真 P1 jet 支付并消去一个实际尺度比。最终整个原物理梯度拉回到该常数代数上的两个参数 p,k，给四个完整 mean 与十六、十一个 P/N 系数的精确模型。

这里的“十二”只计位置常数环，不是临界概形的长度。两参数的剩余临界理想尚未求解。没有继续任何冻结的 Hcal、九值、同 Q、同 lambda 或二十列模尾，也没有运行本篇模型。

## 1. 范围、来源与符号

当前原位置为
$$
(Z,B)=(0,5)\quad\hbox{或}\quad(\infty,-1),
\qquad q'(B)-\beta q(B)=0.
\tag{1}
$$
A、B、C、Z 保持原支撑互异。原 Gram、活动代数与迹为
$$
G=\begin{pmatrix}
0&0&p&q\\
0&A_1&r&s\\
p&r&0&t\\
q&s&t&0
\end{pmatrix},
\qquad
\tau(z)=z_1+bz_B+cz_C,\qquad b+c=1.
\tag{2}
$$
双点乘法是真实的 dual 乘法。写
$$
\mathsf B=bc,\qquad d=c-b,\qquad
u=bp+cq,\qquad T=\mathsf B-u^2,\qquad v=u+d,
$$
$$
g_0=(0,0,p,q),\quad g_1=(0,A_1,r,s),\quad
g_B=(p,r,0,t),\quad g_C=(q,s,t,0).
\tag{3}
$$
本篇采用已付的同一原 Gram/U 齐次规范 p-q=1，因此 q=p-1、u=p-c、v=p-b。没有另把 U0 规范为一。

引用的完整原来源包括：

- [原 U-atlas](R150-appendix-essential-four-unit-two-plus-one-plus-one-original-U-value-atlas.md)，blob bb166f1adf08d13bf28ce9badaf4ed7d16123a21；
- [simple-B 原 A1/t 单位与二重值层](R150-appendix-unit211-special-simple-activity-cusp-original-A1-t-units-and-double-value-layer.md)，blob 4df85bc659fe9bdda640340fc45ac3b6f4e6e9da；
- [原 T0 单位及同点 N1 来源](R150-appendix-unit211-h-zero-a-zero-complete-dual-N1-three-moments-T0-unit.md)，blob d1d4166ada339d68a31055a6e997f8dbc226cbaa，其中本篇 T 即该原 T0；其末段已付 H=ps-qr；
- [原 u 单位](R150-appendix-unit211-h-zero-a-zero-complete-N1-means-three-moments-u-unit.md)，blob f9e83993d35ddeba65b665f78605fa3b1141baab；
- [整 v=0 的完整八值十六原排除](R150-appendix-unit211-h-zero-a-zero-entire-v-zero-complete-eight-value-sixteen-original-unit-exclusion.md)，blob a1a3bed5fd753dfb3d2002fa800abaf015ac57aa；
- [完整 mean 梯度及物理 Hermite 原理想](R150-appendix-unit211-physical-complete-mean-gradient-and-seventeen-Hermite-quotient-ideal.md)；
- [真六列与三条物理高 jet](R150-appendix-unit211-simple-B-six-confluent-columns-three-physical-jets-and-mixed-PN-recovery.md)，blob ae03684bdd2632a6370e9b12277c2d6a5d926c56。

下面使用的 p,q,bc,d,T,A1,t,k,lambda,w,U0、原支撑差及活动尺度均来自上述当前原图的已付范围。H=ps-qr 只按上述 T0 稿的实际原 N1/三矩来源使用；不用任意自由 Gram 的秩假设支付它。其它已刊原单位继续通过下面的同点代入保留，不反任何未知 norm。

固定原曲线
$$
v(z)=(1,z,\ldots,z^5)^{\mathsf T}
$$
与原对称核 K。记
$$
\mathsf k_{XY}=K(v(X),v(Y)),\qquad
\kappa_A=K(v'(A),v'(A))=-2A^2(A-2)(A+6).
\tag{4}
$$
无穷远使用齐次列，特别 v(infinity)=(0,0,0,0,0,1)^T。A1 的旧付款已经排除 A=infinity，并完整支付 A=0,2,-6；所以 A 在本篇全图可用同一有限坐标，kappa_A 为原单位。

## 2. 整个分歧位置只需一个六次环和一个首一二次

本节没有选择 R 的根、没有选一个嵌入，也没有因式分解。

### 2.1 A 与 beta 的双向普通消元

写原 polar
$$
K(v'(B)-\beta v(B),v(z))=(z-B)F_\beta(z),
\qquad F_\beta=H_B-\beta D_B.
\tag{5}
$$
两图的准确固定多项式为
$$
\begin{array}{ll}
B=5:&
G_B=-6z^3+95z^2-160z,\\
&
D_B=(z-5)G_B,\\
&
H_B=-z^4+50z^3-422z^2+630z+125;\\[2mm]
B=-1:&
G_B=5z^2+26z+6,\\
&
D_B=(z+1)G_B,\\
&
H_B=-z^4-4z^3-44z^2-96z-25.
\end{array}
\tag{6}
$$
同时 k(B,z)=(z-B)^2 G_B(z)。

因为 p=c0 cB k(A,B) 且 A-B 为旧支撑单位，D_B(A) 是原单位。令
$$
R_B(A)=H'_B(A)D_B(A)-H_B(A)D'_B(A),\qquad
\beta_*=\frac{H_B(A)}{D_B(A)}.
\tag{7}
$$
普通恒等式为
$$
R_B(A)=D_B(A)F'_\beta(A)-D'_B(A)F_\beta(A),
$$
$$
F_\beta(A)=-D_B(A)(\beta-\beta_*),\qquad
F'_\beta(A)=\frac{R_B(A)}{D_B(A)}
-D'_B(A)(\beta-\beta_*).
\tag{8}
$$
故在这个旧单位环中
$$
(F_\beta(A),F'_\beta(A))=(\beta-\beta_*,R_B(A)).
\tag{9}
$$

两个 R_B 都准确为六次。B=5 的六次头为
$$
(-1)\cdot125-50\cdot(-6)=175;
$$
B=-1 的六次头为
$$
4(-1)\cdot5-3\cdot5(-1)=-5.
\tag{10}
$$
它们是非零有理常数。于是整 A 商是一个长度至多六的有理 Artin 代数；随后局部化任何已经支付的 A 单位只会去掉相应完整 primary 分量，不会增大长度。这里既没有把 R_B 取平方自由部分，也没有只选其一个因子。

### 2.2 C 的无穷远与降头同在一个首一二次中

作普通二阶余商
$$
Q_2(z)=
\frac{F_\beta(z)-F_\beta(A)-F'_\beta(A)(z-A)}{(z-A)^2}.
\tag{11}
$$
(11) 是次数至多二的普通多项式，分子已经明示整除；不是反演 z-A。在 (9) 的商中 F_beta=(z-A)^2 Q2。

原固定值为
$$
F_\beta(B)=K(v'(B),v'(B))=:\kappa_B,
\qquad
\kappa_5=-1650,\quad \kappa_{-1}=30.
\tag{12}
$$
所以 Q2(B)=kappa_B/(B-A)^2 是旧单位，而不是一个未付的二次最高头。

因为 C-B 已付，取覆盖整个 C 图的射影坐标
$$
\zeta=\frac1{C-B},\qquad C=[B\zeta+1:\zeta].
\tag{13}
$$
zeta=0 正是 C=infinity。设 q2 为 Q2 的 z² 系数，定义
$$
q_C(\zeta)=\zeta^2+
\frac{(B-A)^2Q'_2(B)}{\kappa_B}\zeta+
\frac{(B-A)^2q2}{\kappa_B}.
\tag{14}
$$
这是首一二次，保 q2=0 及其任意厚度。

为明示未取商前的误差，置
$$
\epsilon_F=F_\beta(A)+(B-A)F'_\beta(A).
$$
有
$$
\boxed{
q_C(\zeta)=
\frac{(B-A)^2}{\kappa_B}
Q_2^{\rm hom}(B\zeta+1,\zeta)
+\frac{\epsilon_F}{\kappa_B}\zeta^2.
}
\tag{15}
$$
另一个完全普通的齐次式是
$$
\begin{aligned}
F_\beta^{\rm hom}(B\zeta+1,\zeta)
={}&[1+(B-A)\zeta]^2
Q_2^{\rm hom}(B\zeta+1,\zeta)\\
&+F'_\beta(A)[1+(B-A)\zeta]\zeta^3
 +F_\beta(A)\zeta^4.
\end{aligned}
\tag{16}
$$
1+(B-A)zeta 是 A/C 分离的旧支撑单位。因此 (8)、(15)、(16) 给原三条位置条件与 R_B,q_C 的双向普通返回，完整保 C=infinity、C 附近的 nilpotent 厚度以及二次降头。

定义整位置代数 B_B：先取六次 R_B 的完整商并局部化 D_B(A)、已付 A 原因子，再添首一 q_C；最后只按原支撑与已付真实配对局部化。于是
$$
\boxed{\dim_{\mathbb Q}\mathcal B_B\le12.}
\tag{17}
$$
在最后局部化以前，二次扩张对 A 商自由秩二；最终 Artin 商不声称仍保持某个给定自由基。两种 B 图分别处理，总共给两个完整常数代数。这只计位置，不计任何 p、k、权重或临界长度。

## 3. 原尺度中的三个准确物理身份

在 (13) 中始终用齐次五次列
$$
v(C)=(\zeta^5,(B\zeta+1)\zeta^4,\ldots,(B\zeta+1)^5)^{\mathsf T}.
$$
C 的活动尺度随这个真实平凡化改变，仍是 L(C) 的已付逆；不除 zeta。

令实际向量
$$
w_0=c_0v(A),\quad
w_1=c_1v'(A)+c_{10}v(A),\quad
w_B=c_Bv(B),\quad w_C=c_Cv(C),\quad w_Z=c_Zv(Z).
\tag{18}
$$
c0,c1,cB,cC,cZ 是原单位；c10 不反演。原 U 比值为
$$
(K(w_Z,w_0),K(w_Z,w_1),K(w_Z,w_B),K(w_Z,w_C))
=U_0(1,w,0,k).
\tag{19}
$$

设
$$
L_Z=\frac{\partial_A\mathsf k_{AZ}}{\mathsf k_{AZ}},
\quad
\alpha_B=\frac{\partial_A\mathsf k_{AB}}{\mathsf k_{AB}}-L_Z,
\quad
\alpha_C=\frac{\partial_A\mathsf k_{AC}}{\mathsf k_{AC}}-L_Z,
\quad \xi=\frac{c_1}{c_0}.
\tag{20}
$$
这些是旧单位分母上的普通有理式，不要求 alphaB 或 alphaC 非零。由 (19)
$$
c_{10}/c_0=w-\xi L_Z.
$$
于是直接配对给
$$
\boxed{
r=p(w+\xi\alpha_B),\qquad
s=q(w+\xi\alpha_C),\qquad A_1=c_0^2\xi^2\kappa_A.
}
\tag{21}
$$

再记两个只含位置的旧单位
$$
\mathcal R=
\frac{\mathsf k_{AB}\mathsf k_{ZC}}
     {\mathsf k_{BC}\mathsf k_{ZA}},
\qquad
\mathcal E=
\frac{\kappa_A\mathsf k_{ZC}}
     {\mathsf k_{AZ}\mathsf k_{AC}}.
\tag{22}
$$
其每个分子分母已付：kAB、kAC、kBC 分别来自 p,q,t；kAZ、kZC 来自 U0、k；kappa_A 来自 A1。这里只使用同一个原尺度，不把某个交比的范数另当单位。

从 p=c0 cB kAB、q=c0 cC kAC、t=cB cC kBC 和 k=cC kZC/(c0 kZA)，得到
$$
\boxed{
t=\frac{kp}{\mathcal R},\qquad
c_0^2=S_0:=\frac{q\,\mathsf k_{ZC}}
                  {k\,\mathsf k_{ZA}\mathsf k_{AC}},
\qquad
A_1=\frac qk\mathcal E\,\xi^2.
}
\tag{23}
$$
这是三个真实物理等式，不是原节点条件的数值近似。

旧 H=ps-qr 给
$$
\boxed{H=pq\xi(\alpha_C-\alpha_B).}
\tag{24}
$$
p、q、xi、H 均已付，所以 alphaC-alphaB 也是当前原图的单位。其准确逆为 pq xi/H。仍未反单独 alphaB、alphaC 或任何新节点值。

## 4. 真 P1 jet 支付一个位置线性头并消去 xi

P 和 N 使用原 Frobenius 定义
$$
P(z)=\frac12\{\tau(z^3)-3\tau(z)\tau(z^2)+2\tau(z)^3\},
$$
$$
N(z)=\frac12\tau((d_G-f\mathbf1)z^2)
-\tau(z)\tau(d_Gz)+f\tau(z)^2+\frac14\tau(zD_Gz),
$$
$$
d_G=D_G\mathbf1,\qquad 2f=\tau(d_G).
\tag{25}
$$
这里 d_G 是活动值向量，与权差 d=c-b 区分。

令
$$
P_0=P(g_0)=\mathsf B d/2,\qquad
F_P=DP(g_0)[g_1]-3wP_0,\qquad
F_N=N(g_0)-\lambda P_0,
$$
$$
\mathcal S=p\alpha_B-q\alpha_C.
\tag{26}
$$
完整 true-dual 展开给
$$
\boxed{\frac23F_P=\mathsf B d\,\xi\mathcal S-A_1T.}
\tag{27}
$$

为使 (27) 自足，设 Vj=bp^j+cq^j、Jj=bp^j alphaB+cq^j alphaC。由 (21)
$$
\tau(g_1)=A_1+wu+\xi J1,\quad
\tau(g_0g_1)=wV2+\xi J2,\quad
\tau(g_0^2g_1)=wV3+\xi J3.
$$
而
$$
V3-3uV2+2u^3=\mathsf B d,\qquad
J3-2uJ2-TJ1=\mathsf B d(p\alpha_B-q\alpha_C).
\tag{28}
$$
后一式只需逐项用 p-u=c、q-u=-b，因此
(p-u)^2-bc=cd、(q-u)^2-bc=-bd。代入 P 的真实极化即得 (27)，没有用 g1 的独立简单值代替 jet。

把 (23) 代入 (27)，定义
$$
\xi_*=\frac{k\mathsf B d\,\mathcal S}{q\mathcal E T}.
\tag{29}
$$
得到完全普通的误差式
$$
\boxed{
F_P=-\frac{3q\mathcal E T\xi}{2k}(\xi-\xi_*),
\qquad
\xi-\xi_*=-\frac{2k}{3q\mathcal E T\xi}F_P.
}
\tag{30}
$$
所有反演因子均为当前旧单位，包括 xi=c1/c0。这里没有反 alphaB、alphaC、某个 discriminant 或 Hcal。

还得到新头 S 的显示付款：
$$
\boxed{
1=\frac{k\mathsf B d}{q\mathcal E T\xi}\mathcal S
-\frac{2k}{3q\mathcal E T\xi^2}F_P.
}
\tag{31}
$$
因此在原 FP 商中 S 是单位，(29) 不会把真实尺度 xi 压到零。这是普通理想身份，故保全部厚度。

S 也准确为
$$
\mathcal S=\alpha_C-p(\alpha_C-\alpha_B).
\tag{32}
$$
它的 p 一次头由 (24) 支付；本篇没有因此把 p 的其它值或 k 的纤维删去。

同样，从完整 N(g0) 而非一个替代谱式，有
$$
\boxed{
4F_N=-A_1T+
2\mathsf B d\{w-\lambda+\xi\mathcal S+v t\}.
}
\tag{33}
$$
直接来源如下。记 x=r+ct、y=s+bt、F=2f=A1+2br+2cs+2bc t，则
$$
W1=bpx+cqy,\qquad W2=bp^2x+cq^2y.
$$
原式为
$$
4N(g_0)=2W2-FV2-4uW1+2Fu^2+2bc\,pq\,t.
$$
代 (21) 后，w 部分用 (28)，xi 部分仍用 (28)，t 部分用
$$
p^2+q^2+pq-2u(p+q)-T=d(u+d).
$$
这逐项给 (33)。特别没有借 E0=0，故没有隐去一个 mean 误差。

## 5. 两参数的同点全部原行与原多项式

原三矩在当前 a=h=0、已付支撑图上的完整恢复为
$$
\lambda=\frac{2k-3}{2(k-2)},\qquad
c=\frac{2k-3}{2k(k-2)^3},\qquad b=1-c,
$$
$$
w=ck(k-1)(k-3).
\tag{34}
$$
这些是先前原三矩的双向图；k-2 等分母的支付保留其既刊普通来源。也可直接核
w+ck=lambda、2w+ck²=2lambda²、3w+ck³=4lambda³。没有借一次新计算来重新证明三矩排除。

现在在 B_B[p,k] 上保留全部明确旧单位像，并用
$$
q=p-1,\quad u=p-c,\quad T=bc-(p-c)^2,\quad
\xi=\xi_*,\quad
t=kp/\mathcal R,
$$
$$
A_1=(q/k)\mathcal E\,\xi_*^2,\quad
r=p(w+\xi_*\alpha_B),\quad
s=q(w+\xi_*\alpha_C).
\tag{35}
$$
其中新 S 的付款是 (31)，其余全部单位都按同一点代入 (35)，不取它们关于位置或 p 的范数作为新逆。

这里的两参数是 p、k；S0、xi、t、A1、r、s、lambda、b、c、w 均有明确表达。位置常数仍在整个 B_B 中，既不选 A、C 的一个根，也不假设 B_B 是域。

为了完整恢复物理多项式，定义
$$
\begin{aligned}
\Gamma_0(z)&=\frac p{\mathsf k_{AB}}\mathsf k_{zA},\\
\Gamma_1(z)&=w\Gamma_0(z)+
\frac{\xi_*p}{\mathsf k_{AB}}
 [\partial_A\mathsf k_{zA}-L_Z\mathsf k_{zA}],\\
\Gamma_B(z)&=\frac{p^2}{S_0\mathsf k_{AB}^2}\mathsf k_{zB},\\
\Gamma_C(z)&=\frac t{\mathsf k_{BC}}\mathsf k_{zC},
\end{aligned}
$$
$$
\boxed{
\Xi(z)=
\frac p{S_0\mathsf k_{AB}\mathsf k_{AZ}}\mathsf k_{zZ}.
}
\tag{36}
$$
它们是 z 次数至多五的普通多项式。C=infinity 已由 (13) 的齐次列保留；Z=infinity 时 k(z,Z)=-(1+z) 仍作为齐次五次 polar 使用，四个无穷远零阶没有被删掉。

在真实尺度上准确有
$$
\Gamma(z)=c_B(K(v(z),w_0),K(v(z),w_1),
                  K(v(z),w_B),K(v(z),w_C)),
\qquad
\mathcal U(z)=U_0\Xi(z).
\tag{37}
$$
所以 (36) 不含自由增加的高 jet 或任意新 Gram 配对。

令
$$
\boxed{
\mathscr P_*(z)=P(\Gamma(z))-P_0\Xi(z)^3,\qquad
\mathscr N_*(z)=N(\Gamma(z))-\lambda P_0\Xi(z)^2.
}
\tag{38}
$$
由 U0³=-P0、m=lambda U0，(38) 正是完整原物理 P/N 梯度的 cB³、cB² 倍。所有系数都在上述两参数环中；没有为消去 U0 而选一个立方根。

## 6. 所有旧节点值与新高 jet 同点保留

令三个原单位尺度
$$
\gamma_A=\frac p{S_0\mathsf k_{AB}},\qquad
\gamma_C=\frac{p\mathsf k_{AC}}{q\mathsf k_{AB}},\qquad
\gamma_Z=\frac{p\mathsf k_{AZ}}{\mathsf k_{AB}}.
\tag{39}
$$
它们只是本节的值倍数，不与原零点 Frobenius 系数的立方根混同。

从 (36) 直接有
$$
\Gamma(A)=\gamma_Ag_0,\quad
\Gamma(B)=g_B,\quad
\Gamma(C)=\gamma_Cg_C,\quad
\Gamma(Z)=\gamma_ZV,
$$
$$
\Xi(A)=\gamma_A,\quad
\Xi(B)=0,\quad
\Xi(C)=\gamma_Ck,\quad
\Xi(Z)=0.
\tag{40}
$$
这些等式包括 C 的齐次有限或无穷远表示；在无穷远评价时使用对应五次齐次列。

于是
$$
\mathscr P_*(B)=P_B,\qquad \mathscr N_*(B)=N_B,
$$
$$
\mathscr P_*(C)=\gamma_C^3(P_C-k^3P_0),\qquad
\mathscr N_*(C)=\gamma_C^2(N_C-\lambda k^2P_0),
$$
$$
\mathscr N_*(A)=\gamma_A^2F_N,\qquad
\mathscr N_*(Z)=\gamma_Z^2N(V).
\tag{41}
$$
另外 P(V)=0 已由 (34) 的三矩保留，故 P*(Z)=0；P*(A)=0 来自同一原 U0³=-P0。

原 A 导数的准确标签也能直接恢复。设 y=c10/c0=w-xi LZ；在先保 xi 而未施 (30) 的表达中，
$$
\Gamma'(A)=\frac{\gamma_A}{\xi}(g_1-y g_0),\qquad
\Xi'(A)=\gamma_A L_Z.
$$
故
$$
\boxed{
\mathscr P_*'(A)=\frac{\gamma_A^3}{\xi}F_P,\qquad
\mathscr N_*'(A)=\frac{\gamma_A^2}{\xi}(F_1-2yF_N),
}
\tag{42}
$$
其中 F1=DN(g0)[g1]-2lambda wP0。没有把双点一次式当作独立简单值。

原 B 分歧误差在 (8)、(16) 的位置理想中准确为零。于是前篇的三条真实 B 高 jet，由 (36) 的实际导数求出，并通过其 (22)、(26) 回全部原物理梯度；(38) 包含它们的完整数值，而不只含旧 Theta 已隐含的 polar 秩覆盖。

## 7. 原条件的普通运输与精确三十一系数模型

对任何原有理条件 F，先在真实原尺度上保 xi，最后作 xi=xi*。若分母只含旧单位，则
$$
F(\xi)-F(\xi_*)=(\xi-\xi_*)Q_F
\tag{43}
$$
在这个旧单位环中成立，QF 为实际有限差商。多项式部分可明确取
$$
Q_F=\sum_{j\ge1}f_j\sum_{i=0}^{j-1}\xi^{j-1-i}\xi_*^i.
$$
负幂部分用 xi、xi* 已付的单位差商；xi* 的逆仅来自 (31)。代 (30) 即把 (43) 完整回到原 FP。清实际已列分母正幂给普通多项式原身份，不借未知 factor 或未显示的裸除法。

同样，beta 的替换使用 (8)，C 的替换使用 (15)、(16)，三矩替换使用 (34) 的既刊普通反向身份。每层都是相同点的三角恢复；没有在不同根或不同物理尺度间拼合条件。

完整原 mean 函数仍定义为
$$
E_i=\tau(g_i^2)-2\tau(d_Gg_i)-2d_i^2+4fd_i
\quad(i=0,B,C),
$$
$$
E_1=2\tau(g_0g_1)-2\tau(d_Gg_1)-4d_0d_1+4fd_1.
\tag{44}
$$
E1 保留 true-dual 的两个 cross。将 (35) 逐项代入，不增加其它 mean 或删除任何一项。

记 [F(z)] 为该普通多项式的全部系数。则在整个上述实际两参数模型中，原完整三十三个物理梯度理想的拉回准确为
$$
\boxed{
J_{\rm phys}
=(E_0,E_1,E_B,E_C,\ [\mathscr P_*],\ [\mathscr N_*]).
}
\tag{45}
$$
右边可按固定清单写成四个 mean、十六个 P 系数、十一个 N 系数，共三十一项。这个计数是一个生成清单上界，不宣称独立、正则序列、最终商自由或有限。

(45) 的两方向是完整原来源：

1. 既刊物理 mean 向量身份将六个原 y 梯度与 E0、E1、EB、EC 及零点二矩误差精确相接。二矩误差已经由 (34) 为零，全部所用五列 confluent 左逆分母均为原支撑/尺度单位。

2. 全十六、十一最高与第二梯度本来就是 4P、-6N 的普通系数。当前 (38) 只乘同一真实 cB³、cB² 单位；(36)、(37) 保全部原物理六坐标，不把值多项式的任意偏导添为临界方程。

3. 反向 (41)、(42) 与零点值恢复全部既有节点、A 的真实两 jet、原 NV 和三矩相关标签。真正的其余完整物理系数也全部留在 (38)，并没有仅把九个旧节点值再次换序。

因此原位置关系、三矩、FP 消元及 (45) 同时保住原理想的非约化厚度。这里没有计算 Jphys 是否为单位理想。

## 8. 真实尺度的反向重建和没有遗漏的平方/立方分支

本节解释 (35)–(38) 为什么不是一个只有必要方向的自由 Gram 模型。

在同一旧单位环上添
$$
c_0^2=S_0,\qquad U_0^3=-P_0.
\tag{46}
$$
S0、P0 均已付，特征为零，所以这是忠实平坦的有限 étale 扩张；保留整个二次和三次代数，不选一个平方或立方根。

定义
$$
c_B=\frac p{c_0\mathsf k_{AB}},\qquad
c_C=\frac q{c_0\mathsf k_{AC}},\qquad
c_1=c_0\xi_*,
$$
$$
c_{10}=c_0(w-\xi_*L_Z),\qquad
c_Z=\frac{U_0}{c_0\mathsf k_{AZ}}.
\tag{47}
$$
把这些代入 (18)，逐项恢复 (2) 的全部十个对称配对以及 (19) 的全部 U 配对：p、q、t 来自 (23)，r、s、A1 来自 (21)，其余零由固定 K 的曲线自各向同性及真一阶导数给出。B 的分歧配对由 (8)、(16) 回原四条 F_beta 条件。真实六列及其全部二十一项 K 配对始终存在，不附加自由配对。

若恢复原 L 与 Frobenius 数据，可按
$$
L(A)=1/c_0,\quad
L'(A)=-c_{10}/(c_1c_0),\quad
L(B)=1/c_B,\quad L(C)=1/c_C,\quad L(Z)=0
\tag{48}
$$
作同一个五条件 Hermite 插值。它只用旧支撑差；未定的第六个线性系数不改变长度五代数上的这些数据。取 rA=c0/c1，则
w1=(1/rA)(v/L)'(A) 恰为 (18)。在活动代数上令 nu(L³z)=tau(z)，在 Z 上令 nuZ=2cZ³；活动 L 与各真迹系数非退化，故这完整恢复此前物理定义，并保 nu(L³)=tau(1)=1。

由 (46) 的忠实平坦性，以上整尺度恢复没有选择一个导致其它原分支丢失的根。所有位于位置常数环、p/k 或旧单位零面附近而尚合法的厚度都仍在模型中。仍被排在当前图外的原退化分支只按先前原分类处理，本篇不把范围扩大到未进入 simple-B/a=h=0 的其它层。

## 9. 本次实际新增及继续开放的目标

本篇完成了三项相互衔接的纯结果：

- 原 simple-B 位置条件的整六次加首一二次模型，每图位置常数环长度至多十二，包含 C=infinity、降头和原重数。
- 原真实尺度的完整恢复；真 FP 给 (30)、(31)，将 xi 消为同一点的显式式子，并支付 S 这个位置一次头。
- 四个真实 mean 和全部十六、十一物理系数在整位置常数环上的 p、k 两参数精确理想 (45)，其反向实际尺度通过整个有限 étale 代数恢复。

这不是把“位置有限”当成临界概形有限或排空。尚未证明 (45) 为单位理想，也没有删除 Hcal=0、Hcal 非零或任何其它未付面。旧 Hcal 唯一运行没有首个 checkpoint 返回的边界保持不变；本篇没有改写、重排、续算或拆取其数学尾。

若以后使用新计算，必须以 (45) 的固定 K、全部物理系数及上述整位置/尺度运输为真正的新原输入，预先登记完整目标、全部单位像、分母回收与一次资源预算。本篇没有产生一次数学运行。
