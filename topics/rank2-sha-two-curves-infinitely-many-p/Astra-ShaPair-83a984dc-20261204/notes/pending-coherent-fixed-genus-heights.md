# Pending root review — the actual genus heights for one fixed choice of lifts

**Draft for independent review; not an entry in the completed results.** Reconstructed from the complete pre-reset research record. This concerns the actual flagged genus points of R3 for one allowed choice of lifts, independently of any assertion on their first augmentation classes.

Let \(F=\mathbf Q(\sqrt{-150015})\), \(X=(X_0(32),\infty)\), \(\Gamma=\mathrm{Pic}\,\mathcal O_F\), and let \(\mathfrak n\) be the chosen fifth power of a prime above 2. Write \(\chi=\chi_{137}\) or \(\chi_{-219}\), \(\epsilon=\chi(c)\), and \(\gamma=\chi|_\Gamma\) as in R3. For every sufficiently large auxiliary prime \(q\) inert in both \(F,\mathbf Q(i)\), the same choice of true lifts on the two branches gives
\[
 \widehat h(Y_{\chi,q})\asymp_F\log q,\qquad
 \widehat h(W_{\chi,q,\sigma})/(q+1)^2\gg_F\log q
 \quad\text{for every generator }\sigma .
\]
The constants may depend on our fixed representatives. Thus both these actual signed packets are simultaneously nontorsion for all sufficiently large \(q\). These bounds make no assertion about representatives chosen by a different rule. R3 and R13 show that our lifts give the original first integral classes and point residues.

## The two flags and the two kernels

For each \(a\in\Gamma\), including the identity, fix an integral prime ideal \(\mathfrak l_a\) representing \(a\), of split rational prime norm \(\ell_a>5\). Choose all the \(\ell_a\) distinct and prime to \(32D_F\); Chebotarev in the Hilbert class field gives such representatives with the required orientation. Invert the class labeling throughout if using inverse ideal action. Exclude these finitely many \(\ell_a\) from the auxiliary primes. On \(A_q=\mathbf C/\mathcal O_q\), \(\mathcal O_q=\mathbf Z+q\mathcal O_F\), let \(H_+,H_-\) be the order-32 subgroups killed by the contractions of \(\mathfrak n,\overline{\mathfrak n}\), respectively. They are complementary because \(2\) splits and \(q\) is odd. At each \(\ell_a\) let \(B_{a,+},B_{a,-}\) be the complementary lines killed by the contractions of \(\mathfrak l_a,\overline{\mathfrak l}_a\). The underlying lattice of \(A_q/B_{a,+}\) is \((\mathfrak l_a\cap\mathcal O_q)^{-1}\). Quotienting and marking by the image of \(H_+\) therefore gives the prescribed child \(x_{a,q}\) above the fixed marked parent of class \(a\). Complex conjugation fixes the principal lattice \(\mathcal O_q\) and exchanges both choices of kernel and both choices of order-32 flag. Thus \(cx_{a,q}\) is exactly \(A_q/B_{a,-}\) marked by the image of \(H_-\).

Put \(N=32\prod_a\ell_a\). On the connected full level curve \(X(N)_{\zeta_N}\) with a fixed primitive Weil pairing choose the spans of the two coordinate basis vectors at each prime power as plus and minus. Every above actual tuple comes from a point \(z_q\) on this single component. Indeed generators of each ordered pair of complementary lines can be rescaled by units on either axis so the local primitive pairing has its prescribed value. The Chinese remainder theorem combines the resulting bases. Define on the fixed curve
\[
 \pi_{a,\pm}(A)=(A/B_{a,\pm},\ \text{image of }H_\pm)\ \in X_0(32).
\]
These isogeny maps extend over the compactification by properness. In the elliptic group law based at \(\infty\), form
\[
 f_\chi=2\sum_{a\in\Gamma}\gamma(a)
            \big(\pi_{a,+}-\epsilon\pi_{a,-}\big):X(N)_{\zeta_N}\longrightarrow X .
\]
The coefficients are fixed integers, the two flags stay marked, and \(f_\chi(z_q)=Y_{\chi,q}\).

## Nonconstancy on this connected component

Fix \(a_0\). The deck group on this component contains the image of \(\mathrm{SL}_2(\mathbf Z/N)\) modulo common central sign, by analytic uniformization and surjectivity of reduction from \(\mathrm{SL}_2(\mathbf Z)\). At \(\ell_{a_0}\) take the order-\(\ell_{a_0}\) unipotent subgroup fixing the minus line. It acts transitively on its \(\ell_{a_0}\) complementary lines. Take the identity at 32 and all other \(\ell_a\). These determinant-one transformations preserve the same fixed-pairing component, keep the coefficients \(\gamma(a),\epsilon\) unchanged, and fix \(\pi_{a_0,-}\) as well as every \(\pi_{a,\pm}\) with \(a\ne a_0\). Only the kernel in \(\pi_{a_0,+}\) varies. The transported positive 32-flag always comes from the same \(H_+\).

At a non-CM complex input \(A\), the quotients by its distinct order-\(\ell_{a_0}\) subgroups have distinct \(j\)-invariants. An isomorphism between two of those quotients would yield two maps of degree \(\ell_{a_0}\) from \(A\) to the same elliptic curve. This Hom group has rank one since \(\mathrm{End}(A)=\mathbf Z\), hence equality of degrees forces the maps to differ by at most sign, with identical kernels. There are therefore \(\ell_{a_0}\) distinct varying points on \(X\). If \(f_\chi\) were constant, their images under multiplication by \(2\gamma(a_0)\) would coincide by cancellation of the fixed terms. The fibers of this multiplication have four points. The inequality \(\ell_{a_0}>5\) proves nonconstancy on the indicated component for each branch.

