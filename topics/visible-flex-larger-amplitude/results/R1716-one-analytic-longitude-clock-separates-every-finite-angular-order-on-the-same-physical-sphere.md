# One analytic longitude clock separates every finite angular order on the same physical sphere

**Status: proved within the stated projected-metric scope.**

Fix one smooth two-mode physical sphere from [R1695](R1695-no-common-distributional-stress-and-the-complete-low-angular-response-of-the-two-mode-sphere.md), including its finite-amplitude movie, genuine nonzero high bending coefficient, material labels and common exact metric of the two opposite endpoints. Its higher resonance $m$ is now fixed once and for all. There is a single smooth material diffeomorphism $\Phi$, real analytic in longitude, arbitrarily close to the identity in any prescribed finite smooth norm, with the following properties.

* At every phase of this reparametrized physical movie and for every finite $N$, the derivative of all three metric entries after projection to material longitude orders $|k|\le N$ has no nonzero distributional annihilator on the closed sphere. In particular every finite family of independent scalar measurements on these projected tensors is onto.
* On a fixed compact middle cylinder containing a real open subinterval where $Qa_m'h_m'\ne0$, every sufficiently small smooth compactly supported change to these three entire projected entries is attained exactly by an actual compactly supported change of physical position. The meridian dependence is unrestricted. The correction can vary smoothly with the phase. Its local neighborhood and estimates can depend on $N$.
* The same $\Phi$ and the same reference positions work for all $N$. The projected right inverse for each $N$ is selected separately. The original full material-discrepancy witness, image discrepancy, reach and equality of the two endpoint metrics are invariant under this common fixed reparametrization.

## A single physical longitude change

Use $x,q$ for the signed meridian and longitude off the two poles. Choose a fixed strictly positive smooth function $\eta(x)<1$ on this cylinder, equal to a small $\epsilon>0$ on a neighborhood of the chosen compact middle cylinder. On a smooth material polar chart $w=s e^{iq}$ near either pole, take $\eta=\epsilon s$, with a smooth positive interpolation away from both the middle cylinder and the poles. Then
$$
\Phi(x,q)=(x,\varphi(x,q)),\qquad \varphi(x,q)=q+\eta(x)\sin q.
$$
It is orientation preserving since $\varphi_q=1+\eta\cos q>0$. In a polar chart it is $w\mapsto e^{i\epsilon\operatorname{Im} w}w$ and is smooth with derivative the identity at the pole. The same cutoff profile scaled by $\epsilon\downarrow0$ gives the asserted closeness in any fixed norm. Every position and every material tensor is reparametrized by the very same $\Phi$, independent of phase and of $N$. The finite angular projections below are taken in this fixed new material clock. They pair against contravariant tensor densities bandlimited under rotation of its longitude.

## Separation of the physical harmonics

For $z=e^{iq}$ and a nonzero real $\eta$, the functions
$$
E_n(z)=\exp\big(n\eta(z-z^{-1})/2\big),\qquad n\in S,
$$
for any finite set $S$ of distinct integers are linearly independent over the complex Laurent polynomials. An identity $\sum_n E_n P_n=0$ on the unit circle extends holomorphically to $\mathbb C\setminus\{0\}$. Along the positive real axis tending to infinity divide by the largest exponential for $\eta>0$ (the smallest for $\eta<0$). If its Laurent polynomial were nonzero, its leading power could not be canceled by exponentially decaying multiples of finitely many Laurent polynomials. Its coefficient therefore vanishes; repeat for the remaining finite set. In particular the finite list $z^k E_n$ for distinct pairs $(n,k)$ is linearly independent. Its Hermitian angular Gram matrix is positive definite and varies smoothly with $\eta\ne0$.

On the open material cylinder write the equilibrium operator of a tensor density $T=(U,V,H)$ as
$$
D_T f=\partial_x(Uf_x+Vf_q)+\partial_q(Vf_x+Hf_q).
$$
Suppose the three entries of $T$ have angular order at most $N$, with arbitrary meridian distributions, and $D_T(f\circ\Phi)=0$. For each Cartesian coordinate the unreparametrized finite physical two-mode position has a finite sum of actual modes $v_n(x)e^{inq}$. The reparametrized term is $v_n z^n E_n$. Each of its first and second $x,q$ derivatives is $z^n E_n$ times a Laurent polynomial of angular order at most two, with smooth meridian coefficients. Expanding the product rule in $D_T$, each coordinate equation thus has the form
$$
\sum_{n\in S}z^n E_n P_n(x,z)=0,
$$
where the angular order of each $P_n$ is at most $N+2$ and its coefficients are meridian distributions. On every compact interior meridian subinterval the preceding finite Gram matrix and its inverse are smooth functions of $x$, since $\eta(x)>0$. Multiplication by the angular dual functions, followed by integration in $q$, recovers every meridian distributional coefficient. In this step all $x$ derivatives are already included in the $P_n$. Hence each individual physical harmonic satisfies $D_T(v_n e^{in\varphi})=0$.

