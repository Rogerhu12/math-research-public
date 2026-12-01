# Earlier zero Hall components lower the actual higher mixed depths, with an exact cost for the glued point at the original inert comparison

**已证明。** 同一个真强惰素数的塔上，原零 Hall 角在更高非零谱值处的费用比在底点 $X=1$ 处低。由整个原点而非独立选取的特化可定量推出：每个严格较低层的原零角使某批真高层点至少降低一个旧统一化阶（精确地对去掉强制范数因子后的高层阶除以 $p^{h-1}$ 向下取整）。此外低层非恒定实际点格的整范数精确损失每个更高缺点角一份旧 $z$。这里原指定短圆和为指定原类构造的终端圆是不同的域；下文给出二者真正识别后的地方读数以及此识别的限制。

Use the actual terminal ring field $C_x/K$ for a prescribed original nonpoint positive residual class $x$, the full marked terminal point $P^*=u z^w T$, $u\in O^\times$, and the same strong prime $t$ at preassigned exact depth $p^a\parallel t+1$. Here $K=\mathbf Q(\sqrt{-7})$, $E=E_{137}$, $O=\mathbf Z_p[\zeta_p]$, $z=s^{1/2}-s^{-1/2}$ on the marked old factor, $e=p-1$, and $w<e$ is the terminal excess in the simultaneous deep estimate. In particular $x(t)$ is a nonzero finite value. Let $L_h$ be the pure degree-$p^h$ tower at this $t$, $A_x$ the terminal norm kernel, and $\tau$ the fixed top Artin generator. Use the [integral strong-inert lattice and uniform zero budget](R1082-the-integral-strong-inert-lattice-the-complete-mixed-norm-and-a-uniform-zero-budget.md) and the [reduction of the complete original source](R1082-arbitrarily-deep-faithful-mixed-hall-points-with-all-shallow-marks-retained.md). Work with all $137$ terms in their genus convention, both $32$ flags, the full Hall trace (in the degree-$p^a$ quotient its tame scalar at $t$ is $(t+1)/p^a$), and the same fixed integral old conductor operators as for $P^*$. In particular the lower $W_h$ are the actual norms of this $W_a$, including the additional $p$-power trace to a lower quotient.

Put $\ell_h=p^{h-1}$, $F_h(X)=(X^{p^h}-1)/(X-1)$ and $R_h=O[X]/F_h$. The true compact group over $L_h$ is $OT\oplus R_h v_h$, with $R_hv_h$ the kernel of the full $\tau$-norm. One can take $v_h=N_{L_a/L_h}v_a$ for $1\le h<a$, since that norm generates the lower compact summand. The true point lattice is $OT\oplus D_h R_hv_h$, where $D_h$ is the product of the monic factors $g_{u,d}=X^{\ell_u}-\zeta_p^d$ for the rational components of point rank zero up through level $h$, $1\le d\le e$. Write $m_h$ for the **number** of these factors, as opposed to their total degree. The complete point is $W_a=G(X)v_a$ in the second summand. Write $Z_h$ for the number of slopes at level $h$ where its actual full projected Hall point vanishes and $Z=\sum_h Z_h$. We have $m_a\le Z\le w$ by the integral theorem; a zero of this particular point need not be a zero of its rational point component.

## Actual norms and the physical top local reading

For $1\le h<i\le a$, specializing $X$ in $R_h$ sends each $g_{u,d}$ with $u>h$ to $1-\zeta_p^d$, of $z$-valuation exactly one. On the whole point lattice, not just on a quotient by the old point, this gives
$$
 N_{L_i/L_h} A_x(L_i)_p
 =p^{i-h}OT\ \oplus\ z^{m_i-m_h}D_h R_hv_h .                         \tag{1}
$$
Indeed the map $R_i v_i\to R_h v_h$ is the ordinary quotient on these generators, hence onto. The first summand maps by the ordinary degree. This proves the unweighted cost without replacing $D_i$ by a count in the integral lattice itself.

