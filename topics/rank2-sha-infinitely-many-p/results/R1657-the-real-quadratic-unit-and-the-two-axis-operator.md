# R1657 — The exact real quadratic unit and the physical two-axis operator

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-exact-real-quadratic-unit-of-the-full-thirteen-grid-and-the-physical-two-axis-operator.md)。以下保留全部证明正文。

# The exact real quadratic unit of the full thirteen-grid and the physical two-axis operator with the same weights

Let $C=s_{225}$ on $E_1:y^2=x^3+1$, in the reduced degree-90 sigma frame for $dz=dx/(2y)$. Use $U=(x\sigma_E^2)^{45}$ and $f=C/U$. Let $K=\mathbf Q(\sqrt{-3})$, $\delta=\sqrt{-3}$, $\omega=(-1+\delta)/2$, $\alpha=1+2\delta$, $u=\alpha/\bar\alpha$ and $\xi=-(4+\omega)^{-1}$. Fix a point $P$ generating $E_1[\alpha]$ and take $Q=\overline P$, its complex conjugate, which generates $E_1[\bar\alpha]$. Write $\epsilon$ for the quadratic character on $\mathbf F_{13}$, extended by $\epsilon(0)=0$. We prove the exact identity
$$
       E=\prod_{x,y\in\mathbf F_{13}^\times}
              f(xP+yQ)^{\epsilon(xy)}
          =\left(\frac{3+\sqrt{13}}2\right)^{-24},                \tag{1}
$$
where $\sqrt{13}>0$. Then we apply precisely the same 144 weights to the symmetric Heisenberg shifts of the physical section. This yields an explicit three-dimensional matrix, including the scalar of its quadratic block. On the original section the resulting row is a known linear combination of its two isogeny pullbacks.

The second split axis matters for the arithmetic labels. On a single $\alpha$-axis the primitive square character reads $(\beta\bmod\alpha\mid13)$ under multiplication by a good split generator $\beta$. The original angular rotation by $\beta/\bar\beta$ acts on its two orbits by the product of the two split square characters, namely $(N\beta\mid13)$. The two one-sided quadratic ray fields over $K$ are different: their characters kill $\mu_6$ and ramify at just $\alpha$ or just $\bar\alpha$, respectively. By class number one their compositum is biquadratic over $K$. The product character cuts out $K(\sqrt{13})$, since its value at an ideal is the quadratic character modulo thirteen of its norm. Consequently the product-character projection kills the logarithms of the [two one-sided quartic units](../notes/2026-12-10-a-fixed-quartic-unit-on-the-two-original-thirteen-orbits-and-its-exact-norm-nineteen-comparison.md), one from each conjugate field. Formula (1) uses the full primitive grid instead. No point of that grid lies in the old zero or pole support of $f$.

## Evaluating the product

Write $\Lambda=\Omega\mathcal O_K$, $\mathcal A=\operatorname{area}(\mathbf C/\Lambda)=|\Omega|^2\sqrt{3}/2$, and
$$
             H(z)=\log|\sigma_E(z)|-\pi |z|^2/(2\mathcal A).
$$
The CM quasi-period law makes $H$ periodic. At the origin it has singularity $\log|z|$. The six arguments for $C$ are $3\delta,2\delta,2\delta,5,2+3\omega,2+3\bar\omega$. Also $\sigma_E(\delta z)/\sigma_E(z)^3=\delta x(z)$, by the divisor and leading term. Thus, up to a constant,
$$
 \log|f(z)|=\sum_i H(b_i z)-45H(\delta z)+45H(z).
$$
The quadratic terms from the Gaussian cancel because $\sum_i N b_i=90$ and $N\delta=3$. Multiplication by each old $b_i$ permutes the primitive grid and multiplies its weight by $\epsilon(Nb_i)$. The same computation applies to $\delta$. The norms are $27,12,12,25,7,7$; their signs are $+,+,+,+,-,-$, and $\epsilon(3)=1$. Hence $\log|E|$ is exactly twice the weighted sum of $H$ on the grid.

