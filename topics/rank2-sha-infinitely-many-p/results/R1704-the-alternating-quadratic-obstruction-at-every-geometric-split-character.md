# R1704 — The alternating quadratic obstruction at every geometric split character

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-alternating-quadratic-obstruction-on-every-split-hyperplane-and-its-full-normal-variation.md)。以下保留全部证明正文。

# The alternating quadratic obstruction on every split hyperplane and its full normal variation

Use the fixed curve $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-11})$, $k=\mathbf F_p$, $V=E[p]$, $S=\operatorname{Sel}_p(E/\mathbf Q)$, $W=S\oplus kT_-$ and the direct sum $\mathcal X$ of the acyclic split characters in [the split differential calculation](../notes/2026-12-10-the-differential-of-the-minimum-split-trace-spans-the-original-selmer-group-and-determines-the-full-new-primary.md). Use the same finite conditions and pairings. We allow scalar extension to $\bar k$ throughout. Each particular choice uses just a finite extension, and cochains and local finite subspaces on copies of $V$ are extended linearly. In particular above $p$ this means flat cohomology on the corresponding finite direct sums with unramified descent. Write $l_\chi\in S^\vee$ for the first obstruction against $T_-$. Set $L_\chi=\ker l_\chi$, taking $L_\chi=S$ when the row vanishes.

For every $\chi$ there is a canonical alternating form
$$
                             C_\chi:L_\chi\times L_\chi\to k
$$
over the coefficient field in use. Its radical is precisely the positive image at level one of finite classes on $T_3(\chi)=V\otimes k[t]/t^3$ with twist $\exp(t\chi)$. On any finite-dimensional space of characters it is the restriction of a matrix of alternating forms with **homogeneous quadratic** entries in the characters. For each $0\ne\chi$ one has
$$
     \boxed{\quad
        \{(d C)_\chi(\delta)|_{L_\chi} : l_\delta=0\}
                              =\bigwedge^2 L_\chi^\vee.
            \quad}                                                 \tag{1}
$$
Here the derivative is along a fixed hyperplane, so it is intrinsic. At a geometric point the new directions in (1) may be linear combinations over the coefficient field of fresh rational prime directions. Any finite set can be avoided. When $\chi$ and the requested alternating form are defined over $k$, a single fresh prime suffices.

## The second obstruction on the kernel

Write $A_e=k[t]/t^e$. If $x\in L_\chi$ choose a finite lift $X=x+t x_1$ to $T_2(\chi)$ fixed by reflection. This is possible by the symmetric first form, whose blocks on equal signs are zero. A global correction at the next step satisfies
$$
             d x_2=-\chi\cup x_1-\tfrac12\chi^2\cup x                 \tag{2}
$$
where $\chi^2(g)=\chi(g)^2$. Local finite corrections exist. At $p$ the character is unramified, hence locally a scalar multiple of the unramified character sending Frobenius to one. For the latter character at a nonsplit place this follows from the local Kummer sequence on the unramified degree-$p$ cyclic norm kernel, whose Kummer images project surjectively between levels. Equivalently use this one model at every place above $p$, scaling $t$ by the local scalar, with split direct sums when zero. The other places use unramified or acyclic conditions. Global corrections without finite conditions exist by $\Sha^2(F,V)=0$. Given local finite corrections $x_{2,v}$, define
$$
     C_\chi(x,y)=\sum_v \operatorname{inv}_v
             e_p((x_2-x_{2,v})\cup y),\qquad y\in L_\chi .
$$
Global reciprocity and self-duality of the local elliptic conditions remove all correction choices. Changing $x_1$ by a finite class $u$ changes the value by $b_\chi(u,y)=0$. This also proves independence from representatives, since changing a representative by a coboundary lifts by changing the full cochain by a coboundary. The sum is alternating. Pair two global third lifts under $[\, ,\,]_3$ of the split differential proof and compare with local finite lifts. The discrepancy terms add as $C_\chi(x,y)+C_\chi(y,x)$ because the two extreme terms of the coefficient pairing have the same sign, and the discrepancy-discrepancy term is zero. The sum is zero by global reciprocity and local isotropy.

For the radical assertion, finite lifting at level three clearly implies annihilation. Conversely the discrepancy functional on $W$ can be taken positive by averaging, since the second correction for positive $x$ is positive. If it vanishes on $L_\chi$, it is a multiple of $l_\chi$ on $S$, zero if $l_\chi=0$. Changing $x_1$ by a multiple of $T_-$ removes it by symmetry of the first form. Poitou–Tate now removes the local discrepancies by a global class. This proves the assertion.

## Polynomial representatives, including geometric points

We detail how to make these choices polynomial without taking a quotient by the varying row. Fix a finite-dimensional coordinate space $U\subset\mathcal X$ and linear cocycle representatives on $S$. On the linear kernel of
$$
              U\otimes S\to k,\qquad \chi\otimes x\mapsto l_\chi(x),
