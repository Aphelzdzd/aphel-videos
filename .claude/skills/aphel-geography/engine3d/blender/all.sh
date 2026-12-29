export DL=$PWD/v/lib/python3.13/site-packages/bpy/lib
one(){ v/bin/python bake.py "$@" > log_$1_${6:-$2}.txt 2>&1; [ $4 != 0 ] && LD_LIBRARY_PATH=$DL v/bin/python den.py $1_${6:-$2} >> log_$1_${6:-$2}.txt 2>&1; tail -1 log_$1_${6:-$2}.txt; }
( one espana gnd 3072 6; one espana prop 4096 5; one espana jeep 2048 6; one espana wire 256 0; one espana road 2048 6 ) &
( one ortigas gnd 3072 6 "" gndB; one ortigas gnd 3072 6 esc,col gndA; one ortigas col 2048 6; one ortigas esc 3072 6; one ortigas bus 1024 8; one ortigas road 2048 6; one ortigas far 3072 5; ) &
wait; one espana bld 4096 5 & one espana far 3072 5 & wait; echo ALLDONE
