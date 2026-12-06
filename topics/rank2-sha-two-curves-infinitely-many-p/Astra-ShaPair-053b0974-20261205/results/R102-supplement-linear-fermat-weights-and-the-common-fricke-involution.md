# The genuine first supersingular coefficient is linear in Fermat quotients

Fix either $d=137,219$, the Néron real periods of $E_d:y^2=x^3-d^2x$, and the plus modular symbols $s_d(r)=[r]^+_d$ of R102. Rational periods differing by fixed constants merely multiply the corresponding row. Let $p\equiv3\bmod4$ be sufficiently large to avoid both conductors and all fixed symbol denominators. Put $m=p^2,\ \kappa=1+p$. For a residue $x\in(\mathbf Z/m)^\times$ let $J(x)\in\mathbf F_p$ be the exponent of $x/\omega(x)$ to the base $\kappa$. Write $a_d=[T^2]L^+_d(T)$ with the R102 convention. For $1\le b<p$, put
$$
 s_{b,t}=s_d((b+pt)/p^2),\quad
 L_j(b)=\sum_{t=0}^{p-1}t^j s_{b,t},\quad
 q_p(b)=(b^{p-1}-1)/p .
$$
Then $L_0(b)=0$ over $\mathbf Q$ for every $b$, and
$$
 \sum_b L_1(b)/b=0,\qquad
 -2a_d=\sum_{b=1}^{p-1}\left(\frac{L_2(b)}{b^2}
             -2q_p(b)\frac{L_1(b)}b\right) \quad\text{in }\mathbf F_p. \tag{1}
$$
In particular the two linear expressions in (1) give the two actual coordinates of the R102 test $H_p\bmod p$, after multiplication by $-1/2$.

Indeed the good Hecke operator on integrals gives $L_0(b)=a_p(E_d)s_d(b/p)-s_d(b)$: among the $p+1$ branches at $b/p$, the remaining branch sends it to $b$. Both terms vanish since $a_p(E_d)=0$ and $s_d(b)=s_d(0)=0$ by the original rank-two central value. With $\theta_d$ as in R102, $\theta_d(1+T)+L^+_d(T)$ vanishes at $T=\zeta_p-1$ and is divisible by $\Phi_p(1+T)$ over $\mathbf Z_p[[T]]$ by Weierstrass division. Modulo $p$ this divisor is $T^{p-1}$. The constant and linear coefficients of $L^+_d$ vanish, by the original rank-two control in R102. Its quadratic coefficient is therefore $-\sum_{b,t}\binom{J(b+pt)}2s_{b,t}$ modulo $p$. The Teichmüller lift of $b$ modulo $p^2$ is $b^p$, so $J(b+pt)=t/b-q_p(b)$. The zero fibre mass removes the constant and $q_p(b)^2$ in each fibre. The global zero linear coefficient removes $-\sum L_1(b)/b$, proving (1).

**The simultaneous Fricke symmetry.** The newform has level $N_d=32d^2$: twist the conductor-32 CM form by the primitive odd-discriminant quadratic character of discriminant $137$ or $-219$, coprime to $32$. Both root numbers are $+1$, equivalently their Fricke eigenvalues are $-1$. Indeed the twist changes the root number of $E_1$ by $\chi(-32)=1$ for both listed discriminants. For any $a$ prime to $m$, choose $A,B$ with $Am-BN_da=1$. Then $\begin{pmatrix}A&B\\N_da&m\end{pmatrix}W_{N_d}$ exchanges the ordered endpoints $(\infty,a/m)$ with $(B/m,\infty)$. The Fricke sign cancels orientation, giving the exact equality
$$
 s_d(a/m)=s_d(B/m),\qquad B\equiv-(N_d a)^{-1}\pmod m .
$$
Also $s_d(-a/m)=s_d(a/m)$. Thus upon using $x=da\bmod m$, both original words $w_d(x)=s_d((d^{-1}x\bmod m)/m)$ have the same two symmetries $x\mapsto-x,\ x\mapsto C/x$, where $C=-1/32\bmod m$. Multiplication by $d$ permutes the complete additive children of each parent. Consequently each $w_d$ retains zero mass on every fibre, its total first $J$-moment vanishes, and its total second $J$-moment is the same $-2a_d\bmod p$ since $J(da)=J(a)+J(d)$.

For $b\in\mathbf F_p^\times$ define
$$
 l_d(b)=\sum_{x\equiv b}J(x)w_d(x),\qquad
 v_d(b)=\sum_{x\equiv b}(J(x)-J(C)/2)^2w_d(x).
$$
Here the sums range over all lifts modulo $p^2$. Both functions descend under $b\mapsto-b$. Under $b\mapsto C/b$, the first changes sign and the second stays fixed by zero fibre mass and $J(C/x)=J(C)-J(x)$. Thus both first-moment rows lie in the same $(p-3)/4$-dimensional odd subspace on $\mathbf F_p^\times/\{\pm1\}$, and vanish on its unique fixed class, because the latter cyclic group has odd order. We have $\sum_b v_d(b)=-2a_d\bmod p$. With the original least positive representatives the sign-pair identities, all modulo $p$, are $L_1(p-b)=-L_1(b)$, $L_2(p-b)=L_2(b)+2L_1(b)$, $q_p(p-b)=q_p(b)+b^{-1}\bmod p$; hence the two summands of (1) transform together. Neither symmetry forces the remaining paired contributions to vanish or to be nonzero.

**One fixed rational modular symbol for both rows.** Let $\Delta_{137}=137,\ \Delta_{219}=876,\ D=137\cdot876,\ e_d=\Delta_d/d$. These two positive fundamental discriminants have primitive even quadratic characters $\chi_{\Delta_d}$. Twisting $f_1$ by either gives the actual $f_d$. At good indices this is the usual quadratic twist, and at the prime $2$ all coefficients at even indices of $f_1$ vanish. Equivalently one can replace $\chi_{-219}$ by $\chi_{876}=\chi_{-219}\chi_{-4}$ on odd indices since $f_1$ has CM by $\mathbf Q(i)$. With the natural Néron real periods one has the following **rational** equality:
$$
 w_d(x)=\sqrt{\frac d{\Delta_d}}\!
 \sum_{\substack{n\bmod \Delta_d m\\ n\equiv e_d x\bmod m}}
   \chi_{\Delta_d}(n)\,
     s_1\!\left(\frac{(D/\Delta_d)n}{Dm}\right).                  \tag{2}
$$
Indeed the normalized Eichler-integral twist is the sum over $u\bmod\Delta_d$ of $\chi_{\Delta_d}(u)s_1(a/m+u/\Delta_d)$, times $\Omega_1^+/(\sqrt{\Delta_d}\Omega_d^+)$. This follows by the ordinary primitive quadratic Gauss sum after integrating the Fourier expansions and then taking real parts, by evenness. The period ratio is $\Omega_1^+/\Omega_d^+=\sqrt d$ from the real isomorphism and the two minimal differentials (using the same real-component period convention). The numerator $n=\Delta_da+mu$ runs precisely through the displayed fibre, and $\chi_{\Delta_d}(n)=\chi_{\Delta_d}(u)$, since $m=p^2$ is a square unit. The prefactors in (2) are $1$ and $1/2$. Thus (1) and the common Fricke decomposition use the fixed level-32 rational symbol, at the actual old-weighted cusps of denominator dividing $Dp^2$. They leave a finite-field second-moment sum to control as $p$ varies.
