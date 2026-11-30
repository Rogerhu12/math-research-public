# 两个正宽非平直纹袖的真实厚闭环面

2026-11-30。本族在原 R390 两个平面脊竖袖的位置装入两个不具有共同平行母线的活动可展袖。两袖在同一个全局材料角中准确等距。闭族全相位 reach 至少 \(3/10\)，初始直径小于 \(2.930141\)，握持 Hausdorff 比大于 \(.05114\)。全闭像的相对固定度量误差经一次更换材料登记从严格大于 \(.37220\) 降至小于 \(.36\)。肩上仍有误差。本条不证明 \(10^{-6}\) 或精确闭解。

## 真实空间脊

\(e(\theta)=(\cos\theta,\sin\theta,0)\)，\(t_0=e'\)，取 \(\lambda=2^{-19}\sin2\theta\) 和单位切向 \(T=\cos\lambda\,t_0+\sin\lambda\,e_z\)。从 \(\theta_*=\pi/2\) 积分。沿用 R390 的 \(f(\cos\theta)\)，写 \(P=(1+\partial_\theta^2)f(\cos\theta)\)，另取 \(Q=\operatorname{sgn}(\cos\theta)(|\cos\theta|-1/32)_+^4\)。以下量对整个族固定一次
\[
 c=\frac{\int_0^{2\pi}P\cos\theta\cos\lambda\,d\theta}
         {\int_0^{2\pi}Q\cos\theta\cos\lambda\,d\theta}.
\]
分母在 \(|\cos\theta|\ge\cos(\pi/6)\) 两段即可给 \(>.84964\)。因 \(\int P\cos\theta=0\)，有 \(|c|<2.89\,10^{-11}\)。在时刻 \(t\in[0,1]\) 置 \(\rho=1+(3t/20)(P-cQ)\)，\(C'= \rho T\)，并令 \(C(\theta_*)=e(\theta_*)\)。\(\int\rho=2\pi\)。\(\rho\) 为 \(\theta\) 的偶函数，\(T_x,T_z\) 为奇函数；\(y\) 坐标由上述矩准确闭合。脊弧长 \(A_t=\int_{\theta_*}^{\theta}\rho\)。

令 \(K=|T'|,\ N=T'/K,\ B=T\times N,\ h=\det(T,T',T'')/K^3\)。\(K\) 是相对于法角的速度。空间脊的曲率等于 \(K/\rho\)，挠率等于 \(hK/\rho\)。\(T(-\theta)=\operatorname{diag}(-1,1,-1)T(\theta)\) 给 \(K\) 偶、\(h\) 奇。于是 \(I=\int_{\theta_*}^{\theta}K,\ J=\int_{\theta_*}^{\theta}hK\) 满足 \(I(\theta+2\pi)=I(\theta)+2\pi\bar K,\ J(\theta+2\pi)=J(\theta)\)。\(\bar K\) 是这个固定角速度的周平均。\(h(\theta_*)=0\)，而 \(\theta=\pi/4\) 的真实三重积为 \(\cos\alpha(\sin\alpha\cos\alpha-4\alpha)<0,\ \alpha=2^{-19}\)。因此 \(T\) 是空间指示曲线，\(B+hT\) 的导数为 \(h'T\)，直纹方向真正变化。

## 完整位置与材料

用原胶囊弧长母线 \(r(s)=-q(s),\ \eta(s)=z(s)\)，特征半宽 \(b\in(.311,106/333)\)，两侧各有一段 \(.60\) 长的 \(r=\pm b\) 直壁。在整个二维闭域上令 \(Z=\eta-rJ,\ F=1-r\bar K\)，以唯一解确定角度
\[
 A_t(\theta)+Z h(\theta)-r I(\theta)=F u,\qquad
 X=C+r N+Z(B+hT).
\]
左边角导 \(m=\rho+Zh'-rK(1+h^2)>.3596060\)，周期增量 \(2\pi F\)。材料图和实体均完整光滑到所需的 \(C^2\)，相位连续。任意 \(r,Z,\theta\) 下由 Frenet 公式准确得到
\[
 dX=T\,[d(A_t+Zh-rI)+I\,dr]+B\,[d(Z+rJ)-J\,dr]+N\,dr .
\]
令 \(a_s=r'(I-\bar K u),\ c_s=\eta'-r'J,\ \theta_s=(a_s-hc_s)/m\)，真实六迹是
\[
 X_u=FT,\quad X_s=r'N+c_s B+a_sT,\quad X_{uu}=F^2K N/m,\quad
 X_{su}=-r'\bar K T+FK\theta_sN,\quad
 X_{ss}=(r''+Km\theta_s^2)N+(\eta''-r''J)B+r''(I-\bar K u)T .
\]
因此在整个两直壁上 \(I_X=ds^2+F^2du^2\)，两端由原 \(C^2\) 母线逐迹接肩。\(I\) 的跨周期增量与 \(\bar Ku\) 抵消。固定 \(u,s\) 的位置相位导等于 \((3/20)[\int(P-cQ)T-T(\theta)\int(P-cQ)]\)。在 \(|u|\le1/256\) 时，\(|\theta-\theta_*|<1/32\) 由 \(m>.3596,F<1.319\)、\(h(\theta_*)=I(\theta_*)=J(\theta_*)=0\) 得到；\(P,Q\) 在此均恒零。取内袖该整轴向段为闭握持域，其所有材料点固定。

## 全域法管

以 R390 同一时刻的平面旧胶囊、未作角换元的 \((\theta,s)\) 为参照。记 \(C_0,\ N_0=-e,\ B_0=e_z\) 为旧量，\(\Delta X=(C-C_0)+r(N-N_0-J(B+hT))+\eta(B+hT-e_z)\)。有理程序逐导估计这个位置差和其前两阶偏导，且将改变的脊速度 \( -(3t/20)cQ\) 计入 \(C-C_0\)。例如 R390 各四次小段的 Bernstein 导控给 \(|P'|<20\)；切向误差 \(j\le4\) 阶由三角级数的卷积一范数得到
\[
 |\partial_\theta^j(T-t_0)|\le 2^j\alpha+
 \frac{5^j\alpha^2}{2[1-(3/2)^4\alpha/3]}.
\]
叉积、标积依 Leibniz 逐项包围；\((|T'|^2)^p\) 的一、二阶由 \(sY'=pYs'\) 和正下界包围。由此 \(\sup|\Delta X|<.000070418\)，并有实际归一法向 \(n-n_0\) 及两方向导数的同一个有理界。

原 \(|v|\le.305\) 管 \(L_0=X_0+v n_0\) 有三个正交坐标速度，其长度下界为 \(\rho_0-b-.305,\ 1-.305\sup|\beta'|,\ 1\)；首项取原脊全时下界。选折线窗 \(\chi=1\) 于 \(|v|\le.30\)，在 \(.305\) 截至零。对原管内空间点置
\[
 U(L_0(\theta,s,v))=\chi(v)\{\Delta X+v(n-n_0)\},
\]
在管外置零。在各光滑块有理求和 \( |U_\theta|/\min |(L_0)_\theta|+|U_s|/\min |(L_0)_s|+|U_v|<.214963\)。连续拼合的分片 \(C^1\) 斜率界给其在整个欧氏空间的同一 Lipschitz 上界。因此 \(\mathrm{id}+U\) 为双 Lipschitz 单射，且在 \(|v|\le.30\) 准确实现新实体法段 \(X+v n\)。紧致闭面任一最近点的连线为真法向，由此得到全族 reach 至少 \(.30\)。与原体逐点的距离不超过 \(\sup|\Delta X|\)，故 \(D_0<2.930141,\ \delta_{\rm hold}/D_0>.0511440,\ \operatorname{diam}H/D_0>.2047202,\ \delta_E/D_0>.0133455\)。商量使用完整欧氏群的 Hausdorff 距离三角不等式。上述量实际覆盖完整两肩和两筒。

## 同一个初相张量上的严格下降

固定整个二维域上的 \(g=I_{X_0}\)，采用上述展开坐标定义。以一参 \(u=A_t(\theta)\) 替换上式的角方程，其余实体相同，作为待比较的原登记。终相内壁中心 \(\eta=0,\theta=2\pi\) 有 \(h=0\)，角列长度为 \(|1-bK/\rho+Zh'/\rho|\)。在两登记的比较中 \(g_{uu}=F^2\) 对所有 \(u,t\) 均相同。利用精确母线 \([e,1/2]\) 上 \(\beta=\pi(s-e/2)/(1-e)\) 的积分给 \(b>(1-e)\cos(\pi e/(2(1-e)))/\pi>.311\)，一参登记的归一真点误差 \(>.37220169\)。

在两参展开坐标中，令 \(k_t=\sqrt{(r')^2+(\eta'-r'J_t)^2}\)。在共同标架，拉回 Gram 的两列等同于上三角矩阵 \(\left(\begin{smallmatrix}1&a_{s,t}\\0&k_t\end{smallmatrix}\right)\) 的 Gram。相对初相的精确三角矩阵由剪切 \(w=(a_{s,t}-a_{s,0})/k_0\) 和对角 \(k_t/k_0\) 给出。原 R390 的8192有向角盒给 \(|\int_{\theta_*}^{\theta} P|<1.36\)，加上 \(|c|\int|Q|\) 即控制改过的速度原语。解角等式给全时 \(w\) 界，而 \(|k_t-1|\le\sup|J|\)。纯剪切的正谱根满足 \(z^2=w^2(1+z)\)；再计入 \(|(k_t/k_0)^2-1|\)，实际有理证书给全域严格小于 \(.36\)。这次改进保持完整 \(g\)、几何及活动口。未推出肩可精确实现该 \(g\)。

复核执行 `OPENBLAS_NUM_THREADS=1 python scripts/3f95_r262_closed_nonplanar_capsule.py`。原始有理核源 SHA-256 为 `752a51edb6ad23e3147ef6ba8ced49a73e7d926b134c2c2e657a086c5d9e0150`。
