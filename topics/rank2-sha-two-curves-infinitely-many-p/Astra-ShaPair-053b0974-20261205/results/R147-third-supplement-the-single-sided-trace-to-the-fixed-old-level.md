# The single-sided modular trace at the auxiliary prime

Let $Q\equiv1\bmod8$ be a prime different from $137$, $M=8768$ and $\pi,\bar\pi$ the two primary Gaussian generators with $\bar\pi$ defining the chosen reduction. Use the characters and the fixed projection $\mathcal P$ of the [completed Hecke form](R147-supplement-the-completed-two-column-ray-and-the-full-hecke-form.md). On coefficients in $L=\mathbf Q(\zeta_{17})$ write $\operatorname{tr}$ for the trace extended by $\mathbf Q(i)[G_Q]$-linearity, where $G_Q=\mathbf F_Q^\times/\mu_4$. Set
$$
 A=K(\eta_1F,\eta_2S),\qquad B=K(\eta_1S,\eta_2F),\qquad
 C=K(\eta_1\Psi,\eta_2\Psi),\qquad K_0=K(\eta_1,\eta_2),
$$
and
$$
 \kappa=\eta_1(\pi)\eta_2(\bar\pi),\qquad
 \kappa'=\eta_1(\bar\pi)\eta_2(\pi).
$$
Here $\beta=\beta_{\rm Re}+i\beta_{\rm Im}$, $H'_Q=\sum_x\Phi(x)[x^2]$ and $\operatorname{tr}(\beta K_0)=0$. Let $\xi_2$ be the unique quadratic character of $G_Q$. The trace $\mathscr T$ below is the **sum** from $\Gamma_0(MQ)$ to $\Gamma_0(M)$ with the old nebentypus $\chi_{137}$. Then
$$
 \boxed{\quad
 \mathcal P\mathscr T\,\operatorname{tr}(\beta\kappa A)
 =H'_Q\,\mathcal P f_\Pi+
 4\sum_{g\in G_Q}(1+\xi_2(g))[g]\;
      \mathcal P\operatorname{tr}(\beta\kappa K_0).
 \quad} \tag{1}
