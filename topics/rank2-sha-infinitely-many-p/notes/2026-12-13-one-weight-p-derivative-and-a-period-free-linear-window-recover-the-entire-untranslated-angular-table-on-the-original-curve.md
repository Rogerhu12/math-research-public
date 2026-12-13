# One weight-p derivative and a period-free linear window recover the entire untranslated angular table on the original curve

Let $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and $G$ be the [original conductor-ninety function](2026-12-13-the-exact-symplectic-fourier-self-duality-of-the-original-elliptic-function-and-its-unit-at-every-nonzero-additive-frequency.md). Write $\partial$ for the invariant derivation in $dz=dx/(2y)$. Choose a sufficiently large split ordinary $p$, place $\mathfrak p$, and a generator $\pi$ of its ideal with connected kernel. Put $a_p=p+1-\#A(\mathbf F_p)$ and $a=\psi((\pi))$, so $v_p(a)=1$, $a\bar a=p$, and $a+\bar a=a_p$. Every such $p$ is nonanomalous on this curve: $(0,15)$ has exact order three by the horizontal flex tangent, and has this order after good reduction away from three. Thus $a_p\equiv1\pmod p$ would give $\#A(\mathbf F_p)=p$ by the Hasse bound for large $p$, a contradiction.

Take any auxiliary conductor $N$ supported at good split primes away from $90p$. Let $S$ run over its doubly primitive labels, $\rho(S)$ their image in any $p$-group quotient $\Delta$ of the angular ratios. Use the same choice of primitive base label for each table. Set
$$
     \mathcal G_r=\sum_S (\partial^r G)(S)[\rho(S)],
       \qquad g=\rho([\pi]S)/\rho(S),\qquad
          E=1-\bar a^{-1}[g]^{-1}.                                    \tag{1}
$$
All table coefficients are integral at $\mathfrak p$. The unit $E$ belongs to $\mathcal O[\Delta]^\times$ for every depth and product: its augmentation reduces to $1-a_p^{-1}\ne0$, and the residue group algebra of a finite abelian $p$-group is local.

**The complete residual table has the single positive-weight formula**
$$
               \mathcal G_{p-1}\equiv a_p E\mathcal G_0\pmod p.        \tag{2}
$$
In particular the full residual augmentation orders and the residual principal ideals coincide. At a cyclic quotient, if the original table has initial degree $k$, its first unit coefficient at degree $k$ is multiplied by $a_p-1\bmod p$. On the [retained large-order split conductors](2026-12-13-elliptic-addition-gives-an-integral-jacobi-transform-of-the-original-angular-coproduct-and-a-large-rank-for-the-translated-mixed-first-derivatives.md), at an ordinary study prime the initial degree is $2b$ in the notation of the genuine point quotient. The coefficient $[X^2]\mathcal G_{p-1}$ is a unit exactly when $b=1$, which suffices for the triviality of the full usual primary group. Thus the lowest potential detector here is quadratic. All its multiplicative character evaluations are the [absolutely convergent weight-$p$ Euler products](2026-12-13-the-sixth-derivative-of-the-original-conductor-ninety-function-on-untranslated-primitive-torsion-is-a-normal-basis-for-every-unit-invariant-angular-row.md).

More generally, for every $h\ge1$ put $u=\lceil h/(p-1)\rceil$ and use the integer polynomial
$$
      B_h(Y)= Y^u\sum_{j=0}^{h-1}\binom{u+j-1}{j}(1-Y)^j
                =\sum_{k=u}^{u+h-1} b_kY^k .
$$
Then
$$
          E\mathcal G_0\equiv
             \sum_{k=u}^{u+h-1} b_k a_p^{-k}\mathcal G_{k(p-1)}
                       \pmod {p^h}.                                    \tag{3}
$$
The highest derivative has order at most $ph$, and the coefficients use only rational numbers integral at $p$. The inverse of $E$ is integral at all depths, so (3) recovers the undepleted table without a precision loss. The labels, the original unshifted point, the integral coefficient ring, and the whole group ring may be retained throughout.

