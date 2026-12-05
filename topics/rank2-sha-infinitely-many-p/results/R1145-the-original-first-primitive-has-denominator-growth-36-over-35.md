# 原始第一次积分的系数向量具有 $36/35$ 的共同分母增长率

对 R1139 的固定曲线 $E:y^2=x^3+17$，取 $K=\mathbf Q(\omega)$，$\omega^2+\omega+1=0$，以及 $\varpi=dx/(2y)$。原函数 $g\in\mathbf Q(z)$、$z=17/y^2$ 和 $M\in\mathbf Q^\times$ 的归一化沿用 R1139。置
$$
 A=M\int_O^Zg\varpi,\qquad B=y/x^2,\qquad F=A/B=\sum_{j\ge0} f_j z^j.
$$
积分在原点取零常数。记 $d_L=\min\{d\in\mathbf Z_{>0}:df_j\in\mathbf Z,\ 0\le j\le L\}$。对自然对数有
$$
                    \log d_L=\frac{36}{35}L+o(L).
$$
下文确定充分大素数第一次出现在该系数向量分母中的位置。本结论给出固定原始解析芽的算术高度的一部分；无穷多个素数处整个通常 Tate–Shafarevich 主部的有限性仍待证明。

## 坐标和两个对数

取原点的整参数 $t=-x/y$。直接用方程得
$$
 t^6=(z/17)(1-z)^2,\qquad B=-t/(1-z),\qquad B\,Dz=-6z,
$$
其中 $D$ 对偶于 $\varpi$。$A$ 和 $B$ 在六次单位的拉回下同属权一。由 $t([u]Z)=ut(Z)$ 得 $A/t\in\mathbf Q[[t^6]]$；积分、$B$ 与换元都在有理数上定义，故 $F\in\mathbf Q[[z]]$。也有下列明确公式。置 $\theta=z\,d/dz$，$\Phi=(1-z)^{-2/3}$，由 $\theta B/B=1/6+2z/(3(1-z))$ 得
$$
 (6\theta+1)(\Phi F)=-M\Phi g,\qquad
 F=-M\Phi^{-1}\sum_{n\ge0}\frac{[z^n](\Phi g)}{6n+1}z^n .
$$
R1139 构造两个 $K(E)$ 单位 $U_0,U_1$，在 $O$ 取值一，且
$$
                    A=\log U_0+\omega\log U_1.
$$
$A$ 在 $t=0$ 的阶恰为七，因为 $g$ 在 $z=0$ 是一阶零。两个坐标单位分别在 $t$ 中与一恰好五阶接触：R1139 给出 $U=U_0^2/U_1$ 和 $U-1$ 恰为五阶，并由 $\omega$ 作用与原点归一化得 $U_1=1/(U_0\circ[\omega])$。二者接触阶因此相等。若该阶小于五，它们对数的首项须同时被 $\log U=2\log U_0-\log U_1$ 与 $A=\log U_0+\omega\log U_1$ 消去；系数矩阵的行列式 $2\omega+1$ 非零。阶数大于五也与 $\log U$ 的首项矛盾。写 $\alpha_i=[t^5](U_i-1)$，则 $\alpha_0=-\omega\alpha_1\ne0$。

## 分裂素数与惰性素数的第一次分母

以下先取充分大素数 $q$，排除固定的模型与首项例外，固定一个 $q$ 上的嵌入。两个单位在原点为整幂级数。在分裂情形 $\omega\in\mathbf Z_q$，二项式幂给出同一整形式单位
$$
        V=U_0U_1^\omega\in1+t^7\mathcal O_q[[t]],\qquad \log V=A.
$$
其七次项在充分大 $q$ 处为单位，因为它等于 $A$ 的固定非零七次项。$\log V=\sum_{k\ge1}(-1)^{k-1}(V-1)^k/k$ 的所有次数小于 $7q$ 的项均整。在恰好 $7q$ 次，唯一可能产生 $q$ 分母的项是 $k=q$，其乘 $q$ 后的剩余类非零。

