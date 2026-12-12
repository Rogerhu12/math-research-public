# Distinct quadratic Chabauty targets from the toric dyadic Eisenstein spectrum

Let $p>73$, $p\equiv1\pmod8$, $X=X_{\rm ns}^+(p)$ and $J=\operatorname{Jac}(X)$. Use the Heegner quotient $A$, trace pairing, actual vertical coefficients $k_i$ and bad vectors $\beta_i$ of [R45](R45-heegner-quotient-integral-directions.md), [R54](R54-hecke-spectral-defect-and-finite-target.md) and [R57](R57-new-hecke-spectrum-does-not-kill-bad-height.md). Write
$$
           C=\operatorname{Cl}(\mathbf Q(\sqrt{-p}))=C_2\times C_o,
                \quad n=|C_2|,\quad |C_o|\text{ odd}.
$$
Then $C_2$ is cyclic and $4\mid n$. As in [the rational supersingular class group theorem](R2119-dihedral-residual-support-on-the-rational-supersingular-locus.md), choose an origin for the $C$-torsor of supersingular models over $\mathbf F_p$ with their Frobenius. A rational supersingular invariant $i$ corresponds to a pair $a,c/a$, where $c\in C$ is fixed and nonsquare and the interchange is quadratic twisting. For $b\in C$ use $b_2$ for its dyadic component. Put
$$
                 \sigma(i)=\{a_2^2/c_2,c_2/a_2^2\}.
$$
These are the $n/4$ inverse pairs of nonsquares in $C_2$. Every pair occurs, and a change of origin leaves $\sigma$ unchanged.

**Theorem (proved).** For sufficiently large $p$, the actual vectors $\beta_i$ of R54 on rational supersingular components satisfy
$$
                  \beta_i=\beta_j\quad\Longrightarrow\quad
                             \sigma(i)=\sigma(j).
$$
Choosing one vertex per class gives $n/4$ affinely independent actual targets and hence vertical rank at least $n/4-1$. If $p\equiv9\pmod {16}$ and $n\ge8$, there is the stronger implication
$$
                 \beta_i=\beta_j\quad\Longrightarrow\quad
                  \{a_2,c_2/a_2\}=\{a'_2,c_2/a'_2\},
$$
where $a'$ represents $j$. This gives $n/2$ affinely independent targets in that case, one for each choice of representatives as in §6. The conclusions hold as well for $-\log_\ell(p)\beta_i$ for every auxiliary prime $\ell\ne p$. Thus the actual auxiliary defect vector of a rational point determines the indicated class of its bad reduction. The theorem does not assert existence of global points on all these components.

## 1. Cycles on the semistable graph

Use the tame base change of degree $E=(p^2-1)/2$ over the completed strictly unramified base as in R57. Write $w_i=|\operatorname{Aut}(E_i)|/2$, equal to $1$ except for $w_0=3$ if zero is supersingular. In lengths normalized by $v_p(p)=1$ put
$$
                    L=4/(p^2-1),\qquad L_i=w_iL .
$$
Up to trees and subdivision the graph has two central vertices $I_1,I_2$. For every geometric supersingular invariant $i$ there is a path $\gamma_i$ from $I_1$ to $I_2$ with midpoint $D_i$ and half-length $L_i$. This is the graph of Edixhoven and Parent (2021), Theorem 3.5, used in R57 §§2–5.

Here are details directly on the normal-crossings model, including $p\equiv1\pmod{12}$. By [the multiplicity calculation](R2119-the-full-supersingular-relation-for-tame-isogeny-targets.md), §2, the central component has multiplicity $d=(p-1)/2$. At $i$ the trivalent component has multiplicity $m_i=(p+1)/w_i$ with two terminal neighbours of multiplicities $m_i/2,1$. The optional ordinary chain at zero has multiplicities $(p-1)/3,(p-1)/6$. Over a rational component of multiplicity $m$ the tame Kummer cover splits into $\gcd(m,m_1,\ldots,m_k)$ components, where the $m_j$ are the neighbouring multiplicities. Indeed the orders of the Kummer function modulo $m$ are the neighbouring multiplicities at the crossings and zero elsewhere, and a divisor divisible by an integer on the projective line gives a power up to a constant. A crossing of multiplicities $m,b$ gives $\gcd(m,b)$ nodes of thickness $E\gcd(m,b)/(mb)$ by tamely normalizing $u^m v^b=\pi^E$. Thus there are two central components and one lift $D_i$ of each original trivalent component. The two nodes above its central crossing are interchanged by inertia and attach one to each centre. Their thickness is $2w_i$. The outer leaves and the ordinary chain give trees by the same counts. A section meeting a multiplicity-one leaf therefore has the same graph Jacobian class as the midpoint after choosing an origin. A height potential with zero edge density and no masses on these trees is constant along them.

