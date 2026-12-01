# R1662　实际亚纯权四参考的整 \(p^2\) 系数律与反向 CM 余项

2026-12-01。取 \(p=6k-1\equiv11\bmod12,\ p>37,\ n=k-1,\ a=2k,\ m=3k-1\)。本篇所说的 \(U_p\) 是在 R1646/1650 同一个标记宽六尖 \(R=q^{1/6}\) 上保系数的 \(\sum f_iR^i\mapsto\sum f_{pi}R^i\)。下列等式控制整个展开。半平移与其它标记要运输相应源靶，未将 \(U_p\) 当作特征零的同级算子。

令 \(e=\eta^2,\ b^3=B,\ s^3=X=1-B,\ Z=BX,\ r_\infty^3=c^{-1},\ c^2=-6912,\ d^2=-1/(12r_\infty),\ \kappa=-3/r_\infty=36d^2\)。在含标记的未分歧整环 \(\mathcal O\) 上，取实际族 \(E_F:y^2=x^3+3bsx+1-2B\) 的**字面**
\[
 \mathcal I_1=[x^{p-1}](x^3+3bsx+1-2B)^m=bs\,\widehat P(B),\qquad
 H_1=(de)^{p-1}\mathcal I_1,\qquad P=\overline{\widehat P}.
\]
\(P\) 首一、\(\deg P=n\)、\(P(1-B)=-P(B)\)；\(\deg\widehat P\le n\)，首项为整单位。分母 \(\widehat P\) 的倒数在指定尖是整 Laurent 级数：\(b\sim r_\infty/R,\ s\sim-r_\infty/R\)，抽去其首幂后常项是单位。以下亚纯参考在 SS 的极仍保留。

## 一、每个原纯中心的实际高度二算子

