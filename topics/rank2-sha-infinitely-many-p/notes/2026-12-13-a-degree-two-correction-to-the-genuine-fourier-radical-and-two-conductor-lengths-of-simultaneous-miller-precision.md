# A degree-two correction to the genuine Fourier radical and two conductor lengths of simultaneous Miller precision

Use $A:y^2=x^3+225$, $N=p^b$, the original numerator $Y=Y_{p^b}$, a point $[N]Q=Y$, and the fixed old torsion translation $U$ on the ray of the [full ordinary Fourier valuations](2026-12-13-the-exact-valuations-of-every-two-sided-fourier-coefficient-of-the-full-original-ordinary-division-fiber.md). For a nontrivial character $\chi$ of $A[N]$ write
$$
          R_f(Z)=\sum_{T\in A[N]}\chi(T) f(Z+T),
               \qquad W=Y+[N]U,\quad W_0=[N]U .
$$
There is a primitive-pairing label $S=S_\chi\in A[N]\setminus\{O\}$ (its order equals that of $\chi$). Write $M_S$ for any Miller function with divisor $N([S]-[O])$. For the invariant derivation $D$ dual to $dx/(2y)$ put
$$
 H_S=-\frac{D M_S}{N M_S},\qquad J_S=\frac{D H_S-H_S^2}{2}.
$$
The functions $H_S,J_S$ have degrees $2$ and at most $3$, respectively, independent of $p,b$. For $f=x$ use $C_f=H_S$, and for $f=y$ use $C_f=J_S$. The genuine resolvents obey
$$
 \left(\frac{R_f(Q+U)}{R_f(U)}\right)^N
       =\frac{M_S(W)}{M_S(W_0)}
                  \left(\frac{C_f(W)}{C_f(W_0)}\right)^N.               \tag{1}
$$
The two corrections are rational on the original base curve and all displayed values are nonzero. The same identity holds with the centered numerator $2Y-N\operatorname{Tr}X$ and its division point, since the reduction and Fourier proofs use only that the numerator belongs to the ratio field.

Assume henceforth that each of the two restrictions of $\chi$ to the connected and opposite CM torsion lines has order $N$. Then at **both** study places, at every choice of extension,
$$
       \frac{C_f(W)}{C_f(W_0)}\equiv1\bmod p^b,\qquad
       \left(\frac{R_f(Q+U)}{R_f(U)}\right)^N
            \equiv \frac{M_S(W)}{M_S(W_0)}\bmod p^{2b}.                 \tag{2}
$$
The quantities compared in the second congruence are units. The constant in the degree-two function also has exact leading absolute height
$$
 H_S(V)=-\frac{y(V)+y(S)}{x(V)-x(S)}+c_S,\qquad
                            h(c_S)=b\log p+O_A(1).                      \tag{3}
$$

## Descent of the two coordinates through one simple pole

Use the local uniformizing parameter $z$ in which $dz=dx/(2y)$. Then $x=z^{-2}+O(z^2)$ and $y=-z^{-3}+O(z)$. There is a unique $\chi^{-1}$-equivariant meromorphic function $s$ with principal part $1/z$ at $O$ and simple poles only along $A[N]$. Indeed the prescribed coefficients at $-T$ are $\chi(T)$, whose sum is zero. By Riemann–Roch and the residue condition these principal parts can be realized: the image of the functions with at most those simple poles has codimension one in the principal-part space and lies on the residue hyperplane. Project to the required character, then uniqueness follows since constants have trivial character. This constructs $s$ over the full torsion field. Equivariance makes its zero divisor one full translation orbit with simple multiplicities. Therefore
$$
                   \operatorname{div}s=[N]^*([S]-[O])
$$
for a unique $S\ne O$. The group-law sum of this principal divisor is $[N]S=O$. It follows that $s^N$ is a constant times $M_S\circ[N]$. By the division-function definition of the Weil pairing the character of translation on $s$ is the pairing with $S$ up to the reciprocal convention. In particular for a character primitive on both CM lines the components of $S$ on those two lines are both primitive.

Comparing double-pole parts shows $R_x=-Ds$, as their difference is constant with nontrivial character. Since $Dx=2y$ and $D(g\circ[N])=N(Dg)\circ[N]$, logarithmic differentiation gives
$$
       R_x(Z)=N s(Z)H_S([N]Z),\qquad
       R_y(Z)=N^2 s(Z)J_S([N]Z).
