# R1073（续）：相容曲率全迹与固定属二读者

本卷接[§§17–35](R1073-original-first-shell-traces-and-modular-unit-geometry.md)。前卷95284B，按自然证明段续同一编号；保持原固定曲线、点、角色、Tate源和完整精度，不保存可重算数据。主目标未完成。

## 36. 唯一曲率全迹的固定属二迭代微分读者

**已证明。** §35的完整$\mathcal N_p$可用一族预先固定的
属二迭代微分，在原点只读第$p-1$次系数。
这仍保原标记和真实Frobenius，并将普通、惰性写在同一个双覆盖上。

沿(AR1)–(AR2)，取$p$在固定$\mathscr M$中所选位的算术Frobenius
$\gamma$；惰性时允许所有实际$\gamma$，普通时本节仍取
$\mathscr M$完全分裂，故$\gamma=1$。
对每个预先固定的$\gamma\in\operatorname{Gal}(\mathscr M/\mathbf Q)$，
定义特征零微分
$$
 \eta_\gamma=-\sum_{T\in\mathcal T}
       \gamma\!\left(\bar\rho(T)X(T)^2\right)\kappa_T ,
 \qquad
 \kappa_T=\left(X(T)-\frac{y+y(T)}{x-x(T)}\right)\omega .
                                                               \tag{AS1}
$$
记$z=\int_O^P\omega$为物理不变对数，
$\tau(z)=x(P_E(z))^{-1/2}\sim z$，并取固定零初值形式积分
$$
 I_1(z)=\int_0^z\tau(w)\,dw,\qquad
 I_3(z)=\int_0^z\tau(w)^3\,dw .
$$
写$\eta_\gamma=f_\gamma(z)\,dz$。则准确有
$$
 \boxed{\quad
 \mathcal N_p=
 \begin{cases}
 c_p\,[z^{p-1}]\,I_1(z)f_\gamma(z)\pmod p,
                         &p=6n-1,\\[2mm]
 a_p(E_1)\,[z^{p-1}]\,I_3(z)f_1(z)\pmod p,
                         &p=6n+1,\ p\text{在}\mathscr M\text{完全分裂}.
 \end{cases}
 \quad}                                                       \tag{AS2}
$$
两行都对原完整数成立；所有被读系数在对应$p$位整。
由于$\gamma$来自一个固定有限群，
右边是预先固定的有限族，而不是在$p$之后任意更换输入。

### 36.1 完整微分的留数与Cartier来源

$\kappa_T$在$T$的留数为$-1$、在$O$的留数为$1$，
所以$\eta_\gamma$在$T$的留数为
$w_{\gamma,T}=\gamma(\bar\rho(T)X(T)^2)$。
其六单位权为$u^3$：
$\bar\rho(uT)X(uT)^2=u^{-3}\bar\rho(T)X(T)^2$，
而$u^3=\pm1$在任何$\gamma$下不变。
因此$\sum_T w_{\gamma,T}=0$，
且原$O$展开的常数、一次项也分别由非平凡单位权消去。
故$\eta_\gamma$在$O$正则，$f_\gamma$至少二阶。

在所选$p$位，真实Frobenius给
$$
 \overline{w_{\gamma,T}}
          =\bar\rho(T)^pX(T)^{2p}.
$$
这正是(AR2)的同点权。没有把$T$换成$\gamma T$后忘记搬运其它因子。

每个$\kappa_T$来自原素于$p$阶挠除子的真实对数微分：
若$T$阶为$m$，则它是相应除子函数的
$\pm m^{-1}d\log$，符号由上述留数决定。
因此绝对Cartier逐条固定$\kappa_T$，并且
$$
             C\eta_\gamma
                    =-\sum_T\bar\rho(T)X(T)^2\kappa_T .        \tag{AS3}
$$
这个完整右边正是原带$X^2$的微分列；
(AS3)不引入新质量，也不将任何一个标记单独置零。
外部系数的$p$次根与原点上的Cartier必须同时保留。

### 36.2 两个真正属二积分

在固定曲线
$$
                        C_1:\ y^2=\lambda^6+1,\qquad x=\lambda^2
$$
上，第二投影仍为$Q=(\lambda^{-2},y/\lambda^3)$。
原支取$\lambda\sim z^{-1}$、$y\sim-z^{-3}$，
所以$Q(O)=(0,-1)$。
两投影的不变微分准确满足
$$
 Q^*\omega_Q=-\lambda^{-1}\omega,\qquad
 Q^*(x_Q\omega_Q)=-\lambda^{-3}\omega .
$$
于是$I_1$、$I_3$分别是从这个真实$\delta$点起算的
负一型、负二型椭圆积分。它们是同一固定双覆盖的实际微分，
不是只为匹配系数而插入的半权形式函数。

令
$$
                 j_p=-yS_{n-1}(x^3)=\lambda^pG_p(Q).
$$
§35已经证明它是底$E_1$上的有理函数。
由真实第二投影逐项求导，
$$
 D j_p=
 \begin{cases}
      -c_p\lambda^p\tau,&p=6n-1,\\
      -a_p(E_1)\lambda^p\tau^3,&p=6n+1 .
 \end{cases}                                                  \tag{AS4}
$$
这里$D(\lambda^p)=0$在特征$p$中准确成立。
$j_p$只在$O$有极，惰性极阶至多$p-2$，
普通极阶至多$p-4$；完整较低主部仍保在$S_{n-1}$中。

### 36.3 足够且无损的整坐标精度

惰性时可用原严格坐标$s$，§85给$\omega=ds$，
物理对数$\ell(s)=s+O(s^{p^2})$。
全部将要使用的次数小于$p$，所以可直接换回同一个物理$z$。

普通时不能声称全盘$\omega=dz$可在模$p$中整化。
只取真实有理局参$u=-x/y$上$z(u)$的次数至$p-1$整截断
$\widetilde z$，便有
$$
       \widetilde z=u+O(u^2),\qquad
              d\widetilde z/\omega=1+O(u^{p-1}).
$$
次数小于$p$的所有积分分母为$p$单位；
形式逆、$\tau$及本节所需$I_3$截断因此都整。
在两种素型中，
$$
                  \lambda^p=\widetilde z^{-p}
                              (1+O(\widetilde z^{6p})),
$$
其中惰性可直接取$\widetilde z=s$。
普通坐标误差乘$j_p$导数（极阶至多$p-3$）后已经正则，
所以不会影响任何负主部。

由(AS4)可见，$j_p$与
$$
          -b_p\,\widetilde z^{-p}I_\nu(\widetilde z),
       \qquad
       (\nu,b_p)=(1,c_p)\ \text{或}\ (3,a_p(E_1))
$$
具有相同的负主部：
两者差的导数正则，差的极阶严格小于$p$，
而特征$p$中导数为零的负主部只能来自$p$的倍数阶。
因此这里没有残留负主部。
这只须$I_\nu$至$p-1$次；
不对含$p$分母的更深形式对数作非法约化。

### 36.4 真实全局留数等于一个系数

由(AR2)及$f_\gamma$的实际留数，
$$
 \mathcal N_p
     =\sum_Tw_{\gamma,T}j_p(T)
     =-\operatorname{Res}_O(j_p\eta_\gamma).
$$
$j_p$没有其它极，原标记全部在完整和中。
代入已付的负主部得到
$$
 \mathcal N_p
      =b_p\,[\widetilde z^{p-1}]
                I_\nu(\widetilde z)f_\gamma(\widetilde z).
$$
$I_1f_\gamma$至少四阶，$I_3f_\gamma$至少六阶，
所以普通处$\omega/d\widetilde z$的$O(u^{p-1})$误差
不会贡献这一系数。
同理，将整截断换回物理$z$不改变次数$p-1$的值。
这严格证明(AS2)。