At the unique place of $L_a$ over $t$ the terminal circle splits into its $p$ old branches. Write $\operatorname{loc}_t$ in the faithful old point coordinate (the split augmentation ideal identified integrally with $O$). The resulting local completed point space is free of rank two over $O/p^a$. This follows from $\operatorname{Fr}_t^2=-t$, the two residue invariant factors $p^a$, the pro-$t$ formal kernel, and freeness of the integral augmentation lattice. The same identification with completed local points applies to the localization of compact usual Selmer. The extension $L_a/K$ is totally ramified here, acting trivially on these finite residue points. The genuine coordinatewise formula is
$$
 \operatorname{loc}_t W_a
   =((t+1)/p^a)\operatorname{Fr}_t^{\rm row}\operatorname{loc}_t P^*
   =G(1)\operatorname{loc}_t v_a .
$$
The row Frobenius transports every original flag and commutes with the old normalized label operators. It is a unit on the two residual elliptic lines. The value $\operatorname{loc}_t T\bmod z$ is a unit vector in the line of $x(t)$. Thus the left hand side has old faithful valuation exactly $w$. The value $G(1)$ is well defined modulo $p^a$ because $F_a(1)=p^a$. At valuation at most $w$ it is independent of the chosen integral polynomial representative. Put
$$
           b=\operatorname{ord}_z(\operatorname{loc}_t v_a)
              =w-\operatorname{ord}_z G(1).
$$
Every actual Hall-zero factor divides any representative of $G$, since the rational component vanishes and the factors are distinct and monic. Each has augmentation of order one. We get $0\le b\le w-Z$.

For the integral generator $Q_h=D_h(\tau)v_h$ of the full nonconstant *point* summand (as an $R_h$-module), at all levels on the same prime we have
$$
       \operatorname{ord}_z\operatorname{loc}_t Q_h
              =e(a-h)+b+m_h .                                          \tag{2}
$$
In fact the local norm from the top multiplies the coordinate of $v_a$ by $p^{a-h}$; evaluation $D_h(1)$ adds $m_h$. The result is less than $ae$ since $b+m_h\le w<e$. Its first surviving elliptic line is that of $\operatorname{Fr}_t x(t)$, equivalently $x(t)$, after the common residue framing; the scalar factors in (2) are units at their leading degree. In particular the actual glued generator at the top has a visible local coefficient in degree $b+m_a\le w$. By contrast a single saturated faithful point of a mixed degree-$p^h$ component has residue killed by $p$: it has zero norm for its top degree-$p$ step, which is totally ramified with unchanged residue field. Its integral elliptic component arrays over the common field therefore lie in $p^{a-1}$ times the residue groups. The genuine $Q_a$ and $W_a$ must retain the integral gluing in order to give their stated readings.

## The loss in actual higher Hall depths

For each $1\le h\le a$ put $Z_{<h}=\sum_{u<h} Z_u$ and $C_{<h}=\sum_{u<h}\ell_u Z_u$. For at least
$$
                   e-(w-b-Z)-Z_h
$$
of its $e$ directions at level $h$, the original nonzero Hall point $B_{h,d}=N_{C_xL_h/D_{h,d}}W_h$ satisfies
$$
 \begin{aligned}
   \operatorname{ord}_{\pi_h} B_{h,d}
     &\le 1+\ell_h(w-b-Z_{<h})+C_{<h},\\
   \left\lfloor\frac{\operatorname{ord}_{\pi_h}B_{h,d}-1}{\ell_h}\right\rfloor
     &\le w-b-Z_{<h}.
 \end{aligned}                                                         \tag{3}
$$
The order is in the genuine integral faithful point lattice of this mixed field; $\pi_h=\zeta_{p^h}-1$ up to the fixed centered unit. The term one is the original norm factor on the compact lattice, and for $h=1$ removing it is precisely the extra conductor normalization of the actual degree-$p$ child. For $h>1$ the floor in (3) measures complete old-uniformizer intervals in the actual new valuation.