We give the Fourier calculation to fix its sign and absolute scale. The additive characters of $\mathbf C/\Lambda$ are indexed by $w\in\Lambda$, with phase $\exp(2\pi i\,\operatorname{Im}(\bar z w)/\mathcal A)$. Distributionally $\Delta H=2\pi\delta_O-2\pi/\mathcal A$. The nonconstant Fourier coefficient indexed by $w$ is therefore $-\mathcal A/(2\pi |w|^2)$. This is the weight-zero Green function in the classical [second Kronecker limit formula](https://arxiv.org/abs/0807.4007).

To see that the finite Fourier transform has positive Gauss sign, identify the torsion grid with $(\mathcal O_K/13)\Omega/13$. The two coordinates of $P$ are $(a,0)$ for a nonzero $a$; those of $Q$ are $(0,e_0a)$, where $e_0$ is the corresponding reduction of $\bar\Omega/\Omega$. Since the real curve preserves the lattice, this ratio is a unit of $\mathcal O_K$ and hence a square in $\mathbf F_{13}^\times$. Thus the original weight in (1), regarded as a function of $t\in\mathcal O_K/13$, is exactly $\epsilon(Nt)$. For the index $w=\Omega s$, the reduced area pairing is $(\bar t s-t\bar s)/\delta$ modulo thirteen. On writing $s=(s_1,s_2)$ in split coordinates the product of its two linear frequency coefficients is $-s_1s_2/\delta^2$. Since $-1$ is a square modulo thirteen, the product of the two one-dimensional quadratic Gauss transforms is exactly $13\epsilon(Ns)$, including the zero cases. The Fourier constant drops out. It follows that
$$
 \sum_{x,y\ne0}\epsilon(xy)H(xP+yQ)=
       -\frac{13\sqrt3}{4\pi}
            \sum_{0\ne s\in\mathcal O_K}\frac{\epsilon(Ns)}{Ns}
       =-\frac{13\sqrt3}{4\pi}\,6\,
                L(1,\chi_{13})L(1,\chi_{-39}).                     \tag{2}
$$
For a direct convergence justification first multiply the Fourier coefficients by $\exp(-t|w|^2)$ with $t>0$. Heat regularization tends to the value of $H$ at each nonzero grid point. The function $\epsilon(Ns)$ has sum zero on each complete period parallelogram modulo thirteen. The sum over $Ns\le X$ is $O(\sqrt X+1)$ by counting boundary parallelograms. Partial summation now removes the heat factor and identifies the radially ordered sum with its Dirichlet series at one. Class number one and the six unit generators of every ideal account for the factor six. The Dirichlet factorization follows by base change of $\chi_{13}$ to $K$, or by checking its Euler factors, including at $3,13$. This also justifies (2) without a summation convention at a pole.

The real field of discriminant thirteen has class number one by the Minkowski bound. Its fundamental unit is $\varepsilon_0=(3+\sqrt{13})/2$, of norm $-1$: a unit $>1$ with smaller size would have integer trace less than $4$, and the equations $a^2-13b^2=\pm4$ with positive $b$ give none of smaller size. For discriminant $-39$ the reduced forms are $(1,1,10),(2,1,5),(2,-1,5),(3,3,4)$, so its class number is four. The real and imaginary quadratic class number formulas give
$$
   L(1,\chi_{13})=\frac{2\log\varepsilon_0}{\sqrt{13}},
     \qquad L(1,\chi_{-39})=\frac{4\pi}{\sqrt{39}}.
$$
Together with the old multiplier two these give $\log|E|=-24\log\varepsilon_0$. Complex conjugation interchanges $x,y$ and preserves $f$ and the exponent. The terms in nonfixed pairs have positive real product. The fixed terms $x=y$ have the same value for $x$ and $-x$ since $f$ is even, and also have positive product. Hence $E>0$, proving (1). Its logarithm at every finite place is $-24\log_p\varepsilon_0\ne0$.

## The same weights on the original finite Heisenberg space

Pull $\mathcal L$ back under $[\bar\alpha]$ and write $v_0=[\bar\alpha]^*C$, a section of degree $90\cdot13$. Use the symmetric odd-order lifts $G_R$ on $E[13]$ in this pullback line. The $\bar\alpha$-axis fixes $v_0$ by descent, while $v_t=G_{tP}v_0$, $t\in\mathbf F_{13}$, are independent. Indeed the opposite axis acts on them by the different characters for the perfect commutator pairing, and each is nonzero. Choose $\zeta=\exp(2\pi i/13)$ and write $\zeta^k$, $k\ne0$, for the commutator with sign chosen so that $G_{yQ}v_t=\zeta^{kyt}v_t$. With precisely this pairing constant the odd-order half-Weil law gives
$$
            G_{xP+yQ}v_t=\zeta^{ky(t+x/2)}v_{t+x}.
$$
For example the half exponent follows directly by expressing the symmetric lift as $G_{xP/2}G_{yQ}G_{xP/2}$. Thus it is essential to retain the central phase even though each axis individually splits.

Let $S=\sum_{x,y\ne0}\epsilon(xy)G_{xP+yQ}$ and $\tau=\sum_y\epsilon(y)\zeta^y$. Doing the $y$ sum yields the entire matrix in the basis $(v_t)$:
$$
              S_{t',t}=\tau\epsilon(k/2)\epsilon(t'^2-t^2).
                                                                    \tag{3}
$$
On putting $v_{\rm all}=\sum_{t\ne0}v_t$ and $v_\epsilon=\sum_{t\ne0}\epsilon(t)v_t$, equation (3), divided by $\tau\epsilon(k/2)$, takes the following form:
$$
 \begin{aligned}
       v_0&\longmapsto v_{\rm all},\\
       v_{\rm all}&\longmapsto12v_0-2v_{\rm all},\\
       v_\epsilon&\longmapsto -6v_\epsilon .
 \end{aligned}                                                      \tag{4}
$$
For the second line use $\sum_t\epsilon(a^2-t^2)=-1$ for $a\ne0$, by counting the two-square conic or by the usual quadratic character sum; subtract the $t=0$ contribution. The matrix commutes with dilation by every element of $\mathbf F_{13}^\times$. Its quadratic eigenvalue can therefore be read at $a=1$. For $t=1,2,3,4,5,6$, the six terms $\epsilon(t)\epsilon(1-t^2)$ are $0,-1,-1,-1,1,-1$. The other six are identical by negation. This gives $-6$.

Finally the true trace on the first axis gives
$$
              v_{\rm all}=\xi^{-1}[\alpha]^*C-[\bar\alpha]^*C .
$$
Indeed this is the full thirteen-fiber identity for $C$, minus the term at zero, with its [original phase](../notes/2026-12-10-the-fixed-elliptic-difference-extension-and-the-exact-central-spectral-density-of-the-coefficient-225-section.md). Undoing the unit pullback on the marked inert formal disk, its integral coordinate is $[\xi^{-1}(1+T)^{b_p}-1]G_C(T)$, with $b_p=\log_p(u)/\log_p(g)$ in the original principal variable. The derivative at the origin is $(\xi^{-1}-1)G_C'(0)$. Thus (1) gives a nonzero regulator with the product ray character at every study prime, while (3)–(4) compute the precise action of those same weights on the magnetic section. The latter first derivative still depends on $G_C'(0)$.


## 补证：Two nonzero logarithmic coefficients on the physical grid

完整补证原稿见 [来源笔记](../notes/2026-12-10-two-nonzero-logarithmic-coefficients-on-the-physical-thirteen-grid.md)。以下保留全部证明正文。

# Two nonzero logarithmic coefficients on the physical thirteen-grid

Keep the conjugate pair $P,Q$, the field $L$, the one-sided unit $e$ and the full-grid unit $E$ of the [quartic calculation](../notes/2026-12-10-a-fixed-quartic-unit-on-the-two-original-thirteen-orbits-and-its-exact-norm-nineteen-comparison.md) and the [two-axis calculation](../notes/2026-12-10-the-exact-real-quadratic-unit-of-the-full-thirteen-grid-and-the-physical-two-axis-operator.md). Write $e_P$ for the ratio at the two $P$-axis orbits, using the orbit of $P$ for the numerator, and $e_Q=\overline{e_P}$ for the corresponding ratio at $Q$. The rational function $f=s_{225}/U$ and all the points in this note are fixed independently of a study prime. In particular
$$
 \prod_{x,y\ne0}f(xP+yQ)^{\epsilon(xy)}=E,\qquad
 \prod_{x,y\ne0}f(xP+yQ)^{\epsilon(y)}=e_Q^{-12}.                 \tag{1}
$$
The second identity follows by first taking the isogeny norm over the $x$-axis, then removing $x=0$. For a given $y$ this gives $c_\alpha f(\alpha yQ)/f(yQ)$. The constant cancels in the $\epsilon(y)$-product. On the $Q$-axis $\alpha\equiv2\bmod\bar\alpha$ is a nonsquare, so the product of the other two factors is $e_Q^{-12}$. Both numbers in (1) are global units of infinite order. In particular their logarithms are nonzero at every finite place.

## The complete weighted first derivative

Fix a sufficiently large good study prime $p$ and an embedding into $\mathbf C_p$. Write $f_{xy}=f(xP+yQ)$ and take a prime outside the fixed finite support of these 144 values. They are units in a finite unramified coefficient extension. Write $\langle f_{xy}\rangle$ for their principal parts. The analytic operator on the unit disk
$$
        S_p(s)=\sum_{x,y\ne0}\epsilon(xy)
                  \exp(s\log_p f_{xy})\,G_{xP+yQ}
$$
specializes at zero to the full original two-axis operator. Its integral Taylor expansion follows from $\log_p f_{xy}\in p\mathcal O$ and $v_p(j!)\le j/(p-1)$. Here $s$ varies the scalar of the marked function in (1). We keep it distinct from the variable of the principal norm-one action on the formal section.

Use $\zeta,k,v_0,v_t,v_{\rm all},v_\epsilon$ as in the two-axis calculation. The norm-one scalings coming from the global six rotations permute $(x,y)$ as $(ax,a^{-1}y)$ and preserve $f_{xy}$. It follows that $S_p'(0)v_0$ lies in the span of $v_{\rm all},v_\epsilon$. Its two coefficients are
$$
 \begin{aligned}
 A_p&=\frac1{12}\sum_{x,y\ne0}\epsilon(xy)
                  \zeta^{kxy/2}\log_p f_{xy},\\
 B_p&=\frac1{12}\sum_{x,y\ne0}\epsilon(y)
                  \zeta^{kxy/2}\log_p f_{xy}.                       \tag{2}
 \end{aligned}
$$
Indeed the coefficient at $v_x$ is the sum over $y$ with the first weight in (2). Taking its mean over $x$, or taking its mean after multiplying by $\epsilon(x)$, gives the two expressions.

For either weight let $l_d$ be the sum of its logarithms over $xy=d$. Each $l_d$ is the logarithm of an algebraic unit at the chosen place. The sum over $d$ is nonzero by (1). The twelve numbers $\zeta^{kd/2}$ for $d\ne0$ form a rational basis of $\mathbf Q(\zeta)$: the sole rational relation among $1,\zeta,\ldots,\zeta^{12}$ has nonzero constant coefficient. Choose a rational basis $h_i$ from the span of the twelve $l_d$. By the $p$-adic Baker–Brumer theorem, these independent logarithms of algebraic numbers remain linearly independent over $\overline{\mathbf Q}$ in the chosen embedding. Therefore $\sum_{d\ne0}\zeta^{kd/2}l_d=0$ would force every rational coefficient of every $l_d$ in the basis $h_i$ to vanish, by the preceding cyclotomic basis property. This contradicts the nonzero sum. Hence
$$
                     A_p\ne0,\qquad B_p\ne0.                        \tag{3}
$$
This uses Brumer, *On the units of algebraic number fields*, Mathematika **14** (1967), 121–124. In particular (3) gives the nonzero evaluation $12c_+ B_p$ on the actual section: $v_{\rm all}(O)=0$ and $v_\epsilon(O)=12c_+\ne0$ follow by the two original orbit masses. The result applies to the complete operator, including its individual half-Weil phases.

## A norm-one version integral in the original variable

Now take an inert study prime $p$ of $K$ with $(p\mid13)=+1$, again outside the fixed exceptions. These two congruence conditions occur together on a positive-density set of rational primes. Both one-sided extensions $L$ and $\bar L$ split over the unique place of $K$ above $p$, since CM Frobenius over $K$ is $[-p]$ and $-p$ is square modulo thirteen. Embed their compositum in $K_p$ at the chosen place. Let $\varphi$ be the nontrivial automorphism of $K_p/\mathbf Q_p$ and put
$$
                 h=e_Q/\varphi(e_Q).
$$
In the global compositum $\varphi$ exchanges the two one-sided fields, and $\varphi(e_Q)=e_P^{\pm1}$. Indeed a lift of complex conjugation to that compositum differs from any such Frobenius by an element of the biquadratic group over $K$, which acts on each $e$ through its indicated quadratic character. No nonzero powers of $e_P,e_Q$ agree up to torsion: applying the automorphism which inverts only the first one and then dividing would make a power of the nontorsion $e_P$ torsion. Hence $h$ is a norm-one unit of infinite order, and takes just two possible global algebraic values with the indicated choices.

Let $g=(1+p\delta)/(1-p\delta)$, $T=\rho(g)-1$ and $b=\log_p h/\log_p g$. The principal part of $h$ belongs to the procyclic norm-one group generated by $g$, so $b\in\mathbf Z_p$ and $b\ne0$. On the tame-invariant formal sections, apply $\rho(\langle h\rangle^{\epsilon(y)})$ **after** the shift $G_{xP+yQ}$ for each term. Equivalently the marked section already shifted to the origin is multiplied, in its integral norm-one coordinate, by $(1+T)^{b\epsilon(y)}$. This gives a full integral group-ring expression. Its two scalar factors are
$$
 A(T)=\tfrac12\big((1+T)^b+(1+T)^{-b}\big),\qquad
 B(T)=\tfrac12\big((1+T)^b-(1+T)^{-b}\big).
$$
After multiplication by the original weight $\epsilon(xy)$ the first term uses the original full-grid operator and the second uses the weight $\epsilon(x)$. Its latter operator sends $v_0$ to $-v_\epsilon$, because the sum of $\zeta^{kxy/2}$ over $y\ne0$ is $-1$ for each fixed nonzero $x$. Set $d=\tau(\epsilon)\epsilon(k/2)$ for the original Gauss factor and undo the common pullback by $[\bar\alpha]$ on the formal disk. If $J_p(T)$ denotes the resulting coordinate relative to $eU$, its augmentation is zero and
$$
             J_p'(0)=d(\xi^{-1}-1)G_C'(0)-12c_+\,b.                \tag{4}
$$
Indeed $A(0)=1,A'(0)=0,B(0)=0,B'(0)=b$. The $v_{\rm all}$ coordinate is $[\xi^{-1}(1+T)^{b_{\alpha,p}}-1]G_C(T)$; only the constant term of the $v_\epsilon$ coordinate is used. This proves that the difference on the right of (4) from the original scaled derivative is nonzero for every prime on the indicated ray. In particular $J_p'(0)$ and the original $G_C'(0)$ cannot both vanish. The entire additional term in (4) comes from the quadratic orbit vector $v_\epsilon$ of nonzero mass. Projection onto the original unramified thirteen-character discards that vector. A usual Selmer comparison for a second fixed rank-at-least-two curve with derivative $J_p'(0)$ would suffice to use the alternative, but such a comparison does not follow from this operator identity.


## 补证：All residual-congruent split characters on the marked tangent

完整补证原稿见 [来源笔记](../notes/2026-12-10-the-complete-set-of-residual-congruent-split-characters-in-a-marked-elliptic-unit-tangent.md)。以下保留全部证明正文。

# The complete set of residual-congruent split characters in a marked elliptic-unit tangent

Take the fixed original function $f=C/U$ on $E_1$, with $C=s_{225}$ and $U=(x\sigma_E^2)^{45}$. Fix a rational study prime $p>3$ outside the fixed old exceptions. For any $a\ge1$ take a prime $q\equiv1\bmod 6p^a$ outside $2,3,5,7,p$. There are infinitely many such $q$ at each fixed $p,a$. Factor $q=\beta\bar\beta$ in $K=\mathbf Q(\sqrt{-3})$ and choose a generator $P$ of $E_1[\beta]$, with $Q=\overline P$. On $[\bar\beta]^*\mathcal O(90[O])$ take $v_0=[\bar\beta]^*C$ and $v_x=G_{xP}v_0$. The latter are the independent vectors of the split Heisenberg module, by the distinct eigencharacters of the opposite kernel.

Let $\chi$ be a character of $\mathbf F_q^\times$ of exact order $p^a$ and let $\eta$ range over all characters of order dividing $p^a$. Define $v_\eta=\sum_{x\ne0}\eta(x)v_x$. A field containing the $q$-torsion and $\mu_{p^a}$ is understood, with chosen embeddings into $\mathbf C$ and $\mathbf C_p$. Set
$$
  H_{\chi,p}=\sum_{x,y\ne0}\chi(xy)\log_p f(xP+yQ)\,G_{xP+yQ}.
$$
These terms are the first scalar derivatives of the actual marked elliptic-function values multiplied by the symmetric Heisenberg shifts. The branch $\log_p(p)=0$ suffices; a common scalar in $f$ is immaterial to the character-sum test below. Let $\zeta$ be a primitive $q$th root and $k\in\mathbf F_q^\times$ the signed exponent of the actual commutator. The projection of $H_{\chi,p}v_0$ onto $v_\eta$ has coefficient
$$
 B_{\eta,\chi}=\frac1{q-1}\sum_{x,y\ne0}
       (\chi\eta^{-1})(x)\chi(y)\zeta^{kxy/2}\log_p f(xP+yQ).
                                                                    \tag{1}
$$
Indeed $G_{xP+yQ}v_0=\zeta^{kxy/2}v_x$ by the odd-order half-pairing law. Fourier projection on the nonzero $x$ then gives (1). We prove
$$
                     B_{\eta,\chi}\ne0\qquad(\eta\ne\chi).          \tag{2}
$$
This includes the trivial row. Each of these $p^a-1$ rows belongs to the actual marked finite module, at arbitrarily large $a$. Their finite weight characters reduce to the trivial character at the study prime.

## Nonvanishing of the double-character regulator

Write $\chi_1=\chi\eta^{-1}$, $\chi_2=\chi$. For (2) both characters are nontrivial. They are trivial on the reductions of $\mu_6$ since their orders are powers of $p>3$. In the identification $\mathcal O_K/(q)\simeq\mathbf F_q\times\mathbf F_q$, the weight $\chi_1(x)\chi_2(y)$ on the primitive grid is a nonzero constant times the product of these characters in the two residue coordinates. Each nonzero summand $f(xP+yQ)$ is finite and nonzero, since the fixed zero and pole supports have orders composed only of $2,3,5,7$.

Let $H$ be the reduced sigma Green function used in the [complete thirteen calculation](../notes/2026-12-10-the-exact-real-quadratic-unit-of-the-full-thirteen-grid-and-the-physical-two-axis-operator.md). Its Fourier coefficient at $w=\Omega s\ne0$ is $-\sqrt3/(4\pi Ns)$, with $\Lambda=\Omega\mathcal O_K$. The fixed smoothing identity expresses $\log|f|$ as $\sum_i H(b_i z)-45H(\delta z)+45H(z)$ up to a constant. Write $\theta(b)=\chi_1(b\bmod\beta)\chi_2(b\bmod\bar\beta)$ for an old smoothing multiplier $b$. The scalar multiplying the weighted sum of $H$ is
$$
          m=\sum_i \theta(b_i)^{-1}-45\theta(\delta)^{-1}+45 .
$$
Every term $\theta(b)$ is a $p$-power root of unity. Consequently $m\equiv6\bmod(\zeta_{p^a}-1)$, a unit at every prime above $p$. Here the six terms are counted with their original multiplicities, and all the multipliers are invertible modulo $q$.

The additive Fourier transform on the split grid now gives the product of two nonzero primitive Gauss sums. The reduced alternating area pairing exchanges the two frequency coordinates, so the character on $s$ is
$$
        \widetilde\theta(s)=
           \chi_2(s\bmod\beta)^{-1}\chi_1(s\bmod\bar\beta)^{-1},
$$
up to a single nonzero scalar from the choice of generators and the area pairing. It vanishes when one coordinate is zero. This character is trivial on $\mu_6$ and is nontrivial at both primes above $q$. Class number one therefore identifies the sum over nonzero lattice elements $s$ of $\widetilde\theta(s)/Ns$ with $6L_K(\widetilde\theta,1)$ for the primitive finite Hecke character defined on the generator of an ideal. In particular it is nonzero. One way to check this last assertion is to take its finite abelian ray field: the Dedekind zeta functions of the field and of $K$ both have a simple pole with nonzero residue at one. Their quotient is the product of the nontrivial Hecke $L$-functions, each holomorphic there. Summation at one is justified directly by heat regularization and partial summation as in the thirteen calculation: complete lattice cells modulo $q$ have sum zero, leaving $O_q(\sqrt X+1)$ from the boundary of $Ns\le X$.

All constants in this computation are nonzero. It follows that
$$
      \sum_{x,y\ne0}\chi_1(x)\chi_2(y)\log|f(xP+yQ)|\ne0.          \tag{3}
$$
The corresponding algebraic tensor of multiplicative numbers is therefore nonzero.

For clarity, this tensor is supported on global units. All ratios of two primitive-grid values are units at every finite place. After potential good reduction away from $q$, a primitive-grid point retains exact order $q$ and misses the entire old zero and pole support. At a place above $q$ the étale split component remains nonzero, with the other component connected; again the reduction has order $q$. The vertical divisor of $f$ is a fixed multiple of the special fiber, independent of the point. Taking ratios proves the assertion, and the weights in (3) sum to zero. This also shows why a choice of the logarithm on uniformizers cannot affect the tensor in (3).

## Keeping the actual half-Weil phase

Group the summands by $d=xy\in\mathbf F_q^\times$. Choose any single grid value $f_0$. In the sums with the half-Weil phase one may not in general discard $f_0$ without justification. If $\eta$ is nontrivial, its sum over $x$ at every fixed $d$ is zero. If $\eta=1$, the contribution of $f_0$ can be retained. At each good study prime all individual $f(xP+yQ)$ are local units: $E_1$ has good reduction there, $(p,6q)=1$, and the explicit polynomial $P_{225}(x^3)/x^{45}$ has primitive vertical divisor zero for $p\notin\{2,3,5,7\}$; its numerator has leading coefficient $35$. The grid reductions miss the old horizontal support. Thus the unit logarithm is injective over $\mathbf Q$ on the span of these multiplicative numbers modulo torsion. Indeed any rational multiplicative relation in its kernel becomes an algebraic local unit with zero logarithm after clearing its rational exponents, hence a root of unity.

Take a rational basis of the logarithms of the finitely many $f(xP+yQ)$. The $p$-adic Baker–Brumer theorem makes this basis linearly independent over $\overline{\mathbf Q}$. For each basis element, the coefficients obtained after grouping by $d$ belong to $\mathbf Q(\mu_{p^a})$. Since $q\ne p$, the $q-1$ powers $\zeta^{kd/2}$ with $d\ne0$ are a basis of $\mathbf Q(\mu_{p^a},\zeta)$ over $\mathbf Q(\mu_{p^a})$. Hence (1) could vanish only if every coefficient at every $d$ were zero on the rational basis. Removing the phases would then give the zero unit tensor, contradicting (3). This proves (2).

The actual split rotation by $\lambda/\bar\lambda$ permutes $tP$ by its reduction modulo $\beta$, so the relative torus label of $v_\eta$ is $\eta(\lambda/\bar\lambda)$ or its inverse according to whether vectors or covectors are used. In either convention it is congruent to one above $p$. Thus the distinction between these finite angular characters cannot be detected by the prime-to-$p$ separation of the fixed quadratic example. Equation (2) concerns nonzero coefficients of the elliptic-unit tangent in this module. It gives neither their exact integral indices nor the order of a global finite–singular localization of the original usual Selmer group. Moreover the bare weighted operator at scalar weight zero still sends $v_0$ to a multiple of $\sum_{x\ne0}v_x$, since $\chi(x)\sum_y\chi(y)\zeta^{kxy/2}=\tau(\chi)\chi(k/2)^{-1}$ for every $x\ne0$.


## 补证：A uniform first logarithmic digit on primitive grids

完整补证原稿见 [来源笔记](../notes/2026-12-10-a-uniform-first-logarithmic-digit-on-the-primitive-split-grids-of-the-original-elliptic-function.md)。以下保留全部证明正文。

# A uniform first logarithmic digit on the primitive split grids of the original elliptic function

Let $F=f=C/U=P_{225}(x^3)/x^{45}$ be the original function on $E_1:y^2=x^3+1$. For each good inert rational prime $p>7$ put $K=\mathbf Q(\sqrt{-3})$ and normalize $v_p(p)=1$. Let $q\notin\{2,3,5,7,p\}$ be split in $K$, with $q=\beta\bar\beta$. Choose generators $P,Q$ of the two split kernels. Then
$$
 \#\{(x,y)\in(\mathbf F_q^\times)^2:
               v_p\log_p F(xP+yQ)>1\}\le 168p^2.                    \tag{1}
