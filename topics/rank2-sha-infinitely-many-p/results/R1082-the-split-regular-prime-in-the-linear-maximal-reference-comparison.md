# The split regular prime in the linear maximal-reference comparison

**已证明。** 在类数一 $K=\mathbf Q(\sqrt{-7})$ 的分裂辅助素数输入上，单素射线 theta 乘积的两个真实旧向量，分别读出水平参考端和最大阶参考端。将行测试变成列测试时在两条球面腿同时作用矩阵 $J$。这给出正确的水平轴、全部下降线和角的方向。全群环的额外项是真实范数；在 $p^a$ 精度的一阶系数里消失。以下线性比较保持其余地方的给定测试及同一环面积分规范。

Use the [split regular-prime source](R1082-a-split-regular-ring-prime-and-two-single-prime-theta-characters-for-the-class-number-one-input.md) with $r=137$, $q=\ell$, $q-1=h m$, $m=p^a$, and $h$ prime to $p$. Write $\delta$ for the generator of $C_m$ and $d_+$ for the actual digit on the first split coordinate of $\mathcal O_{K,q}=\mathbf Z_q\times\mathbf Z_q$. Put $R=\mathcal O[C_m]$. The orders at the fixed $r$ and variable $q$ are both retained. The active toric character is $\gamma\Lambda_w\eta$ and the passive one is $\Lambda_w$, where $\eta=z^{d_+-d_+^c}$, $z^m=1$, and $\gamma=\nu^2$. The finite local binary weights for $\nu\Lambda_w\rho$ and $\nu(\rho^c)^{-1}$ are supported respectively on a unit in the first coordinate of the first binary variable and a unit in the second coordinate of the second binary variable. Use the normalization in which a ramified finite factor is cancelled in the norm-one Whittaker unfolding. Under inverse reciprocity reverse all the digits together.

### The column, both horizontal axes and the full norm

Write the split quaternion matrix as
$$
 g=\begin{pmatrix} A_+& B_+\\ B_-& A_-\end{pmatrix}.
$$
The restrictions at $q$ are integrality of all four entries, $A_+,B_-\in\mathbf Z_q^\times$, and weight $[d_+(A_+/B_-)]$. Here $[j]=\delta^j$. The similitude variable satisfies the spherical unit condition. The sign on the second binary norm does not change the angle since $d_+(-1)=0$. On specializing the angle to $1$, the deleted ideals at the two indicated primes are still deleted. This is the genuine stabilized old pair at that character.

In the tree set $L_u=\langle(1,-u)\rangle$ for finite $u$, with the second coordinate line denoted $e$, the first $e'$, and center $o$. Write $n_L,n_o$ for the actual translates of the spherical vector in the two dual arrow modules. The row version, before specializing the unnormalized adjacency $T$, is the [integral split Shimizu tensor including the full norm](R1082-split-shimizu-integral-tensor-and-full-norm-correction.md). Its determinant-valuation-zero shell and corrected determinant-valuation-one shell are denoted by $T_0,C_1$. The two physical evaluations are $T_0+x C_1$ and $xT_0+C_1$, $x=T/(q+1)$, for the unshifted and shifted input old vectors. Its argument applies over $R$ without change: the only sum of the weights used there is
$$ S=\sum_{u\in\mathbf F_q^\times}[d_+(u)]=h\sum_{j=0}^{m-1}[j]. $$
In particular it uses the true number of preimages of each digit.

Put $J=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$. The normalized Gaussian form $f_\kappa$ has trivial central character. Since $g^{\rm t}=(\det g)Jg^{-1}J^{-1}$, transposing the kernel takes the transpose (duality) of the two vertex legs and applies $J$ to both. This follows on each determinant shell by the change of variable $g\mapsto g^{\rm t}$, preserving determinant, Haar measure, the diagonal Whittaker factor and the restrictions just listed. Inversion in the output action is precisely the interchange of the representation and its contragredient. The coefficients on the two old input evaluations, including the off-diagonal Gram value $x$, are unaffected. The second coordinate line goes to $e'$. For nonaxis lines $J L_u=L_{-1/u}$. Thus the moving vector in the first output is
$$
     w'=\sum_{u\in\mathbf F_q^\times}[d_+(u)]\,n_{L_{-1/u}} .
$$
This sign and inversion can also be checked without the operator formalism: a rank-one matrix whose first column is $(a,c)$ has image $\langle(a/c,1)\rangle$. In particular the target torus element $\operatorname{diag}(u,1)$ takes the actual descending line $\langle(1,1)\rangle$ to $L_{-1/u}$.

