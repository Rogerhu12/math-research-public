# The least dimension of a geometric power of the original elliptic curve carrying rational $p$-torsion

Status: **Proved**.

Let $E/\mathbf Q$ be non-CM. Suppose its image on $E[p]$ is the full normalizer $G$ of a nonsplit Cartan $C$, for an odd prime $p$. Put $N=p^2-1$. Among all abelian varieties $A/\mathbf Q$ with $A_{\overline{\mathbf Q}}$ isogenous to $E_{\overline{\mathbf Q}}^n$ and $A(\mathbf Q)[p]\ne 0$, the smallest dimension is exactly

$$
                                n=\varphi(N).

$$
The minimum is attained by a $\mathbf Q$-form of $E^{\varphi(N)}$ that becomes isomorphic to that power over $\mathbf Q(E[p])$. The lower bound includes every geometric isogeny degree, also degrees divisible by $p$.

More generally, fix a number field $L\subset\overline{\mathbf Q}$. For $A/L$ geometrically isogenous to $E^n$ put $H=\bar\rho_{E,p}(G_L)$ and $m=|H\cap C|$. Then

$$
 A(L)[p]\ne0\quad\Longrightarrow\quad
 n\ge\varphi(m),\qquad
 N/m\le[L:\mathbf Q].

$$
Here $N/m=[C:H\cap C]$. The assertion over $L$ is a lower bound.

The [remaining-image theorem](R1-exact-remaining-image.md) supplies the full-normalizer hypothesis for every original non-CM exceptional $p>37$. The dimension calculation below uses only the stated image and geometric endomorphism hypotheses.

## The finite Galois action on the homomorphisms

Let $V=\operatorname{Hom}_{\overline{\mathbf Q}}(E,A)$, with its natural $G_L$-action. This is a free abelian group of rank $n$ because $A$ is geometrically isogenous to $E^n$ and $\operatorname{End}_{\overline{\mathbf Q}}E=\mathbf Z$. The action has finite image since a basis of homomorphisms is defined over one finite extension of $L$. Evaluation induces a $G_L$-equivariant isomorphism

$$
          (V\otimes_{\mathbf Z}\mathbf Q_p)\otimes_{\mathbf Q_p}
               (T_pE\otimes\mathbf Q_p)
             \ \simeq\ T_pA\otimes\mathbf Q_p .

$$
Indeed, over the field of definition of a basis, evaluation from $E^n$ is an isogeny. This follows by composing with any geometric isogeny to $E^n$ and observing that the resulting $n$ column vectors form a rational basis of $\mathbf Q^n$. In particular the integral lattices $V\otimes_{\mathbf Z}T_pE$ and $T_pA$ give identical characteristic polynomials for each Galois element. Their reductions give identical characteristic polynomials on $(V/pV)\otimes E[p]$ and $A[p]$, even when the evaluation isogeny has degree divisible by $p$.

Identify $E[p]$ with $\mathbf F_{p^2}$ and $C$ with the multiplicative group acting on this plane. Choose $\sigma\in G_L$ mapping to a generator of $H\cap C$, acting by multiplication by $\alpha$ of order $m$. Its eigenvalues on $E[p]$ are $\alpha,\alpha^p$. An $L$-rational point of order $p$ gives eigenvalue $1$ for $\sigma$ on $A[p]$. The tensor-product characteristic polynomial therefore shows that one eigenvalue on $V/pV$ is $\alpha^{-1}$ or $\alpha^{-p}$, with order $m$ in either case.

The matrix on $V$ is an integral finite-order matrix. Its characteristic polynomial is a product of rational cyclotomic polynomials. A root of unity of order $t$ reduces in characteristic $p$ to order $t/p^{v_p(t)}$: reduction kills the $p$-power roots and is injective on roots of unity of order prime to $p$, by separability of their cyclotomic-order equation. Thus the characteristic polynomial on $V$ has a factor $\Phi_{mp^b}$ for some $b\ge0$. Since $p\nmid m$, the degree of that factor is at least $\varphi(m)$, giving the dimension bound. Finally

