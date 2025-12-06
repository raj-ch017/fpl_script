import numpy as np
import pandas as pd 
import matplotlib.pyplot as plt 
import fpl_script

team_data_loc = r"/Users/rajdeep_ch/Documents/code/fpl/teams_list.csv"
gw_data_loc = r"/Users/rajdeep_ch/Documents/code/fpl/scores-"
standings_data_loc = r"/Users/rajdeep_ch/Documents/code/fpl/"

def input_data(input_user):


    if input_user == "GW1":

        team_data, gw_data = fpl_script.load_dataset(team_data_loc, gw_data_loc)
        return team_data, gw_data

    else:

        team_data, gw_data, standings_data = fpl_script.load_dataset(team_data_loc, gw_data_loc, standings_data_loc)
        return team_data, gw_data, standings_data


user_input = input("Enter GW for calculation: ")
gw_ind = "GW" + user_input

gw_data_loc = gw_data_loc + gw_ind + ".csv"
standings_data_loc = standings_data_loc + "standings-GW" + str(int(user_input) - 1) + ".csv"


if gw_ind == "GW1":

    # loads the data for teams and gameweek scores of individuals
    team_data, gw_data = input_data(gw_ind)
    # adds the gameweek score to team data
    updated_team_data = fpl_script.adding_scores(team_data, gw_data, gw_ind)
    # calculates team standings for particular gameweek
    standings_gw, scores_gw = fpl_script.calculating_GW_scores(updated_team_data, gw_ind)
    # arranges standings according to points and calculates gap
    final_standings = fpl_script.arrange_standings(standings_gw, scores_gw)
    # saves the overall standings
    fpl_script.save_standings(final_standings, gw_ind)
    # save the full standing table
    fpl_script.full_standings(standings_gw, final_standings, gw_ind)
    # creates the table graphics and saves it
    fpl_script.display_standings(final_standings, gw_ind)

else:

    # loads the data for teams and gameweek scores of individuals along with standings
    team_data, gw_data, standings_data = input_data(gw_ind)
    print("All data loaded succesfully.\n")
    # adds the gameweek score to team data
    updated_team_data = fpl_script.adding_scores(team_data, gw_data, gw_ind) # returns df
    print("Points for individuals added.\n")
    # calculates team standings for particular gameweek
    standings_gw, scores_gw = fpl_script.calculating_GW_scores(updated_team_data, gw_ind) # input df, returns dict
    print("Standings for GW.\n")
    # calculates overall standings
    updated_standings, gw_score = fpl_script.calculate_overall_scores(standings_gw, standings_data) # input df
    print("Standings Arranged!\n")
    # arranges standings according to points and calculates gap
    final_standings = fpl_script.arrange_standings(updated_standings, gw_score)
    print("Final standings prepared!\n")
    # saves the overall standings
    fpl_script.save_standings(final_standings, gw_ind)
    # save the full standing table
    fpl_script.full_standings(standings_gw, final_standings, gw_ind)
    # creates the table graphics and saves it
    fpl_script.display_standings(final_standings, gw_ind)
