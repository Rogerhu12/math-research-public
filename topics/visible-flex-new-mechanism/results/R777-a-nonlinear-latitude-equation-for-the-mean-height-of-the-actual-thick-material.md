# R777　真厚双谷完整纬圈的非线性零模、两帽极限与原 R773 场的条件消费者

令同一固定材料度量为 \(g=m(r)^2dr^2+r^2d\phi^2\)，\(m=\sqrt E\)。实周期高度 \(u\) 满足 R748 的正则及真实两帽六迹条件。取
\[
 q=u_r/m,\quad v=u_\phi/r,\quad \sigma=\sqrt{1-q^2-v^2}>0,\qquad
 h=\langle q\rangle,\quad \tilde q=q-h.
\]
尖括号始终为固定材料角的整圆平均。非零角高度及其径导决定 \(\tilde q,v,v_\phi\)。以下先对分片光滑场推导；各径结应有上述真实迹，微分关系在各片内使用再取同迹极限。

## 1　一个完整纬圈只需解一个实标量

R748 的真实水平余标架为 \(A=m\sqrt{1-q^2},\ c=-rqv/\sqrt{1-q^2},\ d=r\sigma/\sqrt{1-q^2}\)。写 \(q=\sin\alpha,\ v=\cos\alpha\sin\lambda\)，两余弦均正。由 R748 的 \(B=(c_r-A_\phi)/d\)，\(B=-\tan\lambda\,\alpha_r/\cos\alpha\)。又 \(r v_r=m\cos\alpha\,\alpha_\phi-v\)。代入 \(G=(d_r+cB)/A\) 消去 \(\alpha_r\) 给
\[
 G=\frac{1/m-vq_\phi/(1-q^2)}{\sigma}.
\]
\(J=\arctan(qv/\sigma)\) 是全开单位盘上的单值光滑实函数，两偏导为 \(J_q=v/[(1-q^2)\sigma]\)、\(J_v=q/[(1-v^2)\sigma]\)。故整角上的 \(J(2\pi)-J(0)=0\)。真正的转角绕数由外刚帽固定为一。全部单值发展因而满足
\[
 \mathcal H(h)=\left\langle\frac{m^{-1}+qv_\phi/(1-v^2)}{\sigma}\right\rangle=1,
 \qquad q=h+\tilde q. \tag{1}
\]
在真实合域中直接微分同一式，得到
\[
 \mathcal H_h=\left\langle\frac{q/m+v_\phi}{\sigma^3}\right\rangle,\qquad
 \mathcal H_{hh}=\left\langle\frac{(1-v^2+2q^2)/m+3qv_\phi}{\sigma^5}\right\rangle . \tag{2}
\]
在等距图上，(2) 首式是 \(\langle \mathrm{II}_{\phi\phi}/(r\sigma^2)\rangle\)，取上向材料法。设 \(\mathcal D\) 为 R748 (2) 的真实 Darboux 缺陷。因 \(\beta_\phi-G=\mathcal W,\ \langle\beta_\phi\rangle=1\)，由 \(\mathcal W_r=-\mathcal D/(rm\sigma^3)\) 得
\[
 \partial_r\mathcal H=\frac1{rm}\left\langle\frac{\mathcal D}{\sigma^3}\right\rangle. \tag{3}
\]
这是沿实际场的总径导。(1) 逐径成立时，若 \(\mathcal D\) 的全部非零角系数为零，剩余常项乘 \(\langle\sigma^{-3}\rangle>0\)，所以它也为零。反向由 (3) 及外刚帽 \(\mathcal H=1\) 得 (1)。这给一个与原完整高度方程等价的降维方式。在该支上 \(\bar u(r)=-\int_r^b m h\,dr\) 给真实平均高度及内中心 \(C_z=\bar u(a)\)（外帽平均高度零）。若另有预定 \(C_z\)，保留此积分等式。R748 的两个水平平移、一个转角、全实体六迹、三 Gram 与全壳门仍要支付。

