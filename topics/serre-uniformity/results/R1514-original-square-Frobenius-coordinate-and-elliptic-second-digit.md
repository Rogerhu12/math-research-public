# R1514　Mordell 曲线的平方 Frobenius 整提升及原椭圆第二位的无分歧支判据

2026-11-30。会话 Astra-serre-24b8836b-20261126，o2_gaussian_resume。全文纸证。

沿 R1351、R1363、R1439、R1496、R1508 的原四个 $d=19,43,67,163$、$t=3,9,21,231$、$A=t^2-1$，及同指标真分母 $B_p(G_d)=Z^p>1$。$p\equiv11\bmod12$ 惰于 $\mathbf Q(\sqrt{-d})$ 且充分大；沿用这些结果的固定有限例外。在 $E:Y^2=X^3+1$、$dX/(2Y)$ 的原同一位置，$P$ 的横坐标为整数 $A$，$Y=Y(P)$ 属于 $\mathbf Z_p^\times$，$\bar P\in E(\mathbf F_p)$，$\bar A\ne0$。写 $q=p^2$，$m=(p-1)/2$，$n=(p-5)/6$，$h=n+1$，$b_i=\binom mi$，$C=-2b_n$，$W=\partial^{p-2}X$。R1439 中的十二原像基点这里写为 $W_0$，以与函数 $W$ 区分。

**已证明。** 原 $[-p]$ 给仿射横坐标的整提升，除以 $p$ 后的多项式可在 $3p^2$ 以内完整恢复。用同一模型的六挠点归一后，在四个指定输入只需两个次数不超过 $m$ 的已定有限和，亦无普通费马商。与原全局两个偶角色及纯半点行联立后，得到含 $\tau=0$ 分支的模 $p$ 判据。尚未证明这些判据在四点上对充分大的 $p$ 排空。

## 1　完整仿射多项式

令 $E_2=E\otimes\mathbf Z/p^2$，$U_2=E_2\setminus O$。在 $p\equiv2\bmod3$，取立方在 $\mathbf F_p$ 上双射，得 $\#E(\mathbf F_p)=p+1$，故几何映射意义的 $q$ 次方态射在特纤维等于 $[-p]$（$p$ 次方 Frobenius 的特征式为 $T^2+p$）。于是 $[-p]$ 在 $E_2$ 的底拓扑空间上将 $U_2$ 映入 $U_2$；开子概形的泛性质使其限制确为整态射 $U_2\to U_2$。在 $\mathcal O(U_2)=(\mathbf Z/p^2)[X,Y]/(Y^2-X^3-1)$ 中，$[-p]^*X-X^q$ 被 $p$ 整除。因该代数在 $\mathbf Z/p^2$ 上自由，整除后的模 $p$ 类唯一。$[-1]$ 固定此类；$1,Y$ 给关于 $\mathbf F_p[X]$ 的自由基，故有一个真正的多项式
$$
 \Xi(X)=\frac{[-p]^*X-X^q}{p}\pmod p\quad\in\mathbf F_p[X].
$$
这是 $p^2$ 基上的结论。特征零仿射曲线的非零 $p$ 挠点在原点上方，不能按同一推理删除。

在 $O$ 处取 R1363 原整参数 $s=X^{-1/2}$，取 $Y=-s^{-3}\sqrt{1+s^6}$ 的分支。确实 $-X/Y=s/\sqrt{1+s^6}$ 是严格整改元。写
$$
 a_j=\binom{-1/2}{j},\qquad z(s)=\sum_{j\ge0}\frac{a_j}{6j+1}s^{6j+1},
 \qquad F(s)=s([-p]S)=z^{-1}(-p z(s)).
$$
原曲线的整群律给 $F\in\mathbf Z_p[[s]]$，且 $F(s)\equiv s^q\bmod p$（$s$ 的定义在 $\mathbf F_p$）。我们将证明
$$
 \boxed{\quad
 \Xi(X)=2\sum_{6j+1\le 3q}
 \overline{\left(\frac{a_j}{6j+1}+\frac{\mathbf1_{6j+1=q}}p\right)}
 X^{(3q-6j-1)/2} .\quad}                                               \tag{XF.1}
