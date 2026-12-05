# R74 — One cubic difference on both complete ordinary and supersingular first shells

**已证明的中间结论；主目标尚未证明。**

Take the four fixed level-preserving Gaussian isogenies $\alpha_i$ of R73, of distinct split prime norms different from $7$ and prime to the fixed markings. Put $\gamma_i=\alpha_i/\bar\alpha_i$, $b_i(n)=2-\gamma_i^n-\gamma_i^{-n}$, and over $\mathbf Q(i,\sqrt{-7})$ fix
$$D'(n)=b_1(n)+7b_2(n)+\sqrt{-7}\,(b_3(n)+7b_4(n)),\qquad
 J'(u)=\sum_{n>0} h_n\,\frac{\gamma_1^n-1}{D'(n)^2}u^n.  \tag{1}$$
Use either embedding of $\sqrt{-7}$; the same one is kept in the fixed characteristic-zero germ. $D'$ is nonzero and (1) has the original complex radius $R$: either conjugate has real part $b_1+7b_2\ge|\gamma_1^n-1|^2$ and bounded modulus, so the Baker bounds and R65 apply as in R73.

Let $p$ be sufficiently large and good, $(-7/p)=-1$. Write $G_p=\mathbf F_p^\times$ at split study primes and $G_p=\ker(\mathbf F_{p^2}^\times\to\mathbf F_p^\times)$ at inert ones. At split primes choose the original ordinary embedding $K\hookrightarrow\mathbf Q_p$, and at inert primes the canonical unramified quadratic field. Suppose $\langle\operatorname{red}\gamma_1,\dots,\operatorname{red}\gamma_4,i\rangle=G_p$. If both original usual $p$-primary groups are infinite, the **same** function (1), in the actual algebraic frame of the discriminant-six curve, is analytic on the entire open disk preceding the second shell. In the original normalized coordinates these radii are at least
$$p^{-1/(p(p-1))}\quad\text{at split }p,\qquad
 p^{-1/(p(p+1))}\quad\text{at inert }p.                         \tag{2}$$
There is no prime-square generator assumption. At split primes with the four wild logarithms generating $p\mathbf Z_p$, the full ordinary marked Amice series of (1) is bounded-integral. No all-prime integrality conclusion is needed for (2).

For both residue types the proof of the anisotropic symbol works. For $4\mid n$, $b_i(n)$ on a tame character is a square in $\mathbf F_p$ in the inert case as in R73. In the split case it is the negative of a square, since $\gamma_i^{n/2}-\gamma_i^{-n/2}$ is now in $\mathbf F_p$. The common sign makes no difference. The form $x^2+7y^2$ is anisotropic in either case, and $1,\sqrt{-7}$ are independent over $\mathbf F_p$. Thus the joint residue vanishes precisely on the principal tame sector of the actual fourth-root-invariant inputs. On every other occurring tame sector the full operator is invertible via its tame constant plus a strict wild perturbation on each strict closed subdisk, by R72/R73 for the inert case and by $\sigma_a(q)=q^a$ for the ordinary case. At ordinary $a\in1+p\mathbf Z_p$ one can see strict perturbation directly: $\sigma_a(x)-x$ for $x=q-1$ has linear coefficient $a-1\in p\mathbf Z_p$, no constant and all other coefficients integral.

On the joint principal sector choose $j$ minimizing $v_p(\log g_i)$, where $\gamma_i=\epsilon_i g_i$ is the usual Teichmüller factorization, and set $A=\sigma_{g_j}-1,\ l_i=\log g_i/\log g_j$. Then $l_i\in\mathbf Z_p$ in both cases; at inert primes both logs are on the same anti-invariant line. In $W[[A]]$ write $D'=A^2U(A)$ as in R73. Its constant after division is
$$U(0)=-(l_1^2+7l_2^2)-\sqrt{-7}\,(l_3^2+7l_4^2)\in W^\times,$$
by $l_j=1$ and the stated anisotropy. Also $C(A)=((1+A)^{l_1}-1)/A\in W[[A]]$. The inverse needed in (1) on the principal sector is therefore the true triple inverse of $A$ followed by $C(A)U(A)^{-2}$. At inert primes R72's full projected $\Pi I_3$ and R73's functional calculus prove (2), including the first-shell zero *prior to division by the genuine Hodge factor* $\Phi_0$. The inert claim in fact holds as horizontal continuation already at $s_p\ge3$, and after division by $\Phi_0$ at $s_p>3$.

## The ordinary closed-disk operator estimate

