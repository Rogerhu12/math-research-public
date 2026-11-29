# distutils: libraries = flint
# cython: language_level=3
"""Exact original boundary convolutions and products, with no scalar projection."""
import os
if (os.environ.get("GITHUB_ACTIONS") != "true" or
        os.environ.get("GITHUB_REPOSITORY") != "Rogerhu12/math-research-public"):
    raise SystemExit("Mathematical execution is restricted to the named public Actions.")

from libc.stdlib cimport malloc, free
from sage.all import matrix, vector

cdef extern from "flint/nmod_poly.h":
    ctypedef struct nmod_poly_struct:
        pass
    void nmod_poly_init(nmod_poly_struct *, unsigned long)
    void nmod_poly_clear(nmod_poly_struct *)
    void nmod_poly_zero(nmod_poly_struct *)
    void nmod_poly_set(nmod_poly_struct *, const nmod_poly_struct *)
    void nmod_poly_set_coeff_ui(nmod_poly_struct *, long, unsigned long)
    unsigned long nmod_poly_get_coeff_ui(const nmod_poly_struct *, long)
    long nmod_poly_degree(const nmod_poly_struct *)
    int nmod_poly_is_zero(const nmod_poly_struct *)
    void nmod_poly_mul(nmod_poly_struct *, const nmod_poly_struct *, const nmod_poly_struct *)
    void nmod_poly_add(nmod_poly_struct *, const nmod_poly_struct *, const nmod_poly_struct *)
    void nmod_poly_sub(nmod_poly_struct *, const nmod_poly_struct *, const nmod_poly_struct *)
    void nmod_poly_scalar_mul_nmod(nmod_poly_struct *, const nmod_poly_struct *, unsigned long)
    void nmod_poly_shift_right(nmod_poly_struct *, const nmod_poly_struct *, long)

cdef long full_degree(const nmod_poly_struct *a, const nmod_poly_struct *b):
    cdef long da=nmod_poly_degree(a), db=nmod_poly_degree(b)
    return da if da >= db else db

cdef bint full_zero(const nmod_poly_struct *a, const nmod_poly_struct *b):
    return nmod_poly_is_zero(a) and nmod_poly_is_zero(b)

cdef void multiply(nmod_poly_struct *c0, nmod_poly_struct *c1,
                   const nmod_poly_struct *a0, const nmod_poly_struct *a1,
                   const nmod_poly_struct *b0, const nmod_poly_struct *b1,
                   long degree, unsigned long u, unsigned long v,
                   nmod_poly_struct *s) noexcept:
    if degree == 1:
        nmod_poly_mul(c0,a0,b0)
        nmod_poly_zero(c1)
        return
    nmod_poly_mul(s,a0,b0)
    nmod_poly_mul(s+1,a1,b1)
    nmod_poly_add(s+2,a0,a1)
    nmod_poly_add(s+3,b0,b1)
    nmod_poly_mul(s+2,s+2,s+3)
    nmod_poly_sub(s+2,s+2,s)
    nmod_poly_sub(s+2,s+2,s+1)
    nmod_poly_scalar_mul_nmod(s+3,s+1,u)
    nmod_poly_add(c0,s,s+3)
    nmod_poly_scalar_mul_nmod(s+3,s+1,v)
    nmod_poly_add(c1,s+2,s+3)

