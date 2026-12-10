# R57.414. Simultaneous central nonvanishing at every strict depth, uniformly on the original ray

Retain R413, including the full density-$1/32$ prime set, and write $H=h(-q)$. There is a **single** finite exceptional set independent of weight, depth and class character, outside which
$$
 L\!\left(f_d\times\theta_{\mathrm N_F^k\rho^k\nu},\,k+1\right)\ne0
 \quad \text{for every } k\ge1,\ (k,H)=1,\quad
 \nu\in\widehat{\operatorname{Cl}(F)},\quad d=137,219.                  \tag{1}
$$
In particular, without changing $k=q^{n-1}$ or passing to selected depths, **every** actual lattice receiving the strict Kummer group in R413 (3) has a complex-nonzero central value. The proof also works for $k=q^{n-1}u$, $u>0,\ (u,qH)=1$, retaining exact depth $n$. We can let $u$ vary simultaneously and need no uniform estimate for the order of $q$ in any auxiliary multiplicative group.

The key is to use two fixed auxiliary places in opposite roles:
$$
       l=73\ \text{for }d=137,\qquad l=137\ \text{for }d=219 .
$$
Each $l$ splits in every $F$ of R413 (1) and does not divide the corresponding $N_d$. These places play no role in defining the lattice at $q$.

## Finitely many nonzero reductions control infinitely many derivatives

Fix one row and write $X=X_1(N_d)$ over $\overline{\mathbf F}_l$; it is a smooth geometrically connected modular curve at this good prime. On the ordinary locus let $\theta$ be the unit-root derivative with expansion $Q\,d/dQ$, where $Q$ denotes the Fourier variable. We use the standard algebraic realization of its reduction. For clarity, if $f$ is a modular form of weight $a$ in characteristic $l$, the reduction of this derivative on the ordinary locus is the restriction of a form $T(f)$ of weight $a+l+1$ divided by the Hasse invariant $\mathcal H$. Namely at the level of expansions use
$$
   T(f)=\mathcal H\,\theta f-\frac{a}{l-1} f\,\theta\mathcal H .
$$
This is the first Rankin–Cohen operation: lift $\mathcal H$ by $E_{l-1}$; the derivative-of-frame terms cancel. Intrinsically on the ordinary locus replace the derivatives by unit-root derivatives. There $\theta\mathcal H=0$ by its expansion 1 and the expansion principle. This gives the same identity with reduction of the integral unit-root operator: the ordinary Gauss–Manin construction uses the integral Frobenius complement and Kodaira–Spencer, and the Fourier formula is BDP (R413), §1.3, Lemma 1.7. Equivalently one can work throughout on trivialized ordinary curves, where $\mathcal H=1$. Iterating on holomorphic forms, all reductions $\theta^j f_d$ are represented by
$$
                      T^j(f_d)/\mathcal H^j
$$
on the ordinary locus. The same expansion principle applies to the quotients by clearing powers of $\mathcal H$.

For $j\ge1$ let $j_0\in\{1,\ldots,l-1\}$ be congruent to $j\bmod(l-1)$. Then
$$
       T^j(f_d)=\mathcal H^{(j-j_0)(l+1)/(l-1)}\, T^{j_0}(f_d)
                                   \quad\text{in characteristic }l .
$$
The weights agree, and the expansions agree since $m^j\equiv m^{j_0}\bmod l$ for every integer $m$, also when $l\mid m$. The expansion principle proves the identity. Thus all the zeros at ordinary points for every $j\ge0$ lie in the union of the zero sets of the $l$ fixed holomorphic forms $T^r(f_d)$, $0\le r\le l-1$. Each is nonzero because its coefficient at $Q$ is 1. This is a **finite** set of geometric points. One may pass to any fixed fine tame level in this argument, using the component at a specified primitive Weil pairing and then all its finitely many conjugates.

## Specialization of the marked CM coordinates

The CM points for $O_F$ have potential good reduction since CM $j$-invariants are integral. Choose a good model after finite extension at $l$. Endomorphisms inject on reduction (e.g. by their action on all prime-to-$l$ torsion), so the endomorphism algebra of the geometric special fiber contains $F$. It cannot be supersingular: after tensoring with $\mathbf Q_l$ such an algebra is division, whereas $F\otimes\mathbf Q_l$ contains a nontrivial idempotent. In the ordinary case the endomorphism algebra is an imaginary quadratic field, hence precisely $F$. Here we use the classical endomorphism classification for elliptic curves over finite fields, as in J. Silverman, *The Arithmetic of Elliptic Curves*, 2nd ed., 2009, Ch. V, §3, and the CM reduction theorem in *Advanced Topics in the Arithmetic of Elliptic Curves*, 1994, Ch. II. In particular the ordinary reduction of even the **unmarked curve** determines $q$ from its field. Only finitely many $q$ on the ray can meet the preceding exceptional locus at any of their CM points.

At each marked characteristic-zero CM point choose an algebraic differential generating the integral differential line on this model. BDP, [*Generalized Heegner cycles and p-adic Rankin L-series*](https://www.math.mcgill.ca/~darmon/pub/Articles/Research/51.BDP1/duke-publishedversion.pdf) (2013), §§1.2–1.4, Lemma 1.7 and Proposition 1.12, compare the iterated complex and ordinary operators at this point. To spell out the iteration, one may first take the iterated Gauss–Manin operator on the symmetric de Rham bundles. Projection at the end using the Hodge splitting, respectively the unit-root splitting, gives the iterations of the two scalar derivatives, since their complementary line is preserved in the derivative direction. At a CM point the two projections are algebraic and equal: the complementary line is the conjugate eigenspace in (1.4.1) of that paper. This comparison is in characteristic zero for each $j$, with no inversion of $j!$ required in reducing the **ordinary scalar** operator. Its value is integral and nonzero modulo $l$ by the preceding calculation. Hence the complex marked value of $\delta_2^j f_d$ is nonzero for every $j\ge0$. Changing differential to the convention of R413 preserves nonvanishing.

Now apply the toric formula and the orbit argument of R413 §§3–4 with $j=k-1$. This proves (1). Finally $q\nmid H$, and the proof of (3) in R413 used exactly $v_q(k)=n-1$ for its depth and nonsplitting. This proves all the transfer assertions. Notice that the two auxiliary reductions establish nonvanishing, not lower or upper bounds at the different prime $q$ for an algebraically normalized Rankin value or for the order of its Selmer group.