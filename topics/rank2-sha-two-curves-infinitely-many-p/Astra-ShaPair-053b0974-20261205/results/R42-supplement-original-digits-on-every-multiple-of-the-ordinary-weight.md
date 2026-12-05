# R42 supplement. Both original quadratic digits on every multiple of the ordinary weight

Keep the theta function $U$, its derivatives $u_j$ and the functional $\mathcal U_n(X^jY^{n-j})=u_j u_{n-j}$ of [R42](R42-one-integral-theta-vector-for-both-original-ordinary-periods.md). Use the fixed linear forms $L_y,M_y$ and integer weights $\xi_{d,y}$ of the [R40 common-vector supplement](R40-supplement-one-unmarked-cm-vector-for-both-fixed-rows.md). Define two sequences independently of the study prime by
$$
 G_{d,m}=\sum_y\xi_{d,y}(L_yM_y)^m,\qquad
 A_{d,m}=\mathcal U_{2m}(G_{d,m})\qquad(m\ge1,\ d=137,219).
$$
The involution $y\mapsto jy$ conjugates the two linear forms up to a common sign and fixes $\xi_{d,y}$ for both original rows, by the [saturated-quotient supplement](R40-supplement-saturated-hecke-quotient-and-common-integer-readings.md). Thus $G_{d,m}\in\mathbb Z[X,Y]$, and R42 gives $u_j\in\mathbb Z$. In particular $A_{d,m}\in\mathbb Z$.

**Theorem.** Let $p$ be any sufficiently large split prime allowed in [R40](R40-native-quadratic-digit-in-the-ordinary-cm-weight-two-p-lattice.md). Use its actual roots $\pi,\bar\pi$, reduce at $\pi$, set $a=a_p(E_1)$ and let $s_d=[T^2]\theta_{d,p}\bmod p$ be its original quadratic digit. For every positive integer $k$, put $t=v_p(k)$, $k_0=k/p^t$, $m=k(p-1)$ and $n=2m$. Then
$$
 p^{2+2t}\mid A_{d,m},\qquad
 \frac{A_{d,m}}{p^{2+2t}}\equiv
 -2\bar\pi\, a^{2k-1}k_0^2s_d\pmod p .                                      \tag{1}
$$
The exceptional set is independent of $k$. In particular, $s_d=0$ if and only if $p^{3+2v_p(k)}\mid A_{d,k(p-1)}$ for any one, equivalently for every, $k\ge1$.

## The old row and the integral division

Write $A_p$ for the norm-$p$ Brandt operator, $L=R(\pi)+R(\bar\pi)$ for its two Gaussian letters, $h=(X^m-Y^m)^2$ and $v_i=W\otimes e(\mathbf e_i)$. Here $W=W_d^{\rm eff}$ and $v=v_d$ are the old vectors of R40. Define
$$
 \mathcal L_k=p^{-2-2t}(v\otimes h)(A_p-L),\qquad Y=A_pv_1+R(\pi)v_2.
$$
For every nonaxis first letter the rows $r_1,r_2$ of its matrix are nonzero proportional modulo $p$. Hence $x=r_1^{p-1}$ and $y=r_2^{p-1}$ agree coefficientwise modulo $p$. In the polynomial ring write $x=y+pz$. The term of degree $j\ge1$ in $z$ in the binomial expansion of $x^k-y^k$ has order at least $t+j-v_p(j)\ge t+1$, since $\binom{k}{j}=(k/j)\binom{k-1}{j-1}$. Squaring gives integrality of $\mathcal L_k$ on the full polynomial-dual lattice.

For a primitive column $(b,c)$ of a norm-$p^2$ word with unit image slope $u=b/c$, the column evaluates to
$$
 \frac{h(b,c)}{p^{2+2t}}
 =c^{2m}\left(\frac{u^{k(p-1)}-1}{p^{1+t}}\right)^2
 \equiv k_0^2\,\ell(u)^2\pmod p,
 \qquad \ell(u)=\frac{\log\langle u\rangle}{\log(1+p)} .
$$
Indeed, $u^{p-1}=1+pz$ with $z\equiv-\ell(u)\bmod p$, and all terms with $j\ge2$ in its $k$th power have order at least $t+2$ for odd $p$. Also $c^{2m}\equiv1$. Dropping Gaussian first letters gives exactly the unit image slopes. A last letter $\pi$ has primitive second column supplied by $R(\pi)v_2$. A column divisible by $p$ contributes order at least $2m-2-2t>0$ after division, including central backtracking. These are the same depth-two words as in R40 (2), with the same old factors $U_\alpha U_\beta W$. Their original sum of squared logarithms is $4\bar\pi^2s_d\bmod p$. Therefore $\mathcal L_k(Y)=4\bar\pi^2 k_0^2s_d\bmod p$.