$$
This includes values with zero logarithm. All the other pairs have valuation exactly one. The bound is independent of the split prime, of the generators, and of the place above $p$. In particular a characteristic-zero nonvanishing proof is unnecessary for finding an individual first-digit unit on any grid with $q-1\ge13p$. The number of such pairs divided by $(q-1)^2$ tends to one with fixed $p$.

## The Frobenius quotient on the curve

The only poles of $F$ are the two points $x=0$. Their orders are both $42$. Indeed $P_{225}(X)$ has a simple zero at $X=0$ and degree fourteen with leading coefficient $35$. The coordinate $x$ is a uniformizer at each $(0,\pm1)$, and $P_{225}(x^3)/x^{45}$ has order $3-45=-42$. It is regular at infinity, with a zero of order six. The leading and trailing coefficients of the original [polynomial](../notes/2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md) remain units for $p>7$. Thus $F$ reduces to a nonconstant rational function of degree $84$, and its logarithmic differential is nonzero in characteristic $p$, by either pole of order $42$.

Let $\omega_E=dx/(2y)$ and $D=d/\omega_E$. In the function field in characteristic zero use
$$
       R_p=\frac{F^{p^2}}{[-p]^*F},\qquad W_p=\frac{R_p-1}{p}.
$$
For the good inert CM curve the square of rational Frobenius is $[-p]$ on its special fiber, by the characteristic polynomial $X^2+p$. As $F$ is rational over $\mathbf Q$, the pullback $[-p]^*F$ reduces to $F^{p^2}$. Thus $R_p$ is generically one on the special fiber and $W_p$ is integral at its generic point. Its rational reduction is nonconstant. In fact
$$
  dW_p=R_p\big(p\,D\log F+(D\log F)\circ[-p]\big)\omega_E,
  \qquad
  d\bar W_p=\big((D\log\bar F)\circ[-p]\big)\bar\omega_E\ne0 .
                                                                    \tag{2}
