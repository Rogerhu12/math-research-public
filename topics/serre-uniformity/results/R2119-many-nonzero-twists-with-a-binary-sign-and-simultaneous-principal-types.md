# Many nonzero twists with binary sign and prescribed principal types

**Proved.** Let $M$ be a squarefree product of primes $r>37$ and fix a character $\mu_r$ modulo each $r$ with $\mu_r^4\ne1$. Put $\mu=\prod\mu_r$. Let $\omega$ be a quadratic Dirichlet character (possibly trivial), $a_r=\mathbf1_{r\mid\operatorname{cond}\omega}$,
$$
    \omega_0=\omega\prod_{r\mid M}(\cdot/r)^{a_r},\quad
    D_0=\operatorname{cond}\omega_0,\qquad
    \nu=\mu\prod_{r\mid M}(\cdot/r)^{a_r}.
$$
Suppose for fixed $\eta>0$ that $D_0\le M^{1/2-\eta}$ and
$$
                \mu(-1)\omega(-1)(-1)^{\mathbf1_{2\mid D_0}}=1.     \tag{1}
$$
For every $\epsilon>0$ and $M$ sufficiently large in terms of $\eta,\epsilon$, the number of distinct normalized **complex** weight-two newforms $f$ of exact level $4M^2$, trivial central character, with finite type
$$
                 \operatorname{sgn}_2\boxtimes
                            \bigotimes_{r\mid M}\pi_{\mu_r}
$$
and $L(f\otimes\omega,1)\ne0$ is $\gg_{\epsilon} M^{1-\epsilon}/D_0$. Here the binary sign is the sign of $\mathrm{GL}_2(\mathbf F_2)=S_3$ and $\pi_{\mu_r}$ is the regular principal series with inverse pair of characters. One also has a proof of the bound $\gg M^{1/2}/(D_0\log^2(2M))$ without a lower bound for adjoint $L$-values.

## 1. The first moment

Use normalized forms $h$ of weight two at $4M$, character $\mu^2$, in the binary sign space. They are new at the odd places by primitivity and at two by the sign condition. For $f=h\otimes\bar\mu$ the local calculation of [R1923 §§2–3](R1923-original-even-and-p-ramified-conductors-and-two-fixed-sign-exclusions.md) holds place by place. Each pair is regular and is still regular after the quadratic change specified in $\nu$. The twist $f\otimes\omega$ has square root of conductor $X=2MD_0$ for $D_0$ odd and $X=MD_0$ otherwise. Its global sign is (1). Indeed its odd principal root numbers at $M$ multiply to $\nu(-1)$, the remaining twist away from $M$ contributes $\omega_0(-1)$ together with the indicated binary correction, and the binary and infinite minus signs cancel. No prime dividing $2M$ has a nontrivial Euler factor in the final twist. Consequently
$$
 L_h=L(f\otimes\omega,1)=2\sum_{\substack{j\ge1\\(j,2M)=1}}
             \bar\nu(j)\omega_0(j)a_j(h)e^{-2\pi j/X}/j.             \tag{2}
$$
Different $h$ give different $f$ since the operation is invertible on automorphic representations.

Use the unnormalized area Petersson norm. For odd $j$ the sign projector on the first-coefficient kernel is $K_{4M,\mu^2}-(2/3)K_{2M,\mu^2}$, with kernel normalization $\sum_h\overline{a_1(h)}a_j(h)/(4\pi\|h\|^2)$ in an orthogonal basis. The projection in [R1921](R1921-original-nonintegral-exclusion-small-imaginary-conductor-all-principal-types.md) and R1923 (7) is local at 2. Explicitly, after $z\mapsto z/2$ the group at two is the full-level kernel and odd frequencies transform by $-1$ under a transposition. The orthogonal projection onto this negative eigenspace comes from the odd coefficient projection. Its non-sign part is the negative line in each copy of the two-dimensional standard representation. Projecting that line onto the fixed space of a distinct transposition and back multiplies by $3/4$ (the two reflection axes meet at angle $\pi/3$). This fixed space corresponds to level $2M$, since in the original variable the extra condition removed is the last factor of two in the lower-left entry. Its norm squared at level $4M$ is twice that at $2M$, giving the factor $(4/3)/2=2/3$. The character at the coprime part is unchanged. This also explains why no assumption on oldforms at the odd primes is needed for the identity.

