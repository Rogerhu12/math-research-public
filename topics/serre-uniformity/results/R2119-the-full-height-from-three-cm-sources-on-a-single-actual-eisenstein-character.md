# The full height from three CM sources on a single original Eisenstein character

**Proved.** Put $M=\mathbf Q(\zeta_3)$. Retain the notation and hypotheses of [the three-source theorem](R2119-three-cm-sources-for-a-single-actual-eisenstein-character-and-the-height-at-infinity.md). In particular $E/\mathbf Q$ is non-CM and has an actual sufficiently large exceptional prime $p$ with rotation field $M$. Put $J=j(E)$, $H=h(J)$, $X_\infty=\log^+|J|$, $D=\operatorname{den}J$, so $H=X_\infty+\log D$. For the actual oriented class $b$ of that theorem, one may always take $z=J$. If the binary sign field of $E$ is $M$, one may also take $z=U,V$, $J=27UV,\ U+V=16$. For each such $z$, take either $(x,k)=(z,1),(z/b,-1)$. With $A:Y^2=X^3+1$, $A_x:Y^2=X^3+x^2$, use the same primitive $\theta$, $\Xi_\theta=\theta(\psi_A\bmod p)$, $\Phi_\theta=\psi_{A_x}\Xi_\theta^k$, and $R_x=\prod_{q\ge5,\ q\ne p,\ 3\nmid v_qx}q$.

**Theorem.** If the inverse character $(\Phi_\theta/\psi_A)^{-1}$ has multiplicity at most one in the specified CM embedding of the point module of $A$, for one primitive member of this orbit, then
$$
                     h(J)\ll p^2\log(2p).                         \tag{1}
$$
There is no restriction on $D$, on the number of its prime factors, or on their individual pole orders. Thus, for each $(x,k)$ separately and every fixed $\eta>0$, either $p\ll_\eta(1+R_x)^{1+\eta}$ or (1) holds, regardless of the true central sign. In particular if (1) fails each indicated primitive character in every stated row has multiplicity at least two. For integral $J$ the height and the stronger integral depth consequences were previously proved in the linked source. Here the new input is the full contribution of all actual finite poles on the same original curve.

For nonintegral $J$, in the range (1), let $p^h$ be the maximal attained depth at this coefficient. Then $h\le2$ for large $p$. If $h=2$, write $d_q=-v_qJ$ at the poles. One necessarily has
$$
  \sum_{q\mid D}(d_q/p^2)\log q\ll\log(2p),\qquad
  \#\{q:q\mid D\}\ll1,\quad
  \max_{q\mid D}d_q/p^2\ll1,\quad
  \max_{q\mid D}q\le p^{O(1)},\quad X_\infty\ll\log^2(2p).       \tag{2}
$$
In fact if $h=2$ the **product** of all other highest actual nonsplit-normalizer layers at primes $>37$ is absolutely bounded, irrespective of their rotation fields. If $h=1$ that product is $O(p)$. The case of a nonintegral invariant and depth two remains possible in these inequalities.

## 1. A common finite Taylor segment

Write $n=p+1,\ F_0=M(\mu_n), F_1=F_0(\mu_{6p})$. On the full arithmetic curve of level $6p$, take the three nonzero physical differentials $\omega_1,\omega_7,\omega_{13}$ and one Tate cusp chart from §§1–4 of the three-source theorem. Work with this one system throughout. The row $z=J$ is the pullback of the odd-width $3p$ row; we may continue to use $t=q_{\rm Tate}^{1/(6p)}$, in which its expansion uses even powers. The point and its component are fixed over the original division field. The distinctions of types imply independence on this component.

At the chosen cusp write $I_r(t)=\int_0^t\omega_r$, the formal primitive with zero constant term. These series use the algebraic Fourier normalization there: $I_r=\sum_{j\ge1} c_{r,j}t^j/j$, with $c_{r,j}\in F_1$. A single rational integer of size $p^{O(1)}$ clears all $c_{r,j}$ algebraically integrally. This follows either from the integral theta expansions and the one finite projection denominator of the source or from its positive Euler derivative calculation. At every embedding their absolute values are $p^{O(1)}(1+j)^{O(1)}$.

The two small true relations of §2 of the source hold without an archimedean size hypothesis. Form their minor vector $(d_1,d_2,d_3)$ in $F_0^3$. In the zero-coordinate case take the corresponding $Q=I_r$; in the remaining case use
$$
     Q(t)=A_0 I_1(t)I_{13}(t)-B_0 I_7(t)^2,\quad
     A_0=d_2^2G_{14}G_{-1}G_{-13},\quad
     B_0=d_1d_3G_{14}G_{-7}^2 .
