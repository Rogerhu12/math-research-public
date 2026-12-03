# 从一条镜轴子午线和两个周期场套住真实出口的原材料六项

设 $g=dt^2+p(t)^2du^2$，$p>0$，$p''>0$ 于肩内部，$q=\sqrt{p''/p}$，$v=p'$。设腰线具有两个垂直镜面及半转，取长轴正向端为 $u=x=0$，起始 $e=(0,1,0)$，$T=(0,0,1)$，内法 $N=T\times e$。这里 $e=X_u/p,T=X_t$。本结果适用于精确 Gauss–Codazzi 解；可从同一度量上的近似质量场给出整个真实末圈的位置、方位、二型及原材料六项误差。计算只需一条标量子午线和一个纬圈。整个肩的真实等距解可从[同初四次肩定理](R938-an-exact-full-J12-waist-shoulder-with-a-quantified-three-tenths-normal-strip.md)取得。下列估计不要求有限参考本身能从全局平坦联络积分。

## 同一转角下的真实量

记 $r=C+Z,s=C-Z$, $Z=Y/(p^2q)$，$J=\langle C\rangle_x$，$u_x=C/J$，$u(t,0)=0$。横线表示另一组给定的有限场和它自己的 $\bar J,\bar u$。正则径向起点处取连续极限。设已用[质量角比较](R938-a-turning-angle-mass-coordinate-for-comparing-the-whole-true-Cauchy-development-to-the-certified-position.md)严格得到整物料圆的
$$
 U\ge\langle|r-\bar r|+|s-\bar s|\rangle,\qquad
 V\ge\max(\|r-\bar r\|_\infty,\|s-\bar s\|_\infty),\qquad
 d\ge|\log(J/\bar J)|.
$$
$G$ 表示 $\bar r_x,\bar s_x$ 两者的绝对上界，$M$ 表示 $|\bar r|,|\bar s|$ 的共同上界。所有量都可取对应完整时间盒上界。由此 $|C-\bar C|,|Z-\bar Z|\le V$。设本圈真实及参考 $r,s$ 均为正；对于四次 J12 入口，已有 $r,s\ge.36$，故只需检验 $V<.36$。设 $c>0$ 为 $C,\bar C$ 的共同下界。

对原材料标签的同位比较可更精细地只使用平均误差。设 $j$ 为 $\bar J$ 的正下界，$j_1$ 为其上界。四个镜象象限的 $C,\bar C$ 的平均值分别相同，且 $u-\bar u$ 在各象限端点均为零。对其导数在一个象限上的绝对积分取半，有
$$
 W_u:=\|u-\bar u\|_\infty\le {\pi\over4}\left({e^d U\over2j}+e^d-1\right).
$$
这是因为两种导数之差为 $(C-\bar C)/J+\bar C(1/J-1/\bar J)$，第一项的绝对平均不超过 $e^d U/(2j)$，第二项不超过 $e^d-1$。由于 $\bar u_x\ge c/j_1$，同一原 $u$ 的两个质量角相差至多 $W_x=j_1 W_u/c$。令 $E=V+G W_x$。这就是回到同一原标后的每个对角变量差的上界。直接由
$$
 \ell=1/(pC),\quad m=q(r-s)/(r+s),\quad n=-2p''rs/(r+s)
$$
得出
$$
 e_\ell=E/(pc^2),\qquad e_m=qE/c,\qquad e_n=2p''E .
$$
确实 $m/q$ 的两偏导绝对值之和为 $2/(r+s)$，$2rs/(r+s)$ 的两偏导之和为 $2(r^2+s^2)/(r+s)^2\le2$。这些二型误差均属原 $u$。

## 真实框和位置的独立定标

在镜 $x=0$，$m=0,n=-p''C$；若写 $T=(\sin\theta,0,\cos\theta)$，则 $\theta'=p''C(t,0)$，起值 $\theta=0$。因此只需积分 $\bar\theta'=p''\bar C(t,0)$，再积分 $(\sin\bar\theta,0,\cos\bar\theta)$，由相同真实初锚得到参考锚 $\bar X_0,\bar R_0$。记
$$
 a(t)=\int_0^t p''(s)V(s)\,ds,\qquad b(t)=\int_0^t a(s)\,ds.
$$
该锚的角与位置误差分别不超过 $a,b$。这里方向由 $N=T\times e$ 固定；$θ$ 增大时 $T$ 向长轴外侧倾斜。

设 $R=(e,T,N)$，$[z]_\times w=z\times w$。在固定 $t$ 的纬圈上直接代入材料 Gauss–Weingarten 式，
$$
 R_x=R[\beta]_\times,\qquad X_x=p(C/J)e,\qquad
 \beta={1\over J}(Y/p,-1,-v C).
$$
例如 $e_x=(C/J)(-vT+p\ell N)$，由 $pC\ell=1$ 得上述第二个分量和第三个分量。$R$ 本身为负行列式的正交框，两框的相对旋转属于 $SO(3)$。从参考锚用 $\bar C,\bar Y,\bar J$ 和同样的纬圈方程定义参考位置与框。该定义在每个象限用镜像延拓；只需在首象限做一次正向比较，若数值参考在第二镜的精确轴条件有偏差，可在镜点另外读另一侧单边框。真实解满足全部镜像条件。

令 $C_1$ 为 $\bar C$ 的上界，并置
$$
 B_0={\sqrt{(pq M)^2+1+(v C_1)^2}\over j},\qquad
 E_\beta={e^d V\over j}\sqrt{(pq)^2+v^2}+(e^d-1)B_0,
 \qquad E_{u_x}=e^d V/j+C_1(e^d-1)/j .
$$
则 $|\bar\beta|\le B_0$，$|\beta-\bar\beta|\le E_\beta$，$|u_x-\bar u_x|\le E_{u_x}$。比较沿同角路径的两个正交传输，任意对应单位框向量的差不超过初始旋转角加上生成元差的一次积分，不产生指数因子。令 $P=\pi/2$，$K_x=a+P E_\beta$。在同一真实 $u$ 时可取
$$
 E_R=K_x+B_0 W_x,\qquad E_X=b+pP(E_{u_x}+K_x)+pW_u.
$$
其中 $\int_0^x\bar C/\bar J\le P$，而同一参考曲线上改去所需的原 $u$ 的弧长至多 $p W_u$。因此闭象限两侧的真实框和真实位置均由相应参考及这两个标量误差套住。将首象限按两镜及半转复制覆盖完整的原标圆。

在给定原材料标记处，参考六项取 $\bar X,\bar T,p\bar e,\bar n\bar N,v\bar e+p\bar m\bar N,-pv\bar T+p^2\bar\ell\bar N$，其中前三项按刚定义的参考纬圈及朝向读取，二型取有限场。真实 $(X,X_t,X_u,X_{tt},X_{tu},X_{uu})$ 与它们的误差分别至多
$$
 E_X,\quad E_R,\quad pE_R,\quad
 e_n+|\bar n|E_R,\quad
 p e_m+(|v|+p|\bar m|)E_R,\quad
 p^2e_\ell+(p|v|+p^2|\bar\ell|)E_R .
$$
参考的最后三项是有限场给出的指定二型读数。上式套住的左侧是精确解真实位置的导数，不能在没有检查参考本身 Gauss–Codazzi 误差时将这三项写成参考位置的独立二阶微分。这类定标可以供共同外帽匹配位置及二型；两端是否闭合、全体的达标法管和宏观运动须另行证明。
