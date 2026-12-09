# R1546 — 普通单边分歧除点塔上的临界值整性

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-one-sided-ramification-and-integral-critical-values-in-the-ordinary-division-tower.md)。以下保留全部证明正文。

# One-sided ramification and integral critical values in the ordinary division tower

Let $K=\mathbf Q(\sqrt{-3})$, $E:y^2=x^3+225$, and let $\psi$ be its CM ideal character, normalized by $(\psi(\mathfrak l))=\mathfrak l$ at good primes. Fix $R=(-6,3)$. At a sufficiently large ordinary rational prime write $p\mathcal O_K=\mathfrak p\bar{\mathfrak p}$ and choose a generator $\pi$ of $\mathfrak p$. The valuation $v_{\mathfrak p}$ is normalized by $v_{\mathfrak p}(p)=1$.

For $n\ge1$ put
$$
 V_{\pi,n}=K(E[\pi^n]),\qquad
 Y_{\pi,n}=K(R_n),\qquad [\pi^n]R_n=R .
$$
Only the isomorphism class of $Y_{\pi,n}$ is used. A choice of compatible points gives the same fields as a tower. This is the ordinary one-sided tower of the same fixed point, rather than a change of the point with the study prime.

Choose periods $\Omega_\infty,\Omega_\infty^*$ for the good CM model as in the Eisenstein–Kronecker normalization, and set
$$
 \tau=\frac{2\pi i}{\Omega_\infty\Omega_\infty^*},\qquad
 Z_B=\tau^{[B:K]}L_B(\psi^2\circ N_{B/K},1).
                                                               \tag{1}
$$
The primitive $L$-function is used. The periods may be normalized on the original curve: changes made by a prime-to-$p$ CM isogeny or an isomorphism between good minimal CM models multiply the relevant algebraic factors by $\mathfrak p$-adic units.

We prove that the algebraic numbers in (1) satisfy
$$
 v_{\mathfrak p}(Z_{Y_{\pi,n}})\ge0,\qquad
 v_{\mathfrak p}(Z_{V_{\pi,n}})\ge-n .                            \tag{2}
$$
The assertion is a lower bound on valuations. It does not assert that either number is a unit, nor that their ratio bounds the strict adjoint group.

## The local lattice calculation behind the ramification restriction