$$
Here the plus sign uses $[-p]^*\omega_E=-p\omega_E$; the composition in the second equality is of rational functions on the special fiber. Pullback by Frobenius preserves nonzero rational functions.

The pole degree of $\bar W_p$ is at most $168p^2$. The generic pole degree of $R_p$ is at most $84p^2+84p^2$, by multiplication and the degree of $[-p]$. Subtraction of a constant and nonzero scalar division do not increase the generic degree. The horizontal pole divisor on the smooth proper model has degree at most that same number, and the vertical divisor of $W_p$ on the sole special fiber is zero by (2). Equivalently one may clear the horizontal poles by their flat closures, restrict the resulting section to the special fiber, and bound its pole degree by the degree of that restricted divisor. This proves the bound, also if some horizontal poles specialize to the same point.

## Counting and the actual marked operator

On the primitive grid all zeros and poles of $F$ and its pullback in the expression for $R_p$ are avoided modulo $p$. Indeed these reductions have order $q$ whereas each old support point has order with primes among $2,3,5,7$. The same argument applies after multiplication by $[-p]$. Thus the values of $F$ are units and the reduction of $W_p$ gives its actual values modulo $p$ on this grid. For the last assertion one can work on the open smooth model where both $F$ and $[-p]^*F$ are units: their indicated difference is identically zero on the special fiber and hence divisible by $p$ on this open.

