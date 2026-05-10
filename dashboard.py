import pandas as pd
import matplotlib.pyplot as plt

FILE_NAME = "telemetry_data.csv"


def create_plots():
    if not os.path.exists(FILE_NAME):
        print("Файл з даними ще не створено!")
        return

    df = pd.read_csv(FILE_NAME)
    if df.empty:
        print("Файл порожній.")
        return

    df = df.tail(200)

    plt.style.use('dark_background')
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8), sharex=True)
    plt.subplots_adjust(hspace=0.3)

    ax1.plot(df.index, df['Speed'], color='#00D2FF', label='Швидкість (км/год)')
    ax1.set_title('Live Telemetry: Speed', color='white', loc='left', fontsize=16)
    ax1.grid(True, alpha=0.2)
    ax1.legend()

    ax2.plot(df.index, df['TireTemp'], color='orange', alpha=0.3, label='Сирі дані')
    ax2.plot(df.index, df['EMA_Tire_Trend'], color='#FF0055', label='EMA Тренд (Згладжено)', linewidth=2)
    ax2.set_title('Tire Temperature Analysis', color='white', loc='left', fontsize=16)
    ax2.grid(True, alpha=0.2)
    ax2.legend()

    plt.show()


if __name__ == "__main__":
    import os

    create_plots()