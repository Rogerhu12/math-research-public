# Reciprocal cubic splitting on the two actual supports and the two rational Mordell targets

**Proved.** Use [the integral Cardano comparison](R2119-the-two-cardano-sides-and-the-true-symplectic-sign-without-a-common-two-division-module.md) with $K=k_2=M=\mathbf Q(\zeta_3)$, without assuming a common two-division module. Set
$$
 n=(p+1)/3,\qquad c_0=4^n p,\qquad
 D=Jb/4,\qquad H=J/(4b),\qquad L=c_0 H^{-n}
             \quad\bmod\mathbf Q^{\times3}.
$$
All the classes below are rational; power exponents on classes can be reduced modulo three. The factor $4^n$ is relevant: $c_0$ represents the rational cubic character from the reference $A_1$, whose generator convention uses a dyadic condition.

For each prime $q\ge5$, $q\ne p$, we have the following **reciprocal** conditions:
$$
 \begin{array}{rcl}
   q\mid R_{J/b} &\Longrightarrow& D\in\mathbf Q_q^{\times3},\\
   q\mid R_{Jb} &\Longrightarrow& L\in\mathbf Q_q^{\times3}.
 \end{array}                                                     \tag{1}
$$
In particular when $9\mid p+1$ **every** prime in $R_{Jb}$ makes $p$ a local cube. On the $U$-side it also makes $-p$ a square, so there $-p$ must be a sixth power. This last conclusion uses the actual order of the two sides in the cited theorem.

For $9\mid p+1$, write $F_\pm=D p^{\pm1}$, put $C_F:y^2=x^3+(F/2)^2$ and denote by $\varphi_F:C'_F\to C_F$ the dual of the quotient by $(0,F/2)$. Then
$$
  \langle D,p\rangle\subset
  \operatorname{Sel}_{\varphi_{F_+}}(C'_{F_+}/\mathbf Q)
         \ \cap\ \operatorname{Sel}_{\varphi_{F_-}}(C'_{F_-}/\mathbf Q)
          \ \subset\ \mathbf Q^\times/\mathbf Q^{\times3}.           \tag{2}
$$
The two targets are exactly the two untwisted rational Mordell targets for $z=J$ of [the all-angle theorem](R2119-every-nontrivial-cm-angle-of-the-original-eisenstein-rotation-at-finite-and-infinite-cusps.md). If $D$ is not a rational cube, this is a common plane, and each source has nonzero full three-Selmer group.

## 1. Computing the reverse local character

The direct assertion is §4 of the Cardano comparison when $q$ splits in $M$, and otherwise follows from $3\mid v_qD$ since all $q$-adic units are cubes for $q=2\bmod3$. At an opposite prime $3\mid v_qH$, so again we need only treat the split primes. Use the reduced equations $y^2=x^3+B$ and $y^2=x^3+C$ of that comparison, with $d+e=3$. Compare **both** to $A_1$ over $\overline{\mathbf F}_q$. Let $\pi$ be arithmetic Frobenius of $A_1$ on its $p$-torsion in the CM field, and let $\rho_B,\rho_C\in\mu_6$ be the scalars multiplying it under the two geometric identifications. If $\kappa_z$ denotes the cubic Kummer character in the convention $\psi_{A_z}=\psi_{A_1}\kappa_z^{-1}$, then on this Frobenius
$$
                     \rho_B^2=\kappa_B^{-1},\qquad
                     \rho_C^2=\kappa_C^{-1}.
$$
Indeed the sextic twisting character is multiplicative in the constant coefficient, and squaring amounts to changing the coefficient from $B$ to $B^2$, and similarly for $C$. Residue Kummer characters here can equally be evaluated using any unit lifts. Because the actual comparison is conjugate-linear,
$$
         \bar\pi/\pi=\rho_B\rho_C \pmod p,\qquad
         (\bar\pi/\pi)^2=\kappa_H^{-1}\pmod p.                    \tag{3}
$$
For the last identity use $BC=\pm\overline{s b^2/(12q^6)}$ and $[H]=[s b^2/12]$, by $J=-c_4^3/(3s^2)$.

Now apply $\theta^n$, where $\theta$ is the faithful projective residue character taking $\zeta_3$ to $\zeta_3^{-1}$. The left side of the second equality in (3) gives $\Xi^{-4n}$, with $\Xi=\theta(\psi_{A_1}\bmod p)$, and the right gives $\kappa_H^n$. For $3\nmid n$ the reference calculation in the last section of the all-angle theorem gives $\Xi^n=\kappa_{c_0}^{-1}$: $4^n$ gives the stated $2^a$ in the same rational cube class, and $4^np$ is a cube at three. Thus $\kappa_{c_0}=\kappa_H^n$ on this Frobenius. For $3\mid n$, the same reference calculation gives $\Xi^n=\kappa_p^{\pm1}$; either sign gives $\kappa_p=1$ here as $\kappa_H^n=1$. Since $M$ splits at $q$ and all the characters being compared in the last step are unramified there, this proves the second assertion of (1).

For perspective, when $3\nmid n$ the two rational targets in that theorem have parameters satisfying
$$
     [2t_\pm]=[D^{1\pm n} L^{\pm1}].
$$
Indeed $D^n L=c_0 b^{-n}$ in cube classes. For $\sigma=\pm1$ congruent to $n\bmod3$ the mixed one has $[2t_\sigma]=[p^\sigma J]$. Its Selmer class from the rotation, together with its torsion line, was already treated in [the original rotation theorem](../notes/2026-12-07-the-original-cubic-rotation-inside-an-all-support-mordell-isogeny-selmer-group.md); that membership is not a second independent rank assertion here.

## 2. The additional common plane for nine dividing the level increment

Suppose $3\mid n$. Then $[L]=[p]$, and the same formula for $2t_\pm$ is exactly $[F_\pm]$ up to interchanging the signs. By [R24, Lemma 24.1](R24-quartic-parameter-and-discriminant-rigidity.md) the minimal discriminant valuations at $p$ of $E$ and $A_b$ agree. Thus $v_pJ\equiv-4v_pb\bmod3$, and $D$ is a cube in $\mathbf Q_p$ since $p\equiv2\bmod3$.

Use the Kummer description of the cited rotation theorem, §1: the local image contains $F$ from the rational three-torsion and at good primes of residue characteristic different from three contains the unramified classes. The latter statement follows also by reduction, Lang's theorem over the finite residue field and invertibility of the isogeny on the formal groups. At $p$, $D$ is trivial; at two and three, $p$ is a local cube by oddness and $p\equiv-1\bmod9$, respectively. In each case both classes lie in the local span of $F_\pm$. The same holds at every prime of $R_{Jb}$ by (1). At every remaining finite prime both are units up to cubes, and we may choose a unit representative of $F_\pm$, giving good reduction. Over the reals the quotient by cubes is trivial. This proves (2).

Finally the $p$-valuation shows that $D$ and $p$ are independent if $D$ is nontrivial globally. The map from the isogeny Selmer group into the full three-Selmer group of $C'_F$ has kernel of dimension at most one, by the exact sequence for the factorization of multiplication by three (the possible kernel comes from the rational points of the dual isogeny kernel). This proves the last assertion in the statement. The extra class need not be represented by a rational point; the proof does not presume vanishing of Tate–Shafarevich groups.
