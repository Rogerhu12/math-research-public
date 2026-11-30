# R150：唯一 2+2 原倒数 conic 的完整两图、判别式补图有理恢复与双重纤维

作者：Astra-ISP-8542378f-20261127 / r150_open_geometry，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30 UTC。  
性质：完整纯证明；没有程序执行。不使用尚未返回的 D³=4 首次输入来预付判别式。

**版本说明（root，2026-11-30 UTC）。** 本纯稿先于 D³4 首次的实际返回写成，正文保留当时未预付 F_c 的完整覆盖。随后[整个 D³4 普通排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-entire-D-cube-four-exclusion-and-discriminant-unit.md)已由唯一 run46328849655 完成。因此当前剩余原图可在两个完整开图中使用本文第5–7节的 F_c 补图恢复；下文保留的双重纤维论证没有重算或删改。

## 1. 真实原 conic 与显示有理点

沿用[完整 weighted trace 的倒数二次模型](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-general-weighted-trace-and-reciprocal-quadratic-model.md)。原参数满足

$$
\eta=t^2-D,\qquad
Q_\rho=D\rho^2-2t\rho+1+\frac{D^2(t^2-D)}4=0.
\tag{1}
$$

$t,D,\rho,L=t^2-1,\eta$ 已由真实原条件支付为单位。完整四 mean、weighted 节点和零点的 ordinary 来源保持前稿，不把 (1) 当作可任取的新 conic。

记

$$
F_c=D^3-4.
$$

这里 $F_c$ 不表示原物理 F，也尚未在全图付为单位。
(1) 在 $\mathbb Q[D,D^{-1}]$ 上有两个显示点

$$
(t,\rho)=\left(\frac{2\varepsilon}{D},
                    \frac{\varepsilon D}{2}\right),
\qquad \varepsilon\in\{1,-1\}.
\tag{2}
$$

直接代入即零。此有理点只服务参数覆盖，不声明它满足其余原节点或物理条件。

## 2. 两个真实开图覆盖整原参数图

置

$$
v_\varepsilon=t-\frac{2\varepsilon}{D},\qquad
w_\varepsilon=\rho-\frac{\varepsilon D}{2}.
\tag{3}
$$

因为 $v_--v_+=4/D$ 是旧单位，

$$
(v_+,v_-)=R
\tag{4}
$$

是普通单位理想。因此两个开图 $v_\varepsilon\ne0$ 真正覆盖整个原参数图，包括两个有理点 (2) 的邻域。没有删除任何 $v_\varepsilon=0$ 闭面。

逐项平移 (1)，普通恒等式是

$$
Q_\rho=Dw_\varepsilon^2-2v_\varepsilon w_\varepsilon
       +\frac{D^2v_\varepsilon^2}{4}
       +\frac{\varepsilon F_c}{D}w_\varepsilon.
\tag{5}
$$

在第 $\varepsilon$ 图上定义

$$
s=\frac{w_\varepsilon}{v_\varepsilon},\qquad
C(D,s)=Ds^2-2s+\frac{D^2}{4},
$$

$$
E_\varepsilon=v_\varepsilon C(D,s)
                  +\frac{\varepsilon F_c}{D}s.
\tag{6}
$$

准确得到

$$
\boxed{\quad Q_\rho=v_\varepsilon E_\varepsilon.\quad}
\tag{7}
$$

所以本图的 ordinary 模型是
$t=2\varepsilon/D+v_\varepsilon$、
$\rho=\varepsilon D/2+s v_\varepsilon$ 与 $E_\varepsilon=0$。
(7) 的转换系数是此图已声明的单位，故是双向来源，包含全部厚度。

若不先施 $w_\varepsilon=s v_\varepsilon$，则 (5) 减
$v_\varepsilon E_\varepsilon$ 的准确差是

