# R150：整 κjet 面的真实邻值一次恢复与四个原均值的同点参数式

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**新增结论。** 在三邻完整 K4、u=0、零点真实分歧的原图内，整 κjet 条件给出内部坐标 η 的一次方程，其头只含已有原单位。保留原 D 节点、D mean 与 Nw 后，这一方程反向恢复全部三条 κ 边行，不只是泛域的必要条件。再用同一个实际三角矩阵计算全部四个 mean 的加权迹，得到一条不含 η、h、λ 的明确参数多项式，并给其完整普通来源和反向替换。

本篇不宣称该参数多项式独立于其它原条件，不宣称剩余图为空，不反演它的任何系数。三个真实 K 边、三个实际邻点、原共同 m、全部物理 P/H 系数及尺度定义均保留。没有数学程序、导入、AST、试算或新 FIRST；不重开3971、3988、4049/S960的任何已冻结后尾。

## 1. 原范围、旧来源与记号分离

仅处理原四个约化单位活动点 A/B/C/D、孤立零点 w、恰三邻、完整活动 K4、u=0、w 真实分歧的同一图，并保整个 κjet=0 面。

使用：

1. [一般三邻真实矩阵与 D 节点源](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-nonzero-weight-sum-full-original-matrix-and-monic-quadratic-source.md)，完整 blob 9f140b4d7024cff5cbe2fd2f08569e60eef5567f，以下称原矩阵稿；
2. root4074《整个 κjet 零面的三条真实边线性恢复与原 P/N/mean 普通等价》，blob 197b2942e113aa490c9ea35f19fa3ed0013020b6，main b4d7386c7e9905f78c8dc28da0631d25e9615ab3，以下称三边稿；
3. 《最高 P/N、D mean 与 Jp/Cp 的普通付款》，blob 399de54313590a7c3339b06689ed4e71255c4541；
4. 《整 κjet 面的 P13/H8 消第三行——真实 K 边比、原单位与共同尺度首一三次》，canonical blob 2eaa68f30c0a3ac7401c3b7a039f474e321a5f82；
5. [4078 的非邻定义商与有限普通勘补](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-neighbor-u-zero-entire-D-first-nonneighbor-finite-original-correction.md)，canonical blob d40aebed7f34bcc6657d679fed6abbf2518d7be2。

本文不将旧 D 节点二次式或它与 P_D 的消元重新称为新增来源。新增约束来自三边稿的 κ 行按真实邻值 v_i 作加权，以及随后完整四个原 mean。

四权为 a_A,a_B,a_C,d，总和1。置
$$
n=1-d,\qquad R=2n-1=1-2d,\qquad c_d=1+2d.
\tag{1}
$$
n,d,R 和全部活动权是原单位。这里 c_d 不是 C 点的权。

沿原矩阵稿，实际 D 列二次头 γ 已付。同步缩放原 Gram 和原 m，记
$$
G=G_{\rm phys}/\gamma,\qquad m=m_{\rm phys}/\gamma,\qquad
v_i=U_{{\rm phys},i}/(2m_{\rm phys}).
$$
这保持实际 v_i，不是另造一个 Gram。原尺度定义及第10节的有限差商一直保留。

在非邻定义商 U_D=0 内，令
$$
u=v_A+v_B+v_C-1,\quad z=v_Av_Bv_C,\quad e=v^2-v.
$$
本篇最终取原 u=0 与三个原矩条件；为写普通来源，第9–10节保留全部这些误差。原 v_i、v_i-1、v_i-v_j、z 已付。

D 列在同一三点基中为
$$
T=\alpha+\beta v+e.
\tag{2}
$$
α、β是旧 D 列系数，不是权。本篇不使用其逆，也不反任何 T_i-T_j。

内部真实零对角算子记为 A，s=A1。写
$$
s=s_0+s_1v+he,\qquad
\lambda=\tau_\triangle s,\qquad
\eta=2\tau_\triangle(vs)-\lambda.
\tag{3}
$$
这里 λ、η均为原矩阵稿的内部坐标，分别不同于共同物理尺度 λ_sc 和旧位置坐标 η。以下公式中的 λ、η始终按(3)。

