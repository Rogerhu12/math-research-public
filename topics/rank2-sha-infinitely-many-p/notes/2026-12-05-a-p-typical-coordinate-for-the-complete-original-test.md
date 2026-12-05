# A $p$-typical coordinate for the complete original test

For $E:y^2=x^3+17$ put $\varpi=dx/(2y)$, $t=-x/y$, $z=17/y^2$, $J=t^6=z(1-z)^2/17$, $w=\int_O^t\varpi$, $H=w/t$. Let $p=6h+1$ be a sufficiently large good split prime, $e=p-1$, and take the CM generator $\pi$ lifting the absolute Frobenius on the special fibre of $E$, with $\pi\bar\pi=p$. This choice is the one in [the two Hermite centres](2026-12-05-two-hermite-centres-for-the-original-fourth-digit.md). Let $D_\varpi$ denote invariant differentiation. For $g=N/D\in\mathbb Q(z)$ use the original reduced fraction, with $N(0)=0$ and $D(0)\ne0$.

There is a strict integral parameter $X=X(t)\in t+t^2\mathbb Z_p[[t]]$ for which
$$
 w=\ell_\pi(X),\qquad \ell_\pi(x)=\sum_{i\ge0}\frac{x^{p^i}}{\pi^i},
 \qquad X([u]P)=uX(P)\quad(u\in\mu_e).
 \tag{1}
