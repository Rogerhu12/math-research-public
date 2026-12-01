# R1736　原 Hecke 整截面刚化到完整 Miller 核、混合 jet 与两个有理点字符和

2026-12-01。取 R1734 的源靶 Fermat 曲线 $b_i^3+v_i^3=1$、标记 $Q_i=(1,0)$、$x_i=v_i/(1-b_i)$、$y_i=(1+b_i)/(1-b_i)$ 及底微分 $\omega_i=dv_i/b_i^2=-dx_i/y_i=-dy_i/(2x_i^2)$。$3y_i^2=4x_i^3-1$。取 $p=6k-1\equiv11\bmod12,\ p>37,\ a=2k,\ m=3k-1,\ q=p+1=3a$；$E_0:V^2=U^3+v_0^2,\ v_0^2=-108,\ Q=(0,v_0),\ \gamma^3=432,\ c_y^2=-3v_0^2=324$。用 $D_i=d/\omega_i$ 表示 Fermat 底导数，用 $D=d/(dU/2V)$ 表示旧原曲线导数。几何标记先允许在未分歧整数环 $W$，相对 Cartier 对外参数线性。

## 1. 完整对应在旧 $E_0$ 上的两张标记图与刚化常数

R1734 付清的本原整截面属于 $\mathcal O(qQ_s)\boxtimes\mathcal O(qQ_t)$。在特纤维其零除子正是前向相对 Frobenius $\phi$ 的图与反向相对 Frobenius $\psi$ 的图，均重一。两箭头取原点到原点。将截面沿 $P_s$ 的纤维限制，靶除子是 $[\phi P_s]+\psi^*[P_s]$，在 Picard 中等于 $q[Q_t]$；减去 $P_s=Q_s$ 同式，在 $\operatorname{Pic}^0$ 上实际得到 $\phi+\widehat\psi=0$。因此 $\psi\phi=[-p]$。这用的是线丛全域等式，单独微分为零不够。写 $\phi:(b,v)\mapsto(b^p,\mu v^p)$、$\psi:(b,v)\mapsto(b^p,\mu' v^p)$，$\mu,\mu'\in\mu_3$ 是物理线的相位（后者见 R1734 §3）。标准模型 $3y^2=4x^3-1$ 在 $\mathbf F_p$ 上的 Frobenius 满足 $F^2=[-p]$：每个 $y\in\mathbf F_p$ 恰有一 $x$，另有 $O$，故迹零。因此 $\mu'\mu^p=1$，即 $\mu'=\mu$。

源取 $R=(U_R,V_R)=(\gamma x_s,c_y y_s)$。靶取 $T=(U_T,V_T)=(a_T x_t,-c_y y_t)$，其中 $\lambda=\mu\gamma^{1-p}\in\mu_3,\ a_T=\gamma\lambda^{-1}$。在相应 $E_0$ 上前、反向二图皆为 $-F$（$F$ 是原有理短模型 Frobenius）。前向由 $a_T\mu=\gamma^p,\ c_y\in\mathbf F_p$ 直接核；反向由 $\widehat F=-F$ 和上式。令 $z_O=-U/V,\ \sigma=a_T/(2c_y)$，则靶上 $z_O(T)=2\sigma x_t/y_t=\sigma v_t+O(v_t^4)$、$\omega_{0,T}=\sigma\omega_t$。R1734 特殊纤维的函数 $W$ 取 $v_t^{-q}$ 首系数一，在源一般点是该整截面的真实刚化；分母作为 $\mathcal O(qQ_s)$ 截面在模 $p$ 的零除子仅 $qQ_s$，本基中的函数故是一个非零常数。

旧 R1061.(55–57),(75–78) 与 R1095 已给实际相对 Miller 核 $K(T,R)$、$J(T,R)=(U_T^p-U_R)K(T,R)=J(R,T)$，后者的零为上述**同两张图**，极除子为两坐标原点各 $q$ 倍。具体 $U_T^p-U_R$ 的零图 $R=\pm FT$、两轴极 $2p,2$，正补上 $K$ 的负图与两轴极。一般 $R$ 时 $K$ 在 $T=O$ 的首项是 $z_O^{p-1}$。于是整个函数域上
$$
                   W(P_s,P_t)=\sigma^q J(T,R).                                 \tag{1}
$$
两边的曲面除子相同，比值为常数，再由完整 $T$ 首项锁住。R1095.(9–10) 给 $J=z_O^{-q}(1+\Psi(R) z_O+\cdots)$；由 $z_O=\sigma v_t(1+O(v_t^3))$ 得 $\overline{\mathfrak a}=\sigma\Psi(R)$。和 R1734.(14–15) 比较，$e_p/\delta=-\gamma^{p+1}/(4c_y^2)$。这里的 $\mathfrak a$ 为原整对应的次系数比，$e_p=\binom{2a}a/6$。旧 $J$ 的特征 $p$ 构造及逆配对均是 R1061、1095 的结论；(1) 指定的是它的原特征零 $p$ 商截面、两实际标记和准确比例。

## 2. 三个整方块和全部混合 Wronskian

源靶三阶作用 $(x_s,x_t)\mapsto(\zeta x_s,\zeta^{-1}x_t)$ 保 $\Gamma$：R1734 §1 已在实际整盘的全部核验证，再于特征零稠密性延拓。其在截面上的常乘子为一，可在 $(Q_s,Q_t)$ 的特征零纤维读取：此处没有惰性 $p$ 次自同源，截面非零，而所用 $\mathcal O(qQ_i)$ 刚化的纤维乘子因 $3\mid q$ 均为一。以整数环上本原截面 $\mathcal B$ 取特殊纤维恰为 $W$（可变整体 $1+pW$ 单位），于是
$$
 {\cal B}=\sum_{c=0}^2 (x_s x_t)^c B_c^{\rm int}(y_s,y_t),\quad
 \deg_{y_s},\deg_{y_t} B_c^{\rm int}\le a-c,\qquad
 W=\sum_{c=0}^2 (x_s x_t)^c B_c(y_s,y_t).                                    \tag{2}
$$
这是 $x^c y^j,\ 0\le c\le2,\ 2c+3j\le q$ 的完整整基，极阶恰取 $0,2,\ldots,q$ 一次。$B_c$ 是约化。旧 R1095.(4–5) 的 $J^\#$ 全秩：其像同时含 $V_0=L((p-1)O)$ 和 $UV_0$，两者张满 $H=L(qO)$。用 (1) 的标记、单位与这两个整基，可知三整方块的行列式全是单位，维数 $a+1,a,a-1$。其几何平移来源也可精确看出：$\mathcal A(P,S)=(P-\psi S,S-\phi P)$，在乘积主极化下 $\mathcal A^\dagger\mathcal A=qI$，$\ker\mathcal A=\{(P,\phi P):P\in F_s[q]\}$。它是可分次数 $q^2$ 的同源，$W$ 的零截面从 $\mathcal A^*([O]\times F_t+F_s\times[O])$ 而来；该核上两套 $q$ 挠的 Weil 配对因 $\deg\phi=p\equiv-1\bmod q$ 互逆。这是原有限 theta 群平移的不变线。全秩的证明以上述原代数逆给出，不需要另假一个选定 Heisenberg 基。

令一般源点的简单零为 $S=\phi P_s$；另一几何零有重数 $p$。在靶作对数微分，那一 $p$ 重零无留数，剩 $S,Q_t$ 两个简单极。由 R1734.(3) 的坐标在 $Q_t$ 有 $x_t\sim3/v_t^2,y_t\sim6/v_t^3$，在 $S$ 有 $D_tx=-y$；所以
$$
 D_t\log W=\overline{\mathfrak a}(P_s)
                  -\frac{y_t+y_s^p}{2(x_t-\mu x_s^p)},\qquad
 D_sD_t\log W=c_*=e_p/\mu'.                                                     \tag{3}
$$
右边分式在 $Q_t,S$ 给微分留数 $-1,+1$，且其 $Q_t$ 常项零。比较 R1734 的首两项便得等式。$D_s$ 杀掉 $S$ 坐标，余下用 R1734.(12)。令 $M_r=\det(D_s^iD_t^j W)_{0\le i,j<r}, M_0=1$。Desnanot–Jacobi 恒等给 $M_{r+1}M_{r-1}=M_r D_sD_t M_r-(D_sM_r)(D_tM_r)$；导数作用于各行（或各列）仅最后行（列）无重复。由 (3) 归纳
$$
 M_r=c_*^{r(r-1)/2}\left(\prod_{j=1}^{r-1}j!\right)W^r\quad(1\le r\le p),
 \qquad M_{p+1}=0.                                                             \tag{4}
$$
单变量的源或靶规范因子按第 $r$ 次幂同乘等号两侧，故可在任一截面非零处的正规局部帧读（用各自单变量的因子）。特别源 $R=\pm Q$、靶 $O$ 的截面非零，令靶乘 $v_t^q$ 后每个 $r\le p$ 的这个实际 mixed jet 行列式都是单位。$r=p+1$ 的消失来自系数 $p$，不否定 (2) 的完整整基系数矩阵。

## 3. 原 $e,K_4$ 的同一有限行与真实三挠字符

还是原相对 Cartier。R1061.(78–83) 对 $f\in V_0$ 给
$C_{T,\mathrm{rel}}(fW\omega_{0,T})=\sigma^q(U_Z-U_R)\Phi(f)(R)\omega_{0,Z}$。
这里 $Z=FT$ 是 Cartier 的靶变量，不是 R1734.(16) 的旧三分歧参数。取 $Z=O$ 的负二槽，就是 $\operatorname{Res}_{O_T} z_O(T)^p fW\omega_{0,T}$。没有在 $U_Z=U_R$ 的可约零处分子分母分别取值。对于 $(j,c)=(m,1),(m-1,2)$，设
$$
 \ell(P)=[Y^{p-1}](1+3Y^2)^m P(Y).
$$
取 $f=U_T^j$，留数中只有上列 $c$ 的三阶角色存活，$p+j+c-2=3m$。用 $z_O^p=(2\sigma)^p x_t^p/y_t^p,\ \omega_{0,T}=-\sigma dy_t/(2x_t^2),\ x_t^{3m}=4^{-m}(1+3y_t^2)^m$，及 $y_t$ 在 $O$ 的分歧度三，$\operatorname{Res}_{\infty}$ 取 $-Y^{-1}dY$ 系数，遂得
$$
  \Phi(U^j)(R)=3a_T^j x_s^c\,\ell(B_c(y_s,Y)),\qquad
  \ell(P)=-\sum_{Y\in\mathbf F_p}(1+3Y^2)^mP(Y).                              \tag{5}
$$
简化用 $\sigma^{-q}\sigma^{p+1}=1,\ 2^p/(2\cdot4^m)=1$。第二式因 $\deg P\le a$，总次数 $<2(p-1)$，包括 $Y=0$ 与常项。令 $Y_*=-v_0/c_y$（$R=-Q$）。R1061.(52–53),(74) 给 $\Phi(U^m)=U_R H_p(U_R^3)$，所以若 $L_1(y)=\ell B_1(y,Y)$，
$$
 L_1(Y_*)=-\frac{\gamma e}{6 a_T^m v_0},\qquad
 L_1'(Y_*)=\frac{\gamma^4Y_*}{192a_T^m v_0^4}\,(10v_0e+\delta^2K_4).           \tag{6}
$$
这是两个真指定槽：$U_R^3=\gamma^3(1+3y^2)/4$。例如二者都零意味着 $L_1$ 在 $Y_*, -Y_*$ 皆有二重零（$L_1$ 是 $y^2$ 的多项式）。完整方块可逆本身并不限制该导数。

给 (5) 的每个 $Y\in\mathbf F_p$ 取 $V=-c_yY$ 与唯一 $U\in\mathbf F_p$ 满足 $U^3=V^2-v_0^2$，故 $T=(U,V)$ 恰走遍 $E_0(\mathbf F_p)\setminus O$。$v_0^p=-v_0$，故 $U\ne0$。取靶 $x_t=U/a_T$，不用假定这个 Fermat 标记自身有理。写 $\chi$ 为二次特征，定义
$$
 \vartheta(T)=\frac{(V+v_0)^a}{U}=(V+v_0)^{(p^2-1)/3}\in\mu_3 .
$$
第一个比的三次方为 $(V^2-v_0^2)/U^3=1$，故等于自身的 $(p-1)$ 次幂，给第二式。它来自 $V+v_0$ 的真实除子 $3[-Q]-3[O]$；标准 $z_O$ 首项为 $-z_O^{-3}$，把它归为一的 $-1$ 对所列偶指数无贡献。因而这是 $\mathbf F_{p^2}$ 上三阶 Tate 配对在原有理群上的字符，含固定原三挠方向。也可由 Miller 互易验证其乘法性。该有限和只使用所列显式值，不要求选独立角色替代它。

在 $R=-Q$，R1061.10/.55 给 $K=g_Q=U/(V-v_0)^a$，所以 $J(T,-Q)=(V+v_0)^a$。同时正确的源导数是
$$
 D_R\log J=\Psi(T)+M(R,T),\qquad M(R,T)=(V_R-V)/(U_R-U)
 \quad(T\in E_0(\mathbf F_p)\setminus O).
$$
确从 R1061.65 的 $D_R\log K=\Psi(T)-h_{FT}(R)$ 再加 $D_R\log(U_T^p-U_R)$。在 $R=-Q$，$\Psi(-Q)=0$，R1061.9 与 $v_0^p=-v_0$ 给 $\Psi(T)+M(-Q,T)=\Psi(T+Q)$。定义 $M_i=(D_R^iM)(-Q,T)$、$L=\Psi(T+Q)$。对 $r=1,4$，$D_R^r$ 在这个固定源点只读 (2) 的 $c=1$ 项：$\mu_3$ 固定 $-Q$，导数阶为 $1\bmod3$。因此可在 (5) 用同一个 $D_R^r W(T,-Q)/x_t$ 逐点读取，无须取额外三个支或重新 Frobenius 化外系数。用 $\chi(1+3Y^2)=\chi(3)\chi(U)$ 和
$$
    3\sigma^q a_T^{m+1}
      =3\,432^{3k}/(2c_y)^2=432^m=\chi(3)
$$
消去全部标量，得到
$$
 \begin{split}
 e&=-\sum_{T\in E_0(\mathbf F_p)\setminus O}\chi(U)\vartheta(T)L,\\
 16v_0e+4\delta^2K_4
   &=-\sum_{T\in E_0(\mathbf F_p)\setminus O}
       \chi(U)\vartheta(T)\{L^4+6L^2M_1+4LM_2+3M_1^2+M_3\}.                   \tag{7}
 \end{split}
$$
这里 $D_R\Phi(U^m)(-Q)=e$、$D_R^4\Phi(U^m)(-Q)=16v_0e+4\delta^2K_4$ 对应 R1061 §19。$M_i$ 都是上述同一个显式 chord 的微分，在 $U\ne0$ 处正则。第一行所含的 $\Psi$ 没有由非平凡三阶特征的无权正交性删去。

## 4. 特征零反向 CM 类点的全部权与整高一层

在真正反向的 $Q_t$ 盘，取全部 $q$ 核的源值 $v_i,b_i$，三阶轨各取一代表，$x_i=v_i/(1-b_i),\ y_i=(1+b_i)/(1-b_i)$；$i$ 现走过 $a$ 个不同值 $y_i$。R1727 的 $v_i^3$ 走遍 $a$ 个不同根，且 $b_i\equiv1$ 的唯一三次根确定 $b_i$；源导子 $p$ 的这些有标记 CM 点均在 $x_i\ne0$。令 $\lambda_i^\vee$ 为原反向 $p$ 商在本处从靶 $Q_t$ 出发的物理微分乘子，$f(0)=1$，故 R1730.(1) 给 $\lambda_i^\vee=K^\vee g(v_i)$。始终采用反向原标记的 $K^\vee$；不从两个盘泛称同一个正负根。

$\mathfrak a/x_s$ 在乘三阶下不变，故是 $y_s$ 的有理函数。它在 $x_s=0$ 正则，因为此两真实 CM 点不是极而 $\mathfrak a$ 的角色为 $\zeta$；在 $Q_s$ 为零。唯一可能的有限极是 $y_i$。在 $y_s$ 靠近 $y_i$ 时有且仅有一靶支 $v_t$ 趋于 $Q_t$：在反向 $Q_t$ 的 $q$ 个简单根先核各源点互异，且下面的 $dy_s/dv_t$ 非零。未刚化的双变量截面去掉靶 $v_t^{-q}$ 后，此处可写为可逆局部函数乘 $v_t-v_t(P_s)$。取常项与一次项的比，$\mathfrak a$ 的主部是 $-1/v_t(P_s)$。将 R1730 的 $z=-d_sK^2g_s/(pd_tf_s)$ 及 $dv_C/dz=-b_C^2g_C^2$ 按原对偶换向，再用 $dy_s/dv_s=-2x_s^2/b_s^2$，得
$$
           \left.\frac{dy_s}{dv_t}\right|_{i}
               =-\frac{2d_t}{p d_s}x_i^2(\lambda_i^\vee)^2 .
$$
因此单极和式准确是
$$
   \boxed{\quad\frac{\mathfrak a}{x_s}
       =\frac{2d_t}{p d_s}\sum_{i=1}^{a}
              \frac{x_i(\lambda_i^\vee)^2}{y_s-y_i}.\quad}                    \tag{8}
$$
在三阶轨中 $x_i$ 乘 $\zeta$、$g_i^2$ 乘 $\zeta^2$，权与极 $y_i$ 均保持，故 (8) 每个 $y_i$ 只有一项；没有再乘三或除 $p-1$。所有留数在特征零非零，给出了**准确**极集。令 $\eta_i=1/y_i$；$v_p(\eta_i)=1/a$，各为同一反向整集合。$D(y)=\prod_i(1-\eta_i y)\in W[y]$，约化为一（非常系数均有正估值）。$D\mathfrak a/x_s=N(y)$，由无穷点消失 $\deg N\le a-1$；在 Gauss 一般点 $\mathfrak a$ 整，$x_s$ 为单位，所以全 $N$ 整。原 R1076.(6)、R1734.(16) 更给
$$
   \overline N(y)=\frac{\gamma}{2v_0\sigma_M}
                    \mathscr H\big((1-c_y y/v_0)/2\big),\quad
   x_s^3=Z(1-Z),\qquad \sigma_M=-\frac{\gamma\mu'}{2c_y e_p}.
$$
因 $\deg\mathscr H=a-1$，此处次数正好，首系数为单位。$\mathfrak a^3=Z(1-Z)(N/D)^3$ 在特征零亦成立，给 R1734 两个三挠读数的真实整提升。特征零的 $p^{-1}$ 不对单个留数预先约去。

同一整和的下一层可不经逐根插值求出。设 $t=(1-b)/(1+b)$，$X(t)=2t(3+t^2)/(1+t)^3$，$U(t)=(3+t^2)G(X(t))^2/(1+t)^2$。则 $x_i g(v_i)^2=U(\eta_i)$。令 $H(t;y)=tU(t)/(1-yt)$，
$$
  {\cal R}(t)=\bigl(t/X(t)\bigr)^a A(X(t))/B(X(t)),
  \quad A=F_{<a},\quad B=p(F-A)/X^a ,
$$
此处 $A,B$ 为 R1730 中未约化的物理 Gauss 级数。对 $|y|\le1$，在半径 $|t|=|p|^{1/(3a)}$ 有 $|X(t)|=|t|$，$B/B_0,G$ 为单位，$\mathcal R,H'$ 范数至多一（$H=t$ 乘整有界函数，求导的半径损失由 $t$ 补回）。$F(X(t))$ 恰在盘内有上述 $a$ 个单零，去掉单位和 $t^a/p$ 后其边缘对数是 $\log(1+p\mathcal R/t^a)$。对 $H$ 作幂和留数分部，以 $H(0)=0$，从 (8) 得
$$
 \frac{\mathfrak a}{x_s}\equiv
 \frac{2d_t(K^\vee)^2}{d_s}
 \left\{[t^{a-1}]H'(t;y){\cal R}(t)
       -\frac p2[t^{2a-1}]H'(t;y){\cal R}(t)^2\right\}\pmod {p^2}.            \tag{9}
$$
第 $j$ 项抽 $[t^{aj-1}]H'\mathcal R^j$，其总估值至少
$j-1-v_p(j)-(aj-1)/(3a)>1$ 对 $j\ge3$ 成立；无歧系数估值为整数，且各项趋于零。此处不声称未加权 $B$ 的所有系数整。式 (9) 的第二行进位属于同一个 $\mathfrak a$；不能从初始余式把它省去。

(7) 同时保留真实三挠字符、二次权与 $\Psi$、chord 的正则值。(8–9) 指定同一几何截面在全部导子 $p$ CM 点的权，不证明指定 (7) 至少一值非零。原 whole 首位仍须将 R1734.(9–10) 中各实际输入及 $G_\star$ 的源导数合并后于原 $I$ 内除 $p$。整满秩、(4) 的连续混合 jet 单位及 (9) 的真留数均不单独消去该条件。全文纸证。