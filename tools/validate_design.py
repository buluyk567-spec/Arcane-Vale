"""Static design checks. No Roblox Studio tests or engine claims."""
import json,re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def read(p):return (ROOT/p).read_text(encoding='utf-8')
def load(p):return json.loads(read(p))
def ids(p,pattern):return re.findall(pattern,read(p),re.M)
def unique(seq,n):assert len(seq)==n and len(set(seq))==n,(len(seq),len(set(seq)),n)
def check_silverfang(catalog):
 p=load('data/combat/prototype.json')
 sw=next(x for x in catalog['weaponFamilies'] if x['code']=='SW')
 item=next(x for x in catalog['weapons'] if x['id']=='WP-SW')
 assert item['family']=='SW' and item['name']=='Silverfang'
 assert p['avatar']['rig']=='R6'
 assert (p['avatar']['walkStudsPerSec'],p['avatar']['sprintStudsPerSec'])==(12,27)
 assert p['dash']['speedStudsPerSec']==46 and p['dash']['durationSec']==0.5
 assert len(sw['chain'])==len(sw['light'])==p['combo']['swordHitCount']==5
 profile=p['silverfang']
 assert profile['id']==item['id'] and profile['id'] in p['weapons']
 assert [s[0] for s in sw['skills']]==[s['name'] for s in profile['skills']]==['Vacuum Severance','Tempest Rush']
 assert [(s['action'],s['hits']) for s in profile['skills']]==[('Skill1',3),('Skill2',2)]
 assert sw['ultimate'][0]==profile['ultimate']['name']
 assert sw['ultimateStatus']==profile['ultimate']['status']
 bindings=load('data/combat/input_bindings.json')['bindings']
 actions={x['id']:x for x in bindings}
 assert len(actions)==len(bindings)
 for action,key in {'EquipToggle':'X','Dash':'LeftShift','Sprint':'LeftControl','CombatCameraToggle':'V','LightAttack':'MouseButton1','Skill1':'One','Skill2':'Two'}.items():
  assert actions[action]['keys']==[key] and actions[action]['status']=='prototype', action
 assert actions['Skill3']['status']=='planned'
 print('PASS: Silverfang R6, movement, dash, equipment, five M1 hits, skill profiles and bindings.')

