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

             :
             :
             : 
             );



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
             :
             : 
             );