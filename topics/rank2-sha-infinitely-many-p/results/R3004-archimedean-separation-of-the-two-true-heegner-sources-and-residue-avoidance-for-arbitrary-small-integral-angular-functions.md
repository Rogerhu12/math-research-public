# R3004 — Archimedean separation of the two true Heegner sources and residue avoidance for arbitrary small integral angular functions

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-archimedean-separation-of-the-two-true-heegner-sources-and-residue-avoidance-for-arbitrary-small-integral-angular-functions.md)。以下保留全部证明正文。

# Archimedean separation of the two true Heegner sources and residue avoidance for arbitrary small integral angular functions

Keep the retained conductors $q$, the order $p=P^+(q-1)$, $n=p-1$, $H=K(\mu_p)^+$, and the real Heegner point quotient $Z\in H$ of [the common-empty residue theorem](../notes/2026-12-13-simultaneous-avoidance-of-two-prescribed-residues-by-the-actual-heegner-point-quotient-on-common-empty-conductor-components.md). As there, $Z_j^2=k x_{A,j}/x_{C,j}$ for fixed $k>0$, where $x_{W,j}$ denotes the positive central value of $W=E_{225},E_{25}$ at the $j$th nontrivial angular character, divided by its fixed positive CM period. Let $\mu_W(j)=x_{W,j}/\sum_i x_{W,i}$.

**Theorem.** For $0<t<1$,
$$
              \sum_j\mu_A(j)^t\mu_C(j)^{1-t}
                         \ll_{\beta,t}(\log q)^{-t(1-t)}.                 \tag{1}
$$
For every fixed $0<\epsilon<1/2$, the actual point quotient thus satisfies
$$
 \begin{aligned}
 \mu_A\big\{j:|Z_j|\le(\log q)^{1/2-\epsilon}\big\}
      &\ll_{\beta,\epsilon}(\log q)^{-\epsilon^2},\\
 \mu_C\big\{j:|Z_j|\ge(\log q)^{-1/2+\epsilon}\big\}
      &\ll_{\beta,\epsilon}(\log q)^{-\epsilon^2}.                       \tag{2}
 \end{aligned}
$$
The variation distance of the two positive spectral measures is at least $1-O_\beta((\log q)^{-1/4})$. In particular $Z$ and $1/Z$ both have house greater than $(\log q)^{1/2-\epsilon}$ for all sufficiently large retained conductors. Here house means the largest absolute value over all embeddings of the real coefficient field.

For any fixed $0<\kappa<1/2$ allow **arbitrary** $u,v\in\mathcal O_H$ of house at most $(\log q)^{1/2-\kappa}$. They may depend on $p,q$, and each may take different values in all $n$ angular embeddings. Uniformly in these choices, at least $\gg_{\beta,\kappa} n\log\log q/\log q$ indices have
$$
      h_{A,j}=h_{C,j}=0,\qquad
      Z_j\not\equiv u_j,\ v_j\pmod q.                                  \tag{3}
$$
The $h_{W,j}$ are the individual lengths of the actual augmentation-variety primaries. Thus even two varying integral functions of the angular label cannot jointly give the residues of the true point quotient on these equal point lattices. In particular (3) applies to real integral Laurent combinations of any roots of unity of order $p$ with the indicated coefficient-norm bound, without constraints on the angular origins or exponents.

More generally, for any $\kappa>0$ and $u\in\mathcal O_H$ of house at most $(\log q)^{1-\kappa}$, either $u=Z$ in $H$ or at least $\gg_{\beta,\kappa} n\log\log q/\log q$ common empty components have $u_j\not\equiv Z_j\bmod q$. Hence a small, everywhere integral interpolation matching all common empty components in this larger range would have to equal the global point quotient.

## A fractional moment for two distinct curves at the same angle

Write $\mathbf E$ for the unweighted average over the $n$ angles. The power-saving Fourier mean for each of the two curves and the unweighted Haar comparison hold at the same retained $q$ with the same short-monomial condition; the simultaneous old-conductor and sign checks are in [the two-source conductor calculation](../notes/2026-12-13-opposite-conductor-poles-for-two-cm-curves-four-simultaneously-empty-character-components-and-the-exact-relative-index-of-two-heegner-point-lattices.md). At each good split old-independent prime $l$ fix a generator of a degree-one ideal $\mathfrak l$, let $z_l=\chi(\mathfrak l)$, and put $a_{W,l}=\psi_W(\mathfrak l)/l$. The unweighted limiting coordinates are independent Haar circles and the $W$-weighted Fourier coordinates have the independent Poisson densities with parameter $a_{W,l}$, with simultaneous inversion if the opposite angular convention is used.

