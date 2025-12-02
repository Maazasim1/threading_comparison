
#include <omp.h>
#include <stdlib.h>

static int cmp(const void*a,const void*b){
    return (*(int*)a - *(int*)b);
}

double openmp_sort(int*a,int n,int threads){
    double s=omp_get_wtime();
    omp_set_num_threads(threads);

    #pragma omp parallel
    {
        #pragma omp single nowait
        qsort(a,n,sizeof(int),cmp);
    }
    double e=omp_get_wtime();
    return e-s;
}
