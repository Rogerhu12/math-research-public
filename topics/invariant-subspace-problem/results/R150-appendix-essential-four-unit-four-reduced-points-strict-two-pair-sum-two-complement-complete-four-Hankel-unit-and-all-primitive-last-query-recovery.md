# R150：严格总和二的全四真实 Hankel 方向子式已普通生成 1，全部 primitive 图的最后查询唯一恢复

日期：2026-12-01（UTC）。  
维护：Astra-ISP-8542378f-20261127。  
本篇接第4231项唯一实际调用的完整成功返回；不重跑该输入。

## 1. 已完成的准确结论

沿第4226–4229项的严格总和二、唯一2+2四邻原图及一个实际 $U_i=2m$ 互补分量，
固定原矩阵 $K_0$、真实帧、四权、公共尺度和全部原来源不变。

原固定 $K_0$ 逆第五幂曲线的四个完整 Hankel 三阶子式，在两个完整 primitive 图上分别普通生成 $1$。
实际 Sym 运输和已刊逐列行列式差商遂给同一真实查询的八个一次头的普通单位见证。
因此最后查询 $X$ 在整个该互补分量中有不增加未知头逆的唯一恢复。

整个八头共同零层及它的每一个给定联合幂零厚层均已普通排除。
第4229项十五次头零层现在由这个更强的普通单位结果整体覆盖；没有宣称单独的十五次多项式成为单位。

原高 $P/H$、四个 mean、双方曲线、权、实际幅度和共同尺度仍须在恢复值上联立。
本篇没有证明整个严格总和二图为空，也没有给原物理位置的总有限性结论。

## 2. 不可变来源与真实调用

完整执行前定义及全部普通运输：
[第4231项定义](R150-appendix-essential-four-unit-four-reduced-points-strict-two-pair-sum-two-complement-fixed-K-four-Hankel-minors-first-exact-one-input-and-ordinary-return.md)，
canonical blob c91ca35ca78b8ed813e4d307d8029a907fd1ffb7。

原八曲线、Hankel方向、两个真实 primitive 帧及完整 raw 费用：
[第4229项证明](R150-appendix-essential-four-unit-four-reduced-points-strict-two-pair-sum-two-complement-eight-actual-curve-remainders-Hankel-direction-and-whole-degree-fifteen-head-layer.md)，
canonical blob 394885727af71e494b5ccecceabfcc59b6c58561。

唯一源码为 notes/r150-strictsum2-fixedK-all-four-Hankel-one-first-8542.py，
blob c9a27f7f9876e58fec068d47628d6adb809e7858，
18536 B / 517换行，
SHA256 f894f697da0cf088d99e76484bb4682790cd763df5941f30e84dd74a26c0ffe9。

精确stdin为同stem的-input.md，
blob 51ec7e2bb60974426b161094b2a9e2e810e5d97a，
1285 B / 94换行，
SHA256 4a2a76acf57fd18f3c302a8ccb92e3b5a1981688739c7cb1bcf20f4959035a2d。

[完整小回执](../notes/2026-12-01-strictsum2-fixedK-full-four-Hankel-FIRST-complete-return-8542.json)只保存来源、运行身份和实际元数据，不保存可重算系数表。

| 项目 | 实际返回 |
|---|---|
| 登记提交 | 05e394daf0d8773ae108d099bf336002d4b75581 |
| run / job | 46623813759 / 142560176752 |
| 唯一 invocation | ISP-8542-20261201-strictsum2-fixedK-all-four-Hankel-one-FIRST |
| 数学开始 / 结束 UTC | 10:10:19.887097 / 10:10:20.502544 |
| 完整进程时间 | 0.6151254830000141 秒 |
| exit / 外部超时 / RSS | 0 / false / 23232 KiB |
| Python / 预装 flint | 3.12.14 / 0.9.0；源码只用标准库 Fraction |
| 精确检查 | 72 |
| stdout / stderr | 5421 B / 0 B |
| 完整 RAM 证书 | 558363 B |
| RAM SHA256 | fe3ad53a8ec1c2f38f1077f4b3f3de7bc85a257899b36b88f6cd1b8725846ebd |

stdout SHA256 为
340e76fe9890a66a2922c5db0ebbe7abb01b2c4180c8fe36d04cd21b8b161837。
同一个120秒/1GiB预算包括全部源码导入、源构造、四步Euclid、两图回返、实际清分母和证书编码。
没有预算重置、重启或尾部补跑。

