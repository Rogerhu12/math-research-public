# R2499 — One exterior prime reads the genuine ordinary central derivative to every prescribed precision

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-exterior-prime-reads-the-genuine-ordinary-central-derivative-to-every-prescribed-precision.md)。以下保留全部证明正文。

# One exterior prime reads the genuine ordinary central derivative to every prescribed precision

Let $F$ be the fixed good-reduction field of the [original integral CM point towers](../notes/2026-12-11-the-original-ordinary-tangent-in-the-fixed-companion-tate-line-of-a-global-system-of-quasi-canonical-points.md), and let $r=\alpha\rho$ be any sufficiently large study prime on the strong split ray. The original numerator and reference are $C=s_{225}$ and $V=s_{5625}/s_{5625}(0)$, with physical ordinary transforms $I_C,I_V$. Put
$$
                 D_r=I_C'(0)/I_V(0)\in\mathbf Z_r
$$
in the common marked normalization. Equivalently this is the ratio digit obtained below; any common unramified scalar extension used for the physical comparison gives the identical equality.

For every $n\ge1$ there is a point-independent ray class and a degree-one prime in that class with underlying rational prime $q$ satisfying
$$
                         \log q\ll_F (r-1)r^{2n-1}(n+1)\log r .             \tag{1}
$$
At $q$ the residue field of the actual primitive conductor-$r^{n+1}$ CM orbit is $\mathbf F_q$ and the full $r^n$-torsion of $E_1:y^2=x^3+1$ is rational. In the cyclic quotient $E_1(\mathbf F_q)/[\alpha^n]$ the two explicit point sums below satisfy
$$
               P_{C,0}=0,\qquad P_{V,0}\text{ generates},\qquad
                       P_{C,1}=[D_r\bmod r^n]P_{V,0}.                     \tag{2}
$$
In particular this reads the first derivative even when it is divisible by $r$. A nonzero point $P_{C,1}$ at any precision proves finiteness of the full usual $\Sha(E_{225}/\mathbf Q)[r^\infty]$. A finite set of strong study primes, with arbitrary individual precisions, can use a single exterior $q$. For each fixed $r$ the local element defining the ray conditions can be chosen once, at all precisions.

## An integral first-order specialization

Write $\vartheta=\Psi_\alpha(E_1)/\Psi_\rho(E_1)$, $\eta=[\bar\vartheta]$, $\ell(a)=\log(a^{r-1})/\log(1+r)$, and $T_+=(1+r)^{1/(r-1)}-1$. For the old field $F$ both original point towers $z_S$ have coefficients $T_\alpha E_1\otimes\eta^{-1}(1+T)^{-\ell(\vartheta)}$. In the algebra
$$
     A_n=(\mathbf Z/r^n)[\epsilon]/(\epsilon^2),\qquad
                    1+T=(1+T_+)(1+\epsilon)
$$
the Galois character becomes
$$
                  \Psi_\rho(E_1)\big(1-\ell(\vartheta)\epsilon\big).
$$
Let $B_n$ be its field of definition in the sense of the kernel of this finite character over $F$. Equivalently fix $\Psi_\rho\bmod r^n$ and $\ell(\vartheta)\bmod r^n$. Then $B_n/F$ is abelian, unramified outside $r$, with degree at most $(r-1)r^{2n-1}$. Over $B_n$, the specialized $z_S$ are actual homomorphisms into the additive group of $A_n$ in any common Tate basis. Independent changes of cocycle representatives leave all these homomorphisms unchanged.

At the original study place the local Iwasawa cohomology is free of rank one with generator $z_V$, and $z_C/z_V=I_C(U_-(T))/I_V(U_-(T))$, where $1+U_-(T)=(1+T)/(1+T_+)$. These statements apply to the local images. Thus in this specialization the *exact* local ratio is
$$
                          \epsilon D_r\bmod r^n,                           \tag{3}
$$
since $I_C(0)=0$ and $I_V(0)$ is a unit. On a local element fixing the coefficient representation the evaluation equality from (3) holds literally because coboundaries are zero there.

## A common local commutator