The two exact tensors for the column test are consequently
$$
 \begin{aligned}
 A_{\rm sph}
    &=\frac{w'\otimes n_{e'}+
          S n_o\otimes(n_o-(T/q)n_{e'})}{q+1},\\
 A_{\rm shifted}
    &=\frac{w'\otimes n_o-(S/q)n_o\otimes n_{e'}}{q+1}.
 \end{aligned}                                                   \tag{1}
$$
The denominators here are units at $p$. On the present split regular ray $q$ is inert in $\mathbf Q(i)$, so that $T=0$ exactly, independently of unitary or arithmetic spherical normalization. This applies at every interpolation weight under discussion. In particular the first vector in (1) has only the additional $S n_o\otimes n_o$ term.

### Restoring the one moving class mass

Keep the fixed test vectors at all other places, the specified $32$ orientations when converting to elliptic logarithms, and the full $136$-term genus at $r$. State the comparison in one common period frame. Give the global torus volume $V$ in the convention used on both theta factors. Let $P_\mu$ denote its linear period, with covariance $P_\mu(\pi(t)v)=\mu(t)^{-1}P_\mu(v)$. For the active factor put
$$
 \begin{aligned}
 A_q(z)&=\frac{136(q-1)}{V}P_{\gamma\Lambda_w\eta}(n_{L_{-1}}),\\
 A_1&=\frac{136}{V}P_{\gamma\Lambda_w}(n_o).
 \end{aligned}
$$
For the passive factor put $A_{\max}^\vee=V^{-1}P_{\Lambda_w^{-1}}(n_o)$. The notation for a local vertex in these formulas means the full fixed tensor with that vertex at $q$. These are the unaveraged proper-class sums: the stabilizers for the first factor give exactly the indices $136(q-1)$ or $136$, and for the other factor index one. This uses $h_K=1$, the split local orders, and the equality of unit groups $\{\pm1\}$. Unit-mass choices at the fixed places, or a fixed conversion to holomorphic and dual CM frames, apply simultaneously to these periods. The unramified horizontal transport on the passive factor is
$$
 \lambda_q=\Lambda_{w,q}(1,q),\qquad
 P_{\Lambda_w^{-1}}(n_{e'})=\lambda_q P_{\Lambda_w^{-1}}(n_o),
$$
because its local lattice is $\mathbf Z_q e_1+q\mathbf Z_q e_2$. This is an algebraic $p$-unit in the unitary CM normalization. The other orientation interchanges the two split coordinates and their corresponding uniformizers.

For each character of $C_m$, covariance gives
$$
 P_{\gamma\Lambda_w\eta}(w')=(q-1)P_{\gamma\Lambda_w\eta}(n_{L_{-1}}).
$$
Indeed the local unit value of $\gamma\Lambda_w\eta$ at $\operatorname{diag}(u,1)$ is exactly $z^{d_+(u)}$. The $q-1$ translates therefore add with equal values after taking their toric periods. This cancels the one larger class index in $A_q$ exactly.

Define $\mathcal T_{\rm sph}$ and $\mathcal T_{\rm shifted}$ to be $(P^W_{\gamma\Lambda_w\eta}\otimes P^W_{\Lambda_w^{-1}})$ evaluated on the actual tensors (1) at $q$ and the specified unaveraged vertex tensors at all other places. This fixes the linear functional on the toric-output side. CFJ, Proposition 2.8 and Theorem 3.2, identifies this functional with $P^I(\varphi\otimes\theta_\chi(\phi))$ when these output tensors are realized by its **global** $\theta_\pi(\varphi,\phi)$, in the theorem's Haar measures. To use factorized local Shimizu input instead, the global-to-local normalizing factor must be inserted. In particular the factorization in the YZZ convention retains $\zeta(2)/(2L(1,\operatorname{Ad}\pi(f_\kappa)))$ with the corresponding local pairings; it is fixed as $q,z$ vary at this weight. The two definitions of $\mathcal T$ here do not divide by this factor, by the moving target form's Petersson norm, or by its first Whittaker coefficient. Formula (2) therefore gives the toric-output value even when either period vanishes. Its use for an ordinary Petersson projector requires the global Shimizu factor, all Fourier-normalization factors for $\theta_\chi(\phi)$ including the fixed-place tests, the target Petersson norm and its $p$-stabilization. [Cai–Fan–Jiang, *Ichino periods for CM forms*, §3, Theorem 3.2](https://arxiv.org/pdf/2310.02801). With $S(z)=h\sum_{j=0}^{m-1}z^j$ this gives
$$
 \begin{aligned}
 \frac{136(q+1)}{V^2}\mathcal T_{\rm sph}(z)
    &=\lambda_q A_q(z)A_{\max}^\vee+
                    S(z) A_1 A_{\max}^\vee,\\
 \frac{136(q+1)}{V^2}\mathcal T_{\rm shifted}(z)
    &= A_q(z)A_{\max}^\vee-
                    \frac{\lambda_q S(z)}q A_1 A_{\max}^\vee .
 \end{aligned}                                                   \tag{2}
$$
For $z\ne1$ the $S$ term vanishes. At $z=1$ its coefficient is the actual $q-1$ and the $A_1$ multiplying it is the full $136$-term maximal-at-$q$ sum. The other term $A_q(1)$ still includes every $q$-descending flag over each of the $136$ fixed flags. Inverting the finite Fourier transform in characteristic zero proves (2) as coefficient-array identities in this common frame. Alternatively the class sums on the right and the full integral tensors in (1) give the same coefficients directly.

In the usual algebraic CM frames $A_q$ and $A_1$ carry their respective Hodge transport scalars. Formula (2) uses the same period frame, so that these conversions must be restored before making a $p$-adic comparison. In an integral CM frame $S(1+Y)=0$ modulo $(p^a,Y^2)$: both $hm$ and $h\binom m2$ are multiples of $p^a$ for odd $p$. The active first moment times its fixed maximal companion is therefore read by either indicated input, with the displayed units at $q$. Comparing the linear triple functional with the coefficient of an ordinary eigenprojection still requires its target Petersson norm, the $p$ stabilization and the remaining archimedean period scalar. Formula (2) does not establish nonvanishing of the global signed first moment.