## 2. 同三根的矩商与真实完整矩阵

先在原非邻、u及矩理想的商中书写。准确有
$$
\tau_\triangle1=n,\qquad
\tau_\triangle v=\tau_\triangle v^2=\tau_\triangle v^3=\frac12,
$$
$$
v^3-v^2+2nzv-z=0,\qquad \xi=-\frac{zR}{2}.
\tag{4}
$$
于是
$$
H=
\begin{pmatrix}
n&1/2&0\\
1/2&1/2&0\\
0&0&\xi
\end{pmatrix},
\qquad
H^{-1}=
\begin{pmatrix}
2/R&-2/R&0\\
-2/R&4n/R&0\\
0&0&-2/(zR)
\end{pmatrix}.
\tag{5}
$$
det H=−zR²/8只含旧单位。原内部 Gram 的完整恢复是
$$
X=HA=
\begin{pmatrix}
\lambda&(\lambda+\eta)/2&\xi h\\
(\lambda+\eta)/2&K&(-K-z\lambda)/2\\
\xi h&(-K-z\lambda)/2&2nzK-z\eta
\end{pmatrix},
\quad K=zRh-2nz\lambda.
\tag{6}
$$
从而逐项
$$
A=
\begin{pmatrix}
(\lambda-\eta)/R&(\lambda+\eta-2K)/R&-z\lambda\\
2(n\eta-d\lambda)/R&(-\lambda-\eta+4nK)/R&-K\\
h&(K+z\lambda)/(zR)&2(\eta-2nK)/R
\end{pmatrix}.
\tag{7}
$$
本篇的 K 是(6)的一个标量；物理固定双线性核仍写作 K_phys。

令
$$
\mu=n\alpha+\frac{\beta}{2},\qquad
J=2\mu^2-\tau_\triangle T^2
=R\left(n\alpha^2+\alpha\beta+\frac z2\right),
$$
$$
C=T_A+T_B+T_C-2\mu=c_d\alpha-4nz.
\tag{8}
$$
C、J分别是已付 C_p、J_p 在真实插值头缩放后的像，不是假定新的裸参数多项式为单位。第9节给其未取商的准确差；本文对参数式中的 J 从不取逆。

完整四点算子和真实度数为
$$
D=
\begin{pmatrix}
A&d\,t\\
t^{\mathsf T}H&0
\end{pmatrix},
\quad t=(\alpha,\beta,1)^{\mathsf T},
\quad d_{\rm vec}=(s+dT,\mu),\quad F=\lambda/2+d\mu.
\tag{9}
$$
保留全部第四点项。

原 D mean 和原零点 Nw 的原矩阵稿身份为
$$
E_D=zRh-RJ-2d\alpha\lambda-\beta\eta,
$$
$$
4N_w^{\,0}=-2nz\lambda-zdR,\qquad
N_w^{\,0}=N_G((v,0)).
\tag{10}
$$
这里实际 H(w)=4m²Nw⁰。故
$$
\lambda_0=-\frac{dR}{2n},\qquad
h_0(\eta)=\frac{RJ+2d\alpha\lambda_0+\beta\eta}{zR}
\tag{11}
$$
只有旧单位分母。非零矩误差在第9节另外保留。

## 3. 真 κ 三边按邻值作加权

归一后三个实际内部边为
$$
Y_i=a_ja_kG_{jk},\qquad
\beta_i=1-2a_i,\qquad
r_i=T_i^2-2\mu T_i+J
\quad(\{i,j,k\}=\{A,B,C\}).
$$
三边稿的原行在本归一中为
$$
\boxed{\mathcal F_i=
2dCY_i-d\beta_i(\lambda T_i-RJ)+Rc_d a_ir_i.}
\tag{12}
$$
其来源并非三个自由边：若旧最高行 p=gT、真实相对尺度为 δ，则旧三边稿的 F_i 正是 δg²乘(12)。δ、g均为实际旧单位；全部原 P15/H10、E_D、非邻和尺度误差沿该稿正乘运输。