Let $u=\bar\Psi_\rho(\operatorname{Frob}_r)\ne1$, $d$ its order, and $L/\mathbf Q_r$ the unramified extension of degree $d$. Choose $\xi\in\mathbf F_{r^d}^\times$ with $\xi^r=u\xi$, with any integral lift. Let $\tau\in I_L$ be any lift of the local Artin image of $1+r\xi$ in $G_L^{\rm ab}$, and $g$ a lift of arithmetic Frobenius over $\mathbf Q_r$. Put $h=[g,\tau]$. This construction involves the residual Tate character and no evaluations of either point. In the chosen decomposition subgroup it belongs to the closed commutator and hence fixes every abelian extension of $F$.

The residual augmentation of $z_V(h)$ is nonzero. Indeed the residual local coefficient at the center is the nontrivial unramified character with Frobenius $u$, and the class $z_V$ is a local Iwasawa generator. Its residual class is nonzero on $G_L$ by prime-to-$r$ restriction. The unramified local cohomology on the original field is zero, so its ramified part is nonzero. More explicitly, if the restriction to inertia were zero it would be an unramified class. The restriction to $G_L$ is a homomorphism and its restriction to units kills $1+r^2\mathcal O_L$, since every such unit over the unramified field is an $r$th power in $1+r\mathcal O_L$. On $U_L^1/U_L^2$ the residue Frobenius-equivariant functional is nonzero and has target character $u$. The normal basis theorem gives each character of the cyclic group of order $d\mid r-1$ exactly once in $\mathbf F_{r^d}$. Therefore it is nonzero on $\xi$. The cocycle identity now gives $z_V(h)=(u-1)z_V(\tau)$ on the residual augmentation, which proves the assertion. In particular at every $n$ the $A_n$ reading of $z_V(h)$ is a unit and that of $z_C(h)$ is $\epsilon D_r z_V(h)$.

## One ray class and simultaneous primes

The translation extensions defined by these homomorphisms are abelian over $B_n$ with exponent dividing $r^n$. They are unramified away from $r$ by the integral point-tower construction. The modulus $r^{n+1}\mathcal O_{B_n}$ contains their conductors. Indeed at a place of absolute ramification index $e_w$ above $r$, every element in $1+\mathfrak m_w^{(n+1)e_w}$ has an $r^n$th root: take its logarithm, divide by $r^n$, and exponentiate at valuation at least $e_w>e_w/(r-1)$. Finite class field theory therefore applies without a conductor bound for any individual modular point.

Fix a place of $B_n$ under the selected local embedding. Take the image of $h$ in its local abelianization and then in the global ray group, and take the identity idèle components at all other places. This specifies the ray class before using $z_C,z_V$. Use its arithmetic Artin convention consistently. The two specialized translations on any prime in the class are exactly their indicated readings. The tame degree-$r-1$ orbit field $F_1$ also splits there: its compositum over $B_n$ has tame conductor contained in the modulus and the same $h$ fixes it. A fixed set of unwanted primes can be put into the modulus with identity residues.

For a simultaneous set of study primes take $B$ the compositum of the corresponding $B_n$ over $F$. Use each local $h_r$ at one chosen place of $B$ above its original marked $r$ place. Each belongs to the commutator in $G_{F_v}$ and therefore lies in the appropriate local subgroup of $G_B$, regardless of additional unramified residue degrees from the other fields. Place all these local images in the same idèle, and use modulus $\prod_r r^{n_r+1}\mathcal O_B$. The cohomology of any other tower is unramified at that place, so evaluation on $h_r$ contributes zero to it. The tame fields for every study prime still split, since the entire compositum of coefficient and tame fields is abelian over $F$ and the elements used in the idèle are commutators. The first-level orbit extensions are unramified or tame and hence included in the ray extension after this base change.

Choose an absolute degree-one prime ideal of $B$ in this class away from the fixed exceptions. Thorner and Zaman's [least-prime theorem, (1.3) and Theorem 1.1](https://arxiv.org/pdf/1604.01750) applied to the abelian ray extension gives
$$
                     \log q\ll_F [B:F]\sum_r(n_r+1)\log r .              \tag{4}
