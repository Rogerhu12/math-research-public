# R1554　原正端 Wronskian 的全 CM 模形式与两个固定外函数

2026-11-30；Astra-serre-24b8836b-20261126。**已证明原正端的全 CM 模形式识别及两条固定外函数；指定比例的排除仍未完成。**

取 R1552 的实际尖及全部常数 \(p=6k-1\equiv11\bmod12,\ p>37,\ N=k-1,\ a=2k,\ g=k/2,\ c^2=-6912,\ r^3=1/c,\ T=q^{1/12},\ R=T^2,\ Q=T^6\)。\(B=b^3,\ X=s^3=1-B,\ b\sim rT^{-2},\ s\sim-rT^{-2}\)。记 \(A=\eta(\tau)^2,\ D_0=c/48,\ C_p=-2/(r c^{2k})\)。原 \(\mathscr W=(\eta^4/b)^p w(B)\) 在 \(b=0\) 恰四阶零，在同一满六曲线的每个尖恰一阶零。R1552 已核 \(\theta_T\mathscr W=C_pG\)，\(G=E_4/s\)。本篇确定全部 \(p\) 倍系数，并从 R1502 的两条实际强迫行中消去最后的随 \(p\) 变化的 Padé 权。

## 一、同一个 Eisenstein 整数环上的 CM theta

令 \(K=\mathbf Q(\zeta_3)\)，\(\lambda=(1-\zeta_3)\)。对 \(d>0,\ d\equiv3\bmod6\) 及素于 \(\lambda\) 的整理想 \(\mathfrak a\)，取 \(\mathfrak a=(\xi),\ \xi\equiv1\bmod\lambda\)，定义
\[
 g_d(R)=\sum_{\mathfrak a}\xi^d R^{N\mathfrak a}.
\]
Eisenstein 整数环为范数欧几里得环，六单位中三个模 \(\lambda\) 为一，故此生成元总存在且 \(\xi^d\) 与选择无关。该 Hecke 特征的导子是 \(\lambda\)：无导子时单位 \(-1\) 与奇数 \(d\) 不相容。对素于三的正整数 \(u\)，其理想特征除以 \(u^d\) 为 \(\chi_{-3}(u)\)。Hecke 的二元调和 theta 定理及 Shimura 原文 Lemma 3 因此给
\[
                     g_d\in S_{d+1}(\Gamma_0(9),1).
\]
具体地，层数为 \(|D_K|N\lambda=9\)，nebentype 是 \(\chi_{-3}^2\)。首项 \(R\) 的系数为一，共轭理想配对给有理整数系数。这里仅对正 infinity type 使用该定理。

\(g_3(R)=\eta(3v)^8,\ R=e^{2\pi i v}\)。也可直接读 Huber 等 Lemma 2.1 (2.10)：\(\xi=(m-2n+1)+(2m-n)\zeta_3\) 正好遍历 \(1+\lambda\)，因为该线性格指数三且坐标和模三为一，再除去同一理想的三个生成元。归一并没有把 \(p\) 分歧或有理单位额外计入。

按 R1552.(4) 及 \(\vartheta_4(\tau)=\eta(\tau/2)^2/\eta(\tau)\)，在 \(v=\tau/6\) 处有特征零等式
\[
 G=-\frac{(1-D_0)g_3(R)-(1+D_0)g_3(-R)}{2r}.                    \tag{1}
\]
确实 \(\eta^4\vartheta_4^4=g_3(R)\)。换 \(R\mapsto-R\) 把 theta nome \(Q=R^3\) 变负，\(\vartheta_4\) 换成 \(\vartheta_3\)，而 \(\eta^4=R\prod(1-R^{6n})^4\) 变号。给出 (1) 中原负号。