Here are all polynomial and lattice comparisons in (3). Write $G=\mathcal Z H$ in $O[X]$, with $\mathcal Z$ the product of the distinct actual Hall-zero monic factors. One has $\operatorname{ord}_z H(1)=n=w-b-Z\ge0$. Expand integrally $H(1+Y)=\sum_j h_jY^j$; the constant coefficient has valuation $n$. For a compatible primitive $\zeta_{p^h}$ and $\lambda_d=\zeta_{p^h}^d-1$, $1\le d\le e$, let
$$
                   \mu=\min_{h_j\ne0}(\ell_h\operatorname{ord}_z h_j+j)
                        \ \le\ \ell_h n.
$$
Work in one uniformizer $\pi=\zeta_{p^h}-1$ for all directions. Then $\lambda_d/\pi\bmod\pi=d$, and $z/\pi^{\ell_h}$ is one fixed unit. The coefficient of the lowest possible degree in $H(1+\lambda_d)$ is the sum over the minimizing indices of the corresponding nonzero scalar multiples of $d^j$. Those indices are congruent modulo $\ell_h$. Factoring out the smallest power $d^{j_0}$ gives a nonzero polynomial in $d^{\ell_h}$ of degree at most $n$: distinct indices give distinct formal powers with nonzero coefficients. As $d^{\ell_h}=d$ in $k$ and $n<e$, this coefficient is nonzero for at least $e-n$ directions. In those directions the valuation is exactly $\mu$, hence at most $\ell_h n$.

Exclude also the $Z_h$ zero directions at this level. At $X=\zeta_{p^h}^d$ every zero factor $g_{u,c}$ with $u<h$ has valuation $\ell_u$: the first root of unity has order $p^{h-u+1}>p$, and the second has order $p$. Every factor with $u>h$ evaluates to $1-\zeta_p^c$, of valuation $\ell_h$. When $u=h$ and the direction is different the difference of the distinct $p$th roots again has valuation $\ell_h$. Therefore $G$ has finite value here of valuation at most $C_{<h}+\ell_h(Z-Z_{<h}+n)$. On the actual integral $R_h v_h$ the subgroup norm is, up to a unit, multiplication by $(X-1)F_h/g_{h,d}$. The latter quotient times $v_h$ generates the saturated component lattice over $O_h$; it is a point lattice because this component is present. Consequently the valuation of $B_{h,d}$ is **one plus** that of $G(\zeta_{p^h}^d)$. This gives the first bound. For $h>1$ one has $C_{<h}/\ell_h\le Z_{<h}/p<1$; for $h=1$ the numerator is zero. The second bound follows.

In particular at level one some genuine child has normalized faithful depth at most $w-b$. At a level $h$ with no drop below $w$ for any nonzero child in the floor measurement of (3), we must have $b=0$ and $Z_{<h}=0$. Every earlier slope then has its actual nonzero Hall point, and (1) between any two earlier positive levels is onto on the entire nonconstant point summand; (2) there is exactly $e(a-i)$ at level $i$. These are statements about the same original marked mixed points and their genuine local point arrays.

Finally, when the terminal construction started at a specified old short inert circle $C_0$ with marking $\gamma_0$, normalize its nonzero coefficient in the terminal character to one and write that character $\gamma_x=\gamma_0+\alpha$. Here $\alpha$ involves just the extra old marks. Over $F=K_\alpha$ (or $K$ if $\alpha=0$) the two norm kernels have their canonical identical integral labels and diagonal $E[p]$. Indeed the two degree-$p$ Galois torsors become the same with the chosen generator; equivalently their augmentation lattices have identical character on $G_F$. Consequently the actual points of (1) and (2) restrict to actual $A_{C_0}(F L_h)$-points. At any additional old inert mark the equality is after this specified base change and uses the genuine local Kummer of the base-changed variety; it provides no descent of an arbitrary elliptic finite class across ramification. The strong $t$ is principal and splits in the old $F$, so (2) survives there, branch by branch. The $p$-power tower at the new $t$ is distinct from the specified short prime of $C_0$. In particular the mixed child of (3) can have a new residual transverse class at $t$; (3) neither identifies it with the original residual $x$ nor establishes a higher old usual head as an actual point.