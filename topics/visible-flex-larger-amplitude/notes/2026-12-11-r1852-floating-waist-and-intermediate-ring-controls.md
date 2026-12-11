# Releasing the actual waist and intermediate boundary controls

Use the R1808 polynomial meridian and its $b=.004$ aligned pair in every calculation on this page. The numerical words use $d=2.9430145053315812\,10^{-6}$. The proof in R1852 covers the full certified $d_*$ enclosure of R1808. R1848 records the preceding fixed-rim words and the five protected metric pieces. These calculations retain the full fixed initial metric and the original endpoint material labels.

## Floating intermediate ring

The two previous physical inner-annulus solutions with complete clamped endpoint jets supplied the initial controls. The additional variables are a smooth clock and a relative rotation about $e_y$ and translations in $x,z$ for the moving ring at $x=16/5$. The true ring jets transform along with the ring. It has its original pose and clock at both time endpoints. The free annulus carries its own space–time Cartesian spline. The least-squares residual includes the three material Gram entries on the entire annulus and both true principal curvature bounds. For the curvature derivative the source uses the generalized principal-direction Rayleigh expression of the actual first and second forms. The finite derivative and transpose checks are evaluated on this input.

Original preflight 48750611198 at 6166a63c0d14dee9f6f6bf5813df53e6f899b69e, jobs 149865128925 and 149865129608, returned before either scientific step. The parent ZIP directory already existed. Source 2fe8e24982b22764f11465e99833168154d3aed2 remained unchanged. The checkpoint restoration with a separate target directory was the sole change. Corrected workflow a0744434a8b1b8128553020185aa2c6bb7098a01 at ce193557da19233583ed9cd2dd682cc34778d69f, run 48751482922, completed both original allocations.

| Word | Steps | Job | Maximum Gram error | RMS | Maximum curvature | Minimum weighted support slack |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 24 | 149868065229 | .06647776 | .00889726 | 3.70898 | .3366604 |
| 1 | 32 | 149868065850 | .06957825 | .00784767 | 3.65261 | .3366604 |

The omitted digits are rounded outward in the maximum columns. The Gram, active-curvature and transpose Jacobian calibration errors for word 0 were $1.13\,10^{-10},4.26\,10^{-10},5.61\,10^{-15}$. For word 1 they were $1.60\,10^{-10},7.69\,10^{-10},5.30\,10^{-16}$. The smaller RMS coexists with a large maximum. Neither word attained the requested uniform metric or curvature. Original ZIP artifacts, in word order, are 16502794239 (13308 bytes, SHA256 f69e563905c495a8f791935a2b091be123f7cc33d16487b407e914253a6396bf) and 16504460574 (32635 bytes, SHA256 63633e9eaf2057ad854ea719784f77bf07c83bbb4b1d3dc0bd5041dac7e2ad13).

## Cross-angle chord tests at the same physical interfaces

The distinct distance audit fixed all $64^2$ or $96^2$ ordered angle pairs at the waist and intermediate collar and used true initial material metric coefficients in $3$- or $5$-mode angular trial paths. The $14$- and $22$-step finite path searches compared all physical sampled pose times, and also evaluated the floating clock search specified in the source. Endpoint chords are spatial distances; the lengths of these trial paths are upper bounds for the true intrinsic distances. Negative excess therefore records a finite screen without proving the full intrinsic comparison.

| Word | Original job | Largest sampled chord minus trial length | Angular nodes | Modes | Steps |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0 | 149868114167 | $-.0163906416015$ | 64 | 3 | 14 |
| 1 | 149868113688 | $-.0162483473537$ | 96 | 5 | 22 |

At finer resolution the extremal sampled pair occurred at $t=0$, $q_0=6.021385919380436$, $q_1=5.6286868376817125$. The two quadrature estimates at this pair differed by $2.9\,10^{-15}$. Finer-word maximum excess over the fixed/free clock alternatives was $-.01624834735$ and $-.01626034315$. The original run is 48751496604 at c516523c168238afaf3b75ffbb818df5382857d8, workflow 4f14e496f2f56cb5e9ed33cb9a4a40246e2d432b and producer 613020bd9fe2b46e494b63d33cfdbde92ac2d38e. Original ZIP artifacts are 16503298684 (175349 bytes, SHA256 c711c740a1e69178e68c3f1eb5c4fd74177d6e099b49850a42de05d92ffc11cc) and 16503776108 (536267 bytes, SHA256 0936c39e070f6535e614b5c4a10ff98772df0267795967cdc193315242917d40). The native jobs retained the complete fields and control values.

The exact producers are preserved as source packages in this result's script directory. For each original word, the immutable workflow listed above reconstructs the dependency closure, its exact parent identities and the frozen inputs. The physical calculation ran only in the original native jobs.
