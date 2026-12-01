# R161. 同一 e459 有限微环的连续实际主曲率严格小于 3.309
会话 Astra-held10-a1252693-20261201；2026-12-01。**结论仅限 [R160](R160-e459-continuous-annular-metric.md) 中明确指定的同一目标g、物理结点及连续水平发展：整个正半径微环、每个材料角的实际绝对主曲率均严格小于3.309。** 这里认证的是实际空间场的形算子，不只认证标量高度的Hessian；整面reach仍须支付其余片区、接缝及跨区双点。

根代理已独立复算全部1328物理跨、每跨3子段、1025有理单位圆点及角极值补间，标量证书输出SHA与原回执逐位相同；随后逐项核对全部框架和换量常数。

固定 R160 的 1329 材料结点、32 个物理偶谐波和相同的圆形内框，全部物理结点及高度两 jet 的顺序 SHA-256 为 `885e00a63e4055c1afc0f2b10abdfdc1a8e7cdec7e52d7bbf8a84a36bae9f0d0`。这里用前会话[肩盘联解的水平框二阶比较](../notes/2026-11-30-605683e0-regular-cap-joint-normal-chords.md)及 R160 的两初值、加权积分，证明整个正半径微环实际连续 Cartesian 场的主曲率界。令 $r_c$ 为第 1210 跨的左端物理结点（从零起编），$10^{-5}\le r_c<1.01\cdot10^{-5}$。以下 $f$ 是 R160 完整高度，包含纯旋转背景。

## 标量高度的连续证书

材料平面的正交极基中，普通 Cartesian Hessian 的三个元为
$
 f_{rr},\qquad f_{r\theta}/r-f_\theta/r^2,\qquad f_{\theta\theta}/r^2+f_r/r.
