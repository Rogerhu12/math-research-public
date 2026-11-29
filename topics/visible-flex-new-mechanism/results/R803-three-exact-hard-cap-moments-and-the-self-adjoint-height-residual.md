# R803　有限硬帽的三个准确曲率矩与非轴高度残差的自伴线性化

取同一已选的旋转材料 $g=m(r)^2dr^2+r^2d\varphi^2$，真实 $a\le r\le b$，两个物质帽端 $m=1,\ m'=0$。$u$ 是实物高度，$s=(1-|\nabla_gu|^2)^{1/2}>0$。可先取各分段足光滑的 $u$；矩恒等在 $C^2$ 且所用有限角导连续的真帽极限下保持。外帽为原水平刚盘，位置、切框和二阶迹为其物质值。内帽高度为 $C_z-r\sin\vartheta\cos\varphi$ 的全部二阶迹，$|\vartheta|<\pi/2$。若帽轴另有水平角，整体旋转所用水平复框即可。帽心实际的水平平移可以由水平发展求得。

以 $D=\det(\nabla^2_g u)_{\rm coord}-K(r^2m^2-r^2u_r^2-m^2u_\varphi^2)$ 记 R748 的坐标残差，$\det(\nabla^2_g u)_{\rm coord}$ 是协变矩阵行列式。本篇取
$$
 S={D\over r m s^3}=r m\,{\det_g\nabla^2_g u-Ks^2\over s^3}.                 \tag{1}
$$
所有辛苦的两个真帽、真实变坡 $m$、每一角参数均在 (1) 内。以下不以离散 $D$ 或区间含零作为全点相容。

## 1　三条完整非线性恒等

用 R748 的外锚平面发展，记 $A=\sqrt{m^2-u_r^2}$，$c=-u_r u_\varphi/A,\ d=rms/A$。取 $\beta(b,\varphi)=\varphi$ 的实提升，沿各物质射线解 $\beta_r=(c_r-A_\varphi)/d$；$P=Ae^{i\beta}, Q=(c+i d)e^{i\beta}$。唯一 $U_r=P,\ U(b)=b e^{i\varphi}$ 给每一个 $r$ 上的周期平面函数。设
$$
 W=\beta_\varphi-(d_r+c\beta_r)/A,\qquad H=U_\varphi-Q .
$$
外端 $W=H=0$，真物理恒等为 $W_r=-S,\ H_r=i P W$。在内端，选居中的水平椭圆
$$
 U_i(\varphi)=a(\cos\vartheta\cos\varphi+i\sin\varphi),\qquad
 \beta_i=\arg(\cos\vartheta\cos\varphi+i\sin\varphi)
$$
并取度数一的连续实提升。这是内盘的真实水平投影，$Q_i=U_{i,\varphi}$。其一、二阶硬迹保证 $(d_r+c\beta_r)/A$ 在内端等于 $\beta_{i,\varphi}$。$Q(a)=e^{i\delta}Q_i$，其中 $\delta=\beta(a)-\beta_i$。$\beta$ 径向常微分式的右侧是周期函数，故它在每个 $r$ 的度数保持一；于是 $\delta$ 有周期实提升且 $\delta_\varphi=W(a)$. 由 $W(a,\varphi)=\int_a^b S(r,\varphi)dr$ 立即有第一个实恒等 $\int S\,dr\,d\varphi=0$。另外，
$$
 \oint Q(a)\,d\varphi=-i\oint e^{i\delta}U_i W(a)\,d\varphi,\qquad
 H(a)=-i\int_a^b P W\,dr .
$$
第一式是沿真实闭合椭圆的分部积分，第二式是从外向内积分。因 $\oint H(a)=-\oint Q(a)$，代回并交换真实三角积分顺序，得到
$$
 \int S\,dr\,d\varphi=0,\qquad \int V S\,dr\,d\varphi=0,\qquad
 V(r,\varphi)=U(r,\varphi)-U(a,\varphi)+e^{i\delta(\varphi)}U_i(\varphi).    \tag{2}
