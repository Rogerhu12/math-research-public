# R1625 — The integral Hecke order and residual defect of the auxiliary CM quotient

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-full-local-hecke-order-and-the-exact-selmer-defect-of-the-auxiliary-cm-quotient.md)。以下保留全部证明正文。

# The full local Hecke order and the exact Selmer defect of the auxiliary CM quotient

**Proved.** Let $E=E_{225}$ over $\mathbf Q$, $K=\mathbf Q(\sqrt{-3})$, $\ell$ inert in $K$, and $p$ sufficiently large with $p\mid\ell+1$. Take a ring class character $\chi$ over $K$ of conductor $\ell$ and exact order $p$. Use the actual optimal quotient $A=A_\chi$ and the degree-$p^2$ isogeny $\varphi:B_\chi\to A$ of the [Cartan factorization](../notes/2026-12-10-the-cartan-residue-factors-through-the-primitive-cm-quotients-of-auxiliary-conductor.md). The form is $f=\theta(\psi_E\chi)$. Write
$$
 \epsilon_\ell=\dim_{\mathbf F_p}\operatorname{im}
       \big(\operatorname{Sel}_p(E/\mathbf Q)\longrightarrow
                                     E(\mathbf Q_\ell)/p\big).
$$
It is zero or one. In particular it is one whenever one of the two independent rational generators has nonzero reduction modulo $pE(\mathbf F_\ell)$.

The Hecke field is $H=K(\zeta_p)^+$, with a unique place $\lambda$ over $p$, totally ramified of degree $p-1$. The Hecke order acting on this quotient is maximal at $\lambda$. Under the given identification of the isogeny kernel with $E[p]$, the isogeny tests exactly one uniformizer in the full local order. In particular
$$
 \varphi B_\chi(\mathbf Q)\otimes\mathbf Z_p
                 =\lambda\,(A(\mathbf Q)\otimes\mathbf Z_p).
$$

Suppose $L'(f,1)\ne0$ in the sign-minus case. Then, for the **actual new quotient**,
$$
 \boxed{\quad
   \dim_{\mathbf F_p}\Sha(A/\mathbf Q)[\lambda]
      =\dim_{\mathbf F_p}\Sha(E/\mathbf Q)[p]+2(1-\epsilon_\ell).
       \quad}                                                     \tag{1}
$$
The left side belongs to a finite group. In particular if $\epsilon_\ell=1$, the two residual dimensions agree exactly. If $\epsilon_\ell=0$, even a trivial original primary group requires at least two residual dimensions on the auxiliary quotient.

### The local coefficient ring and the genuine isogeny

All coefficients lie in $H$: at split primes the two terms are conjugate, the good inert prime traces vanish, and one may use good primes to generate the field by multiplicity one. The field $K(\zeta_p)$ has degree $2(p-1)$ and inertia of order $p-1$ at $p$. If $p$ splits in $K$, complex conjugation exchanges the two places; if inert, it is nontrivial on the residue field. In either case the stated degree and ramification hold for $H$.

There exists a split prime $r=\mathfrak r\bar{\mathfrak r}$ away from the level and $p$ such that $\chi(\mathfrak r)=\zeta_p$ and $\psi_E(\mathfrak r)-\overline{\psi_E(\mathfrak r)}$ is a unit above $p$. Indeed prescribe a generator of $\mathfrak r$ congruent to one modulo the CM conductor, prescribe its class modulo $\ell$ in the projective torus, and prescribe a unit modulo $p$ distinct from its conjugate at each factor. The moduli are coprime, the ring character is trivial on the global units and extends from the projective residual torus with the stated order. Degree-one primes in the prescribed ray class exist by Chebotarev.

Thus
$$
          \pi=a_r(f)-a_r(E)
            \equiv(\psi_E(\mathfrak r)-\overline{\psi_E(\mathfrak r)})
                           (\zeta_p-1)\pmod{(\zeta_p-1)^2}.
$$
This element has $p$-valuation $1/(p-1)$. It already generates a local field of degree at least $p-1$, proving the coefficient field assertion. It is a uniformizer, so $\mathbf Z_p[\pi]=O_{H_\lambda}=O$ by total ramification. The Hecke action on the optimal quotient therefore contains this whole ring after completion.

The multiplicity of the newform on the Cartan curve is one: at the auxiliary place the invariant line has dimension one by the finite cuspidal calculation, and at the old level one takes the new line. Thus $T=T_p A$ is free of rank two over $O$ by torsion-freeness and the dimension. In its rational representation the good Frobenius at $r$ has trace $a_r(f)$ and determinant $r$ over $H_\lambda$ by the weight-two newform description. In particular
$$
             \pi=\operatorname{Fr}_r+r\operatorname{Fr}_r^{-1}
                                                     -a_r(E)
$$
as an endomorphism of $T$. The same operator kills $E[p]$. Hence the actual Galois surjection $u_\chi:A[p]\to E[p]$ kills $\pi A[p]$, and its kernel equals that submodule by dimension. This argument needs no choice of Hecke coordinates for the residual row.

Identifying the rational Tate spaces by the quotient $A\to B_\chi$, the lattice for $B_\chi$ is $(\pi/p)T$ and $\varphi$ is given by $p$. Its integral image is $\pi T$. Equivalently on the $p$-divisible groups this is the uniformizer isogeny under the identification by $p/\pi$ on the enlarged lattice.