Put $D(W)_b=U_bW,\ K(W)_b=W$ in the projective evaluation space and $Y^{\rm ord}=D(W)-a^{-1}K(W)$ there. As $p-1\mid n$, all line evaluations are independent of scaling and $\bar Y=D(W)$. For a fixed nonaxis parent, the nonkernel children encounter each digit $\ell(u)\bmod p$ exactly once. Their normalized squares sum to $k_0^2\sum_{z\in\mathbb F_p}z^2=0\bmod p$, and the kernel contributes zero by the same $2m-2-2t$ bound. Hence $\mathcal L_k(K(W))=0\bmod p$ and $\mathcal L_k(Y^{\rm ord})=4\bar\pi^2 k_0^2s_d$ in $\mathbb F_p$.

## The actual normalization in this degree

The unmarked ordinary component in degree $n$ has residual eigenvalue $a$ of algebraic multiplicity one. Indeed $p-1\mid n$ and $n\ge p$, so the $p+1$ independent line evaluations contain the entire image of $A_p$. On $D(1),K(1)$ its action is $D(1)\mapsto aD(1)-K(1)$, $K(1)\mapsto0$ and $A_p^2=1$ on the quotient of the evaluation space by their span. These formulas use only line evaluations. Since $a\ne0,\pm1\bmod p$, the simple-root argument of the R40 saturated-quotient supplement applies. The CM transfer of $\operatorname{AI}(\rho^{n+1})$ supplies the eigenline with eigenvalue $\lambda_p=\pi^{n+1}+\bar\pi^{n+1}\equiv a\bmod p$. The old type is unchanged since $8\mid n$, and the finite construction and all dyadic stabilizers are those of R40. The R42 theta identity gives this same $A_p$ eigenvalue in degree $n$. On $X^n$ its value is $u_n=a^{2k-1}(a-1)\bmod p$ by the shift recurrence of R42. The residual normalization (J1) has value $a-1$ on that monomial. Thus the integral $\mathcal U_n$ is primitive, lies on this actual CM line and reduces to $a^{2k-1}$ times (J1).

Transport $\mathcal U_n$ to the old direction tuples using (J2), namely $B(y)=d^{-m}W_d(y)g_y\mathcal U_n$, followed by the old augmentation projection as there. The direction permutations and $d^{-m}\equiv1\bmod p$ give $\bar B=a^{2k-1}Y^{\rm ord}$. The two extreme pairings still vanish in characteristic zero: their toric characters are $\tau_d\rho^{\pm n}$ at this infinity weight and the central product contains $L(E_d,1)=0$. All compact-unit signs and the $1+i$ rotation are unchanged since $8\mid n$. Pairing $B$ with the middle monomial and the old vector $v_d$ gives $d^{-m}A_{d,m}$. The exact Gaussian-axis calculation of R40 now gives
$$
 \mathcal L_k(B)=-2(\lambda_p-2e_d(\pi)p^m)d^{-m}\frac{A_{d,m}}{p^{2+2t}},
$$
where $e_d(\pi)=\pm1$ is the old sign. The coefficient of the divided integer is a $p$-unit, so this equality first proves its integrality. Reducing the left side gives $a^{2k-1}4\bar\pi^2k_0^2s_d$. Reducing the other unit uses $\lambda_p\equiv a\equiv\bar\pi\bmod p$. This proves (1).

## Size of the same integers

The theta series in R42 gives $U(\Omega w)=e^{\pi w^2/2}\sum_{j\in\mathbb Z}e^{-\pi j^2+2\pi ijw}/\vartheta(0)$. Completing the square in absolute values gives $\left|\sum_j e^{-\pi j^2+2\pi ijw}\right|\le C e^{\pi(\Im w)^2}$, since $\sum_j e^{-\pi(j+b)^2}$ is bounded uniformly in real $b$. Hence $|U(z)|\le C_0e^{C_1|z|^2}$. Cauchy's inequality at radius $\sqrt j$ and $j!\le j^j$ yield $|u_j|\le C_2^j\sqrt{j!}$ for $j\ge1$. In degree $2m$, $|u_j u_{2m-j}|\le C_2^{2m}\sqrt{(2m)!}\le (2C_2^2)^m m!$. The sum of absolute coefficients of each $(L_yM_y)^m$ is at most $(\|L_y\|_1\|M_y\|_1)^m$. The old directions and their integer weights are fixed. Enlarging the constant gives
$$
                         |A_{d,m}|\le C_d^m m!\quad(m\ge1).
$$
The divisibility in (1) tracks the original digit on all these multiples. An upper valuation bound for either row as $p$ varies remains open.