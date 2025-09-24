'''
Author: Luke Zeman
File: hitter_report.py
Date: 9/23/2025

Description: Generates different types of graphs for a one-page hitter report
of Aaron Walton of Arizona Baseball, NCAA Baseball Championship, Arizona-UNC
Game 2.
'''
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

def read_file(csv_file):
    '''
    Reads the csv file and gathers data only for Aaron Walton.

    Parameters:
        csv_file: a comma separated values file
    
    Returns: Filtered pandas DataFrame for Aaron Walton entries
    '''
    batting_columns = [
        'Batter',
        'PlayResult',      # For batting average, hits, etc.
        'ExitSpeed',       # Exit velocity
        'Angle',           # Launch angle  
        'Distance',        # How far the ball went
        'Direction',       # Spray chart direction
        'TaggedHitType',   # Ground ball, line drive, etc.
        'TaggedPitchType', # What pitches he faced
        'PitchCall',       # Balls, strikes, etc.
        'KorBB',          # Strikeouts and walks
        'Balls',          # Count info
        'Strikes',         # Count info
        'PlateLocHeight', # Add this line
        'PlateLocSide',
        'RunsScored'
    ]

    data_file = pd.read_csv(csv_file)

    aaron_data = data_file[data_file['BatterId'] == 830239]
    aaron_batting = aaron_data[batting_columns]

    return aaron_batting

def extractData(aaron_batting):
    '''
    Extracts and calculates numerical data from the DataFrame and stores them
    in a dictionary.

    Parameters:
        aaron_batting: pandas DataFrame
    
    Returns: Dictionary of important numerical values
    '''
    dataDict = {}

    hits = len(aaron_batting[aaron_batting['PlayResult'].isin(['Single', 'Double', 'Triple', 'HomeRun'])])
    dataDict['Hits'] = hits

    at_bats1 = hits + len(aaron_batting[aaron_batting['PlayResult'] == 'Out'])
    at_bats2 = len(aaron_batting[aaron_batting['KorBB'] == 'Strikeout'])
    dataDict['At-bats'] = at_bats1 + at_bats2
    dataDict['Strikeouts'] = at_bats2

    walks = len(aaron_batting[aaron_batting['KorBB'] == 'Walk'])
    dataDict['Walks'] = walks

    outs1 = len(aaron_batting[aaron_batting['PlayResult'] == 'Out'])
    outs2 = len(aaron_batting[aaron_batting['KorBB'] == 'Strikeout'])
    dataDict['Outs'] = outs1 + outs2

    ground_balls = len(aaron_batting[aaron_batting['TaggedHitType'] == 'GroundBall'])
    dataDict['Ground Balls'] = ground_balls

    line_drives = len(aaron_batting[aaron_batting['TaggedHitType'] == 'LineDrive'])
    dataDict['Line Drives'] = line_drives

    bunts = len(aaron_batting[aaron_batting['TaggedHitType'] == 'Bunt'])
    dataDict['Bunts'] = bunts

    fly_balls = len(aaron_batting[aaron_batting['TaggedHitType'] == 'FlyBall'])
    dataDict['Fly Balls'] = fly_balls

    popups = len(aaron_batting[aaron_batting['TaggedHitType'] == 'Popup'])
    dataDict['Popups'] = popups

    hitting_rbis = aaron_batting[(aaron_batting['PlayResult'].isin(['Single', 'Double', 'Triple', 'HomeRun'])) & 
                            (aaron_batting['RunsScored'] > 0)]
    rbi = hitting_rbis['RunsScored'].sum()
    dataDict['RBIs'] = rbi

    slg1 = len(aaron_batting[aaron_batting['PlayResult'] == 'Single'])
    slg2 = 2 * len(aaron_batting[aaron_batting['PlayResult'] == 'Double'])
    slg3 = 3 * len(aaron_batting[aaron_batting['PlayResult'] == 'Triple'])
    slg4 = 4 * len(aaron_batting[aaron_batting['PlayResult'] == 'HomeRun'])
    slg_total = (slg1 + slg2 + slg3 + slg4) / dataDict['At-bats']
    dataDict['SLG'] = f"{slg_total:.3f}"[1:]

    obp = (dataDict['Hits'] + dataDict['Walks']) / (dataDict['At-bats'] + dataDict['Walks'])
    dataDict['OBP'] = f"{obp:.3f}"[1:]

    batting_avg = dataDict['Hits'] / dataDict['At-bats']
    dataDict['AVG'] = f"{batting_avg:.3f}"[1:]

    return dataDict