## The first congruence on the elliptic curve

In characteristic $p$, $\partial^p=H\partial$ for the Hasse scalar in this differential, with $H=a_p\bmod p$. Indeed the restricted $p$th power of the invariant vector field is its Hasse multiple, and the Cartier scalar on the invariant differential equals the Frobenius trace modulo $p$ over $\mathbf F_p$. The rational function $\partial^{p-1}G-HG$ has zero derivative and is a $p$th power over the algebraic closure. In the translated parameter $t=-x/y$ giving $dz/dt=1$ at the origin, the leading coefficient at a simple pole of residue $r$ of $\partial^{p-1}G$ is $(p-1)!r=-r$ at order $p$. The residues of $G$ are old sixth roots of unity divided by $90$; they are in $\mathbf F_p$ since $p$ splits. Hence $\partial^{p-1}G-HG+G^p$ is a $p$th power with no poles: its top poles cancel, and a residual pole of a $p$th power would have order at least $p$. Its constant is zero. In fact the sum of all translates by the old $A[90]$ annihilates $G$ by its defining sum with nontrivial character, and hence annihilates its derivatives and its $p$th power; the number of translates is a unit. This gives the global rational-function identity
$$
                         \partial^{p-1}\bar G=H\bar G-\bar G^p .       \tag{4}
$$
For the full angular table one may equally use the following argument at $h=1$, which fixes the Frobenius orientation with the connected CM generator.

## All precisions at the genuine labels

Over the completed maximal unramified integers choose an isomorphism $\iota:\widehat{\mathbf G}_m\to\widehat A$ of the ordinary height-one formal groups. If $z$ is the multiplicative parameter, write $\iota^*dz_A=\Omega_p\,dz/(1+z)$, where $dz_A$ is the chosen invariant differential and $\Omega_p$ is a unit. Then $D=(1+z)d/dz$ on pullbacks is $\Omega_p\partial$. The identity $D^p=D$ in characteristic $p$ gives $\Omega_p^{-(p-1)}\equiv H\pmod p$ by transport of the restricted vector fields.

For each $S$, the integral transform $G(S+\iota(z))$ is the Amice transform of a bounded measure on $\mathbf Z_p$: its coefficients are its integral binomial moments. Integrality holds since the section through $S$ is disjoint from every old pole on reduction. The $k$th power of $D$ evaluated at $z=0$ integrates $x^k$. Removal of the multiples of $p$ has exact mass
$$
   G(S)-{1\over p}\sum_{V\in A[\pi]}G(S+V)
                     =G(S)-\bar a^{-1}G([\pi]S).                       \tag{5}
$$
Indeed the average over the multiplicative $p$th roots is the indicator of $p\mathbf Z_p$; $\iota$ identifies them with the connected kernel. The old zeta distribution has multiplier $\pi/t(\pi)=\psi((\pi))$ with $t=\bar\epsilon$. Reindex the last term of (5) to obtain exactly (1), including the inverse power of the label. Although the auxiliary period was used to identify the measure, it is absent from (2) and (3).

For $x\in\mathbf Z_p$ let $Y=\Omega_p^{-(p-1)}x^{p-1}/a_p$. For a unit $x$ this satisfies $Y\equiv1\bmod p$, and the truncated expansion of $Y^{-u}$ in $1-Y$ shows $B_h(Y)\equiv1\bmod p^h$. For a nonunit $v_p(Y)\ge p-1$ and $B_h(Y)\equiv0\bmod p^h$. Integration now expresses (5) modulo $p^h$ as the stated sum of ordinary invariant derivatives divided by $a_p^k$, simultaneously at every point. This proves (3); $B_1(Y)=Y$ proves (2). It gives a genuine positive-weight counterpart of the unshifted quadratic detector. Deciding whether this fixed quadratic coefficient is nonzero at infinitely many study primes still requires an arithmetic bound on its specified sum.