$$
       [C:H\cap C]=[CH:H]\le[G:H]\le[L:\mathbf Q].

$$
Here $CH$ is a subgroup since $C$ is normal in $G$. Over $\mathbf Q$ we have $m=N$.

## A form attaining the minimum with a rational point

Choose a generator $c$ of $\mathbf F_{p^2}^{\times}$ and the reflection $s:x\mapsto x^p$. Then

$$
             G=\langle c,s:\ c^N=s^2=1,\ scs^{-1}=c^p\rangle .

$$
Let $U=\mathbf Z[\zeta_N]$. Give this free integral lattice of rank $\varphi(N)$ the action

$$
        c(u)=\zeta_N^{-1}u,\qquad
        s(u)=\sigma_p(u),\quad \sigma_p(\zeta_N)=\zeta_N^p.

$$
These satisfy the displayed relations as $p^2\equiv1\bmod N$. Choose an integral basis, so that the resulting matrices act by group automorphisms of $E^{\varphi(N)}$. Over the finite Galois extension $\mathbf Q(E[p])/\mathbf Q$, descend this power using its usual descent maps composed with these matrices. They form a descent datum since the matrices are integral and defined over $\mathbf Q$. Descent is effective for this projective variety: the tensor product of the translates of a fixed ample line bundle over the group is ample and admits the induced descent datum by permutation of its factors. The group structure and origin descend as well. Denote the resulting abelian variety by $A/\mathbf Q$. Its $p$-torsion has the actual Galois module

$$
                     A[p]=(U/pU)\otimes_{\mathbf F_p}E[p]

$$
with the diagonal action.

The map $U/pU\to\mathbf F_{p^2}$ sending $\zeta_N$ to $c$ is onto: the image has an element of order $p^2-1$. It is a projection onto a field factor since $\Phi_N\bmod p$ is squarefree. This factor is $G$-stable: multiplication by $\zeta_N^{-1}$ acts on its coordinate by $c^{-1}$, and $\sigma_p$ preserves its defining prime ideal and acts on the coordinate by $x\mapsto x^p$. The product of the other factors is stable as well, by the same action on the components. Consequently this factor occurs as a submodule of $U/pU$. It identifies with $E[p]^\vee$ by the perfect trace pairing $(x,y)\mapsto\operatorname{Tr}_{\mathbf F_{p^2}/\mathbf F_p}(xy)$, under which the inverse multiplier is dual to $c$ and Frobenius is dual to itself. The identity in $E[p]^\vee\otimes E[p]$ thus gives a nonzero invariant in $A[p]$, hence a genuine point of order $p$ in $A(\mathbf Q)$.

For the [norm-minus-one graph construction](R2119-a-single-rational-abelian-surface-and-the-global-uniformity-question.md), take one surface $B_\alpha$ for every nonscalar slope $\alpha$ of norm $-1$. There are at most $p+1$ slopes. Each $\operatorname{Res}_{K/\mathbf Q}B_\alpha$ has dimension four and is geometrically isogenous to $E^4$, since both its conjugate factors are geometrically isogenous to $E^2$. The product, any $\mathbf Q$-isogenous form of it, and every $\mathbf Q$-abelian subquotient consequently have geometric $E$-power dimension at most $4(p+1)$. For every sufficiently large original $p$ this is smaller than $\varphi(p^2-1)$: $\varphi(n)\gg n^{2/3}$ follows prime-power by prime-power from $\ell-1\ge\ell^{2/3}$ for $\ell\ge5$, absorbing the factors at 2 and 3 in one absolute constant. Hence even this entire product and its stated subquotients have no rational $p$-torsion.

The result concerns all geometric powers of the fixed original elliptic curve. Its rational point occurs in a dimension growing with $p$. For fields of bounded degree, $m\ge N/[L:\mathbf Q]$ tends to infinity with $p$, and so does $\varphi(m)$. Thus no fixed-dimensional geometric power, including the graph quotients of the original curve, can supply rational $p$-torsion over bounded-degree fields for arbitrarily large original exceptional primes. This gives no absolute upper bound for the original prime itself.