def basic_table(stats):
    '''
    Creates a basic table for relevent baseball statistics.

    Parameters:
        stats: list of lists containing different statistics

    Returns: None
    '''
    fig, ax = plt.subplots(figsize=(6,6))
    ax.axis("off")

    table = ax.table(cellText=stats, loc="center", cellLoc="center")

    table.auto_set_font_size(False)
    table.set_fontsize(16)
    table.scale(1.2, 3)

    for (row, col), cell in table.get_celld().items():
        cell.set_text_props(fontfamily="Calibri")
        if col == 0:  # first column (stat names)
            cell.set_text_props(weight='bold')
            cell.set_facecolor("red")
        else:
            cell.set_facecolor("lightblue")

    plt.tight_layout()
    plt.suptitle("Basic Statistics", fontsize=20, fontfamily="Calibri", weight="bold", y=0.92)
    plt.show()

def pie_chart(dataDict):
    '''
    Creates a pie chart of at-bat outcomes, such as Outs, Ground Balls, or Bunts,
    depending on what the hitter hit during the game.

    Parameters:
        dataDict: dictionary containing numerical statistics

    Returns: None
    '''
    labels = []
    values = []

    for key, value in dataDict.items():
        if key in ['Ground Balls', 'Line Drives', 'Bunts', 'Outs'] and value != 0:
            labels.append(key)
            values.append(value)

    plt.figure(figsize=(7,7))
    wedges, texts, autotexts = plt.pie(
        values,
        labels=labels,
        autopct="%1.1f%%",
        startangle=90,
        colors=["red", "lightblue"]
    )

    for autotext in autotexts:
        autotext.set_fontsize(12)

    for text in texts:
        text.set_fontsize(12)

    plt.suptitle("At-Bat Outcomes", fontsize=20, fontfamily="Calibri", weight="bold", y=0.9, x=0.51)
    plt.show()

def get__exit_speeds_launch_angle(aaron_batting):
    '''
    Returns lists of exit velocities and launch angles of each hit by Aaron Walton
    for the bar chart.

    Parameters:
        aaron_batting: the pandas DataFrame
    
    Returns: Exit velocities and launch angles as lists
    '''
    inplay = aaron_batting[aaron_batting["PitchCall"] == "InPlay"]

    exit_speeds_inplay = inplay["ExitSpeed"].tolist()
    launch_angles_inplay = inplay["Angle"].tolist()
    
    return exit_speeds_inplay, launch_angles_inplay

def bar_chart(aaron_batting):
    '''
    Creates a bar chart using exit velocities and launch angles.

    Parameters:
        aaron_batting: the pandas DataFrame
    
    Returns: None
    '''
    exit_speeds, launch_angles = get__exit_speeds_launch_angle(aaron_batting)
    hits = []
    for i in range(len(exit_speeds)):
        hits.append("Hit " + str(i + 1))

    x = np.arange(len(hits))
    width = 0.35

    fig, ax = plt.subplots(figsize=(6,4))

    # Exit velocity and launch angle bars
    ax.bar(x - width/2, exit_speeds, width, label="Exit Velocity", color="red")
    ax.bar(x + width/2, launch_angles, width, label="Launch Angle", color="lightblue")

    # Checks if there is data in ExitSpeeds and Angle, or uses "No Data" if there is none
    for i in range(len(hits)):
        if not np.isnan(exit_speeds[i]):
            ax.text(x[i]-width/2, exit_speeds[i]+1, f"{exit_speeds[i]:.1f}", ha="center", fontsize=10)
        if not np.isnan(launch_angles[i]):
            if launch_angles[i] >= 0:
                y_text = launch_angles[i] + 1
            else:
                y_text = launch_angles[i] - 7
            ax.text(x[i]+width/2, y_text, f"{launch_angles[i]:.1f}", ha="center", fontsize=10)
        if np.isnan(exit_speeds[i]) and np.isnan(launch_angles[i]):
            ax.text(x[i], 0, "No Data", ha="center", va="bottom", fontsize=10, fontweight="bold", color="gray")

    ax.set_xticks(x)
    ax.set_xticklabels(hits)
    ax.set_ylabel("Exit Velocity / Launch Angle")
    ax.set_title("Hit Data", fontsize=20, fontfamily="Calibri", weight="bold")
    ax.legend()

    plt.tight_layout()
    plt.show()

def get_contact_zones(aaron_batting):
    '''
    Returns a 3x3 NumPy array of the contact zones, where zones in which the hitter
    made contact will be entered in the array as 1, the rest 0.

    Parameters:
        aaron_batting: the pandas DataFrame

    Returns: 3x3 NumPy array of contact zones
    '''
    contact_pitches = aaron_batting[aaron_batting['PitchCall'] == 'InPlay']
    
    # Get rid of entries with no data
    plate_height = contact_pitches['PlateLocHeight'].dropna()
    plate_side = contact_pitches['PlateLocSide'].dropna()
    
    # Strike zone boundaries using aproximate MLB/college dimensions
    zone_width = 17/12  # 17 inches to feet
    zone_left = -zone_width/2
    zone_right = zone_width/2
    zone_bottom = 1.5
    zone_top = 3.5
    
    contact_zones = np.zeros((3, 3))
    
    # Matches the height and side of contact points to appropriate contact zone
    for height, side in zip(plate_height, plate_side):
        # Only count pitches in the strike zone
        if zone_left <= side <= zone_right and zone_bottom <= height <= zone_top:
            col = get_zone_column(side, zone_left, zone_width)
            row = get_zone_row(height, zone_bottom, zone_top)
            contact_zones[row, col] = 1
    
    return contact_zones