## Heights of the points and their inverses

The divisors pulled back by \(j:X(N)_{\zeta_N}\to\mathbf P^1\) and \(f_\chi\) from \(\mathcal O(1)\) and the origin divisor on \(X\) are ample. Comparing sufficiently large positive multiples of the two divisors in both directions bounds \(\widehat h(f_\chi(z))\) above and below by positive multiples of \(h(j(z))\) with bounded additive errors. Here \(j(z_q)=j(\mathcal O_q)\). The conductor formula of Nakkajima–Taguchi gives the stable Faltings-height increment \(\tfrac12\log q-\log(q)/(q+1)\) relative to \(\mathcal O_F\) when \(q\) is inert. The Faltings/\(j\)-height comparison gives \(h(j(\mathcal O_q))\asymp\log q\). See Barquero-Sanchez et al., *Faltings heights of CM elliptic curves and special Gamma values*, Theorem 1.3 (DOI 10.1007/s40993-017-0077-7), and Silverman, *Heights and elliptic curves*. This proves the claimed two-sided bound.

Set \(n=q+1,\ C=\mathrm{Gal}(H_q/H_F)=\langle\sigma\rangle,\ W_\sigma=\sum_{j=0}^{n-1}j\sigma^jY\). The R3 identities \(NW_\sigma=0\) and \((\sigma-1)W_\sigma=nY\) give \(n^2\widehat h(Y)\le4\widehat h(W_\sigma)\) by the triangle inequality for the canonical-height norm. For any \(C\)-fixed rational R13 residue representative \(R\) in the common twist/isogeny coordinates, \(\langle W_\sigma,R\rangle=0\) by the norm identity. Thus
\[
 \widehat h((W_\sigma-R)/m)
   =\big(\widehat h(W_\sigma)+\widehat h(R)\big)/m^2,\qquad m=n_{S_0'} .
\]
Division here may always be interpreted in the rationalized group; the R13 assertion controls integrality of the difference. A change by a rational representative cannot make this normalized point small. The first integral augmentation class can still vanish.

## Uniform orbit and generator mean

The stabilizer modulo torsion of \(Y\) in \(C\) has order bounded independently of \(q\). Fix two distinct good primes \(t\) inert in both quadratic fields and exclude them from \(q\). The principal ideal \((t)\) splits completely in \(H_q/F\) by ring class reciprocity. Prime-to-\(t\) torsion injects into \(X(\mathbf F_{t^2})\) at such a place of good reduction. These two primes give a fixed integer \(T\) killing all \(X(H_q)_{\rm tors}\). An element fixing \(Y\) modulo torsion fixes \([T]Y\). The subgroup fixing \(H_q\cap\mathbf Q(\zeta_N)\) has index at most \(\varphi(N)\) and lifts to automorphisms fixing the definition field of the modular maps. Distinct elements in this stabilizer subgroup give distinct \(j(z_q)\)-conjugates since \(F(j(\mathcal O_q))=H_q\). Their lifts all lie in one fiber of \([T]f_\chi\). Hence \(D=\varphi(N)\deg([T]f_\chi)\) bounds the stabilizer order; enlarge it for the other branch.

In the complexified canonical-height space let \(w_\lambda=\|\operatorname{pr}_\lambda Y\|^2\) for characters of \(C\), and \(d_\lambda=\operatorname{ord}\lambda\). The trivial weight is zero. The spectral formula and generator mean are
\[
 \frac{\widehat h(W_\sigma)}{n^2}
  =\sum_{\lambda\ne1}\frac{w_\lambda}{|1-\lambda(\sigma)|^2},\qquad
 \frac1{\varphi(n)}\sum_\sigma\frac{\widehat h(W_\sigma)}{n^2}
  =\frac1{12}\sum_{\lambda\ne1} w_\lambda d_\lambda
             \prod_{\ell\mid d_\lambda}(1+1/\ell).
\]
For the second identity sum \(|1-\zeta|^{-2}\) over nonidentity \(d\)th roots, obtaining \((d^2-1)/12\) by logarithmic differentiation of \((x^d-1)/(x-1)\) at 1; Möbius inversion gives the primitive-root sum and reduction of units modulo \(n\) onto units modulo \(d\) is onto. For \(\ell^j\parallel n,\ \ell^j>D\), an element \(g\) of order \(\ell^{1+\lfloor\log_\ell D\rfloor}\) cannot fix \(Y\) modulo torsion. Baker–Silverman's positive lower bound on the height of nontorsion points in \(X(F^{\rm ab})\) implies \(\widehat h((g-1)Y)\ge c_F\). Only characters with \(v_\ell(d_\lambda)\ge j-\lfloor\log_\ell D\rfloor\) contribute to it, with squared multiplier at most four. Their total weight is at least \(c_F/4\), and their order is at least \(\ell^j/D\). The generator mean is therefore \(\gg_F\max_{\ell^j\parallel n}\ell^j\) for all sufficiently large auxiliary \(q\). No genus choice or generator comparison here provides a nonzero value of the first augmentation class.