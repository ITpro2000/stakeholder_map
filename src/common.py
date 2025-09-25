import numpy as np

from enum import IntEnum

# Устранение перекрытия
def distance_for_text():
    dx = np.random.uniform(-0.2, 0.2)
    dy = np.random.uniform(-0.2, 0.2)
    return dx, dy

# Классификация стейкхолдеров
class Quadrant(IntEnum):
    # Высокое влияние высокий интерес
    Q1 = 1
    # Высокое влияние низкий интерес
    Q2 = 2
    # Низкое влияние высокий интерес
    Q3 = 3
    # Низкое влияние низкий интерес
    Q4 = 4
    

def classify_stakeholder(row: dict) -> Quadrant:
    if row["influence"] >= 3 and row["interest"] >= 3:
        return Quadrant.Q1
    elif row["influence"] >= 3 and row["interest"] < 3:
        return Quadrant.Q2
    elif row["influence"] < 3 and row["interest"] >= 3:
        return Quadrant.Q3
    else:
        return Quadrant.Q4