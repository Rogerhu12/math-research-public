# O4 工作续接：同一 cusp 的 Frobenius 与完整无穷远行

**已证明：同一原 cusp 与实际整模的全部显示身份。共同零与指定 CM 行非零仍待。**

2026-11-29。全部身份在 R1257、R1268、R1307、R1394、R1397 的原最高纯模型上读取。本札只支付原来源和有限读数；没有证明 $I/pI$ 的共同根非零，也没有把三阶 Bol 的二次 Hecke 特征删去。

## 1. 原 canonical cusp 的三个精确常数

写 $q=q_6^6$，并取 R913.15、18 及 R1257.7 的同一标记 cusp：
$\mathfrak a(q_6)=1$，$\mathrm{Ha}(q_6)=1$，$\Phi^{\rm cusp}(F)=F(q_6)dq_6/q_6$。
这里 $\mathfrak a$ 是 canonical Igusa Hodge section；在原 $b$-frame 中 $u=\mathfrak a_b^2$。于是对原实际 new 输入
$$
T\in k[B]_{\le n}\oplus b^2k[B]_{<n},\qquad B=b^3,
$$
有完整局部函数恒等式
$$
\mathcal F_T(q_6)=12\,\frac{T(b(q_6))}{A(b(q_6))},\qquad
\beta_{\rm bd}=\frac{u\,db}{r}=12\,\frac{dq_6}{q_6}.
\tag{CF.1}
$$
第一式来自 $\mathcal F_T=12r^{n+1}T$、$\mathrm{Ha}=r^{n+1}A$，在同一 Tate frame 相除。第二式也可直接以原 KS $db/(2r)$ 与 $dq/q=6dq_6/q_6$ 比较。它是在原形式输入 $T=A$ 的边界上用 KS；没有将 $A$ 加进实际 new 空间。

设 $t_\infty=1/b=c_\infty q_6+\cdots$。R1307 §2 已付这一分支到 $b=\infty$ 不分歧；不是再乘粗 Tate 参数的分歧六。因此
$$
u=12b^2+\cdots,\qquad
\epsilon_\infty=12c_\infty,\qquad c_\infty^6=-6912.
\tag{CF.2}
$$
最后一式来自同一 $j=6912b^3(1-b^3)$ 和 $j(q)=q^{-1}+744+\cdots$。它只固定由原标记选择的根，不重新选择六次相位。

定义真正的 weight-six section
$$
\phi_6=r\varpi_b^6 .
$$
由 $\Delta_b=-432r^2$，有 $\phi_6^2=-\Delta/432$。原 good frame 满足
$r=q_{\rm good}^6$、$\varpi_b=q_{\rm good}^{-1}\varpi_g$，故 $\phi_{6,g}=1$。
在 marked Tate frame，
$$
\phi_6(q_6)=c_6q_6^3(1+q_6^6k[[q_6^6]]),\qquad
c_6^2=-1/432,\qquad c_6=-c_\infty^3/1728 .
\tag{CF.3}
$$
这里只需标准 Tate discriminant 的 $\Delta(q)=q(1+qk[[q]])$，不靠从平方常数猜整个单位尾。最后一个号由 $\phi_6=r/u^3$ 的同一 cusp 表达和 (CF.2) 固定。全部 $c_\infty,c_6$ 保原支。

## 2. 原 Q 平方确实读同一个 U_{p^2}

令 $\sigma$ 为原系数算术 Frobenius。它固定 $b,u,t_\infty$。Tate 的 $q(j)$ 在 $\mathbf F_p[[j^{-1}]]$，故 $\sigma(q)=q$。因此
$$
\sigma(q_6)=\varepsilon q_6,\qquad
\varepsilon=c_\infty^{1-p}\in\mu_6,\qquad
\varepsilon^{p+1}=1 .
\tag{CF.4}
$$
$p\equiv-1\bmod6$ 给 $c_\infty\in\mathbf F_{p^2}$。这里没有要求 $t_\infty/q_6$ 的尾只含 $q_6^6$；实际 $j(b)$ 的 $b^3$ 项允许 $q_6^3$，也没有要求该尾的每个系数都在 $\mathbf F_p$。

