# An explicit nonzero stride minor with all exterior denominators controlled under the finite-prime hypothesis

Keep \(h_n=D^nC(0)\), the original section \(C=\sigma^{90}P_{225}(x^3)\), the fixed exceptional set \(S\), and [the fixed divisor \(W_n\) of the Cayley polynomial](2026-12-10-the-cayley-fixed-divisor-and-the-exact-strong-divisibility-law-of-the-single-theta-denominators.md). Put \(Q_q=q-\chi(q)\) for \(q\notin S\). At an inert prime the explicit factorial content has exponent
$$
                  c_q(n)=v_q\big(n!/(q\lfloor n/(q+1)\rfloor)!\big).
$$
Retain it only on the native class, by setting
$$
 D_*(n)=\prod_{\substack{q\notin S\ {\rm inert}\\ q+1\mid n}}q^{c_q(n)},
 \qquad
 Y_0=0,\qquad Y_n=\frac{h_n\operatorname{rad}(W_n)}{D_*(n)W_n^2}
                         \quad(n\ge1).                               \tag{1}
$$
This is a fixed rational sequence. All products in its definition are finite and there are no unknown local derivatives in it.

At every index its reduced denominator is explicitly
$$
       \operatorname{den}Y_n
       =\prod_{\substack{q\notin S\\Q_q\mid n}}
                     q^{\max(0,v_qn-s_q)}\quad\mid n,                 \tag{2}
$$
where \(s_q=v_q(L'_{q,0}(0)/q)\) is the true normalized derivative valuation, including infinity for zero. At a nonnative place \(h_n\) is multiplied by a unit. At a native place put \(b=v_qn\); \(h_n/D_*(n)\) has the valuation of the native germ \(L_{q,0}(n)\), and the further denominator has exponent \(1+2b\). By the exact two-term truncation \(L_{q,0}(z)=A_qz+q^2z^2H(z)\), its valuation when less than \(2+2b\) is \(1+b+s_q\). This proves (2). At a place with infinite usual primary group one has \(s_q=\infty\), and all native terms \(Y_n\) are divisible by \(q\). This last whole native vanishing explains the factor \(\operatorname{rad}(W_n)\) in (1).

## A specified principal minor

Fix \(6\mid L\) and let \(n_0\) be the smallest nonnegative multiple of \(L\) with \(h_{n_0}\ne0\). It is positive and finite by the previously established [order of the original theta section on each such progression](2026-12-10-a-rational-matrix-for-both-reductions-and-the-growth-of-its-arithmetic-rows.md). Take an inert prime \(q\notin S\) such that
$$
 q=-1\bmod L,\qquad q>n_0+1,\qquad q\nmid h_{n_0},\qquad
                    \Sha(E_{225}/\mathbf Q)[q^\infty]\text{ is infinite}.
$$
In particular if there are just finitely many primes with finite usual primary group, all sufficiently large primes of the progression satisfy these conditions. Define
$$
          n_* = q^2-qn_0-1,\qquad m=n_*/L+1.
$$
Then the single rational determinant
$$
             \Delta_m(L)=\det(Y_{L(i+j)})_{0\le i,j<m}                \tag{3}
$$
is a \(q\)-adic unit.

Indeed [the centered Frobenius calculation](2026-12-10-the-integral-toda-sections-their-full-inert-frobenius-return-and-the-centered-smith-form.md) gives \(h_{qa+r}\equiv \kappa^a(r)_a h_{r-a}\bmod q\) for \(0\le a,r<q\), with zero for \(r<a\). The centered moment in every degree \(\ge q^2\) is zero modulo \(q\). For \(L\mid qa+r\), one has \(L\mid r-a\). After \(n_*=q(q-1-n_0)+(q-1)\) any nonnegative \(r-a\) is smaller than \(n_0\), so the moment vanishes. At \(n_*\) its reduction is \(-\kappa^{-n_0}h_{n_0}/n_0!\ne0\). Now \(n_*\equiv n_0\bmod(q+1)\), with \(0<n_0<q+1\), so (1) preserves its unit valuation. At all larger *nonnative* indices on this progression (1) preserves vanishing modulo \(q\), while every *native* \(Y_n\) is zero modulo \(q\) by (2) and the preceding valuation calculation. Thus \(\sum_{j\ge0}Y_{Lj}T^j\bmod q\) is a polynomial of exact degree \(m-1\). This makes (3) antitriangular with a unit antidiagonal after reversing one ordering.

## Other primes on the same determinant

For every \(m\ge2\), including those in (3), a common denominator of all entries divides \(L\,\operatorname{lcm}(1,\ldots,2m)\) by (2). Thus the logarithm of the entire reduced denominator of the determinant is \(O(m\log(2L)+m^2)\). Under the finite-prime hypothesis there is a stronger bound
$$
               \log \operatorname{den}\Delta_m(L)
                         =O_G(m\log(2Lm)),                           \tag{4}
$$
where \(G\) is the finite set of retained primes with finite whole usual primary group. Only primes of \(G\) can occur in the entry denominators, and each has exponent at most \(\lfloor\log(2Lm)/\log p\rfloor\). This proves (4) without selecting a different minor to clear different primes.

At any other retained inert prime \(p\) with infinite whole usual primary group the same method gives \(Y_n\equiv0\bmod p\) at every \(n\ge p^2-6p\): for nonnative indices use the centered formula and \(h_0=\cdots=h_5=0\), and for native indices use (1). Hence the matrix in (3) has rank at most
\(\min(m,\lceil(p^2-6p)/L\rceil)\) after reduction there. Its nonzero determinant satisfies
$$
 v_p\Delta_m(L)\ \ge\
           \max\!\left(0,m-\left\lceil(p^2-6p)/L\right\rceil\right). \tag{5}
$$
If \(G\) is finite, the sum of the displayed lower bounds times \(\log p\) over retained inert primes outside \(G\), for each fixed \(L\), is
$$
                \left(\frac{\sqrt L}{3}+o_L(1)\right)m^{3/2}.
$$
This follows by partial summation of the prime number theorem in the inert class, integrating \((m-x^2/L)_+\) with density \(1/2\). The \(6p/L\) and rounding errors in the active range, the bounded change at its upper endpoint, and the finitely many discarded primes all contribute \(o_L(m^{3/2})\).

Here the quantities in (4) and (5) and the unit at the selected prime all concern the same nonzero integer numerator of (3), with its true reduced denominator accounted for. The lower bound in (5) alone remains smaller than the available Archimedean factorial scale of the determinant, and does not prove infinitude.
