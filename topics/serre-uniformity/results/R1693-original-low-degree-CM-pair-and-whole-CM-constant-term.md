# R1693　原 CM 两列的低次全局分子与真正 whole 总 CM 测试

2026-12-01。Astra-serre-24b8836b-20261126，global_route。全文纸证；没有运行数学程序。

本篇将 R1687 的实际 CM theta 列和 R1689 的实际射线 Kummer 前驱列，放到同一个 literal Hasse 分母下。两列的全局分子次数分别至多 $m$、$m-1$。随后在原 R1651 的完整测试上直接使用留数定理：全部 SS 的 $a_{-1}W+a_{-2}W'$、无穷远和三 CM 的合计，恰为这两个多项式的同一个短 CM 常数项。它不是另选一个有相同局部首项的有理函数，也不把某个非晶体类对一条有限局部直线的非零配对，推广到这个尚待识别的指定测试。

## 1. 同一个整模型及两个实际角色

取
$$
p=6k-1\equiv11\pmod {12},\qquad m=3k-1,\qquad n=k-1,\qquad
O=W/p^2W,\qquad \mathsf K=2p^2+2.
\tag{1693.1}
$$
沿 R1678 的原 good Fermat 图，记
$$
B=b^3,\qquad X=1-B=s^3,\qquad
\mathcal A=b\widehat P(B),\qquad
\overline{\widehat P}=P,\qquad \deg\widehat P=n.
\tag{1693.2}
$$
$\mathcal A$ 是原字面 $H_b/X^k$。$\widehat P$ 的首系数只要求是整单位、约化首一，不重新令其整首系数等于一。

这里的精确因子不是仅模 $p$ 的写法。原短式 cubic 的 literal Hasse 是
$$
H_b=[Z^{p-1}]
 \bigl(Z^3+3bXZ+X(1-2B)\bigr)^m .
$$
在一个非零项中，若选择 cubic、linear、constant 项的次数为 $i,j,l$，则
$3i+j=p-1,\ i+j+l=m$。于是 $j\equiv1\bmod3$、$j+l=m-i\ge k$，而除去 $bX^k$ 后每项的 $B$ 次数至多 $k-1$。这给 (1693.2) 的整因子；其最高次数及约化由原 $P$ 锁定。$P(0)$、$P(1)$ 为单位，$P$ 的根简单，均来自原模型的已付 Hasse/SS 描述。

对原 $P_{\rm pure}/p^2P_{\rm pure}$ 中任意实际输入 $\Omega$，保留同一个 ordinary trace $\nu=\nu_{\rm ord}(\Omega)$，并按原整 deck 投影拆为
$$
\nu=\nu_++\nu_-,\qquad
\nu_+(\zeta_3b)=\zeta_3\nu_+(b),\qquad
\nu_-(\zeta_3b)=\nu_-(b).
\tag{1693.3}
$$
这就是 R1651.7–11 的实际两块。投影使用原三个 Teich 运输，$3$ 可逆；不改变 ordinary 靶、Weil 分支或原 $\nu$ 的首 $p$ 位。原 $\mathcal M$ 未被宣称分别受这两个投影保持。

R1555.19–25、R1651.10 给 $\nu_\pm$ 是同一 $\mathbf P^1_b$ 上的模 $p^2$ 有理函数。其约化为原多项式首中心；可能的极都带一个 $p$，在 $\Sigma=\{bP(b^3)=0\}$ 至多二阶，在三点 $X=0$ 至多一阶，在无穷远的总增长至多 $m-1$。所列 SS 简单系数仍包含实际 $H(\mathcal B_s(0))/p$，没有移动原输入的物理升点。

## 2. 全域低次分子及次数界

定义
$$
\begin{split}
C_+(\Omega;B)
 &=12d_{\rm T}^{\mathsf K}\,BX\widehat P(B)^2\,
              \frac{\nu_+(b)}b,\\
C_-(\Omega;B)
 &=12d_{\rm T}^{\mathsf K}\,X\widehat P(B)^2\,
              \nu_-(b).
\end{split}
\tag{1693.4}
$$
$d_{\rm T}$ 是 R1678 的原物理 Tate 单位，不在本篇重标。两式准确属于
$$
\boxed{\quad
C_+(\Omega)\in O[B]_{\le m},\qquad
C_-(\Omega)\in O[B]_{\le m-1}.
\quad}
\tag{1693.5}
$$

