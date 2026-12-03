# R295 — 全角度原 Frenet 可展端口与有限 Fourier 组合

**2026-12-03；Astra-held10-980f70e5-20261202。第 14 节已实际支付同一 bf5e 的完整 C² 肩锥桥：度量误差上界 1.83497958648e−11，几何预算齐全；1e−11 终目标尚未达到，不是课题完成声明。**
原外延始终是完整 Frenet 可展面；固定物理角的径线一般不是母线，不能当成普通直圆锥。原曲线角与材料角分开，所有未知 C⁰/C² 余项均按已付阶数处理。
R296、R297 已支付同场整肩度量与几何；本条第 11 节正式采用真实物理角均值放置，第 14 节给出真正采用的六宽及全角/全径桥证。R298 的整闭族合账和终容差收紧继续。

源码 [certified_developable_terminal_series.cjs](../scripts/resume_980f70e5/certified_developable_terminal_series.cjs)
于 **8da4db5c2dcd3107eca39b2adcf3f3f3ce6aea0d** 推；
独立核对 [verify_certified_developable_terminal.cjs](../scripts/resume_980f70e5/verify_certified_developable_terminal.cjs)
于 **825152a2ade1586ddedeee69bd2212b862ec0e8e** 推。
SHA256 分别为
`78fe3312f538e1af9026eb1ba02868e4bd0c3da7fc1590442c4ca9bdc7f3b8e5`、
`3fcc728d523835576c4a2baa8489d1bbe8a4439f12fb10d82048a17de9aaeb57`。

## 1. 原曲线角、物理角与真径参数

设原闭曲线为 γ(θ)，h=|γ′|，μ 是 h 的完整角圈平均值；
原帽半径 R、坡参数 W、S=√(1+W²) 均保持原有字。
调用既有 common_finite_collar_frenet 的严格原 Frenet 数据，
其中 ψ₀′=h/μ−1，ψ₀(0)=0。
A₀=v/S，T=γ′/h，n 是原帽边法向；r=R 时 X=C_R。

下列 b 是可展母线的剪切，不是 Frenet 公式中另一个常记作 b 的负平方根。
令 P=|γ′|²，D=γ′×γ″，H=|D|²，
tr=D·γ‴，Q=(1+W²)μ²H−P³。下标 θ 表示原曲线角导数。取

$$
 A=3P_\theta H-PH_\theta,\quad
 G={tr\over\sqrt Q}-{A\over2Q},\quad
 f=-{S\mu P\sqrt P\over H},\quad b=fG.
$$

代码用原四阶有限 Fourier 字精确构造 Pθθ、Hθθ、trθ 和 Qθ，
再依乘除法恒等式构造

$$
 b_{\theta_0}={\mu\over h}f
 \left[G_\theta+G\left({3P_\theta\over2P}-{H_\theta\over H}\right)\right],
 \qquad C=-{\sqrt Q\over SP\sqrt P}.
$$

这里 θ₀ 是边界弧长材料角，dθ₀/dθ=h/μ。
对给定 r，取

$$
 t={r^2-R^2\over R+\sqrt{r^2+b^2(r^2-R^2)}},\
 c_s={R+t\over r},\quad s_n={bt\over r},\
 u_0=c_s+b s_n,\quad v_0=b c_s-s_n.
$$

直接恒等式为
(1+b²)t²+2Rt+R²−r²=0、c_s²+s_n²=1、
u₀=(R+(1+b²)t)/r。
物理角 u 与原角的关系是

$$
 u=\theta+\psi(\theta),\qquad
 \psi=\psi_0+S\arctan{bt\over R+t}.
$$

在代码所检查的 R+t>0 分支，arctan 与原 ports.right 的 atan2 相同。
由 ∂_b arctan(bt/(R+t))=t/(r u₀)，得到

$$
 J={du\over d\theta_0}
  =1+{S b_{\theta_0}\over1+b^2}
    \left[1-{R/r\over\sqrt{1+(1-(R/r)^2)b^2}}\right].
$$

所以 du/dθ=Jh/μ。整圈严格 J、r、Q、u₀、R+t 及 Jh/μ 下界均必须为正；
失败即拒绝返回。不能把 θ 直接替换成 u，也不能把数值肩图的活跃 ξ
当全材料角。后续肩端 cut 处 ξ=u 的条件须由原 chart 自身确认。

## 2. 六个真物理 jet

保持原肩的弧长方向 s，使 r_s=−1/S。原可展位置及导数为

$$
 \begin{aligned}
 Y&=C_R+St(A_0+bT),\\
 Y_s&=-(c_s A_0+s_nT),\\
 Y_u&=r(-s_nA_0+c_sT),\\
 m&=Cv_0/J,\qquad n_c=Cru_0/J,\\
 Y_{ss}&={Cv_0^2\over rJu_0}\,n,\\
 Y_{su}&=mn-{Y_u\over rS},\\
 Y_{uu}&=n_c n+{r\over S}Y_s.
 \end{aligned}
$$

最后三式包含原平坦度量 ds²+r²du² 的 Levi-Civita 项，
不能省掉切向项或把 Yss 改成零。
二形行列式严格为零；一形严格为 diag(1,r²)。
这些是原可展公式的代数恒等式，代码的非零残余包络只是有限系列的包围宽度，
不是把该精确可展面改成近似等距面。

圆 γ=(cosθ,sinθ,0) 是独立特例：
b=0，J=1，ψ=0，Y=(r cosθ,r sinθ,−W(r−R))，
Ys=(−cosθ,−sinθ,W)/S，Yss=0。
非圆空间曲线测试另保留了非零 b 与混合二形，不能只用圆例说明一般公式正确。

## 3. 带全部余项的计算代数

沿用已付的权重 (1+|k|/16)²、频率 −512…512、定点尺度 2¹⁵⁰
以及 Ball 的整数卷积。每次乘法舍入和丢弃频率均按同一加权 ℓ¹ 范数进入余项。
本权重可控制角导数 0、1、2；**不能直接对任意 Ball 调用三阶以上导数界**。

新 inverse 只用浮点 FFT 给候选中心，随后用三次中心 Newton 和精确整数缺陷认证。
由于整数舍入会使本应 even-real 的中心出现极小不对称，先把中心替换为对称实部，
将每一个删改系数的原加权绝对值全部加入 err。
这一步是扩大包围，绝不是丢失奇部或尾部。

若 Y 为候选中心、d=||1−aY||<1，普通倒数余项为
||Y||d/(1−d)；逆平方根以 d=||1−aY²||<1 得到同一安全余项。
Y(0)>0 和完整缺陷界固定连续正支，不以有限点正值作为证明。

atan 的奇幂级数截到奇次 p 后，若 z=||a||<1，余项收费

$$
 {z^{p+2}\over(p+2)(1-z^2)}.
