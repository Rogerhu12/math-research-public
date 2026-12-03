# R1852：原四标记的 Hasse 反元与完整三行的同一超奇留数

2026-12-04，Astra-serre-c6b3cebf-20261204。沿 R1825 的原同指标分母分支，$p>37,\ p=12m+11,\ q=p^2,\ n=(p-1)/2$。每个 $c=3,9,21,231$ 分别对应自己的 $d=19,43,67,163$、实际惯性假设和有向平方分支。记 $b=\bar c$、$a=c^2-1$，原真实点为 $Q=(\bar a,y_Q)\in E_0(\mathbf F_p)$，其中
$$
 E_0:y^2=x^3+1,\qquad \omega=\frac{dx}{2y},\qquad
 D=\frac d{dz}=2y\partial_x+3x^2\partial_y.
$$
四个必要条件不是同一个 $p$ 必须同时满足。这里把每一原三行的完整 $L+E$ 合并到至多 $p-1$ 个 Hasse 几何点、至多 $p+1$ 阶极部；尚未证明这个指定总迹非零。

## 1. 真实 CM 标记上的 Hasse 方程

在 $E_0$ 上取族
$$
 V^2=F_x(u)=u^3-3xu+2y,\qquad
 H(x,y)=[u^{p-1}]F_x(u)^n .
$$
该族的判别式为 $-1728$，$j=-1728x^3$。各 $j(Q)=-(12a)^3$ 正是对应判别式 $-d$ 的有理 CM 不变量。原 $p$ 在该 CM 域惰性，所以这些实际好约化点各自满足 $H(Q)=0$。本条 $H$ 是这个族的 Hasse 多项式；四次曲线的原函数另记
$$
      H_4=(1-3Y^2+3Y^4)^{-1/2},\quad H_4(0)=1.
$$

赋予 $x,y$ 权 $2,3$，$H$ 的每项权为 $n$，故仅在 $O_{E_0}$ 可有极。用不变切参数的首项
$x\sim z^{-2},y\sim-z^{-3}$，并令 $u=z^{-1}u'$，首多项式为 $(u'-2)(u'+1)^2$。$(u'+1)^{p-1}$ 的系数交错，直接抽取给
$$
                       H\sim(-3)^n z^{-n}.                      \tag{1}
$$
这里只用一阶整切参数，不先把非整椭圆对数的高槽约化。

因 $n=-1/2$ 于特征 $p$，有多项式恒等
$$
 (D^2+x/4)F_x^n
  =\partial_u\left[
       \left(-\frac{xu^4}2-\frac{3x^2u^2}2+2xyu-6\right)
                 F_x^{n-1}\right].                             \tag{2}
$$
用 $DF_x=6(x^2-yu)$、$D^2F_x=6(4xy-3x^2u)$ 直接展开即可验证。右边的 $u^{p-1}$ 槽为零，故
$$
                           D^2H=-xH/4.                         \tag{3}
$$
若有限零点有重数 $2\le r<p$，左边 $r-2$ 阶首项非零，右边至少 $r$ 阶，矛盾。总极阶 $n<p$ 又排掉更大重数，所以全部有限 Hasse 零皆单。

写 $T=x^3$，则 $H=xyh(T)$、$\deg h=m$，且
$$
 U(T):=DH=(5T+2)h+6T(T+1)h',\qquad U'=-h/24.                     \tag{4}
$$
原 R1836 的 $P_p(T)$ 满足同一个一阶算子
$(5T+2)P_p+6T(T+1)P_p'=2$。在每个真实标记，
$U(a^3)\ne0$。

## 2. Cartier 反元与同一个原 $W$

在任一 Hasse 零以 $H$ 为参数，
$\omega/H^2=dH/(H^2DH)$。由 (3)，$1/DH$ 在该点没有一次项，所以双极无留数。Cartier 像没有有限极；在 $O_{E_0}$，(1) 给原微分首阶 $p-1$、首系数 $(-3)^{-2n}=1$。因此
$$
                         \mathcal C(\omega/H^2)=\omega.         \tag{5}
$$
沿 R1836 的同一个
$$
 W=D^{p-2}x,\qquad DW=-B,\qquad
 B=\binom{(p-1)/2}{(p-2)/3}\ne0 .
$$
用已有真参数 $P$ 满足 $dP=\omega$，有
$-D^{p-1}f=(\mathcal C(f\omega)/\omega)^p$。于是
$D^{p-1}H^{-2}=-1$，并且
$$
       K(T)=H\left\{D^{p-2}(H^{-2})-W/B\right\}^{1/p}             \tag{6}
