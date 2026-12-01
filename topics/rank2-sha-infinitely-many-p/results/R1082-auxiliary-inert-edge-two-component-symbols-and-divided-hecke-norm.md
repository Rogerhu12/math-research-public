# The auxiliary inert edge, its two component symbols and the divided Hecke norm

**已证明。** 在原辅助惰素数 $q$ 添一条真实边。上层的两个端点函数给出一个 $K_2$ 符号，其在特殊纤维的两个分量上分别是原下层符号及其完整角色共轭的显式倍数。在特征零的所有水平剩余值上取 $q$ 估值并忘记新边，得到 $(1+T_q/(q+1))$ 作用于原完整属除子。几何除子中的分母保留。该算子在原雅可比的 $p$ 进格上是整单位，且可在有限纤维上准确定位除法的挠差。

Continue with the notation and true ray of [the lower endpoint symbol](R1082-two-character-tame-symbol-for-the-original-minus959-divisor.md). Thus $D=\mathbf Q(\sqrt{-959})$, $A=\operatorname{Pic}\mathcal O_D$, $\gamma=\chi_{137}\circ N$, $L=[\mathfrak l]^5$, $P=[\mathfrak p]=[\mathfrak l]$, and $y=\psi(P)$ is a primitive ninth root. Fix $Y=X_0(32p^3)$ and the complete projected divisor $M=S_{\mathbf Z}e_+D_*$. Choose the same auxiliary inert $q$ as in [the true integral Hecke norm](R1082-two-real-quadratic-primary-hecke-kernel-values.md). We can increase $q$ outside a finite set for this fixed $p$. In particular all different characteristic-zero $j$ values of $D$ of conductors $2^i p^l$ for $0\le i\le5,\,0\le l\le3$ remain distinct and the maximal ones avoid the branch values $0,1728$ upon reduction. This exclusion is imposed on the fixed sets *before* adding the $q$ edge, and requires no separation among the new $q+1$ children.

Use the chosen place and write arithmetic Frobenius on the maximal $j$ labels as $a\mapsto C/a$. This follows from the generalized dihedral ring class action. The genus character satisfies $\gamma(C)=1$: complex conjugation fixes the real quadratic subfield of discriminant $137$ and $\chi_{137}(q)=+1$ on the actual auxiliary ray. No choice of the class $C$ beyond this identity is required.

### The same lower symbols on the two components

Use $Y'=X_0(32p^3q)$ and $\chi=\gamma\psi$ in this upper symbol. Write $\pi_0,\pi_1:Y'\to Y$ for forgetting and quotienting by the new subgroup, respectively. They transport the complete $32p^3$ markings. For the two lower endpoint functions $j_0,j_f$ use
$$
 \Theta'=\sum_{a,b\in A}\chi(a)\psi(b)
         \{\pi_0^*j_0-j_a,\ \pi_1^*j_f-j_b\}.
$$
At the two components of the Deligne–Rapoport $q$ fiber the two degeneracy maps are respectively $(1,\mathrm{Fr})$ and $(\mathrm{Fr},1)$ in their usual identifications with $Y$ over $\overline{\mathbf F}_q$. The fixed images of the $j_a$ lie in $k=\mathbf F_{q^2}$. Each endpoint function is a unit at a generic vertical valuation, so the generic multiplicative specialization of its Milnor symbol exists. With $i_0,i_1$ denoting the two generic branches and $\Theta_{\lambda,\nu}$ the corresponding lower two-character symbol we have
$$
  i_0^*\Theta'=q\psi(C)\,\overline\Theta_{\gamma\psi,\psi^{-1}},
  \qquad
  i_1^*\Theta'=q\chi(C)\,\overline\Theta_{\gamma\psi^{-1},\psi}.
                                                               \tag{1}
$$
For example the second function on the first component is $(j_f-\bar j_{C/b})^q$, hence the factor $q$ and the substitution of $C/b$ for $b$. The other component works on the first function. These are genuine identities in the Milnor group of the component function field, with fixed character coefficients. The factors $\chi(C)$ and $\psi(C)$ agree. The two lower systems differ by simultaneous conjugation of both finite characters, and their original characteristic-zero $p$-valuation coefficients satisfy $u_{\psi^{-1}}=u_\psi$ by the displayed formula of the lower result. Equation (1) does not interchange primes of specialization on a characteristic-zero divisor.

### All characteristic-zero boundary points above the new edge

