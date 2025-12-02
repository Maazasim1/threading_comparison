
#!/bin/bash
OUT=results.csv
echo "method,size,threads,time" > $OUT

for m in serial pthread openmp; do
  for s in 10000 20000 50000; do
    for t in 1 2 4 8; do
      R=$(./parallel_sort $m $s $t | awk -F, '/time/ {print $2}')
      echo "$m,$s,$t,$R" >> $OUT
    done
  done
done