def main():
 m=ids('docs/story/STORY_WALKTHROUGH.md',r'^### (M\d+)\b')
 sc=ids('docs/story/NARRATIVE_CAMPAIGN.md',r'^### SC-\d+ / (M\d+)\b')
 unique(m,26);assert m==sc
 npc=ids('docs/story/NPC_DIALOGUES.md',r'^### (N\d+)\b');unique(npc,35)
 side=ids('docs/story/SIDE_QUESTS.md',r'^### (S\d+)\b');unique(side,20)
 assert set(side)==set(ids('docs/story/SIDE_STORY_SCENES.md',r'^### (S\d+)\b'))
 bosses=ids('docs/combat/BOSS_ENCOUNTERS.md',r'^### ((?:FB|B)\d+)\b');unique(bosses,16)
 assert set(bosses)==set(ids('docs/story/BOSS_STORY_SCENES.md',r'^### ((?:FB|B)\d+)\b'))
 move_ids=[]; move_bosses=[]
 for path,prefix in [('docs/combat/BOSS_MOVESETS_DUNGEON.md','B'),('docs/combat/BOSS_MOVESETS_FIELD.md','FB')]:
  active=None; counts={}
  for line in read(path).splitlines():
   heading=re.match(r'^## ((?:FB|B)\d{2}) — ',line)
   if heading:
    active=heading.group(1);move_bosses.append(active);assert active.startswith(prefix) and (prefix!='B' or not active.startswith('FB'))
    counts[active]=0
   move=re.match(r'^\| ((?:FB|B)\d{2}-\d{2}) ',line)
   if move:
    mid=move.group(1); assert active and mid.split('-')[0]==active,(path,mid,active)
    assert len(line.strip('|').split('|'))==6 and all(x.strip() for x in line.strip('|').split('|')),(path,mid,'incomplete move row')
    move_ids.append(mid);counts[active]+=1
  assert all(n>=5 for n in counts.values()),counts
 unique(move_bosses,16);assert set(move_bosses)==set(bosses)
 assert len(move_ids)>=80 and len(move_ids)==len(set(move_ids)), 'missing/duplicate move IDs'
 print(f'PASS: {len(move_bosses)} boss profiles, {len(move_ids)} unique move IDs, complete 6-column move rows.')
 unique(ids('docs/combat/BESTIARY.md',r'^\|\s*(E\d{3})\s+\*\*'),32)
 unique(ids('docs/combat/BESTIARY.md',r'^\|\s*(EL\d{3})\s+\*\*'),8)
 unique(ids('docs/story/RANDOM_ENCOUNTERS.md',r'^### (RE\d+)\b'),24)
 unique(ids('docs/story/SIDE_QUESTS.md',r'^\| (J\d+) \|'),8)
 data=lambda name:load('data/items/'+name+'.json')
 w,r,e,f=[data(n) for n in ['weapons','runes','equipment','wings']]
 check_silverfang(w)
 unique([x['id'] for x in w['weapons']],13)
 assert all(x['basePower']==100 and x['activeRuneSlots']==1 and 'rarity' not in x for x in w['weapons'])
 assert not any(x['family'] in {'ST','GF'} for x in w['weapons'])
 unique([x['affinity'] for x in r['runes']],24)
 from collections import Counter
 assert Counter(x['rarity'] for x in r['runes'])=={'R':8,'E':6,'L':6,'M':4}
 all_items=w['weapons']+r['runes']+e['armor']+e['accessories']+e['consumables']+e['materials']+f['wingItems']
 unique([x['id'] for x in all_items],189)
 material={x['id'] for x in e['materials']}
 for x in all_items:
  for recipe in x.get('recipe',[]):assert recipe['materialId'] in material,(x['id'],recipe)
  for k in ['unlockAfter','flightUnlockAfter']:
   if k in x:assert x[k] in m,(x['id'],k,x[k])
 p=load('data/world/progression.json');layout=load('data/world/layout_data.json')
 assert [x['id'] for x in p['missions']]==m
 assert p['regionOrder']==layout['regionOrder']==['W01','W02','W03','W04','W06','W07','W08','W05']
 for region in layout['regions']:
  nodes={n['id'] for n in region['nodes']};assert len(nodes)==len(region['nodes'])
  for edge in region['edges']:
   assert edge['a'] in nodes and edge['b'] in nodes
   assert not edge.get('gate') or edge['gate'] in m
  seen={next(iter(nodes))}
  while True:
   prior=seen.copy()
   for edge in region['edges']:
    if edge['a'] in seen or edge['b'] in seen:seen.update([edge['a'],edge['b']])
   if prior==seen:break
  assert seen==nodes,region['id']
 assert len(list((ROOT/'assets/world/maps').glob('*.png')))==9
 assert len(list((ROOT/'assets/world/concepts').glob('*.jpg')))==8
 broken=[]
 for path in ROOT.rglob('*.md'):
  for url in re.findall(r'\]\(([^) ]+)\)',path.read_text(encoding='utf8')):
   target=url.split('#')[0]
   if not target or ':' in target:continue
   if not (path.parent/target).exists():broken.append((str(path.relative_to(ROOT)),target))
 assert not broken,broken
 print('PASS: story/scene, NPC, side/job/encounter, enemy/boss IDs; item uniqueness/affinity/gates/recipes; layout graph, art/map counts and relative Markdown links.')
 print('NOT RUN: Roblox Studio, animation, services, actual AI, gameplay, economy and performance.')
if __name__=='__main__':main()