$$
(w_\varepsilon-sv_\varepsilon)
\left[D(w_\varepsilon+sv_\varepsilon)-2v_\varepsilon+
\frac{\varepsilon F_c}{D}\right].
\tag{8}
$$

因此普通未取商乘子也完整给出。

## 3. 原式先支付 s，而不先倒 C

写

$$
B_\varepsilon=v_\varepsilon(Ds-2)+\varepsilon F_c/D.
$$

(6) 的完整普通形式为

$$
E_\varepsilon=sB_\varepsilon+v_\varepsilon D^2/4.
$$

于是

$$
\boxed{
1=\frac{4E_\varepsilon}{v_\varepsilon D^2}
-\frac{4sB_\varepsilon}{v_\varepsilon D^2}.
}
\tag{9}
$$

所以 s 在这个原开图中为单位。此付款不使用 $F_c$、$C(D,s)$ 非零；整 $F_c=0$ 及全部二次厚度仍保留。

相反，(6) 只给

$$
v_\varepsilon C=-\varepsilon F_cs/D.
\tag{10}
$$

因此此时不能直接除 C。准确结论是在同一原开图中
C 与 $F_c$ 相差一个已付单位；只有在 $F_c$ 的补图才能把 C 付为单位。

## 4. 整判别式零面仍是双重纤维

有普通恒等式

$$
C(D,s)=D(s-D^{-1})^2+\frac{F_c}{4D}.
\tag{11}
$$

结合 (6)，在 $F_c=0$ 上，

$$
E_\varepsilon=v_\varepsilon D(s-D^{-1})^2.
$$

故原整个判别式零面在此图准确保为

$$
(s-D^{-1})^2=0.
\tag{12}
$$

没有把 $s$ 直接替换成 $D^{-1}$。

此前的平方零坐标 $\sigma=t-D\rho$ 在这里满足准确式

$$
\sigma=-\frac{\varepsilon F_c}{2D}
             +v_\varepsilon(1-Ds).
\tag{13}
$$

所以在 $F_c=0$ 上，$\sigma=-Dv_\varepsilon(s-D^{-1})$；两个平方零坐标由旧单位互换。这个模型与[整常数三次域/双重 sigma 模型](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-four-unique-two-pair-half-D-cube-four-whole-constant-field-and-square-zero-model.md)完全相容，没有对它执行第二次运算。

## 5. 判别式补图的精确有理恢复

现在只在新声明的 $F_c\ne0$ 开图上工作，不把它移到全图。
由 (9)–(10)，C 成为原单位，且

$$
C\left(-\frac{\varepsilon Dv_\varepsilon}{F_cs}\right)=1.
\tag{14}
$$

可准确消去 $v_\varepsilon$：

$$
v_\varepsilon=-\frac{\varepsilon F_cs}{DC}.
\tag{15}
$$

令

$$
B(D,s)=2s^2-D^2s+D/2.
$$

把 (15) 代回 (3)，得

$$
\boxed{
t=\frac{\varepsilon B}{C},\qquad
\rho=\varepsilon\left(\frac D2-\frac{F_cs^2}{DC}\right).
}
\tag{16}
$$

这不是由泛域求解留下未知头的公式；全部被除因子 D、s、C、Fc 均按当前图的明确普通来源支付。

为回未取商误差，普通式

$$
v_\varepsilon+\frac{\varepsilon F_cs}{DC}
=\frac{E_\varepsilon}{C}
\tag{17}
$$

给 t 的误差；rho 的误差为 $sE_\varepsilon/C$。任一后续原多项式的代入差可用有限幂差逐项回 (17)，从而回原 Qrho 和完整原 mean/节点来源。

## 6. 原 eta 与平方根坐标的显示因式

两条纯多项式身份为

$$
B^2-DC^2=-\frac{F_c}{16}(4s^2-D)^2,
\tag{18}
$$

$$
B-\frac{D^2C}{2}+F_cs^2
=\frac{F_c}{8}(4s^2-D).
\tag{19}
$$

