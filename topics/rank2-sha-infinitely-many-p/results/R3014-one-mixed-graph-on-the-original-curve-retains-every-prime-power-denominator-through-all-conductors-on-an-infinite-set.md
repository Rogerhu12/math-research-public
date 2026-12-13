# R3014 — One mixed graph on the original curve retains every prime-power denominator through all conductors on an infinite set

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-mixed-graph-on-the-original-curve-retains-every-prime-power-denominator-through-all-conductors-on-an-infinite-set.md)。以下保留全部证明正文。

# One mixed graph on the original curve retains every prime-power denominator through all conductors on an infinite set

Let $A:y^2=x^3+225$ and $K=\mathbf Q(\sqrt{-3})$. Fix the old marking, direct parametrization and sufficiently large strong split ray of the [ordinary integral numerator theorem](../notes/2026-12-13-one-ordinary-integral-stickelberger-numerator-on-the-fixed-elliptic-curve-and-its-exact-division-depth.md). For each rational prime $v$ in the ray choose one of the split orientations and put
$$
 x_v=\psi_A(\mathfrak v),\quad y_v=\bar x_v,\quad
 x_v y_v=v,\quad a_v=x_v+y_v,\qquad
 k_v=e_v+\tfrac12\ell\Sha(A/\mathbf Q)[v^\infty]
$$
with infinite length allowed. For any integer $N>1$ supported there, form the compositum $L_N$ of the projective division fields of the exact prime powers in $N$. Here we label fields by the modulus, not the depth. Use the product of the chosen ratio maps to identify its group over $K$ with $(\mathbf Z/N)^\times$ and label the elements $\sigma_a$. At the fixed CM center descend simultaneously along the marked graphs to depth $v_q(N)$ at each $q\mid N$. Let $X_N\in A(L_N)$ be its image with the same fixed old trace. Put
$$
   Y_N=\sum_{\substack{1\le a<N\\ (a,N)=1}}[a]\sigma_{a^{-1}} X_N,
   \qquad d_N=\operatorname{ord}(Y_N\bmod [N]A(L_N)).
$$
Thus $d_N$ is also the exact denominator of $Y_N/N$ modulo torsion over $K^{\rm ab}$.

There exists an infinite set $\mathcal P$ of such primes, disjoint from any prescribed finite set, for which **every** $N>1$ supported on $\mathcal P$, with arbitrary exponents, satisfies
$$
                     d_N=\prod_{p^b\parallel N}p^{(b-k_p)_+}.             \tag{1}
$$
The construction imposes no condition on the unknown $k_p$. We give the exact formula without thinning as well.

## The complete loss at the other primes

Use these rational numbers indexed by $v$:
$$
 \begin{aligned}
 C_{v,0}&=1,\qquad C_{v,1}=a_v-x_v/y_v-y_v/x_v,\\
 C_{v,2}&=a_v C_{v,1}-(v-1),\\
 C_{v,j}&=a_v C_{v,j-1}-v C_{v,j-2} \qquad (j\ge3).
 \end{aligned}
$$
Then for $p^b\parallel N$ one has
$$
            v_p(d_N)=\left(b-k_p-\sum_{\substack{v^j\parallel N\\v\ne p}}
                                       v_p(C_{v,j})\right)_+.            \tag{2}
$$
In particular these losses are finite, independent of $b$ at fixed complementary conductor. Indeed $v C_{v,1}=v(a_v+2)-a_v^2$ and $v C_{v,j}\equiv-a_v^{j+1}\not\equiv0\bmod v$ for $j\ge1$, by ordinarity. The only denominator of $C_{v,j}$ is $v$.

To prove (2), the full product of new torus quotients maps isomorphically to the product of the ratio groups. One may take a principal generator congruent to one on the old modulus and prescribe both coordinates at every split prime power by the Chinese remainder theorem. The same argument realizes a scalar acting by negation on $A[p^b]$ and fixing all of $L_N$. Thus there is no $p$-torsion, and the abelian saturation argument of the numerator theorem gives injectivity from $L_N$ into $K^{\rm ab}$ on the point quotient by $p^b$. It also gives injectivity from $L_{p^b}$ to $L_N$ there.

Modulo $p^b$ the integers in the numerator depend only on the $p$ coordinate. Hence the operator is the numerator at $p^b$ applied to $\operatorname{Tr}_{L_N/L_{p^b}}X_N$. For clarity, on deleting a letter $v$ one can first trace in the fully marked fields and then take the old trace: both routes are transitive trace to the same smaller projective field. The new kernel in the marked tower at depth one has size $v-1$ and above it has size $v$ per step. Indeed retain a fine old marking modulo rational scalars so no nonscalar global unit stabilizes it. The new stabilizers are exactly the ratio congruences, and all other components are unchanged. At the first step the $v-1$ descents are all the Hecke neighbors except the two directions along the split apartment. Those two actions are the ideal translations by $\mathfrak v,\bar{\mathfrak v}$ on the remaining marked CM orbit, by torus reciprocity. Their order in the sum is immaterial. Thus deletion at depth one gives
$$
                 a_v-\sigma_{\mathfrak v}-\sigma_{\bar{\mathfrak v}}
