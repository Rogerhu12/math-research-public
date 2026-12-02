/* Exact multiplication of two nonnegative little-endian integers. */
#include <gmp.h>
#include <stddef.h>
#include <string.h>
int keep_unsigned_product(const unsigned char *a,size_t an,const unsigned char *b,size_t bn,unsigned char *c,size_t cn){
    mpz_t x,y;size_t count=0;mpz_init(x);mpz_init(y);
    mpz_import(x,an,-1,1,0,0,a);mpz_import(y,bn,-1,1,0,0,b);mpz_mul(x,x,y);
    int ok=mpz_sizeinbase(x,2)<=8*cn;
    if(ok){memset(c,0,cn);mpz_export(c,&count,-1,1,0,0,x);}
    mpz_clear(x);mpz_clear(y);return ok;
}