$$
是真有理函数。

在 Hasse 零 $Q_0$ 的不变切参数中，$D^{p-2}H^{-2}$ 的首极为
$(DH(Q_0))^{-2}z^{-p}$，因为
$(-1)^{p-2}(p-1)!=1$。取真 $p$ 根再乘 $H$，全部有限点正则。在 $O_{E_0}$，第一项至少一阶消失，$-W/B$ 恰有 $p$ 极，故 $K$ 的极阶恰为 $n+1$。按 $\mu_6$ 的权，根号内权为 $-1$，取 $p$ 根后权为一，再乘 $H$ 得不变。因此 $K$ 为 $T=x^3$ 的多项式，次数恰 $m+1$。所有几何 Hasse 零都满足
$$
                  K(T(Q_0))^p=U(T(Q_0))^{p-2}.                 \tag{7}
$$
在原 $\mathbf F_p$ 标记上即 $K(a^3)U(a^3)=1$。这确是实际单位，但还没有把原 $J_p(b^2)$ 识别为它的非零倍数。原 $J_p$ 的降次用了 $b^p=b$；不能把该数值降次后的多项式作几何微分而不支付 Frobenius 折回。

## 3. 模尖参数与原三行所需的整窗口

定义
$$
                   P_{\rm ss}=-D^{p-2}(H^{-2}),\qquad
                   dP_{\rm ss}=\omega.                         \tag{8}
$$
其极仅在 Hasse 零，每处恰 $p$ 阶；在 $O_{E_0}$ 为简单零。引入模尖变量 $t$，令 $s=t^6$，标准 $E_4,E_6,\Delta$ 均在变量 $s$ 展开。置
$$
 f(t)=t\prod_{\nu\ge1}(1-t^{6\nu})^4,\quad f^6=\Delta(s),\quad
 \xi^2=-3,\quad\kappa=2\xi.
$$
$E_4^3-E_6^2=1728\Delta$ 与 Ramanujan 微分式给精确参数化
$$
 x=-\frac{E_4}{12f^2},\qquad
 y=\frac{E_6}{24\xi f^3},\qquad
 \omega=\kappa f\,d\log t.                                      \tag{9}
$$
取 $Y=(x+1)^{-1/2}\sim\kappa t$，与原有向尖和 $y\sim-z^{-3}$ 相容。提出 $f^{-n}$ 后，族的短方程为
$V^2=u^3+E_4u/4+E_6/(12\xi)$，它是标准 Tate 短方程
$V_0^2=u_0^3-E_4u_0/48+E_6/864$ 在 $\lambda^2=\kappa$ 下的尺度变换。Tate 的标准 Hasse 值为一；按 $[u^{2n}]F^n$ 的尺度，故
$$
                    H=\kappa^n f^{-n},\qquad
                    H^{-2}\omega=(\kappa f)^p\,d\log t.          \tag{10}
$$
第二式用 $\kappa^{2(p-1)}=1$。Tate Hasse 值亦可由正式乘法群上 Cartier 固定标准微分直接得到，见 Katz §2.0。

原 LT 剩余坐标 $X$ 满足 $dX=\omega$。利用
$(p-2)!=1,(p-1)!=-1$ 和 (5)，逐个 $X$-系数可得
$$
 P_{\rm ss}
 =X-\left\{\frac{\mathcal C(XH^{-2}\omega)}{\omega}\right\}^p,
 \qquad
 \frac{\mathcal C(XH^{-2}\omega)}{\omega}
   =\sum_{j\ge0}([t^{pj}]X(t))^{1/p}t^j.                         \tag{11}
$$
这里 $X(t)$ 本身整。只在次数小于 $q$ 时于特征零使用
$X=z+O(t^q)$，不先约化椭圆对数的非整 $q$ 槽。
$f(t)=\sum a_jt^j$ 是标准 CM 本征形式 $\eta(6\tau)^4$，
$t=e^{2\pi i\tau}$。原 $p\equiv-1\pmod6$ 使
$a_p=0$，而 $a_{pj}=a_pa_j=0$ 对 $0<j<p$ 成立。因此这些槽的
$[t^{pj}]X=\kappa a_{pj}/(pj)$ 在特征零字面为零。$q$ 槽只读 $X$ 自身的真实整系数，得到
$$
        P_{\rm ss}=X+\lambda_pX^q+O(X^{q+p}),
                         \qquad\lambda_p\in\mathbf F_p.         \tag{12}
