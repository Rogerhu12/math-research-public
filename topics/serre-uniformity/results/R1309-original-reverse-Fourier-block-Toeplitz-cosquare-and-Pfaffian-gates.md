# R1309　实际反向 Fourier 字符块的 Toeplitz 矩阵、完整简单谱与两个指定 Pfaffian

日期为 2026-11-29。**已证明。** 保持 R1308 的 $p=6N+5,\ell=2N+1,\Gamma=(2v)^{2N+2},\ a=-\delta/\Gamma,\ m=3N+2$；$p>37$。行列标号 $0,\ldots,2N$，$J_{ij}=\mathbf1_{i+j=2N}$，$d_i=3i+2,\ D_b=\operatorname{diag}(d_i)$。$M$ 是 R1308.6 的准确中心对称、对称、可逆 Gram，$\Phi f_n=\delta\sum_i M_{ni}g_{2N-i}$。两块均按固定 $\mathbf F_p$ 模型上的相对 Cartier–Fourier 矩阵作底域线性延拓；(1061.59) 由先用 $F$ 后用 $V$ 的双向变换及 $V=[-1]\circ F$ 已证明在此识别下 $\Phi^2=[-1]^*$。本文不用绝对半线性变换在一般系数下的平方。

## 1. 原反向块

令 $y=C^3=(V+v)/(V-v)$，按 R1308 的实际分支从 $y=0$ 展开。取
$$
 L(y)=F_E\big(-4y/(1-y)^2\big)=(1-y)^{2/3}F_D(y)
     =\sum_{h\ge0} l_h y^h,\qquad
 T_{hi}=\begin{cases}l_{i-h}&h\le i,\\0&h>i.\end{cases}
$$
这里只用 $h\le2N$ 的安全系数。$F_D$ 是 (J.23) 的原 $F$，满足 $3yF_D'+F_D=(1-y)^{-2/3}$。所以
$$
 3y(1-y)L'+(1+y)L=1-y,\qquad
 l_0=1,\qquad l_h=2(-1/3)_h/(4/3)_h\quad(1\le h\le2N). \tag{1309.1}
$$
第一步 $l_1=-1/2$，其后 $(3h+1)l_h=(3h-4)l_{h-1}$。所有这里的分母为单位。$T$ 是行系数向量右乘时的截断乘法，故为上三角。

原 $1/U=A^2/(4\gamma^2 C)$。R1308 给 $f_n g_{Q_E}=C^{p-d_n}$，所以
$$
 (f_n/U)g_{Q_E}=\frac{1}{4\gamma^2d_n}D_0(f_n g_{Q_E})
     =\frac{D(f_n g_{Q_E})}{2v d_n}.
$$
末号用 $D=-2\gamma D_0,\ \gamma^3=-v/4$。全部 $d_n\ne0$。R1308.2 的实际 Cartier 分部在标记 $R_0=-Q_E$ 于是给
$$
  \Phi g_n=-\frac{\Psi}{2v d_n}\Phi f_n \pmod{U^p}.
$$
在写 $\Phi f_n=U h_n(V),\,\Phi g_n=U^2 h_n^-(V)$ 时，已知两多项式的次数均至多 $2N$。$\Psi/U=-\delta L(y)/(2v)$。除 $U^2$ 后的精度足以保留 $y^i,\ i\le2N$（$3(2N)+2=p-3$）。将两边乘 $(1-y)^{2N}/H_0$（$H_0=\delta(2v)^{2N}$）再取系数，得真正的反向块
$$
 \boxed{\displaystyle\Phi g_n
       =\frac{\delta^2}{4v^2d_n}\sum_{i=0}^{2N}(MT)_{ni} f_{2N-i}.}
 \tag{1309.2}
$$
像的多项式次数界将这些系数决定的局部式升级为整个函数相等。

## 2. 原平方给 Toeplitz pencil 的全谱

按行经源基到目标基写矩阵，前块为 $\delta M J$，反块为 $\delta^2 D_b^{-1} M T J/(4v^2)$。反演交换 $f_n$ 与 $f_{2N-n}$，故原相对平方给
$$
        \delta^3 M J D_b^{-1} M T J/(4v^2)=J.
$$
$M$ 对称且 $MJ=JM$，令 $c_0=4v^2/\delta^3$，得到
$$
 \boxed{\quad M D_b^{-1}M=c_0 J T^{-1}.\quad} \tag{1309.3}
$$
逐指标，它的 $(i,j)$ 是 $\sum_h M_{ih}M_{jh}/(3h+2)$，于 $i+j<2N$ 为零，于 $i+j\ge2N$ 为 $c_0[y^{i+j-2N}]L(y)^{-1}$。特别中行与自身的这一全权和恰为 $c_0$。