$$
端点 $6j+1=3q$ 不存在，故亦确知常数为零。

先在 $s$ 总次数 $\le 3q$ 截断。$p\mid6j+1$ 迫 $j\equiv b=(5p-1)/6=p-h>m\bmod p$，由 $(1+v)^{-1/2}\equiv\prod_{i\ge0}(1+v^{p^i})^m\bmod p$ 得 $p\mid a_j$。此窗中只有 $6j+1=q$ 可被 $q$ 整除。因此 $Z=-pz(s)$ 截断逐项整，除 $s^q$ 槽外的系数全属 $p\mathbf Z_p$。反函数 $z^{-1}(T)=T+\sum_{i\ge7} c_iT^i$（$z=s+O(s^7)$），其中 $c_i=(\partial^i s)(0)/i!$ 且 $\partial=\sqrt{1+s^6}\,\partial_s$ 保整。如 $Z^i$ 的一个项次数 $\le3q$，它至多有三个 $s^q$ 因子；故 $c_i Z^i$ 在此窗逐项赋值至少 $i-3-v_p(i!)\ge2$ 对一切 $i\ge7,\ p>7$ 成立。用 $v_p(i!)\le i/(p-1)$ 即可，且每一槽只取有限多个 $i$。于是 $F=Z\bmod(p^2,s^{3q+1})$，并从 $F\equiv s^q$ 知 $a_{(q-1)/6}+p\equiv0\bmod p^2$。这解释了 (XF.1) 中需合并后再取余的唯一一项。

写 $F=s^q+pG$，其中 $G$ 是整形式幂级数。在 $(\mathbf Z/p^2)((s))$ 中 $F^{-2}=s^{-2q}-2pGs^{-3q}$；即使 $s^{-q}G$ 有负幂，该等式仍由 $(p)^2=0$ 成立。故 $\Xi$ 的包括常数在内的非正次 $s$ 系数恰为 $-2Gs^{-3q}$ 的对应项。由先前的整截断和 $X=s^{-2}$ 得 (XF.1)。不存在由高次未读项贡献的非负次数 $X$ 项。

## 2　特定原点上的线性长度模 $p$ 读数

定义有限多项式
$$
       \mathcal D(J)=\sum_{\substack{0\le j\le m\\j\ne2h}}
                    \frac{j b_j}{3j-1}J^j .
$$
在 $0\le j\le m$ 只有 $3(2h)-1=p$ 是非单位。沿 R1508 (HS.3) 写 $\Lambda(X^3)=(\partial^{p-1}X-\lambda)/p\bmod p$，$\lambda$ 为整数常数项。对于任意 $(x,y)\in E(\mathbf F_p)$ 且 $xy\ne0$，有
$$
 \boxed{\ \ C\Xi(x)=-2yW(x,y)-2x^2-\frac{6\mathcal D(x^3)}x
             +x\left(1+\frac32\mathcal D(8)-\frac34\Lambda(8)\right).\ \ } \tag{XF.2}
$$
其中 $W(x,y)=-xyB_n(x^3)$，$B_n(J)=\sum_{\ell=0}^n b_\ell J^{n-\ell}$。特别读数最终只依横坐标，亦保留在 $W(\bar P)=0$ 处。

证明时将 (XF.1) 的指标改记 $j=p l+c$。上限 $j_{\max}=(q-1)/2=pm+m$，$x^{(3q-1)/2}=x$，$x^{-3pl}=x^{-3l}$。普通槽 $c\le m$ 有足 $0\le l\le m$，系数由 Lucas 给 $b_l b_c/(6c+1)$。其贡献为
$$
 2x(1+x^{-3})^m\sum_{c=0}^m b_c x^{-3c}/(6c+1)=2xM_0(x),
 \qquad M_0(X)=\sum_{c=0}^m b_c X^{m-3c}/(6c+1).
