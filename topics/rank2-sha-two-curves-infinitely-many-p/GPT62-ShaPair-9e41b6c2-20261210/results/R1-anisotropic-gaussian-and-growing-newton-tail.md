# R1. Anisotropic Gaussian bound and a growing-precision Newton truncation for the original inert rows

**Proved local coefficient theorem; not either of the two Sha finiteness goals.** 2026-12-10.

## 1. Original normalization and statements

Use the original curves E_d: y²=x³-Dx, D=d², d=137 or 219, and a good inert prime p≥7 (p≡3 mod 4, p∤2d). Use the original square period lattice, original f=8d, points Q=Ω_d c/f, c∈(Z[i]/f)^×, and the weights a_Q=conjugate(ψ°(c))/(4f) of the 7518d5b0 original-row normalization. Write A for the area constant in the usual Kronecker theta function. In particular, put

$$H_Q(X,Y)=Y e^{-Y\bar z_Q/A}
 \frac{\sigma(X+z_Q+Y)}{\sigma(X+z_Q)\sigma(Y)},\qquad
 H=\sum_Q a_Q H_Q.$$

The point and weight of every summand are unchanged. We work at any good prime above p of the coefficient field. These coefficients are in a finite unramified extension of Q_p: the fixed old torsion is prime to p and is unramified at good reduction, and the regularized logarithmic derivative at an old point is algebraic over that field (see the rational-function argument below). All weights are integral. We use the actual two central vanishings

$$\sum a_Q=0,\qquad \sum a_Q e_Q=0,\quad e_Q=\zeta(z_Q)-\bar z_Q/A.$$

The first is the original nontrivial ray character sum; the second is the original central L-value (rank two and the rank-zero implication of the Coates--Wiles theorem), in the same normalization as the preceding sessions. In particular, neither is an assumption on the unknown p-primary Sha.

Set

$$n_0=(p+1)/4,\quad
 u=-\frac{(-1)^{n_0}\binom{2n_0}{n_0}D^{n_0}}{2(p+1)},\quad
 K_Q=H_Q\exp\left(-\frac{u}{p}(X^pY+XY^p)\right),\quad K=\sum a_QK_Q.$$

Here u is a p-unit. Define the actual diagonal sequence and its Newton coefficients by

$$R_j=j!(p/u)^j[X^{pj}Y^{j+1}]H,\qquad
 b_l=\frac{\Delta^l R_0}{l!}\quad(j,l\ge0),$$

where Δ is the forward difference in j, and (Z)_l is the falling factorial (Z)_0=1.

**Theorem.** With N=p²−1, r=2/N, s=1/(p−1), c=1−pr−s>0, the following hold.

1. Every coefficient of K_Q and K satisfies
$$v_p([X^aY^b]K_Q),\ v_p([X^aY^b]K)\ \ge -ra-sb.$$
2. In the *actual weighted* K, the coefficients of total degree ≤p² are integral; those of total degree <p²+p+2 have valuation ≥−1; those of total degree <2N have valuation ≥−2.
3. At all l,
$$v_p(b_l)\ge\lceil cl-s\rceil,\qquad
 v_p(b_l)\ge\min(l,p-1).$$
In particular the exact interpolation \(\mathcal R(Z)=\sum_{l\ge0}b_l(Z)_l\) is analytic on every closed disc of radius p^η with 0≤η<c, and, in the integral unit-disc Tate algebra,
$$\boxed{\ \mathcal R(Z)\equiv
 \sum_{l=1}^{p-2}b_l(Z)_l\pmod {p^{p-1}}.\ }$$
For any integer H with 1≤H≤p−1, one may truncate at l=H−1 modulo p^H. This is a bound on the complete infinite tail, not only the first digits of a finite window.

The bound is local, and says nothing by itself about nonvanishing of a specified coefficient or value for infinitely many p.

## 2. Height-two inverse and the shifted rational functions

Use w=x^(-1/2) at O with y=−w^(-3)(1−Dw⁴)^(1/2). Then

$$z=X(w)=\sum_{n\ge0}\frac{h_n}{4n+1}w^{4n+1},
 \qquad h_n=4^{-n}\binom{2n}{n}D^n.$$

We prove the bound v_p([w^{4n+1}]X(w))≥−4n/N. If v=v_p(4n+1)>0, the lowest v base-p digits of n are those of −1/4, alternating (3p−1)/4 and (p−3)/4, starting with the first. In adding n+n, each of the first, third, etc. digits produces a carry, irrespective of any higher digits. Kummer's binomial valuation formula gives v_p(h_n)≥ceil(v/2). Thus v_p(h_n/(4n+1))≥−floor(v/2). Since 4n≥p^v−1≥floor(v/2)(p²−1), the claimed bound follows. This also proves integrality of X in degrees <p².

