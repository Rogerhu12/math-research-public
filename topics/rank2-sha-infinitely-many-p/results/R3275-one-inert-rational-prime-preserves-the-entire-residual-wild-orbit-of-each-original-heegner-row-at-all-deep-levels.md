# R3275 — One inert rational prime preserves the entire residual wild orbit of each original Heegner row at all deep levels

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-inert-rational-prime-preserves-the-entire-residual-wild-orbit-of-each-original-heegner-row-at-all-deep-levels.md)。以下保留全部证明正文。

# One inert rational prime preserves the entire residual wild orbit of each original Heegner row at all deep levels

Keep the two top-orbit elliptic point tensors and their common fixed integral scaling $w_{D,b}$ in the [global Kummer comparison](../notes/2026-12-13-stable-joint-global-divisibility-of-the-two-true-heegner-rows-and-nearly-full-division-fields-of-two-actual-points.md). Write $D=B,C$, $E=E_1$, $F_b$ for the exact anticyclotomic ray over the old $H_0$, $M_b=(E(F_b)/{\rm tors})\otimes_{\mathcal O_K}R$, where $R$ is the fixed local coefficient DVR above $\pi$, $\varpi$ its uniformizer and $k$ its residue field. Put $n_b=p^{b-1}$, and let $\Gamma_b$ be the wild Galois group of $F_b/H_0$, with compatible generator $s$.

For each row let $m_D$ be the eventual $\varpi$-content of $w_{D,b}$ in $M_b$, and put $u_{D,b}=\varpi^{-m_D}w_{D,b}$. Then for each row there is a nonnegative integer $d_D$ such that for every sufficiently large $b$,
$$
          \dim_k k[\Gamma_b]\bar u_{D,b}=n_b-d_D.                      \tag{1}
$$
There is a positive-density set of rational primes $q$ inert in $K$ with the following simultaneous property. Choose compatible primes above $(q)$ in the whole anti-ray tower. For $D=B$ and $D=C$ the table of actual reductions of all conjugates of $u_{D,b}$, with coefficients extended to $k$, gives an injective map on its entire cyclic space in (1). Thus for both rows one finite elliptic group $E(\mathbf F_{q^2})/\pi$ reads the full residual orbit at every sufficiently large depth. The finite comparison field $H_0$, torsion at the study prime and any additional fixed finite abelian extension of $K$ may all be required to split at the ideal $(q)$.

## The stable residual deficit

The point trace from $F_b$ to $F_{b-1}$ gives $\alpha w_{D,b-1}$ with $\alpha=\bar\pi/\omega(\bar\pi)$ a unit in $R$. Thus the individual contents are nonincreasing finite nonnegative integers and stabilize. The inclusions $M_{b-1}\to M_b$ are saturated, by the integral division argument for $E(F_b)$ in $E(K^{\rm ab})$ in the global Kummer comparison, followed by flat scalar extension. For all large $b$ the reductions of the scaled rows are nonzero. On them the trace from $b$ to $b-1$ is $(s-1)^{n_b-n_{b-1}}$ in characteristic $p$. If the length of the cyclic orbit at $b-1$ is $n_{b-1}-d_D>0$, its highest nonzero power of $s-1$ is $n_{b-1}-d_D-1$. Applying the trace identity and using the injective residual inclusion shows that the highest nonzero power upstairs is precisely $n_b-d_D-1$. This proves (1).

Fix a level $b_0$ in the stable range for both rows. Set
$$
       r_D=(s-1)^{n_{b_0}-d_D-1}\bar u_{D,b_0}\in M_{b_0}/\varpi.
$$
Each $r_D$ is nonzero and fixed by the wild group. At any later $b$ the corresponding highest power is $\bar\alpha^{b-b_0}r_D$. To preserve the cyclic orbit it suffices to preserve this one nonzero line under the table of reductions. Every nonzero submodule of a cyclic module over $k[T]/T^{n_b}$ contains its one-dimensional socle.

## Four distinct residual characters

Write $G_*=G_{K^{\rm ab}}$, and fix a generator of $E[\pi]$. Evaluation of the $\pi$-Kummer character of $r_D$ gives a continuous additive functional
$$
                      l_D:G_*\longrightarrow k .
$$
This uses only first-division Kummer characters of finitely many actual points at $b_0$, linearly extended to $k$. It is nonzero: modulo $\pi$, the full point lattice over $F_{b_0}$ pairs surjectively with its Kummer dual on $G_*$, and this still separates every vector after extending the finite residue field. The character does not depend on a choice of division points on $G_*$, which fixes all torsion.

