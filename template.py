def asm_body(body, args):

    # regs = 
    string = f""" __asm__ volatile ( 
{body}
             :
             :{args}
             : );"""
    return string


def gen_file(mr, nr, load_c, compute, save_c):


    string = f"""

#include "blis.h"

void bli_dgemm_regsw_{mr}x{nr}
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
{{


      const double* A = (const double*)a;
      const double* B = (const double*)b;
      double*       C = (double*)c;

	const inc_t rs_a   = bli_cntx_get_blksz_def_dt( BLIS_DOUBLE, BLIS_BBM, cntx ); 
	const inc_t cs_a   = bli_cntx_get_blksz_max_dt( BLIS_DOUBLE, BLIS_MR, cntx ); 

	const inc_t rs_b   = bli_cntx_get_blksz_max_dt( BLIS_DOUBLE, BLIS_NR, cntx ); 
	const inc_t cs_b   = bli_cntx_get_blksz_def_dt( BLIS_DOUBLE, BLIS_BBN, cntx ); 



{load_c}


for (int ik = 0; ik < k; ik++) {{
      double *a = A+ik*cs_a;
      double *b = B+ik*rs_b;
{compute}
}}

{save_c}

}}"""

    return string