零对角原关系逐边给
$$
\lambda=2\sum_iY_i,\qquad
\eta=u\lambda-2\sum_i v_iY_i.
\tag{13}
$$
置
$$
B_v=\sum_i v_i\beta_i,\qquad
S_v=\sum_i v_i\beta_iT_i,\qquad
T_v=\tau_\triangle\bigl(v(T^2-2\mu T+J)\bigr).
$$
从(12)直接得到未取 P/N/mean 商的恒等式
$$
\boxed{
dC\eta=dCu\lambda-d\lambda S_v+dRJ B_v+Rc_dT_v
-\sum_i v_i\mathcal F_i.}
\tag{14}
$$
在(4)的商中，
$$
B_v=0,\qquad
S_v=z(c_d-4n\beta),
$$
$$
T_v=\frac R4\left[z(1-4\beta)-2d\alpha^2\right].
\tag{15}
$$
逐项核对：(4)给
τ(vT)=(α+β)/2、
τ(vT²)=(α+β)²/2−βzR；
再代(8)即得(15)最后一式。S_v则使用同三根的普通幂和，而非新均值。

定义
$$
A_\eta=4ndC,
$$
$$
W_\eta=
R\left\{
2d^2z(c_d-4n\beta)
+n c_dR\left[z(1-4\beta)-2d\alpha^2\right]
\right\},
$$
$$
\boxed{K_\eta=A_\eta\eta-W_\eta.}
\tag{16}
$$
由(14)–(15)，在矩商中仍保 Nw 的准确误差为
$$
\boxed{
\frac{K_\eta}{4n}
=-\sum_i v_i\mathcal F_i
-d(\lambda-\lambda_0)S_v.}
\tag{17}
$$
所以 Kη是原 κ 行与原 Nw 的普通组合。Aη的头只有旧 n,d,C；没有倒任何新的 N/P 头、未知范数、μ或 D 值差。

## 4. 反向恢复全部 κ 行，保整幂零

三边稿已经给出未取商的两条兼容：
$$
\sum_i\mathcal F_i=0,
$$
$$
\sum_iT_i\mathcal F_i
=2P_D-8dN_D-dCE_D,
\tag{18}
$$
其中 P_D=P((T,0))、N_D=N_G((T,0))。第9节在真实未取商 C、J 下使用(18)，不把矩商简式当字面定义。

评价阵
$$
V_T=
\begin{pmatrix}
1&1&1\\
v_A&v_B&v_C\\
T_A&T_B&T_C
\end{pmatrix}
$$
由通常的三次 Vandermonde 评价阵经行变换
T_i=v_i²+(β−1)v_i+α得到。因此
$$
\det V_T=(v_B-v_A)(v_C-v_A)(v_C-v_B)
\tag{19}
$$
是旧单位。全三个实际根一起保留。

由(17)–(19)及伴随矩阵，全部三条 F_i普通回返到
Kη、Nw、P_D、N_D、E_D和原基础误差。反向由(17)立即得到Kη。结合三边稿的 κ 与 F_i等价，在原基础误差理想 B 上有
$$
\boxed{
B+(N_w^{\,0},P_D,N_D,E_D,\kappa_{\rm jet})
=
B+(N_w^{\,0},P_D,N_D,E_D,K_\eta).}
\tag{20}
$$
这是普通理想等式，不是仅对几何点或根集成立。T_i的碰撞、全部幂零、α或β的任意零面都未删除。

在该商内可唯一恢复
$$
\eta_*=\frac{W_\eta}{A_\eta},\quad
\lambda_*=\lambda_0,\quad
h_*=\frac{RJ+2d\alpha\lambda_0+\beta\eta_*}{zR}.
\tag{21}
$$
(21)仅把已付款旧头的像作局部化；裸参数环中是否另有单位不由此推断。未取商返回时先用(16)正乘，见第9节。

## 5. 全四个原 mean 的字面加权迹

对实际四点 Gram 定义原 mean
$$
E_i=\tau(G_i^2)-2(Dd_{\rm vec})_i
-2d_{{\rm vec},i}^2+4Fd_{{\rm vec},i}.
$$
这里 i遍历全部A/B/C/D。对任意实际原对称G，无需矩条件，
$$
\boxed{
\mathcal E:=\sum_i a_iE_i
=\operatorname{tr}(D^2)-4\tau(d_{\rm vec}^2)+8F^2,}
\tag{22}
$$
其中 a_D=d。因为 τ(Ddvec)=τ(dvec²)，(22)是原四mean的固定线性组合，不增加外部均值。

