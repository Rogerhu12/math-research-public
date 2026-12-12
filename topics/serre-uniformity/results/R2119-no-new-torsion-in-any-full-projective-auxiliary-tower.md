# Torsion over composita of full projective towers

Let $E/\mathbf Q$ be elliptic and $\mathcal R$ any set of primes $r\ge5$ at which the projective image on $E[r]$ is full. Write $M$ for the compositum of the fields $\mathbf Q(\mathbf P(E[r^k]))$ for $r\in\mathcal R$, $k\ge1$. The projective points at depth $k$ are cyclic subgroups of order $r^k$. Put $r^*=(-1)^{(r-1)/2}r$.

Let $A/\mathbf Q$ be an abelian variety with rational endomorphisms $T_q$ at almost all primes satisfying Eichler–Shimura at good reduction, in the form $T_q=\mathrm{Fr}_q+q\,\mathrm{Fr}_q^{-1}$ on prime-to-$q$ torsion, for arithmetic Frobenius. This includes the original normalizer Jacobian $J$ and the one-line Jacobians by [the good-prime correspondence calculation](R2119-no-torsion-loss-at-any-prime-of-the-cuspidal-norm-character.md), and it passes to Hecke-stable abelian subvarieties and quotients by the Tate module identity in characteristic zero.

**Theorem (proved).** One has
$$
 A(M)_{\rm tors}
     = A\big(\mathbf Q(\sqrt{r^*}:r\in\mathcal R,\ A
                         \text{ has bad reduction at }r)\big)_{\rm tors}.
$$
In particular for $J=\operatorname{Jac}(X_{\rm ns}^+(p))$ and $p\notin\mathcal R$ this group is $J(\mathbf Q)_{\rm tors}$. The first assertion needs no coprimality between a torsion order and any group order, nor any assumption of semisimplicity in residual characteristic.

## Projective groups

It suffices to use a finite set and finite depths $k_r$. The Galois group is the product of $G_r=\mathrm{PGL}_2(\mathbf Z/r^{k_r})$. Here are details. The commutators at a single prime have square determinant and project onto $\mathrm{PSL}_2(\mathbf F_r)$. The preimage of this commutator subgroup in $\mathrm{SL}_2(\mathbf Z/r^{k_r})$ therefore surjects modulo $r$. To see the lifting, the $r$-th power of any lift of $1+e_{12}$ is $1+r e_{12}$ modulo $r^2$. In expanding the correction term to the power, the sums of $1,i,i^2$ over $\mathbf F_r$ vanish since $r\ge5$. Conjugation supplies the whole trace-zero layer, since the two off-diagonal matrices and a conjugate with nonzero diagonal span it. Further $r$-th powers generate the analogous layers successively. Thus the square-determinant subgroup $H_r$ is contained in the image, and the other coset occurs by the Weil pairing. The projective action on lines is faithful by testing the coordinate lines and their sum.

The $H_r$ are perfect, since the elementary upper and lower unipotents generate over the local ring and are commutators with a determinant-one diagonal having ratio different from one modulo $r$. Hence the only nontrivial simple quotient of $G_r$ is the determinant squareclass of order two. Indeed in a nonabelian simple quotient the normal congruence $r$-group dies, and modulo $r$ the simple $\mathrm{PSL}_2$ is of index two with trivial centralizer, so that no such quotient exists. Explicitly a kernel missing $\mathrm{PSL}_2$ must centralize it and hence be trivial. These determinant characters cut out the independent quadratic fields $\mathbf Q(\sqrt{r^*})$ by the Weil pairing and the quadratic Gauss sum. The product assertion follows inductively by the subdirect product lemma, since any nontrivial common quotient gluing a new factor to the preceding product would have a simple quotient, identifying its quadratic character with a product of the previous ones.

## Two elements of the derived group

Write $M_0$ for this finite compositum and $G$ for its Galois group. For a prime $s$ and $a\ge1$ put $W=A(M_0)[s^a]$. For **every** $g\in[G,G]$ the operator
$$
                              g+g^{-1}
$$
on $W$ commutes with $G$. In fact $(g,1)$ is compatible on the compositum with $\mathbf Q(\mu_{s^a})$, since the intersection with the cyclotomic field is abelian. Chebotarev gives a good $q\ne s$ with this Frobenius after choosing a place. On $W$ the operator is $T_q$ by injectivity of prime-to-$q$ specialization and $q\equiv1\bmod s^a$. It therefore commutes with $G$. We use the classical Chebotarev density theorem, in the same form as in the linked correspondence calculation.

Fix a single factor and take the identity in every other one. For odd $s$, the projective image of $\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$ is an involution $g\in H_r$. Thus $2g$ commutes with $G$ on $W$ and so does $g$. Its commutators with $H_r$ act trivially. Their normal closure maps onto $\mathrm{PSL}_2(\mathbf F_r)$ since the involution reduces to a noncentral element of that simple group. By the lifting argument above the normal closure is $H_r$.

For $s=2$, take $g$ to be the upper elementary unipotent of parameter one, of order $r^{k_r}$. In $G_r$ it is conjugate to $g^2$ by a unit diagonal. Hence on $W$ we have
$$
                       g+g^{-1}=g^2+g^{-2}.
$$
Multiplication by $g^2$ gives $(g-1)(g^3-1)=0$. The order of $g$ is prime to six. The averaging idempotent for $\langle g\rangle$ splits $W$ into its invariant submodule and a complement. On the latter both $g-1$ and $g^3-1$ are injective, since $g^3$ generates the same group. Thus the complement is zero. Conjugates of this unipotent generate $H_r$, so this group acts trivially also at two.

We have proved descent to the compositum of the determinant quadratic fields. At each $r\in\mathcal R$ where $A$ has good reduction, this latter extension has ramification index two and its inertia flips just the $r$-th square root. Reduction is injective on all torsion there, since the formal group logarithm is injective on the maximal ideal for absolute ramification index $2<r-1$. For instance the homogeneous term of degree $d$ in the logarithm has denominator dividing $d$, by integrating the integral invariant differentials along a radial parameter. For every input of minimum valuation $u\ge1/2$, terms of degree $d>1$ have valuation at least $du-v_r(d)>u$. Thus inertia acts trivially. Removing all these factors proves the theorem.