由§35，(AS2)所给固定有限族的实际对应系数，
在$S$中具有正上对数密度的非零素数。
尚须证明通常全Sha坏时这些**完整迭代微分系数**为零。
(AS3)把来源锁定在原$X^2$微分列，
但普通的整个AS轨道、惰性的全部Tate权及实际积分因子
仍必须通过真实Kummer操作传递；
仅因它是一个低阶系数，不能把它当作已被旧五槽杀掉。

### 36.5 真三次商上的固定有理函数与两超几何系数

**已证明。** (AS2)还可以在一个固定的有理参数中，
化为同一完整标记有理函数乘两个预定的超几何级数。
这保留每个实际Frobenius权，不用只剩形式外观的替代质量。

沿(AS1)记
$$
 w_T=\gamma(\bar\rho(T)X(T)^2),\qquad v_T=y(T),
 \qquad
 H_\gamma(U)=\sum_{[T]\in\mathcal T/\mu_6}
                   \frac{w_Tv_T}{1-v_T^2U}.                 \tag{AS5}
$$
每个实际六单位轨只取一个代表。
三次旋转不改$w_T,v_T$，取负号同时将二者取负，
故$H_\gamma$与代表无关。原完整支撑的primitive标记都有非零$17$分量，
因此避开$x=0$、$O$等三次商分歧点，也不是二挠点。

先在特征零严格证明整个微分的等式
$$
 \boxed{\quad
 \eta_\gamma
   =\sum_{[T]\in\mathcal T/\mu_6}
         w_T\,d\log\frac{v-v_T}{v+v_T}
   =\frac13\sum_{T\in\mathcal T}w_T\,\frac{dv}{v-v_T},
       \qquad v=y(P).
 \quad}                                                       \tag{AS6}
$$
标准规范提升满足$X(uT)=u^{-1}X(T)$，
弦斜率同乘$u^{-1}$，不变微分乘$u$，所以
$[u]^*\kappa_{uT}=\kappa_T$。
又$w_{uT}=u^{-3}w_T$；这里$u^3=\pm1$，即使$\gamma$
不固定$u$也没有额外系数。
故$\eta_\gamma$在三次单位子群下不变。
真正的商$E_1/\mu_3=\mathbf P^1_v$由$v=y(P)$给出。
(AS6)右边在三点轨$\mu_3T$各有留数$w_T$，
在$-\mu_3T$各有留数$-w_T$，原点的两个对数极相消，
没有其它极。与(AS1)相减后的差为全纯且$\mu_3$不变，
而$H^0(E_1,\Omega)^{\mu_3}=H^0(\mathbf P^1,\Omega)=0$。
因此没有遗漏的全纯项。(AS6)的全点式中$1/3$
正好抵消一个三点轨的重复，不是任意规范常数。

在§36.2的原$\infty_-$支取唯一参数
$$
 r=(-v)^{-1/3}\sim z,\qquad U=r^6 .
$$
由$v=-r^{-3}$、$\lambda=r^{-1}(1-r^6)^{1/6}$及
$6\lambda^5d\lambda=2v\,dv$，得到
$$
 \omega=\frac{dv}{3\lambda^4}=(1-r^6)^{-2/3}dr,\qquad
 \eta_\gamma=6r^2H_\gamma(r^6)\,dr,                            \tag{AS7}
$$
$$
 dI_\nu=r^\nu(1-r^6)^{-(4+\nu)/6}dr,\qquad I_\nu(0)=0.
$$
特别是(AS7)的正号来自
$(v-v_T)/(v+v_T)=(1+v_Tr^3)/(1-v_Tr^3)$，
不能在交换两无穷支后仍保旧符号。

定义完全固定的两个级数
$$
 G_\nu(U)=\sum_{k\ge0}
       \frac{6((4+\nu)/6)_k}{k!\,(6k+\nu+1)}\,U^k,
                  \qquad \nu=1,3 .                         \tag{AS8}
$$
这里$(a)_k=a(a+1)\cdots(a+k-1)$，$(a)_0=1$。
它们是
$$
 (6U\,d/dU+\nu+1)G_\nu=6(1-U)^{-(4+\nu)/6}
$$
的预定零积分常数支，故输入既不随$p$改换，
也没有事后选择的自由常数。
直接积分(AS7)给
$$
             I_\nu\eta_\gamma
            =r^{\nu+3}H_\gamma(r^6)G_\nu(r^6)\,dr .
$$
于是原完整曲率数准确为
$$
 \boxed{\quad
 \frac{\mathcal N_p}{b_p}
       =[U^{n-1}]\,H_\gamma(U)G_\nu(U)\pmod p,
 \quad
 (\nu,b_p)=
 \begin{cases}
 (1,c_p),&p=6n-1,\\
 (3,a_p(E_1)),&p=6n+1,\ p\text{在}\mathscr M\text{完全分裂}.
 \end{cases}
 \quad}                                                       \tag{AS9}
$$
普通行仍为$\gamma=1$。
惰性时$p-1=4+6(n-1)$，普通时$p-1=6+6(n-1)$；
两行因而真的是同一个$n-1$窗口。

为核准这里的约化，入式的$k\le n-1$满足
$6k+\nu+1<p$且$k!$为$p$单位。
固定标记分母只排除有限多个素数，因此所有被使用的系数都整。
坐标变换亦不能诉诸普通位的全盘形式对数整性：
§36.3给出的$\widetilde z$只是足够阶数的整截断，
$r$由真实有理局参的单位三次根给出，$p>3$时Hensel整，
且$\widetilde z(r)=r+O(r^2)$整。
在特征$p$中
$$
       \widetilde z(r)^{-p}=r^{-p}(1+O(r^p)).
$$
原(AS2)是$b_p\operatorname{Res}
(\widetilde z^{-p}I_\nu\eta_\gamma)$；
$I_\nu\eta_\gamma$正则，所以新增项不贡献留数。
只使用$I_\nu$至$p-1$次的整截断，未约化更深处的$p$分母。
这就完整证明(AS9)。

三次deck作用$\sigma:(\lambda,v)\mapsto(\omega\lambda,v)$
在第一投影上为$[\omega^2]$，
在$I_1\eta_\gamma,I_3\eta_\gamma$上分别为$\omega,\omega^2$；
这与所读$r^{p-1}dr$的$\omega^{2p}$角色相符。
因此从其它不变混合类直接作比较时，仍须付真实切向及
Frobenius角色，不能仅据两表达来自同一属二曲线就作识别。

§35保证(AS9)的实际对应系数在既定素数集合中
有正上对数密度的非零值。
尚未证明原通常全Sha坏条件迫(AS9)这个完整系数为零；
(AS5)–(AS9)只把待比较对象精确固定。

## 37. 真Poincaré平凡化与完整标记的跨投影Frobenius微分

**已证明。** 固定属二双覆盖的两个真正投影给出显式
Poincaré平方平凡化，以及一条全曲线正则的$p$次微分。
它在两种素型中都准确重现§35的完整$\mathcal N_p$。
这里不把非挠点的复规范提升非法约化，也不把
全局形式非零误当原完整标记泛函非零。

### 37.1 平方线的真实除子与有理修正

在$C=C_1:v^2=\lambda^6+1$上固定
$$
 P=\pi_1=(\lambda^2,v),\qquad
 Q=\pi_2=(\lambda^{-2},v/\lambda^3),\qquad
 \omega_1=\lambda\,d\lambda/v,\quad \omega_2=-d\lambda/v .
$$
所有关系先在特征零成立，再排除有限整坏素数。
令$\mathcal P$为$E_1\times E_1$上的标准Poincaré线
$$
 m^*\mathcal O(O)\otimes
       \mathrm{pr}_1^*\mathcal O(-O)\otimes
       \mathrm{pr}_2^*\mathcal O(-O).