$$

## 4. 只对原有限字作非线性组合

composeFinite 接受明确的有限频率及精确有理系数，不接受一个任意 Ball
冒充原有限函数。令 f 的最高原频率为 m，F=Σ|cₖ|(1+k/16)²，
z=m||ψ||。先对原精确有限字构造每个 f^(j)，再算

$$
 f(\theta+\psi)=\sum_{j=0}^{N}{\psi^j f^{(j)}(\theta)\over j!}
                 +\mathcal R_N.
$$

只要 z<N+2，实际使用的统一余项为

$$
 \|\mathcal R_N\|
 \le {Fz^{N+1}\over(N+1)!}\,{1\over1-z/(N+2)}.
$$

代码自选 N 直到该界低于声明容差；各原 Fourier 导数先精确计算再变成 Ball。
这一有限频证明不声称任意加权 C² Wiener 余项都在非线性组合下有同样界。

对于已得的原角差 a(θ)，令 V=dθ/du=μ/(hJ)。
以完整范数得到物理角界

$$
 |a|,\qquad \|V\|\,|a_\theta|,\qquad
 \|V\|^2|a_{\theta\theta}|+\|V\|\,|V_\theta|\,|a_\theta|.
$$

真正肩部的 Cartesian、body 后验 C⁰ 或角导数误差须在此后独立收费；
不得通过微分 E、Z 常数球制造未知高阶误差界。

## 5. 已真实执行的核对与目前边界

2026-12-03 07:14 UTC 前后，根在可用 V8 执行环境真实运行 verifier：
**1278 项断言通过**。包括：

- 圆的六个 jet，每个分量在八个代数角上核到二阶角导数；
- 非零 ψ=(sin2θ)/128 的两类有限组合，独立用有理 Taylor 的
  sin/cos 与 √(1/2) 包围核对值、一阶、二阶；
- 人为加入不对称整数中心后，倒数仍包含全部改动；
- 一枚非圆空间曲线，以及当前 bf5e 原完整字的端口公式；
- 独立原 ports.right 浮点诊断最大差
  **5.03597163969971e−13**。浮点诊断不代替严格全角余项。

原 bf5e 完整字按 joint.words 一次安装后，canonical SHA256 实核为
**bf5e0d8d767f1eb58a012865a5642cbbc1c88d9ca7d1906af3bbf25af4d7ecb9**。
诊断半径 6156127417091891/10¹⁶ 是有理测试参数，
**尚不是原 meridian 端点的严格取值**。
取该半径精确值时，一形零恒等式的最大计算包围为
**1.070619521180675e−17**；
这只是内部计算精度诊断。

另对该诊断半径加 ±10⁻¹⁵ 的常数不确定度，整圈仍有
J>0.77445744、Q>1.1771978e−6、u₀>0.99734798；
||ψ||<0.12682369，||b||<0.24353059，atan 截到 37 次。
它说明本接口可处理当前非圆原输入，不证明实际肩部接缝预算。

实际接缝消费必须同时绑定自身 field、完整 raw/control、真物理 cut 与 r 包围、
constant-slope branch、实际均值规范和竖移。
原 g 的恒坡上界是 r_c≈0.619017322133606，
几何证书的 r≤.62 包络不能延长原度量恒坡域。
保持原赤道 z=0，整枚上帽和可展段采用同一个固定 d e_z 平移；
之后才反射未标记北图，再加上三、下一的固定标记。
终端真后验残余、混合 Hermite 桥及全空间误差仍为 open 中当前工作。

独立几何审查另在V8真实核完18个圆的整Fourier六jet包含关系、
一个常角移组合的完整Fourier加法恒等式（截阶24/21）、
5个有理圆点的原非偶输入倒数/逆平方根包围及6个非法输入拒绝。
它使用不同的圆参数W=1/16、独立2^-240整数平方根与40项有理三角级数，
不把有限点核对当上述整Fourier包含证明。
源 audit_developable_terminal_series.cjs 已推
**ee232c57a32e2da5178b7b1f82261236c8389155**，SHA256
**7d01819d1240017e7f6bb27b2297e95c4a4b54ba20ad3e03628596977dd21137**；
该源固定检查新端口和三个既有代数源码的SHA，未构造新候选场。


## 6. 高频有限组合的稳定求值：同一多项式的 Horner 形式

首次版本用显式 ψ^j 再乘 f^(j)/j!；所有舍入界仍有效，
但高频输入会把很小幂在2^-150网格的绝对舍入尾严重放大。
本次只换同一有限Taylor多项式的求值顺序：

$$
a_N=f^{(N)}/N!,\qquad
a_j=f^{(j)}/j!+\psi a_{j+1}\quad(j=N-1,\ldots,0).
$$

每个 f^(j)/j! 的原系数先作精确有理运算，再转定点；
每层乘法的完整舍入/截频尾仍收费，第4节解析Taylor余项完全不变。
没有换输入、换曲面或减少误差项。

源提交 **a2ab3fecb74e5f2ae33d47dc2a2415eaac95a6fc**，当前terminal源SHA256
**e44fb0d396d78924c4b68df51c033b6f5d15b09799d8dc0733f25d2c3a53a428**。
原78fe源作为先前有效但可能过松的实现保留于历史提交。

实际V8用第5节带r±10^-15不确定度的同bf5e诊断phase，
对原有限函数 f(u)=cos(192u)/10^18 比较两种顺序。
两者都自动取N=99，解析尾同为1.0662376194770628e−35。
旧返回上界2.885902665000739e9；
Horner全值上界5.833141010846731e−18，
其中总算术/余项误差1.396876430815361e−19。
该例仅证明当前组合求值的稳定性改进，不是原肩的实际端口数据。

新版重新真实执行第5节同1278项独立核对，全数通过。
正在运行的角盒工作流内旧源核验已完成，保留其原冻结源回执；
不能把这次实现变化改写为那个旧运行的源。


## 7. 不微分 C⁰ 后验的显式端口九 jet

新增 [uniform_shoulder_terminal_jets.cjs](../scripts/resume_980f70e5/uniform_shoulder_terminal_jets.cjs)
保留每个有限 Fourier 中心及其 **C⁰ 上确界误差**，将这种值显式标记为 Uniform。
底层整数 Ball 的加乘仍安全：中心的加权范数上界控制普通上确界，
交叉项和截频舍入均向外收费。代码拒绝把 Uniform 后验球提升为加权输入或直接微分。

仅对原有限字先精确构造 $f_u,f_{uu}$，再以第4、6节组合。
对原已付加权函数 $a(\theta)$，转物理角只用
$D_u=V D_\theta$ 与
$D_u^2=V^2D_\theta^2+VV_\theta D_\theta$。
二阶权重余项的 $d$ 阶角导代价为 $16^d\mathrm{err}$，仅用于 $d=0,1,2$；
实际帧误差 $E$、位置误差 $Z$ 以及 body 的 $A,B,A_u,B_u$ 始终另行收费。

