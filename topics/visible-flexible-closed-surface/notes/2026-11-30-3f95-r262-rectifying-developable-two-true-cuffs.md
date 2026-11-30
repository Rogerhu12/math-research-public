# 有限宽非平折展圆袖与真实的双侧端口

取 \(R=131/100,\ |v|\le3/10\)。下述两档均给材料度量 \(dx^2+dv^2\) 的完整嵌入闭圆袖，\(x\) 以 \(2\pi R\) 为周期。这里的几何只涵盖这个有两个边界分量的袖；尚须给具体整闭伸缩族的肩桥、握持区与全法管。

令 \(\phi(u)=u+\alpha\sin(nu),\ \lambda(u)=\gamma\sin(mu)\)，
\(T=\cos\lambda\,e_\theta(\phi)+\sin\lambda\,e_z,\ C'=RT\)。
第一档 \((n,m)=(4,2),~|\alpha|\le1/80,|\gamma|\le1/20\)，第二档 \((2,3),~|\alpha|\le6/25,|\gamma|\le1/1000\)。令 \(d=2\pi/n\)，\(Q=(R_d,-1)\) 表示水平转 \(d\)、竖直取负。\(T(u+d)=QT(u)\)，并且 \(\sum_{j=0}^{n-1}Q^j=0\)。因此真实闭合，选择
\((Q-I)C(0)=\int_0^d RT\,du\) 给 \(C(u+d)=QC(u)\) 而无需数值减均值。

取 \(K=|T'|>0,\ N=T'/K,\ B=T\times N,\ h=\det(T,T',T'')/K^3\)。Frenet 方程给 \(B'=-hT'\)。先取真实空间映射及其平面展开坐标
\[
 Y=C(u)+v(B+hT),\qquad x=Ru+vh(u).
\]
在下面证明的整个参数盒，\(D=R+vh'>0\)，故可全局反解 \(u(x,v)\)。物理 PVA 为
\[
 Y_x=T,\quad Y_v=B,\quad Y_{xx}=T'/D,\quad Y_{xv}=-hT'/D,\quad Y_{vv}=h^2T'/D .
\]
全袖恰为同一平度量，唯一可能非零的主曲率绝对值为 \((1+h^2)K/D\)。由于 \(\det Q=-1\)，\(B(u+d)=-QB(u)\) 与 \(h(u+d)=-h(u)\)，进而
\[
 Y(x+Rd,v)=QY(x,-v).
\]
若相连内套筒也取同一对称，一端物理接缝转为另一端时必须同时加入真实材料移位 \(Rd\)。

**全参数盒。** 令 \(a=\phi'\cos\lambda,\ b=\lambda',\ c=\phi''\cos\lambda-2\phi'\lambda'\sin\lambda,\ d_1=\lambda''+(\phi')^2\sin\lambda\cos\lambda\)。则 \(K^2=a^2+b^2,\ h=(ad_1-bc)/K^3\)。源码用对 \(\lambda',\lambda'',\lambda'''\) 及 \(\phi',\phi'',\phi'''\) 的全局有理数界，对此式和一次导数逐项外包。第一档 \(D>.97158, |k_{\rm princ}|<1.32\)，第二档 \(D>.48747, |k_{\rm princ}|<3.11\)。第二档仍可取明确的非平初态。

对每个 \(v\)，水平投影切向为 \(\cos\lambda\,e_\theta(\phi)\) 且 \(\phi'>0\)，闭合后水平投影严格凸。中圈凸曲线的平面曲率半径为 \(R\cos\lambda/\phi'\)，并具有中心旋转对称。由内外平行凸体，水平支撑至少为该半径下界、水平范数至多为其上界。对袖的其余各圈，只需将 \((3/10)(\sup|h|+\sup|B_{xy}|)\) 从前者扣除并向后者加入；其中 \(|B_{xy}|\le|\gamma|+m|\gamma|/\inf K\)。两档全域得到 \(Y_{xy}\cdot e_r(\phi)>4/5\)。而 \(K(-N)_{xy}\) 的主项为 \(a e_r(\phi)\)，余项大小至多 \(|b\sin\lambda|\)。两档均有 \(K\,Y_{xy}\cdot(-N)_{xy}>2/5\)。于是 \(\det(Y_{xy},T_{xy})>0\) 且全域 \((\arg Y_{xy},z)\) 的雅可比不变号。每个固定 \(v\) 的方位保向一周，在给定方位下高度随 \(v\) 严格单调；这证明完整袖宽的单射。

**第二档的实际支撑运动。** 取 \(\gamma=1/1000,\ \alpha_0=1/100,\ \alpha_1=6/25\)，初末均为非平空间曲线。全部 \(v\) 圈的 \(+x\) 支撑恰在 \(u=0\)，因为水平切向遍历全部法角且 \(\phi(0)=0\)。在该点 \(h=0\)，故整袖的正 \(x\) 支撑为 \(C_x(0)+(.3)|B_x(0)|\)，其中
\[
 C_x(0)=\tfrac R2\int_0^\pi\cos(\gamma\sin3u)\sin(u+\alpha\sin2u)\,du .
\]
\(\cos u\sin2u\ge0\) 于此半周，积分恰为 \(4/3\)；\(\int_0^\pi\sin^22u=\pi/2\)。对 \(\alpha\) 积分时用 \(|\cos(u+\alpha\sin2u)-\cos u|\le\alpha|\sin2u|\)。终初全袖真支撑差至少
\[
 R\left[\tfrac23(1-\gamma^2/2)(\alpha_1-\alpha_0)
 -\tfrac{\pi}{8}(\alpha_1^2-\alpha_0^2)\right]
 -\tfrac{(.3)3\gamma}{1+2\alpha_0}>.17 .
\]
此绝对移动量是对一个真实有边界部件的结论。其余部件可能改变整闭像的水平支撑。

运行 `python scripts/3f95_r262_exact_nonplanar_sleeve.py`，提交 `322c8153dbf61512f1f6838e897eff497c95ffd1`。两档独立测试在真实 \((x,v)\) 上重取物理位置，一二迹有限差分误差小于 \(4.71\,10^{-10}\)，圆周位移加上下翻转的误差小于 \(5.45\,10^{-15}\)，Gram 误差小于 \(5.56\,10^{-16}\)。全域恒等与标量门分别由上述 Frenet 公式和有理界支付。