$$
In particular the first Fourier coefficient of this fixed-level trace is $H'_Q$ itself. Its entire first angular moment for every odd $m\mid |G_Q|$ and every $j:G_Q\to\mathbf Z/m$ is
$$
 \mathcal P\mathscr T\,\operatorname{tr}\bigl(\beta\kappa\, j(A)\bigr)
       =j(H'_Q)\,\mathcal P f_\Pi . \tag{2}
$$
The notation for $j$ means the additive evaluation $[g]\mapsto j(g)$ applied coefficientwise. The two coordinates of the scalar in (2) are the original first moments. This formula also applies when $17\mid m$: from the integer vectors of the fixed theta pair one has $\operatorname{tr}(\beta_j\zeta_{17}^a)=a_{j,a}/2$. Multiplication by $\kappa\in\mu_{34}$ permutes these values up to sign. Thus one first takes the half-integral trace on the cyclotomic lattice and then reduces the result, with $2$ invertible modulo $m$. There is no division by the degree of the modular trace or the order of the angular group.

## The missing column as an entire series

Before taking any trace or applying $\mathcal P$, the following identities hold in the group-ring series:
$$
 U_Q(A-C)=\kappa A,\qquad U_Q(B-C)=\kappa' B. \tag{3}
$$
For the first placement of $K$ write the two Gaussian coordinates of a summand as $a,b$ with $b$ already multiplied by $2$; its norm is $Na+Nb$. This incorporates the scalar $\gamma(2)$ at the same time as the dilation by $4$. For the other placement use $2a,b$, including $\alpha(2)$. At an index $Qn$ the determinant of the resulting two-column matrix vanishes modulo $\bar\pi$. When both columns have two nonzero entries their squared angular labels agree. Thus the first difference in (3) is supported exactly where the first column $(a,-\bar b)$ has both entries nonzero and the second column $(b,\bar a)$ is zero. Indeed if either entry of the second column vanishes, rank at most one forces both to vanish. Divide $a$ by $\pi$ and $b$ by $\bar\pi$. This is a bijection to the Gaussian summands of the first chart of norm $n$, including when $Q\mid n$. Gaussian units preserve all summands and all labels. Its old multiplier is $\kappa$; the dyadic restriction and the $\chi_8$ phase are preserved since $\chi_8(Q)=1$. The first angular label $a^2/\bar b^2$ is unchanged. The opposite division gives the second identity. In particular the completed form before projection can also be written
$$
 U_Q(A+B-C)=\kappa A+U_Q B. \tag{4}
$$

## The prime-level trace

Use the determinant-normalized slash and a representative
$$
 w=\begin{pmatrix}Qa&b\\MQc&Qd\end{pmatrix},\qquad
 \det w=Q,\qquad a\equiv1\bmod M,\quad b\equiv1\bmod Q,
$$
and write $Wg=g|w$. At weight two and for the total product with trivial $Q$-part of the nebentypus one has
$$
 \mathscr T g=g+U_Q Wg . \tag{5}
$$
Indeed the identity and $Q^{-1}w\left(\begin{smallmatrix}1&j\\0&Q\end{smallmatrix}\right)$ for $0\le j<Q$ represent the cosets. Their lower-right entries are $Mcj+Qd\equiv1\bmod M$, so the old character gives no extra factor. The weight-two slash of the second matrix contributes $Q^{-1}$, giving exactly $U_Q$ after summation.

Specialize first to a complex character $\xi$ of $G_Q$ with $\xi^2\ne1$. The two $Q$-parts of the weight-one nebentypus are the primitive inverse characters $\xi^2,\xi^{-2}$ of $\mathbf F_Q^\times$. At each Gaussian place there is just one Euler omission in each form. For a primitive such CM form $f$ the partial involution is $\tau(\epsilon_Q)Q^{-1/2}\overline{a_Q(f)}\,f^-$, where the normalized form $f^-$ has the opposite one-sided character: its coefficients away from $Q$ are twisted by $\epsilon_Q^{-1}$, which switches $F$ with $S$. Equality with the normalized form, including at $Q$, follows from the primitive CM characters or newform multiplicity one. The same computation applies with $\chi_8$ present; its $Q$ value is one. The weight-one factors here use their primitive conductors: the old character is ramified at its designated prime over $137$ and the odd-ideal twist $\chi_8\circ N$ is ramified at the prime over $2$ (for instance $1+2i$ has norm $5$). The untwisted factors include the Euler factor at $2$. For the prime-exact-divisor formula with these matrix and Gauss-sum conventions see Atkin and Li, *Inventiones* **48** (1978), 221–243, Theorem 2.1, and Bosman, §6.2, (6.2.1)–(6.2.6) in *Computational Aspects of Modular Forms and Galois Representations*. [Atkin–Li](https://doi.org/10.1007/BF01390245) · [Bosman](https://www.math.u-bordeaux.fr/~jcouveig/publi/book.pdf#page=151).

The two surviving $Q$ Euler roots on the first chart are $\eta_1(\pi)\xi(\pi)^2$ and $\eta_2(\bar\pi)\xi(\pi)^{-2}$. Their product is $\kappa$. The Gauss sums multiply to $Q$ since $\xi^2(-1)=1$. For a dilation $V_lf(z)=f(lz)$ with $l=4$ the partial involution contributes a further $\epsilon_Q(l)^{-1}$: conjugating $w$ by $\operatorname{diag}(l,1)$ changes its upper-right residue to $l$, and left comparison to the normalized matrix on the smaller level has lower-right residue $l^{-1}\bmod Q$, $1$ modulo the old level. Thus the $\xi(2)^{-2}$ in the first dyadic placement becomes $\xi(2)^2$, with the reverse change in the other placement. This proves the identity of actual forms
$$
 WA(\xi)=\kappa^{-1}B(\xi)\quad(\xi^2\ne1). \tag{6}
$$
Together (4)–(6) and the full completed identity prove (1) at these specializations.

## The two exceptional characters

For $\xi^2=1$ the single-sided factors still omit the designated Euler factor. At weight one let $f$ be the old undepleted form, let $u$ be the omitted root, $v$ its other root and $\epsilon$ its old nebentypus. Then $uv=\epsilon(Q)$. The two matrix factorizations $w=\left(\begin{smallmatrix}a&b\\Mc&Qd\end{smallmatrix}\right)\operatorname{diag}(Q,1)$ and $\operatorname{diag}(Q,1)w=Q\left(\begin{smallmatrix}Qa&b\\Mc&d\end{smallmatrix}\right)$ give
$$
 Wf=\sqrt Q V_Q f,\qquad W(V_Q f)=\epsilon(Q)^{-1}f/\sqrt Q,\qquad
 W(f-uV_Q f)=-\frac{f-Qv V_Q f}{v\sqrt Q}.
$$
In these formulas $W$ uses any common old level holding the factors and the prescribed dyadic translates. Its dilation factor at $4$ is now $1$. For the two legs the surviving roots have product $\kappa$. Expanding their product gives
$$
 WA(\xi)-\kappa^{-1}B(\xi)=(Q-1)(V_Q K_0-\kappa^{-1}K_0/Q). \tag{7}
$$
This comparison retains both single-prime deletions regardless of the Euler rule for $\Psi$. Multiply (7) by $\beta\kappa$, take $\operatorname{tr}$, apply $U_Q$ and use $U_QV_Q=1$ and $\operatorname{tr}(\beta K_0)=0$. The remaining correction is $(Q-1)\operatorname{tr}(\beta\kappa K_0)$ at each exceptional specialization. Fourier inversion, $|G_Q|=(Q-1)/4$, gives exactly the integral old correction in (1). Its first Fourier coefficient is zero because each product defining $K_0$ starts in degree at least five. Finally summing $j$ over $g$ and $g^{-1}$ with the even weight $1+\xi_2(g)$ gives zero for odd $m$. This proves (2).

In particular the pairing with the fixed old test vector $\mathcal P f_\Pi$ gives $j(H'_Q)$ times the squared Petersson norm of that vector, with the trace and the old progression projection as in (2). The Fourier-series identity fixes the linear scalar, including its sign. Computing this first-order scalar independently from a marked arithmetic class remains the open comparison.

## Verification and scope

The root and the designated global reviewer checked the full trace normalization, both unramified exceptional characters, the Gauss product and every dyadic phase. The analytic matrix formula used above was checked in Bas Edixhoven and Jean-Marc Couveignes (eds.), *Computational Aspects of Modular Forms and Galois Representations*, Johan Bosman's §6.2, Theorems 6.2.4 and 6.2.6, printed pp. 138–139 ([author-hosted text](https://www.math.u-bordeaux.fr/~jcouveig/publi/book.pdf)). This is an identity of the original Fourier series and the unnormalized trace. It supplies no independent nonzero value of the varying study-prime scalar.

