# R1471　原短 Hahn 平方臂的双向有限分部与同一终止权上的两个读数

日期：2026-11-30。会话：Astra-serre-24b8836b-20261126；o1_theta_resume。**已证明下列有限分部与共同读数恒等式；未证明两个原读数不能同时为零。**

沿原 $p\equiv-1\pmod{12}$ 的分支，令 $p=6k-1>37,\ N=k-1,\ n=2k-1,\ m=3k-1$（故 $k$ 为偶数），在 $\mathbf F_p$ 内有 $-2n=n+2=4/3$。采用 [R1468](R1468-original-half-Dixon-confluent-remainders-and-fourth-Hahn-arm.md) 的有限三参数和 $\mathcal U$、原 Hahn 规范 $K$，以及 $v^2=-108,D\Psi=\delta,\Gamma=(2v)^{2k}$。本篇将其中简单节点线的**实际平方和**沿参数三角移到真终止边，再将全部边界项逐次求和。对每个切点给同一线性泛函的一齐次输入与一非齐次输入，特别包括原 $e,K_4$ 的切点。各式都是有限代数恒等。

## 1. 原物理臂和另一条真终止边

置 $d_*=-2n$，$N\le j\le n,\ b=2n-j$，
$$
 F_i^b(r)=(r)_i(-b-r)_i,\qquad
 U_j(r)=\sum_{i=0}^{N}\frac{(-j)_i F_i^b(r)}{(d_*)_i(i!)^2}.
$$
于是 $U_n(r)=q_{r-1}(0)/[K(3r-1)]$（$1\le r\le k$）。对任一整数 $1\le s\le N$，记
$$M_s=\sum_{r=1}^s(2r+n)U_n(r)^2.$$
在 $s=N$ 的源上，R1194.19 和 R1468.6 的精确尺度为
$$
 e=\frac{\delta\Gamma K}{4v}U_n(k),\qquad
 e=0\quad\Longrightarrow\quad
 K_4=\frac{9\delta^2\Gamma K^2}{4v^2(3N)(3N+1)q_{N-1}(0)}M_N .
 \tag{1}
$$
这里 $3r-1=3(2r+n)/2$，且 $e=0$ 时相邻原谱 $q_{N-1}(0)\ne0$。另一端 $j=N$ 由有限 Saalschütz 得
$$
 U_N(r)=\frac{(d_*-r)_N(r-N)_N}{(d_*)_N(-N)_N}.
$$
故 $1\le r\le N$ 时全为零，$r=k$ 时为单位。平移的边界将包括这个单位所在的点。

## 2. 保持实际权的相邻层和逆伴随

对 $N\le j<n$ 定义
$$
 L_jf(r)=f(r)-\frac{r(r+b-j-1)}{(j+1)(2r+b)}[f(r+1)-f(r)] .
$$
代入两相邻 Pochhammer 比，或乘开清母，得 $L_jF_i^{b-1}=(j+1-i)F_i^b/(j+1)$，从而 $L_jU_{j+1}=U_j$。相对于源侧权 $2r+b$ 与邻侧权 $2r+b-1$，整行伴随是
$$
 L_j^*g(r)=
 \frac{(r+b)(r+j+1)g(r)-(r-1)(r+b-j-2)g(r-1)}
 {(j+1)(2r+b-1)} .
$$
完整有限求和给
$$
 \sum_{r=1}^s(2r+b)(L_j f)(r)g(r)
 =\sum_{r=1}^s(2r+b-1)f(r)(L_j^*g)(r)
     -\frac{s(s+b-j-1)}{j+1}g(s)f(s+1).                 \tag{2}
$$
低端因 $r-1=0$ 消失。反置 Newton 基为
$$Q_i^b(r)=(1-r)_i(1+b+r)_i.$$
有严格逐格的恒等
$$
 L_j^*Q_i^b=\frac{j+i+2}{j+1}Q_i^{b-1}.                 \tag{3}