Let $B=\mathbf Z[S]$ on the geometric supersingular set $S$, $B^0=\ker\deg$. In path coordinates
$$
     H=H_1(\Gamma,\mathbf Z)=B^0,
       \qquad (u,v)_w=\sum_i w_i u_i v_i .
$$
The length pairing is $2L$ times $(\ ,\ )_w$, or $4$ times $(\ ,\ )_w$ in the integral scale over the extension. Put
$$
         q_i=\frac{1/w_i}{\sum_{j\in S}1/w_j},\qquad
         x_i=[i]-q\in H\otimes\mathbf Q .
$$
The orthogonal projection of either oriented half-edge on the path $\gamma_i$ to cycles is $x_i/2$, by pairing against an arbitrary cycle. Thus the graph Jacobian class of the divisor $D_i-D_j$ is $([i]-[j])/2$ modulo $H$.

## 2. The actual action on cycles modulo two

For every good Hecke operator $T_l$, its action on $H/2H$ in these path coordinates equals the Brandt action by kernels on $B^0/2B^0$. No characteristic-zero identification of the full matrix in these coordinates is required.

Indeed on a regular split semistable model the geometric component group is the cokernel of the integral monodromy pairing $\mu:H\to H^\vee$. A difference of vertices gives the functional obtained by pairing a connecting chain with cycles, modulo $\mu(H)$. Equivalently it is the orthogonal projection of this chain taken modulo integral cycles. This is the Raynaud description and graph Jacobian formula. The path formula follows also from the incidence complex of the graph subdivided into unit edges. Two chains giving the same divisor differ by a cycle, and a principal graph divisor is the boundary of a gradient, orthogonal to all cycles. The description by the monodromy pairing is functorial under endomorphisms, with the dual action involving the Rosati adjoint. For self-adjoint $T_l$ the induced action on $\mu(u)/2$ modulo $\mu(H)$ is therefore given by $u\mapsto T_l u$. See the monodromy exact sequence of A. Grothendieck, *Modèles de Néron et monodromie*, SGA 7 I (1972), Exp. IX, Theorem 11.5, and the semistable Jacobian description in Bosch–Lütkebohmert–Raynaud, *Néron Models* (1990), §9.6.

All pairing entries are even, so
$$
                 H/2H\longrightarrow\Phi_E[2],\qquad
                    u\longmapsto \tfrac12\mu(u)\bmod\mu(H)
$$
is an isomorphism. It is unchanged in the normalized path model after a further finite extension, since subdivision multiplies the pairing and all path integrals by the same ramification factor. By §1 it sends $[i]-[j]$ to the class of the difference of sections specializing to the original multiplicity-one leaves at $i,j$.

Choose these sections by Hensel over the completed strictly unramified base, taking generic invariants away from $0,1728$. The prime-to-$p$ kernel argument in [the independent trace theorem](R2119-independent-rational-hecke-traces-at-every-large-level.md) works for these local sections. The extension of ramification index $12$ suffices to define all kernels on good representatives and the transported marks, before imposing the common semistable extension. Each quotient has the expected good reduction and its horizontal section on the original model cannot meet a crossing or a higher multiplicity because every other multiplicity is greater than $12$. Thus every target specializes to the multiplicity-one leaf for the quotient invariant. Its image on the tame normalization is on the tree attached at that midpoint. Applying $T_l$ to the section difference and specializing gives exactly the Brandt sum of midpoint differences. This proves the claim by the preceding isomorphism, including $l=2$ and the exceptional invariant zero.

## 3. Recovering diagonal differences from the graph

Let $U$ be a self-adjoint Hecke operator on the potentially toric part, extended by zero on the potentially good part. This toric part consists of the quadratic twists of prime-level Steinberg factors in the Fricke-plus space. Denote its graph action also by $U$. Suppose its support belongs to the Heegner quotient $A$. We may compensate its trace by a scalar multiple of any one rational projector supported on regular principal factors of $A$. Such a nonzero projector exists for large $p$, for example by [the individual inertia-order nonvanishing theorem](R2119-many-disjoint-simple-central-zeros-at-each-individual-inertia-label.md), using the order four when $p\equiv1\bmod8$. Denote the resulting trace-zero operator by $G$.

