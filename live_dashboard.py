import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import os

FILE_NAME = "telemetry_data.csv"

plt.style.use('dark_background')
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))
plt.subplots_adjust(hspace=0.4)

def animate(i):
    if not os.path.exists(FILE_NAME):
        return

    column_names = ['Timestamp', 'CarId', 'Speed', 'EngineTemp', 'TireTemp', 'BatteryCharge', 'EMA_Tire_Trend']

    try:
        df = pd.read_csv(FILE_NAME, names=column_names, header=0)
    except Exception:
        return

    if df.empty:
        return


    df_recent = df.tail(50)

    ax1.clear()
    ax2.clear()

    ax1.plot(df_recent.index, df_recent['Speed'], color='#00d2ff', linewidth=2, label='Speed (km/h)')
    ax1.fill_between(df_recent.index, df_recent['Speed'], color='#00d2ff', alpha=0.1)
    ax1.set_title('REAL-TIME TELEMETRY: SPEED', loc='left', fontweight='bold', color='#00d2ff')
    ax1.set_ylim(0, 360)  # Фіксуємо межі, щоб графік не "стрибав"
    ax1.grid(True, alpha=0.1)
    ax1.legend(loc='upper right')

    ax2.plot(df_recent.index, df_recent['TireTemp'], color='white', alpha=0.3, label='Raw Temp')
    ax2.plot(df_recent.index, df_recent['EMA_Tire_Trend'], color='#ff0055', linewidth=3, label='EMA Trend')
    ax2.set_title('TIRE TEMPERATURE ANALYSIS', loc='left', fontweight='bold', color='#ff0055')
    ax2.set_ylim(70, 120)
    ax2.grid(True, alpha=0.1)
    ax2.legend(loc='upper right')

    last_temp = df_recent['TireTemp'].iloc[-1]
    if last_temp > 100:
        ax2.annotate('⚠️ OVERHEAT!', xy=(df_recent.index[-1], last_temp),
                     xytext=(df_recent.index[-1] - 5, last_temp + 5),
                     color='yellow', fontweight='bold',
                     arrowprops=dict(facecolor='yellow', shrink=0.05))


ani = FuncAnimation(fig, animate, interval=1, cache_frame_data=False)

print("📊 Live Dashboard запущено. Чекаю на дані з боліда...")
plt.show()