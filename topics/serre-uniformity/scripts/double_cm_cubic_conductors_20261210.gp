\\ Exact same-variable test for two CM conductors over Q(sqrt(-3)).
\\ Run with gp -q -f, setting SERRE_P and SERRE_A. This diagnostic uses h=1.
default(parisizemax, 2500000000);

signed_cm_polynomial(a, c, p) = {
  my(discriminant = -3*c^2, class_polynomial, class_number, factors);
  my(orbit_polynomial = 0, candidates = 0, signed_polynomial = 0);
  class_polynomial = polclass(discriminant);
  class_number = poldegree(class_polynomial);
  factors = factor(subst(class_polynomial, 'x, a*'x^3));
  if(matsize(factors)[1] != 2, error("unexpected number of CM factors"));
  for(row = 1, matsize(factors)[1],
    if(factors[row, 2] != 1, error("repeated CM factor"));
    if(poldegree(factors[row, 1]) == class_number,
      candidates++;
      orbit_polynomial = factors[row, 1];
    ,
      if(poldegree(factors[row, 1]) != 2*class_number,
        error("unexpected conjugate orbit degree")
      )
    )
  );
  if(candidates != 1, error("CM orbit is not unique"));
  if(pollead(orbit_polynomial) % p == 0, error("nonunit leading coefficient"));
  for(i = 0, class_number,
    if(i % 3 != 0,
      signed_polynomial += (if(i % 3 == 1, 1, -1) * polcoef(orbit_polynomial,i) % p^2)*'x^i
    )
  );
  return(signed_polynomial)
};

supersingular_j(j, p) = {
  my(k, A, B);
  if(j % p == 0, return(p % 3 == 2));
  if((j - 1728) % p == 0, return(p % 4 == 3));
  k = lift(Mod(j, p) / (1728 - j));
  A = 3*k;
  B = 2*k;
  return(sum(xcoord=0,p-1,kronecker(xcoord^3 + A*xcoord + B,p)) == 0)
};

check_conductors(p, a) = {
  my(low, high, low_derivative, surviving = List(), removed = List());
  my(j, v0, slope, digit, lifted_t, hbase);
  if(!isprime(p) || p <= 37 || p % 3 != 1, error("invalid coefficient prime"));
  if(a != 2 && a != 3, error("unexpected cubic class"));
  hbase = if(a == 2, 30, -160);
  if(polclass(-3*a^2) != 'x - a*hbase^3, error("base CM invariant mismatch"));
  low = signed_cm_polynomial(a, a*p, p);
  high = signed_cm_polynomial(a, 4*a*p, p);
  low_derivative = deriv(low);
  for(t=0,p-1,
    j = (a*t^3) % p;
    if(!supersingular_j(j, p), next);
    v0 = subst(low, 'x, Mod(t, p^2));
    if(lift(v0) % p != 0, error("low conductor failed modulo p"));
    if(lift(subst(high, 'x, Mod(t,p))) != 0, error("upper conductor failed modulo p"));
    slope = subst(low_derivative, 'x, Mod(t,p));
    if(slope == 0, error("low conductor derivative vanished"));
    digit = lift(-Mod(lift(v0)/p,p) / slope);
    lifted_t = t + digit*p;
    if(subst(low, 'x, Mod(lifted_t,p^2)) != 0, error("failed Hensel lift"));
    if(subst(high, 'x, Mod(lifted_t,p^2)) == 0,
      listput(surviving, [t,digit]),
      listput(removed, t)
    )
  );
  print("p=",p," a=",a," excluded_t_mod_p=",Vec(removed)," compatible_t_and_digit=",Vec(surviving))
};

run_checks() = {
  check_conductors(eval(getenv("SERRE_P")), eval(getenv("SERRE_A")))
};
iferr(run_checks(), failure, print("ERROR: ", failure); quit(1));
quit(0);