写 $a_j(T)=[q_6^j]\mathcal F_T$。由 (CF.1)、(CF.4)，
$$
a_j(\sigma T)=\varepsilon^j a_j(T)^p .
$$
原 $k$-linear $\mathsf Q=C_{\rm abs}\circ\sigma$，而原 Cartier Fourier 公式逐项读 $a_{pj}^{1/p}$。因此
$$
a_j(\mathsf QT)=\varepsilon^j a_{pj}(T),\qquad
\boxed{\ a_j(\mathsf Q^2T)=a_{p^2j}(T)\ } .
\tag{CF.5}
$$
此处 $\sigma$ 同时作用原未分歧系数；合成后的 $\mathsf Q$ 和平方均是 $k$-linear。外部 $\lambda$ 及 $I/pI$ 系数不另取 Frobenius。第二式只是实际 cusp realization，不给单位谱参数非平方性、ordinary 维数或 period 非零。

## 3. 原第三无穷远行只读前 3p-1 个 Fourier 系数

R1397.15 的完整 scalar function 为
$$
S_T=N^3(T/A)
=-\frac{\mathrm{Ha}^4}{96A_1^6\phi_6^p}
   \mathrm{Bol}_3(\mathrm{Ha}\mathcal F_T).
\tag{CF.6}
$$
两边权同为零；在 good frame $\phi_{6,g}=1$，该式严格恢复 R1397.15，不是只在 cusp 相等。使用同一个
$\theta_6^3\mathcal F_T=216\mathrm{Ha}^2
\mathrm{Bol}_3(\mathrm{Ha}\mathcal F_T)$，
在 marked cusp 得
$$
S_T(q_6)=
-\frac{\theta_6^3\mathcal F_T(q_6)}
 {20736A_1^6\phi_6(q_6)^p}.
\tag{CF.7}
$$

保 R1316 的原单极代表 $K_\lambda(b)=O(b^{-2})$，定义
$$
\mathcal K_\lambda(q_6)
=q_6K_\lambda(b(q_6))\,\frac{db}{dq_6}
=\sum_{j\ge1}k_j(\lambda)q_6^j .
\tag{CF.8}
$$
由 $b\sim c_\infty^{-1}q_6^{-1}$，其阶至少一。原 $\mathcal F_T$ 是 cusp form，$\theta_6^3\mathcal F_T$ 亦正阶。

(CF.3) 给
$$
\phi_6(q_6)^{-p}
=c_6^{-p}q_6^{-3p}(1+q_6^{6p}k[[q_6^{6p}]]).
$$
将它代入 R1394.21 的原等式
$\partial_\lambda^3L_\lambda(T)=\operatorname{Res}_{b=\infty}
 K_\lambda S_T\,db$，全部非首 $p$ 次单位尾都不可能进入 $q_6^{3p}$ 槽：另两个因子各有正阶。这准确得到
$$
\boxed{\ 
\partial_\lambda^3L_\lambda(T)
=-\frac{1}{20736A_1^6c_6^p}
[q_6^{3p}]\,
\mathcal K_\lambda(q_6)\,\theta_6^3\mathcal F_T(q_6).
\ }
\tag{CF.9}
$$
无穷远留数的号已经包含在 $db/dq_6$，不能再添一个负号；参数比较的分歧指数为一，也不能再乘或除六。

等价地，令 $C_\infty=-(20736A_1^6c_6^p)^{-1}$，
$$
\partial_\lambda^3L_\lambda(T)
=C_\infty\!
\sum_{\substack{1\le j\le3p-1\\(j,3p)=1}}
 j^3k_{3p-j}(\lambda)a_j(T).