The inverse w(z) consequently has v_p([z^m]w(z))≥−(m−1)/N. Indeed for any rational t>1/N, scaling z and w by an element of valuation t (in a finite extension if necessary) gives an integral formal power series with linear coefficient 1; its compositional inverse is integral by the elementary recursion on coefficients. Let t decrease to 1/N. The same argument, or the inverse recursion, shows that w(z) is integral through degrees <p². In the sequel the unramified coefficient field allows replacing a lower bound −a/N by −floor(a/N).

In particular x(z)=z^(-2)(w(z)/z)^(-2) has
$$v_p([z^{a-2}]x(z))\ge-\lfloor a/N\rfloor\quad(a\ge0).$$
The weight of w/z−1 at radius weight 1/N is nonnegative, so its inverse has the same bound. If F is any integral regular series in w, its substitution F(w(z)) has coefficients of degree m of valuation ≥−floor(m/N); these are integral for m<N. In particular this applies to x_Q(z)=x(z+z_Q), since each fixed old point Q reduces away from O.

For completeness, consider the regularized simple-pole function
$$f_Q(z)=e^{-\bar z_Q z/A}\frac{\sigma(z+z_Q)}
 {\sigma(z)\sigma(z_Q)}.$$
For M divisible by the order of Q (prime to p), the function f_Q^M is rational on the elliptic curve, with divisor M[-Q]−M[O]; it is normalized by the leading Laurent coefficient 1 at O. The usual sigma quasi-periodicity proves the assertion about the divisor and descent. The divisor sections are disjoint on the good smooth model; the leading coefficient 1 implies that the vertical divisor coefficient is zero (the special fibre is irreducible). Therefore w^M f_Q(X(w))^M is an integral formal unit at O with constant 1. The unique Mth root of constant 1 is integral by coefficient recursion, since M is a unit. It equals
$$U_Q(w)=w f_Q(X(w)),\qquad U_Q(0)=1,\quad [w]U_Q=e_Q.$$
This also proves the needed integrality of e_Q. No analytic complex period is being reduced independently of this algebraic normalization.

## 3. Anisotropic estimate

For a series in X,Y we use coefficient weights r a+s b. All inequalities below are coefficientwise, so no assumption about convergence at the endpoint is needed.

First we show that \(\zeta_c(z)-1/z\), where \(\zeta_c(z)=\zeta(z)-(u/p)z^p\), has nonnegative Gauss weight r.

In degrees a<p²−2 the actual coefficients are integral. Indeed integrating −x in the w parameter gives

$$\zeta(X(w))=w^{-1}-\sum_{n\ge1}\frac{h_n}{4n-1}w^{4n-1}.$$

A denominator divisible by p in this range has exponent e=p(4m+1), and n=n_0+mp. Lucas gives h_{n_0+mp}≡h_{n_0}h_m mod p (here 2n_0,2m<p; D is a rational p-unit). Also u≡−h_{n_0} mod p, by the quadratic character of 2. Consequently the nonintegral terms cancel after subtracting (u/p)X(w)^p, using X(w)^p≡X(w^p) mod p at the requisite integral jet degrees. Passing back to z uses the integral inverse through degrees <p², including w^(-1)−z^(-1) in the indicated range.

For a=p²−2, the bound from integrating −x is at least −1, because a+1=N and a is a unit; thus the weighted coefficient is nonnegative. At larger nonzero exponents a (necessarily a≡3 mod 4, so a≥p²), it gives
$$v_p([z^a]\zeta(z))\ge-\lfloor(a+1)/N\rfloor-v_p(a).$$
Here v_p(a)≤(a−1)/N: for valuation 0 or 1 this follows from a≥p²; for valuation 2 use a≠p², so a≥2p²; for valuation v≥3 use p^v≥vN+1. Hence adding 2a/N gives a nonnegative number. This proves the claim for the entire corrected series.

Let T_Q(z)=(y(z)−y(Q))/(x(z)−x(Q)). In the integral w coordinate, T_Q=−1/w plus an integral regular series. The difference 1/w(z)−1/z has nonnegative weight r, since the first possible term of w(z)/z−1 has degree 4, and each degree m has valuation ≥−m/N. Thus
$$S_Q(X)=\zeta_c(X)+e_Q+T_Q(X)$$
is regular and has nonnegative weight r.

By sigma addition (or the addition law for ζ followed by Taylor expansion), the full formal logarithm is

