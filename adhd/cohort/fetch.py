import urllib.request as u,urllib.parse as p,json
params={'query.cond':'ADHD OR "attention deficit" OR "attention-deficit" OR "hyperkinetic disorder"','filter.overallStatus':'COMPLETED','query.term':'AREA[StudyType]INTERVENTIONAL AND AREA[DesignAllocation]RANDOMIZED AND AREA[InterventionType]DRUG AND AREA[CompletionDate]RANGE[2005-01-01, 2023-12-31]','fields':'NCTId,DesignAllocation,StudyType,OverallStatus,BriefTitle,Condition,InterventionName,InterventionType,InterventionOtherName,LeadSponsorName,LeadSponsorClass,StartDate,CompletionDate,StudyFirstPostDate,ResultsFirstPostDate,EnrollmentCount,OutcomeMeasureType,OutcomeMeasureTitle,OutcomeMeasureTimeFrame,OutcomeAnalysisPValue,OutcomeAnalysisStatisticalMethod,ReferenceType,ReferencePMID,PrimaryOutcomeMeasure,PrimaryOutcomeTimeFrame,DesignPrimaryPurpose,Phase,StdAge,HasResults','pageSize':500,'countTotal':'true'}
rows=[]
while True:
 try:
  data=json.load(u.urlopen('https://clinicaltrials.gov/api/v2/studies?'+p.urlencode(params),timeout=80))
 except u.HTTPError as e: print(e.read()[:300]);raise
 rows+=data['studies']
 print(len(rows),data['totalCount'])
 if not data.get('nextPageToken'):break
 params['pageToken']=data['nextPageToken']
assert len(rows)==data['totalCount']
json.dump(rows,open('iso.json','w'))
