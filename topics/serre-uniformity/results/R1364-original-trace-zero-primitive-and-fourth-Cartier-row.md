# R1364　固定三盖的迹部分准确消去、第四行的无迹原函数及全部新增极

2026-11-29。**已证明。** 在原 $e=0$ 分支取 $p=6N+5=6k-1>37,\ k=N+1,\ m=3k-1$。保 R1354、R1359 的同一源
$$
 Y^2=X^3+4,\quad Z^2=X^3+16,\quad T=X^3,\quad
 W=YZ,\quad \omega_1=dX/Y,\quad\omega_2=dX/Z,\quad
 \omega_4=X\,dX/W .
$$
$F_1=XYA(T)/4,\ F_2=XZP(T)/16$ 是实际规范原函数，$dF_i=\omega_i$。写 $p_N=[T^N]P,\ a_N=[T^N]A,\ \kappa_1=a_N^2/16$，因此 $F_1^2=\kappa_1 X^p+X^2 B(T)$。这些符号不指 R1362 的双临界值多项式。R1354 的有界原函数与系数为
$$
 H_b=X^2W R_b(T),\qquad
 F_2\omega_1=dH_b+a\omega_4,\qquad
 a=-\frac94\,\frac{(-27/4)^N}{\binom mN}\ne0 .
$$
本文将 $a\omega_4$ 的整个不变贡献从**原 Cartier 读取**中消去，得到唯一指定的无迹函数。新函数在 $T=0$ 确有极，计算中必须保留。

## 1. 迹投影、完整的原第四行及两条低行

实际三次可分映射 $\pi$ 的商坐标为 $R=Z/X,\ V=Y(T-32)/T$，$V^2=R^6-108$。$\omega_1=2R\,dR/V,\ \omega_4=2dR/V$ 都从商上拉回。R1354.13–17 在 $b=0$ 时给
$$
 \operatorname{Tr}_\pi F_2=p_N R^p/16,\qquad
 \operatorname{Tr}_\pi H_b=RV K(R^6),\quad
 K(0)=a/18,\quad [s^N]K(s)=-p_N/8 .
$$
置 $\lambda=p_N/48$ 以及
$$
 F_{2,I}=\lambda R^p,\quad F_{2,\perp}=F_2-\lambda R^p,\qquad
 H_I=\tfrac13\pi^*\operatorname{Tr}_\pi H_b,\quad H_\perp=H_b-H_I .
$$
这是实际的迹平均，因 $\deg\pi=3$ 为单位；$F_{2,\perp},H_\perp$ 的迹都为零。对原等式取迹与微分交换，得到
$$
 dH_I=\lambda R^p\omega_1-a\omega_4,\qquad
 dH_\perp=F_{2,\perp}\omega_1,\qquad dF_{2,\perp}=\omega_2.        \tag{1364.1}
$$
因此在原 R1354.21 中
$$
 12\mathcal C(F_1^2H_I\omega_1)
 =-4\mathcal C(F_1^3dH_I)=4a\mathcal C(F_1^3\omega_4).
$$
其中 $F_1^3\omega_1=d(F_1^4)/4$，所以 $R^p$ 所乘的整项确为 Cartier 零。于是原 $-4a\mathcal C(F_1^3\omega_4)$ 与不变迹部分准确相消，并有
$$
 \boxed{\quad
 \mathcal C(F_1^n\omega_2)=n(n-1)\mathcal C(F_1^{n-2}H_\perp\omega_1)
 \quad(2\le n\le4).\quad}                                       \tag{1364.2}
$$
可直接对 $d(F_1^nF_{2,\perp})$ 和 $d(F_1^{n-1}H_\perp)$ 连续作两次分部，亦给出全部符号。R1348.17–18 保证在此 $e=0$ 时 $n=2,3$ 输出均零，$n=4$ 输出为 $(64K_4/\delta^2)\omega_2'$。特别在最后一行可将乘法因子 $F_1^2$ 中的 $F_1$ 换为 $F_1-Q^p$，但必须用这两条低行逐项消去所给差。本篇以下固定原 $F_1$，不换其 $p$ 次幂规范。

## 2. 无迹函数的 Laurent 极及二挠端首导数

直接代入 $R,V$ 得
$$
 H_\perp=X^2YZ\,S(T),\qquad
 S(T)=R_b(T)-\frac{T-32}{3T^2}
                 K\!\left(\frac{(T+16)^3}{T^2}\right).            \tag{1364.3}
$$
这是 Laurent 多项式。$R_b$ 的最高系数为 $-p_N/8$。零处唯一最高极来自 $K$ 的第 $N$ 项，无穷处需将 $R_b$ 与该项合并。因此
$$
 [T^{-2N-2}]S=-4p_N16^{3N}/3,\qquad [T^{N-1}]S=-p_N/12 .
                                                                    \tag{1364.4}
