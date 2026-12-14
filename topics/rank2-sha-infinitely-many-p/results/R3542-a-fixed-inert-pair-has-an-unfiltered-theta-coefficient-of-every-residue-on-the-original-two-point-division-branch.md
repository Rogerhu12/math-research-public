# R3542 — A fixed inert pair has an unfiltered theta coefficient of every residue on the original two-point division branch

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-fixed-inert-pair-has-an-unfiltered-theta-coefficient-of-every-residue-on-the-original-two-point-division-branch.md)。以下保留全部证明正文。

# A fixed inert pair has an unfiltered theta coefficient of every residue on the original two-point division branch

Let $k,\chi,\eta,\delta=\eta\chi$ and $K_0=\mathbf Q(\sqrt{-82})$ be as in the [mixed inert-prime formula](../notes/2026-12-14-a-second-weight-one-product-removes-the-bernoulli-term-and-all-but-two-distinct-inert-primes-from-the-original-quadratic-symbol.md). Let $E=E_{41}$ be the original rational curve. There exist two fixed distinct primes $r,s>41$, inert in $K_0$, with the following property. For all sufficiently large study primes $p$ splitting in a fixed finite Galois number field, the **unfiltered first term** of the coefficient of $j(r)j(s)$ in that formula takes every value in $\mathbf F_p$ as $q$ varies over primes subject to all the following conditions:

* $q=5\bmod8$, $\chi(q)=-1$, and $E[p]$ splits completely at $q$;
* the two original independent rational points have any prescribed translation coordinates on the split division branch, including a unit wedge;
* the marking $j:\mathbf F_q^\times\to\mathbf F_p$ may have $j(\ell)=0$ for every prime $\ell\le41$ and arbitrary prescribed values at $r,s$.

With one choice of identification of $\mu_p$ with $\mathbf F_p$, these angular marks mean the usual $p$-th-power residue symbols. The coefficient refers to its integer before multiplying by the two prescribed labels. It consists of both orders $(r,s),(s,r)$ with the first powers of both primes in the ideal expansion below. The remaining odd powers and the other pairs are present in the full original formula.

## A family of fixed theta series

Let $\Theta_0=E_{1,\delta}$ and $\Theta_\gamma=E_{\eta,\chi}$, in the first-coefficient-one normalization. The positive coefficients of $\Theta_0$ count integral ideals of $K_0$ by norm, by the quadratic Euler factors. At $2,41$ each local coefficient is one. For a norm index $v$ the corresponding coefficient of $\Theta_\gamma$ is that of $\Theta_0$ times $\chi(v/41^{v_{41}(v)})$. This follows by twisting at good primes and checking the unramified divisor variable at $41$; $\eta(41)=\chi(2)=1$. It is the quadratic genus-character weight, equivalently the factorization $L(\eta,s)L(\chi,s)$ for this genus row.

For odd powers $A=r^{2a+1}$, $B=s^{2b+1}$ put
$$
 P_{A,B}=\operatorname{Tr}_{41}\big(\Theta_0(Az)\Theta_0(4Bz+1/2)\big).
$$
The half-translation on the second factor is $2\Theta_0(8Bz)-\Theta_0(4Bz)$ since $a_{2n}(\Theta_0)=a_n(\Theta_0)$. Thus the product has trivial character and level dividing $64\cdot41 AB$. The normalized primitive $41$-Fricke switch sends it to
$\chi(rs)\Theta_\gamma(Az)\Theta_\gamma(4Bz+1/2)$. Indeed the two quadratic Gauss factors multiply to $41$, $\eta(41)=1$, and the two dilations give $\chi(AB)=\chi(rs)$; using $8B$ instead of $4B$ does not change this factor. Therefore for $q$ away from $2,41,r,s$
$$
 a_q(P_{A,B})=
 a_q\big(\Theta_0(Az)\Theta_0(4Bz+1/2)\big)+
 \chi(rs)\,a_{41q}\big(\Theta_\gamma(Az)\Theta_\gamma(4Bz+1/2)\big).   \tag{1}
$$
Both terms only use positive indices in both factors: otherwise $r$ or $s$ divides $41q$.

The entire scalar coefficient in the mixed formula for the fixed unordered pair $\{r,s\}$ is
$$
          -2\sum_{a,b\ge0}a_q(P_{r^{2a+1},s^{2b+1}}
                              +P_{s^{2b+1},r^{2a+1}}).                \tag{2}
$$
The sum is finite at each $q$. Indeed if $v_r(n)=e$ is odd and $r$ is the only inert prime of odd multiplicity, then
$$
       \sum_{a\ge0,\,r^{2a+1}\mid n}
                a_{n/r^{2a+1}}(\Theta_0)=w(n)(e+1)/2
