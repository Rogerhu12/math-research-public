# R150：全单位3+1+1的原三边普通覆盖与曲率双厚度

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**完整纯证明；零数学程序、零试算。** 在原外均值 essential-four、rank H=5、准确全单位支撑 $3A+B+C$ 中，记三个真实基点配对为
$$
u=K(X_A,X_B),\qquad v=K(X_A,X_C),\qquad
\ell=K(X_B,X_C).
$$
本篇证明同一个原条件环内的 ordinary 结论
$$
\boxed{1\in(I_{3+1+1},u,v,\ell).}
\tag{1}
$$
所以整个原图由 $D(u),D(v),D(\ell)$ 覆盖。这里没有给三个单边分别付款，也没有断言三边乘积为单位。

新的原来源是 $P_{A,0}$，结合固定 $K$ 的曲率及三个不同物理点。曲率在 $A=0$ 和 $A=\infty$ 的两重厚度都保留，最后还保留 $P_{A,0}$ 给出的三次幂零厚度。

## 1. 本图、既有来源和真实尺度

使用：

- [原长度五代数及 rank 缺陷](R150-appendix-essential-four-outer-mean-length-five-algebra-and-rank-defects.md)；
- [本3+1+1原十五源与首一六维环境](R150-appendix-essential-four-unit-three-plus-one-plus-one-rank-five-original-fifteen-source-recovery-and-monic-six-dimensional-environment.md)，原 blob **e75f291baea3e8b5fa317966a8672289845d81d4**；
- [固定原 $K$ 和长度三 curve-jet 分类](R150-appendix-classification-of-isotropic-length-three-curve-jets.md)，只用其显示的核、对角曲率和无穷远行；blob **303ee02c675847995792a0c174d2312b88bd181c**。

本篇不使用 rank H4 isolated-zero 五点 triangle-cover 的条件单位，也不使用已刊 $3+2$ 的曲率或单边单位。

保留同一原 $L$、真实三重点局部参数和两个不同 simple 点。原代数及 trace 是
$$
\mathcal A=\mathscr R[\epsilon]/(\epsilon^3)\times\mathscr R\times\mathscr R,
\qquad
\tau=(a,0,\kappa;\ b;\ c),
$$
$$
a+b+c=1,\qquad \kappa,b,c\in\mathscr R^\times.
\tag{2}
$$
$X=u_{\rm curve}/L$。三个物理点两两不同，因而在每个标准坐标图，其相应差或齐次 bracket 是原单位。三个 $L$ 值及合法参数的首项也都是原单位。

记
$$
p=K(X_A,X_{A,2}),
$$
其中 $X_{A,2}$ 是同一个真实局部参数下的第二 divided jet。原 isotropy 给 $K(X_A,X_{A,1})=K(X_A,X_A)=0$。相应真实首行元素为
$$
T_0=(p\epsilon^2;\ u;\ v).
\tag{3}
$$
其它 jet 及原 full $P/N$/mean 全部保留；本篇只挑出一个原最高来源使用。

## 2. 固定核与曲率 section 的准确缩放

令原齐次曲线代表为
$$
V_h(X,Y)=(Y^5,XY^4,X^2Y^3,X^3Y^2,X^4Y,X^5)^{\mathsf T}.
$$
在 $Y=1$ 的原有限参数中，固定原核是
$$
K(V(s),V(t))=-(s-t)^2q(s,t),
$$
$$
\begin{aligned}
q(s,t)={}&s^3t+st^3-3s^2t^2+s^3+t^3
-3s^2t-3st^2\\
&-5s^2-5t^2+22st.
\end{aligned}
\tag{4}
$$
其已刊对角曲率为
$$
f(s)=s^2(s-2)(s+6).
$$
若 $A$ 的原有限坐标为 $\alpha$，而实际局部参数满足
$$
s-\alpha=\lambda_A\epsilon+O(\epsilon^2),
\qquad\lambda_A\in\mathscr R^\times,
$$
则
$$
\boxed{p=\lambda_A^2 L_A^{-2}\,
\alpha^2(\alpha-2)(\alpha+6).}
\tag{5}
$$
理由是除 $L$ 的第二 jet 与参数的二阶改变量，只向第二列添加 $X_A,X_{A,1}$ 的倍数；它们与 $X_A$ 的配对均为零。保留下来的二阶主项就是 (5)，没有新增平方根或位置逆。