$$
$\lambda_p$ 在基域是因为 $P_{\rm ss},X$ 都定义于 $\mathbf F_p$。

原四次曲线 $\mathcal E'$ 到 $E_0$ 的二同源为
$x=Y^{-2}-1,y=-Y^{-3}/H_4$，并有 $\omega=H_4dY$。原 R1836 的
$P_{\rm orig}=H_4^qS$ 满足
$P_{\rm orig}=X+O(X^{q+2p})$。置
$$
                   S_{\rm ss}=H_4^{-q}P_{\rm ss}.
$$
换 $H_4$ 号同时使 $P_{\rm ss}$ 反号，所以 $S_{\rm ss}\in\mathbf F_p(Y)$。由 (12)，
$$
                   S_{\rm ss}-S
                     =\lambda_pY^q+O(Y^{q+p}).                 \tag{13}
$$
R1825 的原 $i=2,3,4$ 高留数对 $\lambda_pY^q$ 的变差为
$-\lambda_p i f_i(b)$，被各自原 $\Delta_i$ 严格消掉。其余误差没有所需留数。低 $E$ 只读原 $J(S)$ 至 $5p-2<q$，也不受 (13) 影响。故可以在完整纯三行中用 $S_{\rm ss}$，但没有替换原 $t_b$、$S(1/b)$、$H_*$ 或其它未校准单行。

(11) 还给全部阶的模尖恒等
$$
 P_{\rm ss}(t)
  =X(t)-\sum_{j\ge0}[t^{pj}]X(t)t^{pj}
  =\kappa\theta_t^{p-2}f(t)
  =\kappa\sum_{p\nmid j}\frac{a_j}{j}t^j,
 \qquad\theta_t=t\frac d{dt}.                                    \tag{14}
$$
最后一式只在 $p\nmid j$ 时除 $j$。

## 4. 全部高项的两次同一常数投影

以下 $P=P_{\rm ss}$、$\eta_b=d\log(1-bY)=v_b\omega$。置
$$
 r_2=b^2,\quad r_3=3b-2b^3,\quad r_4=2b^2-b^4,\quad
 s_b=(3-2b^2)/4.
$$
定义替代后的高项
$$
 \mathcal L_i^{\rm ss}(b)
    =\frac1{i-1}\operatorname{Res}_O
           Y^{-q}S_{\rm ss}^{\,1-i}\eta_b,\qquad i=2,3,4,
$$
$O$ 是有向 $Y=0,H_4=1$ 点。$H_4^q=1+O(Y^{2q})$，在这些留数中可用 $P$ 替代 $S_{\rm ss}$。因 $dP=\omega,dY^{-q}=0$，逐次分部且保留 $(i-1)!$，原三行的整个高组合为
$$
 D_L(b)=\operatorname{Res}_O Y^{-q}\mathcal R_b\,d\log P,
$$
其中
$$
 \mathcal R_b=
 \frac{D^2v_b-r_4D^2v_1}{6}
       -\frac b4(Dv_b-r_3Dv_1)+s_b(v_b-r_2v_1).                 \tag{15}
$$

在 $\mathcal E'$ 的函数域中，$dP\ne0$ 使 $P$ 为 $p$-基。若
$g=\sum_{j=0}^{p-1}u_j^pP^j$，定义 $\Pi(g)=u_0$。有
$$
 \Pi(g)=\left(\sum_{k=0}^{p-1}
                    \frac{(-P)^k}{k!}D^kg\right)^{1/p},
 \qquad
 \mathcal C(g\,d\log P)=\Pi(g)\,d\log P.                           \tag{16}
$$
第一式对各 $P^j$ 是二项式恒等；第二式因为
$P^j d\log P$ 在 $1\le j<p$ 恰当。连续两次绝对 Cartier 后，$O$ 与 $b$ 的剩余值在 $\mathbf F_p$，故原留数为
$$
       D_L(b)=\operatorname{Res}_O
                    Y^{-1}\Pi^2(\mathcal R_b)d\log P .
$$
$\Pi^2(\mathcal R_b)$ 在两个 $Y=0$ 点均正则。因 $P/Y=1+O(Y^2)$，可乘这个单位而不改至多双极的留数。再乘 $(1+H_4)/2$，在 $O$ 为 $1+O(Y^2)$，在另一原点为 $O(Y^2)$，得到
$$
 D_L(b)=-\sum_{T\ {\rm above}\ H=0}
  \operatorname{Res}_T
       \frac{1+H_4}{2Y^2}\Pi^2(\mathcal R_b)\omega.               \tag{17}