$$
确实伴随分子在 $r\mapsto1-b-r$ 下反号，除掉 $2r+b-1$ 后是 $-r(b-1+r)$ 的次数至多 $i$ 的多项式（最高次项在分子中相消）。它在 $r=1,\ldots,i$ 全零，包含 $r=1$ 的下边。$r=i+1$ 处只余第一项，二者系数的比用 $(b+i+2)_i/(b+i+1)_i=(b+2i+1)/(b+i+1)$ 算得 (3)；$i=0$ 亦直接成立。

将 $U_n=\sum_{i=0}^Ng_iQ_i^n$ 写在这同一基中。完整连接系数为
$$
 F_l^b=\sum_{i=0}^l\frac{(l!)^2(-b-1)_{l-i}}{(i!)^2(l-i)!}Q_i^b.
$$
在 $u=-r(b+r)$ 中，乘 $u-l(b-l)$ 将 $Q_i^b$ 送到 $Q_{i+1}^b-(l+i+1)(b-l+i+1)Q_i^b$，逐次代入即得所示系数，首行为一。取 $b=n$，得到
$$
 g_i=\frac{(-n)_{N+1}}{(-2n)_N}
     \frac{(-n)_{N-i}}{(i-n)(i!)^2(N-i)!}.               \tag{4}
$$
具体地，提去 $(-n)_i/[(-2n)_i(i!)^2]$ 后余和是
$\sum_{h=0}^{N-i}(a)_h(c)_h/[(a+c+1)_h h!]$，$a=i-n,c=-n-1$。若第 $h$ 项为 $u_h$，则 $\Delta_h[h(h+a+c)u_h/(ac)]=u_h$。保留末端 $N-i+1$ 得余和 $(a+1)_{N-i}(c+1)_{N-i}/[(a+c+1)_{N-i}(N-i)!]$，即 (4)。

以 $G_n=U_n$ 和 $L_j^*G_j=G_{j+1}$ 在次数 $\le N$ 的各层反推。由 (3) 每个次数对角都是单位，故真逆唯一。在上边
$$
 G_j(s)=\frac{j+1}{n+1}\sum_{i=0}^{s-1} b_i^{(s)}(j+2)_i(2n+s+1-j)_i,\qquad
 b_i^{(s)}=g_i\frac{(1-s)_i}{(n+2)_i}.                  \tag{5}
$$
这里用了 $\prod_{h=j}^{n-1}(h+1)/(h+i+2)=(j+1)(j+2)_i/[(n+1)(n+2)_i]$；$i\ge s$ 精确消去是 $Q_i^b(s)=0$。对 $f=U_{j+1},g=G_j$ 将 (2) 从 $j=N$ 求至 $n-1$。最初的内部和全零；最终的内部和为 $M_s$。因此
$$
 M_s=\sum_{j=N}^{n-1}\frac{s(s+2n-2j-1)}{j+1}G_j(s)U_{j+1}(s+1). \tag{6}
$$
整段的多项式逆伴随已计入 $U_n$ 的最高次 $N$，而非删去一项后的形式反演。

## 3. 移动上边的另一有限差分

下文固定 $r=s+1,\ D_s=2n+s,\ S_s=D_s+1$；$D_s$ 只是整数。令
$$
 W_{j,r}=j^{\underline r}(2n-j+1)_r,\qquad X_j=W_{j,r}U_j(r),\qquad
 c_r=\frac{(r)_k}{(-2n)_N(N!)^2}.
$$
R1468.9 的未除式取 $A=j-2n-r,\ B=-j,\ C=r$，给
$$
 X_{j+1}-X_j=c_r(D_s-2j)\,
  j^{\underline N}(D_s-j)^{\underline N}\,
  j^{\underline s}(D_s-j)^{\underline s}.                  \tag{7}
$$
核算中 $(A)_k=(-1)^k(2n+r-j)^{\underline k}$，$(B)_N=(-1)^N j^{\underline N}$，$A(A+C)(B-1)=-(2n+r-j)(2n-j)(j+1)$；同 $W_{j+1,r}$ 相乘给 (7)。初值 $X_N=0$：$s<N$ 时由 $U_N(s+1)=0$，$s=N$ 时 $U_N(k)$ 虽为单位但 $N^{\underline k}=0$。不以 $W_{N,k}$ 为分母。在 $j\ge N+1$ 时所用的 $W_{j,r}$ 均非零。

