# The exact adjacent Hasse defect and a nonzero wild case at every level from four onward

**Proved.** Let $p>37,\ p\equiv5\bmod8,\ D=pd$, with $d$ fundamental, prime to $p$, and $(d/p)=-1$. Use the signed twist and its adjacent isogeny $\psi:B\to A$, with rational kernel point $P_B$. For $n=1$ the locally trivial cohomology of $B[2^n]_\lambda$ vanishes in degrees one and two. For every $n\ge2$ the two kernels each have order two if all three conditions below hold, and vanish otherwise.

1. An odd prime $q\ne p$ has odd valuation in $D$.
2. The dyadic squareclass of $2D$ is $1$ or $-1$.
3. At every odd $q\ne p$ of odd valuation in $D$, $2D$ belongs to the local $\psi$-Kummer image on $A$.

The nontrivial degree-one generator is $\chi_{2D}P_B$, already locally zero on $B[4]_\lambda$, persisting at every higher level. These are Hasse kernels for the finite modules. On the actual original locus item 2 only permits $D_2=2$, by [the six-type theorem](R2119-the-binary-root-number-is-determined-by-the-odd-true-poles-and-the-norm-p-class-survives-at-every-original-point.md).

For example $d=-8q,\ q\equiv3\bmod8,\ q\equiv1\bmod p$ gives $D_2=2$; its one outside prime is a $3\bmod4$ split pole with full isogeny image. The modular twist has the nontrivial defect for every $n\ge2$. These conditions agree with the original $K=\mathbf Q(\sqrt{-2})$ and its positive pole sign. For $q\equiv7\bmod8,\ q\equiv-1\bmod p$, the other original pole sign agrees, but $D_2=10$ and the defects vanish. Dirichlet gives infinitely many modular parameters in either family; existence of exceptional original points is a separate question.

## Necessity and uniqueness

By [the adjacent Hasse bound](R2119-a-two-primary-hasse-principle-on-the-adjacent-isogenous-factor-for-all-the-moving-shift-and-integral-dyadic-families.md), at $n\ge2$ every locally trivial class is $\chi_x P_B$ for $x\in\langle-1,2,p,D\rangle$, with the generator $-1$ a global coboundary. An outside odd prime is necessary. The $p$-condition forces $x=2Dp^u$ modulo $-1$. In particular the field of $D$ is disjoint from the untwisted tower. Choose an absolute Galois element having the same untwisted image as a primitive positive inertia matrix $\left(\begin{smallmatrix}1&t\\0&1\end{smallmatrix}\right)$ at $p$ but with trivial $\chi_D$, using this disjointness. Its characters of $2,-1$ are trivial by the determinant, whereas its action on $\sqrt p$ is nontrivial. Its twisted adjacent matrix has upper entry $2t$ and diagonal entries one. Its difference from identity has image on the first line, while $P_B$ is on the second line by [the exact index calculation](R2119-the-exact-signed-two-adic-index-and-an-explicit-mod-four-character-on-the-adjacent-lattice.md). Thus $u=1$ would give a nonzero cyclic restriction, contradicting Chebotarev and local triviality. This leaves only $2D$. Its dyadic and odd local conditions follow from the adjacent Hasse bound.

When the outside prime exists, $\chi_{2D}P_B$ is globally nontrivial at every $n\ge2$. Indeed the only global invariants of $\psi(B[2^n]_\lambda)\subset A[2^n]_\lambda$ are zero and $P_A$, since the one rational two-point of $A$ has the nonzero opposite connecting class and cannot be doubled rationally. Its connecting character in this sequence is $-1$. The outside-ramified $2D$ equals neither trivial character.

## Local sufficiency

The exact index calculation identifies $\chi_{2D}=\theta\circ\rho_{g\otimes\chi_D}$ and proves that $\theta P_B$ is cyclically trivial at level four. All good odd places for the twist are unramified for the cochain and module, giving local triviality via their procyclic quotient. At infinity the absolute Galois group is cyclic.

At a ramified odd $q\ne p$, the original signed factor has good reduction and the quadratic twist ramifies. All local primary points on the twist have order dividing two: after good reduction over the ramified quadratic extension, prime-to-$q$ torsion injects on reduction and the sign negates it. Hence item 3 is witnessed by an $A[2]_\lambda$-point. A geometric $\psi$-preimage of that point has order dividing four, so its coboundary trivializes the cocycle in $B[4]_\lambda$. At two item 2 gives zero or the connecting character of $P_A$, again with a four-torsion trivialization.

At $p$ the cancellation of the unramified Steinberg sign gives topological generators of the image in the adjacent local basis
$$
 S=-\begin{pmatrix}1&2t\\0&1\end{pmatrix},\quad t\text{ odd},
                  \qquad U=\operatorname{diag}(p,1).
$$
These are the primitive tame inertia and the Frobenius adjusted to have zero upper entry. The squareclass $2D$ equals $p$ locally since $(2d/p)=1$. Its character is nontrivial on $S$ and trivial on $U$, by the residual upper-entry character of the source as in the signed tower theorem. In $B[4]_\lambda$ the single vector $v=(1,1)^{\mathsf T}$ has $(S-I)v=(0,2)^{\mathsf T}=P_B,\ (U-I)v=0$, proving simultaneous local triviality. The local statements persist by inclusion at all higher levels. The $n=1$ claim is the permutation-module Hasse theorem over $\mathbf Q(i)$, and degree two follows from Weil-dual Poitou–Tate.