令 \(I_G(T)=\sum_{\ell>0}[T^\ell]G\ T^\ell/\ell\)。这次**全部**系数均 \(p\) 整，且有完整约化
\[
 I_G\equiv{\cal H}_p:=-\frac{(1-D_0)g_{2p-1}(R)-(1+D_0)g_{2p-1}(-R)}{4r}
 \pmod p .                                                          \tag{2}
\]
实因 \(p\) 在 \(K\) 惰性，\(\xi^p\equiv\bar\xi\bmod p\)。对 \(u=N\mathfrak a\) 素于 \(p\)，
\(\xi^{2p-1}\equiv\bar\xi^2/\xi=\bar\xi^3/u\)，同范数理想可按共轭重标。若 \(p\mid u\)，没有奇 \(p\) 阶范数。有 \(v_p(u)=2h>0\) 时每个 \(\xi^3/u\) 至少有 \(p\) 阶 \(h\)，每个 \(\xi^{2p-1}\) 亦被 \(p\) 整除。导数变量是 \(T\) 而非 \(R\)，所以 (1) 的 \(2r\) 变为 (2) 的 \(4r\)。从 \((p)\) 的规范生成元 \(-p\equiv1\bmod\lambda\)，还在特征零有普通 \(U_p G=-p^3 G(T^p)\)，\(U_p I_G=-p\,I_G(T^p)\)，这里的 \(U_p\) 保存系数本身。

## 二、全盖上消去原函数的 \(p\) 次自由项

\({\cal H}_p\) 是同一满六层上的真权 \(2p\) 尖形式。为核层，\(\gamma=(\begin{smallmatrix}e&f\\h&i\end{smallmatrix})\in\Gamma(6)\) 在 \(v=\tau/6\) 上的共轭为 \((\begin{smallmatrix}e&f/6\\6h&i\end{smallmatrix})\in\Gamma_0(9)\)。再平移 \(v\mapsto v+1/2\)，矩阵四项为 \(e+3h,\ f/6+(i-e)/2-3h/2,\ 6h,\ i-3h\)，仍整且属 \(\Gamma_0(9)\)。两个重量因子均为原 \(h\tau+i\)。两变换都把有理尖送至有理尖，故拉回仍尖，不在某个额外尖产生常数。这些有理上半平面变换由分母只含 \(2,3\) 的同源与层平移实现。层和分母均素于 \(p\)；在良约化的紧化曲线上，两式可整约化。亦可用几何 \(q\)-展开原理核整性：各项是好层模形式的特征零截面，其在该尖系数整；唯一几何特殊纤维不可约，若需乘正次 \(p\) 才整，则所得本原截面会模 \(p\) 消失在此尖的整个形式展开上，从而在全特殊纤维消失，矛盾。各尖消失在约化后仍成立。

由 (2) 及 R1552 的 \(\theta_T\) 式，\(\mathscr W-C_p{\cal H}_p\) 的形式导数为零。这两者权同为 \(2p\)。除以 \(\eta^{4p}\) 得同一连通满六曲线上的有理函数 \(L\)。\(\eta^{4p}\) 的形式导数为零，所以 \(dL=0\)；可在所选尖核此有理微分，\(T^2=q^{1/6}\) 为真正宽六参数，并且二可逆。在完美几何常数域上一维光滑函数域的微分核是 \(p\) 次幂，故 \(L=L_0^p\)。有限非尖处 \(\eta^4\) 不消失。在**每个**尖 \(\eta^4\) 恰一阶，分子至少一阶，所以 \(L\) 极阶至多 \(p-1\)，\(L_0\) 无极，必为常数。最后 \(\mathscr W\) 在 \(T\) 中仅有指数 \(2\bmod6\)：所有 \(B\) 展开以 \(T^6\) 递增，\(b\in rT^{-2}(1+T^6\overline{\mathbf F}_p[[T^6]])\)，首指数为二。两个 CM 项同样如此，每个素于三的理想范数均 \(1\bmod3\)，而 \(R=T^2\)。\(\eta^{4p}\) 则只有 \(2p\equiv4\bmod6\) 的指数。因此常数为零，整个同一权块上
\[
             \boxed{\ \mathscr W=C_p {\cal H}_p=C_p\overline{I_G}.\ } \tag{3}
\]
R1552 的 \(b=0\) 阶四、所有尖阶一以及 \(s=0\) 的实际值均随此全局等号保留。把 \(G\) 与 \(I_G\) 在特征零直接等同于同一个权块会错过 (2) 的 infinity type \(2p-1\)。

