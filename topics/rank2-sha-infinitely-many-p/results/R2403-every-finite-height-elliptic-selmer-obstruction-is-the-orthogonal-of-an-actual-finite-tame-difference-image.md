# R2403 — Every finite-height elliptic Selmer obstruction is the orthogonal of an actual finite tame difference image

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-every-finite-height-elliptic-selmer-obstruction-is-the-orthogonal-of-an-actual-finite-tame-difference-image.md)。以下保留全部证明正文。

# Every finite-height elliptic Selmer obstruction is the orthogonal of an actual finite tame difference image

Use the original curve $E$ and any sufficiently large $r$. Let $L_m$ be an optimal degree-$r^m$ reflection field in [the exact tame-depth theorem](../notes/2026-12-12-all-tame-depths-on-one-optimal-prime-and-a-canonical-free-summand-measuring-the-original-selmer-corank.md). Write $S_m=\operatorname{Sel}_{r^\infty}(E/L_m)$, with $L_0=\mathbf Q$. Let $B_m$ be the perfect alternating form on $S_m[r^m]$ from the full finite norm-kernel group, and $\tau=J(\sigma-\sigma^{-1})$ for the chosen cyclic generator. For every $n\ge1$,
$$
        (\tau S_m[r^n])^{\perp_{B_m}}
                  =S_m[r^m]\cap r^n S_m.                         \tag{1}
$$
For $n\ge m$ the group on the right equals
$$
          \operatorname{res}\bigl(S_0[r^m]\cap r^{n-m}S_0\bigr).
                                                                    \tag{2}
$$
At $m=1$, identify $S_1[r]$ with $S=\operatorname{Sel}_r(E/\mathbf Q)$ by restriction, and let $D_u$ denote the first obstruction at the order-$r$ direction $u$. Then
$$
 \operatorname{res}^{-1}\tau\operatorname{Sel}_{r^n}(E/L_1)
   =\big(\operatorname{im}[r^{n-1}:
              \operatorname{Sel}_{r^n}(E/\mathbf Q)\to S]\big)^{\perp_{D_u}} .
                                                                    \tag{3}
$$
The left side uses finite Selmer groups at exactly the prescribed exponent. At $n=2$, if $C_r:S\to S^\vee$ is the usual Cassels–Tate obstruction to lifting from $r$ to $r^2$ on the original elliptic curve, (3) gives $D_u^{-1}(\operatorname{im} C_r)$, regarding $D_u$ as the isomorphism to the dual. In particular the angular obstruction provides an actual field and finite difference action realizing the image of the arithmetic Cassels–Tate obstruction.

## Finite-height adjunction

Put $R=\operatorname{Res}_{L_m/\mathbf Q}E$, let $A=\ker(R\to E)$ with inclusion $j$, and use the symmetric prime-to-$r$ isogeny $\theta:A^\vee\to A$ with $\tau=j\theta j^\vee$ as in [the discrete orthogonal theorem](../notes/2026-12-12-the-orthogonal-of-the-discrete-tame-image-is-the-original-divisible-selmer-subgroup-at-every-optimal-depth.md). The usual group $\Sha(A)[r^\infty]$ is carried isomorphically by $j$ onto $S_m[r^m]$. Let $T_m$ be the finite reduced primary Tate–Shafarevich group over $L_m$. The map $S_m\to T_m$ has divisible kernel equal to $(S_m)_{\rm div}$. It maps $S_m[r^n]$ onto $T_m[r^n]$: for a lift $y$ of an $r^n$-torsion class, $r^n y$ is divisible and may be cancelled by $r^n$ times an element of the divisible subgroup. By vanishing of rational $r$-torsion the groups $S_m[r^n]$ are precisely the usual finite Selmer groups.

For $y\in S_m$ and $b\in S_m[r^m]$ the definition of $B_m$ and Cassels–Tate functoriality give the equality of values
$$
                   B_m(\tau y,b)=\langle \bar y,\bar b\rangle_{T_m}.
                                                                    \tag{4}
$$
Bars denote images in the finite reduced group and the product principal polarization on $R$ is understood. Indeed write $b=j b'$ from the full norm kernel. Then the left side pairs $\theta j^\vee y$ with $\theta^{-1}b'$ by the usual pairing of $A$ and $A^\vee$. By symmetry of $\theta$ and the adjunction for $j$ this is the pairing on $R$ of $y$ with $j b'$. In particular if $b=\operatorname{res} z$ with $z\in S_0[r^m]$, this is the original elliptic Cassels–Tate value of $\operatorname{cor}y$ and $z$ after passage to their reduced groups.

The annihilator of $T_m[r^n]$ in a finite group with its perfect pairing is $r^nT_m$. The preimage of $r^nT_m$ in $S_m$ is $r^n S_m$ by divisibility of the kernel of projection. Taking the orthogonal in (4) proves (1). Since $\operatorname{res} S_0=r^m S_m$ and restriction is injective, one has $r^n S_m=\operatorname{res}(r^{n-m}S_0)$ for $n\ge m$, proving (2). At $m=1$ the form $B_1$ is a nonzero scalar multiple of $D_u$, and $S_0[r]\cap r^{n-1}S_0=r^{n-1}S_0[r^n]$. Taking orthogonals yields (3).

For $n=2$ the kernel of $C_r$ equals $rS_0[r^2]$, by the consecutive multiplication-by-$r$ isogeny pairing, as in [Morgan–Smith, §6.1](https://arxiv.org/pdf/2103.08530#page=40). Its image in $S^\vee$ is the annihilator of that kernel because the pairing is alternating at odd $r$. This proves the stated comparison of the two different obstructions.

## Elementary lengths and a finite detection criterion

Let $c=\operatorname{corank} S_0$, and write $r^{e_i}$ for the orders of the elementary divisors of $T_0$. Define
$$
 d_n=\dim_{\mathbf F_r}\operatorname{im}(r^{n-1}:S_0[r^n]\to S)
                              =c+\#\{i:e_i\ge n\}.
$$
Therefore the dimension of the actual left side of (3) is $s-d_n$, the number of positive elementary lengths strictly below $n$. These dimensions are nondecreasing with $n$ and eventually equal $s-c$, recovering the full discrete image. In the uniform nonsingular single-prime family the frequency with which a fixed nonzero rational point class belongs to this finite image is
$$
                         (r^{s-d_n}-1)/(r^{s-1}-1).
$$
The count uses that a rational Kummer class lies in $r^{n-1}S_0[r^n]$ for every $n$, and that $D_u(x,-)$ is uniform among nonzero functionals vanishing on $x$, as in the discrete orthogonal theorem. If $d_n$ equals the known rational Mordell–Weil rank at some finite $n$, the entire original primary Tate–Shafarevich group is finite, since its divisible corank must then be zero. The identities determine these finite obstructions without asserting that such an $n$ occurs for infinitely many $r$.