The principal term acts trivially on graph homology and has zero partial trace at every $D_i$. Indeed it has zero monodromy, and its inertia orders exceed two and divide $p-1$, whereas the $(p+1)$st power of inertia acts trivially on each $D_i$ by its Kummer description, as in [the principal height theorem](R2119-the-regular-principal-spectrum-has-constant-bad-height.md). The toric term is zero on the entire middle graded by R57 §1. Thus the only contributions in R57 (4.6) are the graph terms. For a half-edge $e_i$ oriented along $\gamma_i$,
$$
             \langle e_i,U\pi(e_i)\rangle
                    =\tfrac12 L_i (Ux_i)_i
                    =\tfrac L2 (x_i,Ux_i)_w .
$$
The calculation of R57 (4.5)–(4.6) applies to the graph in §1 for both residue classes modulo twelve. The two half-edge densities on a path agree, the vertex mass at its midpoint is zero and the attached trees carry no density or mass. Integrating along this path gives the same formula with the average of the two central values subtracted. Hence
$$
     -\frac{p+1}{p-1}\big(k_i(G)-k_j(G)\big)
                     =(x_i,Ux_i)_w-(x_j,Ux_j)_w .                    \tag{1}
$$
Here $d^2L=(p-1)/(p+1)$, and the definitions of $k$ already include the doubling in R43. This equality of rational linear functionals extends to rational Hecke operators tensored with $\mathbf Q_2$. In particular we can use local Hecke idempotents as tests on actual rational target differences.

Suppose $U$ preserves $H\otimes\mathbf Z_2$. Even when $x_i,x_j$ are not integral the right side of (1) is integral at two, and with $y=[i]-[j]$ satisfies
$$
      (x_i,Ux_i)_w-(x_j,Ux_j)_w
           =(y,Uy)_w+2w_j(Uy)_j
           \equiv (y,Uy)_w\pmod2.                                    \tag{2}
$$
This uses self-adjointness and $(q,Uy)_w=0$, avoiding division by the mass modulo two.

## 4. The Eisenstein tests

Use the idempotent $e$ of the completed full good Hecke algebra at the dyadic Eisenstein maximal ideal $(2,T_l-l-1:l\ne p)$. For every odd prime $l\ne p$ use $U$ equal to $eT_l$ on the toric part and zero elsewhere. The graph action is integral over $\mathbf Z_2$ since it is the action of $eT_l$ there. The support of $U$ is in $A\otimes\mathbf Q_2$ by [the full dyadic support theorem](R2119-no-missing-dyadic-eisenstein-lift-for-any-rational-source.md), so the compensation and (1) apply. Compute the integral graph action modulo two by §2.

For rational $i,j$ the diagonal contributions to $(y,Uy)_w$ can be computed in the Frobenius quotient $(B/2)^{\rm Frob}/(1+{\rm Frob})(B/2)$, where $w_i=w_j=1\bmod2$. Here is the extension from degree zero. Realize $e$ as a polynomial in finitely many $T_l$ on the mod-two module $H/2H$ by the Chinese remainder theorem. On the full rational Frobenius quotient the full Brandt Hecke action has just one additional possible character from the degree quotient, the Eisenstein character. The polynomial may be taken to be one there since the same character occurs on $H/2H$ by §2 and the nonzero toric Eisenstein summand. More explicitly every vector in the degree-zero part of the rational Frobenius quotient lifts to a Frobenius-fixed degree-zero vector in $B/2$, and taking a sufficiently large power of two of the polynomial kills the other primary summands and acts identically on the full Eisenstein block. Self-adjointness on $B/2$ holds for the polynomial by duality of kernels. Hence cross terms cancel and (2) is the sum of the diagonals at $i,j$.

By [the rational supersingular class group theorem](R2119-dihedral-residual-support-on-the-rational-supersingular-locus.md), §1, write this quotient in $\mathbf F_2[C]$ using the vectors $[a]+[c/a]$. For $l$ split in $\mathbf Q(\sqrt{-p})$ with ideal class $b$, $T_l$ acts by $[b]+[b^{-1}]$. The projector $e$ on this module is averaging over $C_o$. Indeed for a nontrivial odd character there is a split $l$ for which its trace is nonzero modulo two, whereas on the trivial odd character every odd trace is nilpotent. At two the unique Frobenius-stable kernel gives the class of the prime above two, of order dividing two, hence residual eigenvalue one. These assertions also follow from [the generator calculation](R2119-a-common-rank-one-eisenstein-factor-for-every-rational-source.md). The coefficient at the pair of $a$ in
$$
           ([b]+[b^{-1}])\Big(\sum_{h\in C_o}[h]\Big)([a]+[c/a])
