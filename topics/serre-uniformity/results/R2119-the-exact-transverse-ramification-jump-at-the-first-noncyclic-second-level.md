# The exact transverse ramification jump at the first noncyclic second level

Use a sufficiently large $p$ and a curve $E/\mathbf Q_p$ of good-model index $e\in\{3,4,6\}$ with residual image in a nonsplit Cartan normalizer. Write
$$
       n=p+1,\qquad K=K_0(p^{1/n}),\qquad L=K(\mathbf P E[p^2]),
$$
where $K_0$ is sufficiently large finite unramified, so that the groups under consideration are inertia images. Put $v(p)=1$ and
$$
             h_0=\begin{cases}
                v(j(E))/3 & e=3,6,\\
                v(j(E)-1728)/2 & e=4 .
             \end{cases}
$$

Take $v(0)=+\infty$.

**Theorem.** The extension $L/K$ is noncyclic exactly when $1<h_0<2$. In this case write $h_0=1+\delta$. The plane jump $j$ of [the noncyclic second field](R2119-the-multiplicative-first-differences-in-the-noncyclic-bad-second-field.md) is
$$
                                 j=n-1-\delta n .                           \tag{1}
$$
In particular the positive excess in [the additive calculation](R2119-exact-additive-descent-in-the-noncyclic-bad-second-field.md), formula (2), occurs exactly for $e\in\{3,6\}$ with $v(j(E))=4$, and then equals $n/3-1$ per sibling copy.