在原 chart 已不活跃、原 meridian 真正满足 $r_{ss}=0$ 的端点，
记真 body 量为 $(a,b,c)$、$(P,Q,S_b)$，这里 $S_b$ 与坡参数 $S$ 无关。令

$$
\alpha=r_s+c,\quad \beta=M-b,\quad \gamma=N/r+a,\quad
L=M^2/N .
$$

采用原正交标架 $(A,T,n)$，由原发展方程直接得到

$$
\begin{aligned}
A_u&=\alpha T+\beta n,&
T_u&=-\alpha A+\gamma n,&
n_u&=-\beta A-\gamma T,\\
A_{uu}&=-(\alpha^2+\beta^2)A+
(c_u-\beta\gamma)T+(\alpha\gamma+M_u-b_u)n,\\
n_{uu}&=(-M_u+b_u+\gamma\alpha)A+
(-\beta\alpha-N_u/r-a_u)T-(\beta^2+\gamma^2)n.
\end{aligned}
$$

另有

$$
\begin{aligned}
X_u&=PA+(r+Q)T+S_b n,\\
X_{uu}&=P_uA+PA_u+Q_uT+(r+Q)T_u+(S_b)_un+S_bn_u,\\
X_{ss}&=Ln,\quad
(X_{ss})_u=L_un+Ln_u,\\
(X_{ss})_{uu}&=L_{uu}n+2L_un_u+Ln_{uu}.
\end{aligned}
$$

$L_u,L_{uu}$ 通过原有限 $M,N$ 及其一、二角导的商法则构造。
因此得到三个子包
$(X,X_u,X_{uu})$、$(X_s,(X_s)_u,(X_s)_{uu})$、
$(X_{ss},(X_{ss})_u,(X_{ss})_{uu})$；
最高未知后验只用了已有的一阶 body 误差，
没有凭空要求或制造 $E_u,Z_{uu}$ 等界。

### 法向/切向投影的完整误差

对每个径向 jet，设 $\delta$ 为肩与平移后原锥的差，
三个显式角导的中心为 $\widehat\delta_d$，
真实向量差满足 $|\delta^{(d)}-\widehat\delta_d|\le\rho_d$。
取原锥端口真单位法向 $n_0$，令 $n_1\ge|(n_0)_u|$、
$n_2\ge|(n_0)_{uu}|$。法向标量 $\delta\cdot n_0$ 的三项后验代价为

$$
\rho_0,\quad \rho_1+n_1\rho_0,\quad
\rho_2+2n_1\rho_1+n_2\rho_0.
$$

向量投影 $\Pi=n_0n_0^T$ 及 $I-\Pi$ 都具有算子范数1，
且 $|\Pi_u|\le2n_1$、$|\Pi_{uu}|\le2n_2+2n_1^2$。
所以两个向量投影共用的三项代价为

$$
\rho_0,\quad \rho_1+2n_1\rho_0,\quad
\rho_2+4n_1\rho_1+(2n_2+2n_1^2)\rho_0.
$$

中心函数仍在完整 Fourier 代数内计算。
这一步避免在 $\delta-\Pi\delta$ 中重复收取同一 C⁰ 误差，
并未删除任何角导或法向变化项。

### 已执行核对、实际字读取与续算身份

当前 Uniform 源在 **e8582e1ee40cfe83d5f4287bc87d8ef226d67b0c**，
SHA256
**47f8f721d9cf79951fee18939ff80e4c52fa634cb31d1c2d23cbf4020eaea62b**。
[独立核对源](../scripts/resume_980f70e5/verify_uniform_shoulder_terminal_jets.cjs)
在 **4e3edeeb04d9e86c0deeac6c3cb37d9331904726**，
SHA256
**bba353d292f8015d74124c298a481695c3287215672b715f3d44148bbdb1cacb**。
真实 V8 已通过 **177** 项断言，包括完整圆 Fourier 包、
非零 $M=2/7,N=-3/11$ 的独立转动标架公式、
只给 C⁰ 帧/位置误差时的108项点包含及六项拒绝守卫。
非零标架例的27分量全函数差界不超过
$1.961817850054744\times10^{-44}$。
这些核对验证公式和语义，未冒实际 bf5e 端口结果。

实际提取器
[extract_paid_shoulder_terminal_packet.cjs](../scripts/resume_980f70e5/extract_paid_shoulder_terminal_packet.cjs)
已在 **bc23eb16283ddf41081bb93126787922d610bb1f** 保存，
SHA256
**3642f33be04ad24983a3eaf47e344f2e6f17b27bdc9a18d079feb33fa30530fd**。
它逐项绑定 R296 自身整肩与同 bf5e Cartesian 工件；
body 的第 $k$ Laurent 系数对应物理频率 $2k$，Cartesian 对应 $k$。
原 $M,N$ 在准确 cut
$7182982917234425/4503599627370496$
上评价；其原格内有理坐标不得以最后存储节点替换。
真实 meridian 的 $r,r_s,r_{ss}=0$、共同 mean、原字和完整1182格均先核身份。

消费者
[certify_paid_shoulder_terminal.cjs](../scripts/resume_980f70e5/certify_paid_shoulder_terminal.cjs)
已在 **33d6bb5ee805992d42d704b1a66f093d87b653b4** 保存，
SHA256
**c474ca627e215f6a50e4db2696f8d6797b3351185f83f586a6be4928619e76a2**。
30次原有限组合各自保存完整系列/误差；
缓存同时绑定完整 packet、源码、实际运行时及整个 phase Ball，
不是只比一个显示小数或原半径中心。所有原packet依赖源与已付metric/frame源必须存在并逐字匹配，缺项拒绝。完成回执可以逐字复用；
未登记的残留文件保留并拒绝静默覆盖。

工作流 **852ae505058bf1624293f30a4bc4ee9f1ccd29b6**
只在自身 frame run47052684562 成功后消费，
另严格指定已完成 metric run47048069684/art15695486759。
实际真端口回执、六个桥宽及全闭图尚未返还；
本节付清的是显式后验消费公式与实现，不是完成声明。


2026-12-03 08:03:57 UTC，实际端点 run **47063193927**、
job **144103530641** 已由自身 frame 成功事件触发，
并已通过原 cut 提取进入30次组合。该运行冻结源为
**852fdea8b2cef6350b1ad731e4a26219fedd25ff**，
用首版提取器b8415fdf/消费者2d2eae45，早于上述bc23/33d身份守卫增强。
后两次仅增强必须存在的源匹配，不改变数学代数或原输入；
仍须核回实际旧运行中的全部依赖，不把新工作流源改写为旧运行源。
保存原回执/组合缓存，不因后来身份守卫变化重算已付数学。