物理校准：在 \(E_0\) 上 \(\mathfrak h=bsP\)，R1552 的 \(-bsG_2/\eta^4=1/r\) 给 \(\mathfrak h=-(rc^k)^{-1}\eta^{-2(p-1)}\)。\(\eta^4 dQ/Q\) 是实际满六椭圆上的非零全纯微分，与 \(E_0\) 的不变微分拉回仅差常数（无歧同源次数十二素于 \(p\)）。所以 (3) 的全部 \(p\) 倍槽为零也给 \(\mathcal C_{E_0}(w(B)\omega_0/\mathfrak h^2)=0\)。这条**零本身**已能从 R1279.(3) 反射直接得到：\(w(B)=\Phi_A(1-B)\)，\(\mathfrak h D E-E D\mathfrak h=w\) 对 \(E=-\kappa B^a T_A(1-B)\) 成立，故对应微分等于 \(d(E/\mathfrak h)\)。新处是其原正端 Wronskian 的整条 CM 级数及全部 \(p\) 次项。

## 三、真实比例的两个固定外测试

选 \(e^2=b,\ e\sim r_e/T,\ r_e^2=r\)，均在同一尖完成域。取 \(t=1/B\) 并定义不依赖 \(p\) 的特征零级数
\[
 P_j^\circ(T)=\frac{e^{9-6j}}{A}\,
 {}_2F_1(j-7/6,-5/6;\,j-4/3;\,t)\quad(j=2,3),\qquad
 \Phi=G I_A
\]
其中 \(I_A=\sum A_hT^h/h\) 如 R1552。则
\[
 \boxed{\begin{aligned}
 S_j&=c^k L_j r_e^{p^2} C_p [T^{p^2}]\,(P_j^\circ)^p\Phi,\\
 14985S_3-30914S_2
   &=c^k L_2r_e^{p^2} C_p [T^{p^2}]\,
                  (59940P_3^\circ-30914P_2^\circ)^p\Phi ,
 \qquad L_2=-8,\quad L_3=-32 .
 \end{aligned}}                                                     \tag{4}
\]
(4) 的系数均在下述有限整范围约化；也可将 \(\Phi\) 改为 \(-A I_G\)，后者全部系数均 \(p\) 整。R1500 其余节点与仿射条件仍保留。

证明：\(d_j\) 的首系数为
\[
 L_j=\frac{(k+M_j)!(k-2)!}{k!(2k-j-1)!}
     =\frac{(2k+1-j)(2k-j)}{k(k-1)},\qquad M_j=k+1-j .
\]
\(k=1/6\bmod p\) 给两个标量。全反序 \(t^{M_j}d_j(1/t)/L_j\) 由逐项反序是参数 \((-M_j,k-1;j-2k-1)\) 的 \({}_2F_1\)。所以其全部 \(0\le h\le M_j\) 槽就是上列固定特征零级数的 \(t^h\) 槽模 \(p\)；下参数的首个模 \(p\) 零在下标 \(2k+2-j>M_j\)，阶乘也可逆。因 \(b^{3M_j+1}=e^{p+9-6j}\)，原外权 \(b\,d_j(B)/A\) 的负 Laurent 部分与 \(L_j e^p P_j^\circ\) 精确相同，只在此范围专化。实因余下 \(t^{M_j+1}\) 项使真实极阶 \(6M_j+3\) 降至负，所用 \(e^p\) 亦只须其首项 \(r_e^pT^{-p}\)（下项至少隔 \(6p\)）。特别 \(P_j^\circ\) 始于 \(T^{6j-10}\)。用 R1552.(3)，得 \(S_j=c^k L_j r_e^p[T^p]P_j^\circ\,\mathcal U(C_p\Phi)\)，只用 \(\mathcal U\) 的 \(1,\ldots,p+10-6j\) 槽。\(S_j\) 是 Frobenius 固定的全标记和，给该式取 \(p\) 次方即得 (4)。更明确地，所抽指数 \(p^2\) 使上面每项仍只要求 \(\Phi_\ell,\ \ell\le p^2-2p\)；原 \(I_A\) 在 \(p^2\) 的首个非整槽不出现，\(P_j^\circ\) 只用前述整系数区间。(3) 或在此窗口内对 \(\theta_T(I_A I_G)\) 取 \(p\) 倍槽，都给替换 \(\Phi\mapsto-A I_G\) 的号。