开允许域是所有角的区间 \((-\sqrt{1-v^2}-\tilde q,\sqrt{1-v^2}-\tilde q)\) 之交。在其中一段闭区间上若 \(\mathcal H_h>0\) 且两端值严格夹1，给唯一该区间内的根。负导同理。还可全局判别。若对全部角 \(m|v_\phi|\le \rho\sqrt{1-v^2}\)，其中 \(\rho<2\sqrt2/3\)，则 (2) 第二式严格正，因为 \(1+2x^2-3\rho|x|>0\) 对 \(|x|<1\)。若允许域有内点，且输入角向至少 \(C^2\)，其每个有限端由某角取到。该端 \(\sigma^2\) 的角一导零、角二导有界，从域内逼近端时可在触及角附近以 \(C(|h-h_*|+|\phi-\phi_*|^2)\) 上包。分子全域 \(\ge(1-\rho)/m\)，所以 (1) 在两个域端都发散。于是最小值小于、等于、大于1分别给两根、重根、无根。真实随径同支延拓不得在两个根间任意跳跃。重根处 (2) 的简单隐导不适用。

## 2　真 R745 全材料及两端退化

R745 的宽负胞和所有真正深胞都取母距 \(x>0\) 上的 \(w=x^5(256/x^2)^H/32\)，其中母平台和过渡满足 \(0\le H\le1\)。相邻接缝 \(H=1/2\) 的同一开带给 \(w=x^4/2>0\)。每侧最外实际切口到中央取 R745 的 \(y=d_e+.0002\int_0^{t}(1-\operatorname{step}(s))ds\ge d_e>0\)，故正底 \((y/R_s)^4/2>0\)。中央每个有限 logit 给 \(0<v_i=.56/(1+e^{-\eta_i})<.56\)。梯形高 \(0\le a_0\le.56\)，材料取 \(a=v_i+(1-v_i/.56)a_0>0\)（外肩以正 germ 的 \(a_i\) 代谷底），\(w=a/\sqrt{1-a^2}>0\)。顶平中心 \(.102,.145,.188\) 的两基底都给 \(a=.56\)。所以真 R745 中**只有** \(r=a=.075,b=.22\) 的 \(w\) 为零。旧 R738 的内部零圈属于另一材料。真实 R745 的各中央平段或无穷尾内可有 \(w'=0\)；(1)、(2) 完全不除 \(w'\)。

