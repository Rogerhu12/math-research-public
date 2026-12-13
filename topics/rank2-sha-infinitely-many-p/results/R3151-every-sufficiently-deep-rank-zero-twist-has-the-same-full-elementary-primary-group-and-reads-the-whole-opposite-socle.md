# R3151 — Every sufficiently deep rank-zero twist has the same full elementary primary group and reads the whole opposite socle

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-every-sufficiently-deep-rank-zero-twist-has-the-same-full-elementary-primary-group-and-reads-the-whole-opposite-socle.md)。以下保留全部证明正文。

# Every sufficiently deep rank-zero twist has the same full elementary primary group and reads the whole opposite socle

Let $A=E_{225}$ and use the split strong old ray and notation of [the translated-kernel computation](../notes/2026-12-13-all-deep-translates-of-the-inverse-weight-kernel-in-one-usual-sha-tower-stabilize-at-rank-zero-central-components.md). Write
$$
 X=\operatorname{Sel}_{\bar\pi^\infty}(A/K_\infty)^\vee,\qquad
                  d=\dim_{\mathbf F_p}X/pX .
$$
For $j\ge3$ with $p^{j-1}\ge d$, choose any $\chi$ of exact order $p^j$ and put $\Psi_\chi=\bar\psi_A\chi^{-1}$. Then the **whole** usual coefficient-primary Tate–Shafarevich group of this rank-zero twist is killed by the rational prime $p$. With $O_j=\mathbf Z_p[\zeta_{p^j}]$ and an appropriate choice of the primitive root, its Pontryagin dual is
$$
               \Sha(\Psi_\chi/K)[\varpi_j^\infty]^\vee
                                  \ \simeq\ X/pX .                       \tag{1}
$$
The action of $\zeta_{p^j}$ on the right is the action of $\tau$, or its inverse in the opposite indexing convention. Thus even the elementary divisors for the coefficient uniformizer are the lengths of a single fixed set of Jordan blocks.

Let $H_n=\Sha(\Phi/K_n)[p^\infty]$ be the usual component of the tame inverse-weight point character, and let $f_j(U)=\gamma^{\varphi(p^j)}\Phi_{p^j}(U/\gamma)$. At all $n\ge j$ in the same range,
$$
                         H_n[f_j(\tau)]=H_n[p] .                         \tag{2}
$$
The common dimension of $H_n[p]$ is independent of $n$ once this threshold has been reached. The orders of the active local images of the full finite Selmer groups of the $\Psi_\chi$ are also independent of $j$ and $\chi$ throughout this range.

## The finite dimension and specialization of the original row

