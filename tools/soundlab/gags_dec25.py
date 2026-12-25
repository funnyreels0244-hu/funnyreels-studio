import json,re,sys
G={('swissinvasion','swissinvasion_yt'):[(r'paid for the trees','S',.1,'cash:0.9',.4,['ding'])],
('emuwar','emuwar_yt'):[(r'medals go to the BIRDS','E',-.25,'applause:1.5',.4,[]),(r'losing to CHICKENS','E',-.05,'rooster:0.95',.32,['crunch'])],
('pigwar','pigwar_yt'):[(r'^Then keep your','E',-.05,'oink:0.7',.55,[]),(r'He owes me a PIG','E',-.08,'oink:0.6',.5,[]),(r'^YOU\.$','E',-.05,'oink:1.1',.6,[]),(r'more tea','S',-.75,'pour:0.8',.6,['ding']),(r'Fourth of JULY','E',-.35,'firework:1.3',.45,[]),(r"There's CAKE",'E',-.1,'crunch',.3,['ding'])],
('francebrazil','francebrazil_yt'):[(r'^\.\.\.FRANCE\?$','S',-.42,'scratch',.5,['vineboom']),(r'Over WHERE','S',-.2,'tick:0.9',.45,[])],
('whosefries','whosefries_long'):[(r'a BELGIAN one','S',-.42,'scratch',.5,['vineboom']),(r'FIRST one in the world','E',-.15,'applause:1.0',.35,[]),(r'BELGIAN fries!$','E',-.1,'crunch',.3,[])],
('monalisa','monalisa_long'):[(r'lock the DOOR','E',-.2,'creak:0.9',.4,[]),(r'most FAMOUS nothing','S',-.2,'camera',.5,[]),(r'LINE outside','E',-.1,'camera',.5,[]),(r'in the TRUNK','S',-.4,'creak:0.7',.35,[]),(r'WHERE are my JEWELS','S',-.42,'scratch',.5,['r_gasp']),(r'long is he in JAIL','S',-.3,'siren:0.9',.35,[])],
('swissbombs','swissbombs_long'):[(r'is it TICKING','S',-.45,'tick:1.6',.8,[]),(r'For the COWS','E',-.05,'moo:1.0',.45,['r_huh']),(r'walk SLOWLY','S',-.3,'tick:1.6',.7,[]),(r'In the BASEMENT','E',-.1,'creak:0.8',.35,[]),(r'CHOCOLATE','E',-.12,'crunch',.25,[])],
('monacofrance','monacofrance_long'):[(r'like NO TAXES','E',-.15,'cash:0.9',.45,[]),(r'TRAFFIC jam','S',-.35,'horn:0.45',.4,[]),(r'TRAFFIC jam','E',-.1,'horn:0.6',.4,[]),(r'MILLION buy','E',-.1,'cash:0.9',.4,['r_huh']),(r"I'll TAX them",'E',-.1,'cash:0.8',.4,[])],
('stolencoffee','stolencoffee_yt'):[(r'shared my WATER','E',-.75,'pour:0.9',.55,[]),(r'was THIRSTY','E',-.05,'gulp',.5,[]),(r'HUGE! With ICE','E',-.08,'slurp:0.6',.5,['crash']),(r'^And PUMPKIN','E',-.05,'slurp:0.7',.5,[]),(r'only drink TEA','E',-.05,'slurp:0.6',.45,[])]}
for S,ev in G.items():
    for s in S:
        try: L=json.load(open(f'eps/{s}.json'))['lines']; p=f'eps/{s}.3d.json'; d=json.load(open(p))
        except FileNotFoundError: print('no',s); continue
        fx=d['audio']['fx']; done=[]
        for rx,w,o,snd,g,rm in ev:
            ix=[i for i,l in enumerate(L) if re.search(rx,l['text']) and not l.get('drop')]
            if not ix: done.append(('-',rx)); continue
            i=ix[0]; e=f"{w}({i}) {'+' if o>=0 else '-'} {abs(o)}"
            if any(f[0]==e and f[1]==snd for f in fx): continue
            fx[:]=[f for f in fx if not (f[1] in rm and re.match(rf'[SE]\({i}\)|W\({i},',f[0].replace(' ','')))]; fx.append([e,snd,g]); done.append((i,snd))
        json.dump(d,open(p,'w'),ensure_ascii=False,indent=1); print(s,done)