以同一真 \(w=Z'\) 做任一定常适域刚转的参考纬圈，记 \(s_0=\sin\theta,c_0=\cos\theta>0\)。平面角零点沿倾轴选在 \(\phi=0\)。则
\[
 q_*=(w c_0-s_0\cos\phi)/m,\quad v_*=s_0\sin\phi,\quad
 \sigma_*=(c_0+w s_0\cos\phi)/m,\quad h_*=w c_0/m .
\]
当分子正时，\(q_*/m+(v_*)_\phi=w\sigma_*/m,\ v_*/m-(q_*)_\phi=0\)。故 \(\mathcal H(h_*)=1\) 且 \(\mathcal H_h(h_*)=(w/m)\langle\sigma_*^{-2}\rangle>0\) 对每个真正开半径成立。此逐纬身份也允许用随径改变的 \(s_0(r)\) 当数值参考，不宣称整个可变角参考是一个等距形变。

两真实端 \(m=1,w=0\) 上，\(q_*=-s_0\cos\phi,v_*=s_0\sin\phi\)，\(h_*=0\)，\(\mathcal H_h=0\)。在本输入 \(|s_0|<.281\)，凸性判据在真实两口严格，故两端重根唯一，不能以 \(1/\mathcal H_h\) 代入端点。

下面给同一真实 w 上足以 C² 拼帽的条件。对每端在其固定刚姿框对应的全局高度方向使用上列参考，设非零模误差
\[
 e=\|\tilde q-\widetilde{q_*}\|_{C^1_\phi}+\|v-v_*\|_{C^1_\phi},\qquad
 e_1=\|\partial_r(\tilde q-\widetilde{q_*})\|_{C^1_\phi}+\|\partial_r(v-v_*)\|_{C^1_\phi}.
\]
只用某个端邻带中 \(e/w\) 一致充分小，\(e_1+|w'|e/w\to0\)。此处两实际 \(w,w'\to0\)；后者来自 \(w\le Cx^3\)、\(|w'/w|\le C(1+n)x^{-2}\)。在与该刚姿有统一正投影余量的邻域，(1) 的全场微分是
\[
 \delta\mathcal H=\Big\langle\frac{(q/m+v_\phi)\delta q+(v/m-q_\phi)\delta v}{\sigma^3}
             -\frac{\delta m}{m^2\sigma}\Big\rangle . \tag{4}
\]
其 \(v_\phi\) 项由整圆分部积分，无边迹。在参考点两系数分别为 \(O(w),0\)，二阶微分由 \(\inf\sigma>0\) 统一控制。故在 \(h_*\) 的残差 \(O(we+e^2)\)；在 \(|h-h_*|\le C_0e\) 内 (2) 有正下界 \(c w\)，先取足够大常数 \(C_0\)，再取足够小的 \(e/w\)，两端夹根（\(e=0\) 直接用参考）。由 (4) 对 \(r\) 微分比较真实根与参考，\(O(e)\) 的微分系数差乘参考导 \(O(|w'|)\)，余下非零模径误差乘 \(O(w+e)\)，除以 \(cw\) 得
\[
 |h-h_*|\le C e,\qquad |h'-h_*'|\le C(e_1+e|w'|/w).
\]
因而 \(\bar u_r=mh\to0,\ \bar u_{rr}\to0\)，水平/倾斜帽的非零角高度六迹由原输入保持。R734 的真实齐次 2/3 稳定模 \(f=O(x^9), f'=O(x^8), f''=O((1+n)x^6)\) 在每一侧且全部固定角导都满足这里的条件。R773 的普通体样条初始仅保证离帽 \(O(x^4)\)，未证明任一实际接受态都满足；真实不等式需从同一场另核。逐个开圈数值通过亦不能代替这个无穷端条件。

## 3　补偿评价与原 R773 状态

设 \(A=q-q_*,B=v-v_*\)，\(\sigma_t^2=\sigma_*^2-2t(q_*A+v_*B)-t^2(A^2+B^2)\)。对 (4) 沿直段积分给准确的
\[
 \mathcal H-1=\int_0^1\left\langle
 \frac{(w\sigma_*/m) A+
    t[(A^2+B^2)/m+A B_\phi-A_\phi B]}{\sigma_t^3}\right\rangle dt. \tag{5}
\]
\(\sigma_t^2\) 对 \(t\) 凹，两个端部均有正下界即可。公式不做两个近1值浮点相减；尤其深部 \(w^2\) 远小于机器精度时仍保留源上有符号余量。对 R773 取 \(s_0(r)=\sin\theta\,\chi(r)\)。把实际 R773 的 body 和两原生标记组成 \(g\)（只保非零角），原非零高度为 \(-rs_0\cos\phi+g\)。则 \(A=h-h_* + (g_r-rs_0'\cos\phi)/m,\ B=g_\phi/r\)，直接从原系数合成，不用从两个含完整倾角的浮点场相减。

伴随消费者对已完成的原 R773 实际参数、原保存 prepared 物质节点与原配置核同身份，真重建全部非零列。它对每个实际半径用 (5) 两套角/路径积分与同一离散式的 \(h,r\) 导数，保失败处原平均未知量及其两径迹；两真帽直接保原几何迹，同时单独报告源深部条件未证。连续分支上的数学根、实际格点求根、两套求积的差及真正全域资格各有不同语义。该消费者尚无付费 R773 原终态作输入，未执行科学。它不改原首科学或原 Newton 矩阵。