逐处证明如下。$b\ne0$ 的 SS 处，$B$ 是未分歧局参，$\widehat P^2$ 清除全部可能的二阶极。三 CM 处亦为 $B$ 的未分歧局参，$X$ 清除其一阶极。在 $b=0$，正角色的 Laurent 指数为 $1\bmod3$，故在至多二阶的范围只有 $b^{-2}$ 可能出现；$\nu_+/b$ 因而在 $B=0$ 至多一阶极，由 $B$ 清掉。负角色的 Laurent 指数为 $0\bmod3$；至多二阶范围没有负指数，故 $\nu_-$ 在 $b=0$ 本已正则，不需要再乘一个 $B$。

这些断言在 $O$ 内而不仅在约化成立。可以先扣原多项式首中心，再对剩下的 $p$ 倍有理函数使用以上界。改变横截面提升不影响它，因为 $p/(z+p a)^j=p/z^j\bmod p^2$。乘上述分母后，约化和除去一个 $p$ 后的两层都在整条仿射 $B$ 线上正则，遂属于 $O[B]$。这不改 SS 系数本身所含的 actual $H_0$。

最后在无穷远，$\nu_+/b$ 与 $\nu_-$ 作为 $B$ 的有理函数均增长至多 $n$。所以两分子的次数分别至多
$$
n+(2+2n)=3n+2=m,\qquad
n+(1+2n)=3n+1=m-1 .
$$
它们是实际 $\nu$ 的唯一分子；不声称 (1693.5) 中每一对多项式均来自 $P_{\rm pure}$，更不声称来自 $\mathcal M$。

反向的字面公式为
$$
\boxed{\quad
\nu_+=\frac{bC_+}{12d_{\rm T}^{\mathsf K}BX\widehat P^2},
\qquad
\nu_-=\frac{C_-}{12d_{\rm T}^{\mathsf K}X\widehat P^2}.
\quad}
\tag{1693.6}
$$

## 3. 两个真实全局高权源的同一多项式表示

保持 R1678 的 $e=\eta^2$、原物理 $q_6$ 与 $d_{\rm T}$。该文的字面等式是
$$
H_1=(d_{\rm T}e)^{p-1}s\mathcal A,\qquad
\Theta_{\rm phys}(\Omega)
 =12(d_{\rm T}e)^{2p+2}X\mathcal A\,\nu .
$$
所以
$$
H_1^{2p}\Theta_{\rm phys}(\Omega)
 =12(d_{\rm T}e)^{\mathsf K}X\,s^{2p}\mathcal A^{2p+1}\nu .
$$
利用 $s^{2p}=sX^{4k-1}$、$b^{2p-1}=B^{4k-1}$、
$b^{2p+1}=b^2B^{4k-1}$，代入 (1693.6) 得
$$
\boxed{\quad
H_1^{2p}\Theta_{\rm phys}(\Omega)
 =e^{\mathsf K}s\,(BX)^{4k-1}\widehat P^{\,2p-1}
       \bigl(C_+(\Omega;B)+b^2C_-(\Omega;B)\bigr)
       \pmod {p^2}.
\quad}
\tag{1693.7}
$$
这里只用了实际物理 Hasse 乘法。两边在 ordinary 开集的恒等，经 R1687 的全 SS 清极与全部 fine cusp 整性延伸到同一整 fine 图。没有先将 $e^{\mathsf K}$ 任意除掉来猜测特征零函数域的 graph；也没有丢 $12d_{\rm T}^{\mathsf K}$。