The original even-sign CM curve has ordinary anticyclotomic Selmer dual torsion, with characteristic ideal generated, after integral unramified coefficient extension, by its anticyclotomic Katz series at the inverse CM branch. The class number of $K$ is one, $p>3$ is good ordinary, and $p$ does not divide the degree of the fixed old ray field for all sufficiently large $p$. These are the integral hypotheses of [Agboola–Howard, Theorem 2.4.17(1)](https://doi.org/10.5802/aif.2206). Its Katz series has $\mu=0$ by [the common-period calculation and Hsieh's formula](../notes/2026-12-13-the-true-inverse-weight-cm-point-logarithms-measure-exactly-half-the-anticyclotomic-katz-lambda-invariant.md). The two sources use the same inverse-CM branch; either reciprocity convention gives the same vanishing of $\mu$. By the structure theorem $X$ is finitely generated as a $\mathbf Z_p$-module. This includes a possible finite integral submodule in the definition of $d$.

For the finite character $\chi$, restriction to $K_\infty$ removes its twist. The residual invariants of the original character and its dual vanish at both $p$-places over this tower, and restriction detects the unchanged unramified conditions away from $p$. Thus global inflation-restriction identifies the usual Selmer group of $\Psi_\chi$ with the matching character kernel of the $O_j$-extended original Selmer group. At $p$ the finite twist has the same ordinary full and zero conditions as $\bar\psi_A$, by its CM type and the absence of residual invariants. Dualizing and eliminating the primitive character variable gives
$$
   \operatorname{Sel}_{\varpi_j^\infty}(\Psi_\chi/K)^\vee
                        \simeq X/\Phi_{p^j}(\tau)X                       \tag{3}
$$
as $\mathbf Z_p$-modules, with the indicated $O_j$ action. One can use $\chi(\tau)$ or its reciprocal as the generator of $O_j$ so that this action is exactly $\tau$. The codifferent identifying the coefficient dual changes the chosen isomorphism by an $O_j$-module trivialization and introduces no index. The deep rank-zero theorem identifies the full Selmer group on the left with the usual coefficient-primary Tate–Shafarevich group.

Here is an elementary group-ring calculation. On a finite or finitely generated compact $\mathbf Z_p$-module $V$ with continuous cyclic pro-$p$ operator $a$, assume $p^{j-1}\ge\dim_{\mathbf F_p}V/pV$. On the reduction $a$ is unipotent, so $u=a^{p^{j-1}}-1$ maps $V$ into $pV$. For odd $p$,
$$
           \Phi_{p^j}(a)=\sum_{i=0}^{p-1}(1+u)^i
                          =p+\binom p2u+\cdots+u^{p-1}.
$$
Every term after $p$ maps $V$ into $p^2V$. The entire image is in $pV$ and is all of $pV$ modulo $p^2V$; Nakayama gives $\Phi_{p^j}(a)V=pV$. This proof works on arbitrary integral lattices and on modules with torsion. Applied to (3) it proves (1).

## The full $p$-torsion in the opposite rank-one tower

Both sides of the finite-coefficient comparison use the residual character $A[\bar\pi]$ over $K_n$. Its strict Selmer group, zero at both $p$-places, lies in the original usual residual Selmer group, which by the same exact restriction control has dimension at most $d$. Allowing its local first cohomology at $\pi$ adds at most $p^n$ dimensions. This gives an upper bound $d+p^n$ for $\dim_{\mathbf F_p}\operatorname{Sel}_p(\Phi/K_n)$. The genuine point lattice has rank $p^n$ and no $p$-torsion, so
$$
                             \dim_{\mathbf F_p}H_n[p]\le d.              \tag{4}
$$
Apply the group-ring calculation to the finite module $H_n$ and to $a=\gamma^{-1}\tau$. It is a pro-$p$ operator, and the dimension of $H_n/pH_n$ equals that in (4). Therefore $f_j(\tau)H_n=pH_n$. Furthermore $a^{p^{j-1}}$ acts identically on $H_n[p]$, since that operator is unipotent of index at most $d$ before taking the indicated power. Thus $f_j(\tau)$ annihilates $H_n[p]$. Equality of the kernel sizes, using finiteness and the image calculation, gives (2).

Let $l_\chi$ denote the order of the image in the active local Kummer line of the full discrete Selmer group for $\Psi_\chi$. Its full group is already killed by $p$, so the finite Selmer group at every required $p^{n+1}$ is the full one with the same local image. Equations (1), (2) and the translated-kernel size formula give
$$
                          |H_n[p]|=p^d/l_\chi^2
                      \qquad(n\ge j,\ j\ge3,\ p^{j-1}\ge d).           \tag{5}
$$
A single admissible $j$ fixes the left-hand side at every larger $n$. For any two admissible $j$, compare them at a common larger $n$ to see that the local image orders coincide. Within each twist the local finite subgroup is cyclic over $O_j$; (1) allows its rational $p$-torsion to have several dimensions. Formula (5) reads that dimension exactly. Applying the finite group calculation to the direct limit also gives $H_\infty[f_j(\tau)]=H_\infty[p]$: the subgroups in (2) agree from layer $j$ onwards and filtered direct limits are exact. These statements bound the whole rational $p$-socle. They allow higher $p$-power orders to grow with the layer at the untranslated central weight.