$$
in the surviving group. At the next depth there is one parent and $v$ children, by the [fixed point trace calculation](../notes/2026-12-13-direct-points-on-the-fixed-coefficient-225-curve-generate-the-specified-global-heegner-orbit-at-every-wild-depth.md). In the full deletion the parent at the second step is counted $v-1$ times, and subsequently $v$ times. The old Hodge normalization can be used throughout, or one can discard any constant term on the nontrivial tame $p$ component. This proves the group-ring recurrence before evaluation. Different new primes commute, and on dropping another coordinate each Frobenius projects to the corresponding Frobenius in the remaining group.

Finally the $p^b$ numerator has eigenvalue the projective ratio modulo $p^b$ for each surviving action. In particular the sum of the two Frobenius values is precisely the reduction of $x_v/y_v+y_v/x_v$. The resulting point is the one-prime numerator multiplied by the product of the indicated $C_{v,j}$ modulo $p^b$. The one-prime order and injectivity above prove (2).

## Simultaneous avoidance at every exponent

Write $x=x_v$, $y=y_v$ and
$$
        Z_v=(x-1)(y^2-x),\qquad D_v=Z_v\bar Z_v\in\mathbf Z_{>0}.
$$
All factors are nonzero by the complex absolute values. The recurrence diagonalizes, for $j\ge1$, as
$$
       v(x-y)C_{v,j}=x^j\bar Z_v-y^j Z_v .                              \tag{3}
$$
Indeed the coefficients of $x^{j-1}$ and $y^{j-1}$ after multiplication by $x-y$ are $xC_{v,1}-(v-1)=\bar Z_v/y$ and its negative conjugate. At a different split prime $p$ away from $D_v(x-y)^2$, if
$$
              (v/p)=1,\qquad (D_v/p)=-1                                \tag{4}
$$
in Legendre notation, then $x/y=x^2/v$ is a square and $Z_v/\bar Z_v=Z_v^2/D_v$ a nonsquare in the residue field. Equation (3) is therefore nonzero for every exponent.

For the reverse direction require at $v$ that the new prime generator $x_p$ have coordinates
$$
                  (1,t_v),\qquad t_v\in(\mathbf F_v^\times)^2,\quad
                                    t_v\ne1 .
$$
Then $p\equiv t_v\bmod v$, and $C_{p,1}\equiv1-t_v^{-1}\ne0\bmod v$. The second term has the same value and the recurrence preserves it at every depth. Requiring also $p\equiv1\bmod4$ makes $(v/p)=1$.

Here is the recursive choice ensuring that the other conditions in (4) are always available. Include $2,3$ and every prime ramifying in any of the fixed old extensions in a fixed finite set $S_0$. As each $v$ is selected reserve a fresh large split rational prime $r_v\notin S_0$, distinct from every study prime chosen, such that
$$
          \operatorname{ord}_{r_v} D_v=1,\qquad
          r_v\nmid\prod_{w\ {\rm earlier}}D_w .
$$
To do this for the next prime $p$, choose $r_p$ before $p$, avoiding all preceding data. Impose on $x_p$ the two coordinates $(1+r_p,2)$ modulo $r_p^2$. In $Z_p\bar Z_p$ precisely the factor with first coordinate $x_p-1$ has valuation one and the other three are units, as desired. Future study primes avoid all earlier reserved primes.

For all previous $v$ the characters $(D_v/p)$ can be prescribed independently even after fixing the residues of $p$ at the old modulus and at all previous study primes. In fact the matrix of valuations of the $D_v$ at the reserved primes is triangular with diagonal ones modulo two. Require $p\equiv1\bmod 8$. By quadratic reciprocity the signs at the reserved primes are then independent variables with this invertible matrix, after choosing arbitrary nonzero residues at any other unassigned odd factors of the $D_v$. Each required residue of $p$ at a reserved prime is realized by the norm of a pair of nonzero coordinates for $x_p$. At a remaining inert prime the residue norm is surjective too. Use the strong principal ray at the fixed old places, sufficiently fine to have the required rational congruences and $\psi_A((x_p))=x_p$.

All these unit prescriptions can be realized by a degree-one prime generator, arbitrarily large and completely split in the fixed old fields. Indeed take the compositum of those fields over $K$ with the fixed old ray field, imposing trivial Frobenius there. The other moduli are prime to its ramified set. In the joint ray description a prescribed unit class away from the old primes with old coordinates one belongs to the subgroup generated by inertia at those new primes. It fixes the intersection with the fixed extension, which is unramified there. Chebotarev therefore realizes the joint conditions, and degree-two primes have density zero over $K$. The generator in the prescribed residue classes exists by the ray condition and class number one. At every step avoid the finite exceptional primes in (3) for earlier letters. This completes the induction. Equation (2) now gives (1) simultaneously for all finite supports in this one set and all powers.

In particular the prime support of the denominators on this semigroup equals precisely the set of its study primes having finite entire usual primary. This conclusion does not force that support to be infinite. The construction only removes the possibility that nontrivial denominators at individual primes could disappear upon forming these mixed graphs.