For clarity, multiply the integral endomorphism $\pi$ by its complementary factor $p/\pi$ in the completed Hecke order. On $A[p]$ the latter identifies the quotient $A[p]/\pi A[p]$ with the kernel of $\pi$. Under this identification the pushforward of the $p$-Kummer map is exactly the $\pi$-Kummer map: apply $p/\pi$ to a $p$-division lift, or take its continuous action on the Kummer cocycle of the full Tate module. In particular its kernel on the completed point group is $\pi$ times that group. One can equally use the actual isogeny $\pi$ given by the Hecke difference, taking only the $p$-part of its kernel; its prime-to-$p$ factor is invertible on completions. Naturality for $\varphi$ gives the same pushed-forward Kummer map. This proves the asserted equality of point images, globally and locally.

### Changing precisely the condition at the new conductor prime

Identify $T/\pi T$ with $E[p]$ as above. At $p$ the finite condition agrees with that of $E$: both arise from finite flat cohomology of the isogeny kernel over $\mathbf Z_p$ since the abelian varieties have good reduction (the cohomology in degree one of the abelian schemes vanishes by smooth lifting and Lang's theorem). The kernel model killed by $p$ is unique by [Raynaud, Corollaire 3.3.6](https://www.numdam.org/item/10.24033/bsmf.1779/), since $1<p-1$. At primes of simultaneous good reduction away from $p$ the condition is unramified. At the fixed bad primes the entire residual $H^1$ is zero outside fixed exceptions: $E(\mathbf Q_v)[p]=0$ there for large $p$ by the open pro-$v$ subgroup, and use local duality and the local Euler characteristic. The real place is harmless for odd $p$.

At $\ell$, write $I$ for inertia and $F_\ell$ for a choice of arithmetic Frobenius in the decomposition group. In the rational representation induced from $\psi_E\chi$, choose $\tau\in I$ giving a primitive value of $\chi$. Its eigenvalues are $\zeta_p^{\pm1}$, and $\tau$ acts trivially modulo $\pi$ by the residual identification. Hence $(\tau-1)/\pi$ is an integral **invertible** endomorphism of $T$: the determinant is a unit by the displayed eigenvalues. The inertia invariants of $A[p^\infty]$ are exactly $A[\pi]$ on this primary part. Also $F_\ell$ has trace zero and determinant $\ell$ in the induced representation, so $F_\ell^2=-\ell$. Modulo $\pi^2$ this is one since $p\mid\ell+1$ and $v_\pi(p)=p-1$.

The completed local point group of $A$ at $\ell$ is its rational $p$-primary torsion, hence the one-dimensional Frobenius-fixed line of $A[\pi]$. Lift its generator to $A[\pi^2]$ under $\pi$, choosing the lift fixed by $F_\ell$ by averaging the involution. Its Kummer cocycle is zero on $F_\ell$ and nonzero on $\tau$ by invertibility of $(\tau-1)/\pi$. The local condition is therefore exactly the transverse line, whereas that for $E$ is the unramified line.

Both lines are isotropic for the symmetric local cohomology pairing from the Weil pairing of $E[p]$. For the second line in the preceding construction the cocycle has values in the negative Frobenius line on inertia and vanishes on Frobenius; for the unramified line its values are in the positive Frobenius line. Each coefficient line pairs trivially with itself. Local duality gives a hyperbolic plane with precisely these two isotropic lines.

### Dimension and the original two points

By Poitou–Tate duality the image at $\ell$ of the global group with this one condition relaxed is its own annihilator in that plane, since every other local condition is self-dual (see also [Howard, Theorem 1.1.11](https://doi.org/10.1112/S0010437X04000569)). It is a line, the unramified one for $\epsilon_\ell=1$ and the transverse one otherwise. Passing through the common strict kernel gives
$$
               \dim\operatorname{Sel}_{\lambda}(A/\mathbf Q)
                =\dim\operatorname{Sel}_p(E/\mathbf Q)
                                                +1-2\epsilon_\ell . \tag{3}
$$
This equality is independent of the analytic rank. In the first case the new Selmer group is the strict kernel inside the original one, and in the second it contains the original group with codimension one.

For analytic rank one use the characteristic-zero rank theorem in [the exact-order tame comparison](R1582-the-second-wild-layer-and-the-original-fixed-curve-angles.md), specifically its argument for the modular quotient of the weight-two CM twist. As in [Burungale–Kobayashi–Ota, proof of Proposition 3.5](https://catalog.lib.kyushu-u.ac.jp/opac_download_md/7330258/7330258.pdf#page=18), the auxiliary imaginary quadratic field for the nonvanishing complementary twist satisfies the Heegner hypothesis at the full level including $\ell$. The auxiliary field used to prove rank need not be the $F$ in the Cartan evaluation. The argument uses Gross–Zagier and Kolyvagin on that auxiliary field, not an assertion that the ring character of conductor $\ell$ is a character of the anticyclotomic $\mathbf Z_p$-extension.

Thus $A(\mathbf Q)$ has rank one over $H$ and finite Tate–Shafarevich group, properties unchanged on passing to the isogenous optimal quotient. Its $p$-completion is free of rank one over $O$, since rational $p$-torsion would supply a rational element killed by $\pi$, impossible by the residual representation. The Kummer subspace therefore has dimension one, as opposed to two on $E$. Subtracting these dimensions from (3) proves (1).

In particular if the reduction row on the rational rank-two group is nonzero, its kernel is a line contained in the new Selmer group. In analytic rank one all nonzero Cartan evaluations coming from permitted auxiliary fields $F$ must lie on that same line. Vanishing of the full original primary group follows if the new finite group has no $\lambda$-torsion. Conversely the mere existence of a primitive point on $A$ produces a new Kummer class but need not realize it by a rational Cartan divisor or prove the new group's $\lambda$-torsion vanishes. These are different requirements.
