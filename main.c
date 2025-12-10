#include <stdio.h>
#include <stdlib.h>
#include <time.h>

static inline unsigned long rdcycle() {
    unsigned long c;
    __asm__ volatile ("rdcycle %0" : "=r"(c));
    return c;
}

// General GEMM with explicit strides
void matmul_stride(
    int M, int N, int K,
    const double *A, int rsa, int csa,   // A: column-major
    const double *B, int rsb, int csb,   // B: row-major
    double *C, int rsc, int csc          // C: row-major output
) {
    for (int i = 0; i < M; i++) {
        for (int j = 0; j < N; j++) {
            double sum = 0.0;
            for (int k = 0; k < K; k++) {
                double a = A[i*rsa + k*csa];
                double b = B[k*rsb + j*csb];
                sum += a * b;
            }
            C[i*rsc + j*csc] = sum;
        }
    }
}

void matmul_asm(int M, int N, int K,
    const double *A, int rsa, int csa,   // A: column-major
    const double *B, int rsb, int csb,   // B: row-major
    double *C, int rsc, int csc          // C: row-major output
    ){

 __asm__ volatile ( 
"fmv.d.x  f7, x0\n"
"fmv.d.x  f8, x0\n"
"fmv.d.x  f9, x0\n"
"fmv.d.x  f10, x0\n"
"fmv.d.x  f11, x0\n"
"fmv.d.x  f12, x0\n"
"fmv.d.x  f13, x0\n"
"fmv.d.x  f14, x0\n"
"fmv.d.x  f15, x0\n"
"fmv.d.x  f16, x0\n"
"fmv.d.x  f17, x0\n"
"fmv.d.x  f18, x0\n"
"fmv.d.x  f19, x0\n"
"fmv.d.x  f20, x0\n"
"fmv.d.x  f21, x0\n"
"fmv.d.x  f22, x0\n"

             :
             :
             : 
             );


         for (int k = 0; k < K; k++) {
                double *a = A+k*csa;
                double *b =  B+k*rsb;

            // printf("A = %6.2f, %6.2f, %6.2f, %6.2f\n", a[0], a[1], a[2], a[3]);

 __asm__ volatile ( 
                 

"fld f3, 0(%1)\n"
"fld f4, 8(%1)\n"
"fld f5, 16(%1)\n"
"fld f6, 24(%1)\n"
 
"fld f1, 0(%0)\n"
"fmul.d f2, f1, f3\n"
"fadd.d f7, f2, f7\n"
"fmul.d f2, f1, f4\n"
"fadd.d f8, f2, f8\n"
"fmul.d f2, f1, f5\n"
"fadd.d f9, f2, f9\n"
"fmul.d f2, f1, f6\n"
"fadd.d f10, f2, f10\n"
 
"fld f1, 8(%0)\n"
"fmul.d f2, f1, f3\n"
"fadd.d f11, f2, f11\n"
"fmul.d f2, f1, f4\n"
"fadd.d f12, f2, f12\n"
"fmul.d f2, f1, f5\n"
"fadd.d f13, f2, f13\n"
"fmul.d f2, f1, f6\n"
"fadd.d f14, f2, f14\n"
 
"fld f1, 16(%0)\n"
"fmul.d f2, f1, f3\n"
"fadd.d f15, f2, f15\n"
"fmul.d f2, f1, f4\n"
"fadd.d f16, f2, f16\n"
"fmul.d f2, f1, f5\n"
"fadd.d f17, f2, f17\n"
"fmul.d f2, f1, f6\n"
"fadd.d f18, f2, f18\n"
 
"fld f1, 24(%0)\n"
"fmul.d f2, f1, f3\n"
"fadd.d f19, f2, f19\n"
"fmul.d f2, f1, f4\n"
"fadd.d f20, f2, f20\n"
"fmul.d f2, f1, f5\n"
"fadd.d f21, f2, f21\n"
"fmul.d f2, f1, f6\n"
"fadd.d f22, f2, f22\n"



                    ::"r"(a), "r"(b):);
           
            }


 __asm__ volatile ( 
"fsd f7, 0(%0)\n"
"fsd f8, 8(%0)\n"
"fsd f9, 16(%0)\n"
"fsd f10, 24(%0)\n"
"fsd f11, 32(%0)\n"
"fsd f12, 40(%0)\n"
"fsd f13, 48(%0)\n"
"fsd f14, 56(%0)\n"
"fsd f15, 64(%0)\n"
"fsd f16, 72(%0)\n"
"fsd f17, 80(%0)\n"
"fsd f18, 88(%0)\n"
"fsd f19, 96(%0)\n"
"fsd f20, 104(%0)\n"
"fsd f21, 112(%0)\n"
"fsd f22, 120(%0)\n"

             :
             :"r"(C)
             : 
             );
    }

