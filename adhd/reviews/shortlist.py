import json,re
a=json.load(open('raw.json'))
for pattern in ['diagnostic|screening|rating scales','neuroimaging|brain|MRI|fMRI|white matter','genetic|polygenic|genome-wide|heritability','environmental|smoking|prenatal|lead exposure','parent training|behavio.ral interventions|cognitive behav|school.based','long.term|longitudinal|mortality|academic|occupational']:
 print('---')
 for r in sorted([r for r in a.values() if re.search(pattern,r['title'],re.I)],key=lambda r:-r.get('citedByCount',0))[:7]:
  print(r['id'],r['pubYear'],r['title'][:85])
