

#include "blis.h"

void bli_dgemm_regsw_4x4
     (
             dim_t      m,
             dim_t      n,
             dim_t      k,
       const void*      alpha,
       const void*      a,
       const void*      b,
       const void*      beta,
             void*      c, inc_t rs_c, inc_t cs_c,
       const auxinfo_t* data,
       const cntx_t*    cntx
     )
{


      const double* A = (const double*)a;
      const double* B = (const double*)b;
      double*       C = (double*)c;

	const inc_t rs_a   = bli_cntx_get_blksz_def_dt( BLIS_DOUBLE, BLIS_BBM, cntx ); 
	const inc_t cs_a   = bli_cntx_get_blksz_max_dt( BLIS_DOUBLE, BLIS_MR, cntx ); 

	const inc_t rs_b   = bli_cntx_get_blksz_max_dt( BLIS_DOUBLE, BLIS_NR, cntx ); 
	const inc_t cs_b   = bli_cntx_get_blksz_def_dt( BLIS_DOUBLE, BLIS_BBN, cntx ); 



 __asm__ volatile ( 
"regsw_c x0, 0(x0)\n"
"fld f29, 0(%0)\n"
"fld f29, 8(%0)\n"
"fld f29, 16(%0)\n"
"fld f29, 24(%0)\n"
"fld f29, 0(%1)\n"
"fld f29, 8(%1)\n"
"fld f29, 16(%1)\n"
"fld f29, 24(%1)\n"
"fld f29, 0(%2)\n"
"fld f29, 8(%2)\n"
"fld f29, 16(%2)\n"
"fld f29, 24(%2)\n"
"fld f29, 0(%3)\n"
"fld f29, 8(%3)\n"
"fld f29, 16(%3)\n"
"fld f29, 24(%3)\n"

             :
             :"r"(C+rs_c*0), "r"(C+rs_c*1), "r"(C+rs_c*2), "r"(C+rs_c*3)
             : );


for (int ik = 0; ik < k; ik++) {
      double *a = A+ik*cs_a;
      double *b = B+ik*rs_b;
 __asm__ volatile ( 
"regsw_c x0, 0(x0)\n"
"regsw_c x0, 0(x0)\n"
"fld f28, 0(%1)\n"
"fld f28, 8(%1)\n"
"fld f28, 16(%1)\n"
"fld f28, 24(%1)\n"
"regsw_c x0, 0(x0)\n"
"fld f1, 0(%0)\n"
"fmul.d f2, f1, f28\n"
"fadd.d f28, f2, f29\n"
"fmul.d f2, f1, f4\n"
"fadd.d f29, f2, f29\n"
"fmul.d f2, f1, f5\n"
"fadd.d f29, f2, f29\n"
"fmul.d f2, f1, f6\n"
"fadd.d f29, f2, f29\n"
"regsw_c x0, 0(x0)\n"
"fld f1, 8(%0)\n"
"fmul.d f2, f1, f28\n"
"fadd.d f29, f2, f29\n"
"fmul.d f2, f1, f4\n"
"fadd.d f29, f2, f29\n"
"fmul.d f2, f1, f5\n"
"fadd.d f29, f2, f29\n"
"fmul.d f2, f1, f6\n"
"fadd.d f29, f2, f29\n"
"regsw_c x0, 0(x0)\n"
"fld f1, 16(%0)\n"
"fmul.d f2, f1, f28\n"
"fadd.d f29, f2, f29\n"
"fmul.d f2, f1, f4\n"
"fadd.d f29, f2, f29\n"
"fmul.d f2, f1, f5\n"
"fadd.d f29, f2, f29\n"
"fmul.d f2, f1, f6\n"
"fadd.d f29, f2, f29\n"
"regsw_c x0, 0(x0)\n"
"fld f1, 24(%0)\n"
"fmul.d f2, f1, f28\n"
"fadd.d f29, f2, f29\n"
"fmul.d f2, f1, f4\n"
"fadd.d f29, f2, f29\n"
"fmul.d f2, f1, f5\n"
"fadd.d f29, f2, f29\n"
"fmul.d f2, f1, f6\n"
"fadd.d f29, f2, f29\n"

             :
             :"r"(a), "r"(b)
             : );
}

 __asm__ volatile ( 
"regsw_c x0, 0(x0)\n"
"fsd f29, 0(%0)\n"
"fsd f29, 8(%0)\n"
"fsd f29, 16(%0)\n"
"fsd f29, 24(%0)\n"
"fsd f29, 0(%1)\n"
"fsd f29, 8(%1)\n"
"fsd f29, 16(%1)\n"
"fsd f29, 24(%1)\n"
"fsd f29, 0(%2)\n"
"fsd f29, 8(%2)\n"
"fsd f29, 16(%2)\n"
"fsd f29, 24(%2)\n"
"fsd f29, 0(%3)\n"
"fsd f29, 8(%3)\n"
"fsd f29, 16(%3)\n"
"fsd f29, 24(%3)\n"

             :
             :"r"(C+rs_c*0), "r"(C+rs_c*1), "r"(C+rs_c*2), "r"(C+rs_c*3)
             : );

}