$$
记两无穷点为$b_\pm$，
$S_\pm=(0,\pm1)$、$W_\pm=(\pm i,0)$、
$A_\pm=(-1,\pm\sqrt2)$。
真和映射$\phi_+=P+Q$的$O$纤维恰为
$W_++W_-+A_++A_-$：
$x(P)=x(Q)$迫$\lambda^4=1$，
再由$P=-Q$选出上述点。
拉回微分为$(\lambda-1)d\lambda/v$，
在这四点均不为零，所以重数均为一。
两个原投影的$O$纤维分别为$b_++b_-$和$S_++S_-$。
直接计算函数除子得
$$
 F_+=(\lambda^2+1)\left(\frac{\lambda+1}{\lambda}\right)^2,
 \quad
 \operatorname{div}F_+
    =2\bigl(\phi_+^*[O]-\pi_1^*[O]-\pi_2^*[O]\bigr).
                                                               \tag{AT1}
$$
因此$d=(\pi_1,\pi_2)$给出的$d^*\mathcal P^{\otimes2}$
有这个实际有理平凡化。
差映射同样给
$$
 F_-=(\lambda^2+1)\left(\frac{\lambda-1}{\lambda}\right)^2,
 \qquad F_+F_-=(x(P)-x(Q))^2 .                                \tag{AT2}
$$
这里$\phi_\pm$的额外点均已实际计入，
没有把$(\mp1,\pm\sqrt2)$假设成挠点。

设
$$
 R_+=\frac{y(P)-y(Q)}{x(P)-x(Q)}
    =\frac{v(\lambda^2+\lambda+1)}
                 {\lambda(\lambda+1)(\lambda^2+1)},\qquad
 R_-=\frac{y(P)+y(Q)}{x(P)-x(Q)} .
$$
逐项求导给
$$
 d\log F_+=2R_+(\omega_1+\omega_2)
   =\frac{2(\lambda^3-1)\,d\lambda}
                {\lambda(\lambda+1)(\lambda^2+1)},\qquad
 d\log F_-=2R_-(\omega_1-\omega_2).                           \tag{AT3}
$$
这消掉的是实际有理弦斜率项。
例如在复局部均匀化中仍有准确式
$$
 d\log\frac{\sigma(z_1+z_2)}
                 {\sigma(z_1)\sigma(z_2)}
 =R_+(\omega_1+\omega_2)
       +\zeta(z_1)\omega_2+\zeta(z_2)\omega_1.                 \tag{AT4}
$$
所以不能仅据(AT1)便宣布整个混合连接水平平凡；
后两个交叉项必须保留。

### 37.2 两素型统一的真实加法律

置$G=G_p=D^{p-2}x$。沿§35，在惰性位
$DG=c_p$；在普通位$DG=A x$，
其中$A=a_p(E_1)\bmod p$。为统一记号，惰性置$A=0$。
真正群加法律为
$$
       G(P+Q)-G(P)-G(Q)=R(P,Q)^p-A R(P,Q),
 \qquad R(P,Q)=\frac{y(P)-y(Q)}{x(P)-x(Q)} .                  \tag{AT5}
$$
证明不需要选择非挠点的规范提升。
原$\zeta$加法律求导给
$$
 dR=-x(P+Q)(\omega_P+\omega_Q)
                   +x(P)\omega_P+x(Q)\omega_Q .
$$
据此(AT5)两边之差的导数为零；
惰性情形则用不变微分的可加性。
固定一般$Q$，其在$P=O,-Q$的可能极阶至多$p$。
$G$的最高Laurent项为$s^{-p}$，
与$R^p$相应最高主部恰好抵消；
余下极阶严格小于$p$而导数为零，故没有极。
差因此在$P$上常数，对称性又使其在$Q$上常数，
同时取负$(P,Q)\mapsto(-P,-Q)$的奇性迫此常数为零。
这是整个函数域上的恒等式。

在原万有向量扩张的群律
$(P,Y)+(Q,Z)=(P+Q,Y+Z+R(P,Q))$中，
$$
                  \chi_p(P,Y)=Y^p-A Y-G(P)                 \tag{AT6}
$$
由(AT5)为加性群同态，原点的标准图消掉全部极，
故是到$\mathbb G_a$的全正则同态。
任一素于$p$阶点的唯一同阶提升因此落在其核内。
特别对原固定驯点的规范提升，
$$
                       G(T)=X(T)^p-A X(T).                  \tag{AT7}
$$
亦可只用真$[103]$恒等式核准：
$[103]T=T$、$K_{103}(T)=(1-103)X(T)$，
将(AT5)重复相加并除以$p$单位$1-103$，就得(AT7)。

普通完全分裂位的$X(T)$都在$\mathbb F_p$，
故$G(T)=(1-A)X(T)$。
且$1-A\ne0$：若$A=1$，
Hasse界在$p>211$迫整数$a_p=1$，
而$\#E_1(\mathbb F_p)=p$与其真有理六挠子群矛盾。
惰性时(AT7)则为$G(T)=X(T)^p$。
对非挠的特征零$Q_T$从未写下一个可直接约化的$X(Q_T)$。

### 37.3 全曲线正则的混合$p$次微分

在特征$p$的$C$上定义
$$
 \boxed{\quad
 \mathcal B_p
       =2\bigl(G(P)\omega_2^{\otimes p}
                    +G(Q)\omega_1^{\otimes p}\bigr)
                  \in H^0(C,\Omega_C^{\otimes p}).
 \quad}                                                       \tag{AT8}
$$
确为全曲线正则：
$G(P)$只在$b_\pm$有至多$p$阶极，
而$\omega_2$在那里各有一阶零；
$G(Q)$只在$S_\pm$有至多$p$阶极，
而$\omega_1$在那里各有一阶零。
没有遗漏其它支撑。

将(AT3)、(AT5)直接代入，得到完整极化式
$$
\begin{aligned}
 \mathcal B_p/2={}&G(P+Q)(\omega_1+\omega_2)^{\otimes p}
             -G(P)\omega_1^{\otimes p}-G(Q)\omega_2^{\otimes p}\\
 &-\left(\tfrac12d\log F_+\right)^{\otimes p}
   +\tfrac A2(d\log F_+)(\omega_1+\omega_2)^{\otimes(p-1)} .
\end{aligned}                                                  \tag{AT9}
$$
最后一项是普通位的实际补偿，不能省掉。
此处张量积在曲线的秩一余切线中进行，
所以特征$p$的二项公式准确适用。

还有不含任何任意primitive的内禀刻画。
$\Omega_C^{\otimes p}=F_C^*\Omega_{C^{(p)}}$
带规范Cartier连接$\nabla$，$\omega_i^{\otimes p}$水平。
令$\kappa(P)=c_p$（惰性）或$A x(P)$（普通）。
则
$$
 \nabla\mathcal B_p
  =2\bigl(\kappa(P)\omega_1\otimes\omega_2^{\otimes p}
          +\kappa(Q)\omega_2\otimes\omega_1^{\otimes p}\bigr).
                                                               \tag{AT10}
$$
右边也是全正则，普通$x$的二阶极
被另一投影微分的$p$重零抵消。
超椭圆对合$j:(\lambda,v)\mapsto(\lambda,-v)$
在$\mathcal B_p$上为偶。
(AT10)的全纯$j$偶解唯一：
两解之差在Cartier核
$F_C^*H^0(C^{(p)},\Omega)$内，
它由$\omega_1^{\otimes p},\omega_2^{\otimes p}$张成，
$j$在二者上均为负号。

在$v/\lambda^3\to e=\pm1$的真无穷支，
$Q\to(0,e)$，由三次单位权$G(Q)=0$；
$\pi_1$的物理局参$s\sim-e/\lambda$，
所以
$$
       \left.\frac{\mathcal B_p}{2\omega_1^{\otimes p}}
                                           \right|_{\infty_e}=e.
                                                               \tag{AT11}