$$
At $O$ the function $H_S$ has principal part $1/z$ and at $S$ principal part $-1/(z-z_S)$. The standard chord function in (3) has exactly these principal parts. This proves the expression for $H_S$. At $S$, the leading double poles in $D H_S-H_S^2$ cancel. At $O$ it has a double pole, proving the bound on $\deg J_S$. The reduction of $W,W_0$ has a nonzero component at the order of $U$ at each study place, so neither is $O$ or $\pm S$. The full Fourier valuations give nonvanishing of each resolvent. Division of the two displayed identities at $Q+U$ and $U$ now proves (1).

## The exact two poles of the constant

At either study place the reduction $\bar S$ has order exactly $N$ by étaleness of the opposite component. Scale $M_S$ locally to have vertical valuation zero on the good integral curve. Its reduction has divisor $N([\bar S]-[O])$, since the sections are disjoint. This reduction is not a $p$-th power even over the algebraic closure of the residue field: otherwise $(N/p)([\bar S]-[O])$ would be principal, contrary to the order of $\bar S$. Its logarithmic differential is nonzero. It is regular on the special fiber since every zero and pole multiplicity is zero in the residue field. Thus it is a nonzero constant times the invariant differential. In particular $N H_S$ has nonzero constant reduction as a rational function. The chord term in (3) is vertically integral, so
$$
                            v(c_S)=-b
$$
at every extension of either study place.

At each such place, the chord term $L_S=H_S-c_S$ and its invariant derivative are integral at $W$ and $W_0$. Indeed none of the reductions is $O,S,-S$, since $S$ has $p$-power order and the others have an old prime component. Hence $H_S/c_S\equiv1\bmod p^b$ at both arguments. Similarly
$$
     -2J_S/c_S^2
       =1+2L_S/c_S+(L_S^2-DL_S)/c_S^2\equiv1\bmod p^b.
$$
The Miller quotient is a unit by the same good-reduction divisor calculation. Taking $p^b$-th powers in $1+p^b\mathcal O$ gives elements of $1+p^{2b}\mathcal O$ for odd $p$, also in the ramified coefficient fields. This proves (2).

## Global height of the completed zeta value

At good primes away from $p$, the torsion section has nonzero reduction. The vertically normalized Miller function is a unit at the generic point of the special fiber, so its logarithmic derivative is vertically integral. The chord function is vertically integral there as well. With $N$ invertible this gives integrality of $c_S$ at these places, in the given smooth short model. At the finitely many old bad primes, pass once to a fixed field with a smooth good Weierstrass model, using potential good reduction of $A$. Its invariant differential differs by a fixed factor, so the logarithmic derivative remains vertically bounded in the old normalization. The new coordinates of $S$ are integral because its order is prime to the residue characteristic there and its reduction is nonzero. The fixed Weierstrass change of variables bounds the old chord vertically: its denominator is a fixed factor times $x'(V)-x'(S)$, which is a unit at the generic point of the good special fiber. This bounds the total old finite height contribution independently of $p,b$. The two study places together contribute exactly $\log N$.

Over $\mathbf C$ let $\Lambda$ be the period lattice for the chosen differential and choose $s_0\bmod\Lambda$ representing $S$. The constant in (3) is $\zeta(s_0)-\eta_{Ns_0}/N$, with $\zeta$ the Weierstrass zeta and $\eta$ its quasiperiod homomorphism on $\Lambda$. Indeed a Miller function is a constant times
$$
        \big(\sigma(z-s_0)/\sigma(z)\big)^N
                                  \exp(\eta_{Ns_0}z),
$$
as follows from the quasiperiod law and the Legendre relation. Its logarithmic derivative and the zeta addition law give (3) with the stated constant. This is the completed zeta value, smooth and bounded away from $O$, with absolute value $O(1+1/\operatorname{dist}(s_0,\Lambda))$ everywhere.

The complex Galois conjugates over $K$ of a point primitive in both directions cover the product of the two unit orbits, of size $\varphi(N)^2\gg N^2$ by the CM unit-ray formula. Even a uniformly bounded index gives the same estimate. The full $N$-torsion grid has spacing $\gg1/N$ and $O(1+N^2r^2)$ points within distance $r$ of $O$. Integrating this disk count for the positive logarithm, with the identity excluded, gives a bounded average over the primitive orbit. The same argument holds for the other embedding of $K$. The archimedean height contribution is therefore $O_A(1)$, proving (3).

The bounded-degree comparison and its two-place precision hold for every original numerator on the prescribed subray. To deduce finiteness of the original primary one still needs the genuine radical to have nontrivial Kummer character over the torsion field at some depth.