现取原 $g,w$，保留
$$
q w=g-\eta e,\qquad
u_g=a_1\Theta_{\rm phys}(\mathscr I g)\in W^\times .
$$
R1687 付
$H_1^{2p}\Theta_{\rm phys}(\mathscr I g)=u_gF_{\mathsf K}$。
当 $v_p(\eta)\ge2$ 时，R1689 付
$H_1^{2p}\Theta_{\rm phys}(\mathscr I w)=u_gc_*F^{\rm ray}$，
其中 $c_*\in O^\times$ 是同一完整射线 Kummer 类的共同单位。
定义归一实际输入
$$
\Omega^{(+)}=u_g^{-1}\mathscr I g,\qquad
\Omega^{(-)}=(u_gc_*)^{-1}\mathscr I w,
$$
并记 $C_{\mathsf K}=C_+(\Omega^{(+)})$、
$C_{\rm ray}=C_-(\Omega^{(-)})$。原 $g$ 在正块、$w$ 在负块，故另一个分子各为零。于是
$$
\boxed{\begin{split}
F_{\mathsf K}
 &=e^{\mathsf K}s(BX)^{4k-1}\widehat P^{\,2p-1}C_{\mathsf K}(B),\\
F^{\rm ray}
 &=e^{\mathsf K}s b^2(BX)^{4k-1}\widehat P^{\,2p-1}C_{\rm ray}(B).
\end{split}}
\tag{1693.8}
$$
这里 $F_{\mathsf K}$ 的全部系数由 R1687 的同一个 ideal theta 和三个真实二商矩阵给出；$F^{\rm ray}$ 的全部系数由 R1689 的同一个完整射线单位、惰 Frobenius 交换子和完整 H₆ 恢复给出。不是两个未经证明同源的高权形式。

在相应函数域的允许开集，还可写
$$
\frac{F^{\rm ray}}{F_{\mathsf K}}
   =b^2\,\frac{C_{\rm ray}}{C_{\mathsf K}}\pmod {p^2}.
\tag{1693.9}
$$
此式保分母的零，不推任一局部比值为单位。改变 Kummer 基或平滑时的共同单位，必须同时改变 $\Omega^{(-)}$、$C_{\rm ray}$、所有 Abel 与 high 行；不能只缩一组 Fourier 系数。

## 4. 原三 CM 留数的准确常数项

固定 R1651 的原共同首根与同一个整提升。取该文 (5) 的完整有限核
$\widehat\Psi_\star(X)$，保 $p+3/2$、实际 $\widehat y_\star$、
$A_\diamond$ 及 $i=k$ 的常数项。其最低次数为 $1-k$，所需水平解只到
$X^{k-1}$，相关分母均为 $p$ 单位。令
$$
b_0(X)=(1-X)^{1/3},\qquad b_0(0)=1,
$$
$$
\widehat K_+=\operatorname{pp}_{\le0}(b_0^{-1}\widehat\Psi_\star),\quad
\widehat K_-=\operatorname{pp}_{\le0}(b_0^{-2}\widehat\Psi_\star),\quad
W_+=b\widehat K_+,\quad W_-=b^2\widehat K_- .
\tag{1693.10}
$$
对任意实际输入定义一个整 $O$-线性读取
$$
\mathcal J_{\widehat y}(\Omega)
 =\frac1{12d_{\rm T}^{\mathsf K}}
  \operatorname{CT}_{X}\!
  \left[
   \widehat\Psi_\star(X)
   \frac{
       b_0(X)^{-2}C_+(\Omega;1-X)
          +C_-(\Omega;1-X)}
        {\mathcal A(b_0(X))^2}
  \right]\in O .
\tag{1693.11}
$$
分母在 $X=0$ 是整单位，故这真只读两个分子到 $X^{k-1}$ 的 jet。
这是完整模 $p^2$ 的 jet，不把 $\mathcal A$ 或核的首 $p$ 位改为约化。

准确的全三 CM 等式是
$$
\boxed{\quad
\mathcal J_{\widehat y}(\Omega)
 =-\sum_{c^3=1}\operatorname{Res}_{b=c}
       (\nu_+W_++\nu_-W_-)\,db
       \pmod {p^2}.
\quad}
\tag{1693.12}
$$

为核清号及三次因子，正项乘上 $W_+$ 后先写成
$C_+\widehat K_+b^2db/(12d_{\rm T}^{\mathsf K}BX\widehat P^2)$，
负项写成
$C_-\widehat K_-b^2db/(12d_{\rm T}^{\mathsf K}X\widehat P^2)$。
$B=b^3$ 在每个 $c$ 未分歧，$dB=3b^2db$；三个实际 CM 点的运输留数相同，求和恰抵一次 $1/3$。随后 $X=1-B$ 给 $dB=-dX$，与 (1693.12) 外面的负号相消。因此结果是
$$
\frac1{12d_{\rm T}^{\mathsf K}}
 \operatorname{Res}_{X=0}
 \frac{C_+\widehat K_+/B+C_-\widehat K_-}
      {X\widehat P^2}\,dX .
