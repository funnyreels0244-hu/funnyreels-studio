import json
P='/home/claude/studio/xfer/captions_week.json'
C=json.load(open(P))
S={
'who-invented-chocolate-aztecs-or-swiss':"send this to your friend who thinks chocolate is swiss 🍫",
'is-the-croissant-french-or-austrian':"send this to your friend who orders a croissant every morning 🥐",
'vlad-the-impaler-hero-or-villain':"send this to your friend who's obsessed with vampires 🧛",
'is-the-alhambra-spanish-or-arab':"send this to your friend who's been to spain 🇪🇸",
'who-gave-the-world-paper-china-or-arabs':"send this to your friend who still takes notes on paper 📝",
'who-discovered-blood-circulation-ibn-al-nafis':"send this to your friend in med school 🩺",
'was-napoleon-actually-short':"send this to your short friend, they deserve this 😭",
'who-gave-the-world-coffee-ethiopia-or-yemen':"send this to your friend who can't function before coffee ☕",
'first-programmer-ada-lovelace-or-al-jazari':"send this to your friend who codes 💻",
'was-the-trojan-horse-real':"send this to your friend who never trusts free stuff 🐴",
'did-vikings-wear-horned-helmets':"send this to your friend who dressed as a viking for halloween 😭",
'father-of-surgery-al-zahrawi-or-sushruta':"send this to your friend who wants to be a surgeon 🔪",
'is-pizza-italian-or-american':"send this to your friend who puts pineapple on pizza 🍕",
'biggest-empire-ever-british-or-mongol':"send this to your british friend and see what they say 😭",
'why-60-minutes-in-an-hour-babylon-or-egypt':"send this to your friend who's always 5 minutes late ⏰",
'was-king-arthur-real':"send this to your friend who still believes in merlin 🗡️",
'who-destroyed-the-library-of-alexandria':"send this to your friend who loves books 📚",
'was-robin-hood-real':"send this to the friend who never pays you back 🏹",
'who-invented-the-compass-china-or-europe':"send this to your friend who gets lost with google maps open 🧭",
'who-invented-the-toothbrush-miswak-or-china':"send this to your friend who still uses a miswak 🪥",
'did-medieval-people-think-the-earth-was-flat':"send this to your flat earth friend 🌍",
'who-flew-first-ibn-firnas-or-wright-brothers':"send this to your friend who's scared of flying ✈️",
'is-shawarma-turkish-or-arab':"send this to your friend who orders shawarma every week 🌯",
'why-do-stars-have-arabic-names':"send this to your friend who loves astronomy ⭐",
'was-saladin-kurdish-or-arab':"send this to your kurdish friend and your arab friend at the same time 😭",
'who-invented-ice-cream-persia-or-italy':"send this to your friend who eats ice cream in winter 🍨",
'greatest-queen-of-yemen-sheba-or-arwa':"send this to your yemeni friend 🇾🇪",
'who-invented-gunpowder-china-or-europe':"send this to your friend who loves fireworks 🎆",
'tariq-ibn-ziyad-berber-or-arab':"send this to your moroccan friend 🇲🇦",
'is-tea-chinese-or-british':"send this to your friend who drinks tea all day 🍵",
'who-invented-the-coffee-shop-istanbul-or-london':"send this to your friend who lives at starbucks ☕",
'most-pyramids-egypt-or-sudan':"send this to your sudanese friend 🇸🇩",
'who-invented-soap-babylon-or-arabs':"send this to your friend who takes 1 hour showers 🧼",
'who-invented-paper-money-china-or-europe':"send this to your friend who still pays cash 💵",
'is-baklava-turkish-or-greek':"send this to your turkish friend and your greek friend and run 😭",
'father-of-economics-ibn-khaldun-or-adam-smith':"send this to your friend who studies economics 📈",
'who-invented-the-guitar-arabs-or-spain':"send this to your friend who plays guitar 🎸",
'who-invented-the-fork-byzantines-or-italy':"send this to your friend who eats with their hands 🍴",
'who-invented-the-hospital-baghdad-or-rome':"send this to your friend who's a nurse 🏥",
'who-invented-perfume-middle-east-or-france':"send this to your friend who owns way too much cologne 🌹",
'who-invented-the-check-persia-or-europe':"send this to your friend who still writes checks 🧾",
'who-invented-the-windmill-persia-or-europe':"send this to your dutch friend 🌬️",
'oldest-board-game-egypt-or-iran':"send this to your friend who always wins at backgammon 🎲",
'bigger-explorer-zheng-he-or-columbus':"send this to your friend who loves to travel 🚢",
'were-the-assassins-really-on-hashish':"send this to your friend who plays assassin's creed 🗡️",
'damascus-steel-syria-or-india':"send this to your syrian friend 🇸🇾",
'who-invented-the-hammam-romans-or-arabs':"send this to your friend who needs a spa day 🛁",
'queen-of-sheba-yemen-or-ethiopia':"send this to your ethiopian friend and your yemeni friend 😭",
}
n=0
for s,line in S.items():
    if s not in C: print('MISSING',s); continue
    for k in ('ig','tt'):
        if 'send this to' not in C[s][k]:
            C[s][k]=C[s][k].rstrip()+'\n\n'+line if k=='ig' else C[s][k].rstrip()+' '+line
    if 'send this to' not in C[s]['yt_desc']:
        parts=C[s]['yt_desc'].split('\n\n'); parts.insert(1,line); C[s]['yt_desc']='\n\n'.join(parts)
    n+=1
json.dump(C,open(P,'w'),indent=1,ensure_ascii=False); print('updated',n)
