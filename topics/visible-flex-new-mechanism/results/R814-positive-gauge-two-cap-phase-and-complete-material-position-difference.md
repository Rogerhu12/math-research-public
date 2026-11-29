# R814　正向辅助标架的完整周期规范、两真实刚帽及同材料位置差

在 R809 的实标架 $R=(P,T,N)$、固定材料 $g=m(r)^2dr^2+r^2d\phi^2$ 上，用 $A_i=P\cdot T_i,B_i=N\cdot T_i,C_i=N\cdot P_i$。记
$$
 J=-mA_\psi,\quad z=-mA_r,\quad
 G=z_\psi-J_r=m'A_\psi+m(C_rB_\psi-C_\psi B_r),\quad
 H=C_\psi-rA_rB_\psi+rA_\psi B_r.
$$
圆周角均取正向绕数一的实提升，$\langle f\rangle$ 是相应真实圆角的 $2\pi$ 归一均值。假设 $m>0$，整个待变换域 $J\ge j_0>0$，所用混合导数存在；例如在正切口间各变量充分光滑，或在每一片内成立且实际接线两侧的物质六迹匹配。这个统一正余量是新资格，某个网点或一端正向不能单独给出。外内真边分别记 $b,a$。以下也适用于不变号的任一紧正向区间，不假定高斯曲率同号。

## 1　唯一的两个规范条件

令 $M=\langle J\rangle_\psi$ 且
$$
 \chi(r,\psi)={1\over M}\int_0^\psi J(r,s)\,ds,\qquad
 \Gamma'={\langle J(z-M\chi_r)\rangle_\psi\over M^2},\qquad
 \Gamma(b)=0,\qquad \alpha=\chi(r,\psi)+\Gamma(r).
