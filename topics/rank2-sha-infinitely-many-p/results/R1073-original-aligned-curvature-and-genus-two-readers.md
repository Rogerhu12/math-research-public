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

## 41. 逆平方根的非挠固定张量、无补偿完整母量与原单列半窗

**已证明。** 本节换用同一批真实倒数点的固定权
$$
 v_T=\frac{\rho(T)}{\lambda_T},\qquad
 \lambda_T^2=x_T,\qquad
 Q_T=(x_T^{-1},y_T/\lambda_T^3),\qquad \rho=\varepsilon_{17}.
                                                               \tag{AX1}
$$
无需假设这些新权在$K$上线性无关：在$17$处直接证明所需反$K$型张量非挠，
再把§34的叶闭包论证限制到实际阿贝尔子群。
由此得到一个在无穷素数非零的完整母量，其真实固定输入就是原
$\rho$单列，没有$X(T)^2$、插值多项式或非零常数补偿。
原$\Sha$坏条件到它的消失仍未证明。

### 41.1 正确的反K型张量与六轨

相容地取$\lambda_{uT}=u^{-1}\lambda_T$，则
$$
 v_{uT}=u^2v_T,\qquad Q_{uT}=[u^2]Q_T .
$$
考虑
$$
 \mathcal V=\sum_T v_T\otimes Q_T
 \ \in\ \overline{\mathbb Q}\otimes_{K,\mathrm{bar}}
                (E_1(\overline{\mathbb Q})\otimes_{\mathbb Z}\mathbb Q),
                                                               \tag{AX2}
$$
其中平衡关系明确为
$a\otimes[u]P=\bar u\,a\otimes P$。
每条六轨的六项因此相同。另换某一$\lambda$的符号，同时把$v$和$Q$
换号，不改变(AX2)。这正是对偶同源中的Rosati共轭所要求的类型，
不能换成同$K$型张量。

下面证明$\mathcal V\ne0$。原primitive $2\delta$标记可取
$$
 R_0=(-1,0)+(0,1)=(2,-3).
$$
六个primitive $2\delta$标记由$\mu_6$自由传递，
故六轨代表恰可选为$T=R_0+S$，$S\in E_1[17]^\times$。
所有原$17$角色仍保留。

### 41.2 在17处的实际非零对数

在$\Phi=\mathbb Q_{17^2}$取原严格LT参数$s$：
$$
 [-17]s=-17s+s^{289}.
$$
两个形式群及其切向量在$\mathbb Z_{17}$下降，严格同构的唯一性使$s$
也在该环下降。取$\alpha^{288}=17$，
非零$17$挠点$S_a$的严格坐标为$a\alpha$，$a\in\mu_{288}$。
选择未分歧Frobenius提升$\sigma$满足
$\sigma\alpha=\alpha$、$\sigma a=a^{17}$，故$\sigma|_K=c$；
这个在驯分裂域上的作用可延拓至代数闭包。
取$\sqrt2\in\mathbb Q_{17}$，
在$R_0+S_a$上以$\sqrt2$为初值取整平方根分支。

原$17$处有限角色有准确阶六：$E_{17}/E_1$的扭转参数
$17^{1/6}$在$17$惯性上的像为全部$\mu_6$。
保持$2\delta$的CRT标签后，
$$
 \rho(R_0+S_a)=\rho_0a^{48}
       \quad\hbox{或}\quad \rho_0a^{-48};
                                                               \tag{AX3}
$$
$\rho_0$为同一个非零六次单位。
若(AX2)为零，则反$K$平衡映射
$$
 a\otimes P\longmapsto\sigma(a)\log_{E,17}P
$$
必给
$$
 \sum_{a\in\mu_{288}}
    \sigma\!\left(\frac{\rho(R_0+S_a)}{\lambda_{R_0+S_a}}\right)
                  \log_{E,17}Q_{R_0+S_a}=0.                    \tag{AX4}
$$
平衡性在这里用$\sigma(\bar u)=u$，不是任意选择系数嵌入。

令
$$
 u(s)=x(R_0+P(s))^{-1/2}=\sum_{k\ge0}A_ks^k
                  \in\mathbb Z_{17}[[s]],
$$
$D(s)$为真实点$Q(R_0+P(s))-Q(R_0)$的严格LT参数。
$D\in s\mathbb Z_{17}[[s]]$；
因$Q^*\omega_Q=-u\omega$且$\ell(s)=s+O(s^{289})$，
对$1\le l\le16$有
$$
 [s^l]D(s)=-A_{l-1}/l.                                        \tag{AX5}
$$
$Q(R_0)\in E_1(\mathbb Q_{17})$且$\#E_1(\mathbb F_{17})=18$，
所以其实际$17$进对数在$17\mathbb Z_{17}$，不贡献下述最低阶。

不能在$\alpha$处无条件把形式对数换成参数本身。
真函数方程给
$$
 \ell(D)=-\ell(-17D+D^{289})/17
        =D-D^{289}/17+O(\alpha^{17}).
$$
对$D=D(a\alpha)$，二项系数的$17$赋值说明
$$
 D(a\alpha)^{289}/17
      \equiv D_1^{289}a\alpha\pmod{\alpha^{17}}.
$$
故该项只改变$l=1$系数；$l=2,\ldots,16$仍准确由(AX5)给出。
此外$\sigma(u(a\alpha))=u(a^{17}\alpha)$。
完整$\mu_{288}$幂和与(AX3)迫
$$
 17k+l\equiv48\quad\hbox{或}\quad240\pmod {288}.
$$
在$k+l\le16$、$l\ge1$的范围，唯一允许对分别为
$(k,l)=(2,14)$或$(14,2)$；没有更低总阶。
因此只需核$A_1,A_2,A_{13},A_{14}$都是$17$单位。

至上述阶，物理不变参数$z$与$s$相同。
写$D_z=d/dz$，有
$$
 (D_zu)^2=1+u^6,\qquad D_z^2u=3u^5,\qquad
 D_z^2u^j=j(j-1)u^{j-2}+j(j+2)u^{j+4}.
$$
逐次手算模$17$得到
$$
 \begin{aligned}
 D_z^4u&=9u^3+3u^9,\\
 D_z^6u&=3u+11u^7+8u^{13},\\
 D_z^8u&=12u^5+3u^{11}+13u^{17},\\
 D_z^{10}u&=2u^3+2u^9+4u^{15},\\
 D_z^{12}u&=12u+4u^7+u^{13},\\
 D_z^{13}u&=(12+11u^6+13u^{12})D_zu,\qquad
 D_z^{14}u=8u^{17}.
 \end{aligned}                                                \tag{AX6}
$$
在$R_0$，$u^6=1/8=-2\bmod17$、$D_zu=3/(2\sqrt2)$，
所以$D_z^{13}u=8D_zu$；相关阶乘均为$17$单位。
(AX4)的唯一$\alpha^{16}$项因而是非零单位乘
$288A_k(-A_{l-1}/l)$，不会抵消。
所以该实际对数非零，证明$\mathcal V\ne0$。
这里没有声称任一组$1/\lambda_T$线性无关。

### 41.3 不依赖权独立性的叶闭包维数