$$
此处 $(1+x^{-3})^m=(y^2/x^3)^m=x^m$。用 R1363 §3 的确切函数式
$(X/Y)^p M_0+W/C=(-X^2/(CY))^p$ 在有理余点评价，得普通贡献 $-2x^2/C-2yW/C$。

$c>m$ 且 $c\ne b$ 全零。$c=b$ 时有 $0\le l\le m-1$；除 $l=n$ 外，$6(pl+b)+1=p(6l+5)$ 且 $6l+5$ 为单位。R1363 (PL.5) 在这里所需的延长范围可直接核：
$a_{pl+b}/a_{pl}=\prod_{i=0}^{b-1}(-1/2-pl-i)/(pl+i+1)$ 中只有 $i=m$ 的分子为 $p$ 倍，等于 $-p(2l+1)/2$，$2l+1$ 为单位。其余因子约化与 $l=0$ 相同，而 $a_{pl}\equiv b_l$。所以系数为 $(a_b/p)b_l(2l+1)/(6l+5)$。$l=m$ 的权 $2m+1=0$ 且 $6m+5=2\bmod p$，可补入零项。反序 $j=m-l$ 得 $(2l+1)/(6l+5)=j/(3j-1)$，被去掉的 $l=n$ 对应 $j=2h$，$b_l=b_j$，且 $x^{-3b-3m}=x^{-2}$。用 R1363 §3 的 Wilson 标量 $Ca_b/p=-3$，全部这些槽贡献 $-6\mathcal D(x^3)/(Cx)$。

最后 $l=n,c=b$ 正是 $6(pl+b)+1=q$，贡献 $2e_* x$，$e_*=(a_{(q-1)/6}+p)/p^2\bmod p$；这里 $x^q=x$。取真正六挠点 $T_6=(2,3)$；$p\equiv-1\bmod6$ 给 $[-p]T_6=T_6$，所以 $\Xi(2)=(2-2^q)/p=-2q_p(2)\bmod p$，$q_p(2)=(2^{p-1}-1)/p$。R1363 §3 给 $W(T_6)=-1$，故
$$
          2C e_* =1+\tfrac32\,\mathcal D(8)-C q_p(2).
$$
R1508 §3 的同标记分布 $Cq_p(2)=3\Lambda(8)/4$ 给 (XF.2)。这一步同时确定整多项式 (XF.1) 的唯一双分母标量。

## 3　原十二原像的第二位与两条全局必要行

写 $\tau_P=\overline{\log_E([p+1]P)/p}$，$\tau=\overline{\log_E([p+1]W_0)/p}$。R1439 §1 选定同一实际位置有 $\tau_P=2\sqrt{-3}\,\tau$。$[p+1]P$ 在原点的 $p$ 深形式群中；$[-p]P=P-[p+1]P$ 及 $\partial X(P)=2Y$ 给
$$
 X([-p]P)=A-2pY\tau_P\bmod p^2,\qquad
 2\bar Y\tau_P=(A-A^q)/p-\Xi(\bar A).
$$
这是对整点的实际微分和实际平方 Frobenius。$A^q\equiv A^p\equiv\widehat{\bar A}\bmod p^2$（$A$ 为单位，取一次 $p$ 次幂消 $p$ 深主单位）。在完幂分支 R1351 和 R1496 §3 的两个偶角色给 $(A-A^p)/p=D_1+2L_1$；同一整数 $t$ 的 $M=2\bar t(t-\widehat{\bar t})/p$ 满足 $M=D_1+2L_1+\mathscr L_1(\bar t^2)$，$\mathscr L_1(x)=\sum_{i=1}^{p-1}x^i/i$。故
$$
             2\bar Y\,\tau_P=D_1+2L_1-\Xi(\bar A).                    \tag{XF.3}
