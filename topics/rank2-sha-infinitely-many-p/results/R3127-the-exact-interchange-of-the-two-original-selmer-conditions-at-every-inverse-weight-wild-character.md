# R3127 — The exact interchange of the two original Selmer conditions at every inverse-weight wild character

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-exact-interchange-of-the-two-original-selmer-conditions-at-every-inverse-weight-wild-character.md)。以下保留全部证明正文。

# The exact interchange of the two original Selmer conditions at every inverse-weight wild character

Let $K=\mathbf Q(\sqrt{-3})$, $A=E_{225}$ and $B=E_{2025}$. Let $p=\pi\bar\pi$ be a sufficiently large split prime on the strong old ray of [the inverse-weight point calculation](../notes/2026-12-13-the-actual-ordinary-point-quotient-is-nonzero-at-every-inverse-weight-wild-character-by-a-holomorphic-rank-one-cm-point.md). Choose the embedding at $\pi$. For every finite wild character $\chi$, including $1$, let $\Phi_\chi$ be the actual holomorphic rank-one character in that calculation. Write $O_\chi$ for the ring of integers in the local character field, $\varpi_\chi$ for its uniformizer, and use its rank-one CM Tate lattice. We take the full coefficient order locally. For $h>0$ and $\chi$ of order $p^h$ this ring is $\mathbf Z_p[\mu_{p^h}]$. Its residue field is always $\mathbf F_p$.

Put $s_A=\dim_{\mathbf F_p}\operatorname{Sel}_p(A/\mathbf Q)$. There is one sign $\delta_p\in\{-1,1\}$, independent of $\chi$ and of its depth, such that
$$
 \dim_{\mathbf F_p}\operatorname{Sel}_{\varpi_\chi}(\Phi_\chi/K)
       =s_A+\delta_p,\qquad
 \dim_{\mathbf F_p}\Sha(\Phi_\chi/K)[\varpi_\chi]=s_A-1+\delta_p.       \tag{1}
$$
Here the notation on the right of the second equality means the indicated coefficient-prime component of the usual Tate–Shafarevich group of the CM abelian variety. The first equality identifies the same residual subspace for all $\chi$. The sign is determined by one global localization for the original residual character.

## One residual module, with the two finite conditions reversed

Write $\psi_B((\beta))=\epsilon_B(\beta)\beta$ and $\psi_A=\psi_B\Omega$. On ideals prime to the conductors the two ideal characters satisfy
$$
 \Phi_\chi((\beta))=
  \Omega^{-1}((\beta))\epsilon_B(\beta)^{-1}
                  \beta\,\omega(\bar\beta/\beta)\chi(\bar\beta/\beta),
 \qquad
 \frac{\Phi_\chi((\beta))}{\bar\psi_A((\beta))}
             =\langle\beta/\bar\beta\rangle\chi(\bar\beta/\beta).
                                                                    \tag{2}
$$
In particular their integral Galois characters have the same reduction by Chebotarev. Fix an identification with $T=A[\bar\pi]$. Its ambiguity is multiplication by a nonzero residue scalar and preserves every subspace below.

At $\pi$, $T$ is étale and its Frobenius is $\bar\pi\ne1\bmod\pi$. The strong old ray makes the old factor at $\pi$ trivial and excludes the exceptional trace $a_p=1$. More explicitly $\bar\pi\equiv1\bmod\pi$ would imply $a_p\equiv1\bmod p$, hence $a_p=1$ by Hasse for large $p$, incompatible with $\pi,\bar\pi$ both congruent to $1$ modulo the fixed old modulus. At $\bar\pi$ the Cartier dual $A[\pi]$ has the conjugate nonexceptional étale Frobenius. The other local module has nontrivial cyclotomic inertia at each place. Thus $H^0(K_v,T)=H^0(K_v,T^\vee(1))=0$ for both $v\mid p$. The local Euler characteristic and Tate duality give
$$
  \dim_{\mathbf F_p}H^1(K_\pi,T)
   =\dim_{\mathbf F_p}H^1(K_{\bar\pi},T)=1.                            \tag{3}
$$

For the original $T$, in the order $(\pi,\bar\pi)$ the Kummer conditions are $(0,\mathrm{full})$. For the lattice of $\Phi_\chi$ they are $(\mathrm{full},0)$. Indeed its infinity type is $(1,0)$ for the chosen embedding, so the tangent-space dimensions of its local CM components are respectively one and zero over the local coefficient field. Equivalently these are the dimensions of its de Rham finite conditions, as there are no local invariants. This uses the ordinary CM type of the lift even when its finite character at $p$ is ramified. To pass to the residue field, the integral finite condition is the inverse image of the rational finite condition. Both the lattice and its Cartier dual have vanishing residual invariants at these places. Consequently the integral first cohomology is free of rank one, its reduction gives the entire residual first cohomology, and the saturated finite condition reduces to the full line or to zero as asserted. This agrees with local Kummer for the abelian variety since its local torsion in the selected coefficient component is zero.