$$
这证明全局混合形式在每个好$p$非零，
但它本身还不是原完整标记泛函的非零。

### 37.4 完整原权准确读取这个跨投影余项

因为$\omega_1=-\lambda\omega_2$且$p$奇，
在两个投影均有定义的开集上准确有
$$
 \frac{\mathcal B_p}{2\omega_2^{\otimes p}}
                =G(P)-\lambda^pG(Q)=G(P)-j_p(P).             \tag{AT12}
$$
对原$T$的任一$\pi_1$提升$A_T$都给同一值：
换$\lambda$号同时将$Q$和$G(Q)$取负。
写(AR2)的完整同点权
$w_T=\bar\rho(T)^pX(T)^{2p}$。
在每个真实六单位轨，
$w_{uT}G(uT)=u^{-4p}w_TG(T)$，
其单位角色非平凡，所以$\sum_Tw_TG(T)=0$。
由(AR2)、(AT12)，得到两种素型共同的精确原式
$$
 \boxed{\quad
 \mathcal N_p
   =-\sum_{T\in\mathcal T}w_T
         \frac{\mathcal B_p}{2\omega_2^{\otimes p}}(A_T).
 \quad}                                                       \tag{AT13}
$$
它包括所有实际$\gamma$、所有标记及其原权。
若置$\chi_p=1$（惰性）或$1-A$（普通完全分裂），
(AT7)又给
$$
 \mathcal N_p=-\chi_p^{-2}\sum_T\bar\rho(T)^pG(T)^2
         \frac{\mathcal B_p}{2\omega_2^{\otimes p}}(A_T).
                                                               \tag{AT14}
$$
因此原门已写成真实跨两个椭圆投影的全正则微分的
完整标记评价，而不是非挠点的非法解析提升。

(AT1)的平方平凡化、(AT9)的全极化以及(AT11)的全局非零
均不自动迫使(AT13)的加权和非零，
也不自动从通常全Sha坏条件推出该和为零。
下一步仍须由原(BU1)–(BU2)全部Kummer源，
付出到(AT13)的真实映射；不得略去(AT4)交叉项
或(AT9)普通补偿。

## 38. 真紧曲线上的深四联络、完整曲率二差与实际CM位移

**已证明。** 本节沿用(AT1)的同一固定属二曲线
$C:v^2=\lambda^6+1$及两个真实椭圆投影$P,Q$，
把(AR2)的整个数写成一个固定秩五平坦代数联络的
指定中央$p$曲率的对称二阶差分。
联络确实下降到紧曲线$C$；不是只在一个非紧仿射图上构造矩阵。
实际原CM作用也给出差分步长及惰性角角色。
这些事实不省去(BU1)–(BU2)到该联络读数的整Kummer比较。

### 38.1 正则联络及真正的下降

令$C^\natural=C\times_{\pi_1,E_1}E_1^\natural$，
这是$C$上的真$\mathbb G_a$挠子。
用原仿射向量坐标$Y$写
$$
 \alpha=dY+x(P)\omega_1,\qquad \beta=\omega_2,\qquad
 L_0=1,\quad L_1=Y,\quad
 L_2=\frac{Y^2-x(P)}2,\quad
 L_3=\frac{Y^3-3x(P)Y-2y(P)}6.
$$
特别，本库的$F_2=2L_2$、$F_3=6L_3$，并未更换除幂归一化。
取固定五维矩阵
$$
 A=E_{12}+E_{23}+E_{34},\qquad
 B_i=E_{4-i,5}\quad(0\le i\le3).
$$
它们满足$[A,B_i]=B_{i+1}$（$i<3$）、
$[A,B_3]=[B_i,B_j]=0$，而所有$B_iB_j=0$。
定义
$$
 \boxed{\quad
   \Omega=A\alpha+\sum_{i=0}^3 B_iL_i\beta,\qquad
   \nabla=d-\Omega .
 \quad}                                                        \tag{AU1}
$$

这些一次形式在整个$C^\natural$正则。
确实，在任一真实无穷支用第一投影的不变参数$z$及
正则竖坐标$h$，有
$Y=z^{-1}+h$（把正则基函数吸收入$h$）、
$x=z^{-2}+O(z^4)$、$y=-z^{-3}+O(z^3)$。
$dY+x\omega_1$的二重极相消；
$L_2$的二重极及$L_3$的三重极、$hz^{-2}$项逐项相消，
所以$L_2,L_3$至多有简单极。
$\beta/\omega_1=-1/\lambda$在两无穷支均有一阶零。
其它点没有极，故(AU1)全正则。
有限系数及上述恒等式给出固定有限坏素以外的整模型。

又$\partial_YL_i=L_{i-1}$，纯底的一次形式与$\beta$楔积为零，
因此
$$
 d\alpha=d\beta=0,\qquad
 d(L_i\beta)=\alpha\wedge L_{i-1}\beta,\qquad
 d\Omega=\Omega\wedge\Omega .
$$
故$\nabla$平坦。

这里还须付出对紧底的下降。
在完整变量$t$的竖平移下，
$$
 L_i(Y+t)=\sum_{j=0}^i\frac{t^j}{j!}L_{i-j}(Y),\qquad
 \Omega(Y+t)=\operatorname{Ad}(e^{tA})\Omega(Y)+A\,dt .
$$
而$A\,dt=d(e^{tA})e^{-tA}$。
因为$A^4=0$，截断指数在$\mathbb Z[1/6]$上定义且
$e^{(t+u)A}=e^{tA}e^{uA}$。
用此真实$\mathbb G_a$表示作关联秩五向量丛，
局部取任意挠子截面，上式正是连接的换框公式。
因此(AU1)严格下降为紧曲线$C$上固定的向量丛和平坦代数联络。
竖方向算子为$\partial_Y-A$，其水平截面为$e^{YA}v$；
相对连接项也已保留。

### 38.2 两种素型的实际$p$曲率

取一个足够好的$p>211$。所有函数在完整特纤函数域中计算；
在需要时作完美常数域扩张，不改变恒等式。
令
$$
 D=\omega_1^{-1}d,\quad b=\beta(D)=-\lambda^{-1},\quad
 G=D^{p-2}x,\quad
 a=a_p(E_1)\bmod p.
$$
惰性时$a=0$、$DG=c_p$；普通时$DG=ax$。
写$c=c_p$（惰性）或$c=0$（普通）。
沿原规范水平提升$\delta=D-x\partial_Y$，
$$
 D^{[p]}=aD,\qquad
 \delta^{[p]}=a\delta-c\partial_Y .
$$
后式在底域及$Y$上分别核验即可：
$\delta^pY=-D^{p-1}x=-ax-c$。
$\Omega(\delta)=\sum_i B_i bL_i$的各矩阵两两乘积为零，
所以Leibniz公式在特征$p$给
$(\delta-M)^p=\delta^p-\delta^{p-1}M$。
原联络的准确曲率是
$$
 \boxed{\quad
 \Psi(\delta)=-cA+\sum_{i=0}^3B_i\Psi_i,\qquad
 \Psi_i=(a-\delta^{p-1})(bL_i).
 \quad}                                                        \tag{AU2}
$$
惰性$-cA$项不能删；普通$\Psi_0$也不能删。

Cartier导子公式给
$\Psi_0=ab^p$。
又$[\delta,\partial_Y]=0$，故
$\partial_Y\Psi_i=\Psi_{i-1}$。
直接展开第一列，
$$
 \Psi_1=ab^pY+S,\qquad
 S=-\sum_{j=0}^{p-2}(-1)^j
         (D^{p-2-j}b)(D^jx).
$$
求导逐项相消，得到
$$
 DS=-xD^{p-1}b+bDG
   =\begin{cases}
       c_pb,&p\text{惰性},\\
       ab^px,&p\text{普通}.
     \end{cases}