$$
在这里可用 $\widehat K_\pm=b_0^{-\{1,2\}}\widehat\Psi_\star+O(X)$。
源在 CM 至多简单极，故 $O(X)$ 乘 $1/X$ 后正则，不返留数。
最后 $\mathcal A^2=b_0^2\widehat P^2$ 将该式变成 (1693.11)。

这已包含三个原 $b$-CM 点。若改用 good 参数 $X=z^3$，其单支拉回留数也正是这个三点和；不能再作一次三平均。这里同样不额外插入 raw-node 的 normalizer、Weil 或 connected-line packet trace：这些全在 R1651 的实际 $\nu$ 来源内。

## 5. 全 SS、无穷远与原 I 内的除法

R1651.9–11 对同一个 $\Omega$ 定义 $D_\star$ 为全部 SS 的
$a_{-1,s}W(s)+a_{-2,s}W'(s)$，$C_\star$ 为真 $\Theta_{\rm phys}$ 的完整短 cusp 行。
该文的全局留数等式连同 (1693.12) 给
$$
\boxed{\quad
\mathcal J_{\widehat y}(\Omega)
 =C_\star(\Omega)+pD_\star(\Omega)\pmod {p^2}.
\quad}
\tag{1693.13}
$$
因此没有分别删 SS simple、double、literal $H_0$、负块无穷常数或三 CM 简单系数，而是将它们的完整合计识别为同一个实际低次分子的 CT。

现在限制回原
$\mathcal M=\mathscr I\Phi(M^{\rm sat})$，使用原
$(M^{\rm sat})^\vee=I$。在真正共同首根处，R1651.15 的约化是
$$
R_0=-\overline{K_\diamond}\,
       \overline{\mathcal J_{\widehat y}|_{\mathcal M}}=0 .
$$
于是作为这个原格上的整泛函，确有
$$
\mathcal J_{\widehat y}|_{\mathcal M}\in pI/p^2I,\qquad
\boxed{\quad
\overline{\mathcal J_{\widehat y}/p}
  =\overline{C_\star/p}+D_\star
       \quad\text{于 } I/pI .
\quad}
\tag{1693.14}
$$
这里先对完整实际输入、两个 deck 和三 CM 的整个和取值，再除 $p$。
不由它在 ambient $R/pR$ 的像为零来推整除，也不分别宣布两个 deck
或各个 Fourier 系数被 $p$ 整除。原 inactive 分量及
$(I\cap pR)/pI$ 均保留。