$$
两者非零，且区间 $[-2N-2,N-1]$ 外全为零。相应地，几何源 $H_\perp$ 在 $X=0$ 上的四点及两个无穷点恰各有 $p-1$ 阶极：前者 $X$ 为参数且 $Y,Z$ 单位；后者 $X,Y,Z$ 的极阶依次为 $2,3,3$，$Z/Y$ 的两种极限区分两点。没有其它极。

在 $T=-16$，前篇已给 $R_b(-16)=-a/288$。式 (1364.3) 中 $K$ 的自变量为零，$(T-32)/(3T^2)=-1/16$；故 $S(-16)=0$。可写
$$
 S=(T+16)S^\circ,\qquad S^\circ\in\mathbf F_p[T,T^{-1}].
$$
实际首导数准确为
$$
                         S^\circ(-16)=S'(-16)=-1/20736.            \tag{1364.5}
$$
在原二挠分支取 $Z$ 为参数，$X^3=-16,\ Y^2=-12$ 在该点取值，$dX=2Z\,dZ/(3X^2)$。$F_2=XZP/16$，而 $\lambda R^p$ 起于 $Z^p$。于是 (1364.1) 的 $Z^2dZ$ 系数给
$3X^2Y S^\circ(-16)=P(-16)/(24XY)$。由 $dF_2=dX/Z$ 有 $(5T+32)P+6T(T+16)P'=32$，从而 $P(-16)=-2/3$。代入即得 (1364.5)，不需选择此处的立方或平方相位。

同一计算在函数域还给完整的一阶式。利用 R1354.3 的
$\mathcal L_b=3T(T+4)(T+16)\partial_T+5T^2+70T+128$，
有
$$
 \mathcal L_b S=\frac{(T+16)P}{16}
              -\lambda\frac{(T+16)^{m+1}}{T^{2k}},\qquad
 \big(3T(T+4)(T+16)\partial_T+8T^2+82T+128\big)S^\circ
 =\frac{P}{16}-\lambda\frac{(T+16)^m}{T^{2k}} .                  \tag{1364.6}
$$
被减去的是 $R^p\omega_1$ 的实际贡献，因为 $Z^{p+1}=(T+16)^{m+1}, X^{p+1}=T^{2k}$。这也独立给 $864S^\circ(-16)=P(-16)/16$。$S^\circ$ 的 Laurent 区间为 $[-2N-2,N-2]$，两端系数由 (1364.4) 分别除以 $16$ 和 $1$ 得出。

## 3. 新极产生的额外 Cartier 槽及逐项消去

在 $n=4$ 的 (1364.2) 中先提出 $Z^{-p}$，其余分子是
$$
 \left(\kappa_1X^{p+2}+X^4B(T)\right)(T+16)^{m+1}S(T)\,dX .
$$
原完整输出是 $\omega_2'$ 的标量倍。相对于 $dX'/Z'$ 读常数，Laurent Cartier 正好读取 $X^{p-1}dX$；负幂仍依通常 $p$ 基规则处理。因此常数是
$$
 [T^{2N}](T+16)^{m+1}BS+\kappa_1[T^{-1}](T+16)^{m+1}S .         \tag{1364.7}
$$
这里也可核完整输出只有这一槽。原平方身份给 $\deg B\le2N$，故 $B$ 项的 $X$ 指数在 $[-p+3,\,3p-5]$，$\kappa_1$ 项的指数在 $[1,\,3p-2]$，两者均为 $1\bmod3$。Cartier 候选指数为 $p-1+jp$；因 $p=2\bmod3$，相合者需 $j=0\bmod3$。最近的其它相合指数 $-2p-1,4p-1$ 均越界。因而 (1364.7) 保留了整个有理输出，而不只比较一个未知函数的常数。
    
源微分含有新极，不能以 $R_b$ 多项式时的旧次数界删除第二项。其准确值确为零：$R_b$ 本身无负项，对 (1364.3) 余下的每个 $K_j$，置 $h=m+1+3j$。去掉公共符号、$K_j/3$ 及 $16^{m+1+j}$ 后，所需系数是
$$
 \binom{h}{2j}-2\binom{h}{2j+1}=0 .
$$
确实 $2(h-2j)=2(m+1+j)\equiv2j+1\bmod p$。$0\le j\le N$ 时 $2j+1$ 全为单位，且 $h\le6N+3=p-2$，所以没有使用在此范围以外的形式约分。由此真实第四端为
$$
 \boxed{\quad e=0\quad\Longrightarrow\quad
 K_4=\frac{3\delta^2}{16}
       [T^{2N}](T+16)^{m+1}B(T)S(T)
 =\frac{3\delta^2}{16}
       [T^{2N}](T+16)^{m+2}B(T)S^\circ(T).\quad}                 \tag{1364.8}
$$
R1359 原固定被积多项式的 $a^4/9$ 端值和 (1364.5) 分属迹消去前、后的两个实际表达式。这里已消去整个不变输入，付清重新出现的 Laurent 槽，所得无迹原函数在该分支的首导数为确定单位。它仍不足以判定 (1364.8) 的指定系数非零。全文为纸面证明。
