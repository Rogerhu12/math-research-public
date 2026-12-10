# R57.415. Both original strict groups inside the full depth of the Rankin transfer

Fix $q,d,F,D,\varpi,\rho$ as in R413–414 and put $A=E_d,\ B=E_d^{(-q)}$. For $C=A,B$ write $S_C(m)$ for the strict Kummer group at exponent $q^m$ (kernel of localization at $q$ on the usual Selmer group) and $S_C(0)=0$. Use
$$
           k=q^{n-1}u,\qquad u>0,\quad (u,qH)=1.
$$
By R414 these transfers are all complex nonzero at the center. Put $V=V_q A\otimes\operatorname{Ind}_F^{\mathbf Q}\rho_q^k$, and write $M=T_q A\otimes O_D,\ M^\sharp=T_q A\otimes\varpi^{-1}O_D$ in the rational model of R413. Let $\mathcal C(U)$ denote the kernel of localization at **all** places on $H^1(\mathbf Q,V/U)$, inside the ordinary propagated Bloch–Kato group.

The following are exact equalities of finite groups, with the right sides independent of $u$:
$$
 \begin{aligned}
 K_n^+&=\ker\left(\mathcal C(M^\sharp)
           \xrightarrow{q^n}\mathcal C(M)\right)
                  \simeq S_A(n)\oplus S_B(n-1),\\
 K_n^-&=\ker\left(\mathcal C(M)
           \xrightarrow{q^{n-1}}\mathcal C(M^\sharp)\right)
                  \simeq S_A(n-1)\oplus S_B(n).                         \tag{1}
 \end{aligned}
$$
In particular the **last layer of the first kernel** is
$$
 \frac{K_n^+}{\mathcal C(M^\sharp)[q^{n-1}]}
                          \simeq S_A(n)/S_A(n-1),                       \tag{2}
$$
where the lower strict group is included by the natural torsion inclusion. The second kernel gives the twist in the same fashion. For the whole group in the original lattice there are bounds
$$
 \begin{split}
 \ell_q S_A(n)+\ell_q S_B(n-1)
 &\le \ell_q \mathcal C(M^\sharp)[q^n]\\
 &\le \ell_q S_A(n)+\ell_q S_B(n),                                     \tag{3}
 \end{split}
$$
where $\ell_q=\log_q\#$. Thus the ambiguity in length at the last layer is bounded independently of depth for fixed $q$. An image computed just from the two natural lattices distinguishes the two sources even if the twist also has positive strict corank.

## Finite local conditions in the kernels