记 τs²=τ△(s²)，μ=τ△T。原 D mean另有完全未取商的式子
$$
E_D=-RJ-2\bigl(\tau_\triangle(sT)-\lambda\mu\bigr).
\tag{23}
$$
由(9)展开完整块迹和度数平方，再用(23)，得到
$$
\boxed{
\mathcal E=\operatorname{tr}(A^2)-4\tau_\triangle s^2
+2\lambda^2+2dRJ+4dE_D.}
\tag{24}
$$
式(23)–(24)仍是四点实际恒等式；其中 J此时按真实2μ²−τT²定义。

在(4)商中，从(7)逐项乘出
$$
\operatorname{tr}(A^2)
=\frac{8(\eta-2nK)^2}{R^2}
-\frac{8\lambda K}{R}
+\frac{2(\lambda+\eta)^2}{R}
-2z\lambda^2-\frac{2(K+z\lambda)^2}{zR},
$$
$$
\tau_\triangle s^2
=\frac{-2\lambda\eta+n(\lambda+\eta)^2}{R}+\xi h^2.
\tag{25}
$$
将 zRh=K+2nzλ代入，所有 h²项普通合并，得
$$
\boxed{
\mathcal E=
\frac{8(\eta-2nK)^2}{R^2}
+4\lambda\left(1-\frac2R\right)(K-\eta)
-2\eta^2+4nz\lambda^2+2dRJ+4dE_D.}
\tag{26}
$$
这保留全部四mean的来源；没有只取外围两个 mean。

## 6. 真 λ、h恢复后的二次式及全部差商

置
$$
K_c=RJ-\frac{d^2R}{n}\alpha+dRz,\qquad
K_* =K_c+\beta\eta,
\qquad K_N=nK_c=R(nJ-d^2\alpha+ndz).
\tag{27}
$$
把(11)代入(26)，得到
$$
\begin{aligned}
F_\kappa(\eta)={}&
\frac8{R^2}\left[(1-2n\beta)\eta-2nK_c\right]^2\\
&+\frac{2dc_d}{n}\left[K_c+(\beta-1)\eta\right]
-2\eta^2+\frac{d^2R^2}{n}z+2dRJ.
\end{aligned}
\tag{28}
$$
此为η的至多二次多项式。其二次头没有被反演。

为把(28)普通回原，定义
$$
\Phi(\lambda,K,\eta)=
\frac{8(\eta-2nK)^2}{R^2}
+4\lambda(1-2/R)(K-\eta)
-2\eta^2+4nz\lambda^2+2dRJ.
$$
令 K_0(h)=zRh−2nzλ0。按差幂定义
$$
Q_\lambda=
\frac{
\Phi(\lambda,zRh-2nz\lambda,\eta)
-\Phi(\lambda_0,K_0(h),\eta)}
{\lambda-\lambda_0},
$$
$$
Q_K=
-\frac{32n}{R^2}\left[\eta-n(K_0(h)+K_*)\right]
+\frac{2dc_d}{n}.
\tag{29}
$$
(29)的第一项是明确的多项式有限差商；不反λ−λ0。第二项是同一二次式对 K的有限差商。

在矩商中
$$
K_0(h)-K_*=E_D+2d\alpha(\lambda-\lambda_0),
$$
$$
\boxed{
\mathcal E=
F_\kappa(\eta)+(4d+Q_K)E_D
+(\lambda-\lambda_0)(Q_\lambda+2d\alpha Q_K).}
\tag{30}
$$
第9节给未取矩商时(30)的完整附加误差。不存在先把λ或h恢复当字面零、后遗漏原Nw/ED乘子的步骤。

## 7. 新的纯参数 mean 标量

