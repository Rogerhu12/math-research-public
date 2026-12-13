# R3311 — The complete affine Galois group of the usual division points of the original Stickelberger numerator and one fixed split prime selecting its smallest field

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-complete-affine-galois-group-of-the-usual-division-points-of-the-original-stickelberger-numerator-and-one-fixed-split-prime-selecting-its-smallest-field.md)。以下保留全部证明正文。

# The complete affine Galois group of the usual division points of the original Stickelberger numerator and one fixed split prime selecting its smallest field

Let $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and $p=\pi\bar\pi$ be a sufficiently large strong-ray prime. At $N=p^b$ take the actual integral point on $A$ from the [ordinary Stickelberger numerator](../notes/2026-12-13-one-ordinary-integral-stickelberger-numerator-on-the-fixed-elliptic-curve-and-its-exact-division-depth.md),
$$
   Y=\sum_{a\in(\mathbf Z/N)^\times}[a]\sigma_{a^{-1}}X_b\in A(L_b),
   \qquad L_b=K(\kappa_b),\qquad \kappa_b=\psi_A/\bar\psi_A\bmod N .
$$
Use least positive representatives for the coefficients $[a]$ and retain the fixed old trace defining $X_b$. Write $t=\min(b,\nu_p)$, where $\nu_p$ is the content of the original strict Heegner class, infinite for infinite usual primary. We determine the splitting field over $L_b$ of the **ordinary** finite étale fiber
$$
                          \mathcal D=[p^b]^{-1}Y .
$$
It acts on all $p^{2b}$ division points. After choosing a suitable origin, its Galois group acts on $A[N]=(\mathbf Z/N)^2$ through
$$
                (p^t\mathbf Z/N,0)\rtimes(\mathbf Z/N)^\times,           \tag{1}
$$
with the units acting by the same scalar on both CM coordinates. The first coordinate is the connected $\pi$ line. Its commutator has exact order $p^{b-t}$. In particular finiteness of the entire usual primary is equivalent to a nonabelian splitting field at some depth. Its commutator orders in the finite case are unbounded with $b$.

A single good split prime $\mathfrak q=(\lambda)$ of $K$, fixed **before** the study prime and splitting all the old data, selects an origin for (1) at every $b$ for all but finitely many $p$. Any extension of the place to the algebraic closure selects one actual division point $Q_{\mathfrak q}\in\mathcal D$, with
$$
                         [L_b(Q_{\mathfrak q}):L_b]=p^{b-t}.             \tag{2}
$$
Its reduction is calculated by ordinary point arithmetic and fixed CM endomorphisms acting on explicit integral combinations of the original graph points. In particular the finite-field calculation makes sense even when $p$ does not divide $\#A(\mathbf F_q)$. The integer in (2) is a global conjugacy count of its lifted root; the order of the one unmarked finite-field reduction does not give this integer on its own.

## The carry and the distinguished root

For $\sigma\in G_K$ let $k_\sigma$ be the least positive lift of $\kappa_b(\sigma)$. The integral carry point
$$
       C_\sigma=\sum_{a\in(\mathbf Z/N)^\times}
          \left[\frac{\langle k_\sigma a\rangle_N-k_\sigma a}{N}\right]
                            \sigma_{a^{-1}}X_b\in A(L_b)                 \tag{3}
$$
satisfies $[N]C_\sigma=\sigma Y-[k_\sigma]Y$. Here $\langle d\rangle_N$ is the least positive representative. The identity follows by relabeling the numerator, and the coefficients in (3) are ordinary integers. For $\sigma\in G_{L_b}$, $k_\sigma=1$ and $C_\sigma=0$.

Choose any fixed $\mathfrak q$ as above away from the bad places of $A$ and with $\psi_A(\mathfrak q)=\lambda$. At the residue elliptic curve with the chosen CM embedding, arithmetic Frobenius is $[\lambda]$. Exclude $p=q$ and prime factors of the nonzero fixed integer
$$
                         N_{K/\mathbf Q}((\bar\lambda-1)
                                             (\bar\lambda^2-\lambda)).
$$
Then $\lambda-k$ is prime to $N$, where $k=k_{\operatorname{Frob}_{\mathfrak q}}$: in the connected embedding put $x=\lambda,y=\bar\lambda$, so $k=x/y\bmod p$, and $x-k$ and $y-k$ are both nonzero. The excluded factors are nonzero since $|\lambda|=\sqrt q>1$. With $u,v\in\mathcal O_K$ such that $uN+v(\lambda-k)=1$, define
$$
             \widetilde Q=[u]\operatorname{red}Y+
                                 [v]\operatorname{red} C_{\operatorname{Frob}_{\mathfrak q}}.
                                                                            \tag{4}
$$
The good reduction is taken at the chosen prolongation of $\mathfrak q$. On the reduced points $(\lambda-k)\operatorname{red}Y=[N]\operatorname{red}C_{\operatorname{Frob}_{\mathfrak q}}$, so (4) satisfies both $[N]\widetilde Q=\operatorname{red}Y$ and $[\lambda-k]\widetilde Q=\operatorname{red}C_{\operatorname{Frob}_{\mathfrak q}}$. It is their unique simultaneous solution. It already lies in the same finite residue field as the marked points in (3).