## 8. 实际终端回执与只收真实角 C⁰ 尾的改进

首个实际消费者 **47063193927** 已于08:12:49 UTC成功保存42个文件，
artifact **15698861674**，ZIP 500696字节，SHA256
**da9745eec128d0087de0ab4bd4470211cd9b1b93e6ec376ca76f20bd21d6f816**。
完整packet SHA256为
**7d1b961ce1f08d5494f16c961d19121a7f1e15a074b183ac360c8676fbbdc0cc**；
原目标及phase分别为
**03e6532fe00f6e665ecf5c837a855e1e4d550cd60ea8c072bd528bc2991cac36**、
**0dfe58751a8a41da63b9aaf46b13c5753376195ac32d51be3356e2004c57a194**。
实际原格端点参数恰为1/1，但提取器仍用准确cut公式计算，
没有预设所有场的末点都相同。真实半径误差是严格正的准确小有理数，
其显示小数0仅因80位显示截断，不得据此把原$r$改为一个二进制数。

该完整回执 **819f9e02b7a750cbcad6a4dd3d83b9f27c3aa95e3033c173aaa6555fa5c87338**
是有效但过宽的包围，不是桥预算。
18个$M,N$及Cartesian组合的余项均小于$3\times10^{-15}$；
body试场最高物理频率是384，后12个全局加权Taylor组合发生很大尾界放大，
原C⁰余项约$10^{-4}$–$10^{-3}$，一阶角导余项约$.04$–$.42$。
这些宽界完整保留，不能删除后宣称原运行已达接缝精度。

### 有限高频的真实角上确界恒等式

若原有限函数为 $f(u)=\sum_k c_k\chi_k(u)$，$\chi_k$为sin或cos，
先在原有限字上取$d=0,1,2$阶导，再按一个明确整数$K_0$分段。
对任何**实值**物理角$u(\theta)$，

$$
\left\|\sum_{k>K_0}c_k\chi_k^{(d)}(u(\theta))\right\|_\infty
\le \sum_{k>K_0}|c_k|k^d.
$$

右边是全部原高频字的准确有理和，不依赖角映射的复杂程度。
低段仍用第6节的完整加权组合。两段之和作为Uniform C⁰包使用，
不将高段的此C⁰球冒作加权C²余项，也不在组合后微分它。
每个所需原角导都独立先取导后按同式收费，故没有删除任何原系数。

实现
[compose_original_finite_uniform.cjs](../scripts/resume_980f70e5/compose_original_finite_uniform.cjs)
在 **4c97e2e9d9c82ce4177bf915954b2011d24b19cc**，SHA256
**d46fedbdef8ad88c69fd217d2603989c32458400770f5b3f4624f20c4c913814**。
Uniform接口只新增一个明确返回C⁰对象的body回调，
在 **02f503b18c0845170d77dfd2ae53a7623fe1c70b**，SHA256
**7988930b56ad36e9deab0da375ca6226d1989708f114b530a32f9dc13d431539**。
原177项真实V8核对再次全部通过，另有12项精确有限尾/语义拒绝检查。

### 同一个已付输入的定价，不是新的曲面或精化层

首个$K_0=96$消费 **47065830441** 已实际成功，
artifact **15697844589**，ZIP SHA256
**d98282456b59dcbb9612589a01b57b1687859e5afbef56714cfb1fd7c77d9df5**。
其回执SHA256
**e587f501e45133bf08395754a30c8ec52238afc268aefacf93332d047fc46063**，
只重算12个body低段，**原18个组合、原目标、全部packet逐字复用**。
旧全角几何的C⁰误差仍为$E_m\le3.94597\times10^{-10}$、
$Z_m\le7.14213\times10^{-10}$，未在此步骤设为零。
另存的零Cartesian误差表明确只是定位贡献的条件诊断，不是实际端口证。

这个准确尾账本显示，$b$在频率96以上仍有
$4.469196717208867\times10^{-10}$的真实有限系数和，
$S_b$还有$3.484242192935213\times10^{-12}$。
因此96不足以给本桥所需精度，不能把这些字称为可忽略噪声。

后继 **698ae3ff21d80097aa2d5c877fa1f5088d020632**、
消费者SHA256
**b184746bf3a129cd976581b5831678c55307558bfa6589e9abd552d3fdf664a2**，
只计算$K_0=96,128,160,192,224,256$的上述准确有限尾和，
选择首个不超过$10^{-20}$者；若皆不够则保留256并完整收费余尾。
未选段不执行组合。这是同一有限函数的求值安排，
不是截掉高频后的新场，也不计为表示精化。
冻结workflow **dcc7e66802903255fe1fd1a0c10419a0aaaa71fa**正在消费原小包。

本题已付肩的几何已由
[R297](R297-bf5e-paid-cartesian-geometry.md)合齐，不能因端口需要更紧估计而重付。
目前真正剩余的是同场端口的有针对性后验与实际C²桥度量；
全局$E_m,Z_m$粗界不构成真实误差下界。


## 9. 已完成的原有限高频 C⁰ 组合收紧

run 47066386239 实际成功。artifact 15699787220 的 ZIP SHA256 为
**f9989c149c51356a926bc12b8fed8d3c3734f2f87947f7f8734658f3e3df33a2**；
uniform-terminal.json SHA256 为
**093e7febe6cda254b3efb92a4d3bb61fb842d77756554e7fc129137b88782370**。

它完整保留第 8 节的原 packet、目标及 18 个已付加权组合，只对 12 个原 body 值或其先行准确角导使用有限高频 C⁰ 分裂。每个原系数都保留在低频组合或高频绝对和中。准确有限尾从 96、128、160、192、224、256 的列表选择；本次全部选择 256，超过 256 的原系数仍完整收费。全值运算误差不超过
$1.2488606099232244\times10^{-16}$，先行一阶角导的运算误差不超过
$3.8423806562178365\times10^{-14}$。
这些是 Uniform 的 C⁰ 半径，不能提升为加权 C² 余项，也不能再次微分。

原逐坐标后验费用使该运行的实际位置界仍很松；报告中另列的零 Cartesian 后验只用于定位费用，明确不是实际肩部证书。后继改用下面的单个 Euclidean 向量后验，不删除原 A、B、Au、Bu 或任何算术误差。

## 10. 单次计费的 Euclidean 九 jet 后验

新增 structured_uniform_terminal_jets.cjs，
源码 SHA256
**6a7ea9d76c2656375c46a5dd8fabeab8e3851cc4b72cbf2d3231c87c7ca79713**。
原 $F=(A,T,n)$ 准确正交。$E$ 在本节是
$\|F-\widehat F\|_{\rm op}$ 的上界；既有 Frobenius 上界可用作其上界，
新的 operator 上界不能冒称 Frobenius 上界。
原 body 的 $A_m,B_m,A_{u,m},B_{u,m}$ 均是三维 Euclidean 后验。

