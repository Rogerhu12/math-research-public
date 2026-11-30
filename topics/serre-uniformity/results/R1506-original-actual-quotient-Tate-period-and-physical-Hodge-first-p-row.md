# R1506　原实际商的 Tate 周期与物理 Hodge 首 p 行

日期：2026-11-30；Astra-serre-24b8836b-20261126。**已证明实际商的物理Hodge首p全函数、整node前像及同一Eisenstein整差表达。** 全文纸证。本文沿 R1484 的真实物理周期、R1488/R1491 的整同源与 R1498 的实际靶坐标，计算同一个 ordinary quotient 的物理 Hodge 首 p 项。全部 SS 的极界来自真实同源节点中的整系数，不把 ordinary splitting 延伸成一个 SS 上的整直和。原一般 Ω 的首 p 正则加项及饱和 whole-MW 共链仍保留。

## 1. 同一个物理族、实际分支与等式所在环

保持
$$
 p=6k-1\equiv-1\pmod {12},\quad p>37,\quad
 a=2k,\quad N=k-1,\quad m=(p-1)/2,
$$
$$
 E_0:V^2=U^3+v^2,\quad v^2=-108,\quad
 B=(V+v)/(2v),\ X=1-B,\quad
 \gamma^3=-4v^2,\ U^3=\gamma^3BX .
$$
R1486 的真实常判别式族是
$$
 \mathcal E:y^2=x^3+(3/\gamma)Ux-V/v,\qquad
 \omega_f=dx/(2y),\qquad \Delta=-432.
$$
定义它的整 literal Hasse 提升
$$
 \mathcal H_s=[x^{p-1}]
       \bigl(x^3+(3/\gamma)Ux-V/v\bigr)^m.
$$
其剩余为 $\mathfrak h=(U/\gamma)P(B)$，P 是原首一
Jacobi 多项式，$\deg P=N$、$P(1-B)=-P(B)$。
$\mathcal H_s$ 不是任取的 Hasse lift。

原 connected p-isogeny 满足
$\phi^*\omega_{f,t}=\lambda\omega_{f,s}$。
在原选定 connected marked ordinary component 上，R1498 的实际
残短模型同构为
$$
 x_t=\rho^2x_s^p,\quad y_t=\rho^3y_s^p,\qquad
 \rho^{12}=1,\quad \epsilon=\rho^6=\pm1,\quad
 \overline{\lambda/p}=\rho^{-1}\mathfrak h^{-1}.
 \tag{HTP.1}
$$
记 $\varrho\in W^\times$ 为该残根的唯一 Teichmüller 提升；
所以 $\varrho^{12}=1$、$\varrho^6=\epsilon$。
它不替换整 $v,\gamma$ 或任何实际 CM lift。

先在 ordinary p-adic completion 定义
$$
 \boxed{\quad
 \ell_{\rm phys}=
 \overline{\frac{\varrho(\lambda/p)\mathcal H_s-1}{p}} .
 \quad}                                                        \tag{HTP.2}
$$
分子在该环被 p 整除。下面证明其约化是一个确定的
$\mathbf F_p(B)$ 有理函数，并给真实 node 的整前像。
这不是仅在任一闭点作数值除 p。

## 2. 真实尖周期给实际同源乘子

R1484 的实际族及微分为
$$
 E_u:y^2=x^3-3(1-u)x+(1-u)(2-u),\qquad
 \omega_u=dx/(2y),\quad u=B^{-1},\quad z=1-u .
$$
在 $u=0$ 方程为 $(x-1)^2(x+2)$，且
$$
 \operatorname{Res}_{x=1}\omega_u=\frac1{2\sqrt3}.
$$
本范围 $(3/p)=1$，取同一个 Hensel 平方根；
不把 $2\sqrt3$ 改为任意 Teich 常数。

该 split multiplicative 完成由同一 Tate curve 给出。选定节点支后写
$\omega_u=A(u)\,dT/T$。Tate annulus 的 residue 与
$\partial_u$ 交换，并杀 R1484 (1484.6) 的两个 relative exact
项。因此 A 满足该物理 Picard--Fuchs 方程。其常项是上述实际
residue，方程在特征零的唯一 regular 解遂给
$$
 \omega_u=\frac{F(u)}{2\sqrt3}\,\frac{dT}{T},\qquad
 F=z^{1/6}{}_2F_1(5/6,1/2;1;u),\quad F(0)=1 .
 \tag{HTP.3}
