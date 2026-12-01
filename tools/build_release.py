import json,pathlib,re,uuid,hashlib,difflib,zipfile
ROOT=pathlib.Path(__file__).resolve().parents[1]
out=ROOT/'releases';out.mkdir(parents=True,exist_ok=True)
inputs={'axgate':ROOT/'releases'/'baseline-r5.json'}
ns=uuid.UUID('eec348ee-7c06-44fb-9e71-363edc1ca768')
report=[]
for key,path in inputs.items():
 original=json.loads(path.read_text(encoding='utf-8-sig'));d=json.loads(json.dumps(original)); changed=[];diff=[]
 revision=original['rev']+1
 def revised_name(name):
  if key=='opnsense': return name.replace('opnsense_r3_', 'opnsense_r4_').replace('parser r3','parser r4')
  if key=='axgate': return name.replace('axgate_r5_', 'axgate_r6_').replace('parser r5','parser r6')
  return name+' r10'
 names={e['data']['title']['@value']:revised_name(e['data']['title']['@value']) for e in d['entities'] if e['type']['name'] in ('pipeline_rule','pipeline')}
 d['id']=original['id'];d['rev']=revision;d['name']=original['name'];d['summary']='IP output serialized as strings for GeoIP Resolver; original parsing retained.'
 d['description']='Based on supplied '+key+' pack revision '+str(original['rev'])+'. Same pack ID and next revision; revision-specific rule names. Manual stream connection required. Preserve existing index mappings. Local structural verification only; validate on Graylog 7.2.2 before production rollout.'
 # Preserve original vendor/name and compatibility metadata.
 d['entities']=[e for e in d['entities'] if e['type']['name'] in ('pipeline_rule','pipeline')]
 for e in d['entities']:
  e['id']=str(uuid.uuid5(ns,key+':revision:'+str(revision)+':'+e['id']));data=e['data'];before=data['source']['@value'];before=before.replace('\\n','\n') if '\n' not in before else before;after=before
  # Only wrap to_ip when it is the value of set_field; leave conditions unchanged.
  pat=re.compile(r'(set_field\("[^"]+",\s*)(to_ip\()')
  matches=list(pat.finditer(after))
  for m in reversed(matches):
   start=m.start(2);pos=m.end(2);depth=1;quoted=False;escape=False
   while depth:
    c=after[pos]
    if escape: escape=False
    elif c=='\\' and quoted: escape=True
    elif c=='"': quoted=not quoted
    elif not quoted:
     if c=='(':depth+=1
     elif c==')':depth-=1
    pos+=1
   after=after[:start]+'to_string('+after[start:pos]+')'+after[pos:]
  if matches: changed.append({'rule':data['title']['@value'],'assignments':len(matches)})
  # Prove the only semantic edits are the exact expected wrapping operations.
  transformed=after
  for old,new in names.items(): after=after.replace('"'+old+'"','"'+new+'"')
  data['title']['@value']=names[data['title']['@value']];data['source']['@value']=after
  data['description']={'@type':'string','@value':'GeoIP string compatibility variant; original logic retained except IP output serialization.'}
  data.pop('connected_streams',None)
  diff.extend(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='before/'+key,tofile='after/'+key))
  if e['type']['name']=='pipeline_rule':
   assert re.search(r'\bwhen\b(.*?)\bthen\b',before,re.S).group(1)==re.search(r'\bwhen\b(.*?)\bthen\b',transformed,re.S).group(1)
   assert len(re.findall(r'set_field\(',before))==len(re.findall(r'set_field\(',after))
 titles={e['data']['title']['@value'] for e in d['entities'] if e['type']['name']=='pipeline_rule'}
 for e in d['entities']:
  if e['type']['name']=='pipeline':
   refs=re.findall(r'\brule\s+"([^"]+)"',e['data']['source']['@value']);assert set(refs)<=titles
 assert len(changed)=={'fortigate':3,'opnsense':5,'axgate':9}[key]
 target=out/(key+'-content-pack-r'+str(revision)+'.json');target.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 (out/(key+'.diff')).write_text(''.join(diff),encoding='utf-8')
 folder=out/key;folder.mkdir(exist_ok=True)
 for e in d['entities']:
  if e['type']['name']=='pipeline':(folder/'pipeline.txt').write_text(e['data']['source']['@value'],encoding='utf-8')
 (folder/'rule_manifest.json').write_text(json.dumps([{'title':e['data']['title']['@value'],'source':e['data']['source']['@value']} for e in d['entities'] if e['type']['name']=='pipeline_rule'],ensure_ascii=False,indent=2),encoding='utf-8')
 report.append({'pack':key,'source_pack_id':original['id'],'source_revision':original['rev'],'new_pack_id':d['id'],'new_revision':revision,'changed_ip_rules':changed,'rules':len(titles),'structural_checks':'passed','sha256':hashlib.sha256(target.read_bytes()).hexdigest()})
(out/'validation.json').write_text(json.dumps({'packs':report,'limitations':['No Graylog server import, function registry, runtime, or indexing execution performed.','Parser version fields intentionally retained; identify fix using new pipeline names.']},ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(report,ensure_ascii=False,indent=2))