$$
$\chi(r,0)=0$、$\chi(r,\psi+2\pi)=\chi(r,\psi)+2\pi$，故对每一 $r$ 有唯一取定实支的全圈逆 $\psi=\Theta(r,\alpha)$。写星标为 $R^\star(r,\alpha)=R(r,\Theta(r,\alpha))$ 求出的真联络，不旋转空间标架或更改给定物质度量。反函数和乘积法则给
$$
 J^\star=(J\circ\Theta)\Theta_\alpha=M,\qquad
 z^\star=z\circ\Theta+(J\circ\Theta)\Theta_r
       =[z-M(\chi_r+\Gamma')]\circ\Theta.
$$
由 $d\alpha=J\,d\psi/M$ 知 $\langle z^\star\rangle_\alpha=0$。若另一保向重标也把 $J^\star$ 化为无角项，其新角导必为 $J/M$，所以两标只差一个径函数；再以第二条件和同一外圈标原点即消掉该自由度。

两行缺陷都是角密度，
$$
 G^\star=\Theta_\alpha G\circ\Theta,\qquad H^\star=\Theta_\alpha H\circ\Theta.
$$
第一式由混导互换，第二式由 $C^\star_\alpha=\Theta_\alpha C_\psi$ 及 $A^\star_r=A_r+A_\psi\Theta_r,\ B^\star_r=B_r+B_\psi\Theta_r$ 的交项消去。故
$$
 M'=-\langle G^\star\rangle_\alpha=-\langle G\rangle_\psi,\qquad
 z^\star=\mathcal I_\alpha G^\star,
$$
其中 $\mathcal I f$ 是导数为 $f-\langle f\rangle$、自身均值零的唯一周期原函数。它等于 $(2\pi)^{-1}\int_0^{2\pi}(\pi-s)f(\alpha-s)ds$，所以 $\|z^\star\|_\infty\le(\pi/2)\|G^\star\|_\infty$。原场只用一阶导就能积分规范，因为
$$
 M\chi_r=z(r,\psi)-z(r,0)-\int_0^\psi G(r,s)ds+\chi\langle G\rangle_\psi .
$$
对非零误差也无 $m'$、$B_\psi$ 或曲率作分母。若 $G=0$ 且外帽确给 $M(b)=1$，则在整段 $M=1,z^\star=0$。仅知 $G=0$ 的一部正切口不能把未知的常 $M$ 定为一。

## 2　两帽材料相位、位姿和六迹

在真刚帽 $s$ 上设原标架是 $(Q_s e_r(\lambda_s),Q_s e_\phi(\lambda_s),Q_s e_z)$，$m(s)=1$，其中 $\phi=\lambda_s(\psi)$ 是真实材料标，$\lambda_s'>0$ 且绕数一。帽在同一世界框的位置是 $C_s+sQ_s e_r(\phi)$。由 $J_s=\lambda_s'$ 得 $M(s)=1$，$\chi_s=\lambda_s-\lambda_s(0)$，新端标准确给
$$
 \phi=\alpha+\lambda_s(0)-\Gamma(s).
$$
因此从外帽发展时在真 $G=H=0$ 支上全径同一 $\phi=\alpha+\lambda_b(0)$。内帽额外材料相位条件为 $\lambda_a(0)-\Gamma(a)=\lambda_b(0)\pmod{2\pi}$，仍须把外发展实际全圈位置接到所给 $C_a,aQ_a e_r(\phi)$。刚帽存在独立的材料永久标识，不因选规范就可逐端任换 $Q_s$ 或 $C_s$。当同标架/相位的两圈角导确已相等，真实世界位置余下仅为一个三维常向量，检一真实标记可确定。在未解场必须保全圈。硬两帽世界六迹应为未缩放偏导
$$
 (F,F_r,F_\phi,F_{rr},F_{r\phi},F_{\phi\phi})
 =(C_s+sQ_s e_r,\ Q_s e_r,\ sQ_s e_\phi,\ 0,\ Q_s e_\phi,\ -sQ_s e_r).
$$
真世界材料给定相位若还含既有内旋量，须将其纳入 $Q_s$ 与材料标的原有分工。若只在正切口拼原非刚帽，必须改用原真实反标的全端函数。$X,\Phi$ 的三径迹按实际 $\Theta_r,\Theta_{rr}$ 链式转移，不能把一条切口的标记相同升级成两个角径迹为零。

## 3　未解候选的两个实际位置发展

在固定 $\psi$ 从真端 $s$ 定义一个单侧原函数
$$
 \Phi_r=z,\quad X_r=mP+r zT,\quad
 e=\Phi_\psi-J,\quad K=X_\psi-rJT .
$$
$e_r=G,\ K_r=rGT+mHN$，端初值应按原真实数据付。用星标架从同一真端重新积分 $\Phi^\star_r=z^\star,X^\star_r=mP^\star+r z^\star T^\star$，起始值取原端函数与 $\Theta(s,\alpha)$ 的复合。记 $\widetilde X=X(r,\Theta)$、$\widetilde\Phi=\Phi(r,\Theta)$。链式给出有号的世界及材料标差
$$
 \widetilde\Phi-\Phi^\star=\int_s^r(e\circ\Theta)\Theta_u\,du,\qquad
 \widetilde X-X^\star=\int_s^r(K\circ\Theta)\Theta_u\,du. \tag{1}
$$
负向积分也照此。等式在端点 $r=s$ 为零，而其径导于端点一般为被积函数的真实端迹。选择两端基准或插值补两帽时，必须分别使用两侧的 (1)，并对径向窗及真实端函数作乘积求导。

统一写 $D_U=\int_s^r U(u,\Theta)\Theta_u\,du$。固定 $\alpha$ 有
$$
 (D_U)_r=U\Theta_r,\quad (D_U)_{rr}=(U_r+U_\psi\Theta_r)\Theta_r+U\Theta_{rr},
 \quad (D_U)_{r\alpha}=U_\psi\Theta_\alpha\Theta_r+U\Theta_{r\alpha}.
$$
右边 $U$ 及其导数都在原真实 $(r,\Theta)$。$(D_U)_\alpha$ 是最后一式的沿径积分；二角导的被积函数为
$$
 (U_{\psi\psi}\Theta_\alpha^2+U_\psi\Theta_{\alpha\alpha})\Theta_r
  +2U_\psi\Theta_\alpha\Theta_{r\alpha}+U\Theta_{r\alpha\alpha}.
$$
这给同一个 $\alpha$ 上两发展相差的完整六项。真实物质点要分别用 $\widetilde\Phi^{-1}(\phi)$、$(\Phi^\star)^{-1}(\phi)$，再用 R809(5) 的完整链式。若两反标的正向下界均为 $j>0$，两逆标的同标记差至多 $\|D_e\|_\infty/j$。例如同一物质标上的位置差至多 $\|D_K\|_\infty+\|\widetilde X_\alpha\|_\infty\|D_e\|_\infty/j$。各导数若用范数包围，还要给原六个有理链式量的实际角连续模；直接用独立反标与原始六项亦可。规范在真解上保持整个材料嵌入，在未解试件上没有这种免费相等。

对直接在规范中发展的一个分支，若 $\Phi^\star_\alpha>0$，记 $e^\star,K^\star$ 为该发展真实误差，$L=(K^\star-rT^\star e^\star)/(M+e^\star)$。则 $F_\phi=rT^\star+L$、$F_{r|\phi}=mP^\star-z^\star L$。在所选端 $e^\star=K^\star=0$、径距有界、$m,r$ 与反标的正下界有界时，$\|L\|_\infty\le C(\|G^\star\|_\infty+\|H^\star\|_\infty)$。于是
$$
 |g_{F,rr}/m^2-1|\le {2|z^\star||L|\over m}+{(z^\star)^2|L|^2\over m^2} .
$$
径Gram的一阶缺陷消失，另两Gram仍实读。两侧发展若尚有实际端位差，$\chi'(v-rTh)$ 等真项要按 R809(4) 加入。此处不宣称其在未合的整个中央也二阶小。

## 4　直接去掉一个实角函数的局部完备坐标

固定紧域上的近场基 $R_0$，设 $\Omega_0=\operatorname{vee}(R_{0,\psi}R_0^T)$，有 $\Omega_0\cdot N_0=J_0/m>0$。在恒等邻域用 $\operatorname{cay}(\eta)=(I-\widehat\eta)^{-1}(I+\widehat\eta)$。对每一 $r,\psi$ 求唯一接近 $\psi$ 的 $\rho$ 满足
$$
 \operatorname{cay}^{-1}\big(R(r,\rho)R_0(r,\psi)^T\big)\cdot\Omega_0(r,\psi)=0. \tag{2}
$$
在 $R=R_0,\rho=\psi$ 时左侧对 $\rho$ 的导为 $|\Omega_0|^2/2$。其在紧域有统一正下界。对 $C^1$ 充分近的场，逐点隐函数定理与紧性给统一小窗口内唯一光滑支；周期闭合由唯一性给出，$\rho_\psi$ 由隐导且仍严格正。仅需基圈浸入，不要求它在 $SO(3)$ 无自交。为了两径二角和所需混合导，基和场须有相应的实际正则性；若有径拼点，需同材料片间的所需真实迹。端上的材料常数/世界姿态仍按第2节对齐。

因而此邻域的每个保向重标等价类，都可在 (2) 上用两实函数 $u,v$ 表示代表：
$$
 \eta=uP_0+vT_0-\frac{u(\Omega_0\cdot P_0)+v(\Omega_0\cdot T_0)}
                              {\Omega_0\cdot N_0}N_0,\qquad
 R=\operatorname{cay}(\eta)R_0 .
$$
唯一性限近恒等重标；离散的远处自对称没有被当作同一局部零向量。这是实函数的局部完备性，单个有限 Fourier 空间一般不在重标复合下不变。任何未来有限截断都要另付投影与实体六迹差。第1节是无需近场假设的规范，(2) 是可直接参数化的近场切片，两者通常是不同的辅助标。已有 R809 的全部三旋量方向和费用不据此删改；真正的两场后继要先接自然母本、付同一材料标签的转移、求全部新两场方向和连续端区，并保独立未截断的原Gram、帽姿和整壳门。这里没有原指定材料的完整非零有限幅根或整壳连续法管证书。
