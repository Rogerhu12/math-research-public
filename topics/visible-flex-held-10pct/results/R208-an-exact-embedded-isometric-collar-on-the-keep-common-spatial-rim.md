# R208. An embedded exact isometric collar on the normalized keep spatial rim

**已证明。**

Use the common terminal position of the R205 keep shoulder and cap, whose array SHAs begin c434b384 and 3fc5c41a. It is the degree-176 Cartesian trigonometric polynomial $\Gamma(\psi)$ with the raw signed binary64 words interpreted as exact reals. Its planar coordinates have odd cosine and odd sine modes, respectively, and its vertical coordinate has a mean and even cosines. Use the fixed keep cap metric c9ab1417, source field 7e6ea4c0, complete geometry 80c24803 and the signed radius $R$ and terminal background slope $W$. Put $E=1+w^2,\ E_0=1+W^2$.

Define $\mu=(2\pi)^{-1}\int_0^{2\pi}|\Gamma'(\psi)|\,d\psi,\ \theta=\mu^{-1}\int_0^\psi|\Gamma'(u)|\,du,\ \lambda=R/\mu$. Center at the raw Fourier mean $O$, and prescribe $C=O+\lambda(\Gamma-O)$ as a function of $\theta$. Let $T,N,B$ be the right-handed Frenet frame of the unscaled curve and $\kappa,\tau$ its original curvature and torsion. At $r=R$ prescribe
$$
 V=aN+bB,\qquad a=-1/(\mu\kappa),\qquad b=-\sqrt{E_0-a^2}.
$$
The uniform scale, the new material angle and the signed transverse field define the exact corrected boundary datum.

There exists an embedded, real analytic, periodic isometry $X$ of the entire material annulus
$$
 R\exp(-1/1024000)\le r\le R,\qquad \theta\bmod 2\pi,\qquad g=E(r)\,dr^2+r^2d\theta^2.
$$
Its material width exceeds $2.88085656\,10^{-7}$. Its **complete Euclidean two-jet** at the outer circle is
$$
 X=C,\quad X_r=V,\quad X_\theta=C_\theta,\quad
 X_{r\theta}=V_\theta,\quad X_{\theta\theta}=C_{\theta\theta},\quad X_{rr}=m_0^2\nu/(Rn_0),
$$
with the signed normal and fields below. This gives the cap-side isometry at the common prescribed spatial jet. Extension over the rest of the cap, exact realization on the shoulder's own metric and a flexible closed family require additional work.

## Original Gauss–Codazzi system

Put $\nu=(V\times T)/\sqrt{E_0}=(bN-aB)/\sqrt{E_0}$ at the rim and $II_{ij}=X_{ij}\cdot\nu$. Introduce the dimensionless fields $n=II_{\theta\theta}/r,\ m=II_{r\theta}$, and $x=\log(r/R),\ q=rE_r/(2E)$. The nonzero Christoffel symbols up to symmetry are $\Gamma^r_{rr}=E_r/(2E),\ \Gamma^\theta_{r\theta}=1/r,\ \Gamma^r_{\theta\theta}=-r/E$. The intrinsic Gaussian curvature times the metric determinant is $q$. Gauss gives $rII_{rr}=(m^2+q)/n$. Substitution into $\nabla_r II_{\theta\theta}=\nabla_\theta II_{r\theta}$ and $\nabla_r II_{\theta r}=\nabla_\theta II_{rr}$ gives
$$
 n_x=c\,m_\psi+(m^2+q)/(En),\qquad
 m_x=c[2m m_\psi/n-(m^2+q)n_\psi/n^2]+(q-1)m,\qquad c=d\psi/d\theta=\mu/\sqrt P.
$$
Propagation below uses analytic angular functions irrespective of the sign of the Gaussian curvature.

For the unscaled curve put $P=\Gamma'\cdot\Gamma'$, $h=\Gamma'\times\Gamma''$, $H=h\cdot h$, $J=h\cdot\Gamma'''$, and $Q=E_0\mu^2 H-P^3$. Primes mean raw $\psi$-derivatives. The Frenet identities give $\kappa=\sqrt H/P^{3/2}$, $\tau=J/H$, $C_\theta=RT$, $T_\theta=\mu\kappa N$. Hence $n_0=\mu\kappa b/\sqrt{E_0}$. Differentiating $a^2+b^2=E_0$ gives $m_0=V_\theta\cdot\nu=\sqrt{E_0}(a_\theta/b-\mu\tau)$. Substitution gives the complete initial fields
$$
 n_0=-\frac{\sqrt Q}{\sqrt{E_0}\,P^{3/2}},\qquad
 m_0=\sqrt{E_0}\mu\left[\frac{3P'H-PH'}{2H\sqrt Q}-\frac{J}{H}\right].