def get_zone_column(side, zone_left, zone_width):
    '''
    Returns the correct zone column index of where contact was made.

    Parameters:
        side: horizontal position of where the ball crossed the plate
        zone_left: left boundry of the strike zone
        zone_width: width of an MLB/college plate

    Returns: Column index 0, 1, or 2 depending on where contact was made
    '''
    if side <= zone_left + zone_width/3:
        return 0
    elif side <= zone_left + 2*zone_width/3:
        return 1
    else:
        return 2

def get_zone_row(height, zone_bottom, zone_top):
    '''
    Returns the correct zone row index of where contact was made.

    Parameters:
        height: vertical position of where the ball crossed the plate
        zone_bottom: bottom boundry of the strike zone
        zone_top: top boundry of the strike zone

    Returns: Row index 0, 1, or 2 depending on where contact was made
    '''
    zone_height = zone_top - zone_bottom
    if height >= zone_top - zone_height/3:
        return 0
    elif height >= zone_bottom + zone_height/3:
        return 1
    else:
        return 2

def draw_zone_grid(ax, contact_zones):
    '''
    Creates the 3x3 grid with colored rectangles and zone numbers.

    Parameters:
        ax: the plotting area
        contact_zones: 3x3 NumPy of contact zones

    Returns: None
    '''
    # Create color map: red for contact, blue for no contact
    colors = np.where(contact_zones == 1, 'red', 'lightblue')
    
    # Zone numbers (traditional umpire numbering)
    zone_numbers = [
        [7, 8, 9],
        [4, 5, 6],
        [1, 2, 3]
    ]
    
    # Draw the grid
    for i in range(3):
        for j in range(3):
            # Draw rectangle for each zone
            rect = plt.Rectangle((j, 2-i), 1, 1,
                               facecolor=colors[i, j],
                               edgecolor='black',
                               linewidth=2)
            ax.add_patch(rect)
            
            # Add zone number
            zone_num = zone_numbers[i][j]
            text_color = 'white' if contact_zones[i, j] == 1 else 'black'
            
            ax.text(j + 0.5, 2-i + 0.5, f"{zone_num}",
                   ha='center', va='center', fontsize=14, fontweight='bold',
                   color=text_color)

def setup_plot_styling(ax):
    '''
    Initializes plot styling by setting the x and y limits, negates the x and y
    ticks, and creates the legend.

    Parameters:
        ax: the plotting area
    
    Returns: None
    '''
    ax.set_xlim(0, 3)
    ax.set_ylim(0, 3)
    ax.set_aspect('equal')
    ax.set_xticks([])
    ax.set_yticks([])
    
    # Creates the legend
    red_patch = plt.Rectangle((0, 0), 1, 1, facecolor='red', label='Contact Made')
    blue_patch = plt.Rectangle((0, 0), 1, 1, facecolor='lightblue', label='No Contact')
    ax.legend(handles=[red_patch, blue_patch], loc='upper center',
             bbox_to_anchor=(0.5, -0.05), ncol=2)

def strike_zone_grid(aaron_batting):
    '''
    Creates the entire strike zone grid using the helper methods above.

    Parameters:
        aaron_batting: the pandas DataFrame

    Returns: None
    '''
    contact_zones = get_contact_zones(aaron_batting)

    fig, ax = plt.subplots(figsize=(6, 6))
    
    draw_zone_grid(ax, contact_zones)
    
    setup_plot_styling(ax)
    
    plt.suptitle("Strike Zone Contact Map", fontsize=20, fontfamily="Calibri", weight="bold", y=0.97)
    plt.tight_layout()
    plt.show()



def main():
    csv_file = "20250607-UNC-1_unverified.csv"

    aaron_batting = read_file(csv_file)

    dataDict = extractData(aaron_batting)

    basic_table_stats = [
        ["AB", dataDict['At-bats']],
        ["HITS", dataDict['Hits']],
        ["K", dataDict['Strikeouts']],
        ["RBI", dataDict['RBIs']],
        ["AVG", dataDict['AVG']],
        ["OBP", dataDict['OBP']],
        ["SLG", dataDict['SLG']]
    ]

    basic_table(basic_table_stats)
    pie_chart(dataDict)

    bar_chart(aaron_batting)

    strike_zone_grid(aaron_batting)

    print("DONE")

main()