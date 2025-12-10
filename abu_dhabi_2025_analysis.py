"""
Abu Dhabi Grand Prix 2025 - Championship Decider Analysis
Data Storytelling Visualizations for the Historic Title Fight

Author: RaulGarciaMx
Date: December 2025
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import Rectangle
import numpy as np
import seaborn as sns
from datetime import datetime

# Set style for professional-looking plots
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

# Official F1 Team Colors (2025)
TEAM_COLORS = {
    'McLaren': '#FF8000',
    'Red Bull': '#3671C6',
    'Ferrari': '#E8002D',
    'Mercedes': '#27F4D2',
    'Aston Martin': '#229971',
    'Haas': '#B6BABD',
    'Kick Sauber': '#52E252',
    'Racing Bulls': '#6692FF',
    'Williams': '#64C4FF',
    'Alpine': '#FF87BC'
}

# Race Results Data
race_results = {
    'Position': list(range(1, 11)),
    'Driver': ['Max Verstappen', 'Oscar Piastri', 'Lando Norris', 'Charles Leclerc', 
               'George Russell', 'Fernando Alonso', 'Esteban Ocon', 'Lewis Hamilton',
               'Nico Hulkenberg', 'Lance Stroll'],
    'Team': ['Red Bull', 'McLaren', 'McLaren', 'Ferrari', 'Mercedes', 
             'Aston Martin', 'Haas', 'Ferrari', 'Kick Sauber', 'Aston Martin'],
    'Time': ['1:26:07.469', '+12.594s', '+16.572s', '+23.279s', '+48.563s',
             '+67.562s', '+69.876s', '+72.670s', '+79.014s', '+79.523s'],
    'Gap_seconds': [0.0, 12.594, 16.572, 23.279, 48.563, 67.562, 69.876, 72.670, 79.014, 79.523],
    'Points': [25, 18, 15, 12, 10, 8, 6, 4, 2, 1]
}

# Championship Data
championship_before = {
    'Norris': 408,
    'Verstappen': 396,
    'Piastri': 392
}

championship_after = {
    'Norris': 423,
    'Verstappen': 421,
    'Piastri': 410
}

# Final Top 10 Championship Standings
final_standings = {
    'Driver': ['Lando Norris', 'Max Verstappen', 'Oscar Piastri', 'George Russell',
               'Charles Leclerc', 'Lewis Hamilton', 'Kimi Antonelli', 'Alex Albon',
               'Carlos Sainz', 'Fernando Alonso'],
    'Points': [423, 421, 410, 319, 242, 156, 150, 73, 64, 56],
    'Team': ['McLaren', 'Red Bull', 'McLaren', 'Mercedes', 'Ferrari', 'Ferrari',
             'Mercedes', 'Williams', 'Williams', 'Aston Martin']
}


def create_race_results_visualization():
    """Create a visualization of the Abu Dhabi GP race results with gap analysis"""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 8))
    fig.suptitle('2025 Abu Dhabi Grand Prix - Race Results Analysis', 
                 fontsize=18, fontweight='bold', y=0.98)
    
    # Left plot: Top 10 finishers with team colors
    drivers = race_results['Driver']
    positions = race_results['Position']
    teams = race_results['Team']
    colors = [TEAM_COLORS[team] for team in teams]
    
    bars1 = ax1.barh(drivers, [11-p for p in positions], color=colors, edgecolor='black', linewidth=1.5)
    ax1.set_xlabel('Position (Reversed Scale)', fontsize=12, fontweight='bold')
    ax1.set_title('Top 10 Finishers', fontsize=14, fontweight='bold', pad=20)
    ax1.invert_yaxis()
    ax1.set_xlim(0, 11)
    
    # Add position numbers on bars
    for i, (bar, pos) in enumerate(zip(bars1, positions)):
        width = bar.get_width()
        ax1.text(width - 0.3, bar.get_y() + bar.get_height()/2, 
                f'P{pos}', ha='right', va='center', fontweight='bold', 
                fontsize=11, color='white')
    
    ax1.grid(axis='x', alpha=0.3)
    ax1.set_axisbelow(True)
    
    # Right plot: Gap to winner
    gaps = race_results['Gap_seconds'][1:]  # Exclude winner (0 gap)
    drivers_gaps = race_results['Driver'][1:]
    teams_gaps = race_results['Team'][1:]
    colors_gaps = [TEAM_COLORS[team] for team in teams_gaps]
    
    bars2 = ax2.barh(drivers_gaps, gaps, color=colors_gaps, edgecolor='black', linewidth=1.5)
    ax2.set_xlabel('Time Gap to Winner (seconds)', fontsize=12, fontweight='bold')
    ax2.set_title('Gap Analysis - Time Behind Verstappen', fontsize=14, fontweight='bold', pad=20)
    ax2.invert_yaxis()
    
    # Add gap values on bars
    for bar, gap in zip(bars2, gaps):
        width = bar.get_width()
        ax2.text(width + 1, bar.get_y() + bar.get_height()/2, 
                f'{gap:.3f}s', ha='left', va='center', fontsize=9, fontweight='bold')
    
    ax2.grid(axis='x', alpha=0.3)
    ax2.set_axisbelow(True)
    ax2.axvline(x=16.572, color='red', linestyle='--', linewidth=2, alpha=0.7, 
                label='Norris Gap (Title-Winning)')
    ax2.legend(loc='lower right', fontsize=10)
    
    plt.tight_layout()
    plt.savefig('abu_dhabi_race_results.png', dpi=300, bbox_inches='tight')
    print("✓ Race results visualization created: abu_dhabi_race_results.png")
    plt.close()


def create_championship_evolution():
    """Create visualization showing championship points before and after Abu Dhabi"""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 8))
    fig.suptitle('Championship Battle: Before & After Abu Dhabi GP', 
                 fontsize=18, fontweight='bold', y=0.98)
    
    drivers = ['Norris', 'Verstappen', 'Piastri']
    before_points = [championship_before[d] for d in drivers]
    after_points = [championship_after[d] for d in drivers]
    colors_champ = [TEAM_COLORS['McLaren'], TEAM_COLORS['Red Bull'], TEAM_COLORS['McLaren']]
    
    # Before race
    bars_before = ax1.bar(drivers, before_points, color=colors_champ, 
                          edgecolor='black', linewidth=2, alpha=0.8)
    ax1.set_ylabel('Championship Points', fontsize=12, fontweight='bold')
    ax1.set_title('Points Entering Abu Dhabi GP\n(Round 24)', 
                  fontsize=14, fontweight='bold', pad=20)
    ax1.set_ylim(385, 415)
    
    # Add point values on bars
    for bar, points in zip(bars_before, before_points):
        height = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2., height + 1,
                f'{int(points)}', ha='center', va='bottom', fontweight='bold', fontsize=12)
    
    # Add gap annotations
    ax1.text(0.5, 404, '12 pts', ha='center', fontsize=10, 
             bbox=dict(boxstyle='round', facecolor='yellow', alpha=0.7))
    ax1.text(1.5, 398, '4 pts', ha='center', fontsize=10,
             bbox=dict(boxstyle='round', facecolor='yellow', alpha=0.7))
    
    ax1.grid(axis='y', alpha=0.3)
    ax1.set_axisbelow(True)
    
    # After race (with champion highlight)
    bars_after = ax2.bar(drivers, after_points, color=colors_champ, 
                        edgecolor='black', linewidth=2, alpha=0.8)
    ax2.set_ylabel('Championship Points', fontsize=12, fontweight='bold')
    ax2.set_title('Final Championship Standings\n(After Abu Dhabi GP)', 
                  fontsize=14, fontweight='bold', pad=20)
    ax2.set_ylim(405, 430)
    
    # Add point values and champion star
    for i, (bar, points, driver) in enumerate(zip(bars_after, after_points, drivers)):
        height = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2., height + 1,
                f'{int(points)}', ha='center', va='bottom', fontweight='bold', fontsize=12)
        
        # Add gold star for champion
        if driver == 'Norris':
            ax2.text(bar.get_x() + bar.get_width()/2., height + 4, '⭐',
                    ha='center', va='bottom', fontsize=20)
            ax2.text(bar.get_x() + bar.get_width()/2., 408, 'CHAMPION',
                    ha='center', va='center', fontweight='bold', fontsize=11,
                    bbox=dict(boxstyle='round', facecolor='gold', alpha=0.9))
    
    # Add final gap annotations
    ax2.text(0.5, 422, '2 pts', ha='center', fontsize=10,
             bbox=dict(boxstyle='round', facecolor='red', alpha=0.7))
    ax2.text(1.5, 415.5, '11 pts', ha='center', fontsize=10,
             bbox=dict(boxstyle='round', facecolor='yellow', alpha=0.7))
    
    ax2.grid(axis='y', alpha=0.3)
    ax2.set_axisbelow(True)
    
    plt.tight_layout()
    plt.savefig('championship_evolution.png', dpi=300, bbox_inches='tight')
    print("✓ Championship evolution visualization created: championship_evolution.png")
    plt.close()


def create_points_swing_analysis():
    """Create visualization showing the points gained/lost in Abu Dhabi"""
    fig, ax = plt.subplots(figsize=(12, 8))
    
    drivers = ['Norris', 'Verstappen', 'Piastri']
    points_gained = [
        championship_after['Norris'] - championship_before['Norris'],
        championship_after['Verstappen'] - championship_before['Verstappen'],
        championship_after['Piastri'] - championship_before['Piastri']
    ]
    colors_champ = [TEAM_COLORS['McLaren'], TEAM_COLORS['Red Bull'], TEAM_COLORS['McLaren']]
    
    bars = ax.bar(drivers, points_gained, color=colors_champ, 
                  edgecolor='black', linewidth=2, alpha=0.85)
    
    ax.set_ylabel('Points Gained in Abu Dhabi', fontsize=13, fontweight='bold')
    ax.set_title('Abu Dhabi GP Points Impact\nThe Decisive 10-Point Swing', 
                 fontsize=16, fontweight='bold', pad=20)
    ax.set_ylim(0, 28)
    
    # Add point values on bars
    for bar, points in zip(bars, points_gained):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height + 0.5,
               f'+{int(points)} pts', ha='center', va='bottom', 
               fontweight='bold', fontsize=14)
    
    # Add race finish annotations
    race_finishes = ['P3 (15 pts)', 'P1 (25 pts)', 'P2 (18 pts)']
    for i, (bar, finish) in enumerate(zip(bars, race_finishes)):
        ax.text(bar.get_x() + bar.get_width()/2., 2,
               finish, ha='center', va='bottom', fontsize=11, 
               bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))
    
    # Add the crucial context
    ax.text(0.5, 23, 'The 10-point swing:\nVerstappen gained 10 more\nthan Norris (25 vs 15)',
           ha='center', fontsize=10, bbox=dict(boxstyle='round', 
           facecolor='yellow', alpha=0.7), style='italic')
    
    ax.grid(axis='y', alpha=0.3)
    ax.set_axisbelow(True)
    
    plt.tight_layout()
    plt.savefig('points_swing_analysis.png', dpi=300, bbox_inches='tight')
    print("✓ Points swing analysis created: points_swing_analysis.png")
    plt.close()


def create_final_standings_top10():
    """Create comprehensive final championship standings visualization"""
    fig, ax = plt.subplots(figsize=(14, 10))
    
    drivers = final_standings['Driver']
    points = final_standings['Points']
    teams = final_standings['Team']
    colors = [TEAM_COLORS[team] for team in teams]
    
    bars = ax.barh(drivers, points, color=colors, edgecolor='black', 
                   linewidth=2, alpha=0.85)
    
    ax.set_xlabel('Championship Points', fontsize=13, fontweight='bold')
    ax.set_title('2025 F1 World Championship - Final Top 10 Standings', 
                 fontsize=16, fontweight='bold', pad=20)
    ax.invert_yaxis()
    
    # Add point values and special annotations
    for i, (bar, point, driver) in enumerate(zip(bars, points, drivers)):
        width = bar.get_width()
        # Point value
        ax.text(width + 5, bar.get_y() + bar.get_height()/2, 
               f'{int(point)} pts', ha='left', va='center', 
               fontweight='bold', fontsize=11)
        
        # Champion crown
        if i == 0:
            ax.text(width - 10, bar.get_y() + bar.get_height()/2, 
                   '👑 WORLD CHAMPION', ha='right', va='center',
                   fontweight='bold', fontsize=12, color='gold',
                   bbox=dict(boxstyle='round', facecolor='black', alpha=0.7))
        
        # Gap to leader for top 3
        if i > 0 and i < 3:
            gap = points[0] - point
            ax.text(point + (points[0] - point)/2, bar.get_y() + bar.get_height()/2,
                   f'-{gap}', ha='center', va='center', fontsize=9,
                   bbox=dict(boxstyle='round', facecolor='white', alpha=0.7))
    
    # Add historic context annotation
    ax.text(430, 1, '2-point margin:\nClosest finish\nsince 2010',
           fontsize=10, ha='left', va='center',
           bbox=dict(boxstyle='round', facecolor='yellow', alpha=0.7))
    
    ax.grid(axis='x', alpha=0.3)
    ax.set_axisbelow(True)
    ax.set_xlim(0, 450)
    
    plt.tight_layout()
    plt.savefig('final_standings_top10.png', dpi=300, bbox_inches='tight')
    print("✓ Final standings visualization created: final_standings_top10.png")
    plt.close()


def create_title_battle_timeline():
    """Create a timeline visualization of the championship battle"""
    fig, ax = plt.subplots(figsize=(16, 6))
    
    # Championship positions at key points (simplified for visualization)
    races = ['Pre-Abu Dhabi', 'Abu Dhabi GP', 'FINAL']
    
    norris_points = [408, 415, 423]
    verstappen_points = [396, 406, 421]
    piastri_points = [392, 402, 410]
    
    # Plot lines
    ax.plot(races, norris_points, marker='o', linewidth=3, markersize=12,
           color=TEAM_COLORS['McLaren'], label='Lando Norris (McLaren)')
    ax.plot(races, verstappen_points, marker='s', linewidth=3, markersize=12,
           color=TEAM_COLORS['Red Bull'], label='Max Verstappen (Red Bull)')
    ax.plot(races, piastri_points, marker='^', linewidth=3, markersize=12,
           color=TEAM_COLORS['McLaren'], alpha=0.7, label='Oscar Piastri (McLaren)')
    
    # Add point labels
    for i, race in enumerate(races):
        ax.text(i, norris_points[i] + 2, str(norris_points[i]), 
               ha='center', fontweight='bold', fontsize=11)
        ax.text(i, verstappen_points[i] - 4, str(verstappen_points[i]), 
               ha='center', fontweight='bold', fontsize=11)
        ax.text(i, piastri_points[i] - 4, str(piastri_points[i]), 
               ha='center', fontweight='bold', fontsize=11)
    
    # Highlight the champion
    ax.scatter([2], [423], s=500, color='gold', marker='*', 
              zorder=5, edgecolor='black', linewidth=2)
    ax.text(2, 428, 'CHAMPION!', ha='center', fontweight='bold', 
           fontsize=13, color='gold',
           bbox=dict(boxstyle='round', facecolor='black', alpha=0.8))
    
    ax.set_ylabel('Championship Points', fontsize=13, fontweight='bold')
    ax.set_title('The Final Championship Battle - Abu Dhabi GP Timeline', 
                fontsize=16, fontweight='bold', pad=20)
    ax.legend(loc='upper left', fontsize=11, framealpha=0.9)
    ax.grid(True, alpha=0.3)
    ax.set_ylim(385, 435)
    
    # Add dramatic annotation
    ax.annotate('The 12-point lead\nwas enough!', 
               xy=(0, 408), xytext=(0.3, 395),
               arrowprops=dict(arrowstyle='->', lw=2, color='green'),
               fontsize=10, fontweight='bold',
               bbox=dict(boxstyle='round', facecolor='lightgreen', alpha=0.7))
    
    ax.annotate('10-point swing\nbut not enough', 
               xy=(1, 406), xytext=(1.3, 418),
               arrowprops=dict(arrowstyle='->', lw=2, color='red'),
               fontsize=10, fontweight='bold',
               bbox=dict(boxstyle='round', facecolor='lightcoral', alpha=0.7))
    
    plt.tight_layout()
    plt.savefig('title_battle_timeline.png', dpi=300, bbox_inches='tight')
    print("✓ Title battle timeline created: title_battle_timeline.png")
    plt.close()


def create_summary_infographic():
    """Create a comprehensive summary infographic"""
    fig = plt.figure(figsize=(16, 10))
    gs = fig.add_gridspec(3, 3, hspace=0.4, wspace=0.3)
    
    # Main title
    fig.suptitle('2025 ABU DHABI GRAND PRIX - CHAMPIONSHIP DECIDER', 
                fontsize=20, fontweight='bold', y=0.98)
    
    # Race Winner Box
    ax1 = fig.add_subplot(gs[0, 0])
    ax1.axis('off')
    ax1.add_patch(Rectangle((0.1, 0.2), 0.8, 0.6, facecolor=TEAM_COLORS['Red Bull'], 
                            edgecolor='black', linewidth=3))
    ax1.text(0.5, 0.7, 'RACE WINNER', ha='center', va='top', 
            fontsize=14, fontweight='bold', color='white')
    ax1.text(0.5, 0.5, 'Max Verstappen', ha='center', va='center',
            fontsize=16, fontweight='bold', color='white')
    ax1.text(0.5, 0.3, 'Red Bull Racing', ha='center', va='center',
            fontsize=12, color='white')
    ax1.set_xlim(0, 1)
    ax1.set_ylim(0, 1)
    
    # World Champion Box
    ax2 = fig.add_subplot(gs[0, 1])
    ax2.axis('off')
    ax2.add_patch(Rectangle((0.1, 0.2), 0.8, 0.6, facecolor=TEAM_COLORS['McLaren'], 
                            edgecolor='gold', linewidth=5))
    ax2.text(0.5, 0.8, '⭐', ha='center', va='center', fontsize=30)
    ax2.text(0.5, 0.6, 'WORLD CHAMPION', ha='center', va='center',
            fontsize=14, fontweight='bold', color='white')
    ax2.text(0.5, 0.45, 'Lando Norris', ha='center', va='center',
            fontsize=16, fontweight='bold', color='white')
    ax2.text(0.5, 0.3, '423 Points', ha='center', va='center',
            fontsize=12, fontweight='bold', color='white')
    ax2.set_xlim(0, 1)
    ax2.set_ylim(0, 1)
    
    # Key Stats Box
    ax3 = fig.add_subplot(gs[0, 2])
    ax3.axis('off')
    ax3.text(0.5, 0.9, 'KEY STATISTICS', ha='center', fontsize=14, fontweight='bold')
    ax3.text(0.1, 0.7, '• Margin: 2 points', fontsize=11, fontweight='bold')
    ax3.text(0.1, 0.55, '• Closest since 2010', fontsize=11)
    ax3.text(0.1, 0.4, '• Norris P3 finish', fontsize=11)
    ax3.text(0.1, 0.25, '• Piastri P2 (3rd overall)', fontsize=11)
    ax3.text(0.1, 0.1, '• 11th British Champion', fontsize=11)
    ax3.set_xlim(0, 1)
    ax3.set_ylim(0, 1)
    
    # Podium visualization
    ax4 = fig.add_subplot(gs[1, :])
    podium_drivers = ['Verstappen', 'Piastri', 'Norris']
    podium_heights = [25, 18, 15]
    podium_colors = [TEAM_COLORS['Red Bull'], TEAM_COLORS['McLaren'], 
                     TEAM_COLORS['McLaren']]
    
    bars = ax4.bar(podium_drivers, podium_heights, color=podium_colors,
                  edgecolor='black', linewidth=3, alpha=0.85, width=0.6)
    
    ax4.set_ylabel('Points Scored', fontsize=12, fontweight='bold')
    ax4.set_title('Abu Dhabi GP Podium', fontsize=14, fontweight='bold')
    ax4.set_ylim(0, 30)
    
    # Add points on bars
    for bar, pts, driver in zip(bars, podium_heights, podium_drivers):
        height = bar.get_height()
        ax4.text(bar.get_x() + bar.get_width()/2., height + 1,
                f'{pts}', ha='center', va='bottom', fontweight='bold', fontsize=14)
        
        # Add podium position
        positions = ['🥇 P1', '🥈 P2', '🥉 P3']
        pos_idx = podium_drivers.index(driver)
        ax4.text(bar.get_x() + bar.get_width()/2., height/2,
                positions[pos_idx], ha='center', va='center', 
                fontsize=16, fontweight='bold')
    
    ax4.grid(axis='y', alpha=0.3)
    ax4.set_axisbelow(True)
    
    # Final Championship Top 3
    ax5 = fig.add_subplot(gs[2, :])
    final_3 = ['Norris\n423 pts', 'Verstappen\n421 pts', 'Piastri\n410 pts']
    final_points = [423, 421, 410]
    final_colors = [TEAM_COLORS['McLaren'], TEAM_COLORS['Red Bull'], 
                    TEAM_COLORS['McLaren']]
    
    bars2 = ax5.barh(final_3, final_points, color=final_colors,
                    edgecolor='black', linewidth=3, alpha=0.85)
    
    ax5.set_xlabel('Final Championship Points', fontsize=12, fontweight='bold')
    ax5.set_title('Final Championship Standings - Top 3', fontsize=14, fontweight='bold')
    ax5.invert_yaxis()
    
    # Add champion crown
    ax5.text(410, 0, '👑', ha='right', va='center', fontsize=25)
    
    # Add gaps
    ax5.text(422, 0.5, '-2', ha='center', va='center', fontsize=11,
            bbox=dict(boxstyle='round', facecolor='red', alpha=0.7))
    ax5.text(415.5, 1.5, '-11', ha='center', va='center', fontsize=11,
            bbox=dict(boxstyle='round', facecolor='yellow', alpha=0.7))
    
    ax5.grid(axis='x', alpha=0.3)
    ax5.set_axisbelow(True)
    ax5.set_xlim(405, 430)
    
    plt.savefig('championship_summary_infographic.png', dpi=300, bbox_inches='tight')
    print("✓ Summary infographic created: championship_summary_infographic.png")
    plt.close()


def main():
    """Generate all visualizations for the Abu Dhabi GP 2025 analysis"""
    print("\n" + "="*60)
    print("  ABU DHABI GP 2025 - DATA VISUALIZATION GENERATOR")
    print("  Championship Decider Analysis")
    print("="*60 + "\n")
    
    print("Generating visualizations...\n")
    
    # Create all visualizations
    create_race_results_visualization()
    create_championship_evolution()
    create_points_swing_analysis()
    create_final_standings_top10()
    create_title_battle_timeline()
    create_summary_infographic()
    
    print("\n" + "="*60)
    print("  ✓ ALL VISUALIZATIONS GENERATED SUCCESSFULLY!")
    print("="*60)
    print("\nGenerated files:")
    print("  1. abu_dhabi_race_results.png")
    print("  2. championship_evolution.png")
    print("  3. points_swing_analysis.png")
    print("  4. final_standings_top10.png")
    print("  5. title_battle_timeline.png")
    print("  6. championship_summary_infographic.png")
    print("\n" + "="*60 + "\n")


if __name__ == "__main__":
    main()