以下所有带帽量是原完整有限字及其显式导数，组合和运算的余项仍单独付清。
令 $\widehat\Omega$ 为第 7 节的反对称连接矩阵，
$\widehat v=(\widehat P,r+\widehat Q,\widehat S_b)$，
$\omega\geq\|\widehat\Omega\|_{\rm op}$。定义

$$
D_2=A_{u,m}+A_m(2\omega+A_m),\qquad
Z_2=B_{u,m}+(\omega+A_m)B_m+A_m\|\widehat v\|.
$$

因为 $\|\Omega-\widehat\Omega\|_{\rm op}\leq A_m$，
矩阵平方差的代数恒等式给出
$\|\Omega^2+\Omega_u-\widehat\Omega^2-\widehat\Omega_u\|_{\rm op}\leq D_2$。
同理，位置二阶角导的 body 差至多 $Z_2$。
记 $e_1=(1,0,0)^T$、$e_3=(0,0,1)^T$，各行三项依次是角导 $0,1,2$，
可给原九 jet 另加以下一个向量半径：

$$
\begin{aligned}
\rho_X={}&\left(
 Z,\quad
 B_m+E\|\widehat v\|,\quad
 Z_2+E\|\widehat\Omega\widehat v+\widehat v_u\|
 \right),\\
\rho_{X_s}={}&\left(
 E,\quad
 A_m+E\|\widehat\Omega e_1\|,\quad
 D_2+E\|(\widehat\Omega^2+\widehat\Omega_u)e_1\|
 \right),\\
\rho_{X_{ss}}={}&\left(
 |L|E,\quad
 |L|A_m+E\|L_ue_3+L\widehat\Omega e_3\|,\right.\\
 &\left.
 2|L_u|A_m+|L|D_2+
 E\|L_{uu}e_3+2L_u\widehat\Omega e_3+
 L(\widehat\Omega^2+\widehat\Omega_u)e_3\|
 \right).
\end{aligned}
$$

这里 $L=M^2/N$ 与其角导是原准确量。计算中心时先把后验设为零，
保留原有限计算的每一个算术半径，再加入这一个向量后验。
法向和切向正交投影均按 operator 范数 1 收费；
ambient 输出也加入同一个后验，不能因不作投影而遗漏。

verify_structured_terminal_vectors.cjs 的 SHA256 为
**46d9a58ee30b7922a03bf3ee4a637b0fd11999e85159ee15350fff19e4cc3d08**。
实际 V8 核验通过 74 项准确检查及 2 类非法后验拒绝；
其中 63 项分别激活 frame、position、A、B、Au、Bu 和全部扰动，
在非零 M 的准确矩阵例上逐一包含全部九 jet。另有准确圆及纯 position/frame
后验在 ambient 输出中的检查。这些是公式核验，不能取代同 bf5e 的实际消费。

[原终端两轴后验](../notes/terminal-two-axis-posterior.md) 第 8–9 节已经实际支付
同一 packet 的新 operator 和位置原函数界。run 47069528444、
artifact 15700107683 的 ZIP SHA256 为
**affe74824cd46d8baaab48631dee74181c959b99db49ea878e97ee7969de2deb**；
terminal-operator-primitive.json SHA256 为
**2a673e4d171414c06e227b4bade02d6ac1be01f26455cbad0494383c981e37e7**。
128 频有限验证返回原完整 256 频迹后，
$E\leq3.760626585727\times10^{-12}$，居中位置三维误差
$\leq5.701269761724\times10^{-12}$。
全部 body 384 频保留，完整删除费用已付；原曲面和原 shoulder 字未变。

## 11. 正式采用真实物理角均值作为自由竖直放置

从本节起，这一 bf5e 最终候选配方采用准确常数

$$
d_*=\frac1{2\pi}\int_0^{2\pi}
 \bigl[X_z(s_m,u)-C_z(r_m,u)\bigr]\,du.
$$

$X$ 是原赤道高度为零的真实肩解，$C$ 是未平移的同原可展外延；
整枚北帽与北锥使用同一个 $d_*e_z$，随后反射未标记上图，
最后添加上三、下一的原固定标记。它只固定原本自由的刚性竖直放置，
没有改变 $M,g_*$、raw/control、肩场、帽场或原曲线。
旧二进制
$d_0=-658234538667/144115188075855872$
从此仅为历史或有限显示参考，不把它称为真实均值。

第 8 节原完整端口回执对旧 $d_0$ 的原位置差已给出有效统一界
$1.2379285550082906\times10^{-9}$。对真实物理角平均即得

$$
|d_*-d_0|<1.238\times10^{-9},\qquad |d_*|<5\times10^{-6}.
$$

因此新的准确放置已有自身区间来源。原帽/锥的半径上界只需加
$5\times10^{-6}$，支撑下界只需减同一数；度量、曲率不变。
不能把角向 BVP 的居中误差当成对旧 $d_0$ 的绝对误差。

对名义有限差 $\widehat\delta_z=\widehat X_z-C_z$，
新消费者计算并减去同一个物理角均值。因为原目标用 $\theta$ 表示，
必须使用

$$
\operatorname{mean}_u\widehat\delta_z
 =\frac1{2\pi}\int_0^{2\pi}
 \widehat\delta_z(\theta)(1+\psi_\theta(\theta))\,d\theta.
$$

它由 Uniform 乘法后的完整 Fourier 零系数包围；
乘法、截频、Jacobian 及 C⁰ 余项全数收费。
减均值仅作用于位置行的零角导竖直分量；
$s,u$ 的其他显式导数完全不改。
再加入原 BVP 对
$(X_z-\widehat X_z)-\operatorname{mean}_u(X_z-\widehat X_z)$
的居中后验，正好得到采用 $d_*$ 的真实端口位置差。
并非用 raw-$\theta$ 平均，也没有把未知 C⁰ 余项当成零均值。

当前 uniform_shoulder_terminal_jets.cjs SHA256 为
**99c7f907dd2d6991f9f323f183fc8ea3d6601b47f6b0979234a29ed0f33ffdcb**，
源提交 **4dbadaa542773263af5fe3658dff2f13fc9d2921**。
verify_physical_mean_terminal.cjs SHA256 为
**fe728821087ad37cf01474f2fe317cef9b8bda3e891f005b441f1c7c339d59b4**。
实际 V8 通过 15 项检查及 2 类错误放置拒绝，
包括非零 $\psi=\sin(2\theta)/8$ 时
$\operatorname{mean}_u\cos(2\theta)=1/8$、
任意竖直常数和 C⁰ 均值误差。这一非零 Jacobian 例可区分真实物理平均与
错误的 raw 角平均。