$$
The real-domain program arc_port_domain.py and its signed 1,024-quarter-interval receipt 71955e01 prove $E_0\mu^2\kappa^2-1>.0019940556$ on the entire real circle, $.2949997287<\mu<.2950002828$ and $|\Gamma'|>.29499963$. These fix the nonvanishing positive radicals on the real axis and the stated negative transverse branch.

## A concrete analytic neighborhood

Finite Laurent arithmetic in keep_rim_laurent.py uses integer convolution and common positive integer denominators. For $f=\sum f_ke^{ik\psi}$ and $\sigma=1/32$ put $L_s(f)=\sum(|\Re f_k|+|\Im f_k|)w_k$ and use $w_k-1$ for $D_s(f)$, where $w_k\ge(1-\sigma)^{-|k|}\ge e^{\sigma |k|}$ is rounded upward at each multiplication. These bound $|f(\psi)|$ and $|f(\psi)-f(\Re\psi)|$ on the closed strip. To enclose $Q$, calculate the midpoint and half-width of the squared interval for $\mu$. Apply $D_s$ to $E_0\,\mathrm{mid}(\mu^2)H-P^3$ and add $E_0\,\mathrm{rad}(\mu^2)D_s(H)$. The same enclosure with $w_k$ bounds $Q,Q'$ in modulus. Real lower bounds follow from the speed, $H=P^3\kappa^2$, and $Q=P^3(E_0\mu^2\kappa^2-1)$. The resulting complex bounds are
$$
 \Re P>.0870247,\qquad \Re H>.0075560,\qquad \Re Q>1.1879576\,10^{-6}.
$$
They give holomorphic radicals on the whole strip. Substitution and differentiation give
$$
 .04236898<|n_0|<.086066,\quad |m_0|<.133173,\quad
 |n'_0|<.149639,\quad |m'_0|<.455333,\quad |c|<1.000003.
