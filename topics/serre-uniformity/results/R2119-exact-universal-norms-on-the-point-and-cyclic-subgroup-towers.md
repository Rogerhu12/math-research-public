# Explicit universal norms on the primitive point and cyclic subgroup towers

**Theorem (proved).** Keep the integral case of [the cyclic subgroup theorem](R2119-the-line-field-class-quotients-and-the-half-slope-at-an-actual-pole.md), with full nonsplit normalizer image at $p>37$ and good supersingular reduction after at most a quadratic twist at $p$. Write $P_n$ for compatible primitive points of order $p^n$, $K$ for the sign field and
$$
    A_n=\mathbf Q(P_n),\quad X_n=\mathbf Q(x(P_n)),\quad
    L_n=\mathbf Q(\langle P_n\rangle),\qquad F_n=KL_n .
$$
In a Weierstrass equation of discriminant $\Delta$ put
$$
      f(Z)=\frac{\Delta}{(x(Z)-x(2Z))^6},\qquad
      u_n=f(P_n),\qquad
      v_n=N_{X_n/L_n}(u_n).
$$
These definitions are independent of the Weierstrass equation. At each step $n+1\to n$, $u_{n+1}$ has norm $u_n$ in both the $A$ and $X$ towers, and $v_{n+1}$ has norm $v_n$ in both the $L$ and $F$ towers. If $\mathfrak p$ denotes the unique prime above $p$ in the field in question, then
$$
      (u_n)=\mathfrak p^{12}\ \text{in } A_n,\qquad
      (u_n)=\mathfrak p^6\ \text{in } X_n,\qquad
      (v_n)=\mathfrak p^6\ \text{in } L_n,\ F_n.                   \tag{1}
$$
The ratios $f([a]P_n)/u_n$ for fixed $a\in\mathbf Z_p^\times$ are norm-compatible ordinary units. So are the ratios in $K(P_n)$, where the same assertions for the $A$ tower hold by base change. These give universal norms of actual units along one chosen direction.

## 1. Distribution with its exact constant

Both numerator and denominator in $f$ have weight twelve and the translation in the $x$ coordinate cancels. Its divisor in characteristic zero is
$$
       12\sum_{T\in E[2]}[T]-6\sum_{0\ne T\in E[3]}[T].
$$
Indeed $x(Z)-x(2Z)$ has poles of order two at the four points of $E[2]$, including the origin where its leading coefficient in the standard parameter is $3/4$. The other eight points indicated are zeros, so all are simple. Since multiplication by $p$ permutes both sets, the pushforward divisor equals the original divisor. Thus for a constant $c\in\mathbf Q^\times$,
$$
                 \prod_{[p]Y=Z} f(Y)=c f(Z).
$$
Expanding near the origin on the branch through the origin, the linear term of $[p]$ is $p$ and the order of $f$ there is twelve. It follows that
$$
                  c=p^{-12}\prod_{0\ne T\in E[p]} f(T).             \tag{2}
$$

At any finite place away from $p$ pass to a good model, possible by integrality. A primitive $p$-power point and its double have nonzero distinct reductions up to sign by étaleness. The coordinate difference is a unit, also in residue characteristics two and three since $x$ is the quotient by inversion. Thus $f$ has valuation zero there at all such points. At $p$ work over a field of good reduction using a good equation, normalizing by $v(p)=1$. The primitive formal parameter of exact order $p^n$ has valuation $1/((p^2-1)p^{2n-2})$, by the supersingular parameter argument of [the cyclic transitivity proof, §4](R2119-simultaneous-transitivity-on-all-cyclic-isogeny-degrees-at-large-integral-height.md). Equivalently the good twist has primitive torsion parameters at these valuations by the height-two Lubin–Tate law. The leading coefficient $3/4$ is a unit, whence
$$
          v(f(P_n))=12/((p^2-1)p^{2n-2}).
$$
All finite valuations of $c$ consequently vanish. The product in (2) is the square of the rational product over pairs modulo sign, so $c>0$. This proves $c=1$.

## 2. Descent along generators

By [the degrees and the single-place calculation](R2119-the-rational-point-and-single-coordinate-fields-at-every-torsion-depth.md), the $p^2$ embeddings at a point step take $P_{n+1}$ to all preimages of $P_n$. At a coordinate step they take the class modulo sign to precisely those same preimages modulo sign, with the unique choice mapping to $P_n$. Distribution proves both norm identities. All these point and coordinate fields are totally ramified at $p$, of degrees $(p^2-1)p^{2n-2}$ and half that number. This gives the first two assertions of (1). The ratio assertion follows also since multiplication by a unit permutes the preimages of compatible points.

The generators of a fixed cyclic subgroup modulo sign index the conjugates over $L_n$ by the degree formulas. Norm transitivity through the two intermediate fields $X_n,L_{n+1}$ of $X_{n+1}/L_n$ therefore gives $N_{L_{n+1}/L_n} v_{n+1}=v_n$, and the residue degree in $X_n/L_n$ is one. This proves (1) over $L_n$. Adjoining $K$ gives a quadratic extension unramified of degree two at $p$ throughout, since $K$ is inert and the fields over $\mathbf Q$ are totally ramified. The step degrees are unchanged, so the same norm assertions hold after this base change.

## 3. Capitulation and the actual unit norm index

Write $U_n=\mathcal O_{F_n}^\times$ and $C_n=\operatorname{Cl}(F_n)$, and let $j_n:C_n\to C_{n+1}$ be extension of ideals. Then
$$
             [U_n:N_{F_{n+1}/F_n}U_{n+1}]=|\ker j_n|
                 \ \mid\ |C_n[p]\cap\ker\alpha_n|,                 \tag{3}
$$
where $\alpha_n:C_n\to\mathbf Z/p^n$ is the first class coordinate of the cyclic subgroup theorem. In particular the classes on which this coordinate is nonzero cannot capitulate even arbitrarily far up the tower. Every auxiliary class detected at the first stage thereby imposes restrictions on the unit norm indices.

Here $F_{n+1}/F_n$ is cyclic of order $p$ by the line stabilizer calculation, totally ramified at the unique prime above $p$, unramified elsewhere by the prime-to-$p$ order of potentially good inertia, and both fields are totally imaginary. Write $G$ for this cyclic group. For fractional ideals $I$ and principal ideals $P$ one has
$$
          I_{F_{n+1}}^G/I_{F_n}\simeq\mathbf Z/p,\qquad
          P_{F_{n+1}}^G/P_{F_n}\simeq H^1(G,U_{n+1}).
$$
The first statement follows place by place, the second from Hilbert 90. The natural map from the second quotient to the first has kernel $\ker j_n$ and is onto by the explicit principal sixth power in (1). The unit Herbrand quotient is $1/p$: the rational unit representation is a sum of $[F_n:\mathbf Q]/2$ regular representations minus one trivial representation by Dirichlet's theorem. The quotient is unchanged under finite-index lattice changes or finite torsion, the regular lattice contributes one and the trivial lattice contributes $p$. Thus
$$
             |H^1(G,U_{n+1})|=p[U_n:N U_{n+1}],
$$
giving the equality of (3). The kernel of extension is killed by $p$ by the norm back down. On $\alpha_n$ the extension is multiplication by $p$ into $\mathbf Z/p^{n+1}$ by the transfer calculation, hence injective there at every step. This proves the divisibility. Equation (3) is an assertion about norms of ordinary units, not merely about units which are norms of field elements.
