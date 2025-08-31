import sqlite3

database = "database.sqlite"

conn = sqlite3.connect(database)

print("database connected successfully")

import pandas as pd
tables = pd.read_sql('''
select * from sqlite_master where type = "table";
''', conn)
print(tables)

teams = pd.read_sql('''
select * from Team;
''', conn)

matches = pd.read_sql('''
select * from Match;
''', conn)
print(teams)
print(matches)

deccan_matches = pd.read_sql('''
select match_id, team_2 as Away_Team , match_winner, season_id from Match
where team_1 = (select team_1 from match where team_1 == 2 and Season_Id = 3);
''', conn)
print(deccan_matches)