The fiber of $[N]$ is étale at $q$. Reduction identifies its geometric points bijectively with the geometric points of the residual fiber, so (4) selects one actual $Q_{\mathfrak q}$ of the original fiber under the chosen place. Its defining condition is
$$
               \sigma Q_{\mathfrak q}=[k_\sigma]Q_{\mathfrak q}+C_\sigma,
                       \qquad \sigma=\operatorname{Frob}_{\mathfrak q}. \tag{5}
$$
Both sides have the same $N$-multiple and the same reduction, giving equality. Inertia fixes the fiber since it fixes $L_b$ locally and the fiber has good étale reduction.

## The translation subgroup and the affine origin

Let $H=G_{K^{\rm ab}}$, so that $H$ fixes $A[N]$ and $Y$. Its action on $\mathcal D$ is a translation subgroup $I\subset A[N]$. The ordinary numerator theorem gives the order of the Kummer class of $Y$ over $K^{\rm ab}$ as $p^{b-t}$ and proves that its opposite CM component is zero in the level-$b$ point quotient. Thus its Kummer homomorphism on $H$ has image in the single cyclic connected line. Its exponent is its cardinality, giving $I=(p^t\mathbf Z/N,0)$. In particular every point field over $L_b$ has degree at least $|I|$.

To identify the origin over the smaller field choose any $Q\in\mathcal D$. On $G_K$ put
$$
      c_Q(\sigma)=k_\sigma^{-1}
           \bigl(\sigma Q-[k_\sigma]Q-C_\sigma\bigr)\ \in A[N],
$$
where $k_\sigma^{-1}$ acts only on the torsion difference. This is a cocycle for the action twisted by $\kappa_b^{-1}$. Indeed
$$
 C_{\sigma\tau}=\sigma C_\tau+[k_\tau]C_\sigma+
                         [(k_\sigma k_\tau-k_{\sigma\tau})/N]Y ,
$$
by relabeling (3), or by multiplying through by $N$ and using $A(L_b)[N]=0$. The carry correction cancels exactly when applying the cocycle identity to $Q$. Changing $Q$ by a torsion point changes the cocycle by its twisted coboundary.

Modulo $I$, $c_Q$ descends to $G_K^{\rm ab}$. At the chosen Frobenius, its action on the twisted $A[N]/I$ minus one is invertible, by the two nonvanishing residue conditions above. For $Q=Q_{\mathfrak q}$ the cocycle is zero at this Frobenius by (5). Comparing the cocycle evaluated at the products in the two orders in the abelian quotient shows $c_{Q_{\mathfrak q}}(\tau)=0\bmod I$ for every $\tau$. Hence the ordinary $G_{L_b}$-orbit of $Q_{\mathfrak q}$, where $k_\tau=1$ and $C_\tau=0$, is exactly $Q_{\mathfrak q}+I$. This proves (2). Varying only the prolongation of the same $\mathfrak q$ by $H$ gives every one of these $|I|$ roots, since $H$ fixes the original marked graph points and translates the torsor by all of $I$.

The CM torsion action over $L_b$ is the full scalar group $(\mathbf Z/N)^\times$: the ratio is one by definition, and the old ray Chinese remainder theorem realizes all diagonal pairs $(a,a)$ on $A[N]$. Thus the affine image on the displayed origin is contained in (1), contains its entire translation subgroup, and projects onto its entire scalar group. This proves equality. Commutators with the scalar $-1$ generate the full translation subgroup since $p$ is odd. The proof also gives a single minimal orbit independent of which admissible fixed auxiliary prime selects its representative.

## All ordinary point fields

The quotient of $A[N]$ by the translations in (1) is $\mathbf Z/p^t\oplus\mathbf Z/p^b$. On an element of exact additive order $p^j$, the scalar group has orbit of length $\varphi(p^j)$. The original fiber therefore has one orbit of degree $p^{b-t}$ and, for each $1\le j\le b$, exactly
$$
       \begin{cases}
          p^{j-1}(p+1) & j\le t,\\
          p^t & j>t
        \end{cases}
       \quad\text{orbits of degree }p^{b-t}\varphi(p^j).                \tag{6}
$$
Indeed the number of elements killed by $p^j$ in the quotient is $p^{j+\min(j,t)}$. Subtract the count at $j-1$ and divide by $\varphi(p^j)$. These are the factor degrees of the finite étale coordinate algebra of the genuine fiber over $L_b$, without identifying opposite points in a choice of $x$-coordinates. If $t=b$, the unique orbit of size one gives a global root in $A(L_b)$, which every admissible $\mathfrak q$ selects. If $t<b$, no root over $L_b$ exists and (2) attains the least possible extension degree. The formulas do not decide whether this second case occurs for infinitely many study primes.