\tag{CF.10}
$$
$p\mid j$ 因 $\theta_6^3$ 的 $j^3$ 为零而消；$3\mid j$ 因 R1257 §5 原 new translation 支撑为零而消。偶 $j$ 并没有删掉。本式保所有低 Fourier 系数，不以 $j=1$ 一项代替完整无穷远返回；换 $b$ 展开为 $q_6$ 展开会混合这些项。

## 4. 真正 I/pI 中的完整有限 Hecke 读数

令 $\mathbb A=\mathbb A_W/p\mathbb A_W$ 为 R1268 同一实际饱和 Hecke order 的约化，$\ell=a_1$。R1257.19 与 R1268 给
$$
\mathbb A\xrightarrow{\sim}\mathscr T^*,\qquad a\mapsto\ell\circ a .
$$
对每个正整数 $j$，定义唯一的 $a[j]\in\mathbb A$ 使
$a_j=\ell\circ a[j]$。当 $(j,6p)=1$ 时，准确有
$$
a[j]=j^{-(m+1)}\zeta_6^{-j_0\epsilon_j}\mathsf H_j .
\tag{CF.11}
$$
这使用 R1257.14 的同一个 $r_0$ 回返与固定 $j_0$。对于偶 $j$，不凭空定义一个坏处 Hecke 对应；该行由同一 $N\le12p,(N,6p)=1$ 的全行矩阵表示，再用上述唯一性得到 $a[j]$。这是原全空间的有限读法，不是只在未饱和 $M$ 上选择一个 lift。

R1268 的实际分次给 $\mathbb A^{\rm odd}=q\overline{\mathcal R}$。写
$$
a[j]=a[j]_{\rm ev}+q\,b[j],
$$
并把 $a[j]_{\rm ev}$ 映到 $\overline{\mathcal R}$。
对 R1307 的同一 $\vartheta$-对偶张量 $\mathbb U,\mathbb V$，
自伴性、$X\perp Y$ 及 $\vartheta(rs)=\mathscr B(qre,qse)$ 准确给
$$
a_j(\mathbb U)=\epsilon_\infty b[j],\qquad
a_j(\mathbb V)=\epsilon_\infty a[j]_{\rm ev}.
\tag{CF.12}
$$
例如第一式的奇项为
$\epsilon_\infty\sum_i\vartheta(b[j]r_i)r_i^\vee
=\epsilon_\infty b[j]$，没有维数因子。偶项因 $X\perp Y$ 为零。第二式同理；$j=1$ 时复得 $\ell(\mathbb V)=\epsilon_\infty$。

取原 $\mathbb T=\eta\mathbb V-\xi\mathbb U$，其中
$\eta=[y],\xi=[x_0]\in I/pI$。将 (CF.12) 代入 (CF.10)，得到真正的
$$
\boxed{\ 
\partial_\lambda^3L_\lambda(\mathbb T)=
C_\infty\epsilon_\infty
\sum_{\substack{1\le j\le3p-1\\(j,3p)=1}}
 j^3 k_{3p-j}(\lambda)
 \bigl(\eta\,a[j]_{\rm ev}-\xi\,b[j]\bigr)
\quad\text{于 }(I/pI)[\lambda^3].
\ }
\tag{CF.13}
$$
所有乘法用 $\overline{\mathcal R}$ 在 $I/pI$ 上的原模作用。全空间行的两整提升相差 $p\Lambda^*$，经 R1268 的整正则识别相差 $p\mathbb A_W$；乘到原 $I$ 后相差 $pI$。故此式不要求 $I/pI$ 注入 $\mathcal R/p\mathcal R$，也不删除 inactive 因子或非约化余域块。

(CF.9)–(CF.13) 确实消除了这个指定无穷远读数中的全部高 $p$ 次尾，把整条余行写成原 Fourier/Hecke 的有限系数。它们没有把 canonical 三阶 Bol 改成未扭原算子。也不能从固定 $\lambda_0$ 的 $L_{\lambda_0}(\mathbb T)=0$ 推出其 $\lambda$ 导数为零；共同根和最后 CM 行的非包含仍待同一实际模中的额外关系。