$$
右边分别等于$D G(Q)$及$D(b^pG(P))$。
不能把被$D$杀的差随意称作常数；以下用完整极除去$p$次方歧义。

在两无穷支，$D$正则、$b$有一阶零，
$D^jx$的极阶至多$j+2$，故$S$极阶至多$p-1$。
在$S_\pm=(0,\pm1)$，
$D=(v/\lambda)\partial_\lambda$至多增加两阶，
$b$有简单极，而每个$D^jx$从第一椭圆拉回且在那里正则，
所以$S$极阶至多$2p-3$。
其它点没有极。
$G(Q)$在无穷支正则、在$S_\pm$至多有$p$阶极；
$b^pG(P)$也满足这两个界。
因此相应差的$p$次根没有无穷极，
只可能在$S_+,S_-$各有简单极。
但
$L(S_++S_-)=\langle1,\lambda^{-1}\rangle$，
这是原属二曲线的次数二超椭圆线性系，
被$j:(\lambda,v)\mapsto(\lambda,-v)$逐项固定。
上述差及其$p$次根却在$j$下为负：
$S$的总导数次数$p-2$为奇，$G$也是奇函数。
故差严格为零，得到
$$
 \boxed{\quad
 \Psi_1^{(P)}(Y)=
 \begin{cases}
    G(Q),&p\text{惰性},\\
    ab^pY+b^pG(P),&p\text{普通}.
 \end{cases}
 \quad}                                                        \tag{AU3}
$$

交换两真实投影及$\omega_1,\omega_2$，
在第二投影的真挠子上取$Y'$，同一固定构造给
$b'=-\lambda$及
$\Psi_1^{(Q)}(Y')=G(P)$（惰性）、
$\Psi_1^{(Q)}(Y')=a(b')^pY'+(b')^pG(Q)$（普通）。
这没有使用任何非挠特征零$Q_T$的非法“规范$\zeta$约化”。

### 38.3 完整原权恰为中央二差

置$\Delta_e^2F(0)=F(e)+F(-e)-2F(0)$。
$\Psi_3$的竖次数至多三，而
$\partial_Y^2\Psi_3=\Psi_1$，所以$p>3$时准确有
$$
          \Delta_e^2\Psi_3(0)=e^2\Psi_1(0).
$$
普通位的非零三次项$ab^pY^3/6$被这两个对称端准确抵消，
而不是预先忽略。

对全部原标记$T$，任选第一盖的提升$A_T=(\lambda_T,y_T)$。
由(AT7)、(AR2)及$j_p=\lambda^pG(Q)$，
$$
 \boxed{\begin{aligned}
 \mathcal N_p
   &=\sum_T\rho(T)\lambda_T^p
                \Delta_{G(T)}^2\Psi_3^{(P)}(A_T;0),
                       &&p\text{惰性};\\
 \mathcal N_p
   &=-\sum_T\bar\rho(T)
                \Delta_{X(T)^p}^2\Psi_3^{(Q)}(A_T;0),
                       &&p\text{在固定}M\text{完全分裂}.
 \end{aligned}}                                                \tag{AU4}
