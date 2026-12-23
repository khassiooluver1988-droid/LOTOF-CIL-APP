import json,datetime,urllib.request as http,os,time,pathlib,sys
file=pathlib.Path('superfacil-200.json')
api='https://servicebus2.caixa.gov.br/portaldeloterias/api/lotofacil'
def fetch(n=None):
 for k in range(4):
  try:
   with http.urlopen(api+('/'+str(n) if n else ''),timeout=25) as r:a=json.load(r)
   if n and n!=a['numero']:raise ValueError('Concurso divergente')
   return dict(numero=a['numero'],data=datetime.datetime.strptime(a['dataApuracao'],'%d/%m/%Y').date().isoformat(),dezenas=sorted(map(int,a['listaDezenas'])))
  except Exception:
   if k==3:raise
   time.sleep(3*(k+1))
def check(rows):
 if len(rows)!=201:raise ValueError('Janela incompleta')
 for i,a in enumerate(rows):
  x=a['dezenas']
  if a['numero']!=rows[0]['numero']-i or len(x)!=15 or len(set(x))!=15 or not set(x)<=set(range(1,26)) or (i and a['data']>rows[i-1]['data']):raise ValueError('Dados inconsistentes')
  datetime.date.fromisoformat(a['data'])
rows=json.loads(file.read_text())
check(rows)
if '--db' in sys.argv:
 key=os.getenv('SUPERFACIL_DB_KEY')
 if not key:
  print('::warning::Supabase pendente, chave ausente')
  sys.exit(0)
 url='https://jqiiwhrlqymipaqwmsme.supabase.co/rest/v1/concursos?on_conflict=numero'
 headers={'apikey':key,'Content-Type':'application/json','Prefer':'resolution=ignore-duplicates,return=minimal'}
 if not key.startswith('sb_secret_'):headers['Authorization']='Bearer '+key
 with http.urlopen(http.Request(url,data=json.dumps(rows).encode(),headers=headers),timeout=40) as r:print('Supabase',r.status)
else:
 last=fetch()
 if last['numero']<rows[0]['numero']:raise ValueError('Resposta desatualizada')
 cache={a['numero']:a for a in rows}
 cache[last['numero']]=last
 rows=[cache.get(n) or fetch(n) for n in range(last['numero'],last['numero']-201,-1)]
 check(rows)
 print(rows[0]['numero'],rows[-1]['numero'])
 file.write_text(json.dumps(rows,separators=(',',':')))