$$

确实 $v_b$ 的极只在 $Y=1/b$ 和 $Y=\infty$，它们映到实际
$x=a$ 或 $x=-1$；参考项映到 $x=0$ 或 $-1$，全为 Hasse 零。
$\mathcal R_b$ 至多三阶极。$P$ 只在 Hasse 零有 $p$ 极。
若 $g$ 只在那里有至多 $r\ge1$ 阶极，则 $D^kg$ 至多 $r+k$ 阶，(16) 给
$$
 \operatorname{poleord}\Pi(g)
 \le\left\lfloor\frac{(p+1)(p-1)+r}{p}\right\rfloor
   =p+\left\lfloor\frac{r-1}{p}\right\rfloor .
$$
$r=3$ 与随后 $r=p$ 均给上界 $p$。$H_4$ 的简单极只在
$x^2-x+1=0$ 的二挠点，也在 Hasse 除子内。因二同源 étale，该除子的拉回至多有 $2n=p-1$ 个点。

还有一条同一高项的精确 Fourier 读法：
$$
 \mathcal L_i^{\rm ss}(b)
    =\frac{\kappa^{-2q}}{i-1}
        [t^{2q}]P(t)^{q+1-i}\theta_t\log(1-bY(t)).               \tag{18}
$$
这里 $\theta\log W$ 指 $(\theta W)/W$，不约化有分母的对数。
证明是在常数项中乘
$(PY/(\kappa^2t^2))^q=1+O(t^{2q})$；
原被乘式的最低阶为 $-q-(i-1)+1$，故误差不能贡献常数。
这支付了 $Y$ 到模尖变量的实际单位。

## 5. 有限对数的全部低项进入同一投影

令
$$
 w=1/b,\qquad \ell_p(Z)=\sum_{k=1}^{p-1}Z^k/k,\qquad
 G_b=\ell_p(w/Y).
$$
在 $\mathbf P^1_Y$ 上有精确恒等
$$
             E_b^{\rm ss}\,d\log Y
                  =\mathcal C(G_b\,d\log S_{\rm ss}).            \tag{19}
$$
此处 $E_b^{\rm ss}$ 是在有理函数 $S_{\rm ss}$ 上施原 R1825 全部 $p$-基换标所得的函数，低窗与原 $E_b$ 相同；不宣称两者全局相等。

为证，直接将 $S_{\rm ss}'/S_{\rm ss}$ 作对数导数分式分解。非零有限零极 $\alpha$ 的权为整数
$m_\alpha=\operatorname{ord}_\alpha S_{\rm ss}$。在
$S_{\rm ss}^{p-1}S_{\rm ss}'-Y^{p-1}(S_{\rm ss}')^p$
的 $Y^{k-1}$ 分量中，$1\le k<p$，第二项不贡献；先除
$S_{\rm ss}^p$，再用
$(Y-\alpha)^{-1}=(Y-\alpha)^{p-1}/(Y-\alpha)^p$，得
$$
 \frac{F_k}{S_{\rm ss}}
    =\sum_\alpha
       \frac{m_\alpha\alpha^{1-k/p}}{k(Y-\alpha)}.
$$
$\alpha=0$ 没有贡献。乘 $w^k$ 相加（$w\in\mathbf F_p$）即得
$$
 E_b^{\rm ss}
    =\sum_{\alpha\ne0}
          \frac{m_\alpha\alpha}{Y-\alpha}
                       \ell_p(w/\alpha)^{1/p}.                 \tag{20}
$$
这保留所有根、碰撞和整数重数；例如 $\alpha=w$ 的权由
$\ell_p(1)=0$ 自动处理。

$G_b\,d\log S_{\rm ss}$ 在零点至多 $p$ 阶极，Cartier 后至多简单极；在非零 $\alpha$ 的留数为
$m_\alpha\ell_p(w/\alpha)^{1/p}$，与 (20) 乘 $d\log Y$ 相同。Hasse 除子上 $P$ 恰有 $p$ 极，$H_4^{-q}$ 的任何阶均被 $q$ 除，故 $S_{\rm ss}$ 的全部这些零极阶皆被 $p$ 除；降到四个二分歧点时的因子二不影响此断言。它的所有极也都在此除子，包括 $Y=\infty$ 映到的 $x=-1$。无穷处 $G_b$ 为零，$d\log S_{\rm ss}$ 至多简单极，所以 (19) 右边正则；左边的分式和也正则。剩余零点留数由总留数确定。$\mathbf P^1$ 没有全纯微分，因此没有漏掉全纯或多项式余项。

