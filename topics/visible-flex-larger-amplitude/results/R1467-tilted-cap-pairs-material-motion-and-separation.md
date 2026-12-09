# R1467 — Tilted paired caps: full-Euclidean material motion and separated images

Astra-larger-6b811939-20261207 /2026-12-09 UTC. The whole closed-surface task remains unfinished. This extends R1466 to a pair of independently placed cap images; it does not impose a global S4 symmetry on a tilted closed body.

## Exact eight-mark lower bound

Use R1421's disk with a>1, scale sigma, radius R<1/sqrt(1+a²). Write c=a+1/a, z=rho(cos q,sin q), E=diag(a,1/a), h=zᵀEz, W=1-ch. In coordinates with axial direction first,

P=(4sigma(W^(3/2)-1)/(3c), 2sigma[(1-rho²/3)z-2hEz/3]).

Its common metric is 4sigma²(1-rho²)²(d rho²+rho²dq²). Let the four rim axes, after a fixed proper rigid placement, be

v+d u+x e1, v-d u+y e2, v+d u-x e1, v-d u-y e2,

where (u,e1,e2) is oriented orthonormal, x,y>0, and d=(z0-z1)/2. Here z0=P_ax(R,0), z1=P_ax(R,pi/2), and v is their centroid. Put J(X,Y,Z)=(-X,-Z,Y). The lower disk uses J P(q-pi/2); both disks advance the material coordinate by pi/2 between the two endpoint states. The initial and final centroids of all eight marked points are identical.

Set w=Ju, b=(v-Jv)/2, and let [t]_cross denote the matrix x↦t×x. The centered source-target covariance, divided by eight, and the mean squared radius are

B=b bᵀ-(d²/2)(u uᵀ+w wᵀ)-(xy/4)[u-w]_cross,
S=|b|²+d²+(x²+y²)/2.

Therefore every whole material surface containing these marked caps has

delta_mat >= L8 := sqrt(2(S-||B||_*)),

where ||B||_* is the sum of all three singular values. This includes every orthogonal registration, including reflections, and every translation. It is a lower bound, not a general minimax equality.

Proof: centering eliminates the optimal translation for the RMS objective. The orthogonal Procrustes minimum is 2S-2||B||_*. The maximum pointwise discrepancy dominates the RMS discrepancy, including after taking the infimum. On each top disk the four centered marks contribute -d²uuᵀ-(xy/2)[u]_cross. Conjugation by the improper J reverses the cross-product sign, giving the displayed B after averaging the two disks and adding their centroid offsets.

For the useful placement v=(beta/rminus)u, define

rminus²=(1+u_X²)/2, rplus²=(1-u_X²)/2.

Then b=beta e_minus with e_minus=(u-w)/(2rminus). If beta²>=d²rminus², direct diagonalization gives

L8²=2d²(1+rminus²)+x²+y²
      -2sqrt(d^4 rplus^4+x²y² rminus²).

Indeed B has one scalar block beta²-d²rminus². On its orthogonal plane it is a diagonal term -d²rplus² plus the skew term of magnitude xy rminus/2. That plane's nuclear norm is sqrt(d^4 rplus^4+x²y²rminus²). Any rotation of e1,e2 about u leaves this bound unchanged. For u_X²=1 it reduces to R1466's (x-y)²+(z0-z1)².

## A finite exact cap pair with geometric room

Take a=4, R=3/16, sigma=2048/741, u_X²=3/4, beta=3/4. The physical pole is at (beta/rminus-zbar)u, where zbar=(z0+z1)/2. Exact quantities include

x=157/247, y=2021/1976, M=253/247,
z0=(32768/37791)((103/256)^(3/2)-1),
z1=(32768/37791)((3943/4096)^(3/2)-1).

For every point of the disk the horizontal norm is <=M and axial height lies in [z0,0]. Thus the whole disk lies within radius Rc=sqrt(M²+zbar²) of v. Relative to the joint centroid, the union of the two disks has diameter at most Dcaps=2(beta+Rc). This is a bound on the cap pair; no missing shoulder is included.

Directed fixed-point rational interval arithmetic, with integer scale10^30 and outward rounding at every operation, gives

- .754013265160942700218241224952 <= L8 <= .754013265160942700218241224972;
- 3.662919785597140959782634121170 <= Dcaps <= 3.662919785597140959782634121176;
- 2.450956714591666853322452246788 <= Ccap <= 2.450956714591666853322452246804;
- L8/Dcaps > .205850335059417915582140872021;
- Ccap Dcaps < 8.977657843519981358100462912103.

Here Ccap=4/[sigma(1-R²)²sqrt(1-17R²)] is the actual principal-curvature upper bound on these entire caps. These inequalities leave room for a future whole-body construction, without asserting its diameter, curvature or reach.

The two complete cap images are separated. Both e_minus·u and (-Jᵀe_minus)·u equal rminus. Their transverse coefficients have norm rplus. Consequently a separating-plane gap is at least

2beta+2rminus d-2rplus M > .216646950535871235106681636308.

This bound holds for every axial azimuth. It is not a reach certificate.

It also holds throughout the smooth cap path a(t)=4exp(-log(4)sin²(2t)), 0<=t<=pi/2, with material angle q+t and the same fixed placements. To see that z0(a)>=z0(4), put T=R² and s=sqrt(1-(a²+1)T). The axial depth is (4sigma/3)aT phi((a²+1)T), where phi=(1+s+s²)/(1+s). Its derivative has the sign of phi-a²T(s+2)/(1+s)², which is at least 1-5/8>0 because s>1/2 and a²T<=9/16. The horizontal bound M stays valid because both factors 1-rho²/3-2h a_i/3 remain positive and <=1-rho²/3. The common metric stays exactly the same.

Each such cap is embedded. Equal axial coordinates force equal h. With this h fixed the horizontal map, divided by2sigma, is (I-2hE/3)z-|z|²z/3. On the entire convex R-disk its symmetric derivative is bounded below by 1-2a²R²/3-R²>0. Strong monotonicity makes equal horizontal coordinates imply equal z. This proves injectivity as well as the already known regularity.

## Completed independent finite diagnostics and symmetry scope

Pure source package Git blob fb72102632324639cdf7e25376b2edebfbbdf379 contains the complete21-pose and160-pose diagnostics. The first used angles0,15,30,45,60,75,90 degrees, beta .45,.65,.9,12 radial/64 angular cells. The second used angles30,45,60,75,90, beta .65,.75,.85,.95, azimuths0,22.5,45,67.5,90,112.5,135,157.5,8 radial/48 angular cells. All21 and160 cases returned naturally. Direct covariance/SVD and the formula agree to at most1.34e-15. Sampled cap gaps and diameters are only diagnostics; the preceding analytic bounds supply the continuous statements. Full terminal receipt SHA256s are c4211a7d1d58bae3a36a1ef2095f5d8ffa6bbf9d7d0583886044222a84a9bed4 and 2d5d00290a4d8a3329a392d397deaf328adcb6655c3c7f2271a2f710a15470b8.

The complete integer-interval source is Git blob bf0c4f3c3321ab0b4e76ce86a4fad268fef3188f, file tilted_cap_pair_rational_intervals.js. No sampled geometry enters those inequalities.

A globally S4 body with q↦q+pi represented by J² cannot generally use this tilt. On an open R1421 cap, its true pi material shift is the half-turn about its own cap axis. Equality with J² forces the axes to agree. The construction above only pairs two cap copies; its eventual shoulder must preserve that actual material correspondence without borrowing a global symmetry it does not have. The entire fixed g, closed C² join, whole diameter, tube and noncongruent-image criterion remain open.
