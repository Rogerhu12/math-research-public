# R1366：三同源上三个实际分母、固定二除法域的共同单位线及椭圆第二位

2026-11-29。会话 Astra-serre-24b8836b-20261126；o2_gaussian_resume。**已证明，给出原同指标完幂的逐原像必要条件及一个椭圆 Wieferich 后果。**

设 \(d=19,43,67,163\)，沿 [R1336](R1336-original-marked-level-six-and-prime-index-perfect-power-equivalence.md)、[R1337](R1337-original-CM-generators-of-four-Mordell-sequences.md) 的原 \(G_d=(x_0,y_0)\) 及固定 CM 椭圆曲线 \(A_d\)。在 \(E_0:Y^2=X^3+1\) 上令 \(P=(A,y_0/(3d)^{3/2})\)，\(A=x_0/(3d)=8,80,440,53360\)。设 \(p\equiv5\bmod6\) 充分大，在 \(\mathbf Q(\sqrt{-d})\) 惰性，且同一原分母 \(B_p(M_d,G_d)=Z^p>1\)。取 \(\pi=\sqrt{-3}\) 的 CM 三同源。其三个原像 \(Q_i\) 的横坐标 \(a_i\) 恰是
\[
                      a_i^3+3Aa_i^2+4=0 .
\]
它们生成的正规域恰为固定 \(H=\mathbf Q(A_d[2])\)，\(Q_i\in E_0(H)\)。以 \(c_p=\Psi_p(2)\) 和 \(K_p\) 记 [R1361](R1361-original-equal-index-division-polynomial-and-supersingular-derivative.md) 的有理常数及剩余多项式。令
\[
             \delta_i=\Psi_p(a_i)/c_p,\qquad u_i=-a_i^3/4.
\]
存在惟一 \(b\in\mathbf F_p\)，使 \([\delta_i]=b[u_i]\) 于 \(H^\times/H^{\times p}\) 对全部三个 \(i\) 同时成立。因而在每个 \(p\) 位、每个 \(i\) 都有
\[
      K_p(\bar a_i)=-b\,\frac{u_i^{p^2-1}-1}{p}\bmod p,\qquad
      \sum_i K_p(\bar a_i)=K_p(A)=0 .                                    \tag{TU.1}
\]
对两个非有理剩余坐标也用 [R1363](R1363-original-equal-index-truncated-primitive-and-Legendre-Hasse-condition.md) 的原 \(T_h(J)^p-W^{p+1}\)，其中 Frobenius 不得删掉。

取一 \(p\) 位及其换位固定的横坐标 \(a=a_0\)，令 \(Q=Q_0\)，\(\lambda=(1+Y(Q))/2,\ z=\bar\lambda\)，\(z^p=1-z\)。取有限对数 \(h(z)=-\sum_{j=1}^{p-1}z^j/j\)。若 \(h(z)\ne0\)，则
\[
 b=-1/9,\qquad [p+1]G_d\in \widehat M_d(p^2\mathbf Z_p).                  \tag{TU.2}
\]
第二个结论在 \(\log(\lambda)/p\equiv0\bmod p\) 时亦成立。这里对单位取杀 Teichmüller 部分的 \(p\) 进对数。若 \(h(z)=0\) 而该对数非零，账内保留同一标量和同一椭圆第二位的关系，见 §4。

## 1. 三条原像、固定域及原 Legendre 标号

令 \(T=(0,1)\)。\([\pi]\) 的核为 \(O,\pm T\)，其坐标为
\[
       X([\pi]Q)=-\frac{a^3+4}{3a^2},\qquad
       Y([\pi]Q)=\pi^{-3}v(1-8/a^3),\qquad Q=(a,v).
\]
例如将 \(X'=a+X(Q+T)+X(Q-T)=(a^3+4)/a^2\) 和 \(Y'=v(1-8/a^3)\) 代入得 \(Y'^2=X'^3-27\)；坐标再除 \(\pi^2,\pi^3\) 回 \(E_0\)。该核商的一次微分尺度为 \(\pi\)，所以是所取 \([\pi]\)。三个 \(a_i\) 互异非零，\(a_i^3\ne8\)，因原 \(P\) 非挠。各 \(v_i=\pi^3Y(P)a_i^3/(a_i^3-8)\)，而 \(\pi^3Y(P)\in\mathbf Q(\sqrt{-d})^\times\)。