记 A=Aη、W=Wη，并置
$$
X_\eta=(1-2n\beta)W-2A K_N.
$$
定义完整多项式
$$
\boxed{
\begin{aligned}
E_\kappa={}&8n^2X_\eta^2
+2dc_dR^2A\left[A K_N+n(\beta-1)W\right]\\
&-2n^2R^2W^2+d^2nR^4zA^2+2dn^2R^3J A^2.
\end{aligned}}
\tag{31}
$$
其所有记号由 n,z,α,β及d=1−n明确给出，J按(8)；没有η、h、λ，也没有新参数分母。普通展开正是
$$
E_\kappa=n^2R^2 A^2F_\kappa(W/A).
\tag{32}
$$
(32)只是说明(31)的来源；(31)本身不含A的逆。

写 Fκ(η)=f₂η²+f₁η+f₀，则
$$
f_2=\frac{8(1-2n\beta)^2}{R^2}-2,\qquad
f_1=-\frac{32n(1-2n\beta)K_c}{R^2}
+\frac{2dc_d}{n}(\beta-1).
$$
有完整差幂身份
$$
\boxed{
A^2F_\kappa(\eta)-\frac{E_\kappa}{n^2R^2}
=K_\eta\left[f_2(A\eta+W)+Af_1\right].}
\tag{33}
$$
因此在矩商中，(30)、(33)给出
$$
\begin{aligned}
E_\kappa={}&n^2R^2A^2\left[
\mathcal E-(4d+Q_K)E_D
-(\lambda-\lambda_0)(Q_\lambda+2d\alpha Q_K)
\right]\\
&-n^2R^2K_\eta\left[f_2(A\eta+W)+Af_1\right].
\end{aligned}
\tag{34}
$$
这是原四mean、原κ行、Nw与ED的普通组合。未知f₂及全部零面保留。

反向在同一个已付头的原商中，(33)返回Fκ，(30)返回加权四mean。因为a_C是旧单位，
$$
(E_A,E_B,E_C,E_D)
=(E_A,E_B,\mathcal E,E_D).
$$
故保(20)及原D节点后，可用Eκ替换该加权mean，同时必须保E_A、E_B、E_D。没有用一个标量替代全部四mean。

## 8. 全部真实 K 边与节点仍在同一点

恢复(21)后，定义
$$
s_i^*=\frac{\lambda_0-\eta_*}{R}
+\frac{2(n\eta_*-d\lambda_0)}R\,v_i+h_*e_i.
$$
对三个实际邻点，
$$
\boxed{
G_{ij}^*=\frac{\lambda_0/2-a_ks_k^*}{a_i a_j},\qquad
G_{iD}^*=T_i.}
\tag{35}
$$
(35)来自原零对角式Y_k=λ/2−a_ks_k，不是自由选择一个与K无关的Gram。

每条实际物理边仍须满足
$$
\gamma_i'\gamma_j'K_{\rm phys}(\bar v(t_i),\bar v(t_j))
=\gamma\,G_{ij}^*,
$$
$$
\gamma_i'\gamma_D'K_{\rm phys}(\bar v(t_i),\bar v(t_D))
=\gamma\,T_i.
\tag{36}
$$
两端为同一个真实位置和实际幅度；在未取商环中的差由(20)–(21)、原边定义和第10节运输。

原矩阵稿的全部节点继续采用同一实际行G_i，保
$$
N_G(G_i)+4m^3v_i^2,\qquad
P(G_i)+8m^3v_i^3
\quad(i=A,B,C),
$$
$$
P_D,\quad N_D.
\tag{37}
$$
不为三个点分别选m。完整27物理系数和六均值向量的其它来源也保持；(37)并不自动替代完整H/P多项式。

例如完整三角mean仍由实际矩阵计算：
$$
\epsilon=
H^{-1}\begin{pmatrix}
\operatorname{tr}(A^2)\\
\operatorname{tr}(VA^2)\\
\operatorname{tr}((V^2-V)A^2)
\end{pmatrix},
\quad
V=\begin{pmatrix}0&0&z\\1&1&-2nz\\0&1&0\end{pmatrix},
$$
$$
E_\triangle=\epsilon+dT^2-2A(s+dT)-2d\mu T
-2(s+dT)^2+4F(s+dT),
\tag{38}
$$
各乘法在同一三点代数中完成。代(21)保留全部三系数，或按第7节仅用Eκ替换一个已说明的线性组合。没有因恢复而丢掉某个 mean。