若改 whole 提升为 $\Omega+p\Omega'$、$\Omega'\in\mathcal M$，
(1693.14) 的变化是
$\overline{\mathcal J_{\widehat y}(\Omega')}=0$。
对任意 ambient $\Omega'\in P_{\rm pure}$ 此结论不成立。
核提升的改变仍只引入原共同 Hensel 导数行；本篇不另选坐标首位。

完整下一位因而直接写为
$$
\boxed{\quad
N_{\widehat y}(\Omega)
  =-\overline{K_\diamond}\,
        \overline{\mathcal J_{\widehat y}(\Omega)/p}
       +G_\star(\Omega),
\quad}
\tag{1693.15}
$$
其中 $G_\star$ 严格是 R1651.18、R1683 所保留的整个高度二、
两个 GH 周期、critical/top 和上尾组合。它不因 (1693.12) 是一个总留数
恒等式而消失。

## 6. 两个明确全局源进入真正指定楔积

在 R1687.24 的实际深分支
$$
l\ge2,\qquad v_p(\eta)\ge l+2,\qquad v_p(c_h)\ge2,\qquad
\det\begin{pmatrix}B_1&-B_0\\ b_3&-b_2\end{pmatrix}\in W^\times
\tag{1693.16}
$$
中，$\mathscr I g,\mathscr I w$ 各自有 $\mathcal M+p^2P$ 的代表。
故其整体单位归一 $\Omega^{(+)},\Omega^{(-)}$ 也有同样的实际 whole 代表。
在给定共同首根处，可以分别对
$$
\begin{split}
\mathcal J_+
 &=\frac1{12d_{\rm T}^{\mathsf K}}
   \operatorname{CT}_X
   \frac{\widehat\Psi_\star b_0^{-2}C_{\mathsf K}(1-X)}
        {\mathcal A(b_0)^2},\\
\mathcal J_-
 &=\frac1{12d_{\rm T}^{\mathsf K}}
   \operatorname{CT}_X
   \frac{\widehat\Psi_\star C_{\rm ray}(1-X)}
        {\mathcal A(b_0)^2}
\end{split}
\tag{1693.17}
$$
取完整的原位除 $p$。它们的输入已经由同标记 ideal theta / Kummer
全局源规定，不是任意 degree $m,m-1$ 的多项式。

若 $D_+,D_-$ 是这两个同归一实际 Abel 首行在原坐标中的导数，
则指定共同根的一次提升仍要求
$$
hD_+ +N_+=hD_-+N_-=0\qquad\text{对同一个 }h\in\mathbf F_p ,
$$
$$
N_\pm=-\overline{K_\diamond}\,\overline{\mathcal J_\pm/p}+G_{\star,\pm}.
\tag{1693.18}
$$
其楔积准确为
$$
\boxed{\quad
D_+N_- -D_-N_+
 =-\overline{K_\diamond}\,
       \overline{
          \frac{\widehat D_+\mathcal J_-
                   -\widehat D_-\mathcal J_+}{p}}
       +D_+G_{\star,-}-D_-G_{\star,+}.
\quad}
\tag{1693.19}
$$
$\widehat D_\pm$ 取任意与同一个实际导数同余的整提升；
由于这里两 $\mathcal J_\pm$ 已可除 $p$，它们的选择不影响该式。
若两导数皆零，仍须两 $N_\pm$ 各为零，不能仅使用自动为零的楔积。
若所选单位归一未给逐行 $\mathbf F_p$ 数值，仍按 R1685 的同一个
$\mathbf F_p$ 张量作标量扩张，所得共同 $h$ 不能任意扩域。

浅分支不把两端分别宣称为 whole。必须将 R1674 的全部
$e,L\jmath v,L^3\jmath v,g_2,w_2$ 和实际首 $p$ 系数先按原整组合
代入 (1693.11)，然后才使用 (1693.14)。本篇不省这些项。

## 7. 已付范围及下一项真正的比较

本篇付清的是两条实际全局形式的低次数分子、全部有限/无穷界、
原物理归一以及同一个 $I$ 内的总 CM 测试。R1689 的射线单位
因此有一个准确的目标：它须经完整 H₆ Fourier 恢复、(1693.8)
的实际 $C_{\rm ray}$，再进入 (1693.17–19)，不能只取某个
未归一 Frobenius 值或把总 $H^1$ 维一视为该测试非零。

特别，即使固定权四的实际非晶体类与一条 crystalline dual line
配对为单位，仍须证明 (1693.19) 这个含全部 CM、cusp 与 $G_\star$
的指定测试，确是该有限局部向量的非零倍数。这个有源比较尚未由
上述多项式界或留数定理给出；本篇未宣称指定 $w_0$ 的楔积非零。

来源：R1555.19–25、R1651.5–20、R1678.9–24、R1687 全稿、
R1689 的同一两层射线/伪迹构造、R1674/1685 的原饱和格与
$\mathbf F_p$ 结构。O1 独立核对了 (1693.8) 的物理指数、
(1693.11–12) 的两个 $b_0$ 幂、$12d_{\rm T}^{\mathsf K}$、三 CM
唯一三倍及正号。全文未运行数学程序。


## 主会话终核

O1 全文独审冻结稿；root 全文复核并重读 R1651 的整局部源、三 CM 留数、原 $I$ 可除性及全 $G_\star$。literal Hasse 的各项写 $j=1+3h,\ i=2k-1-h,\ l=k-1-2h$，除 $bX^k$ 后确为单位系数乘 $(BX)^h(1-2B)^l$，总次数 $k-1$。在 $b=0$ 两个实际角色逐指数检验，负角色不引入虚假的 $B$ 分母；无穷远界给(5)准确的两个不同次数。root 另核高权物理因子、三支 $dB=3b^2db$ 的唯一三倍、$O(X)$ 对至多简单极无留数、两个 $b_0$ 幂与(19)的符号。两源的整体单位、真实 whole 代表及共同 $\mathbf F_p$ 数字均保留。该结果不包含随后可能构造的更短整奇 Fourier 恢复，也没有声称指定常数项或楔积非零。全文纸证，无数学程序。