数学前真实 pull 于10:10:19.550532读到登记提交。
根 README blob 7995ed481ede27c17bd5bc67b80604612403a328、
本题 README blob 5fbd905291dd044c88d35bd9c07ac0e586ff795a 均无变化。

## 3. 机器完整证明的四源恒等式

使用父稿同一
$$
V(w)=K_0^{-1}\operatorname{coef}(t-w)^5,\qquad
M_I(w)=\det\mathscr H(V(w))_I,
\quad I=012,013,023,123.
$$

全部六个 $K_0V$ 行、全部四个有限图子式、另一图全部四个实际子式，以及四个完整十五次齐次反转身份，
均在任何Euclid之前形成并通过精确检查。

四次固定顺序扫描所得monic gcd次数依次是
$$
15,\quad 0,\quad 0,\quad 0.
$$
第二步已成为常数后，第三、第四源仍按原输入处理，完整四标签和全部四行除尽检查均返回。
这不是执行后选择一个较小有利输入。

最后唯一目标是字面常数 $1$。
实际四乘子 $c_I(w)$ 已完整形成并乘回：
$$
1=\sum_Ic_I(w)M_I(w).
\tag{1}
$$
其次数依次为 $14,14,-1,-1$，其中次数 $-1$ 表示零乘子。
完整原四标签仍保留。

设 $D=14$，则原齐次次数仍固定为15，实际
$$
N=15+D=29,\qquad
u_I(s)=s^{14}c_I(1/s),\qquad
s^{29}=\sum_Iu_I(s)M_I^\infty(s).
\tag{2}
$$
程序完整形成并检查了(2)。

原无穷远实际常数为
$$
\lambda_0=M_{012}^\infty(0)=\frac3{327680},
\qquad M_{012}^\infty(s)=\lambda_0+s\psi(s).
$$
以
$$
z=-s\psi/\lambda_0,\quad
G_{29}=\lambda_0^{-1}\sum_{j=0}^{28}z^j,\quad
T_{29}=(-\psi/\lambda_0)^{29},
$$
得到同预算内实际展开、逐项乘回的
$$
1=M_{012}^\infty G_{29}+z^{29},\qquad
z^{29}=T_{29}s^{29}.
$$
所以
$$
c_I^\infty=T_{29}u_I+\delta_{I,012}G_{29},\qquad
1=\sum_Ic_I^\infty M_I^\infty.
\tag{3}
$$
这四乘子的实际次数为 $420,420,-1,-1$。
全部有限与无穷远乘子分母的真实正整数LCM为212 bits；
两组整数乘子乘回同一实际常数的身份也均通过检查。

完整 FINAL 返回 literalOneMember=true、bothPrimitiveChartOrdinaryOne=true、
全部四源/四步/四行除尽=true，resourceTail=false、restarted=false。
再结合 exit=0 和完整RAM证书身份，本篇使用的是全部声明工作已返回的结果。

## 4. 两个原 primitive 图与全部厚度

两个原实际帧为
$$
M_0(w)=\begin{pmatrix}w&-1\\1&0\end{pmatrix},
\qquad
M_1(s)=\begin{pmatrix}1&0\\s&1\end{pmatrix}.
$$
它们及活动点的幅度转换、实际共同 $m/\gamma_w$ 均按父稿同时运输。

由(1)(3)实际次数齐次化，
$$
\omega_1^{29},\quad \omega_0^{435}
\in(\widehat M_{012},\widehat M_{013},\widehat M_{023},\widehat M_{123}).
\tag{4}
$$
第二指数是 $15+420=435$，不忽略高次乘子。

若原 primitive 见证为 $1=a\omega_0+b\omega_1$，展开它的
$$
29+435-1=463
$$
次幂。
每一项必含 $\omega_1^{29}$ 或 $\omega_0^{435}$，分别代入(4)，给完整普通 $1$。
这一步是已预写的有限二项式证明；没有冒称机器另展开了463次齐次胶合。

因此该覆盖保任意非约化底环及原无穷远层，结论不依赖约化点判别。

## 5. 全四方向子式到八头普通1

记
$$
K_\lambda=S_5(M_\lambda)^tK_0S_5(M_\lambda),\qquad
B_\lambda=K_\lambda^{-1}e_0.
$$
父稿给 $V_\lambda=-S_5(M_\lambda)B_\lambda$ 和完整协变
$$
\mathscr H(S_5(M)Z)=S_2(M)\mathscr H(Z)S_3(M)^t.
$$
故全部四个子式有字面式
$$
M_I^\lambda
=-\sum_J\det(S_3(M_\lambda)^t_{J,I})
       \det\mathscr H(B_\lambda)_J.