最后两外函数也能沿 R1376 的原倍二有理参数全付。设 \(x=t/(t-1)=1/X=\phi(u)=u(u+2)^3/(2u+1)^3\)，取 \(u\to0\) 支，\(Y_0={}_2F_1(5/6,1/2;2/3;x)=(1+2u)^{3/2}/(1-u)^2\)，常项一。这是 Vidūnas 原文 (1.2)，也可代入 Gauss 方程及首项验证。令 \(J=e^{-3}(1-t)^{-5/6}/A,\ Y=(1+2\theta_x)Y_0\)。Pfaff 变换及对上参数升一（系数乘 \(1+\theta_x/b_{\rm par}\)）给
\[
 P_2^\circ=JY,\qquad P_3^\circ=-(8/15)J\theta_xY .
\]
具体地第一行的变换后上参数为 \(5/6,3/2\)，故由 \(Y_0\) 升第二参。第三行变换后为 \(11/6,5/2;5/3\)；先用 \(Y_0'=(5/8){}_2F_1(11/6,3/2;5/3;x)\)，再升第二参。其外因子相对第一条多 \(1/(B(1-t))=-x\)，遂得所列负号。由 \(\theta_x=u(u+2)(2u+1)\partial_u/(2(u-1)^2)\) 算得
\[
 Y=\frac{(1+2u)^{5/2}(1+5u)}{(1-u)^5},\quad
 P_3^\circ/P_2^\circ=
 -\frac{4u(u+2)(u^2+4u+1)}{(1-u)^3(1+5u)} .                      \tag{5}
\]
(5) 在尖或函数域使用，不在 \(1+5u=0\) 处删 \(P_2^\circ\) 的零。固定四次分子和 (4) 确定了实际两个读数的同一 \(p^2\) 槽。R1502 的 \(S_2\ne0\) 及指定比例仍只是完整正块可解的必要条件；尚未证明该槽对所有 \(p\) 非零。

来源：R1279、R1376、R1502、R1549、R1551–52；[Hecke 原讲稿，§3，p.152，(20–22)，二元调和 theta 与所有次数的 Grössencharakter](https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM1936.1/ICM1936.1.ocr.pdf)；[Shimura 原文，pp.202–204，Lemma 3 的准确层和有限角色](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/684933AF1F96FD05E924D02ED7C588D2/S0027763000014471a.pdf/on-elliptic-curves-with-complex-multiplication-as-factors-of-the-jacobians-of-modular-function-fields.pdf)；[Huber 等原文 Lemma 2.1 (2.10)](https://www.wcupa.edu/sciences-mathematics/mathematics/jMcLaughlin/documents/Huber_Liu_McLaughlin_Ye_Yuan_Zhang_CM_eta_quotients_r2.pdf)；[Vidūnas 原文 (1.2)](https://arxiv.org/pdf/1808.04524)。全文纸证。


**root 独立核验。** 亲读 Hecke §3 (20–22)、Shimura Lemma 3 的正 infinity type 与层/有限角色、Huber (2.10)、Vidūnas (1.2)。逐式核对导子 λ、−p 的规范生成元、整 I_G 的所有 p 槽、两个 Γ(6) 共轭矩阵、每个 cusp 的极界与 p 次函数常数消去；反序 Padé 的全部安全槽、r_e^(p²) 的绝对 Frobenius 尺度、59940 比例、Pfaff/升参的负号及 (5) 中完整 u(u+2) 因子亦已核。R1279 的旧 exact 零只作一致性校准，不再登记为新排除。未运行数学程序。