Push the tensor **density** forward by $\Phi$, calling it $T_0$. The weak divergence identity for scalar functions is coordinate invariant: its pairing against a scalar test $\zeta$ is $-\langle T, d\zeta\otimes df\rangle$. Thus in the original clock $D_{T_0}(v_n e^{inq})=0$ for each of the separated physical harmonics, and $D_{T_0}f=0$ for the complete position. The transformed $T_0$ need not be bandlimited. Use $f_1+i f_2$ for the horizontal coordinate. The two nonzero high horizontal coefficients are constant multiples of $a_m=r h_m$ at orders $m+1,1-m$; the real vertical coordinate has $b_m=(u h_m-h_m'/m^2)/L$ at orders $\pm m$. All constant phase factors are nonzero at every phase. Reality gives, as in (5) of R1695,
$$
D_{T_0}(a_m e^{i(m+1)q})
=D_{T_0}(a_m e^{i(m-1)q})
=D_{T_0}(b_m e^{imq})=0 .
$$
The subsequent meridian proof in R1695 assumes no bound on angular orders once these three equations hold. In particular the identities $a_m'b_m-a_mb_m'=-a_m'h_m'/(Lm^2)$ and $a_m''b_m'-a_m'b_m''=Q(a_m')^2/(Lr)$ give zero stress on the stated open subinterval. The two transport constants, the simple-node argument and the full equation $\partial_x(U_0f_x)=0$ propagate zero throughout the connected cylinder. This applies locally on any interval containing the good subinterval as well. Strict ellipticity near either pole of the actual smooth physical surface excludes a distribution supported only at that pole, by the intrinsic divergence and normal-contraction system of R1695. It follows $T_0=T=0$. Density on the closed sphere and surjectivity for independent finite observations follow by continuous duality.

## Exact nonlinear projected rows on the middle cylinder

Here $\eta=\epsilon$ is constant. Define a fixed real finite-dimensional angular space $E$ for ambient variations by taking the real and imaginary parts of the functions $z^{n+k}E_n(z)$, for all physical Cartesian frequencies $n$ in the complete position and $|k|\le N+2$, in each Cartesian component. Linear dependences in a real presentation can be removed by choosing any basis. For actual compactly supported $E$-valued meridian variations the annihilator equation tested against these variations implies the *full* equation $D_T(f\circ\Phi)=0$: the residual already belongs to the angular span $E$ with distributional meridian coefficients. Consequently the compact-support annihilator on this cylinder is zero.

For clarity write $\tilde f=f\circ\Phi$. The radial velocity map is
$$
K Z=\big(2P_N(\tilde f_x\cdot Z),\,P_N(\tilde f_q\cdot Z),\,2P_N(\tilde f_q\cdot Z_q)\big).
$$
Annihilation on $E$ yields the complete vector identity $2\alpha\tilde f_x+(\beta-2\gamma_q)\tilde f_q-2\gamma\tilde f_{qq}=0$, since this vector is also in $E$. The normal component is $\gamma\,\widetilde{\mathrm{II}}_{qq}=0$. At each latitude $\widetilde{\mathrm{II}}_{qq}=\varphi_q^2\,\mathrm{II}_{qq}(x,\varphi)$ is nonzero on some open arc by the actual endpoint or phase expression in R1712. Hence the polynomial $\gamma=0$; immersion gives $\alpha=\beta=0$. The velocity matrix is therefore onto throughout the interval.

These are exactly the two rank inputs of [R1712](R1712-a-nonlinear-right-inverse-for-the-complete-low-angular-metric-on-a-physical-middle-cylinder.md). All of its radial ordinary differential equations and endpoint control proof apply with this $E$. They use angular differentiation and integration of its fixed smooth basis but do not require it to be closed under $\partial_q$. In particular the nonlinear rows are evaluated on the actual sum $\tilde f+Z$, including every quadratic term, before projecting the three entries. The finite end controls make $Z$ vanish on open neighborhoods of both ends. The resulting physical surface is the original closed embedding elsewhere. The phase can vary smoothly, using a finite spanning union of controls on the compact phase set.

The separation step has a concrete conditioning cost. For any two distinct physical frequencies $n,j$, on the longitude circle the ratio $E_n/E_j=e^{i(n-j)\epsilon\sin q}$ differs from its degree-$M$ exponential Taylor polynomial by at most $e^A A^{M+1}/(M+1)!$, where $A=|n-j|\epsilon$. This Taylor polynomial is an angular polynomial of order at most $M$. After allowing the fixed shifts by $n$ and $j$, the two corresponding blocks therefore have a coefficient vector of norm at least one whose angular function has at most this uniform norm. In the usual normalized Fourier coefficient norm the smallest singular value of this particular separation matrix is at most that bound, with $M=N-O(m)$. The proof by separation alone cannot give a polynomially bounded inverse in $N$. This estimate concerns the specific algebraic separator; a different inverse for the physical metric derivative can have different estimates. The local nonlinear result at every fixed $N$ neither constructs one correction valid for every $N$ nor places the macroscopic physical metric discrepancy inside every local neighborhood. Controlling the complementary angular orders and preserving the quantitative geometry along the required common-metric stroke remain open.
