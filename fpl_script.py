import numpy as np
import pandas as pd 
import matplotlib.pyplot as plt 


# Function 1 - Loading Datasets
def load_dataset(*args):

  """
  dataset1 is the team_data consisting of players and their respective teams
  dataset2 is the gw_score data
  dataset3 is the standings data
  """
  
  file_loc_list = []

  if len(args) == 2:

    for files in args:
      file_loc_list.append(files)

    team_data = pd.read_csv(file_loc_list[0])
    team_data['Name'] = team_data['Name'].str.strip()

    gw_score = pd.read_csv(file_loc_list[1])
    gw_score['Manager'] = gw_score['Manager'].str.strip()

    return team_data, gw_score
  
  elif len(args) == 3:
    
    for files in args:
      file_loc_list.append(files)

    team_data = pd.read_csv(file_loc_list[0])
    team_data['Name'] = team_data['Name'].str.strip()

    gw_score = pd.read_csv(file_loc_list[1])
    gw_score['Manager'] = gw_score['Manager'].str.strip()
    standings = pd.read_csv(file_loc_list[2])

    return team_data, gw_score, standings


# Function 2 - Add score to rawData
def adding_scores(teamData, gwScore, gw_ind):
  
    gw_dict = {}


    for player_ind in range(len(gwScore)):

        player = gwScore['Manager'][player_ind]
        score = gwScore[gw_ind][player_ind]

        if player not in gw_dict:
            gw_dict[player] = score


    for score_ind in range(len(teamData)):

        player = teamData.loc[score_ind, 'Name']
        teamData.loc[score_ind, gw_ind] = gw_dict[player]

    return teamData


# Function 3 - Team Score
def calculating_GW_scores(input_dataframe, gw_ind):

  score_dict = {}
  
  for ind in range(len(input_dataframe)):

    player_name = input_dataframe['Name'][ind]

    if player_name[-1].isspace():
      player_name = player_name[:-1]

    score = input_dataframe[gw_ind][ind]
    team = input_dataframe['Team'][ind]
    
    if team not in score_dict:
      score_dict[team] = score
    else:
      score_dict[team] = score_dict[team] + score

  score_dict = dict(sorted(score_dict.items()))
  scores_gw = list(score_dict.values())
  return score_dict, scores_gw


# Function 4 - Calculating overall standings
def calculate_overall_scores(currentGW_dict, overall_standing_dataframe):

  overall_scores = {}
  currentGW_dataframe = pd.DataFrame(currentGW_dict.items(), columns = ['Team', 'Points'])
  currentGW_dataframe = currentGW_dataframe.sort_values('Team').reset_index(drop = True)
  overall_standing_dataframe = overall_standing_dataframe.sort_values('Team').reset_index(drop = True)
  gw_scores = currentGW_dataframe['Points']


  for index, row in currentGW_dataframe.iterrows():
    
    team = row['Team']
    current_point = row['Points']
    previous_point = overall_standing_dataframe.loc[index, 'Points']

    
    overall_scores[team] = previous_point + current_point

  return overall_scores, gw_scores


# Function 5 - Arranging Standings
def arrange_standings(standings_dict, score_gw):
   
    standings_df = pd.DataFrame(standings_dict.items(), columns=['Team', 'Points'])
    standings_df['GW Score'] = score_gw
    standings_df = standings_df.sort_values('Points', ascending=False).reset_index(drop=True)
    standings_df.insert(loc = 0, column = 'Position', value = np.arange(1, 21))
    standings_df['Points'] = standings_df['Points'].astype(int)
    safety_points = standings_df.loc[11, 'Points']
    standings_df['Gap to Safety'] = standings_df['Points'] - safety_points
    
    return standings_df


# Function 6 - Making table
def display_standings(input_data, gw_index):
    
    fig, ax = plt.subplots(figsize=(12, 8), dpi = 300)
    # Hide axes
    ax.axis('off')
    ax.axis('tight')

    # Create table
    # Convert only numeric columns to integer
    table_data = input_data.copy()
    input_data['Points'] = input_data['Points'].astype(int)
    input_data['GW Score'] = input_data['GW Score'].astype(int)

    table = ax.table(cellText = input_data.values,
                        colLabels= input_data.columns,
                        loc='center',
                        cellLoc='center') # Center align cell text

    # Style the table
    table.auto_set_font_size(False)
    table.set_fontsize(10)
    table.scale(1.2, 1.5)

    # Change background color to black
    for key, cell in table.get_celld().items():
        cell.set_facecolor('black')
        cell.set_text_props(color='white') # Change text color to white for visibility
        if key[0] >= 13: # Highlight rows starting from index 15 (Position 16)
            cell.set_facecolor('darkred') # Change background color for teams at risk


    # Add title
    ax.set_title('Overall Standings - ' + gw_index, fontsize=16, fontweight='bold', color='white', pad = 25) # Change title color to white
    fig.patch.set_facecolor('black') # Change figure background color to black


    # Display the table
    plt.savefig(r'/Users/rajdeep_ch/Documents/code/fpl/standings-GW.png' )


# Function 7 - Save standings
def save_standings(input_dataframe, gw_index):
   
   file_name = "/Users/rajdeep_ch/Documents/code/fpl/standings-" + gw_index + ".csv"
   input_dataframe.to_csv(file_name)


# Function 8 - Save Detailed Table
def full_standings(df1_dict, df2, gw_ind):
   """
   df1_dict is standings for the gameweek, df2 is updated_standings
   """

   if gw_ind == "GW1":
        working_df = pd.DataFrame()
   else:
        working_df = pd.read_csv(r"/Users/rajdeep_ch/Documents/code/fpl/full_standings.csv", index_col=False)
        working_df = working_df.sort_values('Team').reset_index(drop=True)
   
   df1 = pd.DataFrame(df1_dict.items(), columns = ['Team', gw_ind])

   df1 = df1.sort_values('Team').reset_index(drop=True)
   df2 = df2.sort_values('Team').reset_index(drop=True)
   #gw_list = [col for col in df1.columns if col.startswith('G')]
   print(df1.head())
   print(df2.head())

    
   working_df['Team'] = df2['Team']
   working_df['Points'] = df2['Points'].astype(int)
   working_df[gw_ind] = df1[gw_ind].astype(int)
   working_df = working_df.sort_values('Points', ascending=False).reset_index(drop=True)
   #working_df.insert(loc = 0, column = 'Position', value = np.arange(1, 21))

   file_name = "/Users/rajdeep_ch/Documents/code/fpl/full_standings.csv"
   working_df.to_csv(file_name, index=False)