$$
第二式的实虚两部给另两实恒等。所有径积分正向从 $a$ 到 $b$，没有外加面积因子。径向积分 $\int_a^rP$ 是 (2) 中两 $U$ 的准确差。换用带任意固定水平中心的 $U_i+C$ 不改恒等：附项积分正比于 $\oint e^{i\delta}\delta_\varphi=0$。定量估计选居中椭圆。公式用到的两端及支内项连续并有真正图下界；若某径向三导只作分布存在，以原帽二阶迹固定的平滑逼近或两侧弱混导恒等积分，(2) 中只含到二阶的真实量及其径原函数，故仍成立。

若 $S\equiv0$，则 $W=H=0$，故 $dU=P\,dr+Q\,d\varphi$ 是已定外锚的单值原函数。$X=(\mathrm{Re}\,U,\mathrm{Im}\,U,u)$ 的三 Gram 准确为 $g$ 且三个空间周期全闭。内端 $\delta$ 变为常数，$U(a)=e^{i\delta}U_i+C$，其中 $C$ 是一个与材料角无关的真水平中心。$u$ 的三径迹与 $\beta_r$ 式给 $A_r,\beta_r$ 在内端与该刚盘一致，故 $P_r,P_\varphi,Q_\varphi$ 及完整二阶位置迹均相同；外端亦然。在共同反射、与水平基件连续的支上 $\delta=0\pmod{2\pi}$ 且 $C$ 为实，保真标记；一般支应实际读取该刚性自转及 $C$。若预先指定了中心坐标或不属该反射的姿态，须另比较所读值。

## 2　有限倾姿的三维余空间及真实下界

取光滑权 $\omega>0$ 于开径段，可取 $[(r-a)(b-r)]^{12}$。设 $b_u=(1,\mathrm{Re}V,\mathrm{Im}V)^T,\ M_u=\int\omega b_u b_u^T dr\,d\varphi$。在水平基件 $U=r e^{i\varphi}$，$V=r e^{i\varphi}$，$M_u$ 正是 $1,r\cos\varphi,r\sin\varphi$ 的 Gram 矩阵。更强地，令 $\mu=a\cos\vartheta>0,\ P_*=\sup|P|$，选
$$
 0<\ell\le \min((b-a)/2,\mu/(4P_*)),\quad
 \eta=\min(1,3\mu/4),\quad L=\sup_{[a,a+\ell]\times S^1}|V_\varphi|.
$$
真实 $V(a)=e^{i\delta}U_i$ 处处非零且绕原点一度。每个单位水平方向及其反方向因此都达到，其投影分别至少 $\mu$ 和至多 $-\mu$。在每个 $r\in[a,a+\ell]$ 同两个材料角仍分别达到 $\pm3\mu/4$ 的有向支持界，因为 $|\int_a^rP|\le\mu/4$。对任意实三维单位向量 $(h_0,h_\perp)$，顺着 $h_0$ 的符号取该方向，某一角满足 $|h_0+h_\perp\cdot V|\ge |h_0|+(3\mu/4)|h_\perp|\ge\eta$。所以
$$
 \lambda_{\min}(M_u)\ge
 2\min\big(\pi,\eta/(2L)\big)(\eta/2)^2 \int_a^{a+\ell}\omega(r)\,dr>0.     \tag{3}
$$
若 $L=0$ 按无限角宽处理。$L$ 能从实际 $A_\varphi,\beta_\varphi$、帽迹及 $S$ 上界给出：$\delta_\varphi=\int_a^b S,\ \beta_\varphi=(d_r+c\beta_r)/A+\int_r^b S$，再求 $V_\varphi=(e^{i\delta}U_i)_\varphi+\int_a^r e^{i\beta}(A_\varphi+iA\beta_\varphi)$. 同一有界图域与有下界的 $\cos\vartheta$ 因此给统一显式常数。这里不要求真实倾角趋零。

令待解余项只余 $S=\omega\,b_u^T\lambda$（若为共同反射，只余偶的两项）。由 (2)，$M_u\lambda=0$，故 $S=0$。等价地，$\int S^2/\omega=0$。一般用固定坐标模板 $\omega(1,r\cos\varphi,r\sin\varphi)$ 时，相应的异基配对矩阵只在足接近水平等已证域内自动可逆；用真实 $V$ 没有这个有限角坐标损失。对近似解，若 $S=\omega b_u^T\lambda+e$，则 $M_u\lambda=-\int b_u e$ 给三个真低余项的实际误差预算。

