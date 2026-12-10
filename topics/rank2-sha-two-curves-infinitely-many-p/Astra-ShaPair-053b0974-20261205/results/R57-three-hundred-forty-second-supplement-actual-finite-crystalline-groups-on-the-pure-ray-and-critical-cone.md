# The actual finite crystalline groups on a pure-weight ray and on the critical two-weight cone

R57 Supplement 342. Let \(p>3\) be an inert prime of good reduction outside the old exceptions, \(E=E_{137}\) or \(E_{219}\), \(K=\mathbf Q(i)\), \(O=\mathbf Z_{p^2}\), \(N=p^2-1\), and \(\psi\) the covariant CM character on \(E[p^\infty]\) in the convention \(\psi\bar\psi=\chi_{\rm cyc}\). As in R333 let \(C=e\varprojlim\mathrm{Cl}(K(E[p^n]))\otimes O\), with the scalar extension taken level by level, and let \(\Lambda=O[[Z_1,Z_2]]\) in coordinates centered at \(\psi\). Its finite tame specialization is \(C_1\). Write \(J_i=\operatorname{Fitt}_{\Lambda,i}(C)\), \(L_i=v_p\operatorname{Fitt}_{O,i}(C_1)\), and
\[
            D_i=\min\{|\nu|:[Z^\nu]f\ne0,\ f\in J_i\}.
\]
Thus \(D_i\le L_i\) by the tame specialization. For a finite \(O\)-module \(B\), write \(\lambda_i(B)\) for the sum of all but its largest \(i\) elementary exponents; this is the valuation of its \(i\)-th Fitting ideal.

## Identification of the high-weight receiver

