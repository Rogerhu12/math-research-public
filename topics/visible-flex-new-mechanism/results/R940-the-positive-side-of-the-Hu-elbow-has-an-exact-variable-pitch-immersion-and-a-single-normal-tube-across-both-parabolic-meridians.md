# 双坡 Hu 弯肘的整个远侧开壳允许连续变螺距，并保持完整法管

取[原截面及其弯弧](R940-two-full-width-sectors-of-the-Hu-elbow-bend-with-exactly-the-initial-metric-and-the-transition-has-a-certified-minimum-width.md)。纵向材料 \(-.4\le s\le .4\)，周向材料为初弧长 \(v\)。保留上弯从 \(.46B\) 到远端的全部、远直段及下弯镜像，\(B=.4\pi\) 为每弯总长；截面沿靠近保护芯的两侧暂时开口。对任连续螺距 \(-.8\le p(t)\le .8\)，\(p(0)=0\)，以下实体从原开壳空间 \(C^2\) 连续出发，始终有同一个精确第一形 \(J(v)^2 ds^2+dv^2\)。整块材域全部两个足在法向参数 \(|\lambda|\le R=.270259\) 下单射且无焦。此处两足均在本开壳上，进入待补近坡、其余腿及两帽的足还要合并检验。整截取同一螺旋所受的[通量上界](R940-a-closed-material-section-in-the-finite-Hu-elbow-bounds-the-pitch-of-every-continuous-one-ppm-screw-realization.md)使用完整闭周，本构造在两端留有真实不同的口。

## 穿过两条抛物站的精确位置

