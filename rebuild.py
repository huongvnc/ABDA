from pathlib import Path
import gzip,csv
import pandas as pd
import os
os.chdir(Path(__file__).resolve().parent)
keys=['region_code','year']
def unpack(src,prefix,col):
    rows=[]
    with gzip.open(src+'.tsv.gz','rt',encoding='utf-8-sig') as file:
        reader=csv.reader(file,delimiter='\t')
        years=[int(s) for s in next(reader)[1:]]
        for row in reader:
            if not row[0].startswith(prefix):continue
            geo=row[0].split(',')[-1]
            if len(geo)!=4 or geo.startswith('EU') or geo.endswith('ZZ'):continue
            for y,cell in zip(years,row[1:]):
                parts=cell.split()
                if 2011<=y<=2023 and parts and parts[0]!=':':
                    rows.append((geo,y,float(parts[0]),' '.join(parts[1:])))
    df=pd.DataFrame(rows,columns=keys+[col,col+'_flag']).sort_values(keys)
    assert not df.duplicated(keys).any()
    df.to_csv(src+'.csv',index=False)
    return df
m=pd.read_csv('Eurostat_mortality.csv',keep_default_na=False)
b=unpack('hlth_rs_bdsrg2','A,NR,','beds')
p=unpack('demo_r_d2jan','A,NR,T,TOTAL,','population_jan1')
x=m.merge(b,on=keys,how='left',validate='1:1').merge(p,on=keys,how='left',validate='1:1')
x['beds_per_1000']=1000*x.beds/x.population_jan1
x['period']=x.year.map(lambda y:'before' if y<2020 else 'during' if y<=2022 else 'early_follow_up')
x['complete_13y']=x.groupby('region_code').beds_per_1000.transform('count').eq(13)
x.to_csv('coverage_all.csv',index=False,encoding='utf-8-sig')
a=x[x.complete_13y].copy()
for c in ['beds','population_jan1']:
    if a[c].mod(1).eq(0).all(): a[c]=a[c].astype(int)
avg=a[a.year.between(2017,2019)].groupby('region_code').beds_per_1000.mean()
a['beds_2017_2019']=a.region_code.map(avg)
a['country_sample_mean']=a.groupby('country_iso3').beds_2017_2019.transform('mean')
a['beds_within_country']=a.beds_2017_2019-a.country_sample_mean
assert a.year.nunique()==13 and a.groupby('region_code').size().eq(13).all()
assert a[['mortality_per_100k','beds','population_jan1','beds_2017_2019']].gt(0).all().all()
a.drop(columns='complete_13y').to_csv('ABDA_Option_B.csv',index=False,float_format='%.8f',encoding='utf-8-sig')
print(len(a),a.region_code.nunique(),a.country.nunique(),a.groupby('country').region_code.nunique(),a.beds_per_1000.describe())
print(x[x.beds.notna() & x.population_jan1.isna()].groupby('country').size())