For each horizontal tame symbol on the geometric generic curve let its coefficient be its $q$-adic valuation, normalized by $v_q(q)=1$, and call the resulting rational divisor $V_q(\Theta')$. Both pole terms at the cusps cancel by the two character sums. A noncuspidal tame point has at least one of the two extreme endpoint curves maximal. Both cannot be maximal because $q$ is inert in $D$. From the maximal end all the $2,p$ edges commute with the new edge. If the $2,p$ path fails to be horizontal, its last curve before the $q$ quotient has an order of conductor $2^i p^l>1$. Reducing the subsequent $q$ quotient gives the Frobenius of that curve. The fixed separation imposed above then makes its difference from every maximal $j_b$ a unit. This also proves vanishing on nonhorizontal paths run backwards from a maximal terminal end.

Write a horizontal lower label as $z=(a,\delta,\epsilon)$, with endpoint label $aL^\delta P^{3\epsilon}$ and directed signs $\delta,\epsilon\in\{1,-1\}$. Adding the $q$ edge gives exactly $q+1$ descendants, all with local CM conductor $q$ and residue equal to the Frobenius of the maximal marked parent. For the sole maximal $j$ value with that same residue, each difference has valuation $1/(q+1)$. Indeed the $q$-adic formal group has height two with unramified quadratic CM. A conductor-$q$ lift has a formal modulus which is a uniformizer in the totally ramified extension of degree $q+1$, whereas a maximal lift is unramified. At a nonbranch point the $j$ parameter is an integral change of deformation coordinate. Replacing the maximal lift by another unramified lift of that same residue preserves the valuation. See [J.-K. Yu, §6, p. 302, the height-two case of Gross's Proposition 5.3](https://www.numdam.org/article/CM_1995__96_3_293_0.pdf#page=11). Prime-to-$q$ full markings are étale here.

Define complete lower divisors $A_0=\sum_z A_z[z]$ and $B_0=\sum_z B_z[z]$ with
$$
 A_z=\psi(C)\gamma(a)\psi(L)^{-\delta} y^{-3\epsilon},
 \qquad B_z=\chi(C)\gamma(a)\psi(L)^\delta y^{3\epsilon}.
$$
Starting from a maximal initial end, only $b=C/(aL^\delta P^{3\epsilon})$ contributes. The first function has a simple zero and its tame coefficient is $-A_z/(q+1)$. All $q+1$ children go to $z$ under $\pi_0$. Starting from a maximal terminal end, index the lower horizontal path at the quotient by the new $q$ subgroup by $(a,\delta,\epsilon)$. The initial maximal comparison label is $C/a$. The second function has its simple zero, changing the sign, and the $q+1$ initial frames after forgetting map to the true divisor $T_q[z]$. This includes each cyclic neighbor with its actual multiplicity. Therefore
$$
             \pi_{0*}V_q(\Theta')=-A_0+\frac{T_q B_0}{q+1}.
                                                               \tag{2}
$$
This is an equality of characteristic-zero divisors with rational character coefficients evaluated at the fixed $q$ place. The cusp cancellation and the preceding nonhorizontal test encompass the entire horizontal boundary.

### The lower integral unit and its specialization

Apply $(1-c)e_+S_{\mathbf Z}$ on the lower curve, where conjugation moves the geometric labels and acts linearly on the fixed character coefficients. Positive reversal of the three $p$ edges sends $a$ to $aP^{3\epsilon}$, so the scalar it introduces in either divisor is $b_y=(y^3+y^{-3})/2=-1/2$. Conjugation exchanges the two $32$ directions. Consequently the coefficient multiplying $M$ is $-\psi(C)b_y(\psi(L)-\psi(L)^{-1})$ for $A_0$ and the opposite for $B_0$. This uses $\chi(C)=\psi(C)$ and the original normalization of $D_*$, whose $e_+$ coefficient at $z$ is $\delta\gamma(a)$. The operators commute with the good $T_q$. Set $c_q=\psi(C)b_y(\psi(L)-\psi(L)^{-1})$, a $p$-unit for our $p>3$. Then (2) gives
$$
      (1-c)e_+S_{\mathbf Z}\pi_{0*}V_q(\Theta')
                    =c_q\left(1+\frac{T_q}{q+1}\right)M .     \tag{3}
$$

The geometric calculation (3) has the actual denominator $q+1$. On the completed Jacobian one has $v_p(q+1)=j$ and $T_q=p^{2j}R_q$ in the integral good Hecke order, hence $T_q/(q+1)\in p^j\mathbb T_{\mathbf Z_p}$. The right hand side of (3) therefore determines the explicit integral Jacobian lift $c_q(1+T_q/(q+1))[M]$, with reduction modulo $p$ equal to $c_q[M]$. More formally multiply (3) first by $q+1$, take its image in the Jacobian, and use the displayed integral endomorphism to specify this lift; a rational divisor class alone would not specify its $p$-primary torsion.

At the smooth lower $q$ fiber, Frobenius acts on the true signed $M$ by $-1$. All its marked parents are supersingular and have $T_q[z]$ specializing to $(q+1)[\mathrm{Fr}_q z]$. After multiplication of (3) by $q+1$, its integral divisor right hand side thus specializes to zero **as a divisor**. In contrast, in the $p$-completion of $J(k)$ the specialization of the explicit integral lift equals $c_q[\bar M]$, since $J(k)[p^\infty]=J[p^j]$. This gives the entire possible torsion difference upon dividing the two steps in the opposite order. Pairing its first Kummer with the original complementary tester recovers the same genus coefficient. The branching unit in (3), and the equality in (1) on component function fields, do not establish that this particular Jacobian torsion difference is nonzero.