cdef class PolynomialStore:
    cdef nmod_poly_struct *entry
    cdef long initialized, count, nr, nc, degree
    cdef unsigned long p, u, v
    cdef object ring, field, generator

    def __cinit__(self, ring=None, values=None, long rows=0, long columns=0):
        cdef long i,j,e,at
        cdef object scalar, coords, modulus
        self.entry=NULL
        self.initialized=0
        self.count=0
        self.nr=0
        self.nc=0
        self.u=0
        self.v=0
        if ring is None:
            return
        self.ring=ring
        self.field=ring.base_ring()
        self.degree=int(self.field.degree())
        prime=int(self.field.characteristic())
        if self.degree not in (1,2) or prime<3 or prime>=2**31:
            raise ValueError("Expected the complete original prime or quadratic field.")
        if int(self.field.cardinality()) != prime**self.degree:
            raise ValueError("Invalid full original coefficient field.")
        self.p=prime
        self.generator=self.field.gen() if self.degree == 2 else self.field.zero()
        if self.degree == 2:
            modulus=self.field.modulus()
            if modulus.degree()!=2 or modulus[2]!=1:
                raise ValueError("The actual quadratic generator is not monic.")
            self.u=int(-modulus[0]) % prime
            self.v=int(-modulus[1]) % prime
            if self.generator**2 != self.field(self.u)+self.field(self.v)*self.generator:
                raise ArithmeticError("The actual quadratic generator failed its relation.")
        if values is not None:
            if values.base_ring() is not ring:
                raise ValueError("Different actual coefficient rings.")
            rows=int(values.nrows())
            columns=int(values.ncols())
        if rows<0 or columns<0:
            raise ValueError("Negative complete matrix dimensions.")
        self.nr,self.nc=rows,columns
        self.count=2*rows*columns
        if self.count:
            self.entry=<nmod_poly_struct *>malloc(self.count*sizeof(nmod_poly_struct))
            if self.entry==NULL:
                raise MemoryError()
        for at in range(self.count):
            nmod_poly_init(self.entry+at,self.p)
            self.initialized+=1
        if values is not None:
            for i in range(rows):
                for j in range(columns):
                    at=2*(i*columns+j)
                    for e,scalar in enumerate(values[i,j].list()):
                        if self.degree == 1:
                            a=int(scalar)
                            b=0
                        else:
                            coords=scalar.polynomial().list()
                            if len(coords)>2:
                                raise ValueError("Coefficient left its actual quadratic field.")
                            a=int(coords[0]) if coords else 0
                            b=int(coords[1]) if len(coords)>1 else 0
                        if not (0<=a<prime and 0<=b<prime):
                            raise ValueError("Noncanonical prime coordinates.")
                        if self.field(a)+self.field(b)*self.generator != scalar:
                            raise ArithmeticError("The complete input coefficient did not return.")
                        nmod_poly_set_coeff_ui(self.entry+at,e,a)
                        nmod_poly_set_coeff_ui(self.entry+at+1,e,b)

    def __dealloc__(self):
        cdef long at
        if self.entry!=NULL:
            for at in range(self.initialized):
                nmod_poly_clear(self.entry+at)
            free(self.entry)
            self.entry=NULL

    cdef void compatible(self, PolynomialStore other) except *:
        if (self.ring is not other.ring or self.degree!=other.degree or
                self.p!=other.p or self.u!=other.u or self.v!=other.v):
            raise ValueError("Different original polynomial fields.")

    cdef object row_value(self):
        cdef long j,e,at,d
        if self.nr!=1:
            raise ValueError("Expected one complete row.")
        values=[]
        for j in range(self.nc):
            at=2*j
            d=full_degree(self.entry+at,self.entry+at+1)
            values.append(self.ring([
                self.field(nmod_poly_get_coeff_ui(self.entry+at,e))+
                self.field(nmod_poly_get_coeff_ui(self.entry+at+1,e))*self.generator
                for e in range(d+1)]))
        return vector(self.ring,values)

def whole_row_product(row, PolynomialStore right):
    cdef PolynomialStore left, out
    cdef long k,j,ia,ib,io,h
    cdef nmod_poly_struct scratch[6]
    if row.base_ring() is not right.ring or len(row)!=right.nr:
        raise ValueError("Wrong actual full row in original-domain product.")
    left=PolynomialStore(right.ring,matrix(right.ring,[row]))
    left.compatible(right)
    out=PolynomialStore(right.ring,None,1,right.nc)
    for h in range(6):
        nmod_poly_init(&scratch[h],right.p)
    try:
        for k in range(right.nr):
            ia=2*k
            if full_zero(left.entry+ia,left.entry+ia+1):
                continue
            for j in range(right.nc):
                ib=2*(k*right.nc+j)
                if full_zero(right.entry+ib,right.entry+ib+1):
                    continue
                multiply(&scratch[0],&scratch[1],
                         left.entry+ia,left.entry+ia+1,right.entry+ib,right.entry+ib+1,
                         right.degree,right.u,right.v,&scratch[2])
                io=2*j
                nmod_poly_add(out.entry+io,out.entry+io,&scratch[0])
                nmod_poly_add(out.entry+io+1,out.entry+io+1,&scratch[1])
    finally:
        for h in range(6):
            nmod_poly_clear(&scratch[h])
    return out.row_value()