We use the smoothed Eisenstein–Kronecker cocycle and its integral evaluation theorem in [Flórez, arXiv:2412.11332, Theorems 4.7 and 4.8, Lemma 4.9, and proof of Corollary 4.10](https://arxiv.org/pdf/2412.11332#page=30). The cocycle theorem, the pairing identity, and the avoidance lemma precede the assumption $p\nmid D_F$ made at the beginning of §4.6; the proof below rechecks the integral lattice and scalar factors in that section. The published corollary and the interpolation theorem in §5 do impose that assumption; they are not applied to our ramified fields as stated.

Here is the extension of the integral evaluation that is needed. Let $F/K$ have degree $d$, and assume it is unramified at $\bar{\mathfrak p}$, allowing arbitrary ramification at $\mathfrak p$. Take the infinity type
$$
 \lambda_{F,k,1}(x)=N_{F/K}(x)^k\overline{N_{F/K}(x)}^{-1},
 \qquad k\ge0 .
$$
Let the conductor and smoothing ideal be prime to $p$. For the polar avoidance step, enlarge the conductor by an ideal $\mathfrak g$ of $K$, prime to $p$ and the smoothing prime, with $N\mathfrak g>d!$. We choose it also sufficiently large to kill roots of unity congruent to one in $F$. For an integral ray-class representative $\mathfrak a$ prime to $p$, the normalized smoothed partial value of this type is $\mathfrak p$-integral.

We justify the last assertion including the ramified factors. The lattice $\mathfrak b$ in the cocycle can be chosen to be a unit ideal locally at both primes over $p$. Choose a $K$-basis $m_1,\ldots,m_d$ of $F$ that is a basis of this lattice at both these primes and has the prescribed smoothing-prime form. Such simultaneous choices follow by localization and approximation for a lattice over the Dedekind domain $\mathcal O_K$. Replacing the first vector by $m_1/\beta$, with $\beta$ a unit at both primes, is allowed.

Let $M=(\sigma_i(m_j))$ be the embedding matrix for the $d$ embeddings extending the marked embedding of $K$. Write
$$
 d_{\mathfrak p}=v_{\mathfrak p}(\operatorname{disc}_{F/K}),\qquad
 d_{\bar{\mathfrak p}}=v_{\bar{\mathfrak p}}
                         (\operatorname{disc}_{F/K}) .
$$
The relative discriminant determinant and the absolute discriminant identity give
$$
 v_{\mathfrak p}(\det M)=\tfrac12d_{\mathfrak p},\qquad
 v_{\mathfrak p}\!\left(\sqrt{|\operatorname{disc}F|}\right)
       =\tfrac12(d_{\mathfrak p}+d_{\bar{\mathfrak p}}).
                                                               \tag{3}
$$
These are identities for algebraic numbers in the chosen algebraic closure; a square root does not need to belong to $K$. The fixed discriminant of $K$ is a unit at $p$.

In the functional-equation form of the cocycle formula the scalar is
$$
 C_{\mathfrak c}
 =W_{\mathfrak c}\det M\,\Omega_\infty^d
                              (\Omega_\infty^*)^{-d},\qquad
 W_{\mathfrak c}
 =\frac{\zeta}
 {i^d\,N_{F/\mathbf Q}(\mathfrak c^{-1}\mathfrak b)
                         \sqrt{|\operatorname{disc}F|}},
                                                               \tag{4}
$$
where $\zeta$ is the root of unity from the two lattice translates. The norm in (4) is a $p$-adic unit. The ratio $\Omega_\infty^*/\Omega_\infty=-2i\,\operatorname{Vol}(\mathfrak a_0)$ for the fixed CM ideal $\mathfrak a_0$ is an algebraic unit at $p$ when $\mathfrak a_0$ is prime to $p$. Equations (3) and (4) give the exact valuation
$$
                 v_{\mathfrak p}(C_{\mathfrak c})
                    =-\tfrac12d_{\bar{\mathfrak p}}=0 .           \tag{5}
$$
Thus only the different on the conjugate side remains in this scalar. Allowing ramification on both sides would not justify (5).

The first lattice condition in (4.6) is also preserved: the chosen basis identifies $\mathfrak b$ with the standard lattice locally at both primes, and its trace-dual basis identifies the codifferent lattice $\mathfrak b^*$ with the standard dual coordinate lattice. Ramification changes that basis, but does not assert that $\mathfrak b^*$ equals $\mathfrak b^{-1}$ as an ideal. Smoothing is prime to $p$, so does not change these local coordinate lattices.

It remains to check the integral cocycle's polynomial and avoidance conditions. In the notation of the cited proof its polynomial values on the relevant lattice coset are
$$
 N_{F^*/K}(-r^*+\mathfrak b^*)^{\,l-1}
                     N_{F/K}(r+\mathfrak c^{-1}\mathfrak b)^k .
                                                               \tag{6}
$$
Here $\mathfrak b^*=\mathfrak b^{-1}D_F^{-1}$, interpreted in the conjugate $K$-space. For $l=1$ the first factor is absent. The remaining factor is integral because the conductor, representative and smoothing prime are prime to $p$. No assertion that the codifferent is integral has been made.

The polar avoidance proof is unchanged. For each of the finitely many nonzero linear trace forms furnished by the unit-cycle matrices, its forbidden residue classes modulo $\mathfrak g$ have proportion $1/N\mathfrak g$. There are at most $d!$ such forms. Their union is not the whole lattice. Chinese remaindering then chooses the adjustment $\beta$ to avoid all those forms and to be one at both primes over $p$ and at the smoothing prime. This preserves the local integral bases, hence (3). It also gives the full avoidance condition after adjoining $\mathfrak p^{-1}$; the old conductor is prime to $p$. This is precisely the use of Lemma 4.9, whose hypotheses contain no different restriction.

The integral cocycle evaluation now follows from Theorem 4.7. Its pairing with the unit cycle is integral, and (5) is a unit. The index $[U_{\mathfrak f}:V_{\mathfrak f}]$ in the formula can be made one: with the large auxiliary ideal just chosen, the ray unit group is torsion-free and its norm to $K$ is one. Indeed that norm is a unit of the imaginary quadratic field and is congruent to one modulo $\mathfrak g$, and a nontrivial root of unity of $F$ cannot be congruent to one at this sufficiently large auxiliary prime. This proves the asserted integral smoothed partial value, and summing partial values with finite character weights preserves integrality.

## Application to the two actual ordinary fields

For all sufficiently large $p$ the image of the $\pi$-adic CM character on $K(E[\pi^n])/K$ is $(\mathcal O_K/\pi^n)^\times$. Local inertia at $\mathfrak p$ already supplies this image. The fixed nontorsion point is not in $\pi E(K)$ outside a finite set of primes, by finite generation over $\mathcal O_K$. Inflation-restriction, with the central scalar $-1$, and Nakayama therefore give the full affine group
$$
 \operatorname{Gal}(K(E[\pi^n],R_n)/K)
       =(\mathcal O_K/\pi^n)\rtimes
                         (\mathcal O_K/\pi^n)^\times .
                                                               \tag{7}
$$
In particular $[Y_{\pi,n}:K]=p^n$ and
$[V_{\pi,n}:K]=p^{n-1}(p-1)$.

At $\bar{\mathfrak p}$ the isogeny $[\pi]$ extends to an étale isogeny of the good abelian scheme, since its differential is a unit there. Pulling it back along the integral point $R$ gives a finite étale scheme over the local integer ring. Thus both fields in (7), and their normal closures over $K$, are unramified at $\bar{\mathfrak p}$. The preceding one-sided result applies.

Take
$$
 \chi_B=(\psi/\bar\psi)\circ N_{B/K}.
$$
Its infinity type is $(k,l)=(1,1)$ and
$L_B(\chi_B,0)=L_B(\psi^2\circ N_{B/K},1)$, since
$\psi\bar\psi=N_{K/\mathbf Q}$. The period normalization of this value is exactly (1), up to the permitted local units. Its conductor is prime to $p$, since the original CM character has good reduction at both study primes and its local finite character is unramified.

We may remove the large auxiliary conductor without a loss at $\mathfrak p$. Choose its underlying prime $\mathfrak g$ to split completely in the normal closure of $B$, and choose the opposite residual CM character at its Frobenius to be some $a\ne1$ in $\mathbf F_p^\times$. These requirements are compatible. The normal closure is unramified at $\bar{\mathfrak p}$, whereas $K(E[\bar\pi])/K$ is totally ramified there and every nontrivial subextension is ramified there. Their intersection is therefore $K$. Chebotarev supplies arbitrarily large such primes, also avoiding every prescribed finite set.

Complete splitting in the normal closure forces the original residual $\pi$-character to be one, because that closure contains $V_{\pi,n}$. At every prime of $B$ above $\mathfrak g$ the residual value of $\chi_B$ is consequently $a^{-1}\ne1$. All Euler factors introduced by this extra conductor are units. The size and torsion restrictions on $\mathfrak g$ can be met at the same time.

For the smoothing factor choose an ideal $\mathfrak c$ of $B$ with prime norm to $K$. After summing the partial values the factor to remove is
$$
 1-\chi_B(\mathfrak c)N_{B/\mathbf Q}(\mathfrak c)
           =1-\psi(N_{B/K}\mathfrak c)^2 .                         \tag{8}
$$
For $B=Y_{\pi,n}$ choose a Frobenius whose affine linear part has reduction different from $1$ and $-1$. Such an affine transformation has a fixed point, hence the prime of $K$ has a degree-one prime $\mathfrak c$ in $Y_{\pi,n}$. The factor (8) is then a unit. This gives the first bound of (2).

For $B=V_{\pi,n}$ choose Frobenius with
$$
 \psi(\mathfrak l)\equiv1+\pi^n\pmod{\pi^{n+1}} .
$$
Its action on $V_{\pi,n}$ is trivial, so it again supplies a degree-one prime $\mathfrak c$. Local surjectivity and Chebotarev give such primes outside the enlarged conductor. Since $p>2$, (8) has valuation exactly $n$. Dividing the integral smoothed value by this one factor proves the second bound in (2).

## What the new bound supplies

Both fields are actual members of the fixed-point division problem, and both are ramified at the marked ordinary prime. Formula (5), the disappearance of the first factor in (6), and the explicit choices in (8) pay the ramification and smoothing costs instead of assuming the published unramified corollary applies.

There is no upper bound on either valuation in (2). In particular one cannot divide two integral critical values and conclude that their ratio is integral. Further work must compare the normalized numerator with the specified strict adjoint classes, and control the relevant denominator, before this input can produce infinitely many usual finite primary groups.