$$
第一式用$G(T)=X(T)^p$及$\bar\rho(T)^p=\rho(T)$；
第二式用$(b')^pG(Q)=-j_p$及原完整权在$\mathbb F_p$中。
这两式逐一等于(AR2)，没有用“若干因子各自非零”替代全和。
改变$\lambda_T$符号不会改变每个完整读数。
第二式的$Y'=0$只是$Q_T$纤维中的指定仿射框，
没有给非挠$Q_T$安排一个未证明可约化的规范提升。

### 38.4 同一原CM作用给出的步长与角投影

对实际CM整数$d\equiv1\pmod{\mathfrak f}$，
通用向量核上的作用为$\bar d$，准确地
$$
 [d]^\natural(P,Y)
       =([d]P,\bar dY+K_d(P)),\qquad
 K_d(T)=(1-\bar d)X(T).
$$
第二式因为原素于$p$的规范挠提升$(T,X(T))$在$[d]$下固定。
核上的共轭角色也可由
$\zeta(dz)-\bar d\,\zeta(z)$的周期性直接核定；
不能把它换成$d$。

取整数$d=1+102p$，因$\mathfrak f=34\delta$整除$102$，
对$r\ge0$有实际整值
$$
 \frac{Y([d]^r(T,0))}{-102p}
       =\frac{1-d^r}{-102p}X(T)
       \equiv rX(T)\pmod p .
$$
再作实际Frobenius便给$rX(T)^p$，包括(AU4)的步长。
惰性时对每个$a_0\in\mathbb F_{p^2}^{\times}$，
用CRT取$d_{a_0}\equiv1\pmod{\mathfrak f}$、
$d_{a_0}\equiv a_0\pmod p$。
因$\bar d_{a_0}\equiv a_0^p$，同一零框轨道满足
$$
 Y([d_{a_0}]^\natural(T,0))^p=(1-a_0)X(T)^p
$$
以及完整角投影
$$
 \boxed{\quad
 \frac1{p^2-1}\sum_{a_0\in\mathbb F_{p^2}^{\times}}
        a_0^{-1}Y([d_{a_0}]^\natural(T,0))^{2p}
       =-2X(T)^{2p}.
 \quad}                                                        \tag{AU5}
$$
最后等式只用全部非零有限域元素的两个非平凡幂和为零，
并保留原角角色；单次幂相应读出$-X(T)^p$。

**剩余的准确边界。**
(AU4)已是固定紧曲线联络的整个原加权曲率读数，
(AU5)也已付出同一原CM动作的数值和相位。
但原$M(P)$不依赖竖坐标$Y$，
规范驯挠提升又在这些$[d]$下精确不动；
而非单位$[d]$也不能被擅自当作属二曲线$C$的自映射。
仍须把(BU1)–(BU2)同一
$e_\tau\sum_w w^{-1}[g_w]^{-1}M(P_w)$
经完整整局部Kummer/Tate读者送到(AU4)，
核实除$p$损失及普通反位整轨道，
才能推出通常全Sha坏时$\mathcal N_p=0$。
本节没有宣称这张比较图已经成立。

## 39. 完整除法点迹、同一个固定有理源与真实二次微分转移

**已证明。** 继续使用(AR1)–(AR6)的全体原标记、
$w_T=\bar\rho(T)X(T)^2$、$v_T=w_T\lambda_T$，
以及$Q_T=(x_T^{-1},y_T/\lambda_T^3)$。
以下得到一个与$p$和Frobenius无关的固定有理函数，
同时读取全部惰性素数和固定正规域$M$完全分裂的普通素数的
整个$\mathcal N_p$。
所有迹都在真实椭圆除法点上进行；不把$Q_T$当作特征零挠点。

### 39.1 首个惰性层与实际$q-1$窗

令$p$为好惰性素数，$q=p^2$，$\gamma$为$M$中
一个实际算术Frobenius。定义
$$
 F_\gamma(U)=
 \sum_{T\in\mathcal T}
    \frac{\gamma^2(v_T)y_T/\lambda_T}{x_Tx(U)-1}.
$$
只舍去固定有限多个使原标记、坐标和分母模型不整的素数。
改变任一$\lambda_T$符号同时改变两个因子，
所以$F_\gamma$不依赖该选择，且$F_\gamma(O)=0$。
准确有
$$
 \boxed{\quad
 \mathcal N_p^p
   =\overline{\frac1p\sum_{0\ne U\in E_1[p]}F_\gamma(U)}
   =-[z^{p^2-1}]F_\gamma(P_E(z))\pmod p .
 \quad}                                                        \tag{AV1}
$$

证明从真实$p$除法多项式开始。
在物理$\sigma$归一化下
$\psi_p=\sigma(pz)/\sigma(z)^{p^2}$为常数倍
$\prod_{U\in E[p]^\times/\{\pm1\}}(x-x_U)$，
且
$$
 K_p=\frac1pD\log\psi_p=\zeta(pz)-p\zeta(z),\qquad
 [p]^\natural(Q,Z)=([p]Q,pZ+K_p(Q)).
$$
$Q_T$与$[p]Q_T$都在好整仿射图中，
故$K_p(Q_T)$整。
在特纤上$[p]=-\operatorname{Fr}^2$。
原§113的真群态
$\iota(P)=(\operatorname{Fr}P,G_p(P))$
与$[p]^\natural$给
$$
 [p]^\natural=-\iota\circ\operatorname{Fr}\circ\operatorname{pr},
 \qquad K_p(Q_T)=-G_p(Q_T)^p .
$$
这不是仅由导数猜提升：两个群态都杀竖$\mathbb G_a$，
覆盖同一个$-\operatorname{Fr}^2$；
其差因子化为$E_1\to\mathbb G_a$群态，
由$E_1$的完备性只能为零。

直接把$x(Q_T)=1/x_T$、$y(Q_T)=y_T/\lambda_T^3$
代入对数导数，得到
$$
 -K_p(Q_T)=\frac2p\frac{y_T}{\lambda_T}
       \sum_{U\in E[p]^\times/\{\pm1\}}
                     \frac1{x_Tx_U-1}.
$$
对(AR6)的$\mathcal N_p=\sum_Tv_T^pG_p(Q_T)$取$p$次幂；
在上述已经除$p$且整的每个标记项上，
才可把$v_T^{p^2}$约化替成$\gamma^2(v_T)$。
半和乘二恰是全部非零$p$挠点，得(AV1)首式。

最后取同一$E_1$上的真严格LT参数
$[-p]s=-ps+s^q$，其切向为一。
全部非零$p$挠点为$s=\xi s_1$，
$\xi\in\mu_{q-1}$、$s_1^{q-1}=p$。
每个原分式都在$s^2\mathcal O[[s]]$，
因为
$1/(x_Tx(U)-1)=x(U)^{-1}/(x_T-x(U)^{-1})$。
若$F_\gamma(s)=\sum d_ms^m$，完整迹准确给
$$
 \frac1p\sum_{U\ne O}F_\gamma(U)
       =(q-1)\sum_{r\ge1}d_{r(q-1)}p^{r-1}
       \equiv-d_{q-1}\pmod p .
$$
尾和收敛且整。
物理对数$\ell(s)=s+O(s^q)$，
所以$d_{q-1}=[z^{q-1}]F_\gamma(P_E(z))$；
没有忽略一个可能落入该窗的$\ell_q/p$项。

### 39.2 固定较高层消尽外Frobenius

定义同一个特征零有理函数
$$
 \boxed{\quad
 F_*(U)=\sum_T
            \frac{\bar\rho(T)X(T)^2y_T}{x_Tx(U)-1}.
 \quad}                                                        \tag{AV2}
$$
取固定正整数$r$，使$\operatorname{Gal}(M/\mathbb Q)$
的指数整除$2r$，例如取其群阶。
则对全部好惰性$p$及每个实际$\gamma$，
$$
 \boxed{\quad
 \mathcal N_p^{p^{\,2r-1}}
   =(-1)^{r+1}
       \overline{\frac1{p^r}
             \sum_{0\ne U\in E_1[p^r]}F_*(U)} .
 \quad}                                                        \tag{AV3}
$$
这里必须取全部非零$p^r$挠点，包括全部低层；
不能把每个primitive层单独除以$p^r$。

确实，$\iota$及$G_p$在$\mathbb F_p$上定义，
$\operatorname{pr}\circ\iota=\operatorname{Fr}$，
并与Frobenius及$[-1]$交换。
归纳给出完整群态
$$
 [p^r]^\natural
      =(-1)^r\iota\circ\operatorname{Fr}^{\,2r-1}
                     \circ\operatorname{pr}.
$$
于是原整群态的
$K_{p^r}=p^{-r}D\log\psi_{p^r}$
在每个$Q_T$上整，且
$K_{p^r}(Q_T)=(-1)^rG_p(Q_T)^{p^{2r-1}}$模$p$。
另一方面，真实$\psi_{p^r}$含全部非零$p^r$挠点的简单零，
同一代入给
$$
 K_{p^r}(Q_T)=
   -\frac1{p^r}\frac{y_T}{\lambda_T}
          \sum_{U\in E[p^r]^\times}\frac1{x_Tx_U-1}.
$$
把(AR6)取$p^{2r-1}$次幂后，
$v_T^{p^{2r}}=\gamma^{2r}(v_T)=v_T$模$p$。
仍然只在已除$p^r$且整的完整单标记迹上替系数。
再用$v_T/\lambda_T=\bar\rho(T)X(T)^2$即得(AV3)。
Frobenius幂不改零性，且$F_*$不再随$\gamma$改变。

### 39.3 普通全分裂的同一源及$p-1$窗

若$p$在$M$完全分裂，
令$\pi$为$E_1$的实际CM Frobenius，选$p$位使$\pi$为参数，
$\bar\pi\bmod p=a_p(E_1)$。
同一个$F_*$满足
$$
 \boxed{\quad
 \mathcal N_p
  =-\overline{\frac1\pi
          \sum_{0\ne U\in E_1[\pi]}F_*(U)}
  =-[z^{p-1}]F_*(P_E(z))\pmod p .
 \quad}                                                        \tag{AV4}
$$

在真实CM$\sigma$归一化中，
$\psi_\pi$的除子是全部非零$\pi$挠点减$(p-1)(O)$，
可取为常数倍$\prod_{U/\{\pm1\}}(x-x_U)$。
由$\sigma(\pi z)/\sigma(z)^p$的对数导数得到
$$
 K_\pi=\pi^{-1}D\log\psi_\pi
             =\zeta(\pi z)-\bar\pi\zeta(z).
$$
这里$\mu_6$稳定的核使可能的二次指数修正为零；
同样可用原CM群态及极除数核定这一归一化。
模$p$的完整群态为
$[\pi]^\natural(P,Z)=(\operatorname{Fr}P,aZ+G_p(P))$，
所以$K_\pi(Q_T)$整且约化为$G_p(Q_T)$。
同一代入给
$$
 K_\pi(Q_T)=
   -\frac1\pi\frac{y_T}{\lambda_T}
       \sum_{U\in E[\pi]^\times}\frac1{x_Tx_U-1}.
$$
全部原外权在$\mathbb F_p$，故(AR6)直接给(AV4)首式。

用真实高度一LT参数$[\pi]s=\pi s+s^p$，
全部非零$\pi$挠点有$s=\xi s_1$、
$\xi\in\mu_{p-1}$、$s_1^{p-1}=-\pi$。
若$F_*(s)=\sum d_ms^m\in s^2\mathcal O[[s]]$，则
$$
 \frac1\pi\sum_{U\ne O}F_*(U)
   =(p-1)\sum_{r\ge1}(-1)^r d_{r(p-1)}\pi^{r-1}
   \equiv d_{p-1}\pmod p .
$$
物理对数在次数$p$以下等于$s$，
所以$d_{p-1}=[z^{p-1}]F_*(P_E(z))$。
这里只用这个完整整窗，未把整个普通物理对数当作模$p$整函数。

### 39.4 原二层列的真正双投影二次微分

令(AS3)的原固定列
$$
 \eta_0=-\sum_T w_T\kappa_T=f_0\,\omega .
$$
$w_{-T}=-w_T$使含随动$y$的两项成对相消；
$\sum_Tw_TX_T=0$由完整$\mu_6$的$u^{-4}$角色给出。
因此严格有
$$
 f_0(U)=\sum_T\frac{w_Ty_T}{x(U)-x_T},\qquad
 \boxed{\quad F_*(U)=-x(U)^{-1}f_0(Q(U)).\quad}                \tag{AV5}
$$
$f_0$是偶函数，所以上式不依赖$Q(U)$的两支。
这是同一个带$X(T)^2$原权的列，不是无权或单$\varepsilon$列。

在原$C$上置$\pi_1=P$、$\pi_2=Q+R$，
$R=(0,1)$，并令$t_{-R}$为椭圆平移。
由$Q^*\omega=-\lambda^{-1}\omega_1$，
在两个真实sheet上分别核得
$$
 \boxed{\quad
 F_*\omega^{\otimes2}
   =-\frac12(\pi_1)_*(\pi_2)^*
              \bigl((t_{-R}^*\eta_0)\otimes\omega\bigr).
 \quad}                                                        \tag{AV6}
$$
此处二次微分的迹就是两个sheet的和。
另一sheet把$Q$变成$-Q$，
$f_0$偶且微分取平方，故两项相加。
准确系数$1/2$来自次数二覆盖。
这保留真实$Q+R$对应，避免了对一次奇微分取迹时的自动相消。

(AV3)、(AV4)因而把整个目标统一到
同一个固定有理函数的完整物理除法点迹；
(AV6)也把该函数写为原带平方权列的实际二次微分转移。
但(AV1)的$q-1$窗与原$m_{p^2}$同阶，
或者(AV4)的$p-1$窗与原$m_p$相邻，
都不意味着原坏条件已经传到$F_*$。
原平移核的极在$x(U)=x_T$，
此处的真实极在$x(U)=1/x_T$；
必须证明(BU1)–(BU2)的完整源在(AV6)下的算术比较。
不能把模对应与物理CM范数直接互换，
也不能从共同窗或同一个固定表达式宣布$\mathcal N_p=0$。

## 40. 同一固定Fourier母式、原$2d$窗与单值底函数

**已证明。** (AV3)–(AV6)还能把整个曲率数
移到原曲线$O$盘的同一固定系数序列。
本节包括真实cusp相位、全部低层除法迹、
非零$\delta$盘常数以及普通不变微分的补偿。
这些精确变换不把一个未付的驯角投影变为已付的Kummer关系。

### 40.1 原椭圆点的准确Jacobi参数

为避免与$q=p^2$混用，以下Fourier变量记为$Q=e^{2\pi i\tau}$。
写$\theta_j=\theta_j(0\mid6\tau)$，并定义
$$
 f(Q)=\eta(6\tau)^4
      =Q\prod_{n\ge1}(1-Q^{6n})^4,\quad
 t=\frac{\theta_4^4}{\theta_3^4},\quad
 w=\frac{4f}{\theta_3^4}.
$$
Jacobi恒等式给$w^3=4t(1-t)$。
真实$E_1$点及不变微分是
$$
 P(Q)=\left(\frac w{1-t},\frac{1+t}{1-t}\right),\qquad
 P^*\omega=-2f(Q)\frac{dQ}{Q}.
                                                               \tag{AW1}
$$
确实，$1-t=16Q^3+\cdots$、$w=4Q+\cdots$，
所以$x\sim(4Q^2)^{-1}$、$y\sim(8Q^3)^{-1}$，
物理$z\sim-2Q$。
又$Q\,dt/dQ=-3\theta_3^4t(1-t)$，
而曲线直接给$\omega=2dt/(3w^2)$，得(AW1)。
所用导数恒等式见W.-C. W. Li、L. Long、F.-T. Tu，
*Computing Special L-Values of Certain Modular Forms with Complex Multiplication*，
SIGMA **14** (2018), 090，Lemma 2.1、(2.14)，p.7，
[作者公开全文](https://arxiv.org/pdf/1803.06072)；
modular $\lambda$的标准归一见
[NIST DLMF 23.15.6](https://dlmf.nist.gov/23.15#E6)。
本节的$t$是$1-\lambda_{\rm mod}(6\tau)$。

取原$O$支$\lambda^2=x$、$\lambda\sim z^{-1}$，
以及$u=-(y-1)/\lambda^3$，则$u^2=t$、$u(O)=1$。
Jacobi倍角给
$$
 t(Q^2)=\frac{4u}{(1+u)^2},\qquad
 w(Q^2)=\frac{w(Q)^2}{u(1+u)^2}.
$$
第一式由$\theta_3(2\tau)^2=(\theta_3^2+\theta_4^2)/2$
及相应$\theta_2$差式直接相除；
这些平方恒等式也可由双theta格点的同、异奇偶分拆证明。
第二式两边立方相同且首项同为$4Q^2$，所以没有立方根自由度。
原弦切加法在同一支准确给
$$
                    Q(P(Q))+R=P(Q^2),\qquad R=(0,1).
                                                               \tag{AW2}
$$
因此没有一个尚未确定的cusp根单位。

若$f_1=f$、$f_3(Q)=x(P(Q)-R)f(Q)$，
$E_\nu(Q)=\sum_{m\ge1}([Q^m]f_\nu)Q^m/m$，
则原积分准确为
$I_\nu(P(Q))=2E_\nu(Q^2)$。
对$P^*\eta_\gamma=\phi_\gamma(Q)dQ/Q$，
(AS2)也可写成
$$
       \mathcal N_p
        =-b_p[Q^p]\bigl(E_\nu(Q^2)\phi_\gamma(Q)\bigr).
                                                               \tag{AW3}
$$
这里$\nu=1,b_p=c_p$为惰性，$\nu=3,b_p=a_p$为普通全分裂。
所用$E_\nu$系数仅有$m\le(p-1)/2$，分母均为$p$单位。
换参的$(Q/z)^p$在该窗口只贡献常数$(-2)^{-p}$；
$I_\nu\phi_\gamma$有正阶，普通对数最初可能的$p$分母项不入窗。
准确因子$2(-2)^{-p}=-1$模$p$，给(AW3)。

### 40.2 移到真实$\delta$盘的固定非零常数

令
$$
 c_R=F_*(R)=-\sum_T\bar\rho(T)X(T)^2y_T,\qquad
 F_R(P)=F_*(R+P).
$$
$c_R$为固定非零代数数：
按原$P_t=-T_t$及同一尺度，它正是R1067 §87的$\Psi_2$；
若换物理模型只乘已知非零共同尺度。
此处始终以显示的完整和定号。

对$L_A(Y)=y(A)/(x(Y)-x(A))$，
实际奇CM同源$\mu$满足完整函数域恒等
$$
     \mu^{-1}\operatorname{Tr}_{[\mu]}L_A(Y)
           =L_{[\mu]A}(Y)-K_\mu(A).                        \tag{AW4}
$$
两边在$\pm[\mu]A$的主部相同；
$O$值由真实除法多项式的对数导数给$-K_\mu(A)$，
故差常数也相同。
又$F_*=\sum_Tv_TL_{Q_T}$，所以(AW4)适用整个原权。

普通完全分裂时取$\mu=\pi$。
$[\pi]R=R$，且$[\pi]Q_T$约化为$Q_T$，故
$$
 \pi^{-1}\sum_{U\in E[\pi]}F_*(R+U)
               =c_R-\mathcal N_p\pmod p .
$$
同一完整高度一LT迹的常数项为
$pF_R(O)/\pi=a_pc_R$；
非零项给(AV4)的$p-1$系数。于是
$$
       \mathcal N_p
          =(1-a_p)c_R-[z^{p-1}]F_R(P_E(z)).                \tag{AW5}
$$
普通换参前必须减$c_R$。
由(AW1)得
$[z^{p-1}]F_R=[Q^p](fF_R)-a_pc_R$；
最初可能的对数$p$分母因此不污染窗口。
将(AW5)代入，准确为
$\mathcal N_p=c_R-[Q^p](fF_R)$。

惰性取(AV3)的固定$r$，写$d=p^{2r}$。
真严格LT多项式$f_{\rm LT}(s)=-ps+s^{p^2}$及其$r$次复合
$f_{{\rm LT},r}$是次数$d$的monic distinguished多项式。
准确有
$$
 \frac{f_{{\rm LT},r}'(s)}{p^r}
   =(-1)^r\prod_{j=0}^{r-1}
          \bigl(1-p f_{{\rm LT},j}(s)^{p^2-1}\bigr)
   \equiv(-1)^r\pmod p.
$$
对任何整幂级数$A(s)$，有限自由代数的Lagrange迹公式及
Weierstrass除法给
$$
 \frac1{p^r}\sum_{f_{{\rm LT},r}(\xi)=0}A(\xi)
    =[s^{d-1}]\operatorname{rem}
       \left(A\,\frac{f_{{\rm LT},r}'}{p^r},
                                  f_{{\rm LT},r}\right)
    \equiv(-1)^r[s^{d-1}]A .                               \tag{AW6}
$$
这是已经除$p^r$的整式，包含全部低层和零点；
不能分别约化单个primitive层。

取(AW4)的$\mu=p^r$并在$Y=[p^r]R$评价。
$[p^r]Q_T=(-1)^rQ_T$模$p$，
$[p^r]R=(-1)^rR$，因为$\gamma^{2r}=1$。
因此完整左迹约化为
$(-1)^r(c_R-\mathcal N_p^{p^{2r-1}})$。
结合(AW6)，
$$
      \mathcal N_p^{p^{2r-1}}
            =c_R-[s^{d-1}]F_R(P(s)).
$$
惰性原严格坐标的$\omega=ds$模$p$，
而$q$次及更高对数项的导数均被$p$整除。
(AW1)的整换参$s(Q)=-2Q+\cdots$
于是给$[s^{d-1}]F_R=[Q^d](fF_R)$；
$(Q/s)^d$的其它项从$d$阶起，而$fF_R$至少一阶，
不进入该系数。

### 40.3 两种素型共用同一固定系数序列

令
$$
 (d,\mathscr N_p)=
 \begin{cases}
   (p,\mathcal N_p),&p\text{在}M\text{完全分裂},\\
   (p^{2r},\mathcal N_p^{p^{2r-1}}),&p\text{惰性}.
 \end{cases}
$$
由上节，两种情形均为
$\mathscr N_p=c_R-[Q^d](f(Q)F_R(P(Q)))$。
$f$的指数都是$1\bmod6$，故$P(-Q)=-P(Q)$。
(AW2)及真实倒数双投影遂给
$$
       F_R(P(-Q^2))=-x(P(Q))f_0(P(Q)).
$$
$d$奇，替换$Q\mapsto-Q^2$后正好有
$$
 \mathscr N_p=c_R+[Q^{2d}]f(Q^2)x(P(Q))f_0(P(Q)).
$$
Jacobi乘积还给
$x(P(Q))=f(Q)^2/(4f(Q^2)^2)$，以及
$f(Q)^2/f(Q^2)=\theta_4(0\mid12\tau)^4$。
因此
$$
 \boxed{\quad
 \mathscr N_p
    =c_R+\frac14[Q^{2d}]
          \theta_4(0\mid12\tau)^4 f_0(P(Q))\pmod p .
 \quad}                                                        \tag{AW7}
$$
整个母式固定，与$p$及惰性$\gamma$无关；
只在这两个明确的prime-power刻度取系数。

在原$O$支，
$\lambda=-f(Q)/(2f(Q^2))$，
故$\theta_4(12\tau)^4=-2\lambda f(Q)$。
把(AW7)写成留数，再换成真正整LT参数$s$：
$Q(s)/s=-1/2+O(s^6)$，
从而$(Q(s)/s)^{-2d}=4+O(s^{6d})$模$p$。
$\lambda\eta_0$至少一阶，误差不入所需窗口。
得到
$$
 \boxed{\quad
 \mathscr N_p=c_R+
       [s^{2d-1}]
          \lambda(s)f_0(P(s))\,\frac{\omega}{ds}.
 \quad}                                                        \tag{AW8}
$$
普通$\omega/ds=\ell'(s)$必须保留；
惰性才可按原严格坐标写为一。

### 40.4 固定单值底函数及全部实际极

取同一支的$\tau=\lambda^{-1}$。
这只在此段用作局部参数，不是上文模参数。
原方程准确给
$$
       \frac{\omega}{d\tau}
          =(1+\tau^6)^{-1/2}=-\frac{\lambda^3}{y}.
$$
$\tau/s=1+O(s^6)$，同样的$p$次幂窗口比较把(AW8)变成
$$
 \mathscr N_p
      =c_R+[\tau^{2d}]f_0(P(\tau))(1+\tau^6)^{-1/2}
      =c_R-[\tau^{2d-3}]\mathcal R(P(\tau)),
$$
其中
$$
 \boxed{\quad
             \mathcal R(P)=\frac{x(P)^3}{y(P)}f_0(P)
                          =\left(y(P)-\frac1{y(P)}\right)f_0(P).
 \quad}                                                        \tag{AW9}
$$
$\mathcal R$是底椭圆曲线上的固定单值有理函数，
仅在原驯点、三个非零二挠点以及$O$可能有极；
$O$的首项为$c_R/\tau$。
这次坐标变换没有把非挠极直接说成驯挠极：
它是(AW4)的真实除法转移和两个完整窗口之后的明确等式。

还可把它的全部简单极直接还原为canonical核。
写$a_T=x_T$、$v_T=y_T$，本段只在这些显示式中把
$v_T$用于纵坐标，不与(AR1)的权混淆。
定义
$$
 c_T=\bar\rho(T)X_T^2\,\frac{a_T^3}{v_T},\qquad
 C_2=\sum_T\frac{\bar\rho(T)X_T^2}{v_T},\qquad
 P_2=\sum_T\bar\rho(T)X_T^2v_T=-c_R .
$$
逐项恒等式
$$
 \frac{x^3v_T}{y(x-a_T)}
    =\frac{a_T^3}{v_T}\frac{y}{x-a_T}
      +\frac{x^2+a_Tx+a_T^2}{v_Ty}
$$
与完整$\mu_6$和、$\pm T$配对给
$$
 \boxed{\quad
   \mathcal R
      =-\sum_Tc_TK_T
        -\frac{C_2}{3}
                \sum_{U\in E[2]^\times}K_U .
 \quad}                                                        \tag{AW10}
$$
确实，$\sum w_Ta_T/v_T=\sum w_Ta_T^2/v_T=0$；
$\sum c_TX_T=\sum c_Tv_T/(x-a_T)=0$。
二挠点有$X(U)=y(U)=0$，
故$\sum_{E[2]^\times}K_U=-3x^2/y$。
又$\sum c_T+C_2=P_2$，
所以(AW10)在$O$的主部正是$-P_2/\tau=c_R/\tau$。
所有二挠留数都实际在式内，没有用一个不明全纯余项补齐。

权$c_T$也可用真实规范倍点式表达：
$$
       c_T=\frac23\bar\rho(T)X_T^2x_T
                          \bigl(X([2]T)-2X_T\bigr),
$$
因为$X([2]T)-2X_T=3x_T^2/(2y_T)$。
因此(AW10)只涉及原实际标记、实际倍点和二挠父点。

(AW7)–(AW10)把完整目标变成一个固定有理函数的明确系数问题。
它们并未说明原两变量Kummer坏条件会杀(AW10)的全部权；
尤其不能只付野$I^3$而漏掉原驯角分量，
或把普通$\ell'(s)$、固定$c_R$、二挠留数丢掉。
下一步仍须在原完整(BU1)–(BU2)源中证明该系数约束。