The $q$-division field is unramified above $p$. Its Frobenius over $K_p$ acts on every grid point $Z$ by $[-p]$, by the good reduction Frobenius relation on prime-to-$p$ torsion. Consequently
$$
        \log_p R_p(Z)=p^2\log_p F(Z)-\operatorname{Fr}_{(p)}
                                                    (\log_p F(Z)).
$$
Frobenius is an isometry, so the valuation is exactly $v_p(\log_p F(Z))$, including when this logarithm is zero. Since $R_p(Z)\in1+p\mathcal O$, the valuation is also $v_p(R_p(Z)-1)$. It follows that this valuation exceeds one exactly when $\bar W_p(\bar Z)=0$. The $(q-1)^2$ primitive grid points have different reductions. A nonzero rational function has at most its pole degree in distinct zeros, proving (1).

There is an integral consequence for the [original marked tangent](../notes/2026-12-10-the-complete-set-of-residual-congruent-split-characters-in-a-marked-elliptic-unit-tangent.md). Suppose $q\equiv1\bmod 6p^a$, and use a nontrivial $p$-power character $\chi$ in that tangent. On the full $q$-dimensional split module, $p^{-1}H_{\chi,p}$ is integral over the local coefficient ring. Its coefficient on the Weyl operator $G_{xP+yQ}$ is a unit for at least $(q-1)^2-168p^2$ pairs. The Weyl operators form an integral basis of the entire endomorphism matrix algebra here. To verify this, in the basis $v_t$ their traces vanish off the identity and $\operatorname{tr}(G_R G_{-S})=q$ when $R=S$, zero otherwise. Since $q$ is a $p$-adic unit this gives integral coefficient extraction, or equivalently additive Fourier inversion on each matrix diagonal. Thus for $q-1\ge13p$ the tangent on the full module has exact content $p$. More precisely, for a fixed $x\ne0$ its $x$th shifted diagonal consists of the additive Fourier transform in $y$ with unit phases and unit normalizing scalar. If all entries on that diagonal vanish modulo the maximal ideal after division by $p$, all its $q-1$ underlying coefficients do too. Hence this can happen for at most $\lfloor168p^2/(q-1)\rfloor$ nonzero diagonals.

