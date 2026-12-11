# One bounded preselection for all high line levels, with class rank at least a constant times the cube root of the degree

Take the single sufficiently large actual exceptional prime $p$ and $r=17$ or $19$ of [the infinite auxiliary tower](R2119-infinitely-many-simultaneous-ordinary-class-quotients-for-one-fixed-exceptional-prime-and-one-fixed-elliptic-target.md). Use its $A=X_0(r)$, $L_u$, $\Gamma_j$, $t_j$ and $D_u=r^{3(u-1)}r(r^2-1)$. In this result the preselected field and the finite list of auxiliary points are fixed before the original $E$ and before the line level $u$.

**Theorem.** There are a solvable Galois field $F_0/\mathbf Q$ of absolutely bounded degree and a finite Galois-stable set $\mathcal P\subset A(F_0)$ of absolutely bounded size, depending only on $p,r$, with the following properties. Put
$$
      M_n=F_0(A[p^n],p^{-n}\mathcal P),
        \qquad W_{u,n,a}=M_n L_u(E[a]).
$$
There is $u_0=u_0(p,r)\ge2$ such that for every $u\ge u_0$, $n,a\ge1$, one has simultaneous compatible quotients
$$
    \mathrm{Cl}(W_{u,n,a})/
         \langle[\mathfrak q]:\mathfrak q\mid p\operatorname{den}j(E)\rangle
          \ \twoheadrightarrow\
          \bigoplus_{j=u_0}^{u} A[p^n]\otimes_{\mathbf Z_p}\Gamma_j^\vee .
                                                                    \tag{1}
$$
In particular at $a=1$ and any fixed $n$ the number of independent cyclic factors of order at least $p^n$ in the ordinary $p$-primary class group, even after deleting all indicated prime classes, is at least
$$
   2(r+1)(r^{u-1}-r^{u_0-2})
           \ \gg_{p,n}\ [M_n L_u:\mathbf Q]^{1/3}.                 \tag{2}
$$
At $n=1$ this is a bound for the $p$-rank on a tower with a single fixed preselected base $M_1$. Taking inverse limits through all $u,n,a$ still gives the full product of all the Tate-module summands of the infinite auxiliary tower, including the finitely many earlier ones with their depth shifts.

## One local field, once

As in [the proof removing the high-level shifts](R2119-no-division-loss-at-any-sufficiently-high-auxiliary-level-on-the-same-fixed-elliptic-target.md), put $K=\mathbf Q_{p^2}(p^{1/12})$. After rescaling a short model of $E$ by $p^{v_p\Delta/12}$ the good special curve is defined over $\mathbf F_p$ and supersingular. Thus the unramified quadratic Frobenius acts by $-p$ on prime-to-$p$ torsion. In particular every completion of every $L_u$ over $p$ embeds in $K$. The field $K$ is Galois since $\mu_{12}\subset\mathbf Q_{p^2}$. All these claims apply without fixing any other reduction behavior of the input.

Take a quadratic number field inert at $p$, adjoin $\mu_{12}$ and $p^{1/12}$ and call the resulting field $F_1$. It is solvable Galois of degree at most $96$ and a completion at $p$ is $K$. Choose at most $26$ representatives of generators of $A(K)/p$ by the open formal lattice and the elliptic torsion bound. The classes are open, so choose affine points away from the branch of the Weierstrass $x$-map. Approximate their $x$-coordinates by elements of $F_1$ and lift in $K$ by Hensel to actual points in the prescribed classes. Adjoin their quadratic coordinates and all conjugates to get $F_0$ and include the points and all their conjugates in $\mathcal P$. Thus $[F_0:\mathbf Q]\le96\cdot 2^{96\cdot26}$ and $|\mathcal P|\le2\cdot96\cdot26$, with no change as $u$ varies. Its degree is prime to large $p$. The representatives span modulo $p^n$ in $K$ for **every** $n$, by iterating the generation modulo $p$ inside this one field. Under every choice of local embedding, the selected conjugates generate the required images in the possibly larger completion. In particular they accommodate all the input completions simultaneously.

Use this $F_0,\mathcal P$ in place of every $F_{0,u},\mathcal P_u$ in §§3–4 of the infinite auxiliary tower. The representation proof there requires only solvability, degree prime to $p$, and the stated local generation. Hence its full conclusions with the individual shifts hold on these fields. The high-level shift theorem gives $t_j=0$ for $j\ge u_0$, proving (1). Summing the ranks gives the first expression of (2), and $[M_nL_u:\mathbf Q]\le[M_n:\mathbf Q]D_u$ gives the last inequality. Here $[M_n:\mathbf Q]$ is bounded in terms of $p,n$ by the uniform degree and size bounds just given and the finite torsion and division degrees.

The same construction may be made jointly for $17,19$ by taking a common $F_1$ and combining their two sets in $F_0$. The joint special linear groups, independent signs and all-torsion argument of [the two elliptic towers](R2119-a-simultaneous-rank-72-ordinary-quotient-through-every-original-division-layer-and-all-fixed-target-depths.md) persist since the compositum of the two original line fields and $F_0$ still has degree prime to $p$. Indeed the two inertia groups in that proof retain their full pro-$p$ unipotents over any such field. The two towers' high summands therefore occur together in (1) on the combined field, without requiring the two local point sets to be separately disjoint as scalar fields.