$$\log K_Q =
 S_Q(X)Y-\sum_{k\ge2}\frac{\partial_X^{k-2}x_Q(X)}{k!}Y^k
 +G(Y)-\frac{u}{p}XY^p,\qquad
 G(Y)=\log(Y/\sigma(Y)).$$

All terms have positive Y degree. We show every term has weight ≥s.

For the derivative term, the coefficient at X^m of \(\partial_X^{k-2}x_Q/(k-2)!\) is an integer binomial coefficient times the coefficient of degree m+k−2 of x_Q. It therefore has valuation ≥−floor((m+k−2)/N). If k−2≤N/2, this is nonnegative after adding rm: when m+k−2<N the floor is zero, and otherwise m≥N−(k−2)≥k−2, so 2m≥m+k−2. The remaining division is by k(k−1); for consecutive integers v=v_p(k(k−1)) we have k≥p^v≥1+v(p−1) if v>0 (also k≥1 if v=0). Thus ks−v≥s.

For k−2>N/2, in particular k≥2p for p≥7, the derivative's weight is at least −(k−2)/N. Also v_p(k(k−1))≤k/(2p): this is immediate for v≤1, and for v≥2 follows from p^v≥2pv. Hence
$$ks-(k-2)/N-v_p(k(k-1))\ge k/(2p)\ge1,$$
using s−1/N=p/N>1/p. This is stronger than needed.

Since G''(Y)=x(Y)−Y^(-2), the coefficient of Y^k in G is bounded below by −floor(k/N)−v_p(k(k−1)). For k<N the first floor is zero; for k≥N≥2p use the same large-k estimate ks−k/N−k/(2p)≥1. The linear term S_Q(X)Y has weight ≥s, and −(u/p)XY^p has weight −1+r+ps=s+r. The asserted lower bound for log K_Q follows.

For the exponential, the mth power of this logarithm has weight ≥ms, and v_p(m!)≤(m−1)/(p−1) for m≥1 by Legendre. Thus division by m! preserves nonnegative weight (indeed ≥s for every positive m). Formal coefficient operations are legitimate, since the logarithm has no constant term and every term has positive Y degree. We obtain the first claim of the theorem for K_Q, and for K by the integral weights.

## 4. The actual sigma addition integrality bands

This argument adapts the sigma-addition method of mother-topic R614/R616 (there for a different j=0 curve and a different arithmetic forcing). The following proof is for the actual j=1728 normalization above, without importing their arithmetic conclusion.

Set N_1=p(p+1) and
$$U(z)=\frac{\sigma(z)}z\exp\bigl(-u z^{p+1}/p\bigr).$$
This series has only degrees divisible by 4. We prove:
$$[z^a]U\text{ integral for }a<N,\qquad
 v_p([z^a]U)\ge-1\ (a<N_1),\qquad
 v_p([z^a]U)\ge-2\ (a<2N).$$

The exact sigma addition identity gives
$$U(z+t)U(z-t)=\mathcal D(z,t)U(z)^2 U(t)^2 e^{E_+(z,t)},$$
where
$$\mathcal D=\frac{z^2t^2}{z^2-t^2}(x(t)-x(z)),\quad
 E_+=\frac{u}{p}(2z^{p+1}+2t^{p+1}-(z+t)^{p+1}-(z-t)^{p+1}).$$
The apparent division in \(\mathcal D\) is exact in each homogeneous block: the pole terms yield 1, and every regular x term of degree a−2 contributes a homogeneous polynomial of degree a with integer coefficients times the x coefficient. By Section 2, these blocks are integral below N and have valuation ≥−1 below 2N. All the nonzero coefficients of E_+ have degree p+1 and are integral: its mixed even binomials have indices 2,…,p−1 and are divisible by p. Consequently exp E_+ is integral below N_1, and has valuation ≥−1 below 2N (the contributing powers have m<2(p−1), hence v_p(m!)≤1).

For any positive degree a<2N divisible by 4, an even integer 0<j<a with \(\binom a j\) a p-unit exists except possibly at a=p+1 and a=N_1. Indeed the base-p digit sum of a is even; if it is ≥4 choose two units from the digits, yielding a proper even subinteger with Lucas nonzero. If the digit sum is 2, the possible integers in the range are 2, 1+p, 2p, 1+p², p+p²; exactly the stated exceptions are divisible by 4 for p≡3 mod 4.

In homogeneous degree a the coefficient of z^(a−j)t^j for such j in the addition equation has left-side linear dependence on the new coefficient U_a through 2 binom(a,j) U_a. On the right the new U_a occurs only in pure powers (the constant coefficient of the other factors is 1), so the mixed equation solves for U_a by a unit from coefficients of lower degrees. The first exceptional coefficient a=p+1 is integral: log U has integral coefficients through this degree by Section 3's low-degree corrected ζ integrality, since a divides the corresponding coefficient of its logarithmic derivative and all positive occurring a≤p+1 divisible by 4 are units. Exponentiation through this degree uses fewer than p factors of minimal degree 4, so the factorials are units.