The proof by positive short polynomial truncations of [the joint fractional moment estimate](../notes/2026-12-12-joint-fractional-moments-of-opposite-tame-central-values-and-logarithmic-decay-of-the-true-toric-mean.md) works with the two weighted measures for $A,C$ at the *same* angle. We give the change in its hypotheses and exponent. Use the two block sums $U_W=-2\operatorname{Re}\sum_l a_{W,l}z_l$ on each logarithmic block of split primes up to $Y=q^\alpha$ with a sufficiently small fixed $\alpha$. In each model measure the individual summands are independent, with bounded block mean and bounded sum of squared ranges. The two $a$'s both have absolute value $l^{-1/2}$. Thus the uniform exponential block bounds, positive Taylor majorants, coefficient-norm costs and the Hölder step of the cited proof apply verbatim with $U_A,U_C$ in the two weighted slots. In the circle integrals the combined parameter is $c_l=t a_{A,l}+(1-t)a_{C,l}$. The weighted combination of the logarithms is
$$
                    -|a_{A,l}|^2+|c_l|^2+O(l^{-3/2}),
$$
since $|a_{C,l}|=|a_{A,l}|$. In this comparison the cross term in $\sum|c_l|^2$ is bounded for a different reason from angular inversion on a single curve. The quotient $\psi_A/\psi_C$ is a fixed nontrivial cubic character and
$$
 \sum_{l\le Y\ {\rm split}}\operatorname{Re}
                    (a_{A,l}\overline{a_{C,l}})
  =\sum_{l\le Y\ {\rm split}}
           \frac{\operatorname{Re}((\psi_A/\psi_C)(\mathfrak l))}{l}
       =O(1).
$$
Indeed the split conjugate ideals have conjugate finite-character values; the prime ideal theorem for the fixed nontrivial Hecke character and partial summation bound their combined sum, and degree-two prime ideals have summable weights. The two diagonal sums are each $\tfrac12\log\log Y+O(1)$. With the bounded truncation errors, this gives
$$
               \mathbf E x_A^t x_C^{1-t}\ll_{\beta,t}
                            (\log q)^{-t(1-t)}.
$$
Each unweighted mean of $x_W$ tends to a positive fixed constant, so division by the corresponding mean proves (1).

For the first inequality of (2) use
$$
    \sum_j\mu_A(j)|Z_j|^{-2s}
      =\frac{k^{-s}\mathbf E x_A^{1-s}x_C^s}{\mathbf E x_A}
      \ll_{\beta,s}(\log q)^{-s(1-s)}.
$$
Multiply by $(\log q)^{s(1-2\epsilon)}$ and take $s=\epsilon$. Interchanging the two curves and using the reciprocal ratio proves the second inequality. Finally $\sum\min(\mu_A,\mu_C)\le\sum\sqrt{\mu_A\mu_C}$ gives the variation bound. These estimates concern the fixed point normalizations and use absolute values at the real embeddings; no sign choice for a square root is needed.

## Nonzero integer norms with varying coefficients in the real field

The residue proof of the cited common-empty theorem extends to $P(T)=P_2T^2+P_1T+P_0$ with $P_i\in\mathcal O_H$ provided $P(Z)\ne0$. Here is the uniformity needed. Put $H_P=\max(1,\max_i\operatorname{house}(P_i))$. For each $W=A,C$,
$$
                   Nq\,x_{W,-j}x_{C,j}P_j(Z_j)
$$
as $j$ varies comprises all the real embeddings of a single nonzero algebraic integer, with a fixed integer $N$. This follows from the same integral spherical and cubic toric products; the square of the linear term without its coefficient is the product of two such terms times $k$. Multiplication by $P_i$ costs no finite denominator. Archimedeanly $|x_{C,j}P_j(Z_j)|\ll H_P(x_{A,j}+x_{C,j})$ uniformly in every embedding. At $q$, the coefficients are integral and the corrected orders
$$
            m_j=v_q(x_{C,j}P_j(Z_j))+d_j/p
$$
are at least $\min(h_{A,j},h_{C,j})$; $d_j/p$ denotes the common tame Lie jump for the two curves as in the individual pole formula. The two integer norms consequently give, for every fixed $\eta>0$,
$$
  \sum m_j+\max\left(\sum h_{A,j},\sum h_{C,j}\right)
       \le n\left(1-
       \frac{(1-\eta)\log\log q-\log H_P-O_{\beta,\eta}(1)}
                  {\log q}\right).
$$
This uses the geometric mean bound for each $x_W$ and the separate fractional moment bound for $x_A+x_C$, as proved in the common-empty theorem. At a common empty slot vanishing of $P_j(Z_j)$ costs at least one further unit of length. All the positive $h_{W,j}$ cost at least two. The counting argument there therefore gives at least
$$
       n\,\frac{(1-\eta)\log\log q-\log H_P-O_{\beta,\eta}(1)}{\log q}
$$
common empty slots where $P_j(Z_j)$ survives.

Apply this with $P=(T-u)(T-v)$. It is nonzero at $Z$ by (2): if $Z$ equalled either candidate, its house would be at most $(\log q)^{1/2-\kappa}$, contradicted by (2) with a smaller $\epsilon$. Also $H_P\le 2(1+(\log q)^{1-2\kappa})$. Choosing $\eta<2\kappa$ proves (3). For the last assertion use $P=T-u$ whenever $u\ne Z$ and take $\eta<\kappa$. For integral real Laurent combinations the triangle inequality bounds the house by the sum of the coefficient absolute values, so the same result applies even if the selected angular group elements vary. The argument compares the two moving-prime spectra and distinguishes low-house integral models of the relative point index; the original order-prime derivative of that index is still undetermined.