## 9. 未取矩商的有限普通误差

这一节使(14)–(34)不依赖“在矩商中看起来成立”的省略。所有新增误差都按以下有限公式实际构造。

### 9.1 全矩、特征系数与真实头

在真实非邻点尚未置零前，令
$$
t=\frac{U_D}{2m}=\frac{K(w,u_D)}{2\gamma m}.
$$
原定义τU=m以及Ew、Cw给
$$
m_1:=\tau_\triangle v=\frac12-dt,\quad
m_2=\frac12+r_2-dt^2,\quad
m_3=\frac12+r_3-dt^3,
$$
$$
r_2=\frac{E_w}{4m^2},\qquad
r_3=\frac{2C_w+3mE_w}{8m^3}.
\tag{39}
$$
这里m、U为同步归一后的真实量；第二个t式保留实际γ。

记实际σ=Σi<j v_i v_j，则原三根特征式给
$$
\boxed{
\sigma-2nz=
u+2(1+u)r_2-2r_3
+2dt\,[\sigma-(1+u)t+t^2].}
\tag{40}
$$
继续以
$$
m_{j+3}=(1+u)m_{j+2}-\sigma m_{j+1}+zm_j
\tag{41}
$$
产生所用全部高矩；这是三真实根的普通递推，未反任一v_i。

真实
$$
\mu_a=n\alpha+(\beta-1)m_1+m_2,
$$
$$
J_a=2\mu_a^2-
\{m_4+2(\beta-1)m_3+[(\beta-1)^2+2\alpha]m_2
+2\alpha(\beta-1)m_1+n\alpha^2\},
$$
$$
C_a=\sum_iT_i-2\mu_a
$$
与(8)中的μ,J,C之差，都由(39)–(41)和u组成的有限多项式差给出。C_a= C_p/g具有真正旧单位来源。参数像C在基础商内由
$$
1=\frac{C}{C_a}+\frac{C_a-C}{C_a}
\tag{42}
$$
付款；不得把C在裸参数环中未经证明地称为单位。

任何包含η*=W/A的显示式，普通回填前先以(16)、(33)正乘。最后只用真实C_a的旧逆和(42)；不新增裸C局部化。

### 9.2 η行的完整矩误差

未取商时按实际C_a,J_a,μ_a定义(12)及S_v,T_v。置
$$
S_0=z(c_d-4n\beta),\qquad
T_0=\frac R4[z(1-4\beta)-2d\alpha^2].
$$
完整式为
$$
\begin{aligned}
\frac{K_\eta}{4n}={}&
dC_a u\lambda-d(\lambda-\lambda_0)S_v-d\lambda_0(S_v-S_0)
+dRJ_a B_v\\
&+Rc_d(T_v-T_0)-\sum_i v_i\mathcal F_i
-d(C_a-C)\eta.
\end{aligned}
\tag{43}
$$
式(43)是(14)的普通展开，没有丢掉定义差。

所有差的明确有限构造为
$$
B_v=(1+u)-2m_1,
$$
$$
S_v=\alpha\ell_1+(\beta-1)\ell_2+\ell_3
-2[\alpha m_1+(\beta-1)m_2+m_3],
$$
$$
\begin{aligned}
T_v={}&m_5+2(\beta-1)m_4+[(\beta-1)^2+2\alpha]m_3\\
&+2\alpha(\beta-1)m_2+\alpha^2m_1
-2\mu_a[\alpha m_1+(\beta-1)m_2+m_3]+J_a m_1,
\end{aligned}
\tag{44}
$$
其中ℓ_j是同三根的未加权幂和，ℓ₁=1+u、ℓ₂=(1+u)²−2σ、ℓ₃=(1+u)³−3(1+u)σ+3z。将(39)–(41)代入，(43)全部附加项都有原t/u/Ew/Cw标签。

### 9.3 真实矩阵对参考矩阵的有限差

置
$$
H_a=
\begin{pmatrix}
n&m_1&m_2-m_1\\
m_1&m_2&m_3-m_2\\
m_2-m_1&m_3-m_2&m_4-2m_3+m_2
\end{pmatrix}.
\tag{45}
$$
若E是实际三点评价矩阵，则H_a=E^Tdiag(a_i)E，故det H_a由原权和全部邻值差付款。H的逆只用(5)。完整逆差为
$$
H_a^{-1}-H^{-1}=-H_a^{-1}(H_a-H)H^{-1}.
\tag{46}
$$