最终 Hermite 桥的准确系数始终定义为
$X(s_m,u)-[C(r_m,u)+d_*e_z]$ 及同一原真实两阶 $s$ 导数之差；
各自再投影到原切口法向与切平面。有限 packet 中心不是桥的准确系数，
只用于严格包围和数值网格显示。尚未付清实际桥度量/几何前，
完整闭族完成标志保持 false。


## 12. 真实均值与向量九 jet 的同场联合实际消费

consume_structured_mean_terminal.cjs 的 SHA256 为
**574b341156b2adf2746b3809a0720af372a3d573dc7a42d4a9428efd605788c2**。
实际 run 47072135879、job 144133972580 成功；
artifact 15700534383 的 ZIP SHA256 为
**e641712066560bfd7cf5254383f5cfd5f5855fccc23a2ace4229ca9fd9734ffc**。

structured-mean-terminal.json SHA256 为
**fc6ca1333d461c4e37e5340621fefc94d761ed2080dd041ec1fd175cc9aa4a38**；
centered-finite-differences.json SHA256 为
**6569109220c42abe0ca1e6f2f261eb2af59497a859120aa37587ee081573bdc0**。
它逐字复用原 18 个加权组合及 12 个 C⁰ body 组合，
新增组合数为 0，原 packet、canonical、field、准确 cut 及两个源链全数绑定。
Node 24 实际运行了第 10、11 节的两组独立核验。

真实 $d_*$ 的区间由原绝对位置后验与名义有限物理均值合成，
再与第 11 节已付的旧 $d_0$ 区间相交。
共同分母为
$D=1766847064778384329583297500742918515827483896875618958121606201292619776$；
分子下、上端分别为

$$
-8071193966304255429185067749106398800439600749374823168888525090817,
\qquad
-8068670154346438261136521759507433735489235213967277357746070425599.
$$

两端均严格在 $(-1/200000,1/200000)$ 内。
报告的 placement.interval 保留上述准确有理数；
显示值不是连续曲面的重新定义。

该次真正肩后验使用第 10 节 operator/位置原函数。
九 jet 的实际切向上界如下；每格依次为 $u$ 导数 $0,1,2$：

| 原 $s$ 导数阶 | 切向三项统一上界（显示数） |
| --- | --- |
| 0 | $(5.99234\times10^{-12},\,5.54036\times10^{-12},\,1.21322\times10^{-9})$ |
| 1 | $(4.29069\times10^{-12},\,1.80778\times10^{-11},\,1.72224\times10^{-9})$ |
| 2 | $(6.94287\times10^{-14},\,4.18568\times10^{-12},\,3.12782\times10^{-10})$ |

这些数已含真实后验和全部有限余项，并不是把 E/Z 置零的诊断。
但这个统一向量账仍未支付要求的桥度量预算；不能据此写完整闭族成功。
后续空间 skew 与单位 Gram 收紧沿
[两轴后验第 10–12 节](../notes/terminal-two-axis-posterior.md) 继续，
原名义有限中心包不重求。

实际 git pull 于 2026-12-03 09:02:56 UTC 读到
**02be5ca20e5910328b3647b68469ac64c2c0cfac**，
两 README 相对已读基线均无变化。

## 13. 按真实支撑区间合账的肩锥 C² 桥估计

新增 segmented_cone_bridge.cjs，当前 SHA256 为
**139daf7921927efe045f41188acf01579dd71eb528ed5b1b8c113e77f51a53cb**。
下面给出它的充分估计；尚未声称任一实际端口输入已经达到所需预算。

写 $x=s-s_m\geq0$。参考面为准确原锥
$C(s,u)+d_*e_z$，其准确度量为 $ds^2+r(s)^2du^2$。
在切口原单位法向 $n_0(u)$ 上分解真实两 jet：
$\delta_j=a_jn_0+T_j$，其中 $T_j\perp n_0$。
用六个各自的准确正宽度定义

$$
E(x,u)=\sum_{j=0}^2
 \left[k_{j,N}(x)a_j(u)n_0(u)+k_{j,T}(x)T_j(u)\right],
\qquad
k_{j,\cdot}(x)=h_{j,\cdot}^{\,j}H_j(x/h_{j,\cdot}).
$$

核在 $[0,1]$ 外向右延拓为零。
普通核为

$$
H_0=(1-t)^3(1+3t+6t^2),\quad
H_1=t(1-t)^3(1+3t),\quad
H_2=\tfrac12t^2(1-t)^3.
$$

只有零阶切向核可采用 R254 已有的三段四次核，
端层相对宽 $1/64$，中段斜率为 $-64/63$。
每个核在左端的 $0,1,2$ 阶 jet 恰为相应单位向量，
右端三项均零，各内部片接到二阶。
因此 $C+d_*e_z+E$ 在左侧准确接原真实肩的完整两 jet，
右侧准确接回原锥。此处使用的是准确函数差；有限中心包只给下面的界。

对一个法向项，设
$A\geq|a|$、$A_u\geq|a_u|$、$A_{uu}\geq|a_{uu}|$、
$n_1\geq|(n_0)_u|$、$n_2\geq|(n_0)_{uu}|$。
在任一闭径区间上，令
$f,f_s,f_{ss},f_x,f_{xs}$ 分别上界
$|k|,|k'|,|k''|,|xk|,|xk'|$，
$r_-$ 是同区间的真半径下界，$K_0$ 是原锥曲率上界。
因为 $n_0\perp(n_0)_u$，

$$
d_N\leq
\sqrt{(f_sA)^2+\frac{f^2}{r_-^2}(A_u^2+A^2n_1^2)}.
$$

沿真弧长的法向转动至多 $K_0x$，故相对原正交切标架，
第一度量项的一半可以取

$$
b_N=
K_0\sqrt{(f_{xs}A)^2+(f_xA_u/r_-)^2}
 +fAn_1/r_-.
$$

这保留了 $xk$、$xk'$ 的实际多项式，不以一个全宽上界再次放大。
切向项则可取
$d_T=b_T=\sqrt{(f_s|T|)^2+(f|T_u|/r_-)^2}$。
同一径区间上令 $d=\sum d_N+\sum d_T$、
$b=\sum b_N+\sum b_T$，得严格相对度量上界

$$
\varepsilon_{\rm bridge}\leq2b+d^2.
$$

二阶估计使用原度量的协变 Hessian，而非漏掉极坐标连接项。
对每项定义
$U_1=\sqrt{A_u^2+A^2n_1^2}$、
$U_2=A_{uu}+2A_un_1+An_2$
（切向项直接使用 $|T_u|,|T_{uu}|$）。
若 $|r_s|\leq c$，其 Hessian operator 上界可取

$$
H_{\rm term}=
\max\!\left\{
 f_{ss}A,\;
 \frac{fU_2}{r_-^2}+\frac{cf_sA}{r_-}
\right\}
+\frac{f_sU_1}{r_-}+\frac{cfU_1}{r_-^2}.
$$