$$
is $1$ if $b_2\in\sigma(i)$ and $0$ otherwise. Indeed take the coefficient at $[a]$. The two contributions from $[a]$ cancel if $b_2=1$, and the contributions from $[c/a]$ test precisely the two indicated values. They are distinct since $n\ge4$ and the relevant exponents are odd. Thus
$$
     -\frac{p+1}{p-1}\big(k_i(G)-k_j(G)\big)
                 \equiv {\bf1}_{b_2\in\sigma(i)}
                        +{\bf1}_{b_2\in\sigma(j)}\pmod2 .              \tag{3}
$$
All choices of $b_2$ occur by Chebotarev. This proves the first assertion. For affine independence fix one representative from every index pair, choose one as reference and test at every other pair. The matrix of normalized differences reduces to the identity. It has full rank over $\mathbf Q_2$, so the original rational target differences have at least this rank over $\mathbf Q$.

## 5. The single local orbit for $p\equiv9\bmod16$

By [the local orbit theorem](R2119-a-common-rank-one-eisenstein-factor-for-every-rational-source.md), the toric dyadic Eisenstein projection $eH_{\mathbf Q_2}$ has coefficient algebra a single field $K$ of degree $n/2-1$, and is one-dimensional over it. Here each quadratic Steinberg twist contributes one copy on graph homology by multiplicity one and the totally toric reduction of the twist. The pairing is nondegenerate on this summand since $e$ is self-adjoint. It has the form $\operatorname{Tr}_{K/\mathbf Q_2}(d_0uv)$ in a fixed $K$-basis, with $d_0\ne0$, by self-adjointness of $K$.

If $\beta_i=\beta_j$, testing (1) with all scalars of $K$ gives $(ex_i)^2=(ex_j)^2$ in that basis. Thus $e(x_i-x_j)=0$ or $e(x_i+x_j)=0$. In the first case reduce the degree-zero vector $[i]-[j]$ modulo two. Projection to the rational Frobenius quotient and odd averaging shows that $\{a_2,c_2/a_2\}=\{a'_2,c_2/a'_2\}$, since the vectors of different pairs in $\mathbf F_2[C_2]$ are independent.

In the second case $[i]+[j]-2q$ is integral at two since $\sum 1/w_i=(p-1)/12$ has valuation one. All $w_i$ are odd, so $2q$ reduces to the all-ones vector on the geometric supersingular set. Its image under Frobenius quotient and odd averaging gives the all-ones vector of $\mathbf F_2[C_2]$. That cannot equal the sum of two pair vectors when $n>4$. Hence the second case is impossible.

## 6. Full affine rank in the single-orbit case

In fact if $p\equiv9\pmod{16}$ and $n\ge8$, **any** one representative of each of the $n/2$ classes $\{a_2,c_2/a_2\}$ gives affinely independent targets. Their differences already have full rank $n/2-1$ on the compensated toric Eisenstein tests of §5.

Write $N=n/2$, $r=N-1=[K:\mathbf Q_2]$, $O=\mathcal O_K$ and $H_E=e(H\otimes\mathbf Z_2)$. The completed prime-level cuspidal Eisenstein order is $O$ by the local orbit theorem. Its twist has the same integral image on the graph, since twisting multiplies the good eigenvalues by rational signs and every prime-level lift occurs. Thus $H_E$ is free of rank one over $O$ as it is a full lattice on a $K$-line. For clarity, the untwisted local order is generated by the good Hecke operators. The missing bad eigenvalue is a constant sign in the single local orbit. The field is totally ramified and its residue field is $\mathbf F_2$.

Put $g=c_2$, a generator of $C_2$, and choose an odd split prime $l$ with ideal class $g$ and trivial odd component. In the rational Frobenius quotient with odd averaging identify a class pair with the vector
$$
           b_j=g^{-j}+g^{j+1},\qquad 0\le j<N,
$$
in $\mathbf F_2[C_2]$. Write $W$ for this $N$-dimensional space, $S=g+g^{-1}$ and $Y=g-1$, so $S=Y^2/(1+Y)$ and $Y^{2N}=0$. Since $b_0=Y$, the vectors $S^j b_0$, $0\le j<N$, form a basis by their different orders in $Y$. We have
$$
     b_j=U_j(S)b_0,\qquad U_j(S)=1+\sum_{a=1}^j(g^a+g^{-a}).
