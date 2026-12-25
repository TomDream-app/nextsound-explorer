import unicodedata

def key(s):
    return ''.join(c for c in unicodedata.normalize('NFKD',s.casefold()) if not unicodedata.combining(c)).strip()
GROUPS = {
'United States':'USA|US|United States of America|United States (Florida)|United States - Rock Ballad',
'United Kingdom':'UK|England|Scotland|Scotland, UK|Sotland',
'France':'', 'Italy':'Italia|iItaly', 'Japan':'日本', 'South Korea':'Republic of Korea|The Republic of Korea|대한민국|Republic of Korea (South Korea)|South Kore',
'Türkiye':'Turkey', 'Taiwan':'台灣', 'Peru':'Perú', 'Ukraine':'Ukrainian|Ukraina|Украина|Ukrainin|Ukralne|UkraineL|Ukrainjan|Zkrainian|UkrainianC|UkrainianM|Ukrainia',
'Russia':'Россия|Russian|Russian Federation', 'Kazakhstan':'Казахстан', 'Germany':'Deutschland|Gwemany', 'Spain':'España', 'Brazil':'Brasil|Brazil (Ubajara, CE)', 'Switzerland':'Schweiz', 'Czechia':'Czech Republic', 'Kosovo':'Republic of Kosovo', 'Bahamas':'The Bahamas', 'Mexico':'México', 'Vietnam':'Viet Nam', 'Poland':'Polska', 'Bulgaria':'Болгария|България', 'Romania':'România|roumania', 'Tanzania':'Tansania', 'Ireland':'Irland', 'China':'中国|Chinese', 'Norway':'Norge', 'Morocco':'Maroc', 'Hungary':'Magyarország. /. Hungary|Magyarország', 'Canada':'Canadá', 'Belgium':'België|Belgique', 'Netherlands':'هولندا', 'Latvia':'Latvija', 'Denmark':'Danmark', 'Belarus':'Беларусь', 'Saudi Arabia':'المملكة العربية السعودية', 'New Caledonia':'Nouvelle-Calédonie', 'US Virgin Islands':'USVI', 'Slovakia':'Slovensko', 'Republic of the Congo':'Congo-Brazzaville', 'Hong Kong':'Hong Kong China', 'Martinique':'FRANCE - MARTINIQUE',
}
# Only explicit aliases; ambiguous, mixed and unrecognized labels remain unresolved.
KNOWN = 'Guinea|Indonesia|Australia|India|South Africa|Argentina|Sweden|Malaysia|Serbia|Estonia|Lithuania|Egypt|Philippines|Azerbaijan|Austria|Iran|Nigeria|Israel|Greece|United Arab Emirates|Singapore|Thailand|Moldova|Georgia|Malta|Algeria|New Zealand|Kenya|Cuba|Sri Lanka|Ethiopia|Zimbabwe|Paraguay|Portugal|Montenegro|Bosnia and Herzegovina|Tunisia|Jordan|Uruguay|Seychelles|Bhutan|Nicaragua|Finland|Bolivia|Armenia|Colombia|Panama|Ecuador|Lebanon|Luxembourg|Pakistan'.split('|')
LOOKUP={key(v):v for v in KNOWN}
for canonical,aliases in GROUPS.items():
    for alias in [canonical]+aliases.split('|'):
        if alias: LOOKUP[key(alias)]=canonical

def normalize(s): return LOOKUP.get(key(s),'Unresolved / other')