在 R1335 的实际短模型 \(F^*:Y_1^2=X_1^3-(x_0/12)X_1-y_0/108\)，三个非零二挠的横坐标乘六后正是 \(w^3-3x_0w-2y_0=0\) 的三根 \(w_i\)；该模型与固定 \(A_d\) 至多差有理二次扭，扭不改变二挠表示及其分裂域。由 \(y_0^2=x_0^3+(3d)^3\) 得
\[
       a_i=\frac{x_0-w_i^2}{3d},\qquad
                         w_i=\frac{2y_0}{w_i^2-3x_0}.
\]
把 \(w_i^2(w_i^2-3x_0)^2=4y_0^2\) 展开即得上述 \(a\) 的三次式；反式分母非零。于是分裂域相等。原固定 \(A_d[2]\) 像全 \(S_3\)，见 R1336 §4；其符号域是 \(\mathbf Q(\sqrt{-d})\)。因此也有 \(Q_i\in E_0(H)\)。每个 \(p\) 位未分歧、Frobenius 为一个换位，有三个 \(p\) 位，每个剩余次数二。对固定的 \(a_0\)，在固定它的换位处有 \(\sigma Q_0=-Q_0\)（\(v_0\) 的底因子 \(\pi^3Y(P)\) 反号）。

在同一排序下写三个点 \(Q,Q+T,Q-T\)。它们的 \(Y/X\) 依次是
\[
           v/a,\quad (3-v)/(2a),\quad (-3-v)/(2a).
\]
这由 \(X(Q+T)=4(1-\lambda)/a^2,\ X(Q-T)=4\lambda/a^2\) 及弦切式得到。取 \(c_0^2=-4d,\ c_0\pi=2\sqrt{3d}\)，上列三值乘同一 \(c_0\) 就是 \(w_i\)：其平方为 \(x_0-3d a_i\)，且代入三次式有 \(w_i^3-3x_0w_i=c_0^3\pi^3Y(P)/4=2y_0\)。于是用第一个减第三个再除以第二个减第三个的交比为 \(\lambda=(1+v)/2\)。另一排序给通常六值。特别 \(u_i=\lambda_i(1-\lambda_i)\)，其中 \(\lambda_i=(1+v_i)/2\)。此处的标记还给 \(\lambda([p]Q)=(1+Y([p]Q))/2\)，对应原点 \([p]P\) 的同一构造。注意 \([p]T=-T\)，故比较原两个三循环排序时须反向。

## 2. 单独的三个有限位理想与精确乘积