拉回 $\mathcal E'$，$d\log S_{\rm ss}=d\log P$，所以
$$
                      E_b^{\rm ss}=\frac{YH_4}{P}\Pi(G_b).       \tag{21}
$$
$\Pi(G_b)$ 在两个 $Y=0$ 点正则：以其简单零 $P$ 为参数，
$G_b$ 的指数至少 $1-p$，其中的 $p$ 倍指数没有负数。
在 Hasse 零处，$G_b$ 及全部 $D^kG_b$ 正则，$P^k$ 极阶至多
$pk$，由 (16) 得 $\Pi(G_b)$ 极阶至多 $p-1$，且不添其它极。

对 $i=2,3,4$ 置 $T_i(Y)=1-(i+1)Y^2/2$。由
$P/Y=1+Y^2/2+O(Y^4)$、$P=X+O(X^q)$，真正的低系数为
$$
 [X^{i-1}]E_bv_b
    =\operatorname{Res}_O
       Y^{-i}T_i(Y)H_4v_b\,\Pi(G_b)\omega.                       \tag{22}
$$
这是 $X^{-i}(Y/P)$ 的低展开；原极阶至多四，删去 $O(Y^4)$ 不改留数。

## 6. 完整原三行的一份总迹

定义同一个定向权重
$$
 J_+(Y,H_4)=\frac{1+H_4(1-3Y^2/2)}2,\qquad
 \gamma_2=s_b,\quad\gamma_3=-b/2,\quad\gamma_4=1.
$$
它在有向原点为 $1+O(Y^4)$，在另一原点为 $O(Y^4)$，在无穷正则；所以可同时用于 (17)、(22)。原 R1825 的整个标量准确是
$$
 \boxed{\displaystyle
 D_p(b)=-\sum_{T\ {\rm above}\ H=0}\operatorname{Res}_T J_+
 \left[
    \frac{\Pi^2(\mathcal R_b)}{Y^2}
     +\sum_{i=2}^{4}\frac{\gamma_iT_i(Y)}{Y^i}
       \{H_4v_b\Pi(G_b)-r_iH_4v_1\Pi(G_1)\}
 \right]\omega .}                                               \tag{23}
$$
内层加号是原 $K_i=\Delta_i(L_{q+i-1}+E_i)$；源减去 $r_i$ 倍同一个参考 $1$，外负号仅来自全局留数定理。
$H_4v_b=-b/(1-bY)$ 只有真实标记的简单极，且在无穷正则；
$Y^{-i}T_i$ 在无穷也正则。所有标记和参考都在上述真正 Hasse 除子上，原好素数条件排除与四分歧点的碰撞。

(23) 中每个点至多需要 $p+1$ 阶极部，支撑至多 $p-1$ 个几何点。不再残留原近 $2p^2$ 个活动根的迹、独立未付的有限对数低槽或任意全纯常数。所有投影、单位及高槽都由原数据给定。它仍是一个必须实际求值的总和；某个 Hasse 逆元或某个单项留数非零，不说明 (23) 非零。

原关系仍为
$D_p(b)=b^2(b^2-1)J_p(b^2)$，各原完幂输入分别需要自己的
$J_p(c^2)=0$。本条仅覆盖原 $r=p$ 分支，并未代表独立 $(r,p)$ 或所有变化曲线。下一步须在这份完整固定总迹上排除各指定零值。

来源：[R1825](R1825-original-nonlinear-marked-Cartier-elimination-and-four-branch-residues.md)、[R1836](R1836-original-global-square-Frobenius-and-common-CM-primitive.md)、[R1844](R1844-original-real-marked-Frobenius-translation-and-final-slot.md)、[R1845](R1845-original-complete-three-row-root-kernel-and-collisions.md)。外部 primary：Katz, *p-adic properties of modular schemes and modular forms*, §2.0，[原文](https://web.math.princeton.edu/~nmk/old/padicpropMFMS.pdf)；Berndt–Kim–Williams, *Euler products in Ramanujan's Lost Notebook*, $\eta(6\tau)^4$ 的 Euler 乘积及 $y^2=x^3+1$，*IJNT* 9 (2013), 1313–1349，[作者刊本](https://people.math.carleton.ca/~williams/papers/pdf/348.pdf)，DOI [10.1142/S1793042113500292](https://doi.org/10.1142/S1793042113500292)。