$$
Indeed the CM endomorphism $[\pi](t)$ has linear term $\pi t$ and reduction $t^p$ at the selected place. Thus the elliptic formal group is the Lubin–Tate formal group of this series, by uniqueness of its attached law. The logarithm $\ell_\pi$ satisfies $\ell_\pi(x)=x+\pi^{-1}\ell_\pi(x^p)$. Its formal group is integral with $[\pi]\equiv x^p\bmod\pi$ by the functional equation lemma. Since the uniformizer is the very same $\pi$, the two laws are strictly isomorphic **over $\mathbb Z_p$**. The strict isomorphism is $\ell_\pi^{-1}\circ w$ by uniqueness of the normalized logarithm. The Teichmüller action follows because $\ell_\pi(ux)=u\ell_\pi(x)$. See Hazewinkel, *Formal Groups and Applications* (1978), Theorem 8.1.5(iv), §8.3 equations (8.3.1)–(8.3.5), Proposition 8.3.6. Richard Crew, *Local Class Field Theory* (2019), Propositions 6.1.3.1–3 and Corollary 6.1.3.4, pp. 179–181, gives the integral comparison. Equations (6.2.1.1)–(6.2.1.8) and Proposition 6.2.1.1, pp. 184–186, give the specified logarithm and reduction of its endomorphism. [Hazewinkel](https://math.bu.edu/people/jsweinst/AWS/Files/HazewinkelFormalGroups.pdf#page=66), [Crew](https://people.clas.ufl.edu/rcrew/files/LCFT.pdf#page=185)

## Precision of the original derivative gate

With the true derivatives set $C_k^X=\sum_{P\in E[\pi]}D_\varpi^k(X^kg)(P)$ for $k=2,3$. These are locally defined over $\mathbb Q_p$ and give
$$
 v_\mathfrak p(D^{p-2}_\varpi S(O))<4
 \quad\Longleftrightarrow\quad
 v_\mathfrak p(9C_2^X+4C_3^X)<5.
 \tag{2}
$$
Here $D_\varpi g=S$. To check the choice of coordinate in this equivalence, let $W$ be the integral Teichmüller projection in [the two positive weights](2026-12-05-positive-mellin-weights-and-four-tame-blocks.md), and $T$ a primitive point of the connected $\pi$-kernel. The ratio $X(T)/W(T)$ is constant across all conjugates by the tame equivariance, integral, and congruent to one at the maximal ideal of the tame extension, since both coordinates are strict. It therefore belongs to $1+p\mathbb Z_p$. The three units $b^j\tau_j X(T)^j/p$ have exactly the same reductions $(-1)^{j+1}j!$ as the corresponding $W$ units. Across the nonzero kernel, $\binom kj D_\varpi^{k-j}(X^k)/X^j$ is an integral invariant function, whose reduction in $\mathbb F_p$ is its constant term $\binom kj k!/j!$. The $j=0$ term in the differentiated trace vanishes by the original zero mass $\sum_{P\ne O}g(P)=0$. The remaining terms divided by $p$ are precisely these factors times the three positive moments $\mathcal M(j)$. Equation (2) follows from [the two-derivative proof](2026-12-05-two-pure-derivative-traces-at-the-original-conductor.md): if the first moment has valuation two, the unit residues determine the nonzero leading term modulo $p^3$, and if its valuation is at least three, the same residues suffice modulo $p^4$ and give $(9C_2^X+4C_3^X)/p\equiv-36\mathcal M(-1)$. Thus (2) uses the same original Mellin branch and the same threshold.

Let $\Psi_\pi$ denote the degree-$h$ Eisenstein polynomial of the nonzero connected points modulo $\mu_6$. The [one-centre formula](2026-12-05-one-centre-for-the-complete-original-fourth-digit.md) applies verbatim with the distinguished remainders $P_k^X=((X/t)^k/D)\bmod\Psi_\pi^{k+1}$. The corresponding rational functions $t^kNP_k^X$ give the exact $C_k^X$ by agreement of all required derivatives. The fourth digit needs $P_2^X\bmod\pi^2$, $P_3^X\bmod\pi$. For the former, $\Psi_\pi^3=z^{3h}+3\pi z^{2h}A_\pi\bmod\pi^2$ shows that every monomial of exponent $\ge4h$ reduces to zero modulo $(\Psi_\pi^3,\pi^2)$. For the latter use $\Psi_\pi^4\equiv z^{4h}\bmod\pi$. In particular the first $4h$ coefficients of both powers, before division by $D$, are sufficient. All their formal sums are integral by (1). No evaluation of the formal inverse logarithm at a torsion value of $w$ is involved.

## Four blocks with explicit scalars

For $k=2,3$ and $d=0,1,2,3$, set
$$
 c_{k,d}=(-1)^d\frac{k}{de+k}\binom{pd+k-1}{d}.
$$
Then in $K[[z]]/(z^{4h})$ the two complete positive powers are
$$
 (X/t)^k=\sum_{d=0}^3 c_{k,d}\,\pi^{-d} J(z)^{dh} H(z)^{k+de}.
 \tag{3}
$$
Indeed below degree $p^2$ the logarithm in (1) is $X+X^p/\pi=X(1+X^e/\pi)$. Lagrange inversion for $[w^{k+de}]X(w)^k$ gives $\tfrac{k}{k+de}[x^{de}](1+x^e/\pi)^{-k-de}$, the coefficient in (3). Only the four displayed indices contribute. For fixed $k,d$ the scalars $c_{k,d}\pi^{-d}$ lie in the fixed imaginary quadratic $K$ and have absolute logarithmic height $O(\log p)$. This estimate concerns the scalars multiplying $J^{dh}H^{k+de}$. The powers of $17^{-h}$ inside $J^{dh}$ have logarithmic height $O(p)$.

There is a differential formula for the same coefficients. Write $\beta_j=(2/3)_j/j!$, $\Phi(z)=(1-z)^{-2/3}$,
$$
 B(z)=\sum_{j\ge0}\frac{\beta_j z^j}{6j+1},\qquad
 Y=(1-z)^{1/3}X/t,\qquad U=\bar\pi\,17^{-h}.
$$
Since $dw=t\,dz/(6z(1-z))$, one has $w=t(1-z)^{-1/3}B(z)$ and $(6z\partial_z+1)B=\Phi$. Dividing (1) by $t(1-z)^{-1/3}$ and using $J(z)$ gives
$$
 Y+\frac Up z^hY^p=B\pmod{z^{(p^2-1)/6}}.
 \tag{4}
$$
This identity is in rational characteristic zero. The coefficients of $Y$ are $p$-integral, including its constant term one. Euler differentiation preserves the stated $z$-adic precision. With $\theta=z\partial_z$ one obtains at the same precision
$$
 (1+Uz^hY^{p-1})(1+6\theta)Y=\Phi,\qquad
 \Phi Y^2=(1+2\theta)\left(Y^3+\frac{3U}{p+2}z^hY^{p+2}\right).
 \tag{5}
$$
For the second identity, expand both sides and use $1+2h=(p+2)/3$. For any polynomial $Q$, the coefficient pairing of $(1+2\theta)Q$ with $L(1/z)=\sum_{j\ge0}\beta_j z^{-j}/(2j+1)$ equals that of $Q$ with $\Phi(1/z)$. In particular (5) gives an exact integration of the unweighted $S_2^X=(X/t)^2=\Phi Y^2$ at the first four blocks. In the complete trace the source is $gS_2^X$, and Leibniz differentiation leaves $2(\theta g)(Y^3+3Uz^hY^{p+2}/(p+2))$. Distinguished reduction of $S_2^X/D$ also contributes the moving Hermite boundary. The explicit scalars in (3) remove the moving Hurwitz coefficients of the elliptic exponential from the original valuation test. An estimate on the complete weighted combination as $p$ varies remains necessary.