$$
For instance if $A=3P'H-PH'$, the modulus of the derivative of $A/(2H\sqrt Q)$ is at most $(|A'|+|A|(|H'|/|H|+|Q'|/(2|Q|)))/(2|H|\sqrt{|Q|})$. The executable checks every term, with outward rational endpoints on a $10^{-30}$ scale.

All thirteen actual keep macro windows end below $R(1-1/1000)$. The regular cap formula on this larger radial disc is $w=(15W/8)e^x f(e^{2x}),\ f(s)=1-2s/3+s^2/5,\ w_x/w=(1-e^{2x})^2/f(e^{2x})$. Thus $q(0)=E_r(R)=0$. On $|x|\le1/1000$ put $\eta=.002/(1-.002)$, so $|e^{2x}-1|\le\eta$, and use $8/15-4\eta/15-\eta^2/5\le |f|\le8/15+4\eta/15+\eta^2/5$. This gives $|w|<.064080,\ |1/E|\le1/(1-.064080^2),\ |q|<3.108\,10^{-8}$.

Take $T_*=1/2000,\ B_*=1/128,\ |x|\le T_*,\ |\psi-\psi_0|\le\sigma$. Allow the two complex fields to depart independently from their initial functions by $B_*$, and their first $\psi$-derivatives by $B_*/\sigma$. In each Codazzi right side use $|n|\ge\inf |n_0|-B_*$, the displayed upper bounds plus the corresponding departures, and the actual metric bounds. Each right side times $T_*/B_*$ is bounded by .803096. Subtracting the full initial functions and normalizing the two independent variables by $T_*,\sigma$ and the field increments by $B_*$ puts the system under the six-variable analytic-polydisc lemma proved in R206. Its positive-coefficient majorant gives a unique analytic germ on $|\psi-\psi_0|/\sigma+64|x|/T_*<1/4$, with normalized field increments bounded by $1/128$. Uniqueness on overlaps, reflection, and the periodic initial functions give a real periodic solution over the closed $|x|\le T_*/512,\ |\Im\psi|\le1/512$. The angle change has a local analytic inverse at each real material angle since $\sqrt P/\mu>0$. The strip is in the raw coordinate $\psi$. In particular $n$ never vanishes. The two shape fields have convergent real-circle Fourier truncations with coefficient decay $O(e^{-|k|/512})$, also giving convergence after any fixed number of angular derivatives. This concerns the Fourier series of the constructed exact solution.

## Realization of the spatial jet and embedding on the entire stated width

At $R$, $C_{\theta\theta}=R\mu\kappa N$ has tangent component $-RV/E_0$, since $\mu\kappa a=-1$, and normal component $Rn_0\nu$. The tangent component of $V_\theta$ is $T$, by $V\cdot T=0$ and $|V|^2=E_0$, and its normal component is $m_0\nu$. Consequently the prescribed closed frame satisfies all angular Gauss–Weingarten equations at the rim. Integrate the radial Gauss–Weingarten frame equations and $X_r$ from these vectors and position. Their flatness identities are exactly Gauss and the two Codazzi equations verified above. The mismatch in the angular frame equations thus satisfies a homogeneous linear radial equation with zero initial value. The same compatibility, differentiating the radial position integral, gives $X_\theta=rT$. The frame products satisfy the metric identities by uniqueness of the radial ordinary differential equations. Radial data and coefficients are all periodic, so the position and frame are single valued. Finally $X_{rr}=(E_r/2E)V+II_{rr}\nu=m_0^2\nu/(Rn_0)$ at $R$.

Let $e=(\cos\psi,\sin\psi)$ and let a subscript $h$ denote horizontal projection. At the raw rim, bound the three-dimensional errors $\Gamma^{(j)}-(Re)^{(j)}$, $j=1,2$, by their coordinate Fourier absolute sums $e_j$, identifying horizontal vectors with three-dimensional ones having zero vertical component. Then $|h-R^2e_z|\le d=R(e_1+e_2)+e_1e_2$, so $B_z\ge(R^2-d)/(R^2+d)>.87$. The real-domain bounds give $|b|<.085$ and $-a=\sqrt{E_0/(1+(E_0\mu^2\kappa^2-1))}$. Hence $\nu_z\ge((-a)B_z-.085)/\sqrt{E_0}$. Horizontal raw coefficient sums, the speed bounds, and the uniform scale bound $C_h-Re$ and $T_h-e'$ at the rim.

As $x$ varies at fixed material angle, the frame equations give $T_x=m\nu,\ |\nu_x|\le|m|+|m^2+q|/(|n|\sqrt E)$; also $|X_r|=\sqrt E$. Applying the proved bounds over the entire interval gives
$$
 |X_h-Re|<.001,\qquad |T_h-e'|<.003,\qquad \nu_z>.77.
$$
Every horizontal angular slice has strictly increasing polar angle, because $\det(X_h,T_h)>0$, and winding one by its distance from $Re$. At fixed planar polar angle, the horizontal radius increases strictly with $r$: its radial derivative has the sign of $\det((X_r)_h,(X_\theta)_h)=r\sqrt E\,\nu_z>0$. The star-shaped angular curves for distinct radii are disjoint. The horizontal projection is injective, so the compact annulus is embedded.

Use keep_codazzi_collar.py and keep_rim_laurent.py with the signed raw-rim.json (ddd20b9f), arc-port-domain.json (71955e01), original shoulder/cap NPZs, and signed complete keep geometry. The flags are --rim, --domain, --shoulder, --cap, --geometry and --out. The construction evaluates the exact arclength and Frenet formulas; the sampled fit in arc-port-jet.npz is unnecessary.

## Source and exact input regeneration

- [`keep_codazzi_collar.py`](../scripts/resume_980f70e5/keep_codazzi_collar.py): SHA-256 `78cfa9b80af0642711276f2d53e8c492cbe3cef16dbb5d48d987eef450f40fad`.
- [`keep_rim_laurent.py`](../scripts/resume_980f70e5/keep_rim_laurent.py): SHA-256 `d0bc4a698495563e02bd69a746592e4ef5b9472a7f6f0ab6db3b8c29c0a1fb82`.
- [`raw_rim_coefficients.py`](../scripts/resume_980f70e5/raw_rim_coefficients.py): SHA-256 `2593cff4b6543f24abd9dcd8cde89e2a03017bc37819ff5b250a17b927050cec`.
- [`arc_port_domain.py`](../scripts/resume_980f70e5/arc_port_domain.py): SHA-256 `4083aae48f42fded4cf2c8a890ac5c118094855c633a1d6a0f7a525645976bab`.

The generated `keep-codazzi-collar.json` SHA-256 is `196f47ce36c4c91b097d6c8459471c0e047a9b2be061d200b6fcde759b6d0b39`. The finite raw rim and real-domain certificates are regenerated; only their identities, the scripts and parameters are recorded. The full raw-rim and real-domain SHA-256 values are `ddd20b9ffa6c0ee9a266bb3f171a96097f0959af451ee129bf86ade1a553b0c3` and `71955e018a20256d7251b69a7e8bc0aea9114badf81794e2557c28c465737dd2`. With the same R205 fields and original keep data, run:

```bash
S=topics/visible-flex-held-10pct/scripts
P="$S/resume_980f70e5"
export PYTHONPATH="$P:$S:$S/resume_a1252693/geometry:$S/resume_a1252693/twofold"
python "$P/raw_rim_coefficients.py" "$SHOULDER" "$CAP" "$FIELD" "$OUTPUT/raw-rim.json"
python "$P/arc_port_domain.py" --shoulder "$SHOULDER" --cap "$CAP" \
  --field "$FIELD" --out "$OUTPUT/arc-port-domain.json"
python "$P/keep_codazzi_collar.py" --rim "$OUTPUT/raw-rim.json" \
  --domain "$OUTPUT/arc-port-domain.json" --shoulder "$SHOULDER" --cap "$CAP" \
  --geometry "$GEOMETRY" --out "$OUTPUT/keep-codazzi-collar.json"
```
