# R775　整周真实环带的两个标量位置场

[原源](R743-an-early-long-reverse-meridian-and-all-forced-sleeve-chords.md) 与 [两规定开带](R750-two-rigid-core-disks-and-all-prescribed-annulus-chords.md) 保持不变。以下直接构造整个右环带上的一个位置 $F$，连同它在薄领、刚盘和中心柱上的实际接合条件。每个光滑候选本身可积。角向长度在连续公式中精确等于原源；自由内部的场方程是两项真实度量条件。左侧取原规定的 $x$ 镜像。

## 1　源与两个给定带的共同半转

周标 $\sigma$ 为原弧长，$P=4+2L_U,\ H_p=P/2$。径向 $\ell$ 从外圈进入内盘；原薄领厚度记 $h_c=10^{-8}$。用 $Y$ 表示 $YZ$ 两坐标。实际闭环满足
$$
 \gamma_\lambda(\sigma+H_p)=2O_\lambda-\gamma_\lambda(\sigma).
$$
这里 $O_\lambda$ 正是原环源代码的 $\mathrm{line.position}(0)$。在上下两主面，半周映射发送 $(v,\mathrm{orient})$ 到 $(-v,-\mathrm{orient})$，源和每个目标的 $T,N$ 反号，$k,k_\sigma$ 不变。两个 U 的位置和切向也分别由另一侧取同一半转。源子午 $x_0(\ell),u_0(\ell)$ 与周标无关。若写 $b=w\,\mathrm{sgn}(v)\,\mathrm{orient}\,\mathrm{sgn}(.6-|v|)\psi/\kappa_*$，则 $b$ 半周周期，源
$$
 X_0=(x_0,\gamma_0-(u_0+b)N_0)
$$
的轴向坐标半周周期，$Y_0-O_0$ 反周期。特别地 $h(\ell,\sigma)=|\partial_\sigma Y_0|>0$ 是原固定源的精确周速度。

实际外规定薄领并不只是中央环的角度条件。原入口 $\mathrm{collar\_jets}$ 的 $h_c^4Q$ 余量取 $\mathrm{raw\_delta}(t,|v|)$，其三个空间分量乘 $(1,\operatorname{sgn}v,\operatorname{sgn}v)$；对周标的链式因子 $\operatorname{sgn}(v)\mathrm{orient}$ 在半转下不变。其余 $T,N$ 项和补偿的 $t-d$ 项具相同奇偶性。故整个原负领位置变为 $(x,2O_\lambda-Y)$，五组一二阶导分别变为 $\operatorname{diag}(1,-1,-1)$ 乘原导。实际材料深度和周标均未经重新识别。内规定是绕 $x$ 轴的 $Q_\lambda=R_x(.5074\lambda)$ 和 $(-.42\sqrt\lambda,O_\lambda-O_0)$ 的平移，旋转中心按 R750 给定。其 $Y$ 映射为 $O_\lambda+Q_\lambda(Y_0-O_0)$，因此整个内开带及完整真平盘也恰绕同一 $O_\lambda$ 半转，全部两阶迹相符。

## 2　实际原函数及两项方程

取半周周期的轴位置 $x=x(\ell,\sigma)$ 以及连续角提升 $\eta$，规定 $\eta+2\pi\sigma/P$ 半周周期。在 $|x_\sigma|<h$ 的真实角向投影图中置
$$
 V=\sqrt{h^2-x_\sigma^2}\,(\cos\eta,\sin\eta),\qquad
 {\cal I} V(\sigma)=\int_0^\sigma V(s)\,ds-\tfrac12\int_0^{H_p}V(s)\,ds,
 \qquad F=(x,O_\lambda+{\cal I}V).
$$
$V$ 半周反周期。直接换元给 $\mathcal I V(\sigma+H_p)=-\mathcal I V(\sigma)$。$F$、它的全周接缝和真正的轴位置均已确定，不另加可任意漂移的 $YZ$ 平移。若在任一规定开带取该实体的实际 $x$ 和 $\eta=\arg Y_\sigma$，由原同 $g$ 可知 $V=Y_\sigma$，其实际 $Y-O_\lambda$ 是唯一的反周期原函数，故整实体和两阶迹同时收回。任一满足此半转、角向投影正则且处于源绕数支的目标都有上述表示，取原位置的 $x$ 与实际投影切向即可。

