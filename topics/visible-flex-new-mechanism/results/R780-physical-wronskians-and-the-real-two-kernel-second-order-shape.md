# R780　真实双核材料上的有向物理 Wronskian 与二阶边值场

对象是 R759 在两谷参数的严格区间内确定的同一个 R745 材料。其两条零模在内真切口各取 $f_j=1$，外帽的原始 $f_j=1$ 射线乘 R771 实际付出的有向倍数 $q_j$ 才是同一全域射线。$r\in(a,b)$ 是从内向外增加的物理半径，$W=h'>0$，$m=\sqrt{1+W^2}$。本节的所有二阶系数均乘 $\epsilon^2$。齐次稳定线、幂指数、两次配对根与五档已有响应各按原件读取。

## 1　新的有向物理积分

取第一阶两极角余弦及 R776 的第二阶真强迫 $Q_j$ 的正弦系数，$j=1,4,5,6$。对 $j\ge4$ 写 $k=j^2$，$S_j=rWQ_j/(jm^2)$。R776 的准确径方程等价于
$$
 y'=\begin{pmatrix}0&1/W\\ kW'/r&0\end{pmatrix}y+\binom{S_j}{0},\qquad
 y=(f,WH),\qquad f'=H+S_j .
$$
若 $U_\sigma=(u_\sigma,Wu'_\sigma)$ 为对应侧同一实际材料上的齐次线，以本侧真实切口 $u_\sigma=1$ 定尺度，则
$$
 L_\sigma=\det(U_\sigma,y),\qquad
 L_\sigma(r)=-\int_{r_\sigma}^r \frac{rW^2}{jm^2}u_\sigma'Q_j\,dr .
$$
矩阵迹严格为零，求导行列式得到被积函数。真实帽处 $u_\sigma,u_\sigma'$ 的衰减及 R776 §4 的非齐次界给 $\det(U_\sigma,y)\to0$，故积分没有任意帽常数。$\sigma=-1,+1$ 分别对应 $a,b$，第二式的外侧积分从 $b$ 向较小半径；不能把两段均按正 $dr$ 累加。将整帽延续到匹配截面 $c$，令
$$
 \Delta_j=\det(U_-,U_+).
$$
其值在真实中央保持常数。若外向区间验证 $\Delta_j\ne0$，则唯一帽端正则的全局二阶状态为
$$
 y(r)=\frac{L_-(r)U_+(r)-L_+(r)U_-(r)}{\Delta_j}.
$$
证明是对右端依次取与两齐次线的行列式，并利用积分导数还原原非齐次方程。每侧与 R776 的正则特解相差本侧齐次线，故仍保两径导的帽迹。若真 $\Delta_j=0$，须先核 $U_+=\lambda U_-$ 时 $L_+=\lambda L_-$ 的相容式；仅有包含零的区间不能据此宣告共振或不相容。所有实方向由 R776 §6 的四个复幅因子给出。在外切口对 $j=4,5,6$ 的强迫分别另乘 $q_2^2,q_2q_3,q_3^2$；高模 $u_+$ 仍按自己的 $u_+(\mathrm{cut})=1$。这使 $\Delta$、$L_+$ 与 $L_-$ 能在同一有向框中直接使用。

在中央旧射线所用的坐标 $v=W(ru'-ku)$ 中有 $Wu'=(v+kWu)/r$，故在任一相同截面
$$
 \Delta_j=(u_-v_+-v_-u_+)/r.
$$
原 projective 单步的 $\det M=r_{\rm after}/r_{\rm before}$ 是这个 $v$ 坐标产生的因子。用其逆传真实外部线时须同时换相应的局部 $v$ 单位，并保留这个行列式。可以从两端对盒内任意点分别用齐次方程的一次积分界取交；无需重新求解低模的全部胞。

## 2　真实无穷尾的误差与正负胞

在第 $N$ 之后取 R776 §4 的真稳定锥，$\gamma=1/1800$，每进一层 $L$ 减半。若起层坐标包住 $F,Z$ 的大小为 $C_h$，则由
$$
 u=(r/R)^kF,\qquad
 u'=k u/r+\sigma(R/r)^kL^4 Z/(32\rho W)
$$
可得 $|u'|$ 的逐层上界按 $(2\gamma)^\ell$ 衰减。这里实际 $W\ge L^5/1024$，$W\le8L^3$，真实子胞长 $\le\rho L/2$。两低模真强迫由 R776 的 $Q^0(1+\ell)\gamma^{2\ell}2^{13\ell}$ 控制。于是每个 $L_\sigma$ 增量的绝对界按 $(1+\ell)(2^7\gamma^3)^\ell$ 衰减，未展开的完整无穷和至多为起层显式界的 $(1-2^7\gamma^3)^{-2}$ 倍。上式中的 $r,W,m,\rho,u'$ 均用实际区间付费。每个已展开的有符号原胞在五个原始频率各自的真正 Peano 叶的公共细分上使用各自两端相交后的原生 $F,Z$ 盒，形成新的乘积积分。若细分 $t$ 按从 $1/2$ 到 $1$ 增加，帽到切口的 $dr=-\sigma\rho L\,dt$，故新 Wronskian 的增量是 $+\sigma\rho L\,dt\,rW^2u'Q_j/(jm^2)$。若用粗胞绝对包围，仍须保留该胞实际上下包。超出第零胞的 R745 原负胞穿至两切口，同用其逐胞真实宽度。源首物理 $f(0\text{胞})=1$ 与 $f(\mathrm{cut})=1$ 的换算必须除以该原母射线在切口的实际值。目标和两条源线分别换算。

## 3　最低模的两种原生有向尺度

令 $f=f_2,g=f_3$。物理一阶高度 $-f\sin2\varphi-g\sin3\varphi$ 的差频系数与两余弦高度相同。写
$$
 2J_0=rf'g'-9f'g-4fg'+12fg/r,\qquad
 K=W(9f'g/(2r)-4fg'/(3r)-6fg/r^2).
$$
R635、R735 给在原帽框的物理高度第一谐波
$$
 U(r)/r=-\int_{r_\sigma}^r J_0/(Wr^2)\,dr-K(r)/2.
$$
检验端项可对该式求导，并代入 $(Wf')'=4W'f/r,\ (Wg')'=9W'g/r$。得到
$$
 -r^2W(U/r)'=J,\qquad
 2J=r(1+19W^2/6)f'g'-(9+21W^2/2)f'g
 -(4+14W^2/3)fg'+12(1+W^2)fg/r .
$$
这也等于两模真实第一阶梯度的 R778 定角展开。两真帽的 $K$ 都趋零，真实中间切口的 $K$ 不可消去。原 R771 的各侧 `whole_signed_physical_cut_beta` 是按物理参数从小到大的 $-\int J_0/(Wr^2)\,dr$。在这里换为帽到切口，乘以 $-\sigma$。每份归一相同且完整覆盖切口的原已付包围均可相交。跨越两个真帽所得系数按 R771 约定是内帽的倾角二阶项，当前原五个包围均含零。R776 §7 已把实际 $U/r$ 与真实 $z=r\mu(1-\mu)[(m+1)d-b]$ 的角积分及 $X=Wd$ 联接，因此可直接给 $j=1$ 的两定积分取交。对 $j=0$，每条真物理 $F_j$ 给安装帽高度的二阶径梯度
$$
 -\big[(1+3W^2){F_j'}^2-2m^2j^2F_j'F_j/r+m^2j^2(F_j/r)^2\big]/(4W).
$$
这是完整角平均的 $\langle P\rangle$，两不同频率的交叉项均无常模。帽上用 R776 的原射线衰减和 $W$ 真上下界求积，中央用真实两支包围。它支付轴向平移，两帽转角和三维闭合仍需分别读取。

## 4　实体的六个物理量

在真实材料角上，极角 $\xi=\varphi-\epsilon d_1+\epsilon^2(d_1d_{1,\varphi}-d_2)$ 给二阶逆换元。先在 $\xi$ 坐标写 R776 §1 的 $P,T$，然后做此合成。若一支 $F_r=mP$ 且二阶法向旋度为零，联络的两切向恒等给 $\partial_r(rT)=\partial_\varphi(mP)$ 至二阶。$F$ 的非零角模由真实 $rT$ 的角原函数给出，零模由真实 $mP$ 的角均值径积分给出。这样得到 $F,mP,rT,m'P+mP_r,mP_\varphi,rT_\varphi$ 六个完整系数，角原函数的常数不能代替真实平移。若只验证 $L_\sigma$ 或 $\Delta_j$，这六项以及有限幅实体的度量、reach、握持变化和全域加密仍须实际支付。该结论本身没有给出非零倾角或已闭合的有限幅曲面。

## 5　真实水平平移和材料子胞的实现

在帽的自身坐标框记 $U_h,V_h$ 为二阶第一谐波的径向、周向水平系数，$\beta(r)=-\int_{r_\sigma}^r J_0/(Wr^2)\,dr$。R735 的真实 Gram 方程给 $U_h+V_h=C$。用 $z/r=\beta-K/2$ 及 $z'=\beta-K/2-J/(Wr)$ 得
$$
 A=-\tfrac12(1+7W^2/6)f'g',\quad
 C=-\big\{W^2(rf'-4f)(rg'-9g)/6+6fg\big\}/(2r),\qquad
 U_h'=A+WK/2+J/r-W\beta.
$$
这些符号对应一阶高度 $-f\sin2\varphi-g\sin3\varphi$。比如两径导的角向水平内积带 $W^2 f'g'/6$，与另两项合并成 $A$。在固定空间水平系的整圈均值是 $U_h-C/2$。取 $h_\sigma(r)=\int_{r_\sigma}^r W\,dr$。$h_\sigma(r_\sigma)=0$，$W\le8x^3$ 给 $|h_\sigma|\le2\rho_\sigma x^4$，$x$ 为原膝胞的真实物理母距离。因此对原帽上的最后一项作分部积分，准确切口量为
$$
 U_h(\mathrm{cut})=\int_{r_\sigma}^{\mathrm{cut}}
 (A+WK/2+J/r+h_\sigma\beta')\,dr-
 h_\sigma(\mathrm{cut})\beta(\mathrm{cut}).
$$
原 R771 的有向切口 $\beta$ 保原方向和归一后直接进入边项。新付的连续物理矩使用 $h_\sigma$ 的上述有向包。对于帽内层 $N+k$，$|U_h'|$ 的积分各项由该层实际首界乘 $(2^6\gamma^2)^k$ 控制。可直接用 $|f|\le C\gamma^k$、$|f'|\le C(2\gamma)^k$、$W_{\rm hi}\le C2^{-3k}$、$W_{\rm lo}\ge c2^{-5k}$ 验证。即使对 $\beta'$ 取原 $(v_2v_3/W^2-24fg)$ 的未消去区间式，$W_{\rm hi}^2/W_{\rm lo}^2$ 多损失 $2^{4k}$，$h_\sigma$ 和真实胞长仍支付到上述收敛比。$h_\sigma$ 自身的整层费用按 $2^{-4k}$ 收敛。两帽切口及中央第一谐波的各常数由此均已确定。

以外帽不动，令 $c$ 为两半的匹配截面。两半依各自帽框求得的 $\beta_\sigma(c),U_{h,\sigma}(c),Z_{0,\sigma}(c)$ 使用同一全域两根在本侧的归一，$Z_0$ 即上一节的竖向均值。真实相对位姿为
$$
 \theta_2=\beta_-(c)-\beta_+(c),\quad
 C_x=U_{h,+}(c)-U_{h,-}(c)-\theta_2h_-(c),\quad
 C_y=0,\quad C_z=Z_{0,+}(c)-Z_{0,-}(c).
$$
$C_y=0$ 来自当前标准一阶两正弦在二阶的反射奇偶。内半的世界系 $\beta$ 要减 $\theta_2$，其水平均值要加 $C_x+\theta_2h_-(r)$，竖向均值要加 $C_z$。这样在全中央的每个实际材料子胞，六个有向量的系数都有真实轴锚。每个有限子胞直接储存全部 Fourier 系数、独立的混导交叉及角周期区间。两侧无穷实体的连续二阶梯度/位置场分别由前述有向积分与 R776 的稳定帽构造确定。当前消费者将实体六个离散输出存于中央全子胞，真帽另存各有向函数切值、全深余量和两个真实平移积分。没有用中央采样替代真帽的全域连续定理。

程序 [r780_physical_cap_functionals.py](../scripts/r780_physical_cap_functionals.py) 读取真实五频原线，[r780_true_valley_modes.py](../scripts/r780_true_valley_modes.py) 从原母表取两低模的锥与实幅并支付三高模，[r780_cap_horizontal_position.py](../scripts/r780_cap_horizontal_position.py) 保留上述水平边项，[r780_global_two_boundary_shape.py](../scripts/r780_global_two_boundary_shape.py) 装配两端 Wronskian 与逐胞首模，[r780_all_six_second_order_coefficients.py](../scripts/r780_all_six_second_order_coefficients.py) 在原物质角输出完整二阶六量。原 R771 五套胞积分、原 R759 双参数零点与早先 Q 归一均有独立身份。没有把三阶以上的全非线性存在当作这些有限响应的推论。