$$
这证明的是同一物理 Tate 微分的完整系数，不是仅比对周期 ODE。

Katz《The Eisenstein Measure and P-Adic Interpolation》§1.3，
printed p.246，明确给出
$\operatorname{Tate}(q^n)/\mu_p=\operatorname{Tate}(q^{np})$，
商从 $\mathbf G_m$ 的 p 次映射诱导。故在实际源、靶的
同一节点支上，
$$
 \lambda_u/p=\sigma_{\rm cusp}\frac{F(u_t)}{F(u)},\qquad
 \sigma_{\rm cusp}\in\{1,-1\}.
 \tag{HTP.4}
$$
$\sigma_{\rm cusp}$ 仅记录实际两个 Tate uniformization 的
inversion；不是一项可变单位。下面取六次幂使它消失。
源、靶同一 $2\sqrt3$ 原尺度已在 (HTP.4) 中抵消。

在 R1486 的真正 Fermat / full-six 标记盖上，
$$
 \omega_f=g\,\omega_u,\qquad
 g=r_s/b,\quad r_s^2=s,\quad b^3=B,\quad s^3=X,\qquad
 g^6=X/B^2 .
$$
这些正是已付的短模型缩放，故整 literal Hasse 同时满足
$$
 \mathcal H_s=g^{1-p}H_p(u),
 \tag{HTP.5}
$$
其中 $H_p$ 是 R1484 的整 cubic coefficient。只在已经有实际
标记的盖上使用 g；六次幂后返回 E0。

若 $\epsilon=-1$，把实际靶同步施 R1498 的物理反号；
若 $\epsilon=1$，不改变靶。记反射后靶坐标
$\mathfrak B,\mathfrak u=1/\mathfrak B$。原未反射靶在第一种
情形的 u 坐标为 $\mathfrak u/(\mathfrak u-1)$。
原周期的 Pfaff 恒等式是
$$
 F\!\left(\frac{u}{u-1}\right)=z^{1/2}F(u)
$$
（两侧在 u0 均取常项一）。连同实际 g 的六次幂，
(HTP.4) 恢复为
$$
 \boxed{\quad
 (\lambda/p)^6=
 \epsilon\,\frac{(1-\mathfrak B)B^2}{\mathfrak B^2X}
          \left(\frac{F(\mathfrak u)}{F(u)}\right)^6 .
 \quad}                                                        \tag{HTP.6}
$$
这是实际靶的等式，不是 $u\mapsto u^p$ 的人为替代。
自然 quadratic twist 及可能的中央 $-1$ 都已同时运输；
$\mu_3$ 与 orientation 不在六次幂中留下额外标量。
此时仍不能删除实际 $\epsilon$。

## 3. 完整首 p 有理式

保持 R1498 的全函数
$$
 S(B)=\frac{R_c(B)}{P(B)(BX)^a}+E_a(B),\qquad
 E_a=\binom{2a}{a}^{-1}
      \sum_{l=1}^{a}\frac{\binom{2a-l}{a}}{l}
                     (X^{-l}-B^{-l}),
$$
及两个不同变量的进位
$$
 C_p^B=\frac{1-B^p-X^p}{p},\qquad
 C_p^u=\frac{z^p-1+u^p}{p}=u^pC_p^B(1/u).
$$
实际靶已由 R1498 付为
$$
 \mathfrak B=B^p+p\beta,\qquad
 \overline\beta=B^p\overline C_p^B+(BX)^pS,
$$
$$
 \mathfrak u=u^p+p\nu,\qquad
 \nu=z^pS(1/u)-\overline C_p^u .
 \tag{HTP.7}
$$
一切模 p 函数在乘 p 前可用任一整 lift 表示，不改变实际
模 $p^2$ 结果。

R1484 的同源整余项记作
$$
 \mathcal B_p=\frac{F(u)/F(u^p)-H_p(u)}p,\qquad
 f=\overline H_p=z^kJ_N,\qquad J_N=u^NP(1/u).
