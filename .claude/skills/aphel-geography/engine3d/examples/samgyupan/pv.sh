# bash pv.sh out.jpg cols t1 t2 ... : film preview, 4 browsers side by side
. ./sh.sh; o=$1; n=$2; shift 2; A=("$@"); for k in 0 1 2 3; do l=""; for ((i=k;i<${#A[@]};i+=4)); do l="$l,${A[i]}"; done; [ -n "$l" ] && node fshoot.js at ${l:1} & done; wait; sheet $o $n $(for x in "$@"; do echo t_$x.jpg; done)