int main() {
    int M, N, K;
   M = 4;
   N = 4;
   K = 4;

    // Allocate contiguous memory
    double *A = malloc(M * K * sizeof(double));
    double *B = malloc(K * N * sizeof(double));
    double *C = malloc(M * N * sizeof(double));

    // Define strides exactly as requested
    int row_stride_a = 1;
    int col_stride_a = M;
    int row_stride_b = N;
    int col_stride_b = 1;

    int row_stride_c = N;
    int col_stride_c = 1;

    // Sequential initialization

    // A column-major
    for (int k = 0; k < K; k++)
        for (int i = 0; i < M; i++)
            A[i*row_stride_a + k*col_stride_a] = k*M + i + 1;

    // B row-major
    for (int k = 0; k < K; k++)
        for (int j = 0; j < N; j++)
            B[k*row_stride_b + j*col_stride_b] = k + j*N + 1;

    

    // Print A (correct column-major access)
    printf("\nA (column-major):\n");
    for (int i = 0; i < M; i++) {
        for (int k = 0; k < K; k++)
            printf("%6.2f ", A[i*row_stride_a + k*col_stride_a]);
        printf("\n");
    }

    // Print B
    printf("\nB (row-major):\n");
    for (int k = 0; k < K; k++) {
        for (int j = 0; j < N; j++)
            printf("%6.2f ", B[k*row_stride_b + j*col_stride_b]);
        printf("\n");
    }




    unsigned long s = rdcycle();
    
     // Multiply
    matmul_asm(M, N, K,
                  A, row_stride_a, col_stride_a,
                  B, row_stride_b, col_stride_b,
                  C, row_stride_c, col_stride_c);
    // code
    unsigned long e = rdcycle();
    printf("\nCycles(asm): %lu\n", e - s);

    // Print C (correct column-major access)
    printf("C (column-major): asm:\n");
    for (int i = 0; i < M; i++) {
        for (int k = 0; k < K; k++)
            printf("%6.2f ", C[i*row_stride_a + k*col_stride_a]);
        printf("\n");
    }
    
    



    // Zero C
    for (int i = 0; i < M*N; i++)
        C[i] = 1;
    
    s = rdcycle();
    // Multiply
    matmul_stride(M, N, K,
                  A, row_stride_a, col_stride_a,
                  B, row_stride_b, col_stride_b,
                  C, row_stride_c, col_stride_c);
    // code
    e = rdcycle();
    printf("\nCycles(normal): %lu\n", e - s);

    // Print C (correct column-major access)
    printf("C (column-major): normal:\n");
    for (int i = 0; i < M; i++) {
        for (int k = 0; k < K; k++)
            printf("%6.2f ", C[i*row_stride_a + k*col_stride_a]);
        printf("\n");
    }






    // Compute sum of C
    double sumC = 0;
    for (int i = 0; i < M; i++)
        for (int j = 0; j < N; j++)
            sumC += C[i*row_stride_c + j*col_stride_c];

    free(A); free(B); free(C);

    return 0;
}