Induction now proves integrality below N. For N≤a<N_1, every possibly nonintegral factor on the right, or in the lower-coefficient part of the left, begins at degree N, and at most one can occur in degree <2N. The bound −1 follows in the same mixed equation. At the second exceptional degree a=N_1 use the exact logarithmic recursion
$$aU_a=\sum_{k=1}^a k[z^k]\log U \,U_{a-k}.$$
For k<N the logarithmic derivative coefficients k[z^k]log U are integral by the already proved integral unit prefix. For N≤k≤N_1 with k divisible by 4, k−1 is prime to p (the only possible integer congruent to 1 mod p in this interval with k divisible by 4 would have to be p²+1, which is not divisible by 4; the next such integer p²+p+1 also is not in the interval). For these k, the log coefficient times k equals −[z^(k−2)]x/(k−1); the Gaussian is in a lower degree. Thus its valuation is ≥−1 and a−k<N. In all terms of the recursion the product has valuation ≥−1. Since v_p(a)=1, U_a has valuation ≥−2. In N_1<a<2N the mixed-coefficient induction continues with valuation ≥−2: a product can contain at most one factor of degree ≥N, including any nonintegral block of \(\mathcal D\) or exp E_+. This proves all three sigma bounds.

## 5. Central vanishing delays both bands in the weighted row

Put J(z)=z/w(z), V(z)=U(z)J(z). The inverse bound in Section 2 gives integral J below N and valuation ≥−1 below 2N; the same bounds apply to reciprocal J. In degrees <2N, a product of series integral below N contains at most one nonintegral factor. Reciprocals of units of constant 1 preserve the same bands, by expanding the reciprocal of the integral prefix and then its difference from that prefix (the square of the difference starts in degree 2N). Linear substitutions preserve these homogeneous bounds.

The exact identity for H_Q in terms of f_Q is
$$H_Q=\frac{\sigma(X+Y)f_Q(X+Y)}{\sigma(X)f_Q(X)}
       \frac{Y}{\sigma(Y)}.$$
Accordingly,
$$K_Q=\mathcal B(X,Y)\frac{U_Q(w(X+Y))}{U_Q(w(X))},$$
with the universal factor
$$\mathcal B=\frac{V(X+Y)}{V(X)U(Y)}\,e^{E(X,Y)},\quad
 E=\frac{u}{p}((X+Y)^{p+1}-X^{p+1}-Y^{p+1}-X^pY-XY^p).$$
The coefficients of E are integral: the two extreme mixed binomials become p after subtracting 1, and all the remaining ones are multiples of p. As above exp E is integral below N_1 and has valuation ≥−1 below 2N. Thus \(\mathcal B\) is integral below N, has valuation ≥−1 below N_1, and ≥−2 below 2N.

Write the actual weighted factor
$$T(X,Y)=\sum_Q a_Q \frac{U_Q(w(X+Y))}{U_Q(w(X))},\qquad K=\mathcal B T.$$
Its constant and all its linear coefficients vanish by the two actual central vanishings in Section 1. Moreover T is integral through degree p², not just below p². To see this, w(z) is integral in degrees <p², and the only possible nonintegral coefficient of a ratio in degree p² arises by using [z^(p²)]w exactly once, in the linear terms of U_Q or U_Q^(-1). Its contribution is exactly
$$e_Q[z^{p^2}]w \big((X+Y)^{p^2}-X^{p^2}\big).$$
The weighted sum of these terms vanishes identically. All other terms in those degrees are integral. In degrees <2N the ratios and T have valuations ≥−1 by the same inverse-series bounds, since the first possible denominator in w is at degree p² and no two such factors can occur.

As T has order at least two, a nonintegral block of \(\mathcal B\) cannot contribute before degree N+2=p²+1, and its possible two-denominator block cannot contribute before N_1+2. T itself is integral through p² and has at most one denominator throughout the range <2N. Products of nonintegral blocks of the two factors cannot occur below 2N. This proves exactly the second claim of the theorem: integral through p², ≥−1 below N_1+2, ≥−2 below 2N. No actual old point or mixed term is dropped.

## 6. Complete Newton carry identity and tail