在 $A$ 的无穷远坐标 $\omega=Y/X$ 中，取同一个原正规代表
$$
V_\infty(\omega)=(\omega^5,\omega^4,\ldots,1)^{\mathsf T}.
$$
由 $V_\infty(\omega)=\omega^5V(1/\omega)$ 和
$K(V,V)=K(V,V')=0$，真实二阶系数为
$$
f_\infty(\omega)=\omega^6 f(1/\omega)
=\omega^2(1-2\omega)(1+6\omega).
$$
因而该图准确有
$$
\boxed{p=\lambda_\infty^2 L_{A,\infty}^{-2}\,
\omega^2(1-2\omega)(1+6\omega).}
\tag{6}
$$
这两式表达同一个原曲率 section
$$
\boxed{\mathfrak f(X,Y)=X^2Y^2(X-2Y)(X+6Y).}
\tag{7}
$$
特别 $0,\infty$ 均为双零点；$2,-6$ 为单零点。下面不以四个 reduced 点替换 (7)。

同样，三边 $u,v,\ell$ 与 (4) 的三个 $q$ 值只差已付单位：不同支撑的平方差及各自 $L$ 值。以下在其零面使用 $q$，都是实际原边的 ordinary 单位倍数。

## 3. 三边同零时的四个曲率闭面

先记几何理想
$$
J=(u,v,\ell).
$$
本节只证明每个准确曲率位置面上的 ordinary 返回；第5节再保重数合并。

### 3.1 $A=0$

若 $B,C$ 均在原有限图，记其坐标为 $\beta,\gamma$。它们不同于 $A$，所以 $\beta,\gamma,\beta-\gamma$ 是原单位。在 $A=0$ 上，
$$
q(0,\beta)=\beta^2(\beta-5),\qquad
q(0,\gamma)=\gamma^2(\gamma-5).
$$
因此原 $u,v$ 分别 ordinary 返回 $\beta-5,\gamma-5$。它们的差返回原单位 $\beta-\gamma$，故
$$
1\in J+(\alpha).
\tag{8}
$$
含其它无穷远点的同一面由第4节完整处理。

### 3.2 $A=2$

由原 (4)，
$$
q(2,t)=(t-2)(3t^2-17t+6).
$$
$\beta-2,\gamma-2$ 均为已付不同支撑单位。令
$$
H_2(t)=3t^2-17t+6,\qquad
S=\beta+\gamma,\quad T=\beta\gamma.
$$
以下是准确的 ordinary 组合：
$$
3S-17=\frac{H_2(\beta)-H_2(\gamma)}{\beta-\gamma},
\qquad
3T-6=\beta(3S-17)-H_2(\beta).
\tag{9}
$$
所以 $S-17/3,T-2$ 都来自原 $u,v$。固定核对这两个点写为
$$
q(\beta,\gamma)=\mathcal Q(S,T),
$$
$$
\mathcal Q(S,T)=S^3+(T-5)S^2-6TS-5T^2+32T.
\tag{10}
$$
有完全有理的非零常数
$$
\mathcal Q(17/3,2)=\frac{1664}{27}.
\tag{11}
$$
为明确这是 ordinary 返回而非只代一个点，任意 $S_0,T_0$ 均有字面身份
$$
\begin{aligned}
\mathcal Q(S,T)-\mathcal Q(S_0,T_0)
={}&(S-S_0)\{S^2+SS_0+S_0^2
+(T-5)(S+S_0)-6T\}\\
&+(T-T_0)\{S_0^2-6S_0-5(T+T_0)+32\}.
\end{aligned}
\tag{12}
$$
取 $(S_0,T_0)=(17/3,2)$，用 (9)、原 $\ell$ 和 (12) 返回 (11)，再除该非零有理常数，即
$$
1\in J+(\alpha-2).
\tag{13}
$$

### 3.3 $A=-6$

这时
$$
q(-6,t)=-(t+6)(5t^2+65t+66).
$$
令 $H_{-6}(t)=5t^2+65t+66$。同样的两个原组合是
$$
5S+65=\frac{H_{-6}(\beta)-H_{-6}(\gamma)}
{\beta-\gamma},
\qquad
5T-66=\beta(5S+65)-H_{-6}(\beta).
\tag{14}
$$
因此 $S+13,T-66/5$ 有 ordinary 原来源。代同一 (12)，这次常数为
$$
\mathcal Q(-13,66/5)=-\frac{1152}{5}\ne0.
\tag{15}
$$
与原 $\ell$ 合成，得到
$$
1\in J+(\alpha+6).
\tag{16}
$$

### 3.4 $A=\infty$

此处 $B,C$ 必须与 $A$ 不同。在其齐次坐标中，$Y_B,Y_C$ 都是相应不同支撑单位。原 $K$ 最后一行准确给
$$
e_5^{\mathsf T}KV_h(X,Y)=-Y^4(X+Y).
\tag{17}
$$
除去旧 $Y_B^4,Y_C^4$ 及 $L$ 尺度后，原 $u,v$ 分别返回
$X_B+Y_B$ 和 $X_C+Y_C$。于是
$$
X_BY_C-X_CY_B
=(X_B+Y_B)Y_C-(X_C+Y_C)Y_B
$$
属于同一 ordinary 理想，左侧为旧不同支撑单位。这给
$$
1\in J+(\omega)
\tag{18}
$$
于 $A$ 的真实无穷远图；还没有把 $\omega^2$ 删除。

## 4. 其它两个点的无穷远面没有被略去

若 $B=\infty$，则 $A,C$ 与 $B$ 不同。原 $u,\ell$ 和 (17) 分别返回 $X_A+Y_A$、$X_C+Y_C$；同一个 bracket 组合给
$$
1\in J+(Y_B)
$$
在 $X_B=1$ 的标准图中。这里使用的 $Y_A,Y_C$ 逆在该精确面上直接由旧 bracket 的逆给出。例如 $X_B=1$ 时，$[A,B]=X_AY_B-Y_A$，所以 $Y_A\equiv-[A,B]\pmod{Y_B}$；恢复其逆只添加 $Y_B$ 的普通误差。若 $C=\infty$，用原 $v,\ell$ 得对称的返回。

因此第3节在 $\beta,\gamma$ 有限图上的每条返回都可按普通局部化消去所清的有限坐标幂，拼回整个相应曲率闭面。其机制完全有限：若在 $R[f^{-1}]$ 中给出 $1$ 的 ordinary 身份，先清掉实际有限分母得 $f^N\in J$；若零面已有
$1=U+fV$、$U\in J$，就以
$$
1=U\sum_{j=0}^{N-1}(fV)^j+(fV)^N
\tag{19}
$$
返回 $1$。这不把几何不交误作原理想归属。

标准射影图的有限覆盖也用同样的普通幂拼合：若已付覆盖元素 $f_i$ 满足 $\sum a_if_i=1$，且各图清算给 $f_i^{N_i}\in J$，则展开
$(\sum a_if_i)^{1+\sum(N_i-1)}$ 的每一项都含某个 $f_i^{N_i}$。由此返回1，保留所有幂零厚度。

## 5. 曲率的两个平方厚度与四头几何单位理想

由 (8)，在有限 $A$ 图可写
$$
1=U_0+\alpha V_0,\qquad U_0\in J.
$$
准确有限平方提升是
$$
1=U_0(1+\alpha V_0)+\alpha^2V_0^2.
\tag{20}
$$
因此可把 (8) 升为 $1\in J+(\alpha^2)$。将这个身份与 (13)、(16) 相乘，所有含至少一个 $J$ 项的项仍在 $J$；唯一余项是
$\alpha^2(\alpha-2)(\alpha+6)$ 的倍数。由实际缩放 (5)，得到
$$
1\in J+(p)
$$
于整个有限 $A$ 图。

无穷远图同理，但必须使用 (6)。先把 (18) 以 (20) 的相同公式升为
$1\in J+(\omega^2)$。其它两个曲率点为
$\omega=1/2,-1/6$，分别由 (13)、(16) 通过真实坐标过渡返回；此处 $\omega$ 在这两个精确面上为单位，过渡及实际有限分母均按 (19) 回填。相乘后唯一余项是
$$
\omega^2(1-2\omega)(1+6\omega),
$$
再由 (6) 返回 $p$。有限标准图拼合给完整几何结论
$$
\boxed{(p,u,v,\ell)=(1)}
\tag{21}
$$
在原三个不同物理点、同一个 $L$ 和真实三 jet 的参数环中成立。

这一步只使用原物理核、旧不同支撑/尺度单位及有限普通组合。没有从点集分类直接取 radical；两个平方零点都经过 (20)。

## 6. 原 $P_{A,0}$ 的三次厚度把四头降为三边

由 (2)–(3)，设
$$
z=\kappa p,\qquad s_1=bu+cv,\qquad
S_2=bu^2+cv^2,\quad S_3=bu^3+cv^3.
$$
同一个原最高来源有未经取商的完整身份
$$
P_0=(z+s_1)^3-\frac32(z+s_1)S_2+\frac12S_3.
$$
因而
$$
\boxed{
P_0-z^3
=3z^2s_1+3zs_1^2+s_1^3
-\frac32(z+s_1)S_2+\frac12S_3
\in(u,v).}
\tag{22}
$$
右边是显示的有限多项式；需要单个 $u,v$ 乘子时，按依次令 $u=0$、再令 $v=0$ 的字面差商拆分即可，不除 $u$ 或 $v$。

令
$$
J_{\rm orig}=I_{3+1+1}+(u,v,\ell).
$$
由 (22) 和旧 $\kappa$ 单位，
$$
p^3\in J_{\rm orig}.
\tag{23}
$$
现在使用 (21) 的实际普通返回，写为
$$
1=U+pV,\qquad U\in J_{\rm orig}.
$$
最后一次准确有限提升为
$$
\boxed{
1=U\{1+pV+(pV)^2\}+(pV)^3.}
\tag{24}
$$
两项都在 $J_{\rm orig}$，这就证明 (1)。本步没有把 $p^3=0$ 改成 $p=0$。

## 7. 后继可用范围

在本全单位 $3+1+1$ 原图，(1) 给三个开图 $D(u),D(v),D(\ell)$ 的 ordinary 覆盖。特别在精确条件商
$$
I_{3+1+1}+(u,v)
$$
上，$\ell$ 由同一普通身份付款为单位。

本篇没有排空这三个开图，没有证明 $u$、$v$ 或 $\ell$ 在整个图中单独可逆，也没有借任何 $3+2$ 的条件单位。权 $a$、两个 half-weight 面、全部原 mean/P/N、其它曲线 jets 和原固定 $K$ 关系仍留在后继中。完整 $3+1+1$ 及普通 ISP 均继续开放。