为计算 (6)，置 $t=j+1,\ S=S_s$，并定义
$$
 A_i(t)=\frac{(t+1)_i(S-t+1)_i}{t^{\underline{s+1}}(S-t)^{\underline{s+1}}},\qquad
 V_i(t)=\frac{(t)_i(S+1-t)_i}{(t-1)^{\underline s}(S-t)^{\underline s}} .
$$
$W_{j+1,r}=t^{\underline{s+1}}(S-t)^{\underline{s+1}}$。直接相减得
$$
 \Delta_t V_i(t)=(S-2t)\big[(i-s)A_i(t)-i^2(S+i-s)A_{i-1}(t)\big],               \tag{8}
$$
$i=0$ 时末项作零。可分别把 $V_i(t+1),V_i(t)$ 除以 $A_i(t)$；所得为 $(S-t)^2(t-s)/(S-t+i)$ 与 $t^2(S-t-s)/(t+i)$。通分后 (8) 由 $t(S-t)+iS+i^2=(t+i)(S-t+i)$ 得到，故也在分式有表观极的点以消去后的式子读取。

从末端 $t_s^{(s)}=0$ 唯一向下解
$$
 (i-s)t_i^{(s)}-(i+1)^2(i-n)t_{i+1}^{(s)}=b_i^{(s)}\qquad(0\le i<s),\qquad
 V(t)=\sum_{i<s}t_i^{(s)}V_i(t).                            \tag{9}
$$
式中 $S+i+1-s=2n+i+2=i-n$。由 (5)–(9) 有带真两端的恒等式
$$
 \frac{n+1}{s}M_s
 =\sum_{j=N}^{n-1} X_{j+1}\Delta V(j+1)
 =X_nV(n+1)-\sum_{j=N}^{n-1}(X_{j+1}-X_j)V(j+1).        \tag{10}
$$
这里用 $X_N=0$，$V(N+1)$ 本身有定义。对 (7) 的每个 $V_i$ 项，准确约掉两因子 $j^{\underline s}(D_s-j)^{\underline s}$。余下的求和不需要残留多重和。置 $l=N+i$，则
$$
 \Delta_j[(j-N)_{l+1}(D_s-j-N+1)_{l+1}]
 =(l+1)(D_s-2j)(j-N+1)_l(D_s-j-N+1)_l .
$$
右侧的两个升阶乘恰等于 $j^{\underline N}(j+1)_i$ 与 $(D_s-j)^{\underline N}(D_s-j+1)_i$。在 $j=N$ 首端为零，$j=n$ 末端除以 $l+1$ 后为
$$
 (k)_k(k+s+1)_k\frac{(n+1)_i(n+s+2)_i}{k+i}.
$$
这一积分对 $0\le i\le s$ 亦成立，以下用到最末的 $i=s$。

## 4. 两个原输入归到同一末端泛函

定义
$$
 \mathcal L_s(z)=\sum_{i=0}^s z_i\frac{(n+1)_i(n+s+2)_i}{k+i},\quad
 C_s=c_{s+1}(k)_k(k+s+1)_k,\quad
 a_i^{(s)}=\frac{(s!)^2(n+1-s)_{s-i}}{(i!)^2(s-i)!}.
$$
于是对每个切点都有
$$
 \boxed{\quad X_n=C_s\mathcal L_s(a^{(s)}),\qquad
 \frac{n+1}{s}M_s=X_nV(n+1)-C_s\mathcal L_s(t^{(s)}).\quad}          \tag{11}