用物理 \(b\) 线的 \(A=bP(B)\)，\(h=sA,\ \omega=dB/(bs)^2=3db/s^2\) 是**基**微分。R1611 §1 的两个原分量是
\[
 S=\mathscr DT,\quad \mathscr D=X\partial_b^2-4b^2\partial_b-9b/4,\qquad
 T\in {\bf k}[B]_{\le n}\oplus b^2{\bf k}[B]_{<n}.
\]
\(S\) 属于原实际首中心的像。R1630.(4) 给整个 \(P/p^2P\) 的 \((\Theta_{\rm phys}\Omega)_F=12s^2\mathcal I_1\nu_{\rm ord}\Omega\)。故其在 ordinary 的权四商 \(\Theta_{\rm phys}/\mathcal I_1^2\) 除以 \(12\) 后的约化正是
\[
 J_S=sS/A .
\]
这个等号在共同函数域成立，并保其极。记 \(V=\overline{(\mathcal I_2-\mathcal I_1^{p+1})/p}\) 为同一短族的 \(p^2\) 字面 log，\(\mathscr A(J)\omega=C_{\rm abs}(JVh\omega)\)。直接得
\[
 J_S Vh\omega=3VS\,db,\qquad
 J_S h^2\omega=3s^{-p} X^a AS\,db,\qquad
 \mathscr A(J_S)=s^2\mathcal W_{2,\rm abs}(S),\quad C_{\rm abs}(J_S h^2\omega)=0 .       \tag{1}
\]
最后一式用原 Igusa \(u^m=X^k A\) 上 \(\eta_S=S\,db/(uA)=u^{-p}X^aAS\,db=d\{(X/u)(T/A)'\}\)。Cartier 与可分拉回交换，故基上 \(C_b(X^aAS\,db)=0\)。此证明既保原真负块也保全部正块。对不受 pure 限制、同次数界的两 deck，公式右端一般应为 \(s\,([b^{p-1}]X^aAS)^{1/p}\omega\)：多项式次数至多 \(2p-2\)，惟有这一个 \(p-1\) 槽。因此本篇未将任一有 CM 极测试的相应项删去。

在整数系数上先给下述块公式，再对算子整环线性延拓。几何 Cartier 是绝对半线性的；写 \(\mathcal W_2\) 或 \(\operatorname{car}\) 的多项式版本时，固定原测试的外系数。令 \(g=2(1-2B)P+6ZP'\)，对 \(XP(\beta)=0\) 定
\[
 E(N)(\beta)=-\beta^{a-1}g(\beta)^2N(\beta)^p/2,\quad \deg E(N)\le n
\]
（此显示式取 \(N\in\mathbf F_p[B]_{\le n}\)，一般先在素域基上求算子）。对 \(T=N(1-B)\)，直接求导得 \(\mathscr DT=9b(\mathcal L N)(1-B)\)，其中 \(\mathcal L=Z\partial_B^2+(4/3-2B)\partial_B-1/4\)。于是
\[
 W_N(C)=\operatorname{car}_C\!\left(C^{p-a}V(C)\,9(\mathcal LN)(1-C)\right),
 \qquad E(N)(B)=2W_N(1-B).                                             \tag{2}
\]
确 \(W_N(b^3)=\mathcal W_2(\mathscr DT)(b)\)，因 \(3(pi+a-1)+1=p(3i)+p-1\)，且 R1611.(20) 给 \(\deg W_N\le n\)。R1611.(27) 在此正 \(T\) 没有 \(A\) 边界，为 \(-\mathcal JT/2\)。在 \(t^3=1-\beta,\ P(\beta)=0\)，\(K_\beta=Z_\beta P'(\beta)\in\mathbf F_p^\times,\ \beta^a\in\mathbf F_p^\times,\ g_\beta=6K_\beta\)。R1641 §1 原 \(\mu_{t^p}^{-1}=18\beta^{a-1}K_\beta^2\)，故 \(2W_N(1-\beta)=-\mu_{t^p}^{-1}N(\beta^p)\)。附加端 \(t=0,\beta=1\) 得 \(-2P(0)^2 N(1)\)，同为所列 \(E\)。这些是 \(n+1\) 个互异标记。特别母 \(N_w=T_A(1-B)\) 复原 R1641，而本式还可用实际 \(N_r\)。若需在任一普通 \(t_0\) 读一阶，置 \(\gamma^p=1-t_0\)，以 \(F_N\) 记 (2) 的 \(\operatorname{car}\) 输入。则 \(E(N)(t_0)=2[z^{p-1}]F_N(\gamma+z)\)，\(E(N)'(t_0)=-2[z^{2p-1}]F_N(\gamma+z)\)；由 Lucas 在 \(pi+p-1\) 对两槽给权 \(1,i\)。不假 \(g(t_0)=0\) 的根已在 \(\mathbf F_{p^2}\)。这两行出自同一高度二函数。

## 二、整个正参考的第二次整除

对任意整 \(D\in\mathcal O[B]_{\le n}\)，置 \(j_D^b=e^4 bD/\widehat P\)。则
\[
                       U_p j_D^b\in p^2\mathcal O[[R]],\qquad
                       U_p(e^4sD/\widehat P)\in p^2\mathcal O[[R]].                 \tag{3}
\]
为证，\(H_1 j_D^b=\mathsf X_D=d^{p-1}e^{p+3}b^2s D\) 在整系数上成立。R1650 的对格为 \(\mathsf Y_E=e^{p+3}(b^{[\sigma]})^2 E(B^{[\sigma]})\)，其中 \(b^{[\sigma]}=\xi s,\ s^{[\sigma]}=\xi b,\ B^{[\sigma]}=1-B,\ \xi=-r_\infty^\sigma/r_\infty\in\mu_3\)。幂基最高次数 \(n\) 的限制及这些格的饱和来自 R1650 §1：在三个 Fermat 尖除 eta 幂、按 deck 提出 \(b^2s\) 或 \(s^2\) 后，各单项的尖阶不同并有单位首系数；有限处外指数小于三，不能另有分母。这里亚纯 \(j_D\) 本身则容许字面 \(\widehat P\) 的极。以下先在 \(D\) 的素域基及任一整系数提升上核。取 \(\bar D=-9\mathcal L N\)（\(\mathcal L\) 的三角对角为 \(-(i+1/2)^2\)，\(0\le i\le n\) 均单位）。R1650/1653 的全整前向 Bockstein 给
\[
 \overline{p^{-1}U_p(H_1j_D^b)}=A_p\mathsf Y_{E(N)},\qquad
 A_p=\kappa^{p-1}d^{p^2+p-2}/2=d^{p^2+3p-4}/2.                       \tag{4}
\]
这里 \(A_p\) 的两个幂表达式均在约化系数域中理解，所用 \(36^{p-1}=1\) 不作特征零常数恒等式。同级 \(T_p=U_p+p^{p+2}V_p\) 的回程在此除 \(p\) 后约化确为零，原整格仍用全部 \(T_p\)。

取 \(J=b\bar D/P,\ j=e^4J=\bar j_D^b\)。有 \(Jh^2\omega=bP\bar D\,dB=b^{-p}B^aP\bar D\,dB\)，末多项式次数 \(\le4k-2<p-1\)，故 \(C_{\rm abs}(Jh^2\omega)=0\)。尖上 \(h=(de)^{1-p},\ \omega=\kappa e^2dR/R\)，把 \(e^2\) 写成 \(d^{2(p-1)}(e^2)^ph^2\)，可知 \(U_pj=0\)。另一方面，提出 \(s^{-2p}\) 并反射得
\[
 \mathscr A(J)=b^2\operatorname{car}_B(X^{p-a}V\bar D)
               =-b^2W_N(1-B)=-b^2E(N)/2 ;
\]
这里 \(V(1-B)=V(B)\)，\(\bar D(1-C)=-9(\mathcal L N)(1-C)\)。按 R1646 的两整 ghost 定 \(K=\overline{(H_1-1)/p}\)，实际 \(V^{\rm T}=(de)^{p^2-1}V=K^p-K\) 于此整尖。对任何这样的 \(J\)，设 \(L=d^{p^2+p-2}\)。从 \(JVh\omega=(\kappa/L)e^{-p(p+1)}V^{\rm T}j\,dR/R\)，取绝对 Cartier 并还原系数 Frobenius，得到
\[
 U_p(V^{\rm T}j)=\kappa^{p-1}L\, e^{p+3}\mathscr A(J)^{[\sigma]}.                  \tag{5}
\]
\(U_p(K^pj)=K^{[\sigma]} U_p j=0\)，故 \(\overline{U_p(Kj)}=A_p\mathsf Y_{E(N)}\)。将 \(H_1=1+p\widehat K\) 代入 (4) 后这两项恰消，证明 (3) 第一行。换整提升的 \(p\) 倍差其 \(U_p\bmod p=0\)，线性故对全部外系数成立。半平移 \(R\mapsto-R\) 交换 \(b,s,\ B,X\) 并给 \(e^4\) 相位一；字面 \(\widehat P(1-B)=-\widehat P(B)\)（\(p\) 层各项中的 \(1-2B\) 次数均奇）。\(p\) 奇使 \(U_p\) 与半平移交换，\(D(1-B)\) 仍遍历全格，故得 (3) 第二行。本式并不只读 \(R^p\) 的单个系数。

## 三、负 pure 的整参考仅余一个原 CM 方向

现取任意 \(\widetilde S\in\mathcal O[B]_{\le n}\)，约化满足 \(\bar S=(J_-V_0)(1-B)\)，其中 \(\deg V_0<n\)，
\[
 J_-V_0=BX^2V_0''+\tfrac23X(2-5B)V_0'+(49B-41)V_0/36 .
\]
这是 R1630.(2) 的**整个负 pure**：直接求导得 \(\mathscr D(b^2V_0(1-B))=9(J_-V_0)(1-B)\)，反向由原 \(\mathscr T\) 负块的次数界。令 \(j^-_{\widetilde S}=e^4s\widetilde S/(b\widehat P)\)。则
\[
          U_pj^-_{\widetilde S}\in p\mathcal O[[R]],\qquad
          \overline{p^{-1}U_pj^-_{\widetilde S}}\in
                            \langle\overline{\mathsf X}_P\rangle
                         =\langle e^4 b\rangle .                     \tag{6}
\]
约化左侧可以依赖整 lift；\(e^4b\sim r_\infty R\)，故其标量可由 \([R^p]j^-_{\widetilde S}/(p r_\infty)\bmod p\) 准确读取。

先取素域 \(V_0\)，记 \(\mathcal W_{2,\rm abs}(\bar S)=bW^-(B)\)。只有 \(b^{3i+1}\) 输出，且 \(\deg W^-\le n\)。以 \(J=s\bar S/(bP)\)，由 (1) 有 \(C(Jh^2\omega)=0,\ \mathscr A(J)=b s^2W^-(B)\)。故 \(U_p\bar j^-=0\)。合法提升满足
\[
 H_1j^-_{\widetilde S}=d^{p-1} e^{p+3}s^2\widetilde S .
\]
R1653.(6–9) 在 \(\ker\bar T_p|_{\mathsf Y}\) 的全一阶映射为 \(c_B[\mathsf X_{Q_V}]\)，取模 \(\langle\mathsf X_P\rangle\)，\(c_B=d^{3p(p-1)}/36\)。任两整提升之差 \(p\mathsf Y_E\) 对此商零。因 \(s^2=\xi^{-2}(b^{[\sigma]})^2\)，实际
\[
  \overline{p^{-1}U_p(H_1j^-_{\widetilde S})}
       \equiv d^{p-1}\xi^{-2}c_B\mathsf X_{Q_V}
                         \pmod{\langle\mathsf X_P\rangle}.           \tag{7}
\]
\(Q_V(\beta^p)=36\beta^{a-p} X_\beta^{1-a}K_\beta^2 V_0(\beta)\) 于各内根，R1653.(6) 还给其在 \(1\) 的实际留数；只在 (7) 才取商。对 \(t^3=1-\beta\)，R1611.(27) 的 \(A\) 边界在 \(t^p\) 为零，从而
\[
  t^p W^-(1-\beta^p)=-\mu_t^{-1}t^2V_0(\beta)/18 .
\]
此处 \(\mu_t^{-1}=18\beta^{a-p}K_\beta^2,\ t^{2-p}=(1-\beta)^{1-a}\)，故
\(W^-(1-B)\equiv-Q_V(B)/36\bmod P\)。没有在端点 \(t=0\) 除 \(t\) 而删去一个自由值。由 (5)，\((b s^2)^{[\sigma]}=s b^2\)（\(\xi^3=1\)），\(U_p(K\bar j^-)=-U_p(V^{\rm T}\bar j^-)\)。得到
\[
 U_p(K\bar j^-)\equiv\frac{A_p}{18d^{p-1}}\mathsf X_{Q_V}
                         \pmod{\langle\mathsf X_P\rangle}.
\]
(7) 与此式的系数商为 \(d^{2(p-1)^2}/\xi^2=1\)，因为 \(d^{2(p-1)}=-\xi^{-1}\)、\(\xi^\sigma=\xi^{-1}\)。再以 \(H_1=1+p\widehat K\) 相减即得 (6)。上述等式先作素域输入并对整个算子线性扩张，故不对 \(V_0\)、\(\chi\) 或 Hecke 外部系数施 Frobenius。对换 lift \(p\widetilde S_1\)，一维余项的变动恰为 \(U_p(e^4 s\,\overline{S_1}/(bP))\)。R1610.(2) 的全反向秩一（乘 \(H_1\bmod p=1\)）说明该变动实际可遍历整条线，因此不能以选 lift 的方式称原参考值已为零。

对原输入 \(r=[H^{-3}]_{<k}+u_1B^k+u_2B^{k+1}\)，\(H=X^aP/P(0)\)，可取 \(N=N_r,\ \bar D=-9\mathcal L N_r\) 使用 (2–4)，带全部 \(r\) 而非重选其两高槽。P3 等价于 \(N_r=\chi N_w\)（\(\chi\in\mathbf F_p^\times\)），也就是 \(D\) 的此约化为 \(\chi P\)；(3) 在这条线外亦成立，不能据此排除 P3。P2 的 \([B^a]rX^{a-1}H=0\) 仍独立保留。对同一个已给的 actual \(\Omega\)，其 \(\Theta_{\rm phys}/H_F^2\) 的首 \(p\) 还带原 \(\nu_{\rm ord}\) 的 \(p\) 位和 SS 主部。(3)、(6) 处理的是字面参考，不将任意 \(N_r\) 认作 \(\mathcal M\) 的像，也不从参考的单向整除推出 whole 的指定配对非零。

来源：R1610、R1611、R1630、R1641、R1646、R1650、R1653。全文纸证。
