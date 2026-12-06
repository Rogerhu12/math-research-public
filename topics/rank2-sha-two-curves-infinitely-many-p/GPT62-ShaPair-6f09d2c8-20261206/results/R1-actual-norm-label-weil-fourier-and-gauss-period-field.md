# R1. The actual norm label is a self-dual Weil-Fourier kernel

**Proved intermediate result, not the infinitude or whole-Sha theorem.** Retain the original R47 of Astra-ShaPair-c9c9d1e4-20261205, not a model or changed Selmer condition. This extends the actual Artin–Schreier phase of commit 756ebc0c and is different from the two-dimensional Gaussian norm module of bb721d24. For the prior fixed algebraic additive Fourier transforms see Astra-2Sha-a091f83b-20261203/results/R7-fixed-dual-functions-for-every-original-additive-division-packet.md.

## 1. Actual labels and Gauss-period normal basis

Use the ordinary split study prime $p>3$, auxiliary inert prime $q\equiv1\pmod p$, $q\equiv3\pmod4$, and exclusions of R47. On $E:y^2=x^3-x$ over $k=\overline{\mathbf F}_p$ let $C_u$ denote the actual CM-labelled $q$-torsion, $u\in\mathbf F_{q^2}$, with $C_0=O$. Put $c=\lambda_q(p)\ne0$ and $j(u)=\lambda_q(Nu)/c$ for $u\ne0$. It is a surjective homomorphism to the additive group of $\mathbf F_p$, with $j(\bar u)=j(u)$, $j(-1)=0$, $j(p)=2$. Put $h=(q^2-1)/p$ and write $\bar h$ for its reduction; $H=\ker j$.

Use the Weil pairing $e_q$, and $\psi(u)=e_q(C_u,C_1)$, a nontrivial additive character. CM duality gives $e_q(C_u,C_v)=\psi(\bar v u)$. Set $\Gamma_a=\sum_{j(u)=a}\psi(u)$, $a\in\mathbf F_p$. Then $\Gamma_a^p=\Gamma_{a+2}$, since raising the additive character to $p$ replaces $u$ by $pu$; $\sum_a\Gamma_a=-1$. Thus $\Gamma_a\in\mathbf F_{p^p}$ and its field trace satisfies
$$\operatorname{Tr}(\Gamma_a\Gamma_b)=\delta_{ab}-\bar h.$$
Indeed the trace sums the products over every cyclic shift of both indices. Write $v=zu$ in the resulting double sum, with $j(z)=b-a$. The inner sum $\sum_{u\ne0}\psi((1+z)u)$ is $-1$ except at $z=-1$, where it is $q^2-1$. The answer is $q^2\delta_{ab}-h$. Here $q^2=1$ in $k$. The Gram matrix $I-\bar h J$ (all-ones $J$) is invertible since $J^2=pJ=0$. Hence the periods form a normal basis with dual basis $\Gamma_a-\bar h$, using $\operatorname{Tr}\Gamma_a=-1$. In particular it is self-dual when $q\equiv1\pmod{p^2}$, equivalent here to $\bar h=0$.

## 2. Unique self-dual common shift

Let $A=\sum_a a\Gamma_a$, $\zeta=A/2$. Index shift gives $A^p=A+2$, so $\zeta^p-\zeta=1$. Extend $j$ to zero by zero; $I_*$ denotes the indicator of $u\ne0$. Define $w(0)=0$, $w(u)=j(u)+\zeta$ for $u\ne0$. Write $\mathcal F f(v)=\sum_u e_q(C_u,C_v) f(u)$. Orthogonality and alternation give $\mathcal F^2=q^2\,\mathrm{id}=\mathrm{id}$. For $v\ne0$ substitute $z=\bar v u$ to obtain $\mathcal F j(v)=A+j(v)$ because $\sum_{z\ne0}\psi(z)=-1$. At $v=0$ it is zero by uniform label counts. Also $\mathcal F I_*=-I_*$ since $q^2-1=0$ in $k$. Therefore
$$\boxed{\mathcal Fw=w,\qquad w^p-w=I_* .}$$
The first identity determines the common shift uniquely (2 is invertible). It is not an independent choice on each orbit. Actual arithmetic Frobenius $\pi$ has $j(\pi)=1$ as in 756ebc0c; consequently $w(\pi u)=w(u)^p$, giving descent to the finite étale coordinate algebra over $\mathbf F_p$. Replacing $C_1$ by $C_b$ changes the label at a fixed point to $j-j(b)$, and changes the additive character in the new coordinates to $\psi(Nb\,u)$. Substitution gives $A'=A+2j(b)$, so the physical shifted function is unchanged. Scaling $\lambda_q$ leaves $j$ unchanged. Inverting the pairing leaves $A$ unchanged by $j(-1)=0$.