For the Galois conjugation action on these functionals, we record the distinction between point and Kummer characters. In descent of the holomorphic twist $\Phi_{D,\chi}=\psi_E\eta_{D,\chi}$ to $E$, its points on the untwisted $E$ are in the $\eta_{D,\chi}^{-1}$ eigenspace: tensoring again with the representation $\eta_{D,\chi}$ gives the invariant vectors. The tame and old part of this point character is common to all the wild labels in one row. It acts on $r_D$ by the same character, and the wild action on $r_D$ is trivial. Kummer evaluation therefore satisfies
$$
 l_D(hgh^{-1})=\overline{\Phi}_{D,1}(h)\,l_D(g)
       \qquad (h\in G_K,\ g\in G_*).
$$
Indeed functoriality acts by $\bar\psi_E(h)$ on the target $E[\pi]$ and by the inverse of the point character on the argument. The residue values of the resulting characters lie in $\mathbf F_p$. The [interchange of the original finite conditions](../notes/2026-12-13-the-exact-interchange-of-the-two-original-selmer-conditions-at-every-inverse-weight-wild-character.md) identifies the two characters here with $\bar\psi_A\bmod\pi$ and $\bar\psi_C\bmod\pi$, respectively, where $A=E_{225}$ and $C=E_{25}$. For clarity, $\Phi_{D,1}((\beta))$ is $\beta\omega(\bar\beta/\beta)$ times $\Omega^{-1}\epsilon_B^{-1}$ or $\Omega\epsilon_B^{-1}$, respectively. Its reduction replaces the first factor by $\bar\beta$.

Let $c$ be complex conjugation. The two functionals $g\mapsto l_D(cgc^{-1})$ have the conjugate characters $\psi_A,\psi_C\bmod\pi$. The four characters are pairwise distinct. The two directions at $p$ vary independently on old-normalized generators; within either direction the two old cubic twists differ. All these characters take values in $\mathbf F_p^\times$. It follows that the image of $G_*$ under the four functionals is the direct sum of the four individual images as $\mathbf F_p$-spaces. Indeed it is a subspace of the sum of their copies of $k$ stable under conjugation. The prime-to-$p$ joint character quotient has four distinct idempotents over $\mathbf F_p$, which separate the four components. We can therefore choose a single $g\in G_*$ for which $l_B(g),l_C(g)$ are nonzero and $l_B(cgc^{-1})=l_C(cgc^{-1})=0$.

## Inert reduction at all depths

The element $h=cg$ is inert on $K$ and
$$
          l_D(h^2)=l_D(cgc^{-1})+l_D(g)\ne0
$$
in both rows. Its square fixes every abelian extension of $K$. Take a finite normal closure over $\mathbf Q$ containing $F_{b_0}$, $E[p]$, the finitely many division points representing the functionals, the prescribed abelian data and their conjugates. Chebotarev gives a positive-density set of good rational primes $q$ with Frobenius conjugate to $h$ on this finite field. Choose a prime upstairs realizing $h$ there. Then $(q)$ splits completely in $H_0$ and the extra prescribed fields, and Frobenius at $(q)$ realizes $h^2$ in the Kummer tests. In fact $(q)$ splits in $F_b$ for **every** $b$. Since it is principal and trivial on $H_0$, its unique old-normalized generator is a global unit times $q$. Its angular value is thus a fixed sixth root of unity; splitting already in $F_{b_0}$ with its full tame group forces that root to be one. Its angular value is consequently one at all higher levels as well.

At these primes $E[\pi]$ is rational over $\mathbf F_{q^2}$. Reduction of a class in $E(F_{b_0})/\pi$ followed by the finite-field Kummer map is exactly evaluation at this Frobenius, since $q$ is good and prime to $p$. This gives a nonzero value on both $r_D$ at the chosen prime. Extending the prime along the split tower preserves these values. For each row consider the equivariant table map which records the reduction of every $\Gamma_b$-translate at that prime, tensoring the target $E(\mathbf F_{q^2})/\pi$ with $k$ over $\mathbf F_p$. This is defined on $M_b/\varpi$ since $E(F_b)[\pi]=0$ and prime-to-$\pi$ torsion contributes nothing. It is nonzero on the socle $\bar\alpha^{b-b_0}r_D$ and hence injective on the entire cyclic module. This proves the assertion.

When the original integral normalization is primitive from a specified level onward, one takes that normalization without dividing any point tensor. In particular primitivity of the reference at $b=1$ gives $d_C=0$, so its reductions at the chosen prime span the full regular representation at every depth. If the target is primitive at its first level with $n_b>\lambda_p$, its deficit is at most $n_b-1$ starting there. These consequences use only the indicated integral primitivity and the trace formula.

The result allows a choice of one inert rational $q$ after fixing the study prime. It controls the complete residual orbit under that auxiliary reduction. The central derivative in the study completion still requires the corresponding strict local index there.