This is a bound on the full matrix and the full primitive grids in their original local integral models. The trivial angular row on $v_0$, or a projection onto only the $p$-primary multiplicative characters of $x$, need not contain the entry detecting this content. Equation (1) alone places no upper bound on the common usual Selmer half-length.


## 补证：First digit from the marked root vector to the original evaluation

完整补证原稿见 [来源笔记](../notes/2026-12-10-exact-first-digit-content-from-the-marked-root-vector-to-the-original-evaluation.md)。以下保留全部证明正文。

# Exact first-digit content from the marked root vector to the original evaluation

Keep the actual primitive split grid and symmetric theta lifts of the [uniform first-digit bound](../notes/2026-12-10-a-uniform-first-logarithmic-digit-on-the-primitive-split-grids-of-the-original-elliptic-function.md). Let $p>7$ be a good inert study prime and $q$ an auxiliary split prime with $q-1\ge13p$, $q\notin\{2,3,5,7,p\}$. Write $q=\beta\bar\beta$, $P\in E_1[\beta]$, $Q\in E_1[\bar\beta]$ for nonzero generators. Work in the marked local coefficient ring $\mathcal O$ containing the $q$-division field and any characters below. Let $v_0=[\bar\beta]^*C$, $v_t=G_{tP}v_0$, and let $\ell$ be evaluation at the rigidified origin of this same section space. Put $c_t=\ell(v_t)$.