保持s=s_0+s_1v+he及(3)的真实定义。令
$$
E_s=\tau_\triangle(es),\quad
K_a=-\lambda\sigma+u(\lambda+\eta)-2E_s.
$$
原零对角的全部六项字面为
$$
X_a=
\begin{pmatrix}
\lambda&(\lambda+\eta)/2&E_s\\
(\lambda+\eta)/2&K_a&((u-1)K_a-z\lambda)/2\\
E_s&((u-1)K_a-z\lambda)/2&(\sigma-u)K_a-z\eta
\end{pmatrix}.
\tag{47}
$$
最后一项可用
(vi vj)²=σvi vj−z(vi+vj)
直接逐边导出；故(47)未借矩商。

明确有
$$
E_s-\xi h=(m_2-m_1)s_0+(m_3-m_2)s_1
+(m_4-2m_3+m_2-\xi)h.
\tag{48}
$$
因此X_a−X和H_a−H都由(39)–(41)正向产生。令
A_a=H_a^{-1}X_a，A_0=H^{-1}X；
s_a为实际三系数，s_*^0=H^{-1}(\lambda,(\lambda+\eta)/2,\xi h)^T。
由(46)给出A_a−A_0、s_a−s_*^0的全部有限乘积差。

记
$$
\begin{aligned}
\epsilon_{\rm mat}={}&
\operatorname{tr}((A_a-A_0)A_a+A_0(A_a-A_0))\\
&-4\{(s_a-s_*^0)^TH_as_a
+(s_*^0)^T(H_a-H)s_a
+(s_*^0)^TH(s_a-s_*^0)\}\\
&+2dR(J_a-J).
\end{aligned}
\tag{49}
$$
由完全字面的(24)，准确有
$$
\mathcal E=\Phi(\lambda,zRh-2nz\lambda,\eta)+4dE_D+\epsilon_{\rm mat}.
\tag{50}
$$
这里真实mean及真实矩阵从未替换成无标签的自由数据。

### 9.4 λ、D mean的未商误差及最终 ordinary 组合

令
$$
\epsilon_D=E_D-[zRh-RJ-2d\alpha\lambda-\beta\eta].
$$
由(23)，它的具体有限式为
$$
\epsilon_D=-R(J_a-J)
-2\{\tau_\triangle(sT)-\lambda\mu_a
-[d\alpha\lambda+\beta\eta/2+\xi h]\}.
\tag{51}
$$
括号使用(45)的实际乘积，所以每项都由上述原基础误差产生。

同样设
$$
\epsilon_N=4N_w^{\,0}-[u\eta-2nz\lambda-zdR].
$$
为完全固定该误差，定义
$$
T_e=\tau_\triangle(eT),\quad
X_d=(\lambda+\eta)/2+d\,\tau_\triangle(vT),\quad F=\lambda/2+d\mu_a.
$$
直接代原完整N得
$$
4N_w^{\,0}
=2E_s+2dT_e+(2-4m_1)X_d
+F(4m_1^2-2m_2)+K_a.
\tag{52}
$$
其中Te=α(m₂−m₁)+β(m₃−m₂)+m₄−2m₃+m₂。故εN的全部矩费用由(39)–(48)明确产生。

这里 Nw⁰ 仍按 N_G((v,0)) 定义。未取非邻商时，真实零点原 H 值是
H_w=4m²N_G((v,t))，必须另外使用
$$
\boxed{
N_w^{\,0}=\frac{H_w}{4m^2}
-t\,\mathcal D_v-t^2\,\frac{dR}{2}(\mu_a-F),}
$$
$$
\mathcal D_v=DN_G((v,0))[e_D]
=d\left[-X_d-m_1\mu_a+2Fm_1+\frac12\tau_\triangle(vT)\right].
\tag{52a}
$$
(52a)是完整N的有限二次展开；与(39)的实际t一起回原K(w,u_D)。没有把N((v,0))在未取商环中直接称为真实H(w)。