For positive integers \(k>\ell\ge0\), with \(k\equiv1,\ell\equiv0\bmod N\) and \(k-\ell>1\), define
\[
       \eta=\psi^k\bar\psi^{-\ell},\qquad
       T'_\eta=O(\chi_{\rm cyc}\eta^{-1}),\qquad
       C_\eta=C\otimes_{\Lambda,\eta}O .
\]
The character modulo \(p^n\) factors through \(K(E[p^n])\) with the fixed tame idempotent. The exact class-group control in R333 and the strict class field descent identify \(C_\eta\) with \(H^2(G_{K,S},T'_\eta)\) up to the fixed unramified trace duality on \(O\). Indeed at each level the strict group for \((O/p^n)(\eta)\) consists of the equivariant unramified characters on the class group: the central tame scalar \(-1\) kills the inflation-restriction error, the unique prime above \(p\) is fixed by this scalar, and the old inertia has a nontrivial prime-to-\(p\) scalar throughout the branch. Passing to the divisible coefficients and dualizing gives the compact module. The Poitou–Tate target is the kernel of localization on \(H^2\); each local \(H^2\) at \(p\) or an old bad place vanishes by Tate duality since \(\eta\bmod p\) has nontrivial inertia. These are the only finite places in \(S\). The same nontrivial inertia eliminates the old-place corrections between \(G_{K,S}\) and extension of the étale lattice across the old places.

All these modules are finite. Indeed the theta form \(f=\mathrm{AI}_K^{\mathbf Q}(\psi^{k+\ell})\) has weight \(k+\ell+1\). The compact lattice induced from \(T'_\eta\) lies in the cohomological Deligne representation \(V_f(1+\ell)\), because \(T'_\eta=O(\psi^{-(k+\ell)}\chi_{\rm cyc}^{1+\ell})\). Shapiro identifies the two global cohomology groups after extension to \(O\). Kato's Theorem 14.5(1) at \(r=1+\ell<(k+\ell+1)/2\) gives finiteness of the second cohomology and rank one for the first. Its complementary critical argument is \(k\), where the Euler product converges absolutely since \(k>(k+\ell)/2+1\) whenever \(k-\ell>2\). On the present branch \(k-\ell\equiv1\bmod N\), so \(k-\ell>1\) implies this strict inequality. The quantitative inequality in 14.5(3) invokes the large-image condition of 12.5(4), whose displayed version (12.5.2) requires \(\mathrm{SL}_2(\mathbf Z_p)\); an induced CM representation does not satisfy it. In particular Kato explicitly notes in §15 that part (3) does not exist in the CM case. The following estimates use exact Fitting base change and the integral tame module. [Kato, *Astérisque* 295 (2004), §12.5, Theorem 14.5, pp. 234–237, and the CM conclusion in §15](https://archive.numdam.org/item/AST_2004__295__117_0.pdf#page=121)

## One fixed integer along all the pure arithmetic weights

Here \(\ell=0\). Let \(W\) parametrize the actual powers \(\psi^{1+NW}\). On \(\Gamma\) write \(\rho=\psi|_\Gamma\) and use generators \(\gamma_1,\gamma_2\), so
\[
       Z_i(W)=\exp(NW\log\rho(\gamma_i))-1.
\]
Both series are restricted on the closed unit disc. For \(f\in\Lambda\), write \(F_f(W)=f(Z_1(W),Z_2(W))=\sum_m c_m W^m\). For every \(m\),
\[
             v(c_m)\ge m-v_p(m!)\ge c m,\qquad
             c=(p-2)/(p-1).                                     \tag{1}
\]
Indeed each exponential coefficient of positive degree \(j\) is in \(p^jO/j!\), and the corresponding divided-power bound is preserved by products, by the integrality of multinomial coefficients. Only finitely many terms of \(f\) enter a fixed coefficient. At the tame point \(W=-1/N\) the character is trivial on \(\Gamma\). Hence some \(f\in J_i\) has \(v(F_f(-1/N))=L_i\), so some coefficient has valuation at most \(L_i\) and degree at most \(D=\lfloor L_i/c\rfloor\).

Put
\[
     g_i^{\rm pur}(a)=\min_{f\in J_i,m}\bigl(v(c_m)+am\bigr)
                 \le L_i+aD,\qquad a=0,1,\ldots .
\]
At a given \(a\), every minimizing degree belongs to \([0,D]\) by (1). Write \(d_-(a),d_+(a)\) for the minimum and maximum minimizing degree across the ideal. For \(a<b\), \(d_+(b)\le d_-(a)\), by comparing the two affine weights at both points. Therefore \(\sum_{a\ge0}(d_+(a)-d_-(a))\le D\).

For each \(a\), take a series \(F_f\) attaining the minimum there and apply Weierstrass preparation to \(p^{-g_i^{\rm pur}(a)}F_f(p^a U)\) in \(O\langle U\rangle\). This is a unit of the restricted power-series ring times a monic integral polynomial \(P_a\), of degree equal to the greatest minimizing degree of this series. The multiplicity of zero in the reduction of \(P_a\) is its smallest such degree. Thus the unit roots of \(P_a\) in an algebraic closure, counted with multiplicity, form a multiset \(B_a\) such that \(\sum_a|B_a|\le D\). These multisets are Galois-stable, so
\[
                 P_*(U)=\prod_{a\ge0}\prod_{\beta\in B_a}(U-\beta)
                   \ \in O[U]
\]
is a single monic polynomial of degree at most \(D\). For every positive integer \(u\) prime to \(p\), the **actual high-weight groups** satisfy
\[
 0\le
 \sum_{a\ge0}\left(\lambda_i(C_{\psi^{\,1+Np^a u}})
                       -g_i^{\rm pur}(a)\right)
                 \le v_p P_*(u).                                 \tag{2}
\]
Indeed the value of the ideal at each point has valuation at least its Gauss valuation and at most the valuation of the chosen \(F_f\). Evaluating at a unit \(u\), roots of \(P_a\) of positive valuation do not affect its valuation. A zero of the chosen series permits an infinite upper bound; finiteness of the true group is established independently. At every scale with \(B_a=\varnothing\) equality with the Gauss valuation holds for every such \(u\). At most \(D\) scales can fail this uniform equality.

The estimate is effective without knowing \(P_*\). Take the first \(D+1\) positive integers coprime to \(p\) and call the largest \(B\). On a subset of \(\deg P_*+1\) points, Lagrange interpolation of the leading coefficient of this monic polynomial yields \(1=\sum_u P_*(u)/\prod_{v\ne u}(u-v)\). At each node that denominator divides \((u-1)!(B-u)!\), hence divides \((B-1)!\). Some fixed \(u\) among the tested integers has
\[
               \sum_{a\ge0}(\lambda_i-g_i^{\rm pur})(a)
                       \le v_p((B-1)!).
\]
For Haar-measure-typical \(u\in\mathbf Z_p^\times\) the same polynomial bounds the total excess. To bound the mean for a root \(\beta\) in an arbitrary finite extension, at level \(t>0\) the set \(v(u-\beta)\ge t\) lies, if nonempty, in one rational \(p\)-adic ball of radius \(p^{-\lceil t\rceil}\); its relative measure is at most \(p^{1-\lceil t\rceil}/(p-1)\). Integration gives at most \(p/(p-1)^2\) per root. Thus, for any \(\epsilon>0\), a set of relative density at least \(1-\epsilon\) of positive integer \(p\)-units has total excess at most \(Dp/(\epsilon(p-1)^2)\). The bound follows by applying Markov to \(v(P_*)\), whose bounded sublevel sets are unions of residue classes. To use one \(u\) for both curves or several \(i\), multiply their polynomials and replace \(D\) by the sum of the individual bounds. This gives an upper estimate on actual crystalline cohomology lengths. Its linear coefficient still depends on the tame class group.

## Actual critical motives measuring the full two-variable slope

The pure slope can exceed \(D_i\) if its tangent direction kills a lowest homogeneous term. Both weights can be varied within a genuine critical range. For each of the two curves and each of a finite set of indices \(i\), choose a series in \(J_i\) of total order exactly \(D_i\). There is a single ordinary integer
\[
          2\le u\le 2+\sum_{d,i}D_{d,i}
\]
such that with \(v=1\), the arithmetic characters
\[
 \eta_{a}=\psi^{\,1+Np^a u}\bar\psi^{-Np^a v},\qquad a=0,1,\ldots ,
\]
satisfy, for each indicated curve and index, with constants depending on the curve and index,
\[
              \lambda_i(C_{\eta_a})=aD_i+b_i
                              \quad(a\text{ sufficiently large}). \tag{3}
\]
To see this, use a basis of the full wild CM image, which identifies \(\log\rho(\Gamma)\) with \(pO\). The two linear functionals \(\log\rho\) and \(\log\bar\rho\) on \(\Gamma\) are linearly independent over \(\operatorname{Frac}(O)\), since \(z\) and its unramified conjugate are independent as functions of \(z\in O\). The Jacobian in the two weight variables is therefore invertible over this field. Substituting the vector of logarithms \(u\log\rho-v\log\bar\rho\) into the chosen lowest homogeneous form gives a nonzero homogeneous polynomial of degree \(D_i\) in \(u,v\). On \(v=1\) there are at most \(D_i\) roots. The stated range of \(u\) works for the whole finite collection. Every generator of \(J_i\) has order at least \(D_i\) on this analytic line, and the chosen one has order exactly \(D_i\). Taking a finite system of generators, their restricted evaluations at the parameter \(p^a\) are eventually dominated by the first nonzero Taylor term. This proves (3). The inequality on weights ensures the crystalline finiteness statement applies at each \(a\), including the first.

In particular these genuine cohomology groups measure the eventual slopes in R333, with a single rational direction for the entire sequence on both original curves. At depth \(a+1\) the full module modulo \(p^{a+1}\) already agrees with the original specialization: \(\eta_a\equiv\psi\bmod p^{a+1}\) on the whole Galois group. Once \(a+1\) exceeds the largest elementary exponent of the finite part of \(C_\psi\), exactly \(1+\operatorname{corank}_{\mathbf Z_p}\mathrm{Sha}(E/\mathbf Q)[p^\infty]\) elementary exponents of the high-weight groups are at least \(a+1\), and all smaller ones are the exponents of that finite part. Thus mere finiteness at the higher weights is compatible with an arbitrary positive even original excess. The tame length estimate, the concentration bound (2), and the simultaneous slope realization (3) have not provided a fixed upper bound for \(D_1\) as the unchanged study prime varies.