$$
The sums in parentheses are monic degree-$a$ polynomials in $S$ with zero constant term over $\mathbf F_2$ by the usual recurrence, so $U_j$ is monic of degree $j$ and $U_j(0)=1$. The degree-zero subspace on pairs is $SW$.

Choose representatives $i_j$ of the pairs $b_j$. The image of the reductions of $e([i_j]-[i_0])$ in the rational Frobenius quotient with odd averaging spans $SW$, since $b_j+b_0$ span it. These projected differences are Frobenius-fixed modulo two by §2, and $\dim_{\mathbf F_2}H_E/2H_E=r=\dim SW$. Consequently the whole $H_E/2H_E$ is Frobenius-fixed and the indicated map is an isomorphism to $SW$. It identifies $T_l$ with multiplication by $S$. In particular $\pi=T_l|_{H_E}$ is a uniformizer of $O$, since on $O/2O$ multiplication by this element is nilpotent with cokernel dimension one. Use valuation $v(\pi)=1$, $v(2)=r$.

Let $x=ex_{i_0}$. The vector $2x$ maps modulo $2H_E$ to the all-ones sum of the $b_j$, as in §5. This is nonzero and killed by $S$, so $2x$ has order $r-1$ in the rank-one lattice. In particular $\pi x$ generates $H_E$. Write $ex_{i_j}=u_j x$, so $u_0=1$ and $u_j\in1+\pi O$. There is a single unit $\nu\in O^\times$ such that
$$
                     u_j\equiv 1+\nu(U_j(\pi)-1)\pmod{2\pi O}.          \tag{4}
$$
Here and below choose monic integral lifts of the $U_j$ with constant term one. Indeed the image of $\pi x$ is $S$ times a unit polynomial in $S$ applied to $b_0$. Lift its reciprocal unit to $\nu$. The vector $e([i_j]-[i_0])=(u_j-1)x$ maps to $(U_j(S)-1)b_0$, giving (4) because the error is in $2H_E=2\pi Ox$.

The endomorphism $1+g^N$ of $W$ is a polynomial $\Xi(S)$ with order $N/2$ in $S$. It commutes with $S$ on a cyclic module, and its value on $b_0$ is $Y^{N+1}$, proving the order statement. It sends $b_j$ to $b_j+b_{N-1-j}$. Choose an integral lift of $\Xi$ with no terms below degree $N/2$. Then
$$
       U_{N-1-j}-U_j\equiv \Xi U_j\pmod{(2,S^N)}
$$
in the polynomial variable. On evaluating at $\pi$, the error is in $2\pi O$ since the polynomial difference has constant term zero and $N=r+1$. Abbreviate $X_0=\Xi(\pi)$ and $V_j=U_j(\pi)$. By (4)
$$
       u_{N-1-j}-u_j\equiv \nu X_0 V_j\pmod{2\pi O}.
$$
As $v(X_0)=N/2$, the expression $B=X_0+X_0^2/2$ has valuation one. Expanding the squares now gives
$$
       \frac{u_{N-1-j}^2-u_j^2}{2}
          \equiv\nu^2 B V_j^2+\nu(1-\nu) X_0 V_j\pmod{2\pi O}.             \tag{5}
$$
An error in $2\pi O$ in a difference does not change this half-square congruence, by the mixed term in the square.

For $0\le h<N/2$, choose integers $a_j$ with $0\le j<N/2$ such that $\sum a_jU_j(S)=S^h$, possible by monic triangularity. Then $\sum a_jV_j^2\equiv\pi^{2h}\bmod2O$. The corresponding sum of the left sides of (5) has valuation exactly $2h+1$. Indeed its first term has this valuation modulo $2\pi O$, while the second term has valuation at least $1+N/2+h>2h+1$. For $1\le h<N/2$, the same coefficients applied to $u_j^2-1$ give valuation exactly $2h$ by (4) modulo $2O$ and $\sum a_j=0$. Thus the $\mathbf Q_2$-span of the differences of the squares contains elements of valuations
$$
                              1,2,\ldots,r.
$$
These are linearly independent over $\mathbf Q_2$ since the valuations are pairwise distinct modulo $r$. By the nondegenerate trace formula of §5, the differences of the $N$ actual target functionals therefore have rank $r=N-1$, as asserted.