## 3　准确自伴的全域变分及投影 Newton 步

以 $L=\nabla_g^2u$，$C=(\operatorname{tr}_g L)g^{-1}-L^{\sharp\sharp}$ 为升过指标的余子式。曲面上 $\operatorname{div}_g C=-K\nabla_g u$；$C L=(\det_g L)\operatorname{Id}$。直接微分 $(\det_g L-Ks^2)s^{-3}$，并用 $\nabla_gs^{-3}=3s^{-5}L\nabla_g u$，得到对任一固定材料变化 $v$ 的精确式
$$
 \partial_uS[v]=r m\,\operatorname{div}_g\big(s^{-3}C\,\nabla_g v\big).       \tag{4}
$$
确切地，一阶梯度系数为 $(-K s^{-3}+3\det_g L\,s^{-5})\nabla_g u$，同时等于 $[2K s^{-3}+3(\det_g L-Ks^2)s^{-5}]\nabla_g u$。这在所有 admissible 真实非轴试件上成立。按 $dr\,d\varphi$ 配对 (4) 就是实对称散度形式，或以 $\omega dr\,d\varphi$ 配对 $\omega^{-1}\partial_uS$。两真帽上 $L=0$（平端 $g$ 的联络与平面极坐标相同，原硬帽高度为真实仿射函数），所以对有界的真实一阶试变、周期角标，边界通量在两端都为零；若在截段上算，要保留该处的通量。形式对称及这些物理边项本身没有指定所有可能奇异扩张的自伴算子域。

具体令 $h$ 为一次真实硬帽图域内的求解步。若投影线性校正得到
$$
 S+\partial_u S[h]=\omega b_u^T\lambda+e ,
$$
其中 $e$ 为保留的线性余项，微分 (2) 给
$$
 M_u\lambda=-\int (0,\mathrm{Re}\,\partial_uV[h],\mathrm{Im}\,\partial_uV[h])^T S
              -\int b_u e.                                                 \tag{5}
$$
若改变内倾角/中心，以上导数是沿保持两实际硬帽迹的路径，包含相应 $\partial U_i$ 和 $\partial\delta$；角度用 $\sin\vartheta$ 作局部坐标使真高度迹为仿射。$P,\beta,U$ 的真实径构造以 $u$ 至多二阶导表示，$s,A,d$ 保持原正下界时有 $\|\partial V[h]\|_\infty\le C\|h\|_{C^2}$。归一曲率式同样在这样的闭小域有真正二次 Taylor 余量。因此 $e=0$ 时，漏出的三维载荷以 $C\|h\|_{C^2}\|S\|_{L^1}$ 控制，更新后的真实点上再加 $C\|h\|_{C^2}^2$。域、权和 (3) 的常数须按同一个有限试件取。若同时搜索材料，(2) 对材料参数仍为恒等，(5) 加入真实 $\partial_pV$ 和 $\partial_p S$；(4) 仅是固定 $g$ 的高度导。

在 R801 的帽共动余场与 R795 的权内，$S^2/\omega$ 可积。以实际已刚转的轴参照帽邻域为例，若 $u_0=X_p^{\rm rigid}\cdot e_z$，真实 $\nabla^2_g u_0=(n\cdot e_z)\mathrm{II}_{X_p}$ 且 $s_0=n\cdot e_z>0$；故 (4) 的主张量是 $s_0^{-2}\operatorname{cof}_g\mathrm{II}_{X_p}$，其主轴仍为原材料的径、纬方向。若加 R801 的 $O(d^9,d^8,d^5)$ 高度余场（此处 $d$ 为端距），径径协变 Hessian 的变化 $O(d^5)$，径角 $O(d^8)$，角角 $O(d^8)$。由材料 $W=O(d^3),\ W'=O(d(1+|\log d|))$，和正的真 $s$ 可得 $S=O(d^8(1+|\log d|))$；这足以对 $d^{12}$ 权作上面的真实配对。有限角与完整两端的变分因此可用于真实 Fourier/径向近似及后继谱—Newton 求解。其余高模非轴谱隙、两谷约束沿轨道的响应、非零幅准确根以及最终宏观阈值均仍需实际控制。