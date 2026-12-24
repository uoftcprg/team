games_path=${GAMES_PATH:?}
kingmaker_path=${KINGMAKER_PATH:?}

declare -A teams=(
	[3]=$(echo 1{1,2}{1,2})
	[4]=$(echo 1{1,2}{1,2}{1,2})
	[5]=$(echo 1{1,2}{1,2}{1,2}{1,2})
	[6]=$(echo 1{1,2}{1,2}{1,2}{1,2}{1,2})
	[7]=$(echo 1{1,2}{1,2}{1,2}{1,2}{1,2}{1,2})
	[8]=$(echo 1{1,2}{1,2}{1,2}{1,2}{1,2}{1,2}{1,2})
)

for efg in $games_path/{etc,gambit,open-spiel}/*.efg; do
	read p type n rest < $efg
	name=${efg#$games_path/}

	[[ $type == efg ]] || continue

	for t in ${teams[$n]}; do
		[[ $t == *2* ]] || continue

		./team.py $(fold -w 1 <<< $t) < $efg > team/${name%.*}-$t.rfg
	done
done

for nfg in $games_path/{gambit,open-spiel}/*.nfg; do
	read p type n rest < $nfg
	name=${nfg#$games_path/}

	[[ $type == nfg ]] || continue

	for t in ${teams[$n]}; do
		[[ $t == *2* ]] || continue

		./nfg2efg.py < $nfg | ./team.py $(fold -w 1 <<< $t) > team/${name%.*}-$t.rfg
	done
done

for efg in $kingmaker_path/games/*.efg; do
	read p type n rest < $efg
	name=${efg#$kingmaker_path/games/}

	[[ $type == efg ]] || continue
	[[ -e $games_path/open-spiel/$name ]] && continue

	for t in ${teams[$n]}; do
		[[ $t == *2* ]] || continue

		./team.py $(fold -w 1 <<< $t) < $efg > team/etc/${name%.*}-$t.rfg
	done
done