取包含全部数据的固定有限正规域$\mathscr M/\mathbb Q$，
$d=[\mathscr M:K]$。选六轨代表，令$b_i=v_i/v_1$，其中$b_1=1$。
设$e_1=1,\ldots,e_s$是这些$b_i$的$K$张成的一组基，
补成$\mathscr M/K$全基$e_1,\ldots,e_d$，并写
$$
 b_i=\sum_{j=1}^s a_{ij}e_j.
$$
在原$Q_i$的坐标外，仅为$e_{s+1},\ldots,e_d$添加平凡线束坐标。
清掉一个固定共同分母后，矩阵$(a_{ij})$与后$d-s$个恒等坐标
定义从$E_1^d$到原底阿贝尔簇的群态；其矩阵秩为$d$，
故到像的核有限。实际底切线的阿贝尔闭包恰是这个$d$维像。
限制标量后，全部$\sigma e_j$仍在同一个$\mathscr M$内，
一个指定嵌入中的$d$个坐标已张满，所以全部底闭包维数仍恰为$d$。

原次数零线类$(Q_i,0,\ldots,0)$拉回到$E_1^d$的第$j$坐标为
$$
 \sum_i[\bar a_{ij}]Q_i.
$$
这里用CM Rosati对合恰为共轭。
若这些全部为挠点，则
$$
 \sum_i b_i\otimes_{K,\mathrm{bar}}Q_i
   =\sum_j e_j\otimes\sum_i[\bar a_{ij}]Q_i=0,
$$
与41.2相矛盾。因此这个真实底子群上的拉回线类非挠。
沿§34的同源核有限/完备性论证，全水平叶闭包维数至少$d+1$。

同一个sigma函数均匀化及固定指数线性因子仍给解析阶至多二。
完整切向量坐标张满含$1$的$\mathscr M/K$基；
除有限分母与整基指数素数后，普通底线$p$闭仍当且仅当$p$
在$\mathscr M$完全分裂，惰性底限制$p$幂仍为零。
所以§34所用Herblot命题3.6、定理6.1的全部输入保持，
不因$b_i$的关系而少掉所需非挠方向。
文献及解析增长证明沿§34的原文，不另引未证明的代数化命题。

### 41.4 一个完整无平方根母量及其正上密度

原Galois重标仍给共同六次单位
$v_{\sigma T}=\kappa_\sigma\sigma(v_T)$。
此时复共轭相位为
$\rho(cT)=\omega_K c\rho(T)$；平方根符号仍同时抵消。
故限制标量联络的全部曲率分量，仍是一个完整数的非零单位倍：
$$
 \mathcal N'_p=\sum_Tv_T^pG_p(Q_T).
$$
令$p=6n-1$或$6n+1$，
$S_{n-1}(X)=\sum_{j=0}^{n-1}\binom{-1/2}{j}X^j$。
由(AR7)逐项得到两型统一式
$$
 \boxed{\quad
 \mathcal N'_p
   =-\sum_T\rho(T)^p y_T x_T^{-p}S_{n-1}(x_T^3).
 \quad}                                                       \tag{AX7}
