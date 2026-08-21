import pandas as pd
import matplotlib.pyplot as plt

def analyze_basketball_data(file_path):
    """
    פונקציה שמנתחת נתוני כדורסל מקובץ אקסל או CSV.
    הקובץ אמור לכלול נתונים כגון: שם שחקן, נקודות, ריבאונדים, אסיסטים וכו'
    """
    # קריאת הנתונים
    data = pd.read_csv(file_path) if file_path.endswith('.csv') else pd.read_excel(file_path)
    
    print("סטטיסטיקות כלליות:")
    print(data.describe())

    # דוגמא: ממוצע נקודות לשחקן
    if 'points' in data.columns:
        avg_points = data['points'].mean()
        print(f'\nממוצע נקודות לשחקן: {avg_points:.2f}')
        
        # הצגת פיזור הנקודות
        data['points'].plot(kind='hist', bins=15, color='skyblue', edgecolor='black')
        plt.title('התפלגות נקודות לשחקן')
        plt.xlabel('נקודות')
        plt.ylabel('מספר שחקנים')
        plt.show()

    # דוגמא: 5 השחקנים שקלעו הכי הרבה נקודות
    if 'player' in data.columns and 'points' in data.columns:
        top_players = data.groupby('player')['points'].sum().sort_values(ascending=False).head(5)
        print('\n5 השחקנים שקלעו הכי הרבה:')
        print(top_players)

        top_players.plot(kind='bar', color='orange')
        plt.title('5 השחקנים עם הכי הרבה נקודות')
        plt.ylabel('סך נקודות')
        plt.xlabel('שחקן')
        plt.show()

    # אפשר להוסיף ניתוחים נוספים כאן (ריבאונדים, אסיסטים וכו')

# דוגמא לשימוש:
# analyze_basketball_data('basketball_stats.xlsx')