$$
第二式直接由 (10) 和上节的有限积分。第一式用 (7) 与 $X_N=0$，将 $j^{\underline s}(D_s-j)^{\underline s}$ 按 §2 的 $F_s^{D_s}(-j)$ 连接式展开，其 $Q_i^{D_s}(-j)=(j+1)_i(D_s-j+1)_i$ 的系数正是 $a_i^{(s)}$，因 $-D_s-1=n+1-s$ 于底域。故两式共用同一个 $C_s$ 和同一个末端权。全部 $a_i^{(s)},g_i,C_s,W_{n,s+1}$ 为单位。

齐次输入的相邻比为
$$
 \frac{a_{i+1}^{(s)}}{a_i^{(s)}}=\frac{i-s}{(i-n)(i+1)^2}.
$$
所以 (9) 的齐次核由 $a^{(s)}$ 生成；无须判定某个矩阵平方和。令 $h_i^{(s)}=t_i^{(s)}/a_i^{(s)}$，则 $h_s^{(s)}=0$ 且
$$
 h_i^{(s)}-h_{i+1}^{(s)}
 =\frac{n g_0}{s a_0^{(s)}}\,
 \frac{(-n)_i(-N)_i}{(k+1)_i(n+2)_i(i-n)}
 \qquad (0\le i<s).                                         \tag{12}
$$
代入 (4)、(5)，用 $(1-s)_i/(i-s)=(-s)_i/(-s)$ 即得；特别去掉显示的整臂标量后，增量同切点 $s$ 无关。$k\mathcal L_s(a^{(s)})/a_0^{(s)}$ 准确为底域中上下参数和相差一、由 $-s$ 真终止的和
$$
 {}_4F_3\!\left(\begin{matrix}-s,\ n+s+2,\ n+1,\ k\\ -n,\ k+1,\ 1\end{matrix};1\right).
$$
在 $s=N$，此处 $n+N+2=m+1$。条件 $e=0$ 恰杀 (11) 中的 $X_nV(n+1)$，从而 (1) 的原第四式以全尺度只读 $-NC_N\mathcal L_N(t^{(N)})/(n+1)$ 作为 $M_N$。所以原共同零等价于该带反前缀的读数与无前缀的读数同时为零；沿 (9) 加齐次解只改变第一读数的倍数。

最后核算反除范围。$j+1,j+i+2\le 3k<p$；$1\le r\le s\le N$ 时 $2r+b$ 与 $2r+b-1$ 严格介于 $0,p$。在 (3) 检查到 $r=i+1$ 时 $b+2i+1\le5k-2<p$。(7) 的唯一初边零权已单独处理。在 $N+1\le t\le n+1$，$t-1\ge N$、$S-t\ge n+s$，故 $V(t)$ 既无初极亦无末极，(8) 用到的 $A_i$ 在求和点 $t\le n$ 亦有定义。$i-s\ne0$ 于 $i<s$，$i-n\ne0$ 于 $i\le N$。$(n+s+2)_i$ 的最大因子 $\le n+2N+1<p$，$k+i\le n<p$，其余单位由同段的阶乘或非零下降阶乘可见。以上支付实际参数平移、移动边界以及共同泛函。R1194 的原非齐次 Wilson 方程与 R1301 的两前缀有其各自归一，本篇没有由任一表示推出短平方臂非零。全文为纸证。

## 来源

- [R1468](R1468-original-half-Dixon-confluent-remainders-and-fourth-Hahn-arm.md) §§3–6、§9：同一有限三参数和、原Hahn臂及保留末项的参数平移。
- [R1194](R1194-original-Dixon-Hahn-extension-and-exact-kernel-norm.md) (1194.19–20)及§9.10：原非齐次谱、完整加权平方臂与Hahn规范。
- [R1301](R1301-original-Fermat-full-spectrum-central-resonance-and-character-intertwiners.md) §§1–2：同一个 $e,K_4$ 的物理尺度。邻格单位只作显示分母，不作有限域平方和非零的替代。

全部端点、初边零权及单位范围在正文支付。一般切点的末端 $X_nV(n+1)$ 保留；只有原切点 $s=N$ 且 $e=0$ 时才据原读数将它消去。O0–O6保持开放并继续。