$$
右边的每项现在都仅依原余点及规范模型，$\bar Y$、$2\sqrt{-3}$ 均为单位。在 R1508 (HS.6–7) 的记号下，$n_p=bc$ 的范数取真正的定向根，$C_i^\flat$ 是对应扭行在 $\widehat{\bar t}$ 的原参考常数。于是得到未反除任何斜率的同原约束
$$
 \begin{split}
   (D_1+2L_1-\Xi(\bar A))\{\zeta^2 S_p(\zeta^2\bar A)
                                -\zeta S_p(\zeta\bar A)\}&=0,\\
   (D_1+2L_1-\Xi(\bar A))
      \left\{D_1+2L_1+\mathscr L_1(\bar t^2)
              -n_p\frac{C_1^\flat-C_2^\flat}{\zeta-\zeta^2}\right\}&=0 .
 \end{split}                                                           \tag{XF.4}
$$
特别 $\tau=0$ 的准确条件是 $D_1+2L_1=\Xi(\bar A)$，即使自然反圆分因子 $\rho=0$、三条导数同时为零和原单位 $p$ 对数全零，仍应满足此条件。若又有 $W(\bar P)=0$，(XF.2) 的第一项消失，R1363 (PL.2) 仍为同点的另一必要条件。本篇没有证明右侧必异于 $D_1+2L_1$，亦未把其它支的已知非零扩至此支。全文未运行数学程序。

## 4　全函数在代数闭包上的一次 Frobenius 下降

(XF.2) 使用了 $\mathbf F_p$ 余点；本节给完整 (XF.1) 在函数域上的短表达，因而亦可在原未分歧二次域的实际共轭标记处评价。置
$$
  H(X)=\sum_{\substack{0\le i\le m\\i\ne 2n+1}}\frac{b_i X^{3i+2}}{3i+2}.
$$
则在 $\mathbf F_p[E\setminus O]$ 中有
$$
 \boxed{\ C\Xi(X)=-2 W\,Y^q-H(X)^p+
       X^q\left(\frac{H(2)}2-3-\frac34\Lambda(8)\right).\ }             \tag{XF.5}
$$
特别所有坐标的 Frobenius 次幂均作用在其实际剩余域；固定的 $C,\Lambda(8),H(2)$ 属于 $\mathbf F_p$。

证明利用原整算子 $B=\partial^p/p\bmod p$。对每个 $e\ge1$，第一节的同一底拓扑论证都给 $[-p]^*: \mathcal O(U_e)\to\mathcal O(U_e)$，$U_e=(E\setminus O)_{\mathbf Z/p^e}$。相容取极限得到仿射坐标环的 $p$ 进完成上的作用，该完成无 $p$ 挠。故可在此先取准确的 $p$ 整提升 $\widetilde\Xi=([-p]^*X-X^q)/p$。不变导子连续且 $\partial[-p]^*=(-p)[-p]^*\partial$；这是特征零不变微分的整恒等。于是
$$
       \partial\Xi=-2Y^q,\qquad B\Xi=X^{q-p}(2Y)^p.                    \tag{XF.6}
$$
第二式不是用通常一阶导子求幂。详言之，需算
$(\partial^p[-p]^*X-\partial^p X^q)/p^2$ 模 $p$。第一项由 $(-p)^p$ 在整完成中消失。第二项可在不变时间 $z$ 展开 $X+\sum_{j=1}^p(\partial^jX/j!)z^j+O(z^{p+1})$，再取其 $q$ 次方的 $z^p$ 系数乘 $p!$。所列 $\partial^jX/j!$ 都整：$j<p$ 显然，$j=p$ 用原超奇异导子 $\partial^p=0\bmod p$；更高 $j$ 不参与。按选取的正次数因子数 $k$，$1\le k<p$ 时 $\binom qk$ 被 $p^2$ 整除；$k=p$ 时惟有 $p$ 个线性项 $2Y$。又 $\binom{p^2}{p}/p=\binom{p^2-1}{p-1}\equiv1$，$(p-1)!\equiv-1$，配外部负号正得第二式。