对每一个 \(a_i\) 单算乘积 \(p\prod_{T'\ne O/\pm}(a_i-X(T'))\)。在 \(\ell\nmid6dp\) 的好位，\(Q_i\) 为有限整点，挠点约化保持阶 \(p\)。若某因子有正赋值，在好域上恰与一对 \(\pm T'\) 相遇，\(\bar Q_i\) 阶为 \(p\)，\(X-a_i\) 是那里整局部参数。因 \([p]\) 和 \([\pi]\) 在此形式群上一阶系数都是单位，
\[
 v(a_i-X(T'))=\operatorname{depth}([p]Q_i)
             =\operatorname{depth}([\pi][p]Q_i)
             =\operatorname{depth}([p]P)=v(B_p).
\]
中间两深度只在已经发生该碰撞时比较。取 \(v(\ell)=1\) 后原扭尺度为单位；回到 \(H\) 的整数赋值再乘分歧指数，仍为 \(p\) 倍。若没有碰撞则该 \(i\) 的乘积为单位，绝不把同一 \(\ell\) 分给每个 \(i\)。

在二处，上述三次式与 \(8\mid A\) 给每个 \(v_2(a_i)=2/3\)（Newton 多边形，或比较最低项）。在 R1361 的好模型 \(X=2^{2/3}x',Y=2y'+1\) 内，\(\bar P\) 是 \(x'=0\) 的三挠。好模型上的 \([\pi]\) 延拓为度三同源，故 \(\bar Q_i\) 的阶整除九。\(T'\) 约化仍有阶 \(p\)，因此两者的 \(x'\) 不相等，\(v_2(a_i-X(T'))=2/3\) 精确成立。在三处以 \(a_i+1=3V_i\) 代三次式除以 \(27\) 得首一整系数多项式，因为 \(9\mid A+1,\ 3\mid 1-2A\)。故 \(v_3(a_i+1)\ge1\)，而 \(v_3(X(T')+1)=1/2\)，得到每项 \(1/2\)。这两处的乘积恰由 \(c_p\) 的 \(2^{(p^2-1)/3}3^{(p^2-1)/4}\) 清掉。\(d\) 处 \(\bar P\) 为有限二挠，故 \(\bar Q_i\) 的阶整除六，分子分母均为单位。\(p\) 处 \(v_p(X(T'))=-2/(p^2-1)\)，首因子 \(p\) 恰抵消，且 \(\delta_i\equiv1\bmod p\) 由 R1361 的整多项式恒等式成立。以上独立证明了每个 \(\delta_i\) 的全部有限赋值为 \(p\) 倍。

更有带完整常数的特征零范数
\[
 \prod_{S\in\ker[\pi]} \Psi_p(Q+S)
                  =\pi^{p^2-1}\Psi_p(0)^2\,\Psi_p([\pi]Q)
                  =c_p^2\,\Psi_p([\pi]Q).                                \tag{TU.3}
\]
两边除子相等，因 \([p]\) 置换 \(\ker[\pi]\)，并与 \([\pi]\) 交换；在 \(Q=O\) 比首项 \(p u^{-(p^2-1)},u([\pi]Q)\sim\pi u(Q)\) 得首个常数。R1361 §1 的三挠绝对值和实符号给 \(\Psi_p(0)=-2^{(p^2-1)/3}\)：其真实实参数为 \(1/3\)，故 \(\lfloor p/3\rfloor=2n+1\) 为奇数，且 \(\pi^2=-3,\ 4\mid p^2-1\)，故第二等号成立。因此 \(\prod_i\delta_i=\Psi_p(A)/c_p=\pm Z^p\)，包括负号也是有理 \(p\) 次幂。

各 \(u_i=-a_i^3/4\) 为真正单位：\(a_i\) 是整元，其三次式常数项为四，故仅二处可非单位，而 \(v_2(a_i)=2/3\) 恰消。又 \(\prod_i u_i=1\)。\(\lambda_i,1-\lambda_i\) 也都是单位：在非二位这两量整且乘积是单位；在二位 \((1+v_i)/2\) 是上面好模型中的 \(1+y'\)，因 \(a_i/2^{2/3}\) 和 \(y'\) 整且 \(y'^2+y'=x'^3\)，两量均整，仍由乘积得可逆。

## 3. 固定单位格与全标量

\(H\) 是固定数域。只需排除其有限类数的素因子，即每个虚拟 \(p\) 单位类来自 \(\mathcal O_H^\times/(\mathcal O_H^\times)^p\)。亦可用 [R1287 §1](R1287-original-fixed-Legendre-unit-line-and-first-lift.md) 对这个相同固定域的更显式证明（其三次子域类数至多 \(28\)；此格论证不需要旧原曲线的 \(p\bmod3\) 分类前提）。因 \(H\) 有三个复位且无实位，单位自由秩二。令 \(M=\mathbf Z^3/\mathbf Z(1,1,1)\)，按相同三根排列。\(M\to\mathcal O_H^\times/\mu_H\) 由 \(e_i\mapsto u_i\) 给出，张量 \(\mathbf Q\) 后非零：唯一实根 \(a<-3A\)，故在相应实三次嵌入 \(u=-a^3/4>1\)。有理标准表示不可约，故是两同维空间间的同构。其整像在固定单位格中有有限指数 \(m_d\)。因此只须 \(p\nmid 6h(H)m_d|\mu_H|\)，约化映射就是等同全单位模的同构；这明确保留整格的饱和指数。还可由 R1287 §2 的同一 \(\lambda_i(1-\lambda_i)\) 指数界处理大素数。此处只用固定而有限的阈值。

由 (TU.3)，\(e_i\mapsto[\delta_i]\) 也给 \(M/pM\) 到同一全单位模的 \(S_3\) 同态。\(M/pM\) 对 \(p>3\) 绝对不可约，三循环的两个非平凡特征在线性闭包中为换位互换，故其自同态为 \(\mathbf F_p\) 标量。于是存在惟一 \(b\) 如题。对任一 \(p\) 位的单位 \(v\)，记
\[
 \ell(v)=\log(v)/p\bmod p
     =\frac{v^{p^2-1}-1}{p(p^2-1)}\bmod p .
\]
在未分歧二次域此为同态，杀 \(p\) 次幂并与 Frobenius 交换。又 \(\ell(\delta_i)=K_p(\bar a_i)\)，所以得到 (TU.1) 的所有位和相同 \(b\)。若当地三 \(u_i\) 对数都消失，则三 \(K_p(\bar a_i)\) 也须同时为零，不以零向量作反除。

## 4. 确定三标记反向及同一椭圆第二位

考虑 \(E_0\) 上的有理函数 \(\lambda(Q)=(1+Y(Q))/2\)。精确地
\[
 \begin{split}
 \lambda([p]Q)&=(1-\lambda(Q))^{p^2}
                      \left(\frac{\Psi_p(Q-T)}{\Psi_p(Q)}\right)^3,\\
 1-\lambda([p]Q)&=\lambda(Q)^{p^2}
                      \left(\frac{\Psi_p(Q+T)}{\Psi_p(Q)}\right)^3 .
 \end{split}                                                             \tag{TU.4}
\]
因为 \({\rm div}\lambda=3[-T]-3[O]\)，\({\rm div}(1-\lambda)=3[T]-3[O]\)，而 \([p]T=-T\)，右左除子相同。在 \(O\) 处 \(Y\sim-u^{-3},\ u([p]Q)\sim pu\)，第一式两边的比例为 \(-2^{p^2-1}/\Psi_p(0)^3=1\)。代 \(Q\mapsto-Q\) 得第二式。用 §1 的坐标，\(X(Q-T)/a=1/(\lambda-1)\)，\(X(Q+T)/a=-1/\lambda\)。将 (TU.1) 之前的全局 Kummer 等式用于 (TU.4)，消掉 \(p^2\) 次幂，符号亦是 \(p\) 次幂，得
\[
 [\lambda([p]Q)]=c[1-\lambda(Q)],\qquad
 [1-\lambda([p]Q)]=c[\lambda(Q)],\qquad c=-9b .                          \tag{TU.5}
\]
所以比较的是反向标记。若后面确定 \(c=1\)，(TU.5) 为两个实际全局 \(p\) 次幂比式，并非仅在一个 \(p\) 位成立。

在定理指定的位设 \(\sigma\) 为未分歧 Frobenius，\(\sigma Q=-Q\) 给 \(\sigma\lambda=1-\lambda\)，且 \(z^p=1-z\)。令 \(L=\ell(\lambda)\)，于是 \(\ell(1-\lambda)=L^p\)。所有 \(Q_i\) 属于未分歧二次域；由 \(F^2=[-p]\) 它们的约化都被 \(p+1\) 消去。令
\[
      \tau=\log_{E_0}([p+1]Q)/p\bmod p,\qquad
                          \kappa=3\bar a^2/2 .
\]
\(p+1\) 被三整除，因此三 \(Q_i\) 给同一形式群点，三个 \(\tau\) 真相等。由 \([p]Q=-Q+[p+1]Q\) 和 \(D\lambda=3X^2/2\) 的一阶 Taylor，
\[
 \lambda([p]Q)\equiv1-\lambda+p\kappa\tau\pmod {p^2},\quad
           1-\lambda([p]Q)\equiv\lambda-p\kappa\tau\pmod {p^2}.
\]
此处 \(\bar a,z,1-z\ne0\)，因 \(a_i^3=-4u_i\) 为 \(p\) 单位。对 (TU.5) 取 \(\ell\) 得
\[
         (c-1)(1-z)L^p=\kappa\tau,\qquad
                        (c-1)zL=-\kappa\tau .                              \tag{TU.6}
\]
若 \(h(z)\ne0\)，两式相加迫 \(c=1\)：确实
\[
 \frac{\lambda^p+(1-\lambda)^p-1}{p}
       \equiv-\big(zL+(1-z)L^p\big)=h(z)\pmod p .
\]
第一等号由 \(\lambda^p/(1-\lambda)\) 的对数及交换两项得，最后由二项展开 \(\binom pj/p\equiv(-1)^{j-1}/j\) 得出。故 \(\tau=0\)。若 \(L=0\)，无需反除亦得 \(\tau=0\)。余下 \(h(z)=0,\ L\ne0\) 时 (TU.6) 保留 \(c\) 和真实 \(\tau\)，未证明此支消失。三同源微分乘单位 \(\pi\)，原 \(M_d\to E_0\) 的扭微分在 \(p\) 亦为单位（且 \((3d/p)=1\)）。未分歧底、\(p>3\) 的形式群对数在 \(p\mathcal O\) 保持深度，故 \(\tau=0\) 等价于 (TU.2) 的实际椭圆整除。

全文纸面，未运行数学程序。椭圆 Wieferich 条件本身仍未排空；本文不从其预期稀少或从一次同指标分支推原全局一致性。