令 $H$ 是六项之和、$p=\sum fA$。
若 $\varepsilon_{\rm bridge}<1$、$d<1$，则

$$
K_{\rm bridge}\leq\frac{K_0+H}{1-\varepsilon_{\rm bridge}},\quad
|n_{\rm bridge}-n_C|\leq\frac{2d}{1-d},
$$

$$
R_{\rm bridge}\leq R_C+p,\qquad
\sigma_{\rm bridge}\geq
 \sigma_C-R_C\frac{2d}{1-d}-p.
$$

本核先把所有六个宽度、核内部节点及其有理细分合并成一个闭区间分割，
每格再用准确 Bernstein 系数包围所有 $k,xk$ 及显式导数。
只有**同一格**的费用相加，最后才取各格最大值；
不会把彼此不相交的窄导数桥和宽位置桥的峰值全部叠加。
默认 cone-side 宽度不超过 $8/25$，
并检查 $r_--|r_s|h$ 仍不低于原准确 $R$；
原 $r(s_m)$ 只使用已付下界，没有用它的显示中点改定义。

verify_segmented_cone_bridge.cjs 的 SHA256 为
**a57cacd8af37782839caf65c4172564a5c8d877472fd2f5d213f58c785ad5f71**。
实际 V8 通过 264 项独立检查：因式分解形式的核、
准确二阶端点、带径向及竖直扰动的极坐标平面完整 Gram 矩阵。
核验点不是上述连续包围的证明来源；连续界来自准确 Bernstein 及显示的代数估计。
实际桥消费必须另绑定同一完整端口、原锥几何与准确宽度，
预算不通过时保留失败标记继续收紧。


## 14. 已实际支付的同图 C² 桥及尚余的终容差

consume_directional_mean_terminal.cjs SHA256 为
**2a8529ddb785711a45bf2a4a82cf3516405b00877db1ba91367bf547f43a4eda**。
实际 run 47075967508、job 144147162199 全部成功；
artifact 15702918801 的 ZIP SHA256 为
**70a9278ba5dc818a8e6784291191c84b9e92f752819dc70b2c9c70b5a10bd337**。

| 实际文件 | SHA256 |
| --- | --- |
| directional-mean-terminal.json | b3da4a3ff63dc3a32876d19a2b48bc53a2f8a55fdd8dd660185d9cff7f906cd9 |
| centered-finite-differences.json | 31a499cad342e24abb6ee66c37032f4c04ba6f2d9ca136e81436cc15967dcd72 |
| directional-cone-bridge.json | 72a84764e8418817d79802964547b79dfcd95837a08a01386445de6d2f1d2df1 |

### 14.1 同一原端口的方向与单位 Gram

本次仍逐字复用 18+12 份组合，无原场重求、无新增组合。
除第 12 节原 packet 外，另外绑定真实空间 skew 回执
b407df7bad9722ab62b942c9f3a59bff95779747ca3cbf6f4624f741a3bdcd99
与角切向回执
b05d0053b33e84a47c63af64da00209a27851c30a7ac9988dc000bdfd479679b。
后两者的数学、有限删除费和实际运行见
[两轴后验第 10–13 节](../notes/terminal-two-axis-posterior.md)。

消费者以原目标 $C_u/r$ 和同一原完整有限 $\widehat T_{256}$，
实际支付纯有限目标差 $\tau$；
同时支付
$a=\|\widehat A_{256}-C_s\|$ 及
$\beta=\left|(C_u/r)\cdot(\widehat A_{256}-C_s)\right|$。
目标向量的算术余项及真实半径区间均保留，未把 $\tau$ 设零。
真 $|A|=|C_s|=1$ 给出的径向 Gram 恒等式，
将径向一 jet 的切向零阶上界收紧为
$1.228352670936\times10^{-12}$。
这一步不改变其一、二角导的已付上界。

另设 $H,Z$ 为真实居中位置误差的水平、竖直界，
$p\geq|(n_0)_{xy}|$。正交投影的两个方向界为

$$
|\Pi_N e|\leq Z+pH,\qquad
|\Pi_T e|\leq H+pZ .
$$

因此同一位置误差在法向与切向分别付费，
同时仍保原三维球作为可取的独立上界。
对有限中心及其完整算术误差，不作这种假定方向化。
采用的 $d_*$ 定义与第 12 节真实有理区间不变；
显示值仍不替代准确积分。

本次端口的法向标量与切向向量零阶上界为：

| $s$ 导数阶 | 法向标量 | 切向向量 |
| --- | ---: | ---: |
| 0 | $2.747849\times10^{-12}$ | $2.320738\times10^{-12}$ |
| 1 | $2.539516\times10^{-10}$ | $1.228353\times10^{-12}$ |
| 2 | $2.873554\times10^{-9}$ | $6.790119\times10^{-14}$ |

一、二角导和全部精确有理量均在实际回执中；
这里的表只列零阶，不据此省略桥的角导费用。

### 14.2 六个准确宽度、原锥域与连续上界

本条实际采用下列六个 $s$ 宽度：

| 真 $s$ jet | 法向宽度 | 切向宽度 |
| --- | --- | --- |
| 0 | $1/100000$ | $8/25$ |
| 1 | $1/100000000$ | $1/100000000$ |
| 2 | $1/100000000$ | $1/100000000$ |

零阶切向使用第 13 节的三段四次核、端层 $1/64$；
其他五项使用相应的普通 Hermite 核。
这六个数是准确连续曲面定义的一部分，
不是把不同试验的各项最小值拼成新表。

原实际半径包围严格给
$r(s_m)\geq615612741709189/10^{15}$，
原 $|r_s|\leq1$；因此所有修正结束前仍有

$$
r(s)\geq0.295612741709189>R.
$$

最大宽处仍在原锥与原恒坡共同域内，未进入帽、未改四个固定标，
也未用几何证书的 $.62$ 上端延长原度量。
两侧二 jet 的准确接合由第 13 节核恒等式与真实原 ODE 差给出。

同一实际连续桥的完整向外包围为

$$
\varepsilon_{\rm bridge}\leq1.83497958648\times10^{-11},
\quad K_{\rm bridge}\leq0.559861581921,
$$

$$
\sigma_{\rm bridge}\geq1.23493458706,\qquad
R_{\rm bridge}\leq1.371174000006.
$$

支撑、半径已经包含 $|d_*|<5\times10^{-6}$ 的原帽/锥共同竖移费用。
本次 120 个有理径区间上的全部角圈都由同一准确 Bernstein 与
C⁰ 后验包围；不是对 120 个点的检验。
Node 24 实际运行第 10、11、13 节核验并输出所有区间行。