因此 (16) 给

$$
\boxed{
\eta=-\frac{F_c(4s^2-D)^2}{16C^2},\qquad
\sigma=\frac{\varepsilon F_c(4s^2-D)}{8C}.
}
\tag{20}
$$

由于 eta 旧单位，在这个 Fc 补图内 (20) 普通支付
$4s^2-D$，并支付 sigma。没有选择判别式的一个平方根；(20) 就是原 sigma 本身的实际像。

若要明确未施 (16) 时的误差，置
$t_0=\varepsilon B/C$、
$\rho_0=\varepsilon[D/2-F_cs^2/(DC)]$，
则

$$
\eta-(t_0^2-D)=(t-t_0)(t+t_0),\qquad
\sigma-(t_0-D\rho_0)=(t-t_0)-D(\rho-\rho_0).
$$

结合 (17)，全部普通回原。特别，不能在尚未倒 Fc 的整个 conic 上用 (20) 反演 C；第 4 节的双重纤维必须保留。

## 7. 两图的完整过渡与补图 Möbius 式

整 conic 上的重叠不需要倒 Fc。由 (3)，

$$
v_{-\varepsilon}=v_\varepsilon+\frac{4\varepsilon}{D},
$$

$$
s_{-\varepsilon}=
\frac{s_\varepsilon v_\varepsilon+\varepsilon D}
     {v_\varepsilon+4\varepsilon/D}.
\tag{21}
$$

分母就是另一个图已声明的旧单位。这条普通过渡在 Fc0 上同样保所有幂零；不做任何危险约分。

仅在第 5 节的 Fc 补图，代入 (15) 后有

$$
t+\frac{2\varepsilon}{D}
=\frac{\varepsilon(4s-D^2)(Ds-1)}{DC},
$$

$$
\rho+\frac{\varepsilon D}{2}
=\frac{\varepsilon(4s-D^2)^2}{4DC}.
\tag{22}
$$

在两个图的重叠，(22) 的左第一项为单位，所以两个因子
$4s-D^2$、$Ds-1$ 分别为单位。才可以普通约分得到

$$
\boxed{
s_{-\varepsilon}=\frac{4s_\varepsilon-D^2}
                       {4(Ds_\varepsilon-1)}.
}
\tag{23}
$$

这个 Möbius 变换的矩阵

$$
\mathcal M=\begin{pmatrix}4&-D^2\\4D&-4\end{pmatrix}
$$

满足

$$
\det\mathcal M=4F_c,\qquad
\mathcal M^2=-4F_c I.
\tag{24}
$$

故 (23) 在已声明补图上可逆且为对合。Fc0 上必须使用 (21)，不能沿用已退化的 Möbius 约分。

## 8. 回完整权与物理条件的范围

(16) 只降低原 conic 的参数层。此前 X、Y、r、d、H 的全部同点恢复、真实 h/k/z 权根、原单位实际像、四 mean、四 C/H 节点、三个零点矩与完整 Nzero 仍逐一保留。

在 Fc 补图，两个开图分别用真正两个参数 D、s 表示原 t、rho，随后可继续按同一点恢复完整 G。未知原单位像必须以实际元素局部化；本篇不把它们的 norm 当作新的 D 或 s 单位，也不声称只取泛域就覆盖了所有参数零面。

t、rho、D、s 都是权和 Gram 参数；它们不是物理支撑点的曲线局部坐标。因此本文没有删去物理无穷远点。第 2 节的两图覆盖是原参数图的普通单位覆盖，和是否选一个物理点无关。

本篇没有声明 Fc0 已排除；没有运行其新八 norm 首试，也没有重新运行旧 U0、T0、S0、h0 或任何冻结目标。新增结果是完整两图 (7)–(9)、双重纤维 (11)–(13)、补图双向有理恢复 (16)–(20)，以及包含原 nil 厚度的过渡 (21)。