For $t\ne0$ each $c_t$ is a $p$-unit. Indeed $[\bar\beta](tP)$ is a nonzero $q$-torsion point, and the complete original divisor of $C$ is supported at orders with primes $2,3,5,7$. It misses that point also on the good special fiber. The degree-90 arithmetic section is primitive there by its integral polynomial and unit leading coefficient. The rigidified odd-order lifts in the pullback line are integral at $p$, since $q$ is invertible. Thus changing the local frame by that lift preserves the unit assertion. In particular this argument is uniform in $q$.

Fix a character $\chi$ of $\mathbf F_q^\times$ of $p$-power order, allowing the trivial character. Write $f=C/U$ for the original fixed elliptic function. For $a\in\mathbf F_q^\times,b\in\mathbf F_q$ consider the marked tangent
$$
 H_{a,b}=\sum_{x,y\ne0}\chi(xy)\log_p f(xP+yQ)\,
                 G_{bQ}G_{axP+yQ}G_{-bQ}.                         \tag{1}
$$
Changing the point in the magnetic lift and keeping the point in the function value fixed are deliberate features of (1). The change of magnetic point is induced on $E[q]$ by an algebraic CM endomorphism with residues $(a,1)$ on its split factors, by CRT. The lift used after this change is the original symmetric one for the direction $axP+yQ$. The subsequent conjugation is in the stabilizer of the marked input since $G_{bQ}v_0=v_0$. All of these are finite global marked correspondences followed by the same logarithm of a fixed algebraic function. In particular they can be specified before taking any logarithms.