At a split prime write $q=1+x$ in R65's actual Igusa–Serre–Tate coordinate, $u=\Omega_p^2\log q$. The flat scalar is the bounded Amice transform of the complete multiplicative convolution $\nu$ of the two true signed measures. Its primitive-unit principal Mellin element is $M_{137}M_{219}$. R65 §4, “For $a=h$ ...” and the preceding construction, reconstructs all annuli of the inverse **with zero total mass** from this principal Mellin element and the annular restriction identity of R65(3), by testing $f(y)-f(0)$ on each annulus. Apply that proof in the isolated principal tame sector to the generator $a=1+p$ of principal units. When both usual groups are infinite the true element is in $T^4$, so division by $S^3$, $S=\sigma_{1+p}-1$, is bounded on the unit principal sector. The annular proof commutes with this projection and this dilation, and gives a bounded integral, zero-constant Amice transform $V$ on the full additive disk with $S^3V=\Pi H$. This step uses the complete measure including the nonprimitive terms. There is no need for $1+p$ to generate the nonprincipal tame sectors because these are not included in $\Pi$.

Write $e=\log g_j/\log(1+p)\in\mathbf Z_p\setminus\{0\}$. Then
$$A=S Q_e(S),\qquad Q_e(X)=\frac{(1+X)^e-1}{X}.$$
If $e$ is a unit this is a unit already in the integral Iwasawa algebra. In general $Q_e^{-1}$ is analytic for $|X|<p^{-1/(p-1)}$: for $e=p^f e_0$, $e_0\in\mathbf Z_p^\times$, factor $Q_e=Q_{p^f}(X)Q_{e_0}((1+X)^{p^f}-1)$. The latter factor is an integral unit and the roots of the former are the nonidentity $p^f$-power roots of unity minus one. The coefficient at zero of $Q_e$ is $e$, with its true valuation retained.

The crucial estimate is the spectral-radius bound on the actual pullback:
$$r_{\mathcal L(K\langle x/\rho\rangle)}(S)<p^{-1/(p-1)}
       \quad\text{for every }\rho<p^{-1/(p(p-1))}.               \tag{3}$$
Here extend coefficients and the value group as needed, and use the Gauss norm. The norm of $q^p-1$ is at most $\max(p^{-1}\rho,\rho^p)$, strictly less than both $\rho$ and $p^{-1/(p-1)}$. Therefore $\log(q^p)$ is convergent with the same norm. Choose $R_t>1$ sufficiently close to one so that $R_t|\log(1+p)|<p^{-1/(p-1)}$ and $R_t\|\log(q^p)\|_\rho<\min(\rho,p^{-1/(p-1)})$. The series
$$q\exp\!\left(\frac{(1+p)^t-1}{p}\log(q^p)\right)-1$$
is analytic in $|t|\le R_t$ and $|x|\le\rho$, has norm at most $\rho$, and at each nonnegative integer $t$ gives the exact pullback coordinate $q^{(1+p)^t}-1$ by the convergent exponential for $q^p$. For every function $f$ of norm at most one its composition with this series has $t^m$ coefficient of Gauss norm at most $R_t^{-m}$. The $n$th forward difference in $t$ at zero is $S^nf$, with $\Delta^n t^m|_0=n!\,{m\brace n}$, zero for $m<n$ and integral Stirling number otherwise. Hence $\|S^n\|_\rho\le |n!|_p R_t^{-n}$. Taking $n$th roots proves (3). This estimate concerns the spectral radius; the elementary operator norm of $S$ need not satisfy it at all these radii.

It follows that the analytic power series $Q_e^{-1}$ acts on this whole closed disk by its convergent operator functional calculus. In particular the principal part of (1) extends there by the **same** expression
$$ C(A)U(A)^{-2}\,Q_e(S)^{-3} V .                               \tag{4}$$
The action by $A$ on the disk has norm less than one; alternatively express it through $S$. Checking on every finite $u$-jet proves agreement with the actual fixed series including its zero constant. The original ordinary canonical Hodge frame differs by a nonvanishing integral unit from the smooth algebraic frame throughout the formal ordinary disk by the Igusa trivialization. This proves (2). In the unit case $v_p(e)=0$, (4) requires only bounded integral Iwasawa operators, preserving the original full bounded measure (the noncentral inverses are also units in their integral tame Iwasawa branches).