反序使 $d_{2N-i}=-d_i-1$，而 $J T J=T^{\mathsf t}$。对 (1309.3) 共轭得 $M(D_b+I)^{-1}M=-c_0 T^{-1}J$，其中 $d_i+1$ 也为单位。用 (1309.3) 右乘此式之逆，给
$$
 \boxed{\quad T^{-\mathsf t}T=M\operatorname{diag}
       \left(-\frac{d_i+1}{d_i}\right)M^{-1}.\quad} \tag{1309.4}
$$
各谱值互异（$d_i$ 互异且均非零），且没有 $-1$ 槽。故 $T+T^{\mathsf t}$ 可逆，
$$
 (T+T^{\mathsf t})^{-1}(T-T^{\mathsf t})
     =M\operatorname{diag}(2d_i+1)M^{-1}.
 \tag{1309.5}
$$
比分只作用于已验证可逆的 $I+T^{-\mathsf t}T$。特征值 $6i+5$ 全简单，零槽唯一是 $i=N$。以 $e_N$ 为中央列基向量，得到
$$
 \ker K=k\,M e_N,\qquad K=T-T^{\mathsf t}. \tag{1309.6}
$$
$K_{ij}=l_{j-i}$ 于 $j>i$，$K_{ij}=-l_{i-j}$ 于 $i>j$，对角为零。对称部分确有二项式权，但此负号保留在指定核中。

## 3. 首两 Pfaffian 的准确共同尺度

记 $v_i=M_{iN}$。由 R1308.6 及 $q_0=1,\ q_1=(20-\lambda)/24$，一阶格的尺度为 $a^3\,4!\,(-1/24)=-a^3$，于是
$$
 v_0=q_N(0),\qquad v_1=\tfrac56q_N(0)-a^3q_N'(0).
 \tag{1309.7}
$$
依 R1301.2，$e=-\delta\Gamma v_0/(2v_{\!E})$，其中 $v_{\!E}=v$ 是原椭圆常数（不与 $v_i$ 混用）。在 $e=0$ 时，
$K_4=3\delta^2\Gamma v_1/(2a^3 v_{\!E}^2)$。因此原两 jet 同零等价于 $v_0=v_1=0$。由中心对称性也等价于中行两端各头两项为零。

给 $\{0,\ldots,2N\}$ 从小到大的取序，$\kappa_i=(-1)^i\operatorname{Pf}(K_{\widehat i,\widehat i})$。标准 Pfaffian 按一行展开（可附加 $K$ 的重复第 $j$ 行及相应列，偶阶斜阵有重复行列、Pfaffian 为零）给 $K\kappa=0$。$K$ 是秩 $2N$ 的交替型；删除一个坐标后的主 Pfaffian 不全为零，因为 $N$ 次外幂形成非零 $2N$-形式且各该主 Pfaffian 即其有序坐标（等价用交替消元）。故有唯一 $\xi\ne0$ 使
$$
                \kappa_i=\xi v_i\quad(0\le i\le2N). \tag{1309.8}
$$
如需不含未知比例的平方，从 (1309.4)
$K=T^{\mathsf t}M\,\mathrm{diag}(\nu_i-1)M^{-1}$，$\nu_i=-(d_i+1)/d_i$。
余伴在秩亏一的唯一槽上给
$$
 \operatorname{adj}K=
  \Big(\prod_{h\ne N}(\nu_h-1)\Big)(M e_N)
        (e_N^{\mathsf t}M^{-1}T^{-\mathsf t}).
$$
(1309.3) 的转置给 $M D_b^{-1}M=c_0 T^{-\mathsf t}J$，故右侧最后一行为 $(c_0 d_N)^{-1}e_N^{\mathsf t}M J=(c_0d_N)^{-1}v^{\mathsf t}$；此式使用 $Me_N$ 回文。另一方面奇阶交替矩阵的对角余子式为 $\kappa_i^2$。选任一 $v_i\ne0$ 比较，准确得到
$$
              \xi^2=\frac{\prod_{h\ne N} (-(2d_h+1)/d_h)}
                                {c_0 d_N}\ne0 . \tag{1309.9}
$$
于是原问题准确是：已知删第零个坐标的偶阶主 Pfaffian 为零时，删第一个坐标的主 Pfaffian 是否非零。本文没有从全 pencil 简单谱、(1309.3) 的中央全范数或未删的对称 Toeplitz 行列式推出这个缺列命题。全文为纸面证明。