$$
这是全标记和，未设各$T$在$\mathbb F_{p^2}$。
取$S$为全部惰性于$K$的有理素数与在$\mathscr M$完全分裂的素数之并，
去掉有限坏位。41.3使全叶闭包至少$d+1$，而$S$的密度为
$1/2+1/(2d)$。因此§34的原Herblot估计给
$$
 \boxed{\quad
 \limsup_{X\to\infty}\frac1{\log X}
  \sum_{\substack{p\le X,\ p\in S\\\mathcal N'_p\ne0}}
       \frac{\log p}{p-1}
       \ge\frac1{2d(d+1)}>0 .
 \quad}                                                       \tag{AX8}
$$
这只是这个新固定完整母量的无穷非零，尚不是通常全$\Sha$结论。

### 41.5 真实固定输入去掉X权及全部常数补偿

令原单列
$$
 \eta_\rho=-\sum_T\rho(T)\kappa_T=f_\rho(x)\omega .
$$
原中心$L$值零给$\sum\rho(T)X_T=0$、$f_\rho(O)=0$。
真实$\delta$范数关系及偶性给
$f_\rho(O)+2f_\rho(R)=0$，所以$f_\rho(R)=f_\rho(-R)=0$，
$R=(0,1)$。
新权$w_T=v_T/\lambda_T=\rho(T)/x_T$的完整微分因此准确为
$$
 \eta'_0=-\sum_T\frac{\rho(T)}{x_T}\kappa_T
          =x^{-1}\eta_\rho,\qquad
 c'_R=-\sum_T\frac{\rho(T)y_T}{x_T}=0.              \tag{AX9}
$$
可直接以部分分式验证：$f_\rho(0)=0$杀掉$1/x$余项，
$\mu_6$杀规范$X_T/x_T$常数；
也可比较全$T$留数，$R,-R,O$均正则，权三排除全纯余项。
没有把这些三挠盘的值未经范数证明设为零。

沿§39真正除法点迹，新固定有理源恰为
$$
 F'_*(U)=-x(U)^{-1}f'_0(Q(U))
         =-f_\rho(Q(U)).                            \tag{AX10}
$$
没有另余的$x$因子。取一个固定偶数$r$使所有
$\gamma\in\operatorname{Gal}(\mathscr M/\mathbb Q)$都满足
$\gamma^{2r}=1$。普通全分裂取$e=1$，惰性取$e=2r$，
置$d'=p^e$、$H=(d'-1)/2$。
§§39–40的全部低层整迹及相位运输原样适用，由$c'_R=0$得到
$$
 \boxed{\begin{aligned}
 (\mathcal N'_p)^{p^{e-1}}
   &=[s^{\,2d'-1}]
         \tau(s)f_\rho(P(s))\ell'(s)\\
   &=2\operatorname{Res}_R x^{-H-1}\eta_\rho .
 \end{aligned}}                                                \tag{AX11}
$$
普通处的$\ell'$保留。若使用§40的Fourier变量$t$及
$f(t)=\eta(6\tau_{\rm mod})^4$，同一个式子为
$[t^{2d'}]f(t^2)f_\rho(P(t))$；没有改变物理切向量。

(AX11)已只含真正原$\rho$单列、真实倒数积分的导数$\tau$和一个完整总角。
取$r$为偶数也使惰性$H$被$p^2-1$整除，但这不允许删去
$x_R(s)/(2s)$的全乘子。
R1067§123的Wiles读者先对原单位作指定Teich投影再配形式点；
(AX11)保$\tau f_\rho$的整个总角，两操作尚未证明可交换。
下一算术问题正是原通常全$\Sha$坏是否强迫这个完整母量为零。

### 41.6 固定代数参数的裸格与真实S3分布

(AX11)还可在同一全局曲线上消去表面的$\tau$乘子。
仍令$d'=p^e$、$H=(d'-1)/2$，所选$e$使全部原标记及平方根被
$d'$次Frobenius固定。取实际全局有理测试
$$
 \Psi=\frac{y^{d'}}{x^{H+1}}.
$$
在$R,-R$，$y^{d'}=\pm1+O(x^{3d'})$，所以$\Psi\eta_\rho$的两个留数之和
恰为(AX11)的右边。每个$T$的留数为
$\rho(T)y_T^{d'}/x_T^{H+1}=\rho(T)y_T/x_T$，
其完整和由(AX9)为零。
在原$O$支，$y=-\tau^{-3}\sqrt{1+\tau^6}$，故
$$
 \Psi=-\tau^{-(2d'-1)}+O(\tau^{4d'+1}).
$$
全局留数定理遂给无额外常数的准确式
$$
 \boxed{\quad
 (\mathcal N'_p)^{p^{e-1}}
    =[\tau^{2d'-2}]\frac{\eta_\rho}{d\tau}.
 \quad}                                                       \tag{AX12}
$$
这是固定代数参数$\tau=1/\sqrt x$中的裸$2(d'-1)$格；
并不是原严格LT参数的同名格。

还可把所有平方根都从原有理源中除掉。
由$\mu_6$不变性，写$f_\rho(x)=F(x^3)$，
其中$F$为同一个固定有理函数。令$n=(d'-1)/6$，
在$R$附近依次用$y$及$t=(y-1)/(y+1)$，(AX11)给
$$
 \begin{aligned}
 (\mathcal N'_p)^{p^{e-1}}
   &=2\operatorname{Res}_{y=1}
           F(y^2-1)(y^2-1)^{-n-1}\,dy\\
   &=4^{-n}[t^n](1-t)^{2n}\,
             F\!\left(\frac{4t}{(1-t)^2}\right).               \tag{AX13}
 \end{aligned}
$$
$R$处$x\mapsto y$的分歧度三已计入留数，故没有遗失的三倍因子。
若$\phi(t)=F(4t/(1-t)^2)$，真实$P\mapsto P+R$使
$y\mapsto(y-3)/(y+1)$、$t\mapsto g(t)=1-1/t$，
而$P\mapsto-P$使$t\mapsto1/t$。
原$\delta$范数和偶性因此准确给
$$
 \phi(t)=\phi(1/t),\qquad
 \phi+\phi\circ g+\phi\circ g^2=0.                             \tag{AX14}
$$
这些是原固定源的真分布，不能用其表面S3对称替代完整Teich投影。

等价地，令$v=\tau^6$，(AX12)为
$$
 (\mathcal N'_p)^{p^{e-1}}
   =[v^{(d'-1)/3}]\frac{F(1/v)}{\sqrt{1+v}}.
$$
(AX12)–(AX14)把下一步比较固定到一个明确原有理源的完整代数系数，
仍未证明通常全$\Sha$坏时它消失。

## 42. 第五幂固定张量与普通完整曲率的一维Cartier读者

**已证明。** 取同一原标记及同一倒数点，改用
$b_T=\varepsilon_T\lambda_T^5$。这些固定权确实在$K$上线性无关，
故§34–35的正上密度结论适用。其普通全分裂曲率可准确化为一个
全局全纯Cartier标量，包含固定补偿而没有未说明的变参单位。
本节不把该标量的全局描述等同于原$\Sha$坏条件。

### 42.1 固定权的严格独立性

记号沿§35，$\varepsilon=\rho=\varepsilon_{17}$，
$\lambda_T^2=x_T$、$Q_T=(x_T^{-1},y_T/\lambda_T^3)$。
取$\lambda_{uT}=u^{-1}\lambda_T$，则
$$
 b_{uT}=u^2b_T,\qquad Q_{uT}=[u^2]Q_T.
$$
另换平方根仍同时改变$b,Q$的符号。
从每条原$\mu_6$轨取一个代表。
将复格同尺度缩成$\mathcal O_K$；所有$x_T$与
$\wp(t/\mathfrak f)$只差一个共同非零因子，
$\mathfrak f=34\delta$、$|\mathfrak f|^2=3468$。
取Voronoi最近代表，$r=|t/\mathfrak f|\le1/\sqrt3$。

沿§31的同一六角格估计，$|G_{6k}|<8$，故
$$
 \left|\wp(z)-z^{-2}\right|
 \le8r^4\,\frac{5+r^6}{(1-r^6)^2}\le44r^4.
$$
函数$(1+44u)^{5/2}$在$0\le u\le1/27$的端点弦给
$$
 |\wp(z)|^{5/2}\le r^{-5}+300r .
$$
唯一单位轨$r=|\mathfrak f|^{-1}$的绝对值至少
$|\mathfrak f|^5-110/|\mathfrak f|$。
其余轨的绝对值总和至多
$$
 |\mathfrak f|^5\bigl(\zeta_K(5/2)-1\bigr)
       +300|\mathfrak f|^2/\sqrt3.                            \tag{AY1}
$$
每个Eisenstein整数理想只有六个生成元，故按$\mu_6$轨计数给第一项；
第二项用了更宽的$|\mathfrak f|^2$个代表上界，边界选择不影响它。
交错Dirichlet级数给$L(5/2,\chi_{-3})<1$，且
$$
 \zeta(5/2)-1
 \le2^{-5/2}+3^{-5/2}+\frac23\,3^{-3/2}<0.4.
$$
由于$|\mathfrak f|>50$，(AY1)严格小于单位轨的下界。

若存在非零$K$线性关系，取绝对值最大的系数。
§31原CM射线作用在这些六轨代表上可把对应轨送到单位轨；
$G_K$固定所有关系系数，$\varepsilon$、平方根符号及$\mu_6$重标
只增加绝对值为一的因子。单位轨严格支配全部其余项，矛盾。
所以这些$b_T$在$K$上线性无关。
全部$Q_T$仍是§20已证非挠的同一批点，
不是新猜测的非挠输入。

### 42.2 全Galois母量及两型共用的显式核

在含全部标记和平方根的固定正规域$M$上，
以$b_T/b_{T_1}$补齐$M/K$基，构造§34的同一个积联络。
按原角色重标，有共同$\kappa_\sigma\in\mu_6$使
$b_{\sigma T}=\kappa_\sigma\sigma b_T$。
全部曲率分量因此仍为同一个完整数的非零单位倍：
$$
 \mathcal N_p^{(5)}=\sum_T b_T^pG_p(Q_T).
$$
令$S$为全部惰性与$M$全裂普通素数之并，
$d=[M:K]$，剔除有限坏素数。§34–35遂给
$$
 \limsup_{X\to\infty}\frac1{\log X}
 \sum_{\substack{p\le X,\ p\in S\\\mathcal N_p^{(5)}\ne0}}
       \frac{\log p}{p-1}\ge\frac1{2d(d+1)}>0.                 \tag{AY2}
$$
不预设这些非零素数落在哪一个素型。

对$p=6n-1$或$6n+1$，定义同一个特征零有理系数多项式
$$
 Y_n(y)=-y\sum_{j=0}^{n-1}\binom{-1/2}{j}(y^2-1)^j.
$$
它满足
$$
 Y_n(\pm1)=\mp1,\qquad
 Y_n'(y)=-(2n-1)\binom{-1/2}{n-1}(y^2-1)^{n-1}.
$$
(AR7)直接给全域恒等式
$$
 \lambda^pG_p(Q)=Y_n(y)\pmod p.
$$
平方根变号时$Q$取负，两者相消；原边界常数在两种素型均为单位。
因此
$$
 \boxed{\quad
 \mathcal N_p^{(5)}
     =\sum_T\varepsilon_T^p x_T^{2p}Y_n(y_T),\qquad
 \mathcal N'_p
     =\sum_T\varepsilon_T^p x_T^{-p}Y_n(y_T).
 \quad}                                                       \tag{AY3}
$$
第二式是§41的逆平方根母量。
这是同一低极核在全部原标记上的真实两种权，
没有假设惰性时各标记在$\mathbb F_q$。

### 42.3 普通全分裂处的完整物理系数

以下$p=6n+1$在$M$完全分裂，$h=(p-1)/2=3n$、
$a=a_p(E_1)\bmod p$；全部标记、规范$X$、角色与平方根都在同一个
$\mathbb F_p$中。
令原单列
$$
 f_\varepsilon=-\sum_T\varepsilon_TK_T
       =\sum_T\frac{\varepsilon_Ty_T}{x-x_T},\qquad
 \eta=f_\varepsilon\omega.
$$
原中央值$\sum\varepsilon_TX_T=0$给上述常数正规化，
$\mu_6$另给$\sum\varepsilon_Ty_T=\sum\varepsilon_Tx_Ty_T=0$。
置
$$
 A_j=\sum_T\varepsilon_Tx_T^{3j-1}y_T\quad(j\ge1),\qquad
 X_3=\sum_T\varepsilon_Tx_T^3X_T .
$$
新权$w_T=b_T/\lambda_T=\varepsilon_Tx_T^2$的规范函数准确为
$f_w=x^2f_\varepsilon$，其固定$R$补偿是$c_R=-A_1$。
在物理$\tau=x^{-1/2}\sim z$支，
$\omega=d\tau/\sqrt{1+\tau^6}$，有
$$
 \boxed{\quad
 \mathcal N_p^{(5)}
     =-A_1+[\tau^{2p+4}]
           \frac{f_\varepsilon(P(\tau))}{\sqrt{1+\tau^6}} .
 \quad}                                                       \tag{AY4}
$$

这里可逐标记核验，毋须假设不同读者已经相同。
$f_\varepsilon=\sum_{j\ge1}A_j\tau^{6j}$；
令$v=x_T^3$，则$v^n=x_T^h=1$，
$(1+v^{-1})^{3n}=(y_T^2/x_T^3)^h=1$。
又$d_k=\binom{-1/2}{k}\equiv\binom{3n}{k}\bmod p$，所以
$$
 \sum_{k=0}^{2n}d_kv^{2n-k}
     =1-\sum_{j=0}^{n-1}d_jv^j.
$$
右边的尾通过$k=3n-j$的二项式对称得到。
乘$\varepsilon_Tx_T^2y_T$后对全体$T$求和，
(AY4)恰成为(AY3)的普通式，全部较低项均保留。

取真正同切向严格参数$s$，$\ell'(s)ds=\omega$。
$\mu_6$使$\tau/s=1+O(s^6)$，故
$(s/\tau)^p=1+O(s^{6p})$。
把(AY4)写成留数，核
$\tau^{-(2p+5)}$与$s^{-p}\tau^{-(p+5)}$之比即为$(s/\tau)^p$；
乘$\eta$后误差没有留数。因此完整变参准确给
$$
 [\tau^{2p+4}]\frac{\eta}{d\tau}
    =[s^{p-1}]\,x^{h+3}f_\varepsilon(P(s))\ell'(s).             \tag{AY5}
$$
这一步消掉了实际的第五幂变参单位，未将它先设为一。

### 42.4 全局全纯Cartier标量及固定补偿

逐项多项式除法给
$$
 x^3f_\varepsilon=f_{\varepsilon x^3}^{\rm can}+A_1+X_3,
 \qquad
 f_{\varepsilon x^3}^{\rm can}
       =-\sum_T\varepsilon_Tx_T^3K_T .
$$
每个规范$K_T\omega$由真实素于$p$的Miller对数微分给出。
在当前全分裂位，各外权属于$\mathbb F_p$，故Cartier固定该完整规范列，
而$C\omega=a\omega$。因此
$$
 C(x^3\eta)=x^3\eta+(a-1)(A_1+X_3)\omega.                      \tag{AY6}
$$
不能对未运输到同一全分裂位的个别权擅自使用这个固定性。

由于每个$x_T^h=1$，
$(x^h-1)x^3\eta$在全部原$T$的极严格相消，
在$O$至多有$p-1$阶极且无留数，所以其Cartier像全纯。
在$O$评价并用(AY4)–(AY6)，得到
$$
 \boxed{\quad
 C\big((x^h-1)x^3\eta\big)
   =\{\mathcal N_p^{(5)}
        -(a-1)(A_1+X_3)\}\omega .
 \quad}                                                       \tag{AY7}
$$
原输入本身甚至是显式多项式：
$$
 (x^h-1)x^3f_\varepsilon
       =\sum_{k=0}^{n-1}A_{k+1}x^{3(n-k)}.                     \tag{AY8}
$$
这是在每个原标记上作差商并利用$x_T^h=1$的结果；
$A_{j+n}=A_j$使所有负幂抵消，常数也准确抵消。
对每一项，
$C(x^{3(n-k)}\omega)$的$\omega$系数为
$$
 [x^{p-1}]x^{3(n-k)}(x^3+1)^h=\binom{3n}{n+k}.
$$
因此整个曲率等于
$$
 \boxed{\quad
 \mathcal N_p^{(5)}
  =(a-1)(A_1+X_3)+
       \sum_{k=0}^{n-1}\binom{3n}{n+k}A_{k+1}.
 \quad}                                                       \tag{AY9}
$$
固定补偿$A_1+X_3$不得丢掉。
(AY7)给一个真实全局一维Hodge投影，不含未知Igusa换参项；
原完整坏条件是否强迫(AY9)为零仍需另证。

## 43. 原逆平方根母量的惰性低窗和真正权三的驯源

**已证明。**

沿R1073 §§39–41，$E:y^2=x^3+1$，$D=(dx/(2y))^{-1}d$，$\omega=dx/(2y)$。固定原标记 $T$、$\rho(T)$、$\lambda_T^2=x_T$ 及一个包含全部这些数据的固定正规域 $\mathscr M$。取好惰性 $p=6n-1>211$，在选定未分歧位以 $\gamma$ 表示算术 Frobenius；它在剩余域中取 $p$ 次幂。记 $h=(p-1)/2$，并取任一正整数 $r$ 使 $\gamma^{2r}=1$。置 $e=2r,d=p^e$。不假设各原标记在 $\mathbf F_{p^2}$。

写 $\nu=-\sum_T\rho(T)\kappa_T=f_\rho(x)\omega$。由(AX9)，$\nu$ 在 $O$ 正则并且 $(\nu/\omega)(O)=0$。真双覆盖的 $O_+$ 支取 $t=\tau=x^{-1/2}$，使 $(\omega/dt)(O_+)=1$。由(AX12)，此处的完整算术母量准确满足
$$
  (\mathcal N'_p)^{p^{e-1}}
       =[t^{2d-2}]\nu/dt
       =\operatorname{Res}_{O_+}x^d\,t\nu.                 \tag{AZ1}
$$
以下压下的只是其读取阶数。仍使用整个原Galois和与同一物理参数。

### 43.1 原椭圆曲线上的加权Cartier算子

令 $C$ 为绝对Cartier，定义 $T_p(\eta)=C(x^h\eta)$。由于 $t=t^p x^h$，对从原曲线拉回的微分有严格恒等式
$$
  C^j(t\eta)=t\,T_p^j(\eta).                               \tag{AZ2}
$$
绝对Cartier与可分拉回相容。并且 $T_p\omega=0$。事实上令 $d_i=\binom{-1/2}{i}$，则 $Y=-y\sum_{i=0}^{n-1}d_i(x^3)^i$ 的导数为 $-3(2n-1)d_{n-1}x^h$，乘子在所给范围为单位。因此 $x^h\omega$ 是恰当微分。

设 $[u]^*\eta=u^m\eta$ 且 $\eta$ 在 $O$ 正则、在全原标记至多有简单极。$x^h$ 在 $O$ 的极阶为 $p-1$，其 $\mu_6$ 权为 $1-p\equiv2$。若 $m=1,3$，则 $x^h\eta$ 在 $O$ 的权为 $3,5$，故无留数。因其极阶小于 $p$，Cartier 后在 $O$ 正则。其余各处仍只可能有原标记的简单极。新权为 $p^{-1}(m+1-p)\equiv-m-2\bmod6$，因而依次为 $1,3,1,3,\ldots$。

设 $a_{j,T}$ 是 $T_p^j\nu$ 在原标记 $T$ 的留数。由 Cartier 留数公式及 $\bar\lambda_T^{p-1}=\bar x_T^h$，在固定剩余域（此式中省略约化横线）有
$$
 a_{0,T}=\rho(T),\qquad
 a_{j+1,T}=\gamma^{-1}(a_{j,T})\,\frac{\lambda_T}{\gamma^{-1}\lambda_T},
 \qquad
 a_{j,T}=\gamma^{-j}\!\left(\rho(T)\right)\frac{\lambda_T}{\gamma^{-j}\lambda_T}.
                                                               \tag{AZ3}
$$
这个计算在同一个几何标记的局部环中取留数，未把 Frobenius 作用误写成点点恒等。每个符号更换同时改变分子、分母之号，不改变(AZ3)。

### 43.2 固定Frobenius权和低 $2p-2$ 窗

对固定的 $\gamma$ 定义特征零的权 $w_{\gamma,T}=\gamma(\rho(T))\lambda_T/\gamma(\lambda_T)$，以及
$$
  \nu_\gamma=f_\gamma(x)\omega,\qquad
  f_\gamma(x)=\sum_T\frac{w_{\gamma,T}y_T}{x-x_T}.
                                                               \tag{AZ4}
$$
原 $\rho(uT)=u\rho(T)$，$\lambda_{uT}=u^{-1}\lambda_T$，且惰性 $\gamma(u)=u^{-1}$，所以 $w_{\gamma,uT}=u^3 w_{\gamma,T}$。在 $T,-T$ 配对后(AZ4)的留数恰为 $w_{\gamma,T}$，并在 $O$ 正则。它的微分权为三，$\mu_3$ 分组给 $f_\gamma(x)=x^2 R_\gamma(x^3)$。原曲线的全纯微分仅有权一的 $\omega$，故(AZ4)是具有这些留数和权的唯一微分。这一步不引入全纯常数或选择不明的二类积分。

$e-1$ 为奇数，$\gamma^{-(e-1)}=\gamma$，故(AZ3)与唯一性给 $T_p^{e-1}\nu=\nu_\gamma$ 的约化。$T_p^e\nu$ 的留数重新与 $\nu$ 相同，从而有唯一 $k$ 满足 $T_p^e\nu=\nu+k\omega$。对(AZ1)取 $e$ 次Cartier，用(AZ2)得
$$
 (\mathcal N'_p)^{p^{e-1}}
   =\big(\operatorname{Res}_{O_+}xt(\nu+k\omega)\big)^d=k^d
$$
，因为 $xt=t^{-1}$ 且 $\nu(O)=0$。因此 $\mathcal N'_p=k^p$。在 $O_+$ 用 $t$ 算 $T_p\nu_\gamma$ 的常数项，则
$$
 \boxed{\quad
 \mathcal N'_p
   =[t^{p-1}]x^h\nu_\gamma/dt
   =[t^{2p-2}]\nu_\gamma/dt.
 \quad}                                                       \tag{AZ5}
$$
这是原完整母量本身，外面不再附单位、相位或 $p$ 次幂。特别(AZ5)与原先为分裂标记而选的 $r$ 无关。写 $v=t^6$，还可逐项核为
$$
 \mathcal N'_p
   =[v^{\,2n-1}]
     \frac{\sum_T w_{\gamma,T}y_T/(1-x_T^3v)}{\sqrt{1+v}}.   \tag{AZ6}
$$
在任一固定 Frobenius 类处，分子是真正固定的代数有理函数。

### 43.3 原固定权三的真实驯Kummer张量

(AZ4)的全部留数可以由实际驯单位张量实现。取 $m=102$ 杀所有原标记，选真Miller函数 $\varphi_T$ 满足 $\operatorname{div}\varphi_T=m([T]-[O])$。取 $\sum (w_{\gamma,T}/m)\varphi_T$ 的权三投影，在乘法函数群的加法张量中取 $d\log$，其留数与权给回(AZ4)。这里 $w_{\gamma,T}$ 一般是代数系数。即使所得微分在局部下降，也不可把这些分数幂逐个当作底域上的标量Coleman单位。已付通常全 $\Sha$ 坏条件针对原权 $1,p$ 的真实 $\Gamma$ 喷流。(AZ5)提出的必要比较是同一坏条件能否迫此权三驯张量的实际低窗为零，此处尚未推出这个跨权蕴含。

## 44. 普通原Robert测度的真实Miller、Gauss与Fay比较

**已证明的接口，未证明通常全Sha对无穷素数有限。** 取R1067§122同一普通全分裂 $p=6n+1$，$h_0=(p-1)/2=3n$。固定 $E_{17}$、$\theta^6=17$ 的同标签六次运输、原 $E_1:y^2=x^3+1$、$\varepsilon$、$\mathfrak f_0=34\sqrt{-3}$。原通常全Sha坏迫整源条件见R1067 §§105、112.7、122、125。以下是无条件的真实原源等式。记 $D=\omega^{-1}d$、$J=\partial_Z$、$H=D-xJ$，$G=D^{p-2}x$，$\alpha$ 分离、$\beta=\bar\alpha$ 为坐标Frobenius，$a=\alpha\bmod p\ne0,1$。置 $\widetilde T=(T,X_T)$，
$$
 U_j(P,Z)=\sum_T\varepsilon_T F_j((P,Z)-\widetilde T),\qquad
 f=U_1=f_\varepsilon,\quad B=U_2(P,0),\quad B_3^0=U_3(P,0).
$$
这里 $B$ 是固定有理函数；Fay核的一般系数在下文写为 $\mathscr B_j$，以免和 $B$ 混同。$F_1=Z$、$F_2=Z^2-x$、$F_3=Z^3-3xZ-2y$。原中央值 $\sum\varepsilon_TX_T=0$，$f(O)=0$。沿R1073§41(AX12)，$\tau=1/\sqrt x\sim z$、$z=\int\omega$，原完整曲率母量在普通位准确为
$$
 \mathcal N'_p=[\tau^{2p-2}]f(P(\tau))\omega/d\tau .
$$

### 44.1. 在每个实际加性剩余类保住Gauss相位

沿(CO6–7)，$A=\mathfrak f_0\alpha$、$\bar A=\bar{\mathfrak f}_0\beta$。在真实Igusa基中 $D_X=(1+t)\partial_t=h H$，记 $k=1/h$，从 $H^p=aH$ 得 $k^{p-1}\equiv a$。实际的 $R_r=rR_0\in E[\alpha]$、$u_{R_r}=r u_0$；$[r]$ 表示Teich提升。$P_j$ 为formal $1+t=\zeta_p^j$。取(CO6)的完美配对，记 $e_A(P_j,R_r)=\zeta_p^{\ell jr}$，$C=\sum_t\varepsilon_t e_A(T_1,-T_t)$，$c_*=\bar A/(Cp)\in W^\times$。令 $\mu=\sum_U\varepsilon_U\mu_U$，$\mu_U$ 为 $Z((U,X_U)+\operatorname{formal}(1+t))$ 的整Amice分布；其全变换为 $-f$，因为 $\varepsilon_{-U}=-\varepsilon_U$。对每个 $r$ 记 $r_0=-\ell r$、$\mu_r=\mu|_{r_0+p\mathbb Z_p}$。由(CO6)在 $r$ 上尚未求和的原特征零身份，
$$
 \sum_t\varepsilon_t F_j((R_r,X_{R_r})-\widetilde T_t)
 =\frac{C j p}{\bar A^j h^{j-1}}\int x^{j-1}d\mu_r(x),
 \qquad 1\le j\le4 .
$$
这是原primitive驯Gauss及 $\sum_i\zeta^{i(\ell r+x)}$ 正交。$r=0$ 的左端用原群恒等点的规范提升，仍先对驯标记求和使非primitive谱消失。尤其 $\mu_r(1)=c_* f(R_r)$，$\mu_0(1)=\int_{p\mathbb Z_p}x\,d\mu=0$，后两式分别由中央值及 $\sum\varepsilon_T F_2(-\widetilde T)=0$ 给出。

令 $K=-[\ell]pk/(\bar A)$，$c$ 为(CL8)的真实水平竖单位。在单个 $r\ne0$，对 $F_2$ 施真竖移 $-c[r]/p$ 后上式给整的 $2Cp[r]/\bar A$ 倍的 $(K\int\langle x\rangle d\mu_r-c\mu_r(1))/p$。固定非零 $f$ 的零除子次数有界，故所有充分大 $p$ 有一个 $R_r\ne O$ 使 $f(R_r)\bmod p\ne0$。于是 $K\equiv c\equiv u_0$。只略去有限素数。此后只用此真实规范，不将可能非零的 $(K-c)/p$ 擅自设零。

### 44.2. 真实Miller校正，两个Witt位精确相消

对 $r\ne0$ 写 $R=R_r$、$U=\beta^{-1}R\in E[\alpha]$，取 $S=[-\mathfrak f_0]U$。由 $u_{\beta U}=a u_U$ 和固定CM同源 $d$ 的 $u_{dU}=\bar d u_U$，有 $u_S=-k r_0$。令 $J_{p,S}$ 为特征零Miller函数，除子 $p([S]-[O])$，物理 $O$ 主项为 $\tau^{-p}$，所以其整模型约化保此除子。规范的特征零公式为
$$
 J_{p,S}(P)=\Theta_{-S,0}(0,z(P))^p,\qquad
 d\log J_{p,S}=p(m_S-X_S)\omega,\qquad m_S=(y+y_S)/(x-x_S).
$$
幂使其格乘子为一，zeta加法给导式。令 $A_0(\tau)=(1+t(\tau))^{[r_0]}$，$D_0=X_S+k[r_0]/p\in W$。则
$$
 d\log(\tau^pJ_{p,S}/A_0)=p\xi_S,\qquad
 \xi_S=d\log\tau+(m_S-D_0)\omega .
$$
$\xi_S$ 在 $O$ 整。在 $<2p$ 次仅 $p$ 次Frobenius位能留在约化，故 $\tau^p J_{p,S}/A_0=1+\delta_S\tau^p+O(\tau^{2p})$ 模 $p$，$\delta_S=[\tau^{p-1}]\xi_S/d\tau$。可直接在特征零积分后指数化：到 $<2p$ 次，$p\int\xi_S$ 仅 $p$ 次系数可能为单位；其平方在 $2p$ 次以后。

将(CL11)一次式用于 $Z((P,Z)-(S,e))-Z+e=m_S$，得 $(a-D^{p-1})m_S=m_{\beta S}(\operatorname{Fr}P)-G(S)=m_S^p-G(S)$。$d\log\tau=-\tfrac12d\log x$ 为Cartier固定而 $C\omega=a\omega$，$(d\log\tau+m_S\omega)(O)=0$，故
$$
             \delta_S=-G(S)-a\overline{D_0}.
$$
这同时保住 $e_S^p$ 及真实框的Fermat校正。

置 $q(x)=(\langle x\rangle-1)/p$、$Q_r=\int q(x)d\mu_r$。$j=2$ 的未平移式以 $U_2(R,X_R)=2X_R f(R)+B(R)$ 展开，精确为
$$
 \alpha k[r_0] Q_r
   =c_*\left\{\frac{\bar{\mathfrak f}_0}{2}B(R)
       +\left(\bar{\mathfrak f}_0 X_R-
                       \frac{\alpha k[r_0]}p\right)f(R)\right\}.
$$
在 $k^p r_0 Q_r-\delta_S\mu_r(1)$ 中，两个 $k[r_0]/p$ 先在特征零正好相消。剩下的 $\bar{\mathfrak f}_0 X_R+\alpha X_S$ 是整值；严格CM同源式给它等于 $K_{-\mathfrak f_0}(R)-K_\beta(S)$，因为 $\beta S=[-\mathfrak f_0]R$。由(CL11)的真实自然Frobenius，$K_\beta(S)\bmod p=G(S)$。因此
$$
 k^p r_0 Q_r-\delta_S\mu_r(1)=c_* W(R)\pmod p,\qquad
 W=\frac{\bar{\mathfrak f}_0}{2}B+K_{-\mathfrak f_0} f .
$$
已经消去全部Witt与框常数，$W$ 是固定底有理函数。

### 44.3. 全部移动Miller留数只用到固定三挠核

$\mathcal N'_p$ 用 $\mu$ 写作 $-[\tau^{2p}]\tau^2\int(1+t)^x d\mu\,\omega/d\tau$。对于 $x\equiv r_0\ne0$，到所需阶 $(1+t)^x=A_0(1+k^p r_0 q(x)\tau^p+O(\tau^{2p}))$ 模 $p$，由 $t=k\tau+O(\tau^2)$ 得。用上节的 $A_0=\tau^pJ_{p,S}(1-\delta_S\tau^p+O(\tau^{2p}))$，全零位是 $\mu_r(1)\operatorname{Res}_O x^{h_0}J_{p,S}\omega$，它在全局无其它极故为零。$r=0$ 球的两矩均如前为零。于是
$$
 \mathcal N'_p=-c_*\sum_{U\in E[\alpha]^\times}W(U)^p
                         \operatorname{Res}_O\tau J_{p,[-\mathfrak f_0]U}\omega .
$$
写 $d_i=\binom{-1/2}{i}$，$Q_p=-y\sum_{i=0}^{n-1}d_i x^{-3i-2}=G/x^{h_0+1}$，后式由R1073§35.3(AR7)的显式 $G$ 得。$Q_p=\tau+O(\tau^p)$，仅 $R_\pm=(0,\pm1)$ 有极，阶 $h_0-1<p$。因此可以 $Q_p$ 代 $\tau$，按全局留数只用 $R_\pm$。在两盘令 $z_0(x)=\frac12\int_0^x (1+t^3)^{-1/2}dt$。$Q_p\omega=-\tfrac12\sum_i d_i x^{-3i-2}dx$，且 $J_{p,S}(P)/J_{p,S}(R_\pm)=\exp(\mp u_S z_0(x))$ 至所需 $<p$ 次。于是
$$
 \operatorname{Res}_O\tau J_{p,S}\omega
    =\frac12\sum_\pm J_{p,S}(R_\pm)
       \sum_{i<n}d_i[x^{3i+1}]\exp(\mp u_S z_0(x)).
$$
还有准确的特征零Miller互易 $J_{p,[-\mathfrak f_0]U}(T)=H_T(U)^p$，其中 $H_T(U)=\Theta_{T,0}(0,\mathfrak f_0 U)$ 对 $T\in E[\bar{\mathfrak f}_0]$ 为固定椭圆函数。两个中心theta核的比的 $p$ 次相位是 $\exp((T\overline{pS}-pS\bar T)/S_\Lambda)=1$，因为 $pU\in\Lambda$ 而 $\bar{\mathfrak f}_0T=0$；同一配对也证明 $H_T$ 在 $U$ 上格周期。$W$ 奇而 $H_{R_\pm}(-U)=-H_{R_\mp}(U)$，故两项在 $U\mapsto-U$ 后重合，再令 $U\mapsto\beta U$ 以除去 $p$ 次幂。设 $R_*=R_+$，$\mathcal L(g)=\sum_{i<n}d_i[x^{3i+1}]g$，得到
$$
 \mathcal N'_p=-c_*\mathcal L\left(\sum_{U\ne O}
       (W H_{R_*})(U)\exp((\bar{\mathfrak f}_0/a)u_U z_0(x))\right).
$$

### 44.4. 三个完整驯谱和真正的水平移动

简写 $l=\mathfrak f_0$，$d=l\bar l$，$l=-\bar l$。在有限群 $E[l]$ 将 $\varepsilon$ 延为非primitive处零，$X_O=x_O=0$ 是物理Laurent有限部。令 $b=\varepsilon*X$、$b_2=\varepsilon*(X^2-x)$、$c_1=-\varepsilon*x$，星为加性卷积。在每个 $T_0\in E[l]$ 以实际 $z$ 水平平移。$f(T_0+z)=\varepsilon_{T_0}/z+b(T_0)+c_1(T_0)z+O(z^2)$，而 $U_2$ 在这个水平截面中心的值为 $b_2(T_0)$，因 $F_2$ 于共同标记的水平中心有限部为零。从 $K_{-l}=-\zeta(lz)+\bar l Z_{\rm hor}$ 及 $B=U_2-2Z_{\rm hor}f$，得 $W$ 的二极、一次极、常项依序是
$$
 -\varepsilon_{T_0}/l,\qquad -b(T_0)/l,\qquad
                (\bar l/2)b_2(T_0)-c_1(T_0)/l .
$$
$H_{R_*}(T_0+z)=e_l(R_*,T_0)((lz)^{-1}+O(z^2))$，因为 $X_{R_*}=x_{R_*}=0$。故 $WH_{R_*}$ 的三、二、一次极分别为此三量再乘 $e_l(R_*,T_0)/l$。在 $O$ 三个质量都零；也可用 $f=O(\tau^6),\ B=O(\tau^5)$ 直接核 $WH_{R_*}$ 正则。没有其它极。

对 $1\le j\le h_0-2$，(CK5)的质量 $u_U^j$ 对应函数 $a(-a)^j\mathscr B_{j+1}(\alpha P,K_\alpha(P))/(j+1)$ 加常数。这里取严格Kronecker $\mathscr B_m=m![w^{m-1}]\Theta_{T,0}(0,w)$：$m\le h_0-1<p-1$，其普通整性由R295§2的原sigma整性（或短窗积分）给出，且 $O$ 留数准确为 $mV^{m-1}$，所以(CK5)适用。$U$ 处留数 $u_U^j$；其归一常数在全部 $T_0$ 极的和中消失。全局留数定理把 $\sum_Uu_U^j(WH_{R_*})(U)$ 化成 $-a(-a)^j/(j+1)$ 倍这三个全驯主部与 $a^i H^i\mathscr B_{j+1}(T_0,X_{T_0})/i!$ 的配对，$i=2,1,0$。因为 $\alpha T_0=T_0$、$K_\alpha(T_0)\equiv X_{T_0}$，此式使用原点。$T_0=O$ 质量为零，故无需单项求奇值。

沿(CO6)在固定 $l$ 再作真正Fourier，$\mathcal Fg(s)=\sum_Te_l(s,T)g(T)$，配对因 $l$ 纯虚而对称。对非零 $T_0$ 的完整谱，
$$
 H^i\mathscr B_{j+1}(T_0,X_{T_0})
  =\frac{j+1}{i+1}\frac{l^i}{\bar l^{j+1}}
          \sum_s e_l(s,T_0)H^jF_{i+1}(s,X_s).
$$
这是双Taylor系数交换，须先作完整有限和；$s=O$ 在此的质量给 $s+R_*=R_*$ 非primitive，故也消失。对 $X,x$ 本身取物理有限部则 $\mathcal FX=\bar l X$、$\mathcal Fx=-\bar l^2(X^2-x)/2$。后一式由双Taylor (i=0,j=1)及 $HZ=-x$，原点两侧均零；第一式同理。因 $\mathcal F^2g(s)=d g(-s)$，得 $\mathcal F(X^2-x)=-2l x/\bar l$。$e_A(U,T)=e_l(\beta U,T)$ 而 $\beta$ 固定 $E[l]$。须保相位方向：$C$ 定义取 $e_A(T_1,-T_t)$，本段 $\mathcal F$ 取 $e_l(s,+T_t)$，原 $\varepsilon(-1)=-1$，故 $\mathcal F\varepsilon=-C\varepsilon$。于是三种主部的Fourier谱分别为 $+C\varepsilon/l^2$、$+C\bar l\varepsilon X/l^2$、$+C\varepsilon(X^2+x)/2$，一律在 $s+R_*=T$ 读取。

将 $u^j$ 的前系数 $(\bar l/a)^j/j!$ 连同留数插值及Taylor交换，全部 $j$ 只留下 $(-1)^j/j!$，共同尺度 $c_*Ca/\bar l=1$。剩余的三系数在 $s$ 依序是 $+a^2/6,-aX_{s+R_*}/2,+(X_{s+R_*}^2+x_{s+R_*})/2$。于是 $j$ 的全和是准确的水平移动 $s-\exp(H z_0(x))$。$j=0$ 不贡献任何 $[x^{3i+1}]$；所有需用 $j\le h_0-2<p$，没有非整阶乘。置 $P(x)=(x,+\sqrt{1+x^3})$，其实际水平抬升在 $R_*$ 的坐标为
$$
 Z_R(x)=-\tfrac12\int_0^x t(1+t^3)^{-1/2}dt .
$$
$s-\exp(H z_0)=\widetilde T-(P,Z_R)$。$F_1,F_3$ 奇、$F_2$ 偶，故最终
$$
 \mathcal N'_p=-\mathcal L\left(\sum_T\varepsilon_T
  \left\{\tfrac{a^2}{6}F_3+\tfrac{aX_T}{2}F_2+
                        \tfrac{X_T^2+x_T}{2}F_1\right\}
                  ((P,Z_R)-\widetilde T)\right).
$$

### 44.5. 两条完整Fay恒等式真实合成原角色的三条heat函数

对任一权 $w$ 写 $U_{j,w}=\sum_T w_T F_j((P,Z)-\widetilde T)$。整个 $E^\natural$ 上有
$$
 U_{2,\varepsilon X}=Z U_2-\tfrac23U_3,\qquad
 U_{1,\varepsilon(X^2+x)}=(Z^2+x)U_1-ZU_2+\tfrac13 U_3 .
$$
逐个原标记 $T$ 的简单极留数分别是 $2\varepsilon_T X_T(Z-X_T)$、$\varepsilon_T(X_T^2+x_T)$。$O$ 图用 $V=Z+y/x$。$U_1=f=O(\tau^6)$；整条纤维 $U_2(O,V)=\sum\varepsilon_T[(V-X_T)^2-x_T]=0$，因为 $\sum\varepsilon=\sum\varepsilon X=\sum\varepsilon(X^2-x)=0$（中项是原中央值，其它由六次权）。所以 $ZU_2$ 与 $(Z^2+x)U_1$ 在 $O$ 图正则。两差均在整个非平凡 $\mathbb G_a$ 扩张上正则，竖次数小于 $p$。如(CG12)后的证明，若最高竖次数 $d'>0$，最高系数为常数 $c'$，次一系数的粘合差代表 $d' c'$ 倍的非零扩张类，矛盾。因此差确为标量，再由 $\mu_6$ 的非平凡权 $-2$ 消去。得到
$$
 \mathcal N'_p=-\mathcal L\left(\tfrac{(a-1)^2}6 U_3
       +\tfrac{a-1}2 Z_R U_2+\tfrac{Z_R^2+x}2 U_1\right)(P,Z_R).
$$
原 $X_T^2+x_T$ 项在此是实现逐个T留数相等所需的真实补偿。

### 44.6. 由 $\delta$ 盘回到原O盘的首个半窗

由 $DG=ax$，$G(R_\pm)=0$，在全个所需 $<p$ 窗以 $Z_R=-G/a$ 代入上式，且通过 $U_2=2Zf+B,\ U_3=3Z^2f+3ZB+B_3^0$，得到底有理函数
$$
 S=(G^2+x)f/2-(a-1)GB/2+(a-1)^2 B_3^0/6 .
$$
$\mathcal N'_p=2\operatorname{Res}_{R_+}Q_p S\omega$。$S$ 偶而 $Q_p$ 奇，两个 $R_\pm$ 留数相等。在任一原标记，$S$ 留数是 $\varepsilon_T((aZ-(a-1)X_T)^2+x_T)/2=\varepsilon_Tx_T/2$，这里用真实 $G(T)=(1-a)X_T$。因 $x_T^{h_0}=1$，$Q_p(T)x_T=G(T)$；所有驯点留数和由中央值为零。故 $\mathcal N'_p=-\operatorname{Res}_O Q_p S\omega$。在 $O$ 有 $B=O(\tau^5),B_3^0=O(\tau^4)$：水平 $U_j(P(z),\zeta(z))$ 正则且 $\mu_6$ 权 $1-j$，再用Appell和 $f=O(\tau^6)$ 即得。因此项 $xG f,B_3^0 G$ 乘 $x^{-h_0-1}$ 后在 $O$ 无留数。

令 $K_1=G-\tau^{-p}=-a/\tau+O(\tau^5)$，首项由 $d_n=\binom{-1/2}n\equiv a$。在 $Q_pS$ 展开 $G^3,G^2$，所有含 $K_1^2 f$ 或 $K_1 B$ 的后项均无留数。首项为 $\tfrac12\operatorname{Res}_O\tau^{1-2p} f\omega=\mathcal N'_p/2$，另一个是 $\tfrac12\operatorname{Res}_O\tau^{1-p}(3K_1 f-(a-1)B)\omega$。故
$$
 -3\mathcal N'_p=[\tau^{p-2}](3K_1 f-(a-1)B)\,\omega/d\tau .
$$
这里还有一个独立符号核验：$\tau^{1-p}=x^{h_0}$，$x^{h_0}Gf\omega$ 和 $x^{h_0}B\omega$ 的 $O$ 留数都零，因为在各 $T$ 的留数分别为 $\varepsilon_T(1-a)X_T$、$-2\varepsilon_TX_T$，而 $\sum\varepsilon_TX_T=0$。用 $K_1=G-\tau^{-p}$ 展开右边，准确返回 $-3\mathcal N'_p$。因此回原点后的这个恒等式并不增加一个独立的消失条件。

在所需精度，$K_1=-a\zeta(z)$，因为两导数均为 $a x\omega$、首极相等、两者奇；此窗的 $\zeta$ 系数均整（$\tau^{-1}$ 项后只用至 $p-7$，由 $d\zeta=-x\omega$ 直接积分）。用 $z^{-p}$ 替 $\tau^{-p}$，只需 $<p-1$ 的整 $z/\tau$ 系数，被乘项至少六阶，故误差无留数。由 $U_2(P(z),\zeta(z))=2\zeta(z)f+B$，得到同一个原量的两个首窗表达
$$
 \mathcal N'_p=\tfrac13[z^{p-1}]\tau(z)
       \bigl((a+2)\zeta(z) f(P(z))+
                 (a-1)U_2(P(z),\zeta(z))\bigr)
      =a[z^{p-1}]\tau(z)\zeta(z)f(P(z)).
$$
固定的 $\tau(z)\zeta(z)$ 仍不能换为一。后一式也可直接用上述 $\operatorname{Res}_O x^{h_0}G f\omega=0$ 得到。§117(CG13)、§122(CL7)说明 $U_2$ 是原 $\log M$ 的Serre–Tate热导数（取同一个 $\varepsilon$ 分量）。真实Miller、Fourier及Fay比较付清 $\delta$ 盘上三条原heat行的精确组合；尚未证明实际坏类强迫这个完整半窗为零。
