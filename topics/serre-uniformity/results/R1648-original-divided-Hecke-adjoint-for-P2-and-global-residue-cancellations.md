# R1648　原除 p Hecke 母对 P2 和全偏置的伴随留数及两项全域消去

2026-12-01。沿 R1646 取 \(p=6k-1\equiv11\bmod12,\ p>37,\ n=k-1,\ a=2k,\ B=b^3,\ X=s^3=1-B,\ Z=BX\)。记 \(P_0=P(0)=-A_1,\ h=bsP,\ \omega_F=dB/(bs)^2=\kappa_F e^2dR/R,\ e=\eta^2,\ R=q^{1/6}\)。尖常数为 \(\kappa_F=-3/r_\infty=36d_\infty^2,\ d_\infty^2=-1/(12r_\infty),\ d_\infty^{12}=(-432)^{-1}\)。底曲线导子 \(D_F=d/\omega_F\)。本文的测试记为 \(d(B)\)，与 \(d_\infty\) 有别。全部证明用原系数环与纸面留数。

取原 \(A=XP,\ g=-2(2B-1)P+6ZP',\ \Sigma=\{A=0\}\)，\(w(0)=0,\ w'=-B^aP^2/3\)，\(D_*=\operatorname{rem}_A(gw^p/B)\)。对 \(\deg d\le n\) 的素域测试定义
\[
 L=\operatorname{rem}_A(d/g),\quad t=sP,\quad F=L/t,\qquad
 {\cal B}_*(d)=-P_0\sum_{\beta\in\Sigma}
                 \frac{D_*(\beta)d(\beta)}{g(\beta)A'(\beta)} .
\]
余式用 \(g\) 在全部节点的逆元，非任取插值。下面将 R1646 的整权除 \(p\) 形式直接施于此伴随，再用原有界原函数证明新出现的 Hodge 项与靶导数项在无穷的留数各自为零。最终输出保留内点的 Frobenius 权及 \(B=1\) 项。

**实际输入。** 取 \(H=X^aP/P_0,\ r=[H^{-3}]_{<k}+u_1B^k+u_2B^{k+1},\ \ell_r(d)=[B^a]rX^{a-1}d\)。R1589.(6) 说明原 P3 是所有 \(\deg d\le n\) 上 \(\ell_r(d)=\chi{\cal B}_*(d)\) 及原标记规范，\(\chi\in\mathbf F_p^\times\) 为同一常数。适用 R1575 两尖时同样取其完整的 \(u_1,u_2\)。R1593、R1612 的
\(\ell_r(d_2)=\delta_2\)、P2 的全尾 \(\ell_r(\Pi)+C_H=0\)，均为上述同一完整偏置的真实行。这里 \(W_0f=X^{-k}\partial_X^n(X^{a-1}f),\, C=W_0H,\ \Pi=W_0^{-1}[C]_{B\le n},\
C_H=(-1)^n (k+1)!(C_{k+1}-55C_k/168)/a!\)，\(C_j=[B^j]C\)；\(d_2={}_2F_1(1-k,k+1;3-2k;B),\ \delta_2=-185[B^{a-2}]X^{a-1}d_2/8064\) 为 R1502 已付单位。因此 P3 下 P2 精确要求 \({\cal B}_*(\delta_2\Pi+C_Hd_2)=0\)；还有 \(\chi{\cal B}_*(d_2)=\delta_2\) 及全低行。以下所有等式可同时代入这些实际测试，含可能为零的 \(C_H\)。

## 一、从原有理块到整 \(p\) 倍尖槽

置 \(\Phi_D=e^{p+3}b^2D(B)\)，\(C_d=\kappa_F e^{-(p+1)}F\)。在同一尖的约化 Laurent 环有
\[
 \Phi_D C_d\, dR/R=D L\,dB/A,\qquad
 \operatorname{CT}_R(\Phi_{D_*}C_d)=3{\cal B}_*(d)/P_0.             \tag{1}
\]
第一式由 \(L/t=s^2L/A\) 逐因子消去。第二式在 \(B=\infty\) 用 \(B\sim r_\infty^3R^{-3}\) 给分歧三；有限极只在 \(\Sigma\)，各为单极。允许 \(D\) 降次与 \(L=0\)。整个 \(C_d\) 只含整数次 \(R\)，负 Laurent 部有限。R1646 的首因子 \(A_p=\kappa_F^{p-1}d_\infty^{p^2+p-2}/2\) 及 \(\sigma\) 只作用系数。因为 \({\cal B}_*(d)\in\mathbf F_p\)，(1) 给完整用于 P2 的整式
\[
 {\cal B}_*(d)=\frac{P_0}{3 A_p}
   \overline{\frac1p\operatorname{CT}_R
      \big(H_1j_b\ \widehat C_d^{[\sigma]}(R^p)\big)} .              \tag{2}
\]
\(H_1=(d_\infty e)^{p-1}\widehat h,\ j_b=e^4b\)，\(\widehat h=[x^{p-1}](x^3+3bsx+1-2B)^{(p-1)/2}\) 为字面整系数。每个 \(U_p(H_1j_b)\) 的系数可被 \(p\) 除，故 (2) 与 \(\widehat C_d\) 的整提升无关。等号来自 \(U_p\) 与 \(R\mapsto R^p\) 的常项伴随，两边均是有限选项，不将 \(U_p\) 当作系数开根。

## 二、一次整数分部及实际商的 Hodge 行

在整数上已有 \(\widehat h=bs\widehat P(B),\ \deg\widehat P\le n,\ \widehat P\bmod p=P\)。确实 \((3bs)^i(1-2B)^j\) 的项满足 \(2i+3j=3k-1\)，故 \(i=1+3l,\ j=n-2l\)；除 \(bs\) 后每项是常数乘 \(Z^l(1-2B)^{n-2l}\)。取 \(\widehat w(0)=0,\ \widehat w'=-B^a\widehat P^2/3\)，所有积分分母至多 \(4k-1<p\)。提升 \(L\) 为原次数内的 \(\widehat L\)，置 \(\widehat t=s\widehat P,\ \widehat F=\widehat L/\widehat t\)，用 \(\widehat C_d=\kappa_F e^{-(p+1)}\widehat F\)。

取源 \(R\)，靶为系数经未分歧 Frobenius 的标记尖 \(R^p\)；记 \(e_t=e(R^p)\)，\(\widehat F_t=\widehat F^{[\sigma]}(R^p)\)。在该整 Tate 支源靶纤维物理微分是 \(d_\infty e\,d\log z,\ d_\infty^\sigma e_t\,d\log z_t\)。乘法核 \(z_t=z^p\) 给
\[
 \upsilon=p/\lambda_F=(d_\infty/d_\infty^\sigma)e/e_t,\quad
 \bar\upsilon=h,\quad
 \phi^*\omega_{F,t}=p\,\upsilon^{-2}\omega_F .
\]
最后一式为**基曲线**的微分，直接用 \(\kappa_F^\sigma/\kappa_F=(d_\infty^\sigma/d_\infty)^2\) 及 \(dR_t/R_t=p\,dR/R\)。于是 (2) 中被积微分为
\[
 c_{\rm T}\,b\widehat h\,\upsilon^{p+1}\widehat F_t\,\omega_F,\qquad
 c_{\rm T}=(\kappa_F^\sigma/\kappa_F)d_\infty^{p-1}
                (d_\infty^\sigma/d_\infty)^{p+1},\qquad
 \overline{c_{\rm T}}=2A_p .                                        \tag{3}
\]
\((d_\infty e)^{p-1}h=1\) 只用于特殊纤维。此靶选定 \(\bar\upsilon=h\)，故 R1506 (HTP.2) 的匹配剩余根为一，原规范给
\[
 \ell=\overline{\frac{\widehat h/\upsilon-1}{p}}
    =\frac{q_p(-432)}{12}+
       \frac{\overline{(\widehat h-\mathcal E_{p-1,\mathrm{phys}})/p}}{h}
    =K_p(B)/P(B),\qquad\deg K_p\le n .                             \tag{4}
\]
这里可在同一两个尖直接核整常数。\(\widehat h/\upsilon=(d_\infty^\sigma/d_\infty^p)H_1(e_t/e^p)\)。后一个 eta 商的十二次幂为 \(\Delta(q^p)/\Delta(q)^p\)；其与 \(E_{p-1}\) 的积模 \(p^2\) 为一，由 R1506 (HTP.17–19) 的完整除数和成立，包括 \(p\) 倍索引。首标量模 \(p\) 为一，其十二次幂为 \((-432)^{p-1}\)。这证明 (4) 用的正是字面 \(\widehat h\) 的 Hodge 修正。R1506 (HTP.14,20) 已付 \(K_p\) 为全局同一多项式；在 \(0,1,\infty\) 正则，内部至多单极。

整提升满足 \(b\widehat h^2\omega_F=-3b^{-p}d\widehat w\)，因 \(b^{p+1}=B^a\)。在 (3) 的留数先分部，除 \(p\) 后微分所作用的实际乘子为
\[
 Q=(\upsilon/b)^p\,(\upsilon/\widehat h)\widehat F_t .
\]
\(\overline{\widehat F_t}=F^p,\ \upsilon/\widehat h=1-p\ell\bmod p^2\)。第三因子的导数用上面基微分缩放，得 \(\overline{d\widehat F_t/p}=h^{-2}(D_FF)^p\omega_F\)，没有丢掉 Frobenius。因 \((h/b)F=tF=L\)，三项合为
\[
 \overline{dQ/p}
   =L^p(d\log t-d\ell)
      + (D_FL-LD_F\log t)^p\,h^{-2}\omega_F .                       \tag{5}
\]
此式无需在 \(F\) 或内部的 \(L\) 零点作除法。分部为等留数，端项 \(d(\widehat w Q)\) 在整数上留数为零，在把它除 \(p\) **前**已整项消去。最后用 (2–3)、分部的因子 \(+3\)，以及 \(R\) 到 \(1/B\) 的分歧三，给出
\[
 {\cal B}_*(d)=6P_0\,\operatorname{Res}_{B=\infty}
  w\big\{L^p(d\log t-d\ell)
      +(D_FL-L D_F\log t)^p h^{-2}\omega_F\big\}.                   \tag{6}
\]
花括号乘 \(w\) 后各项都下降到 \(B\) 直线，见下式。运算起初只在已指定 cusp 的 Laurent 环用实际靶，没有假设 ordinary 同源在 SS 曲线上给 W2 的全局 Frobenius lift。

## 三、各个有限点与无穷

第一，\(-wL^pd\ell\) 与 \(\ell L^pdw\) 之差是全域精确微分。按 (4)，后一个等于 \(-B^aK_p P L^p dB/3\)，是 \(B\) 多项式微分，在一切有限点和无穷的留数均为零。并非先令 \(\ell\) 或其内部主部为零。

第二，置 \(J=L'-L(P'/P-1/(3X))\)。因为 \(D_F=(bs)^2\partial_B\)，(6) 最后一项乘 \(w\) 后在 \(B\) 线上精确为
\[
 J^p\, wZ^{2a-2}\,dB/P^2
    =\frac{3}{P_0}(ZJ)^p\, d(N_w/H)
    =d\big((3/P_0)(ZJ)^p N_w/H\big).                               \tag{7}
\]
其中 \(N_w=T_A(1-B)\)，用 R1604 的字面 Wronskian
\((N_w/H)'=P_0 w/(3Z^{a+1}P^2)\) 及 \(3a-1=p\)。故即便在 \(P\) 的内根或 \(X=0\) 有高极，逐点留数也全部为零。

第三，余下项为 \(wL^p(d\log P+d\log X/3)\)。在 \(B=0\) 无极；在每个内简单根的留数为 \(w(\beta)L(\beta)^p\)，在 \(B=1\) 为 \(w(1)L(1)^p/3\)，没有其它有限留数。于是
\[
 {\cal B}_*(d)=-6P_0\left\{
 \sum_{P(\beta)=0}w(\beta)L(\beta)^p+
                    \frac{w(1)L(1)^p}{3}\right\}.                    \tag{8}
\]
内部 \(g(\beta)=6K_\beta,\ K_\beta=\beta X_\beta P'(\beta)\in\mathbf F_p^\times\)，端点 \(g(1)=2P_0,\ A'(1)=P_0\)。内根在 \(\mathbf F_{p^2}\)，且总和在素域；重排 \(\beta\mapsto\beta^p\) 才可将 \(wL^p\) 换为 \(w^p L\)。故 (8) 精确等于 \(-P_0\sum_\Sigma w(\beta)^p d(\beta)/(\beta A'(\beta))\)。这是 (1) 原全标记泛函，对 \(d_2,\delta_2\Pi+C_Hd_2\) 与各 \(B^j\) 使用同一 \(\chi\)。至此两项消去发生在全函数域，保留的内点和及一端项仍可能抵消；未证明 P2 与 P3 的指定失配，也不对母自配对作非零假设。

来源：R1502、R1506 (HTP.2,14,17–20)、R1562、R1575、R1589.(6)、R1593、R1604、R1612.(5)、R1641、R1646。全文纸证。


## 独立复核与状态

主会话逐式复核全文，并重新读取 R1506 的 HTP.2、14、17–20 及 R1604 的实际 Wronskian；O2 独立复核第二、三节。两次检查分别追踪整分部先于除 p、物理靶与外系数 Frobenius、完整 eta 商、两个分歧三和全部有限极。式 (7) 使用的原函数来自同一原输入，并非另选局部原函数。本文记录原伴随运算的精确输出及其边界；O0–O6 全部仍 OPEN。