$$
one can choose $x_1$ linearly for the summed first lifting problems. In detail, sum the equations $d x_1=-\chi\cup x$ and their local finite corrections on a tensor decomposition. Those local corrections may be chosen bilinear. At $p$ use the model unramified character above and scale the top correction linearly by its scalar. At good places off the support use unramified lifts, and on the support the local conditions are automatic. The obstruction on positive test classes vanishes by reflection and the remaining one is precisely the displayed linear function. Thus the required solutions exist on a basis of the kernel, by Poitou–Tate. Extend the choice to a linear function of the entire tensor by arbitrary complementary values. On every rank-one input in the kernel it gives a finite first lift, also after extending scalars.

The right side of (2) now has a homogeneous quadratic expression in $\chi$, linear in $x$. A linear section of the differential on the space of coboundaries, extended arbitrarily to the finite-dimensional span in question, supplies $x_2$ with these same degrees on all permissible inputs. Local corrections can be taken with these degrees too. For specificity at $p$, write $\chi_v=a\nu$ for the fixed unramified $\nu$ above. Choose linearly in $x$ finite local lifts $x+t u+t^2 w$ for $\nu$, using fixed first representatives. Then $r=x_1-a u$ is an ordinary local finite cocycle at every permissible input, and a linear first correction $r_1$ for it at $\nu$ gives
$$
                         x_{2,v}=a^2 w+a r_1 .
$$
The formula holds at $a=0$ as well. This is obtained by addition after the substitution $t\mapsto at$ and works for cochains by lifting coboundaries. At ordinary good unramified places the same argument uses the unramified procyclic quotient. At acyclic places use a linear section for (2) locally, since finiteness imposes no condition there. All global cochains span finite-dimensional spaces with a common finite ramification set. Outside this set the discrepancy pairs have zero invariant. Taking a linear extension of the local invariant evaluation from closed cochains on the required spans, then antisymmetrizing, gives an alternating homogeneous quadratic representative as asserted. The argument is linear algebra over $k$ and all identities on admissible inputs continue to hold over finite extensions.

## Mixed coefficient

If $l_\delta=0$, choose for $x\in L_\chi$ the first correction at $\chi+s\delta$ to be $x_1+s u_1$, using finite first corrections at both directions. Choose $X=x+t x_1$ and $Z=y+t y_1$ invariant. For a fresh $\delta$ splitting at the fixed places one has
$$
                 (dC)_\chi(\delta)(x,y)=B_\delta(X,Z).               \tag{3}
$$
Indeed the coefficient of $s$ in (2) is
$$
              -\delta\cup x_1-\chi\cup u_1-(\chi\delta)\cup x ,
$$
with pointwise product in the last term. This is exactly the top correction equation for the twist $1+\epsilon\delta$ of $T_2(\chi)$ with bottom correction $u_1$. The latter is globally finite as a first lift for $\delta$. Thus the local comparison for $B_\delta$ can use the same bottom correction everywhere, and its top discrepancy pairs with $y$. These choices are finite locally. At places where $\delta=0$ locally, take an ordinary first lift in $\chi$ of the finite cocycle $u_1$ for the mixed term. Equivalently this is the change obtained by adding $s t$ times that lift in the third-level calculation. Away from the fixed places use unramified corrections or acyclicity. This proves (3), also as a formal coefficient identity.

## Geometric surjectivity

For $0\ne\chi$ over $\bar k$ choose a basis $x_i$ of $L_\chi$ over a finite field of definition and fixed invariant first lifts $X_i$. Use all pairs $X_i,X_j$ in the corrected primitive calculation of the split differential proof. Require the new prime to split in every old single-prime field in the support, so that its Frobenius acts by $-1$ on $T_2(\chi)$. This is compatible with the radical and scalar prescriptions by the same weight separation. Impose $l_\delta=0$ first. All new primitive evaluations are then varied by triple commutators.

To be explicit, choose $s$ with zero vector translations and $\chi(s)=\lambda\ne0$ by selecting a coordinate in the support with nonzero coefficient. Let $a,b$ fix all old fields and give first translations $r(\cdot)v$ and $s'(\cdot)w$ on $S$, for arbitrary $k$-rational functionals $r,s'$ and $e_p(v,w)=1$, with zero negative translations. On $[s,a]$ each $X_i$ has value $t\lambda r(x_i)v$, with all bottom values zero. Thus multiplying the old Frobenius by $[[s,a],b]$ changes the matrix of (3) by a common nonzero factor times
$$
              \lambda\big(r(x_i)s'(x_j)-s'(x_i)r(x_j)\big)_{ij}.
$$
This follows from the primitive commutator formula, since $[\, ,\,]_2$ is symmetric. Neither the cocycle correction at Frobenius nor any first form changes. The shifts are differences of values at actual fresh primes with the same normalized tame generator, by Chebotarev applied to the finite cochain data. The restrictions of the $k$-rational functionals span $L_\chi^\vee$ after extending scalars, proving (1). For rational $\chi$ the shifts add under multiplication of the commutators, since all the cocycles vanish on them. They fill the alternating matrices already over $k$ and allow one prime with any specified matrix. This proves both assertions.