写 $T=F_\sigma/h,\ a=g_{\ell\sigma}/h,\ b_r=\sqrt{g_{\ell\ell}-a^2}>0,\ W=(F_\ell-aT)/b_r$。在原材料的正交基上，实际相对 Gram 差为
$$
 \begin{pmatrix} W\cdot W-1&W\cdot T\\ W\cdot T&0\end{pmatrix}.
$$
因此须求的两项正是 $W\cdot W-1=W\cdot T=0$。真实算子范数是 $(|B|+\sqrt{B^2+4C^2})/2$，其中 $B=W\cdot W-1,C=W\cdot T$。任意平滑两场的三个混合偏导差均为零。对于任意控制变分，
$$
 \delta V=-\frac{x_\sigma\,\delta x_\sigma}{h^2-x_\sigma^2}\,V+
 J V\,\delta\eta,\qquad
 \delta F=(\delta x,\mathcal I\delta V),
$$
$J$ 是 $YZ$ 平面正四分之一转。由同一积分变分得到每一个控制的完整 Gram 列。真正的曲率来自同一个 $F$ 的五项一二导。

R743 的已推得刚袖还提供内部位置条件。在其固定深度和 $w=0$ 的已给角段上，准确解须收回 $(W_0+\ell,\gamma_\lambda)$ 和相应五导，其中 $W_0=.27$ 为原柱端。若自由角窗两端的基线为已给数据，$\int_I(V-Y_{\rm ref,\sigma})=0$ 为两项真实位置条件；只把窗外角切向固定不能固定该窗后的常平移。有限场需同时支付这些实际位置、架和两阶读数。源之外的相位并不因该表示自动满足两项 Gram 或这些位置条件。

## 3　薄领与数值上同一实体

取一条实际参考 $Y_{\rm ref}$，在规定开带即原给定实体。连续式等价于
$$
 Y=Y_{\rm ref}+\mathcal I(V-Y_{\rm ref,\sigma}).
$$
一个直接参考由 $Y_o=\gamma_\lambda-U N_\lambda$, $Y_i=O_\lambda+Q_\lambda(Y_0-O_0)$ 以真实径向 $q(\ell)$ 混合，其中 $U=u_0+b$。叠加原外规定负领的真实补偿，$x_{\rm ref}=x_0-.42\sqrt\lambda\,q$ 亦叠加原轴向补偿。$\lambda=0$ 的参考是原源。令 $\eta$ 相对参考角切向再转 $\beta$。不含薄领补偿的 $M=(1-q)Y_{o,\sigma}+qY_{i,\sigma}$ 满足精确恒等式
$$
 h^2-|M|^2=(1-q)(k_0-k_\lambda)U[2+(k_0+k_\lambda)U]
             +q(1-q)|Y_{o,\sigma}-Y_{i,\sigma}|^2.
$$
若 $C$ 是原缩放负领修正，则还需减去 $2M\cdot C_\sigma+|C_\sigma|^2$ 和 $x_\sigma^2$ 才得到目标投影速度平方与参考投影速度平方的差。$C_\sigma$ 可直接从原补偿表达式取得。相对修正的平方根用 $\sqrt{1+e}-1=e/(1+\sqrt{1+e})$，转角余弦差用 $-2\sin^2(\beta/2)$。这避免以两个数值为一的字面速度之差除以 $h_c^2$ 生成假法曲率。可取 $q$ 在 $.052$ 至 $.598$ 上作五次平端过渡。过渡末端在早 S 的末端 $.602$ 之前；此处 $|U|<.0441$，两参考角切向夹角至多 $.5074$ 加薄领小量，$1+k_\lambda U>1-10.24(.0441)>.548$。之后 $q=1$ 只需原源。由 $L_U\ge.4$、$|k_0|<7.88$、内距 $<.112$ 得末段角投影速度 $>.117$。退坡的 $U_\sigma$ 和真实薄领修正保持原源已证余量。因此所用参考角方向有定义。自由场仍需独立检验 $h^2-x_\sigma^2>0$。