$$
In fact the Hecke conductors divide the displayed modulus. The abelian coefficient fields over $F$ have local conductor exponent at most $n_r+1$ at the respective study places, since the defining characters use the two Tate characters modulo at most $r^{n_r+1}$, ordinary cyclotomic inertia up to unramified twist, and no ramification outside these good places. The same conductor bound holds for characters of the compositum. Thus $\log\operatorname{rd}(B)\ll_F\sum_r(n_r+1)\log r$, and the term $[B:\mathbf Q]\log[B:\mathbf Q]$ in the least-prime bound also satisfies (4) by the degree bounds above. This proves (1) in the one-prime case.

## Finite point sums and the usual primary

Work at the chosen degree-one prime for a fixed $r$. The finite group $\Gamma_n=(1+r\mathbf Z_r)/(1+r^{n+1}\mathbf Z_r)$ acts on the conductor-$r^{n+1}$ field with its tame part removed. Triviality of its Frobenius label follows from $\ell(\vartheta)\equiv0\bmod r^n$ and splitting of $F_1$. Also $\Psi_\rho\equiv1\bmod r^n$ and then $\Psi_\alpha\equiv1\bmod r^n$, so the claimed torsion is rational. Take the actual stabilized tame point $Y_{S,n+1}$ of the tower: use the original coefficient row at the original embedding, apply the tame exponent-one projection, rotate the level-$k$ labels by $\rho^{2k}$, subtract the corresponding lower-layer term times $\rho^{-1}$, and multiply by $\rho^{-(n+1)}$, exactly as in equation (4) of the integral tower construction. All these operations are integral on the connected primary completion.

For $\delta\in\Gamma_n$ take its positive principal-unit representative $a_\delta$ modulo $r^{n+1}$. In $E_1(\mathbf F_q)/[\alpha^n]$ form
$$
 \begin{split}
     P_{S,0}&=\sum_{\delta\in\Gamma_n}
                       [a_\delta^{-1}]\,\overline{\delta Y_{S,n+1}},\\
     P_{S,1}&=-\sum_{\delta\in\Gamma_n}
             [\ell(a_\delta)a_\delta^{-1}]\,\overline{\delta Y_{S,n+1}} .
 \end{split}                                                         \tag{5}
$$
Take scalars modulo $r^n$ in (5). There is no division by the wild degree. To verify the formula, first use the finite group ring. On an element fixing the orbit and the torsion the Shapiro class is the sum of the Kummer readings of $\delta Y_{S,n+1}$ times $[\delta]^{-1}$. The identity coefficient is the finite-layer class; conjugating the input multiplies its output by the Tate character times the inverse tautological action, which fixes the indexing of all translates. Equivalently this is the coset expression for finite Shapiro and is compatible under corestriction. The finite specialization here factors through that group ring: $(1+T)^{r^n}$ maps to one, and $[\delta]^{-1}$ maps to $a_\delta^{-1}(1-\ell(a_\delta)\epsilon)$. This gives the two coefficients in (5), including the sign. Tame projection has already been performed on $Y$.

Finite-field Kummer identifies the cyclic quotient in (5) with the common cyclic translation line by arithmetic Frobenius evaluation, since all $\alpha^n$ torsion is rational and $H^1(\mathbf F_q,E_1)=0$. Therefore (3) and the unit of the reference augmentation give (2). In particular the family tests $D_r\ne0$ in characteristic zero and keeps more information than a test of its first digit alone.

Finally a nonzero $D_r$ gives a simple zero of $I_C$ at the physical center. The [ordinary unary divisor comparison](../notes/2026-12-12-the-complete-zero-divisor-and-unit-content-of-the-original-ordinary-unary-measure.md), with its unit group-coordinate change, gives an order-two zero of the original Katz branch. The usual-primary corank is bounded above by that order by the anticyclotomic characteristic ideal and augmentation argument in [the ordinary Hamilton criterion](../notes/2026-12-09-the-ordinary-hamilton-logarithm-and-the-usual-primary-group-of-the-curve-with-coefficient-225.md). The rational rank is two, so its full usual primary is finite. This is a sufficient condition at each study prime; the construction does not supply nonzero digits for infinitely many distinct $r$.
