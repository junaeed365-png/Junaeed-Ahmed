"""Generate an SVG from GitHub's contribution calendar. Standard library only."""
import datetime as dt
import json, os, urllib.request
from pathlib import Path
from html import escape

QUERY = '''query($login: String!) { user(login: $login) { contributionsCollection { contributionCalendar { totalContributions weeks { contributionDays { date weekday contributionCount contributionLevel } } } } } }'''
LEVELS = {'NONE':'#262838','FIRST_QUARTILE':'#47405e','SECOND_QUARTILE':'#7460a6','THIRD_QUARTILE':'#bda6ff','FOURTH_QUARTILE':'#d5fa85'}

def render(calendar, generated):
    weeks=calendar['weeks']
    if not 1 <= len(weeks) <= 54: raise ValueError('Unexpected calendar size')
    parts=['<svg xmlns="http://www.w3.org/2000/svg" width="960" height="380" viewBox="0 0 960 380" role="img" aria-labelledby="title desc"><title id="title">Actual GitHub contributions</title><desc id="desc">Contribution calendar and weekly totals from GitHub GraphQL.</desc><rect x="1" y="1" width="958" height="378" rx="16" fill="#11131d" stroke="#35364b"/>']
    def text(x,y,value,size=12,color='#a9a7bc',weight=400,anchor='start'):
        parts.append(f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}">{escape(str(value))}</text>')
    text(30,35,'06 / LIVE ACTIVITY',13,'#d5fa85',700)
    text(30,70,'Contribution telemetry',27,'#f4f1fa',700)
    text(930,40,f"{calendar['totalContributions']:,} contributions",20,'#d5fa85',700,'end')
    text(930,67,'Updated '+generated+' UTC',12,anchor='end')
    total_weeks=[]; last_month=None
    for i,week in enumerate(weeks):
        days=week['contributionDays']; total_weeks.append(sum(d['contributionCount'] for d in days))
        if not days: continue
        date=dt.date.fromisoformat(days[0]['date']); month=date.strftime('%b')
        if month!=last_month:
            text(61+i*16,106,month,10); last_month=month
        for day in days:
            count=day['contributionCount']; level=day['contributionLevel']; color=LEVELS[level]
            x=61+i*16; y=117+int(day['weekday'])*16
            cls='active' if count else ''
            parts.append(f'<rect x="{x}" y="{y}" width="13" height="13" rx="2" fill="{color}" class="{cls}" style="animation-delay:-{(i%12)*.43:.2f}s"><title>{escape(day["date"])}: {count} contributions</title></rect>')
    for row,label in [(1,'Mon'),(3,'Wed'),(5,'Fri')]: text(30,127+row*16,label,10)
    text(61,247,'WEEKLY CONTRIBUTIONS',11,'#a9a7bc',700)
    maximum=max(total_weeks,default=0)
    text(930,247,f'Peak week: {maximum}',12,anchor='end')
    for i,count in enumerate(total_weeks):
        if count:
            h=round(65*count/max(1,maximum),2)
            parts.append(f'<rect x="{61+i*16}" y="{323-h}" width="12" height="{h}" rx="2" fill="#bda6ff"><title>Week {i+1}: {count} contributions</title></rect>')
    parts.append('<path d="M61 324H927" stroke="#35364b"/>')
    text(30,352,'GitHub contribution calendar • rolling year • visibility follows GitHub permissions',12)
    text(930,352,'REAL DATA',11,'#d5fa85',700,'end')
    return ''.join(parts)+'</svg>'

def main():
    login=os.environ['GITHUB_LOGIN']; token=os.environ['GH_TOKEN']
    payload=json.dumps({'query':QUERY,'variables':{'login':login}}).encode()
    req=urllib.request.Request('https://api.github.com/graphql',data=payload,headers={'Authorization':'Bearer '+token,'Content-Type':'application/json','User-Agent':'junaeed-profile-activity'})
    with urllib.request.urlopen(req,timeout=30) as response: data=json.load(response)
    if data.get('errors') or not data.get('data',{}).get('user'): raise RuntimeError('GitHub GraphQL query did not return contribution data')
    calendar=data['data']['user']['contributionsCollection']['contributionCalendar']
    image=render(calendar,dt.datetime.now(dt.timezone.utc).date().isoformat())
    Path('activity.svg').write_text(image,encoding='utf-8')
if __name__=='__main__': main()