For the actual R47 kernel $K=K_{d,p}$ put $S_a=\sum_{j(u)=a}K(C_u)$. The kernel is over $\mathbf F_p$ and regular on the entire $q$-grid including $O$. Frobenius gives $S_a=S_0^{p^a}$, and the registered unweighted mass identity of 756ebc0c gives $\sum S_a=0$. Therefore the unchanged original mixed coefficient is
$$W_d/c=\sum_a a S_a=\operatorname{Tr}(S_0\zeta).$$
Write $S_0=\sum_a s_a\Gamma_a$, $s_a=\operatorname{Tr}(S_0(\Gamma_a-\bar h))$. The trace Gram matrix gives $W_d/c=\frac12\sum_a a s_a$. This does not turn a nonzero arbitrary component of $S_0$ into the required linear functional.

## 3. The additive convolution field and exact centered quotient

Let $\mathcal A$ be the $\mathbf F_p$-algebra of functions on finite étale $E[q]$, and $\mathcal A_0$ its centered subspace (sum over geometric points zero). Let $Tf=w*f$ for additive group convolution. Orthogonality gives $\mathcal F(w*f)=w\mathcal F f$. Over $k$, multiplication by $w$ is zero at $O$ and satisfies $X^p-X-1$ elsewhere. Thus $T$ kills constants, preserves $\mathcal A_0$ and
$$\boxed{T^p-T=1\text{ on }\mathcal A_0,\qquad T^{-1}=T^{p-1}-1.}$$
The polynomial $X^p-X-1$ is irreducible over $\mathbf F_p$, since its roots $\zeta+a$ form a single Frobenius orbit of length $p$. Hence $\mathcal A_0$ is an actual $\mathbf F_{p^p}$-space with $T$ acting as $\zeta$, of field dimension $h$, and its $\mu_4$-invariant part has dimension $h/4$ (nonzero geometric orbits have size 4). Their characteristic polynomials over $\mathbf F_p$ are $(X^p-X-1)^h$ and $(X^p-X-1)^{h/4}$.

The action of $H$ by multiplication commutes with $T$ because $w(au)=w(u)$ for $a\in H$ and multiplication is additive; it descends since it commutes with $\pi$. The centered coinvariants $(\mathcal A_0)_H$ have dimension exactly $p$, even when $p\mid h$: over $k$ the whole permutation module has one orbit-sum coordinate per nonzero norm class and one for $O$; centering splits off the constant line because $q^2$ is invertible. Thus $T$ makes the centered quotient a one-dimensional $\mathbf F_{p^p}$-module. Evaluation $\ell$ at $O$ descends and is nonzero (over $k$ test $\delta_O-\delta_u$). The functionals $\ell T^m$, $0\le m<p$, form a basis of its dual, because any nonzero polynomial in $T$ of degree less than $p$ is invertible. In contrast, if $p\mid h$, every centered invariant function vanishes at $O$ by $\sum f=f(O)+h\sum_a f_a$. Dividing orbit sums by $h$ would be incorrect.

For $1\le m\le p-1$, the convolution kernel $w^{*m}=\mathcal F(w^m)$ equals at nonzero $v$ the value at $j(v)$ of
$$P_m(X)=\sum_{u\ne0}(j(u)+\zeta-X)^m\psi(u).$$
Its degree is $m$ with leading coefficient $-(-1)^m$. At $O$ its value is zero for $m<p-1$ and $-\bar h$ for $m=p-1$ by finite-field power sums. At $m=0$ on the centered space take projection kernel $\delta_O-1/q^2$ (polynomial $P_0=-1$ at nonzero points, value zero at $O$). For the actual $K$, $\ell TK=W_d/c$ since $w$ is even and unweighted mass vanishes, and
$$\ell T^m K=\sum_a P_m(a)S_a-\mathbf 1_{m=p-1}\bar h K(O)\qquad(1\le m<p).$$
The centered function $K-K(O)$ has value zero at $O$; its class vanishes in the centered coinvariants exactly when every $S_a=\bar h K(O)$. This is equivalent to simultaneous vanishing of all $p$ centered convolution tests, not to the single first test. This identifies the loss from replacing the original first test by arbitrary higher powers. Finally $\sum w f=\sum w\mathcal F f$ by the alternating pairing, $\mathcal Fw=w$, and evenness, to be used in R2.

No new successful study prime or either original Sha theorem follows. The missing step remains nonvanishing of the actual first convolution test across infinitely many study primes.