$$
with the notation of the mixed formula. At all other indices the same sum is zero, apart from the excluded $q$-factors which cannot occur in a positive representation here: if $q$ divides both variables at $41q$ then their quotients are at most $41<r,s$. Applying this identity on both variables in (1) gives (2), with $(-1)^m$ coming from the half-translation. In the second term $\chi(rs)$ restores the two removed odd powers in the genus weights. In particular
$$
                  P=P_{r,s}+P_{s,r}                                   \tag{3}
$$
is a fixed weight-two form of level dividing $64rs$, independent of $q$ and of $p$, and $-2a_q(P)$ is the first term asserted above.

## A coefficient that survives all original-CM twists

Choose primes $Q,r,s$ in the following pattern:
$$
    r+4s=41\cdot441Q,\qquad r>s>441Q,\qquad
    Q=5\bmod8,\quad s=3\bmod8,\quad\chi(Q)=\chi(s)=-1 .
$$
These conditions imply $r=1\bmod8$ and $\chi(r)=\chi(-4s)=-1$, hence $\delta(r)=\delta(s)=-1$. There are infinitely many such triples. Apply the complexity-one prime linear forms theorem to the three pairwise nonparallel affine forms $Q,s,18081Q-4s$ on two variables after fixing unit classes modulo $8\cdot41$ as above. For $3$ and $7$ the coefficient of $Q$ in the third form vanishes, causing no obstruction when $s$ is a unit. For other primes outside the fixed progressions the union of three proper lines does not cover the residue plane (and $2,3$ have already been treated). The cone, for example $1000Q<s<1100Q$, satisfies the strict inequalities and has positive area in expanding boxes. Thus the local factors and the real volume are positive. Fix one such triple. [Green–Tao, *Linear equations in primes*](https://annals.math.princeton.edu/2010/171-3/p08)

Set
$$
              H=T_7^2(T_3^2-16)P=(T_{49}+7)(T_9-13)P.               \tag{4}
$$
This is an operator on the fixed weight-two form (3). The Eisenstein systems at trivial character and level $64rs$ arise from pairs $\nu,\bar\nu$ with $\operatorname{cond}(\nu)^2\mid64rs$, or the usual weight-two trivial-character combination. Thus $\operatorname{cond}(\nu)\mid8$ and $a_3=\pm4$, so (4) kills all Eisenstein systems. There is no contribution from the original CM system or any CM system at all. Indeed a primitive form of trivial character ramified at $r$ or $s$ would be Steinberg there (the exponent is one); automorphic induction from a quadratic character field has zero monodromy operator and cannot be Steinberg. A CM constituent must therefore lie at a level dividing $64$. The cusp spaces there are the old lifts of $k$ and the new $k\otimes\eta$, both CM by $\mathbf Q(i)$. They have $a_7=0$. The good Hecke operators used here commute with all old inclusions.

There is a direct primitive coefficient of $H$. At $j=Q,7^2Q,3^2Q$, all positive representations contributing to $a_j(P)$ in (1) have minimum possible sum $r+4s>41j$. At $j=441Q$ the only one is the solution of $41j=r+4s$ using the indicated order and the first coefficient of each series. The reversed minimum $s+4r$ is larger. All these indices and their $41$ multiples are prime to $rs$, so there are no terms from a constant. Since $\chi(rs)=1$ and the first coefficient of the shifted row has negative sign, we obtain
$$
                        a_Q(H)=a_{441Q}(P)=-1.                      \tag{5}
$$
This proves nonzero non-CM content over characteristic zero. The squares in (4) ensure that its eigenvalue is invariant under twisting by a quadratic Dirichlet character, an additional property needed to transfer (5) back to the unfiltered (3).

## Keeping the original division and Kummer data

Here and below we use the arithmetic Frobenius convention with determinant the cyclotomic character. Expand the fixed $P$ using primitive newforms and their degeneracies over a fixed number field of coefficients. At a good prime only unshifted lifts contribute. Enlarge a fixed finite Galois extension $F/\mathbf Q$ to contain the coefficient and conjugation fields, the inner-twist character fields, the Dirichlet character fields of the Eisenstein part, $\mathbf Q(\zeta_{328})$, and the finitely many twist character fields comparing its constituents. Denominators of the fixed expansion and the bad primes of the representations can all be excluded. We take sufficiently large $p$ splitting completely in $F$; this gives infinitely many study primes.

We recall precisely the residual independence needed for the non-CM constituents. Choose representatives up to Galois conjugation and Dirichlet twist. On $G_F$, outside a finite set of $p$, the joint image contains independent $\operatorname{SL}_2(\mathbf F_p)$ factors for the split places of the fields fixed by inner twists. Components related by an inner twist have conjugate matrices on $G_F$, and at a chosen external coset their traces differ by the corresponding fixed finite character. This is the split-prime instance of the Ribet–Momose large image theorem and the finite-product independence argument of Loeffler. More explicitly, the single-form group uses its inner-twist fixed field; for different representatives, a persistent projective diagonal between two of these factors would identify the corresponding conjugates up to twist. Surjectivity to the full product of derived groups follows from the pairwise result and the simplicity of $\operatorname{PSL}_2(\mathbf F_p)$, with its $\operatorname{SL}_2$ lift. Restricting further to a fixed finite extension costs bounded index and preserves these factors for sufficiently large $p$. [Loeffler, *Images of adelic Galois representations for modular forms*, §§2–3](https://arxiv.org/abs/1411.1789)

Fix a lift of arithmetic Frobenius at $Q$ in $G_{\mathbf Q}$ and use its restriction as the finite coset on $F$. The modular representations used at $Q$ and the fixed congruence characters are unramified there, even if the auxiliary number field contains additional ramification. It has the required residue classes at $8$ and $41$. In the reduction of (3), collect the trace coefficients on this coset for each independent non-CM factor. For a set of embeddings related by an inner twist or forms differing by a Dirichlet twist, use one trace and the sum of their coefficients multiplied by their twist values at $Q$. All twists comparing two trivial-nebentype forms are quadratic. The eigenvalue
$$
                        a_7(h)^2(a_3(h)^2-16)
$$
is the same across this collection after its fixed embeddings are used: both $3$ and $7$ are good and the twist signs square to $1$. At least one collected trace coefficient of the **unfiltered** $P$ is nonzero modulo $p$. Otherwise (4), in which both the Eisenstein part and the CM part vanish, would also have all collected trace coefficients zero on this coset, contradicting (5). This argument at $Q$ selects an active independent factor and imposes no division condition on $Q$ itself.

The original CM torsion field over $\mathbf Q(i)$ is abelian, and the point-division and rational radical fields are solvable over it. Fixing all of these data therefore preserves the independent product of perfect $\operatorname{SL}_2(\mathbf F_p)$ groups: the quotient of a perfect product by its intersection with the image of the further kernel would be solvable and perfect, hence trivial. This argument is applied on $G_F$, which already fixes the relevant twist fields. The initial coset with the required markings exists. For clarity, at split $p$ unramified in the fixed $F$, the two ordinary inertias over $\mathbf Q(i)$ give the two full Cartan axes even after restriction to $F$. They allow the original $E[p]$ action to be set to identity on the selected fixed coset. The Kummer module of the two independent points supplies both translation coordinates on each CM line for sufficiently large $p$ by point saturation and the scalar inflation–restriction argument on the division field. Passing to the fixed $F$ does not change this for large $p$ (restriction followed by corestriction has fixed prime-to-$p$ degree). The radicals of the fixed rational primes $r,s$ are independent by their valuations. They also separate from the elliptic translations: at good $r,s\ne p$ the latter are unramified, and at the remaining fixed small primes the usual independence of rational radical and CM Kummer characters, or their distinct Cartan characters, gives the simultaneous zero marks. Here the cyclotomic character on rational radicals is the product of the two axes, distinct from either single CM line. The argument for the two point coordinates and the twist coset is given in the [original elliptic marking construction](../notes/2026-12-14-one-integral-closed-cycle-on-the-genus-one-modular-curve-for-the-rank-two-twist-at-41-and-the-two-distinct-hecke-intersection-degrees.md). Keeping the rational radical marks and point translations fixed means keeping only a solvable quotient once $F$ is fixed.

Now the cyclotomic determinant is $1$. In each independent non-CM factor, multiplying the selected matrix by arbitrary $\operatorname{SL}_2(\mathbf F_p)$ makes its trace range over $\mathbf F_p$. Indeed matrices of any specified trace and determinant one exist, by a companion matrix. These variations are independent. The Eisenstein and CM contributions stay fixed because the determinant, the finite characters, and the original CM torsion are fixed. Varying the one nonzero collected trace coefficient of $P$ while keeping the others fixed thus makes $a_q(P)$ attain every desired residue. Chebotarev realizes each choice by a positive-density set of auxiliary primes, with the markings understood up to the compatible choices of bases. Multiplication by $-2$ gives the assertion about the first term of (2).

The Hecke action in (4) concerns a single fixed coefficient form constructed before varying $q$. Its role is to certify a nonzero trace coefficient in (3). Acting by $T_7$ on the old form $k$ in the trace at a fixed angular conductor would kill $k$. The surjectivity proved here allows the original two-point regulator marking to be held constant while a genuine summand varies through every residue. It leaves open the combined contribution of higher odd powers and of all remaining pairs in the native quadratic coefficient.