连续原函数的数值近似须定义为一个实际可微映射。可用固定两向样条单元重建小量 $V-Y_{\rm ref,\sigma}$，在周向解析积分，径向用端值和一二阶端迹为零的 $C^2$ 插值。用同一系数对该位置取五个实际导数。在已给外薄领和内平带的开区间，使用原参考的真实位置与两阶导。有限插值改变自由区的 $F_\sigma$，其实际 $|F_\sigma|^2-h^2$ 仍须与另两 Gram 项一起读出并进入资格；相互独立的加密单元须比较六项真实读数及两边迹。同一有限场分别与原生角窗上六、十点 Gauss 的连续原函数读数比较。两种读数的差用于记录离散误差。原源、负领和圆角的数值求值精度仍依赖其已绑定原始数据，有限读数没有获得全域误差界。

## 4　U 区的非圆性是整实体的必要条件

固定任一真 U 的恒周曲率子弧，其源弧曲率绝对值记 $\omega_0>0$，且 $w=0$。该子弧上 $g=d\ell^2+h(\ell)^2d\sigma^2,\ h=1+k_0u_0$。若整个径深的各个截弧都还是圆弧，暂时允许任意中心、轴倾、半径和转速。给每个圆弧作局部参数
$$
 X=C+R E,\quad E=e_1\cos(\omega\sigma)+e_2\sin(\omega\sigma),\quad
 T=-e_1\sin(\omega\sigma)+e_2\cos(\omega\sigma),\quad
 a=e_1\times e_2,\quad R\omega=h .
$$
各截面上三个不共线的实点确定圆心与平面，固定基点和切向确定正架。设架的角速度为 $\Omega$。$X_\ell\cdot T=0$ 给
$$
 C'\cdot T+R(\Omega\cdot a+\omega'\sigma)=0.
$$
由 $1,\sigma,\sin(\omega\sigma),\cos(\omega\sigma)$ 线性无关，得 $C'=v a,\ \Omega\cdot a=\omega'=0$。接着
$$
 |X_\ell|^2=R'^2+[v+R(\Omega\times E)\cdot a]^2=1
$$
在整个子弧恒定，故这个正弦线性组合恒定，$\Omega=0$。外开带给 $\omega=\omega_0$ 和沿 $x$ 的真实轴。在有圆弧的相连分支上曲线不可能渐近直线，因为 $\omega$ 恒为正且 $h$ 有正下界。于是所有径深上轴向速度的绝对值为 $\sqrt{1-u_0'^2}=x_0'$，正号由外开带固定，直至尾部真竖带才降为零。在真竖带内仍为零。所以整个截弧的 $x$ 恰等于原 $x_0$，与任一 $\lambda>0$ 的刚盘轴移 $-.42\sqrt\lambda$ 矛盾。

还有一致的实位置结论。固定 $\lambda_0>0$、一个恒非零周曲率 U 闭子弧和 $|\mathrm{II}|\le10.4$。若一列满足两端和同 $g$ 的实体在 $\lambda\ge\lambda_0$ 时，每一径深的截弧到恒速圆弧族的最大位置距离均趋零，则在固定矩形上由 Gauss 公式有一致二阶上界。抽子列得 $C^1$ 极限及极限相位。对各固定径深，恒速圆弧可写成基点加 $(h/\omega)[(\cos(\omega s)-1)e_1+\sin(\omega s)e_2]$。$\omega\to0$ 给直线，$\omega\to\infty$ 给常值，而极限实体周速度为 $h>0$。因此每条极限截弧为圆或直线。前段论证在有限半径处只需 $C^1$（三个圆点确定圆心与平面，原点至圆点定 $e_1$，法向与 $e_1$ 定 $e_2$），并由外带继续到全径深，再得同一矛盾。故存在正的最大偏离下界；本文未给该下界的数值。两个标量场允许这种真实非圆偏移，并须用实际 Gram 和实体门检验它。

此处给出整周严格表示、连续场方程和真实边值条件。尚无数值根或闭壳完成结论。