因此
$$
\lambda-\lambda_0=\frac{u\eta+\epsilon_N-4N_w^{\,0}}{2nz},
$$
$$
K_0(h)-K_*=E_D-\epsilon_D+2d\alpha(\lambda-\lambda_0).
\tag{53}
$$
结合(29)、(50)，(30)的准确未商版本为
$$
\boxed{
\mathcal E=
F_\kappa(\eta)+(4d+Q_K)E_D
+(\lambda-\lambda_0)(Q_\lambda+2d\alpha Q_K)
+\epsilon_{\rm mat}-Q_K\epsilon_D.}
\tag{54}
$$
将(54)代(33)，最终(34)只需再减
$$
n^2R^2A^2(\epsilon_{\rm mat}-Q_K\epsilon_D)
\tag{55}
$$
便得到未取商的完整普通身份。再代(43)、(53)，所有项回到真实κ行、P_D/N_D、四mean、Nw以及t/u/Ew/Cw和原定义差。没有遗漏高次矩误差，也没有对这些误差只作根集消除。

## 10. 原尺度、非邻点及实际 K 的最后运输

上述有限矩误差同点使用真实v_i与真实σ，不把σ、λ、η或坐标差分开另选。

首先，归一γ来自原实际插值头。沿分歧物理恢复，若p=gT、M为形状Gram，则
$$
G=M/(\delta g),\qquad
\gamma=\lambda_{\rm sc}^2\gamma_w^2\delta g
$$
在原γ定义商中成立。若保定义误差εγ，则完整式是
$$
G_{\rm phys}-\gamma G
=\lambda_{\rm sc}^2\gamma_w^2(M-\delta gG)-\epsilon_\gamma G.
\tag{56}
$$
任何mean、N或节点的替换均用有限乘积差展开(56)。γ、δ、g、λ_sc、γw是已付实际单位，没有把共同尺度或δ任意规范为1。

其次(39)–(40)、(52a)已经保留非邻 t。原 D 节点的两个完整实际值为
$$
\mathcal C_D=P_D+8m^3t^3,\qquad
\mathcal H_D=N_D+4m^3t^2.
\tag{57}
$$
故凡(18)、(20)等处的P_D、N_D，未取商回填时分别用
P_D=𝒞_D−8m³t³、N_D=ℋ_D−4m³t²；这两项也同点正乘回K(w,u_D)。

对本篇有限表达式先合并实际分母，使用
$$
F(X)-F(Y)=
\sum_j(X_j-Y_j)
\frac{
F(Y_1,\ldots,Y_{j-1},X_j,\ldots,X_s)
-F(Y_1,\ldots,Y_j,X_{j+1},\ldots,X_s)}
{X_j-Y_j}
$$
的逐变量差幂形式。每个显示商是多项式差商，不反差。于是全部t项正向回
K(w,u_D)/(2γm)，Ew/Cw按(39)回原；这与独立4078勘补的有限构造一致，并非声称旧机器已计算本篇乘子。

实际H_a和参考H的逆差仅用(46)的两个已付行列式。含C像的恢复按(42)先正乘，不偷用裸C逆。其余分母全部来自真实已付权、n,d,R,z、邻值差和实际尺度。合并所有乘子后取这些实际分母的共同正乘，便把(20)、(34)/(55)及(35)–(38)返回原环中的普通多项式身份；同时保持相同的字面实际单位目标。

## 11. 准确结论及尚留来源

本篇新增的有限普通模型为：

- 在原基础误差、Nw、D节点和D mean一起保留时，整κ行与具有旧单位头的Kη普通等价；
- λ、η、h均由(11)、(16)恢复，三个真实内部K边依(35)唯一同点恢复；
- 四个原mean中一个准确线性组合由明确参数式Eκ替代，另外两个三角mean及E_D仍保；
- 同一原m的全部节点、实际K位置/尺度定义与完整P/H系数继续保留。

没有计算或宣称Eκ与既有P_D/N_D互素，没有删除任何未知头、D值碰撞或幂零。这里的参数式是完整原κ与原均值的新低次接口，不是一般四参数Gram替代物，也不是原ISP完成。