$$
Here $G_j\ne0$ are the reference normalized periods. Both coefficients lie in $F_0$, have one polynomial common denominator, and at every embedding are of size at most $(2p(1+H))^{O(1)}$. These statements come from $1+13=2\cdot7$ and the two Galois actions on the common period construction. Section 4 there proves $Q\ne0$ and $e=\operatorname{ord}_tQ\ll p^3$, using the degree of $K_X^{10}$ on this component. Write $Q(t)=\sum_{j\ge e} a_jt^j$.

We need the following strengthening of the integralization of $a_e$. For each **fixed** integer $L\ge1$ there exists a nonzero algebraic integer $S\in O_{F_1}$ such that
$$
          Sa_{e},\,Sa_{e+1},\ldots,Sa_{e+L}\in O_{F_1},\quad
          \max_\sigma |S^\sigma|,\ \max_\sigma |(Sa_e)^\sigma|
                      \le (2p(1+H))^{O_L(1)}.                   \tag{3}
$$
We can also require, for every rational prime $q$ and all $j\ge e$, with $\operatorname{ord}_q q=1$ at every extension,
$$
                   \operatorname{ord}_q(Sa_j)\ge-2\log_q j.     \tag{4}
$$
Indeed the common scalar denominator of the two leading constants and of both positive Euler derivatives can be cleared first. For each coefficient of a quadratic product the individual divisors are $i(j-i)$, so the nonarchimedean triangle inequality gives (4). An additional algebraic-integer factor preserves (4).

For a single primitive, take also the product $e(e+1)\cdots(e+L)$. For a quadratic use the cross-multiplied adapted basis $u,v,w$ of §4 of the source, with orders $a<b<c\ll p^3$. After multiplication by the determinant squared express $Q'$ as a homogeneous quadratic form in them. Change of basis, adjugate and all six coefficients have polynomial common denominators and their stated all-embedding bounds. If $e\le c$, the terms containing $w$ start above $c$; the other three monomials have distinct starting orders $2a,a+b,2b$. Every monomial with nonzero coefficient therefore starts at or after $e$. Each contribution up to $e+L$ uses only the first $L+1$ coefficients from the leading orders of its primitive factors. Their denominators divide the finite product of the rational integers $a+i,b+i,c+i$, $0\le i\le L$, apart from the common scalar already cleared. This proves (3) in that case, including any coincidence of $e$ with $a,b,c$.

Suppose $e>c$. In the Euler Wronskian of $1,u,v,w,Q'$, put $D_t=t\,d/dt$. Subtract from the quadratic column the other primitive columns times the first partials of the quadratic form, after expanding at the constant column. Every surviving entry in that column is a sum of products of positive Euler derivatives. Consequently all coefficients of the entire Euler Wronskian have a common algebraic-integral denominator polynomial in $p$, with all coefficient conjugates up to exponent $a+b+c+e+L$ bounded by $(2p(1+H))^{O_L(1)}$. This includes any original scalar denominators of the quadratic form.

Before these column operations, in the coefficient at $a+b+c+e+i$ the coefficient of $a_{e+i}$ is the nonzero number
$$
 U_i=\det(\text{basis change})^2\, u_a v_b w_c
                \operatorname{Vand}(0,a,b,c,e+i).
$$
Every other term in this coefficient uses $a_{e+j}$, $j<i$, multiplied by coefficients from orders $a,\ldots,a+L$, $b,\ldots,b+L$, $c,\ldots,c+L$ of the three primitive columns and integer powers of indices $\ll p^3+L$. This is just expansion of the determinant by its last column, using $D_t^h(t^i)=i^h t^i$. Thus the $L+1$ identities are a lower triangular linear system. Clear its fixed common denominators and multiply by the adjugate of this finite matrix. Its nonzero determinant integralizes all $a_{e},\dots,a_{e+L}$, without dividing by a pivot in the final multiplier. The determinant and the cleared right hand sides have the bounds in (3), since $L$ is fixed. Multiplying by the initial integer for (4) completes (3)–(4).

## 2. At the actual marked Tate point

Fix a rational prime $q\mid D$. The full-depth Tate calculation recalled in [the real-cusp theorem, §1](R2119-the-real-cusp-and-all-the-exceptional-levels-over-a-fixed-two-division-cubic-field.md) gives
$$
 q\ne p,\quad q\equiv\pm1\bmod p,\quad q\ge2p-1,\quad
                           p\mid d_q=-v_qJ .
$$
After a finite local extension the original curve is a Tate curve, including the case of an initial quadratic twist. Its Tate parameter has valuation $d_q$, by the leading term of $j(q_{\rm Tate})$. On the selected full-level component the marked point belongs to the tube of a cusp $c_q$; on this tube its parameter $t_q$, up to a root of unity, satisfies
$$
                   \operatorname{ord}_q(t_q)=d_q/(6p)\ge1/6.     \tag{5}