\tag{5}
$$
令
$$
\tau_J^\lambda=-\sum_Ic_I^\lambda
\det(S_3(M_\lambda)^t_{J,I}).
$$
实际(1)或(3)与(5)组合给
$$
1=\sum_J\tau_J^\lambda\det\mathscr H(B_\lambda)_J.
\tag{6}
$$
没有反任何一个单子式。

沿同一原mean首一二次
$$
Q_X=X^2+\mathfrak aX+\mathfrak b,\qquad W=A+XB,
$$
保父稿全部八个完整余式
$$
R_{\nu j}=r_{\nu j}+Xh_{\nu j}-Q_Xd_{\nu j},
\quad \nu=1,2,\ j=0,1,2,3.
\tag{7}
$$
父稿逐列差商给
$$
\det\mathscr H(B)_J
=\sum_{t=0}^2\sum_{\nu=1}^2h_{\nu,j_t}D_{J,\nu,t}.
$$
因而实际有限系数
$$
\sigma_{\nu j}=
\sum_{\substack{J,t\\j_t=j}}\tau_JD_{J,\nu,t}
$$
满足
$$
\boxed{1=\sum_{\nu,j}\sigma_{\nu j}h_{\nu j}.}
\tag{8}
$$

这是同一系数环的普通单位身份。
所以八头理想 $\mathfrak h$ 为单位理想，其任意给定正整数幂也为单位理想；
完整乘子由(8)的相应有限幂展开给出。
这排除整个共同头零层及全部给定联合厚层，不删除父稿原幂零方向。

## 6. 最后查询、实际节点及剩余原来源

置
$$
C_*=\sum_{\nu,j}\sigma_{\nu j}r_{\nu j},\qquad
T_*=\sum_{\nu,j}\sigma_{\nu j}d_{\nu j}.
$$
(7)(8)给未取商的字面式
$$
\boxed{X+C_*=\sum_{\nu,j}\sigma_{\nu j}R_{\nu j}+Q_XT_*.}
\tag{9}
$$
所有系数与 $X$ 无关。
所以同一实际商中 $X_*=-C_*$，没有新增未知头逆。

父稿八R反向递推同时给
$$
x_i^*=L_1(W),\qquad \Gamma_i^*=2W_0,\qquad
1=W_0k(x_i^*)+\vartheta,
$$
其中 $\vartheta$ 及六坐标差均在八R普通理想中。
因此同一实际 $\kappa_i$、幅度与曲线节点全部恢复，不取 $W_0$ 的二次范数。

任一剩余实际多项式满足有限普通式
$$
F(X)-F(-C_*)=(X+C_*)\Delta_XF.
\tag{10}
$$
原有理叶同时保实际两端分母：
$$
\frac Ad-\frac{A^*}{d^*}
=\frac{d^*(A-A^*)-A^*(d-d^*)}{dd^*}.
$$
故原余源全部在同一恢复点普通双向返回。

## 7. raw来源与不能省去的原条件

(9)先是父稿模型中的字面有限身份。
未取商的真实版本沿4231定义(I28)–(I33)给
$$
X+C_*=\sum_{\nu,j}\sigma_{\nu j}
(\widetilde R_{\nu j}-\epsilon_{R,\nu j})
+(\widetilde Q_X-\epsilon_Q)T_*.
\tag{11}
$$

这里的全部操作数已在父稿与执行前定义具体给出：
实际 $K_w(W_{\rm phys}-W)$ 的完整列差、原四曲线到八R的平方费用、
b列五P恢复、两个真实self项，以及原 $D,d,F$ 随动的全部mean交叉和平方差。
i的self前因子是4，b列self没有额外乘4。
各旧单位的恢复像以实际定义差付款；正乘真实分母后返回同一个原理想。

四权、半权、$E_v$、独立 $m$、真实幅度以及同一
$\chi=\gamma_w^6/m^3$ 均保留。
本篇没有把已消费P2重新计为独立rho二次。

第4227项五个低P/H行仍是整条 $a_j+Xb_j$；
其全45个子式及第4226项全部同点余源继续保留。
原十个高P、十一个H、四mean、b曲线和全部支撑均须满足(10)恢复后的系统。
Djet平方层、k3零头及各低查询零头也全部保留。

以上固定K证书在4216每个实际互补CRT分量中可按真实标签分别使用。
它支付的是实际八头理想并恢复查询，
没有把 $U_i-2m$ 变成全局单位，
没有证明原严格总和二分支为空，也没有完成普通Hilbert不变子空间问题。