## 5. 同一 toral 导子与 canonical 三阶 primitive

在原 Igusa 函数域内定义
$$
\partial=\frac r u\partial_b,\qquad
\beta_{\rm bd}=\frac{u\,db}{r}.
$$
原已付 $\beta_{\rm bd}$ 的 Cartier 不变性给 $\partial^p=\partial$；这里的 $\partial$ 是函数域导子，绝非原 Lie 算子 $\mathsf Q$。由
$$
\frac{u'}u=\frac{b^2}{r}-2\frac{A'}A,\qquad
\frac{r'}r-\frac{u'}u=-\frac{4b^2}{r}+2\frac{A'}A,\qquad
\mathscr DA=0,
$$
对每个原 $T$ 直接求导得到
$$
\boxed{\quad
\partial^2(T/A)=\frac{r\,\mathscr DT}{u^2A}=P_{3,T}.
\quad}
\tag{CF.14}
$$
特别此处右边就是 R1397.24 的同一个有界 primitive：不是另选同微分的函数，也没有附加 $p$ 次函数。它在 SS 的极阶至多 $m+2<p$，在 CM 至少 $n$ 阶零，在每个无穷点至少一阶零，正是 R1397 §7 的完整规范。

再求一次导数，采用 R1397 的原 $\mathcal H_T$，有
$$
\partial^3(T/A)
=-\frac{r\mathcal H_T}{u^3A^2}.
\tag{CF.15}
$$
在原可分 cover 上 $\upsilon=u/z$，
$\upsilon^p=A_1^2f_1^2\upsilon$。
由 $\partial_0b=-z^2$，准确有
$$
N=f_1^2\partial_0
=-\frac{\upsilon^p}{A_1^2}\partial,\qquad
N^3(T/A)
=-A_1^{-6}\left(\frac{u^3}{r}\right)^p
 \partial^3(T/A).
\tag{CF.16}
$$
因子 $\upsilon^p$ 是真实函数的 $p$ 次幂，故求导时确为常量；不能把这个事实改成在 Hecke 对应中为标量。(CF.16) 逐项恢复 (CF.6) 的 $S_T$ 和 R1397.25 的实际 primitive：
$$
S_T\beta_{\rm bd}
=-A_1^{-6}\left(\frac{u^3}{r}\right)^p dP_{3,T}
=d\!\left(-\frac{ur^2A^5\mathscr DT}{A_1^6}\right).
\tag{CF.17}
$$
最后一次等号用 $u^{p-1}=r^{2n+2}A^2$；全部有限点正则、无穷极阶至多 $3p-1$。所以本节把同一 toral、Bol、无穷远三个来源准确接合，并没有把 $\partial^2$ 认成 (CF.5) 的 $\mathsf Q^2$，也没有删去 canonical 第三输出的 $\chi_p$。

## 6. 原来源

R913 §3 的 canonical $\mathfrak a(q)=1$、KS 与 Cartier；R1257 §§2–7 的同一 cusp、new 支撑、完整 Hecke 归一及有限全行检测；R1268 的实际整正则模型与奇偶部分；R1307 §§2、5 的参数不分歧、原 $a_1$ 和 $\vartheta$ 张量；R1394.21 的原全局留数；R1397 §§1–6 的 good frame、真实 Bol 与 216 比例。所有等式保持同一原 $q_6$，没有数学程序执行或旧窗口重跑。

root 已对照 R1257.14、R1268 §§4–5、R1307 §§2、5 逐式核 (CF.11)–(CF.13)，包括原整正则识别、$\epsilon_\infty$ 及对偶和的一而非维数。O2 已独核 (CF.3)、(CF.7)–(CF.10) 的全部常数、留数号、分歧指数及高尾界，并独核 (CF.12)–(CF.17) 的同一整模和 toral 尺度；其余显示论证如上。本札是工作来源记录，不是 O4 完成宣告。