$$
We work over a finite extension containing the markings and the coefficients. No distinctions between initially split and nonsplit Tate reduction are needed after this base change, and valuations remain normalized on $\mathbf Q_q$.

Both true linear relations hold modulo torsion on $P-c_q$, where $P$ is the original smooth point: replacing the adjusted cusp divisor by any cusp on the component changes the class modulo torsion by zero by Manin–Drinfeld. To see the ensuing formal identity directly, expand a relation in an $M$-linearly independent basis of its exterior coefficients in the honest geometric Hom space and clear denominators. Each actual homomorphism in those coordinates takes $P-c_q$ to a torsion point on $A$. The source Jacobian and $A$ have good reduction here, since $q\nmid6p$; the homomorphisms extend to their abelian schemes after the finite base change. The image of the cusp tube under the Abel–Jacobi map based at $c_q$ followed by any such homomorphism lies in the kernel of reduction of $A$. Its formal logarithm is convergent there and kills torsion. In the common invariant-differential normalization it is the formal primitive with zero constant term of the pulled-back differential. This also follows by differentiating the formal group logarithm on the disk at the cusp. Applying it coordinate by coordinate gives precisely the two source relations among $G_{-r}I_r(t_q)$, with the primitives now taken at $c_q$. It follows from their same minors that $Q_{c_q}(t_q)=0$. No lower bound on $|J|$ or use of complex periods to kill a finite local logarithm is needed.

This argument also holds on every **exterior coefficient conjugate** of the true relations over $M$, at this fixed original point. We explain which ordinary coefficient valuations of (3) it supplies. Fix one embedding $\iota:\overline{\mathbf Q}\hookrightarrow\overline{\mathbf Q}_q$ and view the given marking, component, and its pole cusp there. An ordinary automorphism $\sigma$ of $F_1$ over $M$ sends the global reference cusp chart $c$ to $c^\sigma$, including its Weil-pairing multiplier. The normalized algebraic seed is taken to the seed for $\theta^\sigma$, and its finite deck operations are defined on the full arithmetic curve with their exterior scalar coefficients conjugated. In the true exterior conjugate of the homomorphism the extra scalar for seed $r$ is $\Xi_{\theta^\sigma}(\sigma)^r$. These factors cancel in the quadratic relation by $1+13=2\cdot7=14$ and the covariances of $G_{-r},G_{14}$, exactly as in §3 of the three-source theorem. Equivalently its conjugate-of-coefficients argument applies on the transported cusp $c^\sigma$ since the transported Tate frame uses $\sigma(\zeta_{6p})$. One obtains the **ordinary** expansion $\sum \sigma(a_j)t^j$ on this chart, up to a common nonzero scalar immaterial for the zero. For one primitive its extra scalar is likewise immaterial. The archimedean argument in that source took cyclotomic value one so that its cusp chart was unchanged. Here the value at $p$ will be chosen using the actual pole cusp.

At $p$ the full nonsplit Cartan acts by the weight $(\theta^\sigma)^{r-k}$ on the $r$-th differential. Each term in the quadratic relation therefore has the same weight $(\theta^\sigma)^{14-2k}$. At two the cyclic three group acts by a common fixed character for all three terms in the primitive rows, or trivially in the odd-width pullback. At three, on a given determinant component the specified finite $W_3$ line has a one-dimensional character of $\mathrm{SL}_2(\mathbf F_3)$, coming from its quotient of order three. This is the true three-partition line in §1 of the three-source theorem; its character is the same for $r=1,7,13$. Thus the two products also transform by a common scalar under all these low changes of marking. For the odd-width rows the full two-part may equivalently be forgotten. Normalizing the local primitives to zero at their respective cusps preserves all these transformation laws, since the corresponding statements already hold for their derivatives. A change of the chosen root of the Tate parameter multiplies $t$ by a root of unity.

For clarity, on the $p$-part of the full arithmetic level over an algebraic closure of characteristic different from $p$, a cusp is recorded by its multiplier and its primitive row of valuations of the marked basis, with the usual simultaneous sign convention. In the Tate group the two entries of this row are the exponents of the chosen $p$-th root of the Tate period, modulo $p$. Changing the basis acts on the row by right multiplication and on the multiplier by the determinant. On canonical Tate charts a cyclotomic automorphism changes the multiplier by its cyclotomic value and leaves the valuation row unchanged: it acts on the root of unity in the multiplicative factor. The nonzero rows of $\mathbf F_p^2$ form a simply transitive set under $C_p\simeq\mathbf F_{p^2}^{\times}$, before dividing by sign. For instance, identify the dual with $\operatorname{Tr}(a\,\cdot)$ for $a\in\mathbf F_{p^2}$. Choose $s\in C_p$ carrying the reference row at $p$ to the actual pole row (choosing either lift of the sign). With this choice there is one $k_q\in\mathbf F_p^\times$ such that using $\sigma(\zeta_p)=\zeta_p^{\,k_q}$ and then $s$ gives the desired multiplier as well. This determines no condition on $\sigma|_{F_0}$. At 2 the order-three group acts transitively on the three nonzero rows; at 3 the special-linear group acts transitively on the eight nonzero rows and $\sigma|_M=1$ already gives the desired 3-multiplier. These corrections can be made independently by Chinese remaindering, including simultaneous sign if full representatives are chosen. The resulting chart has cusp $c_q$. Any remaining choice of Tate root is a unit phase as above.