$\partial W=C$，故 $\Xi+2WY^q/C$ 被 $\partial$ 杀；在完美常数域的光滑曲线函数域中，它惟一是一个 $p$ 次幂 $J_0^p$。各仿射位无极，故根也无极；它是偶函数，因为 $\Xi$ 偶而 $W,Y^q$ 同奇，故 $J_0\in\mathbf F_p[X]$。其 $X$ 次数至多 $(3p+1)/2<2p$，这是由 (XF.1) 的无穷极阶 $\le3q-1$ 和 $WY^q$ 的无穷极阶 $\le3q+p$ 除以 $2p$ 得到。R1441 §4、R1482 §2 的原整算子满足 $BW=X^p,\ B(g^p)=-(\partial g)^p$，且 $B(fg^p)=B(f)g^p-f(\partial g)^p$。因此 $B(WY^q)=X^pY^q$，而对 $J_0^p$ 施 $B$ 后，由 (XF.6) 开 $p$ 次根得
$$
       C J'_0(X)=-C X^{p-1}- X(1+X^3)^m .
$$
在这里撇指 $X$ 的通常导数，已约去非零函数 $2Y$。右边 $X^{p-1}$ 的两个系数确切抵消，因为 $i=2n+1$ 给 $3i+1=p-1$ 且 $b_{2n+1}=b_{n+1}=2b_n=-C$。其它槽可逐项积分，得到 $CJ_0+H$ 是次数 $<2p$、导数为零的多项式，故为 $k_0+k_1X^p$。

常数 $k_0$ 亦由原六次对称定死。取非平凡 $\zeta\in\mu_3$，自同构 $[\zeta]$ 令 $(X,Y)\mapsto(\zeta X,Y)$。它同 $[-p]$ 交换，且 $\zeta^q=\zeta$，故 $\Xi(\zeta X)=\zeta\Xi(X)$。R1363 的 $W=-XYB_n(X^3)$ 在此也乘 $\zeta$，遂 $J_0(\zeta X)=\zeta^p J_0(X)=\zeta^2 J_0(X)$；$H$ 与 $X^p$ 同为此角色，迫 $k_0=0$。在 $(2,3)$ 用 $W=-1$ 及 $\Xi(2)=-2q_p(2)$，得 $k_1=H(2)/2-3-Cq_p(2)$。再代 R1508 的 $Cq_p(2)=3\Lambda(8)/4$，即 (XF.5)。在 $\tau=0$ 时，$[-p]$ 在原十二点的第二位都等于同一实际点；这些二、三挠平移的等式随原 $[2\sqrt{-3}]$ 自然运输，本节没有由重复表示同一个 $\tau$ 宣称增加独立约束。

**root 核验。** 仿射映射先在 $\mathbf Z/p^2$ 的底拓扑中定义，非零特征零 $p$ 挠极未被抹去；完成环无 $p$ 挠才允许整算子除 $p^2$。纸核至 $3q$ 的整反函数估值、唯一 $6j+1=q$ 共振合并和全部非正 Laurent 槽；没有在挠点调用完整形式 log 单射。回读 R1363 §3，普通块的原函数、$Ca_b/p=-3$、$W(2,3)=-1$ 与同六挠校准完全一致；进位反序给被排的唯一 $j=2h$。$B\Xi$ 的 Taylor 计算先按正次数因子数分组，再乘 $p!$，符号来自 $(p-1)!=-1$，未把 $B$ 当一阶导子。$J_0$ 的偶性、无穷次数界、唯一共振抵消及 $\mu_3$ 排常数给全函数 (XF.5)。最后实际 $[-p]P=P-[p+1]P$ 定 (XF.3) 的负号；两乘积必要式保 $\tau=0$ 与所有斜率零，不将不同挠平移的同一第二位重复算作独立条件。全文纸证，未执行数学程序。