Away from $p$, both conditions are the same unramified residual condition. At old places the inertia character is finite of order prime to $p$, with the same reduction in (2). If nontrivial, its invariants vanish and so does the local first cohomology: after killing prime-to-$p$ inertia, the pro-$p$ tame inertia contributes a rank-one $\mathbf F_p$ line on which the prime-to-$p$ inertia acts trivially before tensoring with $T$. If the inertia character is trivial, the full-order CM factor has good reduction on that component and its finite residual condition is unramified. The same assertion follows by passing to a fixed prime-to-$p$ extension giving good reduction at the old places and descending the unramified Kummer condition; prime-to-$p$ ramification preserves and detects the unramified residual condition. The finite angular twist in (2) is unramified there.

## The global image is precisely one of the two axes

Let $U$ be the residual Selmer group with these old conditions and zero at both places over $p$. Let $R$ impose the same conditions away from $p$ and allow all classes at both places over $p$. Let
$$
 W=\operatorname{loc}_{p}(R)\subset
 H^1(K_\pi,T)\oplus H^1(K_{\bar\pi},T)=D .
$$
Fix complex conjugation $c$. The Weil pairing identifies $cT$ with $T^\vee(1)$. Equip $D$ with the bilinear form
$$
 (x,y)=\sum_{v\mid p}\operatorname{inv}_v
              \bigl(x_v\mathbin{\cup}_{e_p} c(y_{v^c})\bigr).          \tag{4}
$$
The form is perfect by local duality. It is symmetric: interchanging degree-one classes and interchanging the Weil-pairing entries contribute two minus signs, while conjugating exchanges the two local invariants without changing their values. Each coordinate axis is isotropic. The finite old Kummer conditions are exact annihilators of their conjugate conditions by local duality for $A$ and its principal polarization. The localization exact sequence of Poitou–Tate therefore identifies $W^\perp$ with $W$: before identifying the dual by $c$, the annihilator is the image of the relaxed dual global group with the dual old conditions. In particular $W$ is a one-dimensional isotropic subspace. For the global-local self-annihilator argument see also [Poonen–Rains, Section 4](https://arxiv.org/abs/1009.0287).

A perfect symmetric plane with both axes isotropic has self-pairing $2dxy$ for some $d\ne0$. Since $p$ is odd, $W$ is exactly one of those axes. The strict group $U$ is the kernel of localization on $R$. The two finite Selmer groups are the preimages of opposite axes inside $R$. The one containing the image axis has dimension $\dim U+1$; the other has dimension $\dim U$. All the $\Phi_\chi$ select the same axis. Finally $\operatorname{Sel}_{\bar\pi}(A/K)$ has dimension $s_A$. Restriction identifies the rational Selmer group with the $c$-invariants over $K$ since $[K:\mathbf Q]=2$, and $c$ exchanges the two CM summands over $K$. This proves the first assertion of (1).

## The usual coefficient-primary group

The theta newform of $\Phi_\chi$ has trivial central character. The [large-order simple-zero theorem](../notes/2026-12-11-minimal-analytic-rank-beyond-bounded-index-by-an-exact-squarefree-angular-inverse.md) gives analytic order one for its Hecke factor as in the inverse-weight point calculation, including the tame case. The Gross–Zagier–Kolyvagin–Logachev theorem for weight-two newforms gives coefficient rank one and finiteness of the usual Tate–Shafarevich group over $\mathbf Q$. The quadratic twist by the character of $K/\mathbf Q$ has the same induced representation. Decomposing over this quadratic extension up to isogeny therefore gives finite Tate–Shafarevich group over $K$ as well. The two CM components exchanged by $c$ each have coefficient rank one there. Passing to a model with the full local CM order preserves these rank and finiteness statements. In a one-dimensional local CM character space any two stable full-order lattices are homothetic, so their Kummer Selmer modules are identified. [Kolyvagin–Logachev](https://www.mathnet.ru/eng/aa47)

The Kummer exact sequence now gives the second equality in (1). In particular, a single wild or tame $\Phi_\chi$ with trivial $\varpi_\chi$-socle in its usual group forces $s_A=2$: its residual Selmer dimension is one and the original curve has at least two independent rational points. In that case $\Sha(A/\mathbf Q)[p^\infty]=0$. Conversely a nonzero $\Sha(A/\mathbf Q)[p]$ forces nonzero coefficient-primary groups for all these rank-one twists, with socle dimension at least $s_A-2$. The dichotomy alone does not determine which alternative occurs at infinitely many study primes.