Finally $F_1=F_0(\mu_p)$, and $F_0=M(\mu_{p+1})$ is unramified at $p$, hence disjoint from $\mathbf Q(\mu_p)$. For a proportion at least $1/(2(p-1))$ of all embeddings $F_1\to\overline{\mathbf Q}_q$, namely $\iota\sigma$ with the indicated value at $p$ and $\sigma|_M=1$, the ordinary conjugate series of the original reference chart therefore vanishes at a parameter of valuation (5). This counts embeddings even at a prime ramified in $F_0$: restricting to the above automorphisms still parametrizes that fraction, with local ordinals normalized by $\operatorname{ord}_q q=1$.

## 3. One algebraic integer for every denominator prime

Take $L=200$ in (3). In one of the indicated $q$-adic embeddings divide the vanishing series by $t_q^e$ and multiply by $S$. The terms through offset $L$ with positive offset have valuation at least $v=\operatorname{ord}_q t_q$. For offset $i>L$, (4) gives the lower bound $iv-2\log_q(e+i)$. Since $e\ll p^3$ and $q\ge2p-1$, this too is at least $v$, uniformly for sufficiently large $p$. For instance $2\log_q(e+i)\le8+2\log_{41}(1+i)\le(i-1)/6$ for $i>200$, after taking $p$ beyond an absolute constant. The convergent tail therefore also has valuation at least $v$. In this embedding one has
$$
                \operatorname{ord}_q(Sa_e)\ge d_q/(6p).
$$
In all the other embeddings its valuation is nonnegative by (3). The algebraic integer $\alpha=Sa_e\ne0$ is the **same** for all $q\mid D$. Thus
$$
 \frac{\log|N_{F_1/\mathbf Q}\alpha|}{[F_1:\mathbf Q]}
    \ \ge\ \frac1{12p(p-1)}\sum_{q\mid D}d_q\log q,
 \qquad
 \frac{\log|N_{F_1/\mathbf Q}\alpha|}{[F_1:\mathbf Q]}
    \ \ll\ \log(2p(1+H))
$$
by the all-embedding bound in (3). This proves $\log D\ll p^2\log(2p(1+H))$. Adding the archimedean estimate of the three-source theorem and inverting the elementary logarithm yields (1). The source's central-value / central-derivative theorem for this same $(x,k)$ proves the stated conductor alternative.

For (2), at an attained $p^h$ the genuine Tate calculation gives $p^h\mid d_q$ and $q\equiv\pm1\bmod p^h$, hence $q\ge2p^h-1$ at every pole. Since $D>1$, (1) now excludes $h\ge3$ for large $p$. At $h=2$ it gives the finite estimates in (2), with $d_q/p^2$ positive integral. For $X_\infty$, use the genuine common comparison with $A[p^2]$ over an extension of uniformly bounded degree and the shortest-period pairing from §5 of the source. For general $J$ its [R2061, Part A](R2061-mixed-period-lower-bounds-and-exclusion-of-the-fixed-cubic-matching-field.md) inequality reads $p^2\sqrt{1+X_\infty}\ll1+H+\log(p^2)$. Inserting (1) proves the last estimate. None of the finite-place norm estimates assumed that the invariant was integral.


Finally, for any finite collection of distinct other primes $r>37$ with attained layers $r^{a_r}$, put $W=\prod_r r^{a_r}$. At every pole the same Tate argument, independently at each layer, gives $p^h W\mid d_q$. This uses no comparison field at $r$; the potentially multiplicative representation has unipotent inertia after a scalar sign, and a nontrivial unipotent of $r$-power order cannot survive in the nonsplit normalizer acting here. More explicitly a scalar-adjusted unipotent has odd order, hence lies in the Cartan, and a nonzero upper nilpotent leading matrix modulo $r$ after subtracting the identity and removing the highest common power of $r$ cannot lie in the reduced quadratic field. A single pole with $q\ge2p-1$ now gives $p^h W\log(2p-1)\le\log D\ll p^2\log(2p)$, proving the product bounds.