**桥的完整连续几何预算已付，但 $10^{-11}$ 终容差尚未达到。**
本条的 1.83497958648e−11 是有效上界，不是真实误差下界。
原 R293 帽和 R296 肩各自已低于目标；
下一只收紧桥所用的原 body/方向后验，六宽和准确曲面可以保持不变。
同时 R298 可对当前已经定义并付清几何的同一闭图完成全时、
reach、材料位移、完整欧氏非全等和生成接口合账。
只有所有题面门及终容差均满足后才宣布课题完成。

本次于 2026-12-03 09:26:20 UTC 实际 git pull 到
**da1bdbaa3df8c34541d9c75a26fb5b5019091014**，
双 README 相对已读基线均为空差。


## 15. 已付端口包围的准确标量重价，不重求有限组合

本节只证明怎样消费同一原场、同一有限 trial、同一真实物理 cut 的新完整
$A,B$ 后验；它本身不把少量试算格当成完整端点证。实际1182格的新证明
必须先完整返回，并由原 packet、metric/rows/manifest、初始 mean、
真实分割及原源 SHA 共同绑定。旧 $A_u,B_u$ 保持原值。
原真曲面、$d_*$、真实两jet差和第14节六条桥宽/核均不改变。
旧18个加权与12个C0组合的有限中心、算术余项与目标相位全部复用，
不重新计算任何有限组合。

### 15.1 恢复已有证书中的有限系数

令 $E_0,Z_0,A_0,B_0$ 为第14节已付的后验数，
$\rho_{jd}^{\,0}$ 为该真实回执的九个独立向量后验。
$j$ 是径向阶数，$d$ 是物理角阶数。
原 structured consumer 用准确有理加乘写出了

$$
\rho_{00}^{\,0}=Z_0,\qquad
\rho_{01}^{\,0}=B_0+E_0w,\qquad
\rho_{10}^{\,0}=E_0,
$$

$$
\rho_{11}^{\,0}=A_0+E_0c_{11},\qquad
\rho_{20}^{\,0}=\ell E_0,\qquad
\rho_{21}^{\,0}=\ell A_0+E_0c_{21}.
$$

其中 $w$ 是已付有限体速度的范数界，
$\ell$ 是 $|L|$ 的有限上界，
$c_{11},c_{21}$ 分别是同一有限连接向量与 $X_{ssu}$ 公式中帧系数的范数界。
本节不重新包围这些有限函数：由于旧 $E_0>0$，从原准确有理等式直接取

$$
\ell=\rho_{20}^{\,0}/E_0,\quad
c_{11}=(\rho_{11}^{\,0}-A_0)/E_0,\quad
c_{21}=(\rho_{21}^{\,0}-\ell A_0)/E_0.
$$

这是原证书的准确代数分解，不是用浮点相减估计某个真误差。
消费者先逐字核原文件及生成源，再核
$\rho_{00}^{\,0}=Z_0$、$\rho_{10}^{\,0}=E_0$、
$\rho_{01}^{\,0}=B_0+E_0w$、$E_0>0$ 和所恢复系数非负。
因此恢复的数正是原程序已经支付的有限范数界。

新纯标量两轴证给出同原场的 $E,Z,A,B$。
每一个先与其旧独立有效界取 min；空间居中误差也可用同一真误差的
独立水平/竖直上界合成为 $\sqrt{H^2+V^2}$。
由第10节相同公式得到六个新的 $d\le1$ 向量后验。
全部三个 $d=2$ 向量后验保留旧值。
它们仍控制同一准确向量，既没有微分C0余项，也没有因其他后验变小而
擅自降低 $A_u,B_u$。

### 15.2 投影包围中的准确增量

置 $\Delta_d=\rho_{jd}-\rho_{jd}^{\,0}\le0$。
旧九jet投影包围中，有限中心及全部有限算术费不变。
记原法向导数界为 $n_1,n_2$，则每个径向行的法向标量后验增量依次为

$$
\Delta_0,\qquad
\Delta_1+n_1\Delta_0,\qquad
\Delta_2+2n_1\Delta_1+n_2\Delta_0.
$$

完整法向向量和二维切向向量的相应增量依次为

$$
\Delta_0,\qquad
\Delta_1+2n_1\Delta_0,\qquad
\Delta_2+4n_1\Delta_1+2(n_2+n_1^2)\Delta_0.
$$

ambient 与原分离向量费只加各自 $\Delta_d$。
这些是第10节明确投影公式对后验数的仿射变化。
它们没有从一个不透明上界中减掉未知的真实误差。

第14节已经手动用方向性替换过的项必须另外处理。
对 $j=0,d=0$，保留该项的原有限收费，明确去掉此前已记录的
位置方向费，再分别加入

$$
\min(Z,V+n_{xy}H),\qquad \min(Z,H+n_{xy}V)
$$

及其旧独立有效费的 min。这里 $n_{xy}$ 是同原目标法向的水平界。
不能把已经替换过的费当作仍等于 $Z_0$。

对 $j=1,d=0$ 的切向项，先从原回执专门保存的
未作单位Gram替换的上界恢复固定有限费，再加新的 $E$。
同时逐一消费128/256两个已付有限验证框的重价结果：
每个候选完整保留自己的 $E_A,C_{\rm ang},E_{\rm gap}$，计算

$$
r_A=\tfrac12(a+E_A)^2,\qquad
t_A=\beta+C_{\rm ang}+\tau E_{\rm gap},\qquad
T_A=\sqrt{r_A^2+t_A^2}.
$$

$a,\beta,\tau$ 都是第14节已经支付的同一有限目标量，逐字保持。
对各候选完整的 $T_A$、新的未替换界和旧的独立有效切向界取 min；
不跨候选拼接一个未经证明的常数/系数组合。

### 15.3 同一准确桥的后继证书

源码为
[consume_repriced_bridge.cjs](../scripts/resume_980f70e5/consume_repriced_bridge.cjs)，
首版 SHA-256
228158fa9f3daf7b3a12290c9d18bdaa34b4c06714bb3d6a221651b66eff49a4。
它只接受冻结的原 b3da4a3f 回执、31a499ca 有限包、
72a84764 原桥及发布运行所固定的新重价回执 SHA。
全部 $3\times3$ 各类端口上界逐项核非负且不大于旧界；
原 $d_*$ 定义和区间、全角域、cut、有限目标量及六核均不变。

后继只把这些新的有效上界送入同一139daf79连续桥消费者。
原120个真实闭区间、原Frenet径向法向输运和完整角导费用仍全部保留。
故后继若得到更小度量界，就是R298已经定义的同一个准确曲面的
更强证书；不会另造曲面、另改材料域，或把证书验证细分计成新的场精化。
在实际新端点和新桥回执返回以前，第14节的
$1.83497958648\,10^{-11}$ 仍是已经付清的整族上界。