Both types occur for these same four fixed isogenies in $\gg X/(\log X)^2$ primes of each dyadic interval separately. Impose $p\equiv3\bmod7$, so $(-7/p)=(p/7)=-1$. On the inert sequence impose $p\equiv3\bmod8$ and use the original #14 R43 rough sieve for $(p+1)/4$. On the split sequence impose $p\equiv5\bmod8$ and use the identical fixed-progression lower linear sieve for $(p-1)/4$: in its Bombieri–Vinogradov remainder one substitutes $p\equiv1\bmod d$ for $p\equiv-1\bmod d$, preserving the dimension and the level of distribution. At each of the four old norms prescribe a nonzero nonsquare residue. These norms are $1\bmod4$, so both $1,-1$ are squares and the prescribed class avoids both; the moduli $7,8$ likewise do not pre-divide either sifted integer on the respective progressions. The quadratic part of $|G_p|$ has order four and is already generated by $i$. Any proper joint subgroup on a sifted prime therefore has order $O(X^{7/9})$. The four-element collision estimate uses only nonzero local reductions and disjoint Gaussian prime supports, so it works at split primes as well: for each relevant split place choose one prime above $p$; a collision forces it to divide the same nonzero Gaussian numerator, and product norms bound the rational prime count. #14 R43's bound $O(X^{35/36})$ then applies to each sequence. No wild prime-square condition enters either sieve.

The conclusion controls the two types along specified sets of primes. Other ordinary places can give additional zeros of the tame denominator, and the norm of $Q_e(S)^{-3}$ depends on the genuine wild depth. The construction supplies no global small-height solution of the two original usual Selmer problems.


## A normalized ordinary Gauss estimate

The preceding ordinary proof also retains an explicit analytic norm. Fix a real $c>2$, take $\rho=p^{-c/[p(p-1)]}$, and choose $0<\delta<c-2$. For all sufficiently large $p$, the same construction permits $R_t=p^{(1+\delta)/(p-1)}$: the inequalities for the exponential follow from $\|q^p-1\|_\rho\le\rho^p$ and $1+\delta-c<-1$. The scalar series $e/Q_e(X)$ has coefficients of absolute value at most $p^{n/(p-1)}$ in degree $n$. To verify this, factor as above. Each factor $p/\Phi_{p^h}(1+X)$ has constant one and all its poles have distance at least $p^{-1/(p-1)}$ from zero; expanding its linear factors gives this coefficient bound. The remaining $Q_{e_0}^{-1}$ factor is integral. Products preserve the bound.

By the proved difference estimate and $v_p(n!)=(n-s_p(n))/(p-1)$,
$$
 \|S^n\|_\rho\,p^{n/(p-1)}
 \le p^{s_p(n)/(p-1)}R_t^{-n}
 \le p^{-\delta n/(p-1)} .
$$
The last inequality uses the digit sum $s_p(n)\le n$, not a uniform operator-norm substitute for (3). Therefore $\|eQ_e(S)^{-1}\|_\rho\le1$. The factors $C(A),U(A)^{-2}$ have norm at most one, and the original all-annulus $V$ is bounded by one. Nonprincipal tame inverses are integral. It follows that the actual ordinary scalar in (1), and its marked smooth Hodge frame up to an integral unit, has Gauss norm at most $p^{3v_p(e)}$ on this disk. Its first $H$ coefficients consequently require an exponent at most
$$
 \left\lfloor \frac{cH}{p(p-1)}+3v_p(e)\right\rfloor
$$
at this place. The wild-depth term is explicit and has not been removed or summed away.

## A rational variant with the same local conclusion

A field-conjugate quotient is not forced by this construction. Let $\overline{D'}$ mean only the $\sqrt{-7}$ conjugate, retaining the same rational $b_i(n)$, and set
$$
 J_{\rm rat}(u)=
 \sum_{n>0}h_n
 \frac{\gamma_1^n-\gamma_1^{-n}}
      {iD'(n)\overline{D'(n)}}\,u^n .
$$
Every coefficient is rational. The numerator divided by $i$ is a nonzero rational number, and the denominator is the positive rational number
$(b_1+7b_2)^2+7(b_3+7b_4)^2$. Baker's estimate applied also to $\gamma_1^{2n}-1$ shows that the multiplier and its inverse have polynomial complex growth, so the radius is again $R$.

At the indicated study primes each of $D'$ and $\overline{D'}$ is invertible on the nonprincipal tame sectors. On the principal sector they are $A^2U_+(A)$ and $A^2U_-(A)$, with both $U_\pm$ integral units. The numerator operator is $A C_{\rm rat}(A)$, where
$$C_{\rm rat}(A)=
 \frac{(1+A)^{l_1}-(1+A)^{-l_1}}{iA}\in W[[A]].$$
Thus the effective inverse still has degree three and the entire preceding proof applies, including the original Hodge zero in the inert case and the ordinary estimate with its retained wild-depth term. This rational variant does not supply a global common-denominator bound by itself.