We claim the equality of integral ideals
$$
  \big(\ell(H_{a,b}v_0):a\ne0,\ b\in\mathbf F_q\big)
    =\big(\log_p f(xP+yQ):x,y\ne0\big)=(p)\mathcal O .             \tag{2}
$$
The same equality holds with $\ell$ replaced by the unnormalized toric covector $\ell_\eta(v_t)=\eta(t)^{-1}$ for $t\ne0$, $\ell_\eta(v_0)=0$, for every multiplicative character $\eta$. In particular this applies to the trivial character and to all the residual-congruent $p$-primary characters.

Here is the explicit inverse on the displayed family. With $\zeta,k$ chosen so that $G_{bQ}v_t=\zeta^{kbt}v_t$, put
$$
        h_{x,d}=\chi(d)\log_p f(xP+(d/x)Q)\quad(xd\ne0),
         \qquad h_{x,0}=0 .
$$
The half-pairing law gives
$$
    \ell(H_{a,b}v_0)
      =\sum_{x,d\ne0} c_{ax}\,h_{x,d}\,
                          \zeta^{k(ad/2+abx)}.                     \tag{3}
$$
At fixed $a$, multiply by $\zeta^{-kabx}$ and sum over all $b$. Dividing by the unit $q c_{ax}$ gives
$$
                     L_{x,a}=\sum_{d\ne0}h_{x,d}\zeta^{kad/2}.
$$
Thus each $L_{x,a}$, $a\ne0$, belongs to the ideal generated by the left side of (2). Extend this relation formally to $a=0$. Its missing value satisfies $L_{x,0}=-\sum_{a\ne0}L_{x,a}$ by $h_{x,0}=0$. Therefore, for $xd\ne0$,
$$
            h_{x,d}=\frac1q\sum_{a\ne0}
                           (\zeta^{-kad/2}-1)L_{x,a}.              \tag{4}
$$
This uses only divisions by $p$-units. The reverse containment is immediate from (3). For the toric covector the proof is identical with the unit $c_{ax}$ replaced by $\eta(ax)^{-1}$. Finally the uniform bound on the zeros of $(f^{p^2}/[-p]^*f-1)/p$ proves that at least one of the primitive logarithms has valuation one, while every one belongs to $p\mathcal O$. This proves (2).

For example, take $q\equiv1\bmod 6p^j$ in an arbitrarily deep layer at the fixed $p$. Regardless of $j$ the common content of these complete marked evaluations is exactly $p$. This ideal concerns the indicated correspondences on the original section and the unnormalized integral covectors. A normalized multiplicative idempotent would require division by $q-1$. No such division is used in (2). The result does not identify an $H_{a,b}$ with a prescribed finite–singular localization of the curve's Euler system. A return theorem for that localization would have to retain the independent rotation of the magnetic point and the stabilizer conjugation in (1).
