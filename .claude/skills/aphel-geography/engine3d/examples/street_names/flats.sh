# sharp drawn maps that fit side by side (no overlap in Metro Manila)
f(){ [ -f data/L_$1.done ] || { python3 flat.py L_$1 wide/$1 $2 $3 $4 $5 $6 && touch data/L_$1.done; }; }
H=${H:-4000}
case $1 in
teka) f teka 120.970 14.5255 121.036 14.6050 $H;; manahimik) f manahimik 121.036 14.5150 121.102 14.5945 $H;; paramdam) f paramdam 121.102 14.5255 121.172 14.6050 $H;;
pakiusap) f pakiusap 120.9390 14.6050 121.0185 14.6640 3000;; dito) f dito 120.9480 14.6640 121.0275 14.7280 3200;;
*) read a o < <(python3 -c "import json;a,o=json.load(open('places.json'))['$1'];print(a,o)"); f $1 $(python3 -c "print($o-.04,$a-.04,$o+.04,$a+.04)") $H;; esac
