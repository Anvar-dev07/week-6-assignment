def calculate_ppg(points_list):
    average=sum(points_list)/len(points_list)
    if len(points_list)==0:
        return 0
    return average
def find_mvp(player_stats):
    first_ppg=player_stats[0]
    for stat in player_stats:
        if sum(first_ppg[2])>sum(stat[2]):
            continue
        elif sum(first_ppg[2])<sum(stat[2]):
            first_ppg=stat
        elif sum(first_ppg[2])==sum(stat[2]):
            if stat[0]<first_ppg[0]:
                first_ppg=stat
    best_player=first_ppg[0]
    return best_player
def get_players_from_team(player_stats, team_name):
    player_list=[]
    for player in player_stats:
       if player[1]==team_name:
           player_list.append(player[0])
    player_list.sort()
    return player_list
def get_team_scoring_summary(player_stats):
    unique_teams=[]
    returning_list=[]
    for stat in player_stats:
        if stat[1] not in unique_teams:
            unique_teams.append(stat[1])
    for team in unique_teams:
        total=0
        for stat in player_stats:
            if stat[1] in team:
                total+=sum(stat[2])
                returning_list.append((team,total))
    returning_list.sort()
    return returning_list

def analyze_player_stats(player_stats):
    mvp_name=find_mvp(player_stats)
    lakers_players=get_players_from_team(player_stats,'Lakers')
    team_summary=get_team_scoring_summary(player_stats)
    return (mvp_name, lakers_players, team_summary)
    
player_stats = [
    ('LeBron', 'Lakers', [30, 25, 35]),
    ('Curry', 'Warriors', [32, 28, 27]),
    ('Davis', 'Lakers', [22, 26, 20]),
    ('Tatum', 'Celtics', [28, 29, 31])
]
print(analyze_player_stats(player_stats))