cdef class NativeBoundaryPlan:
    cdef PolynomialStore boundary
    cdef object ring, degrees, eta, active
    cdef long n, width

    def __init__(self, ring, degrees, eta, rows):
        self.ring=ring
        self.degrees=tuple(int(d) for d in degrees)
        self.eta=tuple(int(e) for e in eta)
        self.active=tuple(i for i,d in enumerate(self.degrees) if d)
        self.n=len(self.degrees)
        self.width=len(self.active)
        if len(self.eta)!=self.n or len(rows)!=self.n:
            raise ValueError("Incomplete original boundary plan.")
        data=[]
        for i in range(self.n):
            if self.degrees[i]<0 or self.eta[i]<0:
                raise ValueError("Negative original quotient or chain degree.")
            if self.eta[i]:
                if len(rows[i])!=self.width:
                    raise ValueError("Missing accepted normal boundary column.")
                for value in rows[i]:
                    if value.parent() is not ring or value.degree()>=self.eta[i]:
                        raise ValueError("Boundary is not the actual reversed normal remainder.")
                    data.append(value)
            else:
                if rows[i]:
                    raise ValueError("A zero-length chain has boundary entries.")
                data.extend([ring.zero()]*self.width)
        self.boundary=PolynomialStore(ring,matrix(ring,self.n,self.width,data))

    def coordinates(self, source):
        cdef PolynomialStore src,out
        cdef long i,j,s,iu,iw,io,h,count,deg
        cdef nmod_poly_struct scratch[8]
        if source.base_ring() is not self.ring or len(source)!=self.n:
            raise ValueError("Wrong full source for the original boundary.")
        src=PolynomialStore(self.ring,matrix(self.ring,[source]))
        src.compatible(self.boundary)
        out=PolynomialStore(self.ring,None,1,self.n)
        for h in range(8):
            nmod_poly_init(&scratch[h],src.p)
        try:
            for i in range(self.n):
                iu=2*i
                count=self.eta[i]
                deg=full_degree(src.entry+iu,src.entry+iu+1)
                if deg>count:
                    raise ArithmeticError("Canonical source exceeds its first actual dependency.")
                if not self.degrees[i]:
                    nmod_poly_set(out.entry+iu,src.entry+iu)
                    nmod_poly_set(out.entry+iu+1,src.entry+iu+1)
                if deg<=0:
                    continue
                for j in range(self.width):
                    iw=2*(i*self.width+j)
                    if full_zero(self.boundary.entry+iw,self.boundary.entry+iw+1):
                        continue
                    if deg+full_degree(self.boundary.entry+iw,self.boundary.entry+iw+1)<count:
                        continue
                    multiply(&scratch[0],&scratch[1],
                             src.entry+iu,src.entry+iu+1,
                             self.boundary.entry+iw,self.boundary.entry+iw+1,
                             src.degree,src.u,src.v,&scratch[2])
                    # The exact quotient by x**count, retaining every remaining coefficient.
                    nmod_poly_shift_right(&scratch[6],&scratch[0],count)
                    nmod_poly_shift_right(&scratch[7],&scratch[1],count)
                    s=self.active[j]
                    io=2*s
                    nmod_poly_add(out.entry+io,out.entry+io,&scratch[6])
                    nmod_poly_add(out.entry+io+1,out.entry+io+1,&scratch[7])
        finally:
            for h in range(8):
                nmod_poly_clear(&scratch[h])
        return out.row_value()

def backend_metadata():
    return dict(kind="exact-full-original-boundary-convolution",
                original_constant_degrees=[1,2],
                all_input_coefficients_round_tripped=True,
                original_quadratic_generator_retained=True,
                scalar_projection_used=False,
                fractional_solve_used=False,
                polynomial_quotient="exact division by the specified chain monomial")