$$
它的全部有限有理表达和 SS 分母是 (1484.24)–(1484.25)；
不是以特征零 Jacobi lift 冒代整 H_p。Taylor 展开给
$$
 \frac{F(\mathfrak u)}{F(u)}
 =H_p^{-1}
 \left[1+p\left\{\nu(f'/f)^p-\overline{\mathcal B}_p/f\right\}\right]
 \pmod {p^2}.
 \tag{HTP.8}
$$
这里 $\overline F'/\overline F=f'/f$，故在 $u^p$ 处的值
恰为 $(f'/f)^p$，不能删除 Frobenius。

六次 Kummer frame 的全部进位是
$$
 \frac{(1-\mathfrak B)B^{2p}}{X^p\mathfrak B^2}
 =1+p\,j_g\pmod {p^2},
$$
$$
 j_g=\frac{\overline C_p^B-\overline\beta}{X^p}
           -\frac{2\overline\beta}{B^p}
     =-\overline C_p^B-(1+X^p)S .
$$
由 (HTP.5)–(HTP.8) 以及
$\varrho^6\epsilon=1$，得到真实 Hodge 首 p 行
$$
 \boxed{\quad
 \ell_{\rm phys}(B)
 =\nu(u)\left(\frac{f'(u)}{f(u)}\right)^p
   -\frac{\overline{\mathcal B}_p(u)}{f(u)}
   -\frac{\overline C_p^B(B)+(1+X^p)S(B)}6,\qquad u=B^{-1}.
 \quad}                                                        \tag{HTP.9}
$$
因六可逆，对 $\varrho\lambda\mathcal H_s/p\equiv1\pmod p$
取六次幂没有丢失其首 p 系数。这个式子先在实际 cusp 展开中
成立；右边是 R1484/R1498 的显式有限有理函数，故在原 ordinary
函数域中成立。原 W 系数的 Frobenius 和 Teich 根只在
(HTP.1)、(HTP.2) 处使用；(HTP.9) 已落在 $\mathbf F_p(B)$。

## 4. 原整同源系数给所有 SS 的单极及真实 node 前像

用 R1488 的实际 strict Cartier p-typ 坐标，在源、靶写
$$
 L_s(S)=S+\frac{\mathcal H_s}pS^p+\cdots,\qquad
 L_t(S)=S+\frac{\mathcal H_t}pS^p+\cdots,
$$
$$
 h(S)=\lambda S+c_p S^p+\cdots .
$$
这里 log 的 p 槽确为字面 $\mathcal H_s/p$，不只与其模 p 同余：对物理 $T=-x/y$，
$$
 [T^{p-1}](\omega_f/dT)=\operatorname{Res}_O T^{-p}\omega_f
 =[x^{p-1}](x^3+a_{\rm fib}x+b_{\rm fib})^m=\mathcal H_s.
$$
因为 $T^{-p}\omega_f=-(x^3+a_{\rm fib}x+b_{\rm fib})^m dx/(2x^p)$，而 x 在 O 的分歧指数为二。R1488 的严格整典型化按原 p-power log 槽定义并保此系数。

h 是实际同源；每个系数在原 fine correspondence 上整。
对 $L_t(h)=\lambda L_s$ 取 $S^p$ 精确得到
$$
 p c_p=\lambda\mathcal H_s-\lambda^p\mathcal H_t .
 \tag{HTP.10}
$$
在 ordinary p-adic completion 中 $\lambda/p$ 为单位，所以
$$
 c_p\equiv(\lambda/p)\mathcal H_s\pmod {p^2}
 \tag{HTP.11}
$$
（被舍项含 $p^{p-1}$，本范围至少 $p^2$）。

现在在任一真实 SS 节点取 R1498/R1023 的同一实际乘子
$$
 R=W[[x,y]]/(xy-p),\qquad y=\lambda,\quad x=p/\lambda .
$$
在 connected 分量 $y=0$ 的整个普通稠密部分，原同源的
特殊纤维是 (HTP.1) 的相对 Frobenius。物理短参数
$T=-x_{\rm fib}/y_{\rm fib}$ 的首式为
$T_t=\rho^{-1}T_s^p$。源、靶的 strict p-typ 改元均一次项一，
所以其 $S^p$ 系数仍是同一常数 $\rho^{-1}$。
这一等式是整个分量上的函数等式，随后由 c_p 的整性延至节点，
不是只给一个闭点的取值。

因此 $\varrho c_p-1$ 属于该分量的素理想 (y)，从而存在唯一
$G\in R$ 使
$$
 \boxed{\quad\varrho c_p-1=yG.\quad}                    \tag{HTP.12}
$$
于 ordinary annulus 代 $y=p/x$，由 (HTP.11) 得
$$
 \boxed{\quad\ell_{\rm phys}=\overline G/x.\quad}        \tag{HTP.13}
$$
所以它在**每个真实 SS 点至多单极**。这个结论包括两个
j0 的原 CM 点及中央 j1728 点；先在真正 prime-to-p fine
盖上证明，再沿 R1486 的有限 étale 标记盖下降。
它不跨 SS 选择 unit-root splitting。

更重要的是，(HTP.12) 给出了这个有极首 p 行的实际整 node
前像 yG。若要与原 Picard/Čech/dualizing 类配对，应运输这个
原系数及节点相对平凡化，不可把 (HTP.13) 自行换成一个
无关的亚纯 lift。G 也可由 R1491 的同一有限 strict-coordinate /
isogeny reader 逐个系数读取；这里没有把一般 Ω 的首 p 项设零。

## 5. 高分母抵消后的真实有限空间与尖值

(HTP.9) 已是 B 的有理函数。B 或 X 在 $Q^-,Q$ 的零阶都是三，
而 (HTP.13) 的原细参数极界只允许一。因此
$\ell_{\rm phys}$ 在这两个点必须 regular。
在其它有限点惟 P 的各简单根可能有一阶极。

在 cusp O，(HTP.6) 与 (HTP.5) 给
$$
 \bigl(\varrho(\lambda/p)\mathcal H_s\bigr)^6
 =\frac{g(\mathfrak u)^6}{g(u)^{6p}}\,
   H_p(u)^6
   \left(\frac{F(\mathfrak u)}{F(u)}\right)^6 ,
 \qquad g(u)^6=-uz .
$$
$\mathfrak u/u^p$ 在同一 Tate cusp 是整单位，
所以右边是 $W[[u]]^\times$，其模 p 为一。
六可逆且已固定原剩余根，故 (HTP.2) 在 O 也 regular。
因此 (HTP.9) 的高次 SS 分母精确抵消成
$$
 \boxed{\quad
 \ell_{\rm phys}(B)=\frac{K_p(B)}{P(B)},\qquad
 K_p\in\mathbf F_p[B],\quad \deg K_p\le N .
 \quad}                                                        \tag{HTP.14}
$$
这给完整有限计算公式：把 (HTP.9) 乘 P 即为 K_p；
其为该次数范围内的多项式由实际 node 和 cusp 界证明，
不从分母外观猜测。原物理反号同步作用使
$\lambda$ 与 $\mathcal H_s$ 同时反号，中央符号不影响
(HTP.2)；故 $\ell_{\rm phys}(1-B)=\ell_{\rm phys}(B)$，
相应 $K_p(1-B)=-K_p(B)$。特别中央 P 根的 apparent
simple pole 也消失。不声称 K_p 或其任一指定系数是单位。

其尖值可保留为一个完全实际的有限常数。
由 $j(u)=-6912z/u^2$，Tate q 的首项为
$q(u)=c_*u^2+\cdots,\ c_*=-1/6912$。
实际 connected quotient 给 $q(\mathfrak u)=q(u)^p$，
所以 $\mathfrak u/u^p$ 的常项的平方是 $c_*^{p-1}$。
因 $(c_*/p)=-1$，而 $\mathfrak u\equiv u^p\pmod p$，
这个实际常项准确为 $-c_*^m$。
从前式得到
$$
 \boxed{\quad
 \ell_{\rm phys}(O)=
 \overline{\frac{-c_*^mH_p(0)^6-1}{6p}}
 =\overline{\frac{H_p(0)-1}{p}}
        -\frac23q_p(2)-\frac14q_p(3),
 \quad}                                                        \tag{HTP.15}
$$
其中 $q_p(n)=(n^{p-1}-1)/p\bmod p$。
这里 $H_p(0)\equiv1\pmod p$，所以每次除 p 都已付整性。
它是本物理 Hodge 行的尖值；不把它同名替换成 R1473
未求的原 Ω reference 常数 $\kappa_0$。

## 5.1 同一 Hodge 行的整 Eisenstein 表达

上式还能压成同一物理族的一个整模形式差。
令 $\mathcal E_{p-1}$ 为 normalized level-one Eisenstein series，
并在原物理 $(\mathcal E,\omega_f)$ 上评价。其 Tate 展开为
$$
 E_{p-1}(q)=1-\frac{2(p-1)}{B_{p-1}}
                    \sum_{n\ge1}\sigma_{p-2}(n)q^n .
$$
这里的 $B_{p-1}$ 是 Bernoulli 数，不是基参数 B。
Bernoulli 递推
$\sum_{j=0}^{p-1}\binom pj B_j=0$ 及
$B_0,\ldots,B_{p-2}\in\mathbf Z_{(p)}$ 直接给
$pB_{p-1}\equiv-1\pmod p$。故
$$
 E_{p-1}(q)\equiv1-2p\Sigma(q)\pmod {p^2},\qquad
 \Sigma(q)=\sum_{n\ge1}\sum_{\substack{d\mid n\\p\nmid d}}d^{-1}q^n.
 \tag{HTP.17}
$$
这个 series 是真正的整 weight $p-1$ 模形式。
例如先在原 prime-to-p fine 层清一个共同 p 分母；若仍需
正次 p 分母，所得整截面的 reduction 有零 q 展开，于同一
几何不可约 special fibre 上必为零，反而可再除 p，矛盾。
这是固定 weight 的 q-expansion argument，不用不同权
divided congruences 的非单射来推结论。
其 mod p 是原 Hasse，故
$$
 \mathcal D_p=\frac{\mathcal H_s-\mathcal E_{p-1,s}}p
 \tag{HTP.18}
$$
是同一 Hodge 格上的整 holomorphic 模形式。原 short 模型
在 $p>3$ 时给 canonical framed Weierstrass coordinates，
所以 $\mathcal H_s$ 自身也是同一 weight 的整多项式截面。

写真正 Tate 判别式
$\Delta(q)=q\prod_{n\ge1}(1-q^n)^{24}$，取常项一的十二次根
$$
 \mathcal R_\Delta(q)=
       \left(\frac{\Delta(q^p)}{\Delta(q)^p}\right)^{1/12}.
$$
完整对数中所有 $p\mid d$ 的项逐项抵消，精确给
$$
 \frac{\log\mathcal R_\Delta}{p}
       =2\sum_{n,d\ge1,\ p\nmid d}\frac{q^{nd}}d .
$$
所以 $\mathcal R_\Delta E_{p-1}\equiv1\pmod {p^2}$，
包括全部 $p$-倍 Fourier 索引，并非只截首 p 项。

若 $\omega_f=A(q)\omega_{\rm Tate}$，原 $\Delta_0=-432$
精确给 $A(q)^{12}=\Delta(q)/\Delta_0$。
由同一 quotient $\lambda/p=\pm A(q^p)/A(q)$ 以及
$\mathcal E_{p-1,s}=A(q)^{1-p}E_{p-1}(q)$，得到
$$
 \left(\varrho\lambda\mathcal E_{p-1,s}/p\right)^{12}
 =\Delta_0^{p-1}
  \left(\mathcal R_\Delta E_{p-1}\right)^{12}
 \equiv\Delta_0^{p-1}\pmod {p^2}.
$$
原剩余根为一，十二可逆；因此没有未定常数或根号，
并得到更短的实际 Hodge 公式
$$
 \boxed{\quad
 \ell_{\rm phys}
   =\frac{q_p(\Delta_0)}{12}
       +\frac{\overline{\mathcal D}_p}{\mathfrak h}
   =\frac{4q_p(2)+3q_p(3)}{12}
       +\frac{\overline{\mathcal D}_p}{\mathfrak h}.
 \quad}                                                        \tag{HTP.19}
$$
这与 (HTP.9) 是同一实际量的两式，不把一个 Eisenstein
同余猜作 quotient 的 Hodge 乘子。

特别 weight $p-1=12g-2$ 的 short-model 单项式都有
$a_{\rm fib}^{1+3s}b_{\rm fib}^{1+2t}$、$s+t=g-1$ 的形式。
沿原物理族代入后，故可唯一写
$$
 \overline{\mathcal D}_p=(U/\gamma)\,D_p^{\rm mod}(B),\qquad
 D_p^{\rm mod}\in\mathbf F_p[B],\
 \deg D_p^{\rm mod}\le N,\
 D_p^{\rm mod}(1-B)=-D_p^{\rm mod}(B).
$$
于是 (HTP.14) 的完整小多项式有独立的实际整来源
$$
 \boxed{\quad K_p=
 \frac{4q_p(2)+3q_p(3)}{12}P+D_p^{\rm mod}.\quad}        \tag{HTP.20}
$$
既没有任取 Hasse lift，也不需要将一项 SS 主部任意插值。
(HTP.19) 不断言该模形式差非零，更不把它当成原 whole-MW
period ideal 中已有的任意可达方向。

作为尺度核验，Tate 尖处
$\mathcal H_{\rm Tate}(0)=(2\sqrt3)^{1-p}H_p(0)$。
将它代入 (HTP.19) 正好恢复 (HTP.15)；
两个原节点常数和 $-432$ 的 Fermat quotient 均已计入。

## 6. 接回原输入时仍保留的真正项

以下 T 指已经完成原底域 / Weil 标记运输后的实际靶系数；若原记号另含算术 Frobenius，必须先将该作用写入 T，不在此删除。对于**已给定的整**物理 Hodge 截面
$T(B)\omega_f^r$，actual target 的首 p 运输由 R1498 的
$B_t=Y^p+p\beta_\epsilon$ 和 (HTP.2) 完全给出：
$$
 \varrho^r\mathcal H_s^r p^{-r}
          \phi^*\bigl(T(B_t)\omega_{f,t}^{\,r}\bigr)
 =
 \left\{
 T(Y^p)+p\bigl(\beta_\epsilon T'(Y^p)
                  +r\,\ell_{\rm phys}T(Y^p)\bigr)
 \right\}\omega_{f,s}^{\,r}\pmod {p^2}.
 \tag{HTP.16}
$$
上式在 ordinary 环内解释；跨节点使用 (HTP.12) 及
R1498 的真实坐标前像。对于只知剩余 $T_0$ 的一般实际
截面，若整源为 $\widetilde T_0+pT_1$，右边还必须保留
$pT_1(Y^p)$。本文没有把 T1 选为零。

因此本文确实把原固定 Frobenius-lift 周期余项改成了实际商的
整 Hodge 首 p 读数，并付其所有 SS 极及原 node 前像。
但它不把 actual Ω 的附加全局 holomorphic / principal-parts
gluing、CM twister、connected-line contraction 或饱和
I/pI 的共同零问题自动消去。下一步必须将 (HTP.12)、(HTP.16)
放入原 fixed-P 全 Picard 类，而非只替换一个 special-fibre系数。

### 原来源

- R1484 的 (1484.6)、实际节点 residue、完整周期及 Dwork 有限
  $p^2$ 余项；R1486 的整物理族、Fermat / full-six 标记与缩放。
- R1488 的严格整 p-typification 与实际同源系数；
  R1491 的同一十二次根、$\lambda$、真实两行与有限精度。
- R1498 的实际 Miller 共链、fine node、全相位、(MC.19)–(MC.22)。
- N. Katz, “The Eisenstein Measure and P-Adic Interpolation,”
  American Journal of Mathematics 99 (1977), §1.3, printed pp.245–246,
  especially the Tate quotient and (1.3.1)–(1.3.2), as well as §1.2 and §2.4 (2.4.8) for the actual q-expansion and integral congruences:
  [Katz 原文](https://web.math.princeton.edu/~nmk/old/eismeasure.pdf)。
  这里亲读原作者 PDF；Tate quotient 使用其实际同源方向，
  物理 $1/(2\sqrt3)$ 与 F 的归一则由 §2 单独证明。