记 \(k=.997/.31,\ a=.28,\ d=ka,\ v_m\) 为远直段的中点，\(J=1-kx_0\)。在初等曲率平台，令 \(c=z'_0=\cos\vartheta,\ J=C-dc\)，由原坡积分 \(1.901<C<1.923\)。取
\[
 c_0J_0(J_0^2-p^2)=d p^2(1-c_0^2),\qquad
 J_0=C-dc_0,\qquad D=1+(C/d)c_0-2c_0^2,\quad \omega=k\sqrt D .
\]
在所用平台 \(c\le .18\) 上，左减右的导数是 \((J-3dc)(J^2-p^2)>0\)。对 \(|p|\le .8\) 在 \(c=0,.13\) 夹根，初根为零。这就是 \(J'^2/(1-p^2/J^2)\) 的最大点；其余靠近远直面的两坡有 \(-1\le c<-.78,\ 2.60<J<2.842\)，同一函数严格小于 \(k^2\)。

设 \(r=\sqrt{J^2-p^2}/\omega\)，取
\[
 (Z')^2=1-p^2/J^2-J'^2/\omega^2,\qquad
 \psi'=-pZ'/(\omega r^2),\qquad Z(v_m)=\psi(v_m)=0.
\]
在平台用 \(Z'=(c-c_0)\sqrt Q/(\sqrt D\,J)\) 选择贯穿两个零点的同一光滑分支。在其余弯及远直面取负平方根。这里 \(Q=q_0+q_1c+d^2c^2\)，\(q_1=-2Cd+2c_0d^2,\ q_0=C^2+(D-1)d^2+2c_0q_1-c_0^2d^2\)，来自精确除出二重因子。有向核在整个使用区间确定 \(Q>0\)。正负 \(p\) 共用这些平方根，只在实际角原函数和纵向升程中取其本号。位置为
\[
 X(s,v)=(r\sin(\omega s+\psi),\,1/k-r\cos(\omega s+\psi),\,Z+ps).
\]
逐项得 \(|X_s|^2=J^2,\ X_s\cdot X_v=0,\ |X_v|^2=1\)。\(p=0\) 时 \(Z'=c,\ \psi=0,\ \omega=k\)，实际位置、两切和三项二导均回到原开壳。任 \(p\ne0\) 时原纵圆弧改成非零螺距的纵向螺线；这一改动确实改变了有标几何。

## 法偏的两个曲率符号

在圆柱单位架写 \(N=(JZ'/(\omega r),p r'/J,-J'/\omega)\)。相对于材料正交架 \((X_s/J,X_v)\)，形算子的一、二项为 \(A=-\omega Z'/J,\ M=p\omega/J^2\)。若 \(B_2\) 为另一对角，则在 \(Z'\ne0\) 处
\[
 B_2=(J''/\omega-p^2\omega/J^3)/Z',\quad
 K=-J''/J .
\]
在平台用已消双根的函数，直接取 \(B_2=a^{-1}\partial_c[(c-c_0)\sqrt Q/J]\)。在两端坡和远直面，\(B_2\) 对初弧曲率 \(0\le\kappa\le1/a\) 仿射，因此焦铅笔仅需真实余窗的两端。64位小数位的整数区间及整数平方根遍历 16,500 个平台盒、38,720 个外坡端值盒，证明
\[
 1\pm R A>.64444,\qquad \det(I\pm R S)>.00615.
\]
每个铅笔均正定，其间的所有法偏也正则。独立浮点复算 121 个周站和 3 个纵站，\(p=0,.4,.8\) 时的焦比分别为 .965211、.962629、.951787；全三 Gram 的最大舍入差低于 \(8\cdot 10^{-16}\)。[全部位置和空间二喷](../scripts/r940_continue_the_positive_side_of_the_Hu_elbow_through_two_moving_parabolic_stations_as_an_exact_open_screw_patch.js)；[有向焦铅笔与远偏线导数核](../scripts/r940_enclose_both_focal_pencils_and_the_offset_meridian_sign_of_the_actual_open_Hu_screw_family.js)。

## 整片未知两足

令 \(\zeta=Z-p\psi/\omega\)。法偏 \(X_\lambda=X+\lambda N\) 的展开方位和半平面坐标为
\[
 r_\lambda=|(r+\lambda N_r,\lambda N_\phi)|,\qquad
 \psi_\lambda=\psi+\arg(r+\lambda N_r+i\lambda N_\phi),\qquad
 \zeta_\lambda=\zeta+\lambda N_z-p(\psi_\lambda-\psi)/\omega .
\]
因为 \(r>.42>R\)，角取连续主分支。由 \((X_\lambda)_s\times(X_\lambda)_v=J\det(I-\lambda S)N\) 的竖直分量，
\[
 r_\lambda\,\partial_v r_\lambda=r\,r'\det(I-\lambda S).
\]
螺旋展开坐标到世界的体积因子为 \(-\omega r_\lambda\)，故
\(\det\partial(r_\lambda,\zeta_\lambda)/\partial(v,\lambda)
=-J\det(I-\lambda S)/(\omega r_\lambda)<0\)。

上弯朝远直段有 \(r'>0\)，远直段则 \(r_\lambda=r_F-\lambda\)。固定半平面半径 \(r_*\)，可用法距满足 \(|\lambda|\le R,\ r_\lambda(v_{\rm edge})\le r_*\le r_F-\lambda\)。左门是一个欧氏范数的次水平集，右门为半线，故为同一区间。上弯每个允许 \(\lambda\) 至多有一个 \(v\)，且在定半径上 \(\zeta_\lambda\) 随 \(\lambda\) 严格减少。到 \(\lambda=r_F-r_*\) 接直段时，其 \(\zeta_\lambda\) 随 \(v\) 接着严格减少。这样上半域单射，下半域由镜像同理。

最后核上下域与角绕数。对上弯 \(c\le-.15\)，偏法的当前径向分量与
\(JZ'/\omega+\lambda[1-J'^2/\omega^2]\) 同号，后式由上述有向核全域 \(<-.06789\)。因此 \(\partial_v\zeta_\lambda<0\) 直到远直段，直段上半部保持正。对 \(-.15\le c\le .18\)，在上弯 \(c\le0\) 的部分有 \(J\ge C,\ D\ge1/(1-p^2/C^2)\)，从而 \(-\zeta'= -Z'/(1-p^2/J^2)\ge -c\)；可直接平方，余量至少为 \((p^2/J^2)c^2(1-p^2/J^2)\)。原顶点高度大于 \(.032+.28+(w-.28\alpha)\cos\alpha>.459\)，这里 \(w=.12\pi,\alpha=3\pi/14\)。在 \(-.15\le c\le0\) 向远面走的降高至多按初弧扣 \(.28(1-\sqrt{1-.15^2})\)。靠开口的 \(0\le c\le .18\) 区长至多 \(.04B\)，且 \(|Z'|<.52,\ 1-p^2/J^2>.787\)，故两段均有 \(\zeta>.425\)。在这段 \(|N_r|<.52,\ |N_\phi|<.52,\ |p|/\omega<.249,\ r>.42\)，总偏失至多 \(R+.249\,R(.52)/(.42-R(.52))<.396\)，故上域 \(\zeta_\lambda>0\)。下域由 \(v\mapsto2v_m-v\) 得反号，只有远直段的中线共有零值，那里也是同一材料点。

从上或下开口至远直段中心的材料距离小于 .711，\(J>1.738,\ \omega<3.65\)，从而 \(|\psi|\le.711(.8)(3.65)/(1.738^2-.64)<.874\)。偏角差至多 \(\arcsin(R/.42)<.70\)。连同 \(|\omega s|<1.46\)，全部实体及其法偏的总方位落入 \((-\pi,\pi)\)。同一世界点给出同一展开角与同一 \(\zeta_\lambda\)，前面所得平面单射先确定 \(v,\lambda\)，最后展开角确定 \(s\)。