For $(j,2M)=1$ the ordinary kernels here are both
$$
              \mathbf1_{j=1}+O_\epsilon(j M^{-3/2+\epsilon})
$$
by the squarefree-character Kloosterman and Bessel estimate of [R2059 §1](R2059-uniform-independence-of-original-rotation-fields-and-intersections-of-division-towers.md), using the ordinary Weil bound at 2. Inserting into (2) gives
$$
    \sum_h L_h/\|h\|^2
           =\frac{8\pi}3 e^{-2\pi/X}
                    +O_\epsilon(D_0 M^{-1/2+\epsilon}).            \tag{3}
$$
Choose the exponent in the error smaller than $\eta$. This proves the uniform lower bound in absolute value.

## 2. Multiplicity

Apply the strip argument of [R1947 §2](R1947-short-integral-hecke-operators-and-near-linear-original-height.md) at $4M$. For $y_0=1/(2X)$ the strip $0\le\Re z<1$, $\Im z\ge y_0$ has overlap $O(1+1/(4My_0))=O(D_0)$ on the quotient. In fact a return at height $y$ has lower row satisfying $|cz+d|\le\sqrt{y/y_0}$, with $4M\mid c$, giving the bound by summing over $c$ and $d$. Parseval therefore gives
$$
 \sum_{j\ge1}|a_j(v)|^2 e^{-4\pi j y_0}/j\ll D_0\|v\|^2 .
$$
The right side of (2) defines a linear functional in $v$ with squared norm $O(D_0\log(2X))$ by Cauchy–Schwarz. Bessel's inequality and (3) imply
$$
       \sum_{h:L_h\ne0}\|h\|^{-2}\gg 1/(D_0\log(2X)).               \tag{4}
$$

For the elementary lower bound on $\|h\|^2$ take instead $y_0=1/M$ in the strip. For each prime $l\le\sqrt M$ prime to $2M$, at least one of $|a_l(h)|/\sqrt l$ and $|a_{l^2}(h)|/l$ is at least $1/2$ by the Hecke recursion and $|\mu(l)|=1$. The corresponding distinct terms in Parseval are bounded below by an absolute constant. Removing prime divisors of $2M$ costs $O(\log M)$ primes. The prime number theorem gives $\|h\|^2\gg\sqrt M/\log(2M)$, proving the weaker assertion from (4).

For the stronger assertion use the adjoint lower bound in R1947 §2, with the following uniformity checks. The representation of $h$ has no nontrivial quadratic self-twist. At each odd $r\mid M$ the ratio of the two inertia characters has order greater than two by $\mu_r^4\ne1$, so the twist cannot exchange them and must be unramified. At two the tame cubic inertia pair also permits no ramified quadratic twist, and all other finite places are spherical. A quadratic character unramified at all finite primes of $\mathbf Q$ is trivial. Thus the adjoint lift is cuspidal. The Rankin–Selberg norm computation and Hoffstein–Lockhart lower bound cited there give
$$
                    \|h\|^2\gg_\epsilon M^{1-\epsilon}.
$$
To make explicit the dependence on the number of places, the index is $4M\prod_{r\mid2M}(1+1/r)$. The local correction factors to the adjoint residue and their inverses are bounded by absolute constants per bad place, by temperedness and the degree at most three of the adjoint factor. At odd bad places the normalized coefficient at each prime power has modulus one, and at two it is zero. Thus the total loss is at most $C^{1+\#\{r:r\mid M\}}=M^{o(1)}$. The adjoint conductor is polynomial in $M$ by the local types. Equivalently one can apply the lower bound to the trivial-center form $f$, which has identical adjoint representation. Inserting this bound with a smaller $\epsilon$ into (4) proves the result.