$
将 Hessian 乘 $r^2$，再减去背景对角 $r^2(w',w/r)$，三个元的径向次数都至多五，角频率至多 64。每个真实物理跨三等分。在每个子跨单独用有理 Bernstein 控制包围 $w',w/r$，以各区间中点为对角常数，半宽计入误差。对数径坐标用二进降阶和 $2\operatorname{atanh} x$ 的有余项级数从精确有理材料半径求界；级数使用的 $0\le x\le1/3$，取至 69 次，尾和小于一个 $2^{-90}$ 刻度。将高度的精确径向幂基乘积转成 Bernstein 控制，除子跨左半径平方。由凸性，在任意真实角上六个对称控制矩阵的谱范数支配整个子跨。

对每个角控制，由 $t=j/1024,\theta_j=2\arctan t$ 的 1025 个有理单位圆点覆盖首象限；反射和半周周期覆盖全角。角间距不超过 $2/1024$。对在角极值处取定的极值单位特征向量 $v$，标量 $v^T A(\theta)v$ 是不超过 64 阶的三角多项式，极值的一阶角导为零。Bernstein 二阶导界得全角谱界为点检验上界除以 $1-64^2/(2\cdot1024^2)$。精确有理角谐系数和三角值在作矩阵乘以前转 binary64，所核每行模和小于 100，两个 32 项内积的标准逐项乘加误差均小于 $10^{-9}$（即便给正负频率显式倍数留余量亦如此）。之后对矩阵元乘 $10^8$ 外取两格，对 $kI\pm A$ 的两主子式用有界 int64 严格检验。外取已支付上述浮点误差及最后乘 $10^8$ 误差。所有区域的两类最小二阶主子式分子分别为 714771201611176、43803825903704，均为正数。结果如下：
$
 \|D^2_{\rm eucl}f\|_{\rm op}\le3.305\quad(r\le r_c),\qquad
 \|D^2_{\rm eucl}f\|_{\rm op}\le .54\quad(r\ge r_c).
$
精确有理整跨包络还得 $|f_r-w|/r<.13625$、$|q|/r<.11945$，其中 $q=f_\theta/r$。

## 含两个内框误差的角导

沿用 R160 的 $a,b,c,V,\chi,\mathcal D$。由同一证书，$D>.98179$、$\sqrt E<1.01$、$\|\mathcal D\|_{L^\infty_\theta}<8.007$ 在微内段，正则外段小于 $7.43\cdot10^{-6}$。显式 $D,\mathcal D$ 的角频率均不超过 128，$0\le1-D<.01821$，因此
$
 |\partial_r\chi|\le 1.05 r \|\mathcal D\|_\infty,\qquad
 |\partial_r\partial_\theta\chi|\le139r\|\mathcal D\|_\infty.
$
第二式对有符号 $\sqrt E\mathcal D/D^{3/2}$ 先求角导，再应用 Bernstein，因 $1.05[128+3(128)(.01821)/(2\cdot.98179)]<139$。

在圆框内边 $r=r_0<10^{-30}$ 取 $\|z\|_*=\|z\|_\infty+\|z_\theta\|_\infty/64$。这是次可乘范数。R160 内边界四个实测上界给 $\|f_r\|_*,\|q\|_*<30r$、$\|f_{rr}\|_*,\|q_r\|_*<40$，并有 $|w|<3r,\ |w'|<6$。置 $b_0=b/r,c_0=c/r$。由 $a^2=1+w^2-f_r^2$、$b_0=-f_r q/a$、$c_0^2=1-q^2-b_0^2$ 及 $a,c_0>.99$，分别得
$
 \|a-1\|_*<920r^2,\quad \|b_0\|_*<1800r^2,\quad \|c_0-1\|_*<2000r^2,\quad
 \|1/a\|_*,\|1/c_0\|_*<2.
$
直接微分得 $\|a_r\|_*<2500r,\ \|(b_0)_r\|_*<5000r,\ \|(c_0)_r\|_*<2500r$。使用 $f_{r\theta}=q+rq_r$ 得 $\|a_\theta\|_*<4200r^2$，从而 $\|\omega_r\|_*=\|(b_r-a_\theta)/c\|_*<22000r$。内边 $\psi_\theta=1$，故
$
 \|\chi(r_0)\|_*<11000r_0^2,\qquad
 \|V(r_0)\|_*<4000r_0^3 .
$
这些估计同时支付两项的初始角导。对任意材料半径，$r^{-1}\int_{r_0}^r \rho\|\mathcal D\|_\infty d\rho\le(8.007r_c+7.43\cdot10^{-6}R)/2$。代入上面两条导数得到
$
 |\chi|/r<4.5\cdot10^{-5},\qquad |\chi_\theta|/r<.0058.
$

全域 $|w|<.121,|w'|<5.536, |f_r|<.137,|q|<.135,a,c_0>.99$；标量 Hessian 证书记 $|f_{rr}|,|q_r|\le3.305$。故 $|a_r|<1.14, |(b_0)_r|<.94, |(c_0)_r|<.48$。用
$
 \omega_r=-q\sqrt E(f_{rr}-ww'f_r/E)/(a^2\sqrt D)
$
得 $|\omega_r|<.48$，继而 $|\omega_\theta|=|(c_r+b\omega_r)/a|<1.16$，$|\psi_\theta|=|\omega_\theta+\chi|<1.17$。$|a_\theta|=|f_r(q+rq_r)/a|<.155$，所以 $|\partial_\theta(ae^{i\psi})|<1.35$。积分 $V_r=i ae^{i\psi}\chi$ 及其角导给
$
 |V|/r^2<2.3\cdot10^{-5},\qquad |V_\theta|/r^2<.00297.
$

## 实际形算子

为固定上述比较的含义，记形式速度
$
 Q_r=(a e^{i\psi},f_r),\qquad Q_\theta=((b+ic)e^{i\psi},f_\theta),
$
其Gram矩阵恰为g。沿角向求导时暂以$\omega_\theta$代替$\psi_\theta$，记该导数为$\partial^*_\theta$。定义$\omega_r,\omega_\theta$的两式直接给$\partial_r Q_\theta=\partial^*_\theta Q_r$；和Gram恒等式一起，这保证形式协变二阶导没有切向分量。形式单位法向的竖分量为$\sqrt D$，故其法向系数是$\nabla_g^2 f/\sqrt D$。实际速度为$X_r=Q_r, X_\theta=Q_\theta+(V,0)$。由于$\psi_\theta-\omega_\theta=\chi$，实际与形式协变二阶导的水平差逐项为
$
 0,\qquad i a e^{i\psi}\chi-V/r,\qquad
 i(b+ic)e^{i\psi}\chi+V_\theta
$
（依次为rr、rθ、θθ），这里用$\Gamma^\theta_{rr}=\Gamma^\theta_{\theta\theta}=0$、$\Gamma^\theta_{r\theta}=1/r$。以下误差预算正是对这三个实际差在g正交基中取范数。


令形式径向/角向向量为 $Q_r=(ae^{i\psi}, f_r)$、$Q_\theta=((b+ic)e^{i\psi},f_\theta)$。它们的 Gram 矩阵准确为 $g$，取相位联络 $\omega_r,\omega_\theta$ 得挠率为零，因此各 (g) 协变二阶量纯法向，竖分量为 $\nabla_g^2 f$，共同形式单位法向的竖分量为 $\sqrt D$。实际 $X_r=Q_r, X_\theta=Q_\theta+(V,0)$，沿径向相位导准确，角向相位导多出 $\chi$。由 $\Gamma^\theta_{r\theta}=1/r$、$\Gamma^\theta_{rr}=\Gamma^\theta_{\theta\theta}=0$，实际与形式的混合协变误差为 $i a e^{i\psi}\chi-V/r$，角角误差为 $i(b+ic)e^{i\psi}\chi+V_\theta$。这个比较在真实 $g$ 正交单位向量上的形式二阶导为 $\nabla_g^2 f/\sqrt D$。实际 $g$ 协变二阶导的 $rr$ 格恰同；混合格误差至多 $1.01|\chi|/r+|V|/r^2$，角角格误差至多 $|\chi|/r+|V_\theta|/r^2$。矩阵算子误差小于
$
 2(1.01\cdot4.5\cdot10^{-5}+2.3\cdot10^{-5})
    +4.5\cdot10^{-5}+.00297 < .00316 .
$
在平面材料 Cartesian 坐标，Christoffel 修正的算子范数至多 $|wf_r|\max(|w'|,|w/r|)/E$。微区 $|w|<2.445r, |f_r|<2.582r, |q|<.12r$，所以 $D>1-7r^2$，该修正小于 $36r^2$。宏区 $|w'|, |w/r|\le K<.407$，修正小于 $.121\cdot.137\cdot.407$。因 $g\ge I$，两个区域的形式二阶导算子范数均小于 3.30500001。实际法向分量不增加范数，再用 R160 的实际一基本形式误差小于 $4.795829\cdot10^{-8}$ 换算至实际单位向量。因此整个正半径环上
$
 \max(|\kappa_1|,|\kappa_2|) <
 (3.30500001+.00316)/(1-4.795829\cdot10^{-8}) < 3.309 .
$
原深端拼接、外肩接缝、不同片区的法弦另需核实。

同 R160 的输入路径 F、GH。运行 `OPENBLAS_NUM_THREADS=1 python "$G/height_hessian_exact.py" --field "$F" --geometry "$GH" --out exact-height-hessian.json`。源码 SHA `96f7ae9214086c33526d84b8cedb23f05350a4597e87cc7581c59d8a1973b399`，本地独立标量证书回执 SHA `adb0d6e972ddf8fc18966d5299aebadafb743a5b659380bb672b92967f2c7e42`。此证书与 R160 的实际物理结点及二阶导输入和目标度量均相同。

## 独立审算与使用边界

根复算将上述输出参数改为 `height-hessian-root-recheck.json`，实际回执SHA仍为 `adb0d6e972ddf8fc18966d5299aebadafb743a5b659380bb672b92967f2c7e42`，两个严格整数PSD余量逐位相同。代码中的浮点内积只用于快速求出包围区间的中心；精确输入转浮点及有限乘加误差被1e−9预算覆盖，随后每个矩阵元再向外支付2e−8，最终两主子式在已核不会溢出的int64中判定。角点间的极值由三角多项式Bernstein不等式支付，径向各点由精确Bernstein控制支付，故没有把采样最大值直接当作上界。

本结论与R160使用相同物理输入SHA `885e00a6…`，没有改变固定g、提高或缩小微领、取另一个更容易的高度场。实际新宏观联合设计和远端复演的新输出需要各自重新核验。上述局部主曲率界单独不等于整个闭面的reach，也不证明无限角频率或无限深度的精确极限。