For either lattice the discrete quotient has no invariants globally or at $q$. For the local claim recall the fundamental inertia characters $\omega_2,\omega_2^q$ on the $q$-torsion at good supersingular reduction (J.-P. Serre, *Propriétés galoisiennes des points d'ordre fini des courbes elliptiques*, Invent. Math. 15, 1972, §1). Neither is trivial, even on multiplication by $\omega_2^{(q^2-1)/2}$, the restriction of $\delta$. Thus both $A[q]$ and $B[q]$ have zero invariants, as do the two residual extensions in R413. This suffices for discrete invariants.

At the fixed bad primes $l\mid N_d$, $\delta$ is trivial locally. Hence both constituents have zero local $H^0$ at exponent $q$ once $q$ avoids finitely many primes, by the open pro-$l$ subgroup in R413. Local duality via Weil pairing gives zero $H^2$, and local Euler characteristic gives zero $H^1$. This persists for all extensions and finite filtrations by these constituents. The real place contributes no $H^1$.

Consequently for **any** of the isogenies of discrete quotients in (1), or scalar multiplication by $q^s$ on either, the kernel on $\mathcal C$ is the following subgroup of $H^1$ of the finite kernel module: zero at $q$, unramified everywhere else at good places, and zero at the fixed bad places. Indeed the long exact sequence gives injectivity from finite-kernel $H^1$ globally and at $q$, using the invariants of the target. Away from the bad set all modules are unramified. Inertia $H^1$ injects there by trivial action, so unramifiedness is necessary, and it suffices since unramified discrete $H^1$ is zero by R413. On the summands $A[q^s],B[q^s]$ these are precisely the stated strict Kummer conditions. In particular they give the natural identification
$$
               S_C(m)[q^s]=S_C(s)\quad (0\le s\le m)                  \tag{4}
$$
by the same argument with the discrete $C[q^\infty]$.

## The two different kernels

Since $M\subset M^\sharp\subset q^{-1}M$, both arrows of (1) exist and their composites are multiplication by $q^{2n-1}$. Their coefficient kernels are respectively
$$
 \begin{aligned}
 q^{-n}M/M^\sharp &\simeq
      T_qA\otimes (O_D/\varpi^{2n-1}O_D),\\
 q^{1-n}M^\sharp/M &\simeq
      T_qA\otimes (\varpi^{-1}O_D/\varpi^{2n-2}O_D).
 \end{aligned}
$$
The identifications use $q^n$ and $q^{n-1}$, respectively, on the numerator. On both quotients $\rho_q^k$ is trivial on $G_F$ since it is 1 modulo $\varpi^{2n-1}$; this is exactly the ramified precision of R413 §1. Complex conjugation has eigenvalues $1,-1$. In the first kernel the constant coefficient has length $n$ and the $\varpi$ coefficient has length $n-1$ over $\mathbf Z_q$. In the second the constant coefficient has length $n-1$ and the $\varpi^{-1}$ coefficient has length $n$. This proves (1) by the finite local comparison. It proves (2) as well, by (4) and the inclusion of $q^{n-1}$-torsion in $K_n^+$, which follows from $q M^\sharp\subset M$.

For (3), $K_n^+$ is killed by $q^n$ by its coefficient description. The whole $q^n$-kernel uses the nonsplit extension R413 (4). Projection of its strict classes to the quotient gives classes in $S_B(n)$. The projection kernel is exactly $S_A(n)$: the quotient module has no global or $q$-local invariants, and at other good places inertia acts trivially on all three modules, so the injectivity and local checks above apply to the left term. This proves (3) without assuming surjectivity onto $S_B(n)$. In fact the image contains $S_B(n-1)$: in the $(1,\varpi^{-1})$ basis the second coordinate in $q^{-n}M/M^\sharp$ is $q$ times the second coordinate lattice of the full $q^n$-kernel up to sign.

## The exact limiting original layer

Let $r_C$ be the corank of the strict subgroup of the usual $q^\infty$-Selmer group of $C$ over $\mathbf Q$. This is the union in (4), by local and global absence of invariants at the relevant places, the usual unramified comparison, and passage to direct limits. Its $q$-torsion is finite, so it is a direct sum of $r_C$ copies of $\mathbf Q_q/\mathbf Z_q$ and a finite group. Thus
$$
    \ell_q S_C(n)=r_C n+O_{C,q}(1),\qquad
    \ell_q S_C(n)-\ell_q S_C(n-1)=r_C\quad(n\gg_{C,q}1).
$$
The error in (3) relative to the lower bound is always at most $\dim_{\mathbf F_q} S_B(1)$. This proves
$$
    \ell_q\mathcal C(M^\sharp)[q^n]=(r_A+r_B)n+O_{d,q}(1).              \tag{5}
$$

For the original curve $r_A=1+c_d(q)$, where $c_d(q)$ is the corank of its usual primary. Indeed the Kummer sequence gives global corank $2+c_d(q)$, and localization onto the one-dimensional divisible local Kummer group is surjective. A rational nontorsion point remains nontorsion in $A(\mathbf Q_q)$; its projection to the pro-$q$ line is nonzero, and tensoring this line map with $\mathbf Q_q/\mathbf Z_q$ is surjective. Hence for every $n$, (2) has dimension at least $1+c_d(q)$, and for every sufficiently large $n$ it is **exactly** $1+c_d(q)$, uniformly in $u$. Already one layer of dimension at most two suffices for finiteness by parity. In particular under failure of G1 each of the two original curves forces at least three independent classes of exact length $n$ in $K_n^+$ at every depth, even without any contribution from the twist. An upper bound for these locally trivial layers on an unbounded set of coefficient primes is still needed.