# prev.sh slug voicedir "times" out cols
cd /home/claude/fr/clean; s=$1; W=/tmp/wp_$s; n=$(ls $2/line*.wav|wc -l); mkdir -p $W/clips; python3 tools/cb3d/prep2.py $2 $W/clips $n >/dev/null 2>&1; python3 tools/cb3d/plan.py eps/$s.json $W/clips $W --d3=eps/$s.3d.json --preproc 2>&1 | grep -E "rror" | tail -2
T="$3"; if [ -z "$T" ]; then T=$(python3 -c "
import json; p=json.load(open('$W/plan.json')); L=p['lines']; print(*[round(t,2) for t in sorted([0.05]+[l['start']+.75*(l['end']-l['start']) for l in L if not l.get('drop')])])"); fi
python3 -c "import json;print('total',json.load(open('$W/plan.json'))['total'])"; W=$W bash /tmp/frames.sh $4 ${5:-8} $T