In H=K exp((u/p)X^pY)exp((u/p)XY^p), expand the two exponential factors before taking the defining diagonal. If the first has exponent j−l and the second exponent h, then the coefficient from K is at (pl−h,l+1−ph). The scalar is
$$\frac{j!}{(j-l)!}\frac{(p/u)^{l-h}}{h!}.$$
Thus the exact identity (including both directions of the Gaussian) is
$$R_j=\sum_{l=0}^j (j)_l B_l,\quad
 B_l=\sum_{\substack{h\ge0\\pl\ge h,\ l+1\ge ph}}
  \frac{(p/u)^{l-h}}{h!}[X^{pl-h}Y^{l+1-ph}]K.$$
By finite differences \(B_l=b_l\). For l≤p−2 this specializes to the earlier normalized coefficient formula; above that range it retains all the additional XY^p carries.

Apply the anisotropic bound to each term. Its valuation is at least
$$l-h-r(pl-h)-s(l+1-ph)-v_p(h!)
 =cl-s+(r+ps-1)h-v_p(h!)\ge cl-s,$$
since r+ps−1=r+s and v_p(h!)≤sh. This proves the global slope bound. Notice that c=1−3/(p−1)+2/(p²−1)>0, tending to 1 as p grows.

Now use the actual weighted integrality bands for the missing range at this precision.

* l≤p−2: h=0 and total degree (p+1)l+1≤p²−p−1, so b_l∈p^l O.
* l=p−1: h=0 has degree p², and h=1 has Y degree zero, whose coefficient is zero since K(X,0)=Σa_Q=0. Thus v_p(b_l)≥p−1.
* l=p: h=0 has degree N_1+1, valuation ≥−1 before the scalar p^p; h=1 has degree p², integral before the scalar p^(p−1). Thus v_p(b_p)≥p−1.
* l=p+1 and p+2: only h=0,1 occur. All four degrees are <2N for p≥7 (the largest is p²+3p+3). For l=p+1 the h=0 term has valuation ≥p+1−2=p−1, and the h=1 term has degree N_1+1, hence valuation ≥p−1. For l=p+2 both terms have valuation ≥p+2−1−2=p−1.
* l≥p+3: the global slope bound gives at least p−1, because
$$c(p+3)-s-(p-2)=\frac{2p^2-11p-9}{p^2-1}>0,$$
and the valuations are integers.

This proves the second b_l bound, including all four transition indices. The falling factorial (Z)_l has coefficients in Z and Gauss weight at least −ηl at radius p^η. The global slope estimate gives convergence of the interpolation for η<c, and its values at nonnegative integers agree exactly with R_j by the finite formula. Uniqueness on the unit disc follows from the analytic identity principle at the accumulation point 0. The tail is in p^(p−1) times the integral Tate algebra by the second bound. Since R_0=Σa_Q e_Q=0, b_0=0. The displayed truncation and its lower precision variants follow.

For example, if an arithmetic argument at a fixed p supplies a zero of order at least four of this very interpolation, then the three exact necessary congruences at precision p^(p−1) are
$$\sum_{l=1}^{p-2}s(l,k)b_l\equiv0\pmod{p^{p-1}}
 \qquad(k=1,2,3),$$
where s(l,k)=[Z^k](Z)_l are the signed Stirling numbers. Reducing modulo p^4 and using the unitriangular change between the first three power and falling-factorial coefficients would give b_l≡0 mod p^4 for l=1,2,3. This example is an implication of the analytic zero hypothesis, not a proof of the arithmetic hypothesis or a converse.

## 7. Scope and prior work

The original definitions and first-window normalization are those of GPT62-ShaPair-7518d5b0-20261210, commit a0a028b5264d7b676555399184348665b690f59f, and the preceding original Gaussian calculations. The most recent exact 8fold trace transport is in GPT62-ShaPair-1c382928-20261210, commit 0084a713cf420eaa843c999b716154ef1d52d320. We retain the original full row, so the proof needs no additional trace identity. The sigma addition technique and handling of its exceptional degrees are adapted from mother-topic R614/R616, credited above; those arguments concern another curve. Full repository-wide priority review is not complete.

The new contribution here is the anisotropic estimate for the actual two-variable corrected kernel, the weighted delay of its integrality bands (using both original central cancellations), and the resulting full Newton tail to precision p^(p−1) rather than merely a fixed number of leading digits. This establishes neither nonvanishing of the actual specified arithmetic reading nor infinitely many successful study primes; no usual Sha result for a new prime follows. In particular increasing the available truncation precision does not bound the valuation of the resulting actual finite sum from above. Both original goals remain OPEN.

No unreviewed global theorem from Jaswal's manuscript is used, no new computational witness is claimed, no p-dependent numerical table is used as a proof. The proof is uniform in p and in both original d.