惰性情形分别对 $U_0,U_1$ 作对数。次数小于 $5q$ 时二者都整；在 $5q$ 次，$q[t^{5q}]A$ 的剩余类是
$$
    \alpha_0^q+\omega\alpha_1^q
      =(\omega-\omega^q)\alpha_1^q\ne0
$$
（上式在剩余域中计算，$q$ 为奇素数）。这里 $\omega^q=\omega^2$。在两种情形下，更早的整系数在 $F=-(1-z)A/t$ 中只能产生整系数，因为 $t^6=(z/17)(1-z)^2$ 的线性系数为 $q$-单位，且其逆换元也整。第一次非整的项因而保持非整。分裂时它是 $f_{(7q-1)/6}$，惰性时是 $f_{(5q-1)/6}$。两指标都是整数。

## 固定素数与较高素数幂

在 $2,3,17$ 给出原点整性的局部细节。在各自有限扩域上取下列好模型。

* 在 $2$，取 $d^2=17$、$u^3=2d$，令 $x=u^2X,\ y=u^3Y+d$。所得方程是 $Y^2+Y=X^3$。
* 在 $3$，取 $r^3=-17$、$u^4=3r^2$，令 $x=u^2X+r,\ y=u^3Y$。所得方程是 $Y^2=X^3+(3r/u^2)X^2+X$，约化光滑。
* 在 $17$，取 $u^6=17$，令 $x=u^2X,\ y=u^3Y$。所得方程是 $Y^2=X^3+1$。

旧零极点的阶理想是 $\mathfrak f=(2)(1-\omega)(17)$。在每个剩余特征，它们都有非零的素于该特征的分量，在潜在好约化后与 $O$ 的约化分离。光滑好模型上的特殊纤维不可约，且 $U_i(O)=1$，所以各 $U_i$ 在原点的整形式邻域是取值一的单位。此论证也适用于其余好素数，包含前面略去的有限多个首项例外。对 $2,3$，由以上整平移和 $x(t),y(t)$ 的整 Laurent 展开，好参数 $-X/Y$ 等于 $ut$ 乘一个常数项一的整幂级数。因此在原 $t$ 坐标也可逐项对整单位取对数。再用 $t^6=(z/17)(1-z)^2$，不必取六次根。在 $17$ 用 $t'=-X/Y=ut$，则 $t'^6=z(1-z)^2$，$B=u^{-1}Y/X^2$；$F$ 额外乘的因子 $u$ 是整的。

对整单位的对数，至次数 $D$ 的每个系数的分母估值至多 $\lfloor\log_q D\rfloor$，这是逐项展开时 $k\le D$ 的直接结果。上述换元表明，对所有有理素数 $q$ 均有 $v_q(d_L)\le\lfloor\log_q(6L+1)\rfloor$。特别地，固定的有限多个素数对 $\log d_L$ 总共只贡献 $O(\log L)$；所有超过第一次的素数幂只能来自 $q\le\sqrt{6L+1}$，其总对数贡献为 $O(\sqrt L\log L)$。

## 共同分母的渐近

除固定例外外，$q\equiv1\bmod 6$ 对第一次分母贡献 $\log q$ 恰在 $q\le(6L+1)/7$ 时发生；$q\equiv5\bmod6$ 的对应条件为 $q\le(6L+1)/5$。对这两个既约剩余类分别使用算术级数素数定理，得到
$$
 \log d_L=\tfrac12(6L/7+6L/5)+o(L)
          =(3/7+3/5)L+o(L)=36L/35+o(L).
$$
该常数属于完整系数向量的最小共同分母；单个系数、加权和以及行列式的分母需要分别处理。

来源：本题 [R1136](R1136-noncentral-hecke-values-force-superlinear-weighted-denominators.md)、[R1139](R1139-one-fixed-rational-elliptic-unit-has-the-original-cls-derivative.md) 及[第一次积分的小分母中心补充](../notes/2026-12-05-the-first-primitive-and-its-small-centres.md)。原始 Hecke 权值识别见 Coates、Liang、Sujatha，*Tate Safarevich groups of elliptic curves with complex multiplication*（2009），定理 2.3 与式 (24)，[原文](https://arxiv.org/abs/0901.3832)。