For context, [Bisatt–Furió–Lombardo, Theorem 1.3(ii)](https://arxiv.org/pdf/2603.04021) identifies the level of the local image by $\lfloor h_0\rfloor$ when $h_0$ is finite and $p>\sqrt{\lfloor h_0\rfloor}+1$. We compute the ramification jump directly below. No full-image theorem is needed for the calculation.

## 1. The first perturbation of the initial parameters

After an unramified enlargement the good short model over $K$ has equation $y^2=x^3+Ax+1$ in the first case, and $y^2=x^3+x+B$ in the second. Write $u$ for $A$ or $B$ respectively. Then $v(u)=h_0$. If $\Delta_{\min}$ is a minimal discriminant over $\mathbf Q_p$, the change to a good model subtracts $v(\Delta_{\min})/3$ from the order of the original $A$ and $v(\Delta_{\min})/2$ from that of the original $B$. In the first case $v(\Delta_{\min})$ is $2,4,8$ or $10$, and in the second $3$ or $9$. Indeed $0\le v(\Delta_{\min})<12$ by potential good reduction and minimality of the short model, and $12/\gcd(12,v(\Delta_{\min}))=e$. Thus every finite $h_0$ is nonintegral. The coefficient $u$ is a deformation parameter modulo $p$ at the marked supersingular center. A short equation has independent coefficients $A,B$ before unit scaling and one of them is now fixed to one. Hasse has a simple zero on this fine disc. Thus $h_0\ge1$ by the tame Newton-polygon argument in §1 of [the first cyclic derivative](R2119-actual-cyclic-derivatives-with-maximal-additive-conductor-at-every-auxiliary-depth.md). If $h_0>2$, it is at least $2+1/3$ and the local comparison of [the deep disc theorem](R2119-full-local-descent-and-transfer-in-deep-cm-residue-discs.md), §1, gives a cyclic extension. That comparison uses only the local models. We now assume $1<h_0<2$, so $\delta\in\{1/3,1/2,2/3\}$.

At $u=0$ choose an integral formal coordinate in which the Teichmüller units of the unramified quadratic order act linearly. Here are details. The CM automorphism of order three or four on the short model generates the unramified quadratic order after $p$-adic completion, since $p\equiv-1\bmod 3$ or $-1\bmod 4$ respectively. Its action on the formal group extends to the completion by coefficientwise continuity. For example the formal logarithm in characteristic zero expresses the coefficients of an endomorphism to any fixed degree as polynomials in its tangent scalar, and the limits of the integral coefficients remain integral. Averaging a parameter against the tangent character of the $p^2-1$ units gives the stated coordinate. In particular multiplication by $p$ has only degrees $1\bmod(p^2-1)$ at $u=0$. The law is additive in degrees below $p^2$ there. Extend this coordinate over the marked deformation disc, averaging against the scalar Teichmüller subgroup of order $p-1$ so that only degrees $1\bmod(p-1)$ occur in multiplication by $p$ throughout. The averaging leaves the original coordinate unchanged at $u=0$.

Write $f_u$ for multiplication by $p$ in that coordinate. The difference $f_u-f_0$ has all coefficients divisible by $u$, its linear coefficient vanishes, and its degree-$p$ coefficient is $u$ times a unit. Indeed this coefficient at $u=0$ is exactly zero by the larger linear symmetry, and its reduction is the Hasse parameter up to an invertible factor. Set
$$
             \xi^{p^2-1}=p,\qquad \gamma=\xi^{p-1},\qquad a=1+\delta n .
$$
In $f_u(\xi Z)/(p\xi)$ the first change from $f_0(\xi Z)/(p\xi)$ is a nonzero residue scalar times $\gamma^a Z^p$, since $v(u\xi^{p-1}/p)=\delta+1/n$. All the other changed coefficients have strictly higher valuation. The reduced equation is $Z+cZ^{p^2}=0$, $c\ne0$, with derivative one. At $u=0$ the nonzero parameters are exactly one orbit under the linear Teichmüller units. It follows by simple-root lifting that the parameters $Z_x$ for the chosen initial generators satisfy
$$
              Z_x=\xi\bigl(b_x U+C b_x^p\gamma^a
                                       +o(\gamma^a)\bigr),                  \tag{2}
$$
where $U$ is a common unit, the $b_x$ are Teichmüller representatives of the lines in $\mathbf F_{p^2}$, and $C$ is a common unit. In this formula the representatives can be chosen by dividing all the $u=0$ parameters by one fixed parameter. The notation $o(\gamma^a)$ means strictly larger valuation. In particular $b_x^{p-1}$ have distinct residues.

## 2. Detecting the jump by two transverse lines

Use the notation $F_x$ for the degree-$p$ field of a second leaf above $x$, with common valuation $v_F(p)=pn$ on an algebraic closure. The facts about the tame weights, the axis and these fields in §1 of the noncyclic second-field calculation hold also before deciding between the cyclic and noncyclic cases. There is always an invariant axis and its generator $\tau$ acts transitively over every $x$. Use $T=\tau-1$.

Choose $s_x$ as in §§1–2 of the additive calculation with no auxiliary path, using the initial coordinate of §1 here. The choices there require only the scalar Teichmüller action and the special law additive in degrees below $p^2$. Put $Y_x=s_x^{1-p^2}\in F_x$. The calculations preceding the comparison of different $x$ give
$$
          s_x^p=Z_x+O_F(p^2),\quad v_F(Y_x)=-n,\quad
                              TY_x=A_x+O_F(p),                              \tag{3}
$$
with $A_x$ a nonzero unramified constant. These formulas use only the individual cyclic degree-$p$ extensions and the dual isogenies.

Let $j_*=n-a=n-1-\delta n$. By (2) and (3), for distinct $x,y$,
$$
                              v_F(Y_x-Y_y)=-j_* .                            \tag{4}
$$
To verify the precision, $v_F(\gamma)=p$, and $p^2-v_F(Z_x)=p^2-p/(p-1)>pa$ for large $p$. Raising (2) to $1-p^2$ cancels the leading $b_x$ and gives first relative difference at order $pa$, since $1-p^2$ is a unit and the residues $b_x^{p-1}$ differ. Thus $v_F(Y_x^p-Y_y^p)=-pn+pa$. Upon dividing the two $Y$'s their quotient is $1$ modulo the maximal ideal. Its $p$-th power differs from one at order $pa<pn=v_F(p)$, so the original relative difference has order $a$ by the binomial expansion. This proves (4).

If $L/K$ were cyclic, $L=F_x=F_y$ and its break would be $n$. Since $0<j_*<p$, (4) gives $v_F(T(Y_x-Y_y))=n-j_*=a$, strictly between zero and $p$, contrary to (3) with residue lifts for the constants. This proves noncyclicity. Thus $G=\operatorname{Gal}(L/K)$ is the full first projective group. Write $t=p^2$, $v_L=t v_F$. The plane has lower and upper jump $j$, and $\tau$ has lower jump $B=j+(n-j)t$. By §2 of the additive calculation $A_x$ may be chosen independent of $x$, and $Y=Y_x-Y_y$ has no negative prime-to-$p$ exponent in its Laurent expansion over $L$. Indeed $v_L(TY)\ge pt>B$, and any such exponent would give a term below $B$. This computation uses only the coarse bounds on $j$ in §1 of the noncyclic second-field calculation.

For $\sigma$ in the plane, let $\gamma(\sigma)$ be the residue of $(\sigma\pi-\pi)/\pi^{j+1}$ in a uniformizer $\pi$ of $L$. The image of $\gamma$ has dimension two over $\mathbf F_p$. On the other hand the residues of $(\sigma-1)Y$ span precisely one dimension. In fact if $\ell_x$ describes the translation on the second leaves, those residues are
$$
                     \overline A\left(
                       \frac{\ell_x(\sigma)}{\ell_x(\tau)}
                         -\frac{\ell_y(\sigma)}{\ell_y(\tau)}\right)
$$
by (3). The difference of functionals vanishes on the axis and is nonzero on $G$, since the two corresponding projective lines are distinct.

The first Laurent exponent of $Y$ is $-j_*t$. If $j<j_*$ it contributes at negative order $(j-j_*)t$ with coefficient a nonzero multiple of $\gamma(\sigma)^{p^2}$. The only possible cancellation there comes from one exponent divisible exactly once by $p$, with coefficient a multiple of $\gamma(\sigma)^p$. An earlier such contribution already contradicts integrality. Terms divisible by $p^3$ have positive order after differencing since $pj>n$. As in §2 of the noncyclic multiplicative calculation, these two powers cannot cancel on $p^2$ distinct inputs. If $j>j_*$ all terms of exponent divisible by $p^2$ give positive order. The residue of $(\sigma-1)Y$ could then only come from exponent $-pj$ and be a scalar multiple of $\gamma(\sigma)^p$. Its image has dimension zero or two, again impossible. The expansions used here are valid modulo $p$ after the pole is cleared. We conclude $j=j_*$, proving (1).

## 3. The large-jump case is locally attained

The three values of $\delta$ give respectively $2n/3-1,n/2-1,n/3-1$. Thus $j>n/2$ is exactly the case $\delta=1/3$, equivalently $e=3,6$ and $v(j(E))=4$. Substitution gives $\max(0,2j-n+1)=n/3-1$ there.

For example, for every sufficiently large $p\equiv-1\bmod3$ the local equation
$$
                              y^2=x^3+p^2x+p
$$
has $v(\Delta)=2$, $e=6$ and $v(j(E))=4$. The scaled model has good supersingular reduction and the small coefficient has order $4/3$. The initial torsion leading residues give tame action by the two conjugate fundamental powers as in §1 of [rooted independence](R2119-independent-rooted-derivatives-over-every-projective-level-without-a-good-twist-assumption.md), with projective order greater than two. Wild inertia fixes each point by the simple-root calculation, and the full decomposition group normalizes the nonsplit torus determined by tame inertia. Thus the example satisfies the local hypotheses. Realization by a global exceptional pair is a